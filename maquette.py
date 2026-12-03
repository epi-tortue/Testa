#!/usr/bin/env python3
"""Prédictions Testa pour la maquette 1:3 de validation du redressement : une coque, quatre crêtes
interchangeables (16 cm sous la limite de redressement prédite, 17,5 cm en option, 22 cm, 28 cm), crête en
CLOISONS tronçons étanches (masse des cloisons comptée). Pour chaque crête : courbe GZ à l'échelle 1:3,
se redresse ou non, et les cas de panne testables en piscine (D4mc, D5, D7, D8).

    python3 maquette.py C1 [--dossier outputs/comparaison_concepts/optim]
    -> <dossier>/maquette_<code>/MAQUETTE.md, gz_*.png, gz_maquette.csv
"""
import argparse
import csv
import math
import os
import sys

import numpy as np

from coque import params as P
from coque import sorties as S
from coque.evaluation import CAS, evaluer
from coque.figures import COUL_CAS, ENCRE, ENCRE2, axe_gz, plt, sauver

ECH = 3.0                         # échelle géométrique ; masses / ECH**3
CAS_PISCINE = ("D4mc", "D5", "D7", "D8")
CLOISONS = 8
CRETES = [(0.16, "basse"), (0.175, "basse, option"), (0.22, "optimum"), (0.28, "haute")]
ERREURS_KG = (-0.02, -0.015, -0.01, -0.005, 0.0, 0.005, 0.01, 0.015, 0.02)   # KG réel - KG prédit, grandeur nature [m]
PAS_SCAN = 0.01


def evaluer_crete(code, val, h, degrades=False):
    return evaluer(code, {**val, "CRETE_HAUTEUR": h}, fin=True, phase2=degrades)


def limite_redressement(code, val):
    """(hauteur mini de crête qui se redresse encore, balayage [(h, ok, GZ min)]). Balayage au cm puis
    dichotomie au mm entre le dernier échec et le premier succès."""
    scan = []
    for h in np.arange(0.06, 0.30 + 1e-9, PAS_SCAN):
        r = evaluer_crete(code, val, float(h))
        ok = bool(r.get("valide") and r["intact"]["ok"]) if "intact" in r else False
        scan.append((float(h), ok, r.get("GZ_min_tot", float("nan"))))
        print(f"  crête {h * 100:4.0f} cm : {'se redresse' if ok else 'NE se redresse PAS'}  "
              f"GZ min {scan[-1][2] * 100:+.2f} cm  {r.get('raison', '')[:60]}", flush=True)
    ko = [h for h, ok, _ in scan if not ok]
    oks = [h for h, ok, _ in scan if ok and (not ko or h > max(ko))]
    if not ko or not oks:
        return None, scan
    a, b = max(ko), min(oks)
    while b - a > 0.001:
        m = (a + b) / 2
        r = evaluer_crete(code, val, m)
        a, b = (a, m) if r.get("intact", {}).get("ok") else (m, b)
    return b, scan


def limite_dkg(code, val, dkg, lo=0.08, hi=0.30):
    """Hauteur de crête limite de redressement si le KG réel vaut KG prédit + dkg (dichotomie au mm)."""
    sauve = P.MARGE_KG
    P.MARGE_KG = dkg
    try:
        ok = lambda h: bool(evaluer_crete(code, val, h).get("intact", {}).get("ok"))
        if ok(lo):
            return lo
        if not ok(hi):
            return None
        while hi - lo > 0.001:
            m = (lo + hi) / 2
            lo, hi = (lo, m) if ok(m) else (m, hi)
        return hi
    finally:
        P.MARGE_KG = sauve


def courbes(v):
    """[(bord, phi, GZ)] du verdict : tribord, et bâbord si le cas n'est pas symétrique."""
    d, g = v["bras"]
    out = [("tribord", d.points())]
    if g is not d:
        out.append(("bâbord", g.points()))
    return out


def fmt_stables(v):
    return ", ".join(f"{a:+.0f}°" for a in v["stables"]) or "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("code")
    ap.add_argument("--dossier", default=os.path.join(S.SORTIE, "optim"))
    ap.add_argument("--valeurs", help="fichier de valeurs (sinon valeurs_<code>.json du dossier), ex. cotes arrondies")
    ap.add_argument("--nom", help="suffixe du dossier de sortie : maquette_<code>_<nom>")
    ap.add_argument("--libelle", help="description de la coque en tête du rapport")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    P.MARGE_KG = 0.0                                  # prédiction nominale : KG tel que construit
    P.CLOISONS_CRETE = P.TRONCONS_CRETE = CLOISONS
    val = S.lire(a.valeurs or os.path.join(a.dossier, f"valeurs_{a.code}.json"))
    out = os.path.join(a.dossier, f"maquette_{a.code}" + (f"_{a.nom}" if a.nom else ""))
    libelle = a.libelle or f"optimum de phase 2 de {a.code} ({os.path.basename(a.dossier)})"
    os.makedirs(out, exist_ok=True)

    h_lim, scan = limite_redressement(a.code, val)
    lim_kg = [(dkg, limite_dkg(a.code, val, dkg)) for dkg in ERREURS_KG]
    for dkg, h in lim_kg:
        print(f"  KG {dkg * 100:+.1f} cm : crête limite {h * 100 if h else float('nan'):.1f} cm", flush=True)
    cretes = [h for h, _ in CRETES]
    nom = dict(CRETES)
    res = {}
    for h in cretes:
        r = evaluer_crete(a.code, val, h, degrades=True)
        res[h] = r
        print(f"crête {h * 100:.1f} cm : se redresse={r['intact']['ok']}  " + "  ".join(
            f"{c}:{'OK' if r['degrades'][c]['ok'] else 'ÉCHEC'} {r['degrades'][c]['gz_min'] * 100:+.1f}"
            for c in CAS_PISCINE if c in r["degrades"]), flush=True)

    # ---- CSV des courbes à l'échelle 1:3
    with open(os.path.join(out, "gz_maquette.csv"), "w", newline="", encoding="utf8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["crete_hauteur_1_1_cm", "crete_hauteur_1_3_cm", "cas", "gite_vers", "phi_deg", "GZ_1_3_mm"])
        for h, r in res.items():
            for cas, v in [("intact", r["intact"])] + [(c, r["degrades"][c]) for c in CAS_PISCINE if c in r["degrades"]]:
                for bord, pts in courbes(v):
                    for phi, gz in pts:
                        w.writerow([f"{h * 100:.1f}", f"{h * 100 / ECH:.2f}", cas, bord, f"{phi:.1f}", f"{gz * 1000 / ECH:.2f}"])

    # ---- figures
    fig, ax = plt.subplots(figsize=(7.5, 4))
    for h, st in zip(cretes, [":", "-.", "-", "--"]):
        pts = res[h]["intact"]["bras"][0].points()
        ax.plot(pts[:, 0], pts[:, 1] * 1000 / ECH, st, color=ENCRE, lw=2,
                label=f"crête {nom[h]} {h * 100:.1f} cm (maquette {h * 100 / ECH:.1f} cm)")
    axe_gz(ax)
    ax.set(xlabel="gîte (°)", ylabel="GZ maquette 1:3 (mm)", title=f"{a.code} : maquette 1:3, intact, crêtes interchangeables")
    ax.grid(True, lw=0.5)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3, fontsize=8)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, fontsize=8)
    sauver(fig, os.path.join(out, "gz_intact_cretes.png"))
    for h in cretes:
        r = res[h]
        fig, ax = plt.subplots(figsize=(7.5, 4))
        pts = r["intact"]["bras"][0].points()
        ax.plot(pts[:, 0], pts[:, 1] * 1000 / ECH, color=ENCRE, lw=2, label="intact")
        for c in CAS_PISCINE:
            if c not in r["degrades"]:
                continue
            for bord, p in courbes(r["degrades"][c]):
                ax.plot(p[:, 0], p[:, 1] * 1000 / ECH, "-" if bord == "tribord" else "--", color=COUL_CAS[c], lw=1.5,
                        label=f"{c}" + ("" if len(courbes(r["degrades"][c])) == 1 else f", gîte vers {bord}"))
        axe_gz(ax)
        ax.set(xlabel="gîte (°)", ylabel="GZ maquette 1:3 (mm)",
               title=f"{a.code}, crête {h * 100:.1f} cm (maquette {h * 100 / ECH:.1f} cm) : intact et pannes testables")
        ax.grid(True, lw=0.5)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), fontsize=8, ncol=3)
        sauver(fig, os.path.join(out, f"gz_crete_{h * 1000:.0f}mm.png"))

    # ---- rapport
    m_cl = sum(m.mass_kg for m in res[0.22]["asm"].masses if m.name.startswith("cloison"))
    l = [f"# Maquette 1:3 de validation du redressement : {a.code}", "",
         f"Coque : {libelle}, lest et aménagement inchangés ; seule "
         f"la hauteur de crête change (crêtes interchangeables). Crête en {CLOISONS} tronçons étanches, masse des "
         f"{CLOISONS - 1} cloisons comptée ({m_cl:.2f} kg en grandeur réelle pour la crête de 22 cm).", "",
         "**Prédictions nominales** : KG tel que construit, sans la marge de 1 cm des optimisations. La maquette doit "
         "mesurer son KG réel (essai d'inclinaison ou bascule) et corriger la prédiction : "
         "GZ corrigé = GZ prédit − (KG mesuré − KG prédit) × sin(gîte).", "",
         f"Masses données pour l'eau de mer ({P.RHO_EAU:.0f} kg/m³). En eau douce, toutes les masses sont à "
         f"multiplier par {1000 / P.RHO_EAU:.3f} (ligne « eau douce ») : les GZ prédits restent alors valables.", "",
         "Échelle 1:3 : longueurs et GZ / 3, masses / 27, moments / 81. L'hydrostatique (redressement, équilibres) "
         "se transpose exactement ; seuls les effets dynamiques (vagues, roulis) ne se transposent pas.", "",
         "## Limite de redressement prédite", ""]
    if h_lim:
        l += [f"Avec le KG prédit, hauteur de crête minimale qui se redresse encore : **{h_lim * 100:.1f} cm** (maquette "
              f"{h_lim * 100 / ECH:.1f} cm).", ""]
    else:
        l += ["Pas de limite trouvée entre 6 et 30 cm avec le KG prédit.", ""]
    l += ["### La limite dépend du G réel", "",
          "Un G plus haut que prévu relève la crête limite. Mesurer le KG de la maquette (avec la crête montée) et lire "
          "la limite dans ce tableau ; une crête nettement sous la limite ne doit pas se redresser, une crête nettement "
          "au-dessus doit se redresser. Écart de KG mesuré moins prédit, grandeur nature et maquette :", "",
          "| Erreur de KG 1:1 (cm) | Erreur de KG maquette (mm) | Crête limite 1:1 (cm) | Crête limite maquette (cm) | "
          "16 cm | 17,5 cm |", "|---:|---:|---:|---:|---|---|"]
    for dkg, h in lim_kg:
        f = lambda hc: "-" if h is None else ("se redresse" if hc >= h else "**ne se redresse pas**")
        l.append(f"| {dkg * 100:+.1f} | {dkg * 1000 / ECH:+.1f} | " + (f"{h * 100:.1f} | {h * 100 / ECH:.2f}" if h else "> 30 | -")
                 + f" | {f(0.16)} | {f(0.175)} |")
    l += ["", f"La crête basse de **16 cm** (maquette {16 / ECH:.1f} cm) est la crête de validation : elle reste sous la "
          "limite tant que le G réel n'est pas plus bas que prévu de plus de "
          + next((f"{-dkg * 100:.1f} cm" for dkg, h in sorted(lim_kg, reverse=True) if h is not None and h <= 0.16), "2 cm")
          + " (en grandeur réelle). La crête de 17,5 cm est une **option** : trop près de la limite (environ "
          f"{(0.175 - h_lim) * 1000 / ECH:+.1f} mm sur la maquette), son résultat dépend surtout de l'erreur sur G.", "",
          "Balayage de la hauteur de crête avec le KG prédit :", ""]
    l += ["| Crête 1:1 (cm) | Crête 1:3 (cm) | Se redresse | GZ min ]0°,180°[ 1:3 (mm) |", "|---:|---:|---|---:|"]
    l += [f"| {h * 100:.0f} | {h * 100 / ECH:.1f} | {'oui' if ok else 'non'} | {g * 1000 / ECH:+.1f} |" for h, ok, g in scan]
    l += ["", "## Prédictions par crête", "",
          "| Grandeur | " + " | ".join(f"crête {h * 100:.1f} cm (1:3 : {h * 100 / ECH:.1f} cm)" for h in cretes) + " |",
          "|---|" + "---:|" * len(cretes)]

    def ligne(lib, f):
        l.append(f"| {lib} | " + " | ".join(f(res[h]) for h in cretes) + " |")
    ligne("Masse maquette (g)", lambda r: f"{r['M'] * 1000 / ECH ** 3:.0f}")
    ligne("Masse maquette en eau douce (g)", lambda r: f"{r['M'] * 1000 / ECH ** 3 * 1000 / P.RHO_EAU:.0f}")
    ligne("dont lest (g)", lambda r: f"{r['valeurs']['LEST'] * 1000 / ECH ** 3:.0f}")
    ligne("KG maquette (mm)", lambda r: f"{r['KG'] * 1000 / ECH:.1f}")
    ligne("Tirant d'eau coque (mm)", lambda r: f"{r['T'] * 1000 / ECH:.1f}")
    ligne("GM0 (mm)", lambda r: f"{r['GM0'] * 1000 / ECH:.1f}")
    ligne("GZ max (mm) à (°)", lambda r: f"{r['GZ_max'] * 1000 / ECH:.1f} à {r['phi_GZmax']:.0f}")
    ligne("AVS (°)", lambda r: f"{r['intact']['AVS']:.0f}")
    ligne("GZ min ]0°,180°[ (mm)", lambda r: f"{r['GZ_min_tot'] * 1000 / ECH:+.1f}")
    ligne("**Se redresse (intact)**", lambda r: "**oui**" if r["intact"]["ok"] else
          f"**non** (équilibres stables {fmt_stables(r['intact'])})")
    for c in CAS_PISCINE:
        def cel(r, c=c):
            v = r["degrades"].get(c)
            if v is None:
                return "-"
            gite = f", gîte d'équilibre {fmt_stables(v)}" if c in ("D7", "D8") or not v["ok"] else ""
            return f"{'OK' if v['ok'] else 'ÉCHEC'}, GZ min {v['gz_min'] * 1000 / ECH:+.1f} mm{gite}"
        lib = (f"D4mc Crête cloisonnée en {CLOISONS} : {P.EAU_D4_MOUSSE * 100:.0f} % d'eau dans un tronçon"
               if c == "D4mc" else f"{c} {CAS[c]}")
        ligne(lib, cel)
    ligne("D4mc : eau à mettre dans le tronçon (g, 1:3)", lambda r: f"{(r['degrades']['D4mc']['M'] - r['M']) * 1000 / ECH ** 3:.0f}"
          f" ({r['degrades']['D4mc']['volume']})")
    ligne("D5 : masse à poser sur le pont (g, 1:3)", lambda r: f"{P.FOULING_FRAC * r['M'] * 1000 / ECH ** 3:.0f}")
    l += ["", "Cas testables en piscine :", "",
          f"- **D4mc** : {P.EAU_D4_MOUSSE * 100:.0f} % du volume d'un seul tronçon rempli d'eau (le pire, indiqué ; sur la "
          "maquette, remplir réellement ce tronçon ou y fixer la même masse d'eau en sac souple, qui doit pouvoir se "
          "déplacer dans le tronçon).",
          f"- **D5** : {P.FOULING_FRAC * 100:.0f} % de la masse posé sur le pont (centre des panneaux).",
          f"- **D7** : lest décalé latéralement de {P.DECALAGE_LEST * 100:.0f} cm grandeur réelle, soit "
          f"{P.DECALAGE_LEST * 100 / ECH:.1f} cm sur la maquette : mesurer la gîte d'équilibre.",
          "- Pour un cas dissymétrique (D7, D8), « OK » signifie un seul équilibre stable, à moins de 20° ; le GZ min "
          "est celui du côté le plus faible et peut être négatif sans chavirage durable (le bateau revient par l'autre bord).",
          "- **D8** : plateau tribord démonté (avec ses panneaux) : mesurer la gîte d'équilibre et le redressement.", "",
          "À mesurer sur la maquette, pour chaque crête et chaque cas : se redresse ou non depuis le chavirage complet "
          "(180°), gîte(s) d'équilibre, et si possible la courbe GZ (moment de redressement mesuré à gîte imposée / "
          "poids). Courbes prédites : gz_intact_cretes.png, gz_crete_*mm.png ; valeurs : gz_maquette.csv (GZ en mm à "
          "l'échelle 1:3).", ""]
    S.texte(os.path.join(out, "MAQUETTE.md"), "\n".join(l))
    print("\n".join(l))


if __name__ == "__main__":
    main()
