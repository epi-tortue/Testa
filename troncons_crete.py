#!/usr/bin/env python3
"""D4mc à 4, 6 et 8 tronçons sur les optimums de phase 2, sans réoptimisation : marge de GZ
quand 25 % d'un seul tronçon de crête est plein d'eau -> <dossier optim>/TRONCONS_CRETE.md

    python3 troncons_crete.py [dossier optim ...]
"""
import os
import sys

from coque import params as P
from coque import sorties as S
from coque.evaluation import etats_degrades, evaluer, verdict

NS = (4, 6, 8)
CODES = ["C1", "C1-court", "C1-bas", "C5"]


def marges(code, val):
    """{n: (GZ min du pire tronçon, nom du tronçon, GZ min de chaque tronçon)} et GZ min D4m."""
    r = evaluer(code, val, fin=True)
    asm, e0 = r["asm"], r["e0"]
    d4m = min(verdict(et, 5.0)["gz_min"] for _, et in etats_degrades(asm, "D4m", e0))
    out, defaut = {}, P.TRONCONS_CRETE
    try:
        for n in NS:
            P.TRONCONS_CRETE = n
            vs = [(verdict(et, 5.0)["gz_min"], lib) for lib, et in etats_degrades(asm, "D4mc", e0)]
            g, lib = min(vs)
            out[n] = (g, lib, [x for x, _ in vs])
    finally:
        P.TRONCONS_CRETE = defaut
    return d4m, out


def main(dossiers):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    for dossier in dossiers:
        l = ["# Crête cloisonnée : D4mc à 4, 6 et 8 tronçons", "",
             f"Optimums de phase 2 ({os.path.basename(dossier)}), sans réoptimisation. Un seul tronçon contient "
             f"{P.EAU_D4_MOUSSE * 100:.0f} % de son volume en eau, à la gîte où cette eau pèse le plus ; on garde le pire "
             f"tronçon. GZ min = plus petit bras de redressement sur ]0°, 180°[ (KG + 1 cm). Seuil d'alerte "
             f"{P.ALERTE_D4_MOUSSE * 100:.0f} cm. Les cloisons sont supposées étanches et sans masse.", "",
             "| Concept | D4m (crête d'un bloc) | " + " | ".join(f"{n} tronçons (pire)" for n in NS) + " |",
             "|---|---:|" + "---:|" * len(NS)]
        detail = []
        for code in CODES:
            val = S.lire(os.path.join(dossier, f"valeurs_{code}.json"))
            if val is None:
                continue
            d4m, m = marges(code, val)
            l.append(f"| {code} | {d4m * 100:+.1f} cm | "
                     + " | ".join(f"{m[n][0] * 100:+.1f} cm ({m[n][1].split()[-1]})" for n in NS) + " |")
            for n in NS:
                detail.append(f"| {code} | {n} | " + " ; ".join(f"{x * 100:+.1f}" for x in m[n][2]) + " |")
            print(l[-1], flush=True)
        l += ["", "GZ min de chaque tronçon, tronçon 1 = x minimal (cm) :", "", "| Concept | Tronçons | GZ min |",
              "|---|---:|---|"] + detail + [""]
        S.texte(os.path.join(dossier, "TRONCONS_CRETE.md"), "\n".join(l))
        print("\n".join(l))


if __name__ == "__main__":
    main(sys.argv[1:] or [os.path.join(S.SORTIE, "optim")])
