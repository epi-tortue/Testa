"""Optimum nominal, version robuste (hypothèses prudentes), versions arrondies et variante sans tumblehome :
chacune évaluée sous les hypothèses nominales ET sous les hypothèses prudentes, cotes côte à côte.

    python comparer_robuste.py C1
    -> outputs/comparaison_concepts/optim/ROBUSTE_C1.md (+ .json)
"""
import argparse
import os
import sys
from concurrent.futures import ProcessPoolExecutor

from coque import params as P
from coque import sorties as S
from coque.concepts import CONCEPTS

HYP = {"nominales": {}, "prudentes": P.PRUDENT}


def _eval(a):
    code, val, mods = a
    from comparer_concepts import evaluer
    sauve = {k: getattr(P, k) for k in mods}
    try:
        for k, x in mods.items():
            setattr(P, k, x)
        r = evaluer(code, val, fin=True, phase2=True)
    finally:
        for k, x in sauve.items():
            setattr(P, k, x)
    ech = [c for c, d in r["degrades"].items() if not d["ok"]]
    elim = [c for c, d in r["degrades"].items() if not d["ok"] and d.get("eliminatoire", True)]
    return dict(score=r["score"], score_prop=r["score_prop"], go=bool(r["go"]), raison=r["raison"], echecs=ech,
                tout=bool(r["go"] and not elim), M=r["M"], KG=r["KG"], GZ_min=r["GZ_min"], GZ_min_tot=r["GZ_min_tot"],
                gite_10=r["gite_10"], gite_7=r["gite_7"], franc_bord=r["franc_bord"], v_utile=r["v_utile"],
                penalite_vent=r["penalite_vent"], production=r.get("production"), LOA=r["LOA"], largeur=r["largeur"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("code")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    code, R = a.code, S.SORTIE
    sources = [("Optimum nominal", os.path.join(R, "optim", f"valeurs_{code}.json")),
               ("Nominal arrondi", os.path.join(R, "optim", f"arrondi_{code}.json")),
               ("Version robuste", os.path.join(R, "optim_prudent", f"valeurs_{code}.json")),
               ("Robuste arrondie", os.path.join(R, "optim_prudent", f"arrondi_{code}.json")),
               ("Sans tumblehome (FLARE ≥ 0)", os.path.join(R, "optim_flare0", f"valeurs_{code}.json"))]
    vers = [(lib, S.lire(p)) for lib, p in sources if os.path.exists(p)]
    jobs = [(code, v, HYP[h]) for _, v in vers for h in HYP]
    with ProcessPoolExecutor(max_workers=min(len(jobs), 10)) as ex:
        out = list(ex.map(_eval, jobs))
    res = {lib: {h: out[2 * i + j] for j, h in enumerate(HYP)} for i, (lib, _) in enumerate(vers)}
    S.ecrire(os.path.join(R, "optim", f"robuste_{code}.json"), dict(resultats=res, valeurs=dict(vers)))

    libs = [lib for lib, _ in vers]
    ref = res[libs[0]]["nominales"]["score"]
    L = [f"# {code} : version nominale, version robuste, cotes arrondies", "",
         "Hypothèses **prudentes**, toutes à la fois : G 2 cm plus haut que prévu (`MARGE_KG` = 2 cm au lieu de 1), "
         "panneaux à 3 kg/m² (au lieu de 2), crête 20 % plus lourde (mousse et peau), Cd de fardage 1,4 (au lieu "
         "de 1,1). La **version robuste** est l'optimum de C1 réaffiné sous ces hypothèses, depuis l'optimum nominal. "
         "Chaque version est évaluée sous les deux jeux d'hypothèses ; « écart » = score pénalisé sous hypothèses "
         "nominales, comparé à l'optimum nominal.", "",
         "| Grandeur | " + " | ".join(libs) + " |", "|---|" + "---:|" * len(libs)]

    def ligne(nom, f):
        L.append(f"| {nom} | " + " | ".join(f(res[lib]) for lib in libs) + " |")

    def tenu(r):
        return "**oui**" if r["tout"] else "non (" + (r["raison"] or ", ".join(r["echecs"])) + ")"

    ligne("Score pénalisé, hypothèses nominales", lambda r: f"{r['nominales']['score']:.1f}")
    ligne("Écart à l'optimum nominal", lambda r: f"{r['nominales']['score'] - ref:+.1f} ({(r['nominales']['score'] - ref) / abs(ref) * 100:+.1f} %)")
    ligne("Score Testa brut, nominales", lambda r: f"{r['nominales']['score_prop']:.1f}")
    ligne("Tout tenu, hypothèses nominales", lambda r: tenu(r["nominales"]))
    ligne("Score pénalisé, hypothèses prudentes", lambda r: f"{r['prudentes']['score']:.1f}")
    ligne("Tout tenu, hypothèses prudentes", lambda r: tenu(r["prudentes"]))
    ligne("GZ min 90-170° (cm), nominales / prudentes",
          lambda r: f"{r['nominales']['GZ_min'] * 100:.2f} / {r['prudentes']['GZ_min'] * 100:.2f}")
    ligne("GZ min 0-180° (cm), nominales / prudentes",
          lambda r: f"{r['nominales']['GZ_min_tot'] * 100:.2f} / {r['prudentes']['GZ_min_tot'] * 100:.2f}")
    ligne("Gîte 10 m/s (°), nominales / prudentes", lambda r: f"{r['nominales']['gite_10']:.1f} / {r['prudentes']['gite_10']:.1f}")
    ligne("Gîte 7 m/s (°), nominales / prudentes", lambda r: f"{r['nominales']['gite_7']:.2f} / {r['prudentes']['gite_7']:.2f}")
    ligne("Franc-bord (cm), nominales / prudentes",
          lambda r: f"{r['nominales']['franc_bord'] * 100:.2f} / {r['prudentes']['franc_bord'] * 100:.2f}")
    ligne("V utile travers 10 m/s (m/s)", lambda r: f"{r['nominales']['v_utile']:.2f}")
    ligne("Pénalité vent (pts), nominales", lambda r: f"{r['nominales']['penalite_vent']:.1f}")
    ligne("Masse (kg), nominales", lambda r: f"{r['nominales']['M']:.1f}")
    ligne("KG (cm), nominales", lambda r: f"{r['nominales']['KG'] * 100:.1f}")
    ligne("LOA (m)", lambda r: f"{r['nominales']['LOA']:.3f}")
    ligne("Largeur hors-tout (m)", lambda r: f"{r['nominales']['largeur']:.3f}")
    L += ["", "Cotes :", "", "| Variable | " + " | ".join(libs) + " |", "|---|" + "---:|" * len(libs)]
    vals = dict(vers)
    for k in CONCEPTS[code].variables:
        L.append(f"| `{k}` | " + " | ".join(f"{vals[lib][k]:.4f}" for lib in libs) + " |")
    L.append("")
    S.texte(os.path.join(R, "optim", f"ROBUSTE_{code}.md"), "\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
