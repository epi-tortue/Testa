#!/usr/bin/env python3
"""Film de face des coques essayées par l'optimiseur.

    python3 film_essais.py                       # 400 coques, 20 s -> outputs/film_essais.mp4
    python3 film_essais.py --n 400 --duree 20 --journal checkpoints/essais.jsonl --out film.gif

Lit le journal écrit par resolve.py (checkpoints/essais.jsonl, une ligne par coque essayée),
prend --n coques réparties régulièrement dans l'ordre des essais, et dessine chacune vue de
l'avant (plan y-z) : sections de la coque + les deux ailes, couleur selon le score.
La meilleure coque vue jusqu'ici reste en pointillé. MP4 si ffmpeg est installé, sinon GIF.
"""
import argparse
import json
import os
import shutil
import warnings

warnings.filterwarnings("ignore")

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.collections import PolyCollection

from coque import params as P
from coque.mesh import CoqueMesh
from coque.ailes import Ailes
from coque.optim import JOURNAL_ESSAIS


def contours_face(valeurs):
    """Polygones (y, z) vus de l'avant : sections de la coque (de l'arrière vers l'avant,
    pour que les plus proches soient dessinées par-dessus) et sections des deux ailes."""
    kc, ka, _ = P.separer(valeurs)
    coque = CoqueMesh(**kc)
    coque.generate()
    sections = [ring[:, 1:] for ring in coque.anneaux[::-1]]
    ailes = Ailes.depuis_coque(coque, **ka)
    y_out = max(np.abs(ailes.meshes[+1].vertices[:, 1]).max(), 1e-3)
    y_in = y_out - ailes.largeur
    z_top = ailes.z_top
    z_in, z_out = z_top - ailes.epaisseur, z_top - ailes.epaisseur - ailes.bord
    ailes_poly = [np.array([[s * y_in, z_top], [s * y_out, z_top], [s * y_out, z_out], [s * y_in, z_in]])
                  for s in (+1, -1)]
    return sections, ailes_poly


def lire_journal(chemin):
    with open(chemin) as fh:
        return [json.loads(l) for l in fh if l.strip()]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--journal", default=JOURNAL_ESSAIS)
    ap.add_argument("--n", type=int, default=400, help="nombre de coques dans le film")
    ap.add_argument("--duree", type=float, default=20.0, help="durée du film [s]")
    ap.add_argument("--out", default=None, help="fichier de sortie (.mp4 ou .gif)")
    a = ap.parse_args()

    if not os.path.exists(a.journal):
        raise SystemExit(f"pas de journal {a.journal} : lancez d'abord une optimisation (python3 resolve.py)")
    essais = lire_journal(a.journal)
    idx = np.unique(np.linspace(0, len(essais) - 1, min(a.n, len(essais))).round().astype(int))
    fps = max(1, round(len(idx) / a.duree))
    out = a.out or os.path.join("outputs", "film_essais.mp4" if shutil.which("ffmpeg") else "film_essais.gif")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    print(f"{len(essais)} coques dans le journal -> {len(idx)} images à {fps} img/s -> {out}")

    # meilleure coque vue AVANT chaque image (sur tout le journal, pas seulement les images)
    scores = np.array([e["score"] for e in essais])
    meilleur_avant = np.maximum.accumulate(scores)
    i_meilleur = np.array([int(np.argmax(scores[:i + 1])) for i in idx])
    smin = np.percentile(scores[scores > -1e3], 5) if (scores > -1e3).any() else 0.0
    smax = scores.max()
    cmap = plt.get_cmap("RdYlGn")

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=120)
    lim_y = P.B_HORS_TOUT_MAX / 2 * 1.25
    cache = {}

    def formes(i):
        if i not in cache:
            try:
                cache[i] = contours_face(P.curseur_vers_valeurs(essais[i]["curseur"]))
            except Exception:
                cache[i] = None                  # géométrie impossible : image vide
        return cache[i]

    def image(k):
        i = idx[k]
        e = essais[i]
        ax.clear()
        ax.set_aspect("equal")
        ax.set_xlim(-lim_y, lim_y)
        ax.set_ylim(-0.12, 0.55)
        ax.axis("off")
        f = formes(i)
        if f is not None:
            sections, ailes_poly = f
            c = cmap(np.clip((e["score"] - smin) / max(smax - smin, 1e-9), 0, 1)) if e["score"] > -1e3 else (0.5, 0.5, 0.5, 1)
            ax.add_collection(PolyCollection(sections, facecolors=[c], edgecolors="k", linewidths=0.15, alpha=0.9))
            ax.add_collection(PolyCollection(ailes_poly, facecolors=["#3b6fb6"], edgecolors="k", linewidths=0.6))
        b = formes(i_meilleur[k])
        if b is not None:
            # contour du maître-bau + ailes de la meilleure coque vue jusqu'ici
            maitre = max(b[0], key=lambda r: np.ptp(r[:, 0]))
            for poly in [maitre] + b[1]:
                ax.plot(*np.vstack([poly, poly[:1]]).T, "k--", lw=0.8, alpha=0.6)
        valide = "invalide" if e["score"] <= -1e3 else f"score {e['score']:7.1f}"
        ax.set_title(f"essai {i + 1}/{len(essais)}   run {e['run']}  gén {e['gen']}   {valide}"
                     f"   (meilleur {meilleur_avant[i]:.1f})", fontsize=10, family="monospace")
        return []

    anim = animation.FuncAnimation(fig, image, frames=len(idx), blit=False)
    writer = animation.FFMpegWriter(fps=fps, bitrate=3000) if out.endswith(".mp4") else animation.PillowWriter(fps=fps)
    anim.save(out, writer=writer,
              progress_callback=lambda k, n: print(f"\r  image {k + 1}/{n}", end="", flush=True))
    print(f"\n-> {out}")


if __name__ == "__main__":
    main()
