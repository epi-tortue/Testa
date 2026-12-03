"""Détail des critères perdus dans l'étude de sensibilité, pour les concepts à crête.

Pour chaque hypothèse où une coque à crête perd un critère (sensibilite_phase*.json), réévalue la coque figée et
donne, pour chaque critère de l'état intact : valeur de base, valeur sous l'hypothèse, seuil, dépassement.
Sépare le redressement (GZ, GM0, aire, cas dégradés) de la gîte, du franc-bord et de la largeur.

    python sensibilite_criteres.py            ->  outputs/comparaison_concepts/SENSIBILITE_CRITERES.md (+ .json)
"""
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import comparer_concepts as CC
from coque import params as P
from coque import sorties as S

CRETES = ("C1", "C1-bas", "C1-court", "C5")
HUIT = {"TRONCONS_CRETE": 8, "CLOISONS_CRETE": 8}
FAMILLE = {"GZ_min [90°,170°] (KG+1cm)": "redressement", "GZ_min ]0°,180°[ (KG+1cm)": "redressement",
           "GM0 (KG+1cm)": "redressement", "aire GZ 0-60°": "redressement"}


def famille(nom):
    if nom in FAMILLE:
        return "redressement"
    if nom.startswith("gîte"):
        return "gîte"
    if nom == "franc-bord":
        return "franc-bord"
    if nom.startswith("largeur"):
        return "largeur"
    return "autre"


def _eval(a):
    lib, mods, code, val, fixes = a
    sauve = {k: getattr(P, k) for k in {**mods, **fixes}}
    try:
        for k, f in mods.items():
            setattr(P, k, f if isinstance(f, bool) else sauve[k] * f)
        for k, f in fixes.items():                   # valeurs absolues (crête en 8 tronçons)
            setattr(P, k, f)
        r = CC.evaluer(code, val, fin=True, phase2=True)
    finally:
        for k, x in sauve.items():
            setattr(P, k, x)
    ct = [dict(nom=n, x=float(x), seuil=float(s), sens=sens, unite=u, echelle=float(f))
          for n, x, s, sens, _, u, f in r["contraintes"]]
    deg = {c: dict(ok=bool(d["ok"]), gz=float(d["gz_min"])) for c, d in r.get("degrades", {}).items()}
    return dict(contraintes=ct, raison=r["raison"], GZ_min_tot=r.get("GZ_min_tot"), KG=r.get("KG"), M=r.get("M"),
                n_echecs=r.get("n_echecs"), degrades=deg)


def depasse(c):
    """Dépassement (> 0 = critère perdu), dans l'unité d'affichage."""
    d = (c["seuil"] - c["x"]) if c["sens"] == ">=" else (c["x"] - c["seuil"])
    return d * c["echelle"]


def main():
    hyp = dict(CC.HYPOTHESES)
    jobs = []
    for ph, dossier, pre in (("phase1", S.SORTIE, "concept_"), ("phase2", S.OPTIM, "optim_")):
        sens = S.lire(os.path.join(S.SORTIE, f"sensibilite_{ph}.json"))
        rs = {r["code"]: r for r in (CC.charger() if ph == "phase1" else CC.charger(S.OPTIM, "optim_"))}
        perdus = sorted({(lib, c) for lib, d in sens.items() for c, x in d.items() if c in CRETES and not x["ok"]},
                        key=lambda t: (list(sens).index(t[0]), CRETES.index(t[1])))
        for c in sorted({c for _, c in perdus}, key=CRETES.index):
            jobs.append((ph, "base", {}, c, rs[c]["valeurs"], {}))
        jobs += [(ph, lib, hyp[lib], c, rs[c]["valeurs"], {}) for lib, c in perdus]
        if ph == "phase2":                           # même chose, crête en 8 tronçons, cloisons pesées
            jobs += [("phase2_8", lib, m, c, v, HUIT) for (p0, lib, m, c, v, _f) in list(jobs) if p0 == "phase2"]
    with ProcessPoolExecutor() as ex:
        out = list(ex.map(_eval, [j[1:] for j in jobs]))
    res = {}
    for (ph, lib, _, c, _, _), r in zip(jobs, out):
        res.setdefault(ph, {}).setdefault(lib, {})[c] = r
    S.ecrire(os.path.join(S.SORTIE, "sensibilite_criteres.json"), res)

    ORDRE = ("redressement", "gîte", "franc-bord", "largeur", "autre")
    L = ["# Sensibilité : critères perdus par les concepts à crête", "",
         "Coques figées, réévaluées sur le maillage complet avec KG + 1 cm (comme dans les optimisations). "
         "« Dépassement » : de combien la valeur passe du mauvais côté du seuil (seuil effectif, marges de calcul comprises). "
         "Familles : **redressement** = critères de GZ, GM0 et aire sous la courbe ; **gîte** = gîte statique sous le vent ; "
         "**franc-bord** ; **largeur** = largeur hors-tout. « GZ min ]0°,180°[ » > 0 : le bateau se redresse encore "
         "depuis n'importe quelle gîte. Cas dégradés : seuls ceux qui échouent **sous l'hypothèse et pas à la base** sont "
         "listés (D4m échoue déjà à la base, c'est un test extrême ; D4m et D4mc ne sont jamais éliminatoires).", ""]
    synth = {}
    for ph, titre in (("phase1", "Candidats de la phase 1"), ("phase2", "Optimums de la phase 2")):
        if ph not in res:
            continue
        L += [f"## {titre}", "",
              "| Hypothèse | Concept | Famille | Critère | Base | Hypothèse | Seuil | Dépassement | GZ min ]0°,180°[ | Cas dégradés nouveaux |",
              "|---|---|---|---|---:|---:|---:|---:|---:|---|"]
        base = res[ph].get("base", {})
        for lib, d in res[ph].items():
            if lib == "base":
                continue
            for c, r in d.items():
                b = {x["nom"]: x for x in base[c]["contraintes"]}
                perdus = [x for x in r["contraintes"] if depasse(x) > 1e-9]
                ech0 = {k for k, v in base[c]["degrades"].items() if not v["ok"]}
                ech = [k for k, v in r["degrades"].items() if not v["ok"] and k not in ech0]
                for i, x in enumerate(sorted(perdus, key=lambda x: ORDRE.index(famille(x["nom"])))):
                    f = x["echelle"]
                    s = synth.setdefault((ph, lib, famille(x["nom"]), x["nom"], x["unite"]), [])
                    s.append(depasse(x))
                    L.append(f"| {lib if i == 0 else ''} | {c if i == 0 else ''} | **{famille(x['nom'])}** | {x['nom']} | "
                             f"{b[x['nom']]['x'] * f:.2f} | {x['x'] * f:.2f} | {x['seuil'] * f:.2f} | "
                             f"**{depasse(x):.2f} {x['unite']}** | "
                             + (f"{r['GZ_min_tot'] * 100:+.1f} cm | " if i == 0 else "| ")
                             + ((", ".join(ech) or "aucun") if i == 0 else "") + " |")
        L.append("")
    L += ["## Synthèse par famille (optimums de la phase 2)", "",
          "| Famille | Critère | Hypothèse | Dépassement (min à max sur les crêtes concernées) |", "|---|---|---|---|"]
    for (ph, lib, fam, nom, u), v in sorted(synth.items(), key=lambda t: (ORDRE.index(t[0][2]), t[0][3], -max(t[1]))):
        if ph == "phase2":
            L.append(f"| {fam} | {nom} | {lib} | {min(v):.2f} à {max(v):.2f} {u} ({len(v)} concept{'s' if len(v) > 1 else ''}) |")
    fams = {k[2] for k in synth}
    L += ["", "Familles jamais touchées : " + (", ".join(f for f in ORDRE[:4] if f not in fams) or "aucune") + ".", ""]
    if "phase2_8" in res:
        L += ["## Crête noyée (D4mc) : 4 tronçons comme dans l'étude, 8 tronçons comme à construire", "",
              "Optimums de la phase 2. GZ min du pire tronçon à 25 % d'eau (KG + 1 cm) ; 8 tronçons avec la masse "
              f"des 7 cloisons. Seuil d'alerte {P.ALERTE_D4_MOUSSE * 100:.0f} cm ; test extrême, non éliminatoire.", "",
              "| Hypothèse | " + " | ".join(f"{c} 4 tr. | {c} 8 tr." for c in CRETES) + " |",
              "|---|" + "---:|" * (2 * len(CRETES))]
        for lib, d in res["phase2"].items():
            cel = []
            for c in CRETES:
                if c not in d:
                    cel += ["", ""]
                    continue
                for r in (d[c], res["phase2_8"][lib][c]):
                    g = r["degrades"]["D4mc"]["gz"] * 100
                    cel.append(f"{g:+.1f}" + ("" if r["degrades"]["D4mc"]["ok"] else " ÉCHEC")
                               + (" (alerte)" if r["degrades"]["D4mc"]["ok"] and g < P.ALERTE_D4_MOUSSE * 100 else ""))
            L.append(f"| {lib} | " + " | ".join(cel) + " |")
        L.append("")
    p = os.path.join(S.SORTIE, "SENSIBILITE_CRITERES.md")
    with open(p, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    sys.exit(main())
