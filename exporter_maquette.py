"""STL de la maquette : coque, crêtes interchangeables et plateaux d'une coque (C1 arrondi par défaut).

Fichiers en mm, à l'échelle 1:3 (et l'ensemble en grandeur réelle), repère du modèle : x de l'étrave vers
le tableau, y positif à tribord, z = 0 sous la quille. Crêtes et plateaux sont posés sur
le pont comme dans Testa (2 mm de jeu en grandeur réelle) ; une découpe par la coque garantit qu'ils ne la
recouvrent pas.

    python exporter_maquette.py [C1] [--valeurs FICHIER] [--sortie DOSSIER] [--echelle 3]
"""
import argparse
import json
import os
import sys

import numpy as np
import trimesh

from coque import sorties as S
from coque.concepts import CONCEPTS, Assemblage

CRETES = (0.160, 0.175, 0.220, 0.280)      # mêmes hauteurs que maquette.py (m, grandeur réelle)


def maillage(corps, facteur):
    m = trimesh.Trimesh(np.asarray(corps.v) * facteur, corps.f, process=True)
    m.fix_normals()
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("code", nargs="?", default="C1")
    ap.add_argument("--valeurs", default=os.path.join(S.SORTIE, "optim", "arrondi_C1.json"))
    ap.add_argument("--sortie", default=os.path.join(S.SORTIE, "optim", "stl_C1_arrondi"))
    ap.add_argument("--echelle", type=float, default=3.0)
    a = ap.parse_args()
    d = S.lire(a.valeurs)
    if d is None:
        sys.exit(f"{a.valeurs} introuvable")
    val = d.get("valeurs", d)
    os.makedirs(a.sortie, exist_ok=True)
    f_maq, f_reel = 1000.0 / a.echelle, 1000.0          # m -> mm
    ech = f"1-{a.echelle:g}"
    lignes, ecrits = [], []

    def ecrire(m, nom):
        p = os.path.join(a.sortie, nom)
        m.export(p)
        ecrits.append(p)
        b = m.bounds
        lignes.append(f"| `{nom}` | {'oui' if m.is_watertight else '**non**'} | {abs(m.volume) / 1000:.1f} | "
                      f"{b[1, 0] - b[0, 0]:.1f} × {b[1, 1] - b[0, 1]:.1f} × {b[1, 2] - b[0, 2]:.1f} |")

    def pieces(v, facteur):
        """Coque, crête et plateaux découpés par la coque (aucun recouvrement), en mm."""
        corps = {k.nom: k for k in Assemblage(CONCEPTS[a.code], v, fin=True).corps}
        coque = maillage(corps.pop("coque"), facteur)
        return coque, {n: maillage(k, facteur).difference(coque) for n, k in corps.items()}

    for h in CRETES:
        coque, autres = pieces({**val, "CRETE_HAUTEUR": h}, f_maq)
        ecrire(autres["crête"], f"crete_{h * 1000:.0f}mm_{ech}.stl")     # garde-fou : aucun recouvrement de la coque
        if h == CRETES[0]:                                                # coque et plateaux : indépendants de la crête
            ecrire(coque, f"coque_{ech}.stl")
            for n, m in autres.items():
                if n.startswith("plateau"):
                    ecrire(m, f"{n.replace(' ', '_').replace('â', 'a')}_{ech}.stl")
        if h == 0.220:
            ecrire(trimesh.util.concatenate([coque, *autres.values()]), f"ensemble_crete_220mm_{ech}.stl")
    coque, autres = pieces(val, f_reel)
    ecrire(trimesh.util.concatenate([coque, *autres.values()]),
           f"ensemble_crete_{val['CRETE_HAUTEUR'] * 1000:.0f}mm_1-1.stl")

    md = [f"# STL de la maquette : {a.code} arrondi",
          "",
          f"Cotes : `{os.path.relpath(a.valeurs)}`. Unité **mm**, échelle **1:{a.echelle:g}** (sauf `_1-1`, grandeur "
          "réelle). Repère du modèle : x le long de la coque depuis l'étrave, z = 0 sous la quille.",
          "",
          "- Crêtes et plateaux sont posés sur le pont comme dans Testa : leur dessous suit le pont bombé avec 2 mm de "
          "jeu en grandeur réelle (0,7 mm à 1:3), sans recouvrement. La hauteur de crête (16, 17,5, 22, 28 cm) est "
          "comptée depuis le sommet du pont ; l'encombrement en z inclut la descente du pont vers les extrémités.",
          "- Surfaces extérieures seulement : ni épaisseur de paroi, ni cloisons (la crête est à cloisonner en "
          "8 tronçons étanches), ni aileron, tuyères ou supports, qui ne sont pas maillés dans Testa.",
          "- Le lest, les batteries et le KG sont à respecter à l'échelle : voir MAQUETTE.md.",
          "",
          "| Fichier | Étanche | Volume (cm³) | Encombrement x × y × z (mm) |",
          "|---|---|---:|---|"] + lignes
    with open(os.path.join(a.sortie, "LISEZMOI.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
