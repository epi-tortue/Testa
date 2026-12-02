#!/usr/bin/env python3
"""Régénère toutes les figures de docs/img/ et les blocs automatiques des pages de docs/.

    python3 docs/generer_figures.py

Source : outputs/comparaison_concepts/ si présent (il est alors recopié, allégé, dans docs/donnees/,
qui est commité), sinon docs/donnees/. Les blocs <!-- auto:nom --> ... <!-- fin --> des pages sont
réécrits ; le texte hors de ces blocs n'est jamais modifié.
"""
import glob
import os
import re
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ICI))

import numpy as np
from coque import figures as F
from coque import params as P
from coque import sorties as S
from coque.concepts import CONCEPTS, REF, AILES_REF, Assemblage
from coque.evaluation import CAS, evaluer, etats_degrades, verdict

IMG, DON = os.path.join(ICI, "img"), os.path.join(ICI, "donnees")


def recopier():
    """outputs/ -> docs/donnees/ (JSON seulement)."""
    for src in glob.glob(os.path.join(S.SORTIE, "*.json")) + glob.glob(os.path.join(S.SORTIE, "optim*", "*.json")):
        rel = os.path.relpath(src, S.SORTIE)
        S.ecrire(os.path.join(DON, rel), S.lire(src))


def charger(prefixe, dossier=DON):
    return [d for d in (S.lire(os.path.join(dossier, f"{prefixe}{c}.json")) for c in F.ORDRE) if d]


def img(n):
    return os.path.join(IMG, n + ".png")


def entete(*fichiers):
    l = []
    for f, t in fichiers:
        d = S.lire(os.path.join(DON, f))
        if d:
            par = [f"{k} = {d[k]}" for k in ("graine", "n_sobol", "budget_affinage", "departs", "budget") if k in d]
            l.append(f"> **{t}** : calculé le {d['date']}, commit `{d['commit']}`" + (f", {', '.join(par)}" if par else "") + ".")
    return "\n>\n".join(l)


def bilan(r):
    s = "| Contrainte | Valeur | Seuil | Marge |\n|---|---:|---:|---:|\n"
    return s + "\n".join(f"| {c['nom']} | {c['valeur']:.2f} | {c['sens']} {c['seuil']:.2f} | {c['marge']:+.2f} {c['unite']} |"
                         for c in r["contraintes"])


def variables(a, b):
    s = "| Variable | Avant | Après | Bornes | |\n|---|---:|---:|---|---|\n"
    for k, (lo, hi) in CONCEPTS[b["code"]].variables.items():
        but = any(x.startswith(k + " ") for x in b["butees"])
        s += f"| `{k}` | {a['valeurs'][k]:.4g} | {b['valeurs'][k]:.4g} | {lo:g} à {hi:g} | {'**butée**' if but else ''} |\n"
    return s


def cotes(r):
    from comparer_concepts import SANS_ECHELLE
    v = r["valeurs"]
    s = "| Cote | Grandeur nature | Maquette 1:3 |\n|---|---:|---:|\n"
    for k, x in v.items():
        if k != "LEST":
            s += f"| `{k}` | {x:.3f} | {x if k in SANS_ECHELLE else x / 3:.3f}{' (sans échelle)' if k in SANS_ECHELLE else ' m'} |\n"
    for n, x, e, u in (("Longueur hors-tout (réserve antennes comprise)", r["LOA"], 3, "m"), ("Largeur hors-tout", r["largeur"], 3, "m"),
                       ("Tirant d'eau", r["T"], 3, "m"), ("Franc-bord", r["franc_bord"], 3, "m"), ("Masse totale", r["M"], 27, "kg"),
                       ("KG (hauteur de G au-dessus de la quille)", r["KG"], 3, "m"), ("LCG (G depuis l'étrave)", r["LCG"], 3, "m"),
                       ("Écart des tuyères", P.ECART_MOTEURS, 3, "m")):
        s += f"| {n} | {x:.3f} {u} | {x / e:.4f} {u} |\n"
    s += "\n| Masse | kg (réel) | g (1:3) | x (m, réel) | z (m, réel) |\n|---|---:|---:|---:|---:|\n"
    for m in r["masses"]:
        s += f"| {m['nom']} | {m['kg']:.2f} | {m['kg'] * 1000 / 27:.0f} | {m['x']:.3f} | {m['z']:.3f} |\n"
    return s


def hypotheses():
    """Toutes les hypothèses numériques de params.py, avec leur commentaire."""
    src = open(os.path.join(S.RACINE, "coque", "params.py"), encoding="utf8").read()
    s = "| Paramètre | Valeur | Commentaire (source ou « à caler ») |\n|---|---:|---|\n"
    for ligne in src.splitlines():
        m = re.match(r"^([A-Z][A-Z0-9_]+(?:, [A-Z0-9_]+)*)\s*=\s*([^#]+?)\s*#\s*(.+)$", ligne)
        if m and m.group(1) not in ("PLAGE_CP", "PLAGE_CB"):
            val = ", ".join(f"{getattr(P, n):.4g}" if isinstance(getattr(P, n), float) else str(getattr(P, n))
                            for n in m.group(1).split(", "))
            s += f"| `{m.group(1)}` | {val} | {re.sub(r'  +', ' ', m.group(3)).replace('|', '/')} |\n"
    return s


def sens_tableau(d):
    codes = [c for c in F.ORDRE if c in d["base"]]
    s = "| Hypothèse | " + " | ".join(codes) + " | Ordre (GO et tous cas tenus) |\n|---|" + "---:|" * len(codes) + "---|\n"
    for h, x in d.items():
        ok = sorted((c for c in codes if x[c]["ok"]), key=lambda c: -x[c]["score_prop"])
        cel = [f"{x[c]['score_prop']:.0f}" + ("" if x[c]["ok"] else (" (NO-GO)" if not x[c]["go"] else f" ({x[c]['n_echecs']} éch.)"))
               for c in codes]
        s += f"| {h} | " + " | ".join(cel) + f" | {' > '.join(ok) or 'aucun'} |\n"
    return s


def blocs_pages(b):
    for p in glob.glob(os.path.join(ICI, "*.md")):
        t = open(p, encoding="utf8").read()
        n = re.sub(r"<!-- auto:([\w.-]+) -->.*?<!-- fin -->",
                   lambda m: f"<!-- auto:{m.group(1)} -->\n{b[m.group(1)].rstrip()}\n<!-- fin -->" if m.group(1) in b else m.group(0),
                   t, flags=re.S)
        if n != t:
            S.texte(p, n)


def main():
    if os.path.exists(os.path.join(S.SORTIE, "selection.json")):
        recopier()
    r1, r2 = charger("concept_"), charger("optim_", os.path.join(DON, "optim"))
    av = {r["code"]: r for r in r1}
    b = {"entete1": entete(("provenance.json", "Phase 1")),
         "entete2": entete(("provenance.json", "Phase 1"), ("optim/recommandation.json", "Phase 2 (fin)")),
         "hypotheses": hypotheses()}

    # principes : R0 de référence à 60°, flottaison retournée large (R0, trous bouchés) contre étroite
    x = {**REF, **AILES_REF}
    ref = evaluer("R0", x, degrades=True)
    F.schema_gz(S.serialiser(ref), img("principe_gz60"))
    xm = ref["asm"].coque.X_MAITRE * ref["asm"].coque.L_COQUE
    et1 = etats_degrades(ref["asm"], "D1", ref["e0"])[0][1]
    piege = max(verdict(et1)["stables"], key=abs)          # position où il reste coincé
    d1 = et1.equilibre(piege, (), 0.0, -0.3)
    rec = S.lire(os.path.join(DON, "optim", "recommandation.json"))
    e = next((r for r in r2 if rec and r["code"] == rec["code"]), None) or av["C2"]
    F.large_etroit(dict(section=S.section(ref["asm"], d1, xm), titre=f"R0 de référence, trous bouchés, {abs(piege):.0f}°"),
                   dict(section=e["coupes"]["retourne"], titre=f"{e['code']} retourné", code=e["code"]), img("flottaison_large_etroite"))

    # phase 1
    F.gz_superposees(r1, img("gz_intact"))
    F.heatmap(r1, img("heatmap_cas"))
    for r in r1:
        F.coupes(r, img(f"coupes_{r['code']}"))
        F.gz_degrades(r, img(f"gz_degrades_{r['code']}"))
    F.barres(r1, img("barres_energie"), [("production", "Production (Wh/jour)", 1, ".0f"), ("E_Wh_km", "Consommation (Wh/km)", 1, ".2f"),
                                         ("score_prop", "Score Testa (km/jour)", 1, ".0f")], "Bilan énergie")
    F.barres(r1, img("barres_vent_masse"), [("F_lat", "Force latérale sous 10 m/s (N)", 1, ".0f"), ("derive_deg", "Dérive estimée (°)", 1, ".0f"),
                                            ("gite_10", "Gîte sous 10 m/s (°)", 1, ".1f"), ("M", "Masse totale (kg)", 1, ".1f")], "Vent et masse")
    b["tableau1"] = S.tableau_transpose(r1)
    b["selection"] = "\n".join(f"- {x}" for x in S.lire(os.path.join(DON, "selection.json"))["explications"])
    s = "| Concept | Tirages | GO | Tiennent tous les cas (sur les meilleurs GO testés) | Butées |\n|---|---:|---:|---:|---|\n"
    for r in r1:
        w = r["balayage"]
        s += (f"| {r['code']} | {w['n_tirages'] + 1} | {w['n_go']} | {w['n_robustes']} / {w['n_go_testes']} | "
              f"{', '.join(r['butees']) or 'aucune'} |\n")
    b["balayage"] = s
    for r in r1:
        ech = [c for c, d in r["degrades"].items() if not d["ok"]]
        b[f"fiche_{r['code']}"] = (f"Calculé (candidat de la phase 1) : score {r['score_prop']:.0f}, masse {r['M']:.1f} kg, force latérale "
                                   f"{r['F_lat']:.0f} N, flottaison retournée {r['largeur_flottaison_retournee']:.2f} m, "
                                   f"{r['n_ouvertures']} ouverture(s) vitale(s), {r['n_creux']} volume(s) creux. "
                                   + (f"Ne se redresse plus dans : {', '.join(ech)}." if ech else "Se redresse dans tous les cas dégradés."))

    # phase 2
    if r2:
        F.avant_apres([av[r["code"]] for r in r2], r2, img("avant_apres"))
        F.heatmap(r2, img("heatmap_optim"), "Après optimisation : le bateau se redresse-t-il ?")
        F.gz_superposees(r2, img("gz_optim"), "Courbes GZ après optimisation (KG relevé de 1 cm)")
        b["tableau2"] = S.tableau_transpose(r2)
        for r in r2:
            c = r["code"]
            F.gz_degrades(r, img(f"optim_gz_degrades_{c}"))
            F.coupes(r, img(f"optim_coupes_{c}"))
            cv = S.lire(os.path.join(DON, "optim", f"convergence_{c}.json"))
            if cv:
                F.convergence(cv, c, img(f"convergence_{c}"))
            b[f"variables_{c}"], b[f"marges_{c}"] = variables(av[c], r), bilan(r)
            b[f"butees_{c}"] = ", ".join(r["butees"]) or "aucune"
        b["plan"] = "\n".join(f"- {', '.join(pl['codes'])} : {pl['departs']} départs de {pl['budget']} évaluations, durée estimée "
                              f"{pl['heures']:.1f} h (calculé le {pl['date']}, commit `{pl['commit']}`)."
                              for pl in map(S.lire, sorted(glob.glob(os.path.join(DON, "optim", "plan_*.json")))))
        b["plan"] += "\n- Durées réelles : " + ", ".join(f"{r['code']} {r['duree_s'] / 60:.0f} min" for r in r2) + "."
        a = Assemblage(CONCEPTS[e["code"]], e["valeurs"])
        n, vs, fs = 0, [], []
        for k in a.corps:
            vs.append(k.v); fs.append(k.f + n); n += len(k.v)
        F.vue_3d((np.vstack(vs), np.vstack(fs)), img("vue_3d"), e["code"], f"{e['code']} – {e['nom']} : coque recommandée")
        b["cotes"] = cotes(e)
        b["volumes"] = "| Volume | Litres (réel) | Litres (1:3) |\n|---|---:|---:|\n" + "\n".join(
            f"| {k} | {x:.1f} | {x / 27:.2f} |" for k, x in e["volumes_L"].items())
    sel = S.lire(os.path.join(DON, "selection.json"))["retenus"]
    comp = []
    for r in r2:
        c = r["code"]
        if c in sel:
            continue
        comp += [f"### {c} – {r['nom']}", "",
                 f"Après optimisation : {'GO' if r['go'] else 'NO-GO'}, "
                 f"{'tient tous les cas dégradés' if r['tout_tenu'] else 'échoue ' + ', '.join(k for k, d in r['degrades'].items() if not d['ok'])}"
                 f", score Testa {r['score_prop']:.0f}, force latérale {r['F_lat']:.0f} N, masse {r['M']:.1f} kg. "
                 f"Variables en butée : {', '.join(r['butees']) or 'aucune'}.", "",
                 "| Coupes | Courbes GZ |", "|---|---|",
                 f"| ![coupes {c}](img/optim_coupes_{c}.png) | ![GZ {c}](img/optim_gz_degrades_{c}.png) |", "",
                 f"![Convergence {c}](img/convergence_{c}.png)", "",
                 "<details><summary>Variables et marges</summary>", "", variables(av[c], r), "", bilan(r), "", "</details>", ""]
    b["complements"] = "\n".join(comp) or "Aucun."
    # variantes et seuil de force
    var = [d for d in (S.lire(os.path.join(DON, "optim", f"variante_{c}.json")) for c in ("R0-S", "R0-SC")) if d]
    r0 = next((r for r in r2 if r["code"] == "R0"), None)
    if var and r0:
        b["variantes"] = S.tableau_transpose([r0] + var, colonnes=("go", "n_echecs", "GZ_min", "GZ_min_tot", "M", "KG",
                                                                    "score_prop", "n_ouvertures"))
    sf = charger("optim_", os.path.join(DON, "optim_sans_force"))
    if sf:
        lignes = "| Concept | Seuil de force | Score Testa | Force latérale (N) | Production (Wh/j) | Wh/km | L_COQUE (m) | Masse (kg) | Tous cas tenus |\n|---|---|---:|---:|---:|---:|---:|---:|---|\n"
        avec = {r["code"]: r for r in r2}
        for r in sf:
            for lib, x in (("40 N", avec.get(r["code"])), ("aucun", r)):
                if x:
                    lignes += (f"| {x['code']} | {lib} | {x['score_prop']:.0f} | {x['F_lat']:.0f} | {x['production']:.0f} | "
                               f"{x['E_Wh_km']:.2f} | {x['valeurs']['L_COQUE']:.2f} | {x['M']:.1f} | {'oui' if x['tout_tenu'] else 'non'} |\n")
        b["seuil_force"] = lignes
        F.barres([avec[r["code"]] for r in sf if r["code"] in avec] + sf, img("seuil_force"),
                 [("score_prop", "Score Testa", 1, ".0f"), ("F_lat", "Force latérale 10 m/s (N)", 1, ".0f")],
                 "Avec (haut) et sans (bas) pénalité de force latérale")
    for nom in ("phase1", "phase2"):
        d = S.lire(os.path.join(DON, f"sensibilite_{nom}.json"))
        if d:
            F.sensibilite(d, img(f"sensibilite_{nom}"), "Sensibilité du score aux hypothèses, coques figées "
                          + ("(phase 1)" if nom == "phase1" else "(optimisées)"))
            b[f"sens_{nom}"] = sens_tableau(d)
    blocs_pages(b)
    print(f"{len(glob.glob(os.path.join(IMG, '*.png')))} figures dans {IMG}")


if __name__ == "__main__":
    main()
