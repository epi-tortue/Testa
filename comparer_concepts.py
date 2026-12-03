#!/usr/bin/env python3
"""Comparaison de concepts de coque, puis optimisation des meilleurs.

    python3 comparer_concepts.py                # phase 1 -> outputs/comparaison_concepts/
    python3 comparer_concepts.py --optimiser    # phase 2 sur la sélection (reprise automatique)
    python3 comparer_concepts.py --sensibilite  # sensibilité du classement aux hypothèses

Variante plateaux larges (refait la recherche, ce n'est pas une simple réévaluation) :
    TESTA_PLATEAUX_MAX=1.2 TESTA_SORTIE=comparaison_concepts_plateaux120         python3 comparer_concepts.py --concepts C1 C1-court C1-bas C5

Phase 1 : balayage Sobol par concept (même nombre de tirages, graine fixe), puis affinage CMA-ES
court (même budget et même graine pour tous), meilleur GO.
Phase 2 : run CMA-ES court, puis multi-départs, avec checkpoints par concept.
"""
import argparse
import functools
import json
import os
import sys
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
warnings.filterwarnings("ignore")

import numpy as np
from scipy.stats import qmc

from coque import figures as F
from coque import params as P
from coque import sorties as S
from coque.concepts import CONCEPTS
from coque.evaluation import CAS, evaluer
from coque.optim import cmaes_multistart

GRAINE = 20261202
CHECK = os.path.join(S.RACINE, "checkpoints", "concepts")


# ------------------------------------------------------------------ processus fils
def _essai(a):
    """(code, valeurs, degrades) -> résumé léger."""
    code, val, dg = a
    r = evaluer(code, val, degrades=dg)
    return dict(valeurs=val, go=r["go"], score=r["score"], raison=r["raison"], n_echecs=r.get("n_echecs"),
                F_lat=r.get("F_lat"))


def _score1(code, u):
    return evaluer(code, CONCEPTS[code].curseur_vers_valeurs(u))["score"]


def _score2(code, u):
    return evaluer(code, CONCEPTS[code].curseur_vers_valeurs(u), phase2=True)["score"]


def _valider1(code, u):
    return evaluer(code, CONCEPTS[code].curseur_vers_valeurs(u), fin=True)


def _valider2(code, u):
    r = evaluer(code, CONCEPTS[code].curseur_vers_valeurs(u), fin=True, phase2=True)
    r["go_intact"], r["go"] = r["go"], bool(r["go"] and r.get("n_echecs", 1) == 0)   # « GO » : tout tenu
    return r


# ------------------------------------------------------------------ phase 1
def balayage(code, n, ex):
    """Sobol sur la boîte du concept, le reste au point de départ."""
    con = CONCEPTS[code]
    boite = con.boite()
    U = qmc.Sobol(d=len(boite), scramble=True, rng=np.random.default_rng(GRAINE)).random(n)
    cands = [dict(con.depart)]
    for u in U:
        v = dict(con.depart)
        v.update({k: lo + (hi - lo) * float(x) for (k, (lo, hi)), x in zip(boite.items(), u)})
        cands.append(v)
    essais = list(ex.map(_essai, [(code, v, False) for v in cands], chunksize=8))
    essais.sort(key=lambda e: -e["score"])
    return essais, len(boite)


def phase1_concept(code, n, ex, budget):
    t0 = time.time()
    con = CONCEPTS[code]
    essais, dim = balayage(code, n, ex)
    go = [e for e in essais if e["go"]]
    info = dict(n_tirages=n, dim=dim, n_go=len(go), budget_affinage=budget,
                meilleur_sobol=essais[0]["score"])
    # parmi les 64 meilleurs GO : combien tiennent tous les cas dégradés ?
    sondes = list(ex.map(_essai, [(code, e["valeurs"], True) for e in go[:64]]))
    info["n_go_testes"], info["n_robustes"] = len(sondes), sum(e["n_echecs"] == 0 for e in sondes)
    # affinage CMA-ES court, même budget et même graine pour tous, depuis le meilleur tirage : sans lui
    # les concepts dont la région GO est étroite (aucun GO au Sobol) ne seraient pas comparables
    m = cmaes_multistart(np.array(con.valeurs_vers_curseur(essais[0]["valeurs"])), n_runs=1,
                         budget_total=budget, executor=ex, verbose=False,
                         score_fn=functools.partial(_score1, code), valider=functools.partial(_valider1, code),
                         noms=con.variables, dossier=os.path.join(CHECK, "phase1", code), sigma0=0.15)
    cand = [con.curseur_vers_valeurs(u) for u in (m["go_x"], m["best_x"]) if u is not None]
    cand += [e["valeurs"] for e in go[:20]]
    choix = None
    for val in cand:                               # meilleur GO, confirmé sur le maillage complet
        r = evaluer(code, val, degrades=True, fin=True)
        if choix is None or (r["go"], r["score"]) > (choix["go"], choix["score"]):
            choix = r
    info["sobol_seul_suffit"] = choix["valeurs"] in [e["valeurs"] for e in go[:20]]
    info["duree_s"] = time.time() - t0
    d = S.serialiser(choix)
    d["balayage"] = info
    d["boite"] = con.boite()
    S.ecrire(os.path.join(S.SORTIE, f"concept_{code}.json"), d)
    S.exporter_stl(choix["asm"], os.path.join(S.SORTIE, f"concept_{code}.stl"))
    print(f"  {code:<9} {info['duree_s']:5.0f} s  GO {info['n_go']}/{n + 1}  dont tenant tous les cas : "
          f"{info['n_robustes']}/{info['n_go_testes']} testés  -> GO={d['go']} "
          f"score {d['score_prop']:.1f}  échecs {d['n_echecs']}  {d['raison']}", flush=True)
    return d


def charger(dossier=S.SORTIE, prefixe="concept_", codes=None):
    out = []
    for c in codes or F.ORDRE:
        d = S.lire(os.path.join(dossier, f"{prefixe}{c}.json"))
        if d:
            out.append(d)
    return out


def phase1(a):
    t0 = time.time()
    os.makedirs(S.SORTIE, exist_ok=True)
    print(f"phase 1 : {a.n} tirages Sobol par concept, graine {GRAINE}, {a.workers} processus", flush=True)
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        for code in a.concepts or F.ORDRE:
            if a.reprendre and os.path.exists(os.path.join(S.SORTIE, f"concept_{code}.json")):
                continue
            phase1_concept(code, a.n, ex, a.budget_affinage)
    rs = charger()
    S.ecrire(os.path.join(S.SORTIE, "provenance.json"),
             S.provenance(phase=1, graine=GRAINE, n_sobol=a.n, budget_affinage=a.budget_affinage, duree_s=time.time() - t0))
    sorties_phase1(rs)


def sorties_phase1(rs):
    S.ecrire_tableaux(rs, S.SORTIE)
    F.gz_superposees(rs, os.path.join(S.SORTIE, "gz_intact.png"))
    for r in rs:
        F.gz_degrades(r, os.path.join(S.SORTIE, f"gz_degrades_{r['code']}.png"))
        F.coupes(r, os.path.join(S.SORTIE, f"coupes_{r['code']}.png"))
    ret, classe, exp = S.selection(rs)
    S.ecrire(os.path.join(S.SORTIE, "selection.json"), dict(retenus=ret, classement=classe, explications=exp))
    md = resume_phase1(rs, ret, exp)
    S.texte(os.path.join(S.SORTIE, "RESULTATS_PHASE1.md"), md)
    print(md)


def resume_phase1(rs, ret, exp):
    pv = S.lire(os.path.join(S.SORTIE, "provenance.json")) or S.provenance()
    l = ["# Résultats de la phase 1", "",
         f"*{pv['date']}, commit {pv['commit']}, {pv.get('n_sobol')} tirages Sobol par concept, graine {pv.get('graine')}.*", "",
         S.tableau_transpose(rs), "", "## Ce que montrent les résultats", ""]
    if P.B_HORS_TOUT_MAX_PLATEAUX > P.B_HORS_TOUT_MAX_CONCEPTS + 1e-9:
        l[4:4] = [f"> **Variante plateaux larges (jusqu'à {P.B_HORS_TOUT_MAX_PLATEAUX:.2f} m hors-tout).** La tenue "
                  "structurelle des plateaux n'est PAS modélisée : ni les chocs de vagues sur les plateaux en "
                  "porte-à-faux, ni leur flexion, ni le renfort qu'il faudrait (seule la masse surfacique des plateaux "
                  "est comptée). Ces résultats ne disent rien de la faisabilité structurelle.", ""]
    for r in sorted(rs, key=lambda r: (not r["go"], r["n_echecs"], -r["score_prop"])):
        ech = [c for c, d in r["degrades"].items() if not d["ok"] and d.get("eliminatoire", True)]
        b = r["balayage"]
        d4m, d4mc = r["degrades"].get("D4m"), r["degrades"].get("D4mc")
        l.append(f"- **{r['code']} – {r['nom']}** : {'GO' if r['go'] else 'NO-GO (' + r['raison'] + ')'}, score "
                 f"{r['score_prop']:.0f}, vitesse utile {r['v_utile']:.2f} m/s par travers de 10 m/s"
                 + (f" (crabe {r['derive_deg']:.0f}°)" if r.get('derive_deg') is not None else "")
                 + f", aileron {r['aileron_aire']:.3f} m² sur {r['aileron_prof'] * 100:.0f} cm, flottaison retournée "
                 f"{r['largeur_flottaison_retournee']:.2f} m. "
                 + (f"Ne se redresse plus dans {', '.join(ech)}. " if ech else "Se redresse dans tous les cas dégradés éliminatoires. ")
                 + (f"Test extrême D4m : {'tenu' if d4m['ok'] else 'NON tenu'}, GZ minimal {d4m['gz_min'] * 100:+.1f} cm"
                    f"{' (ALERTE)' if d4m.get('alerte') else ''}. " if d4m else "")
                 + (f"Cloisonnée en {P.TRONCONS_CRETE} (D4mc) : {'tenu' if d4mc['ok'] else 'NON tenu'}, GZ minimal "
                    f"{d4mc['gz_min'] * 100:+.1f} cm{' (ALERTE)' if d4mc.get('alerte') else ''}. " if d4mc else "")
                 + f"Balayage : {b['n_go']} GO sur {b['n_tirages'] + 1}, dont {b['n_robustes']}/{b['n_go_testes']} testés qui "
                   f"tiennent tous les cas.")
    l += ["", "## Sélection pour la phase 2", ""] + [f"- {e}" for e in exp] + [f"- **Retenus : {', '.join(ret)}.**", "",
          "## Valeurs suspectes et variables en butée", ""]
    for r in rs:
        seuils = [c["nom"] for c in r["contraintes"] if 0 <= c["marge"] < 0.1 * max(abs(c["seuil"]), 0.5)]
        l.append(f"- **{r['code']}** : butées : {', '.join(r['butees']) or 'aucune'}. Au seuil : {', '.join(seuils) or 'aucune contrainte'}.")
    l += ["", f"Les appendices (tuyères, supports) pèsent {min(r['R_appendices'] / r['Rt'] for r in rs) * 100:.0f} à "
          f"{max(r['R_appendices'] / r['Rt'] for r in rs) * 100:.0f} % de la traînée : c'est le coefficient le plus incertain "
          "du bilan énergie (sans mesure, à caler).", "",
          f"Tenue de route : puissance disponible propre à chaque concept, (production − {P.CHARGE_BORD:.0f} Wh/j de charge de "
          f"bord) / 24 h, à caler. Seul critère éliminatoire : vitesse utile ≥ {P.V_UTILE_MIN} m/s par travers de "
          f"{P.VENT_TRAVERS:.0f} m/s avec la puissance brute de la journée moyenne. Pénalités douces, {P.K_PUISSANCE_VENT:.0f} "
          f"points par W manquant, avec la puissance divisée par {P.MARGE_VAGUES} (marge vagues) : le même travers, la face à "
          f"{P.VENT_DEBOUT:.0f} m/s (journée moyenne) et la face à {P.VENT_DEBOUT_FORT:.0f} m/s (mauvais mois, production × "
          f"{P.FACTEUR_MAUVAIS_MOIS}). Aileron d'au moins {P.AILERON_AIRE_MIN} m² (à caler). Poussée calée sur "
          f"{P.POUSSEE_REF:.0f} N à {P.PUISSANCE_REF:.0f} W par propulseur au point fixe (à caler). Les vagues ne sont "
          "comptées que par la marge.", ""]
    return "\n".join(l)


# ------------------------------------------------------------------ phase 2
def optimiser(a):
    sel = S.lire(os.path.join(S.SORTIE, "selection.json"))
    if sel is None:
        sys.exit("lancer d'abord la phase 1 : python3 comparer_concepts.py")
    codes = a.concepts or sel["retenus"]
    os.makedirs(S.OPTIM, exist_ok=True)
    avant = {r["code"]: r for r in charger()}
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        # 1. runs courts
        x0, cadence = {}, {}
        for code in codes:
            p = os.path.join(S.OPTIM, f"court_{code}.json")
            d = S.lire(p)
            if d is None or d["budget"] != a.budget_court:
                con, t0 = CONCEPTS[code], time.time()
                u0 = con.valeurs_vers_curseur(avant[code]["valeurs"])
                m = cmaes_multistart(np.array(u0), n_runs=1, budget_total=a.budget_court, executor=ex, verbose=False,
                                     score_fn=functools.partial(_score2, code), valider=functools.partial(_valider2, code),
                                     noms=con.variables, dossier=os.path.join(CHECK, os.path.basename(S.OPTIM), "court", code), sigma0=0.2)
                u = m["go_x"] if m["go_x"] is not None else m["best_x"]
                dt = time.time() - t0
                d = dict(budget=a.budget_court, x=[float(v) for v in u], score=float(m["best_f"]), duree_s=dt,
                         eval_s=a.budget_court / dt, tout_tenu=m["go_x"] is not None)
                S.ecrire(p, d)
            x0[code], cadence[code] = d["x"], d["eval_s"]
            print(f"  run court {code:<9} score {d['score']:8.1f}  tout tenu={d['tout_tenu']}  {d['eval_s']:.1f} éval/s", flush=True)
        if a.court_seulement:
            return
        # 2. estimation, réglage du nombre de départs
        plan = os.path.join(S.OPTIM, f"plan_{'_'.join(codes)}.json")
        pl = S.lire(plan)
        dep = dict(x.split("=") for x in a.departs_concept) if a.departs_concept else {}
        if pl is None or pl["codes"] != codes or a.replanifier:
            par_depart = sum(a.budget / cadence[c] for c in codes) / 3600.0
            n = a.departs or int(max(2, min(16, a.heures / par_depart)))
            departs = {c: int(dep.get(c, n)) for c in codes}
            heures = {c: departs[c] * a.budget / cadence[c] / 3600.0 for c in codes}
            pl = dict(codes=codes, departs=departs, budget=a.budget, heures_concept=heures, heures=sum(heures.values()),
                      heures_max=a.heures, **S.provenance())
            S.ecrire(plan, pl)
        if not isinstance(pl["departs"], dict):            # plan d'une version antérieure
            pl["departs"] = {c: pl["departs"] for c in codes}
        print("\nestimation (runs complets, reprise possible à tout moment) :", flush=True)
        for c in codes:
            fait = os.path.exists(os.path.join(S.OPTIM, f"optim_{c}.json"))
            print(f"  {c:<9} {pl['departs'][c]:2d} départs x {pl['budget']} évaluations, {cadence[c]:.1f} éval/s -> "
                  f"{pl.get('heures_concept', {}).get(c, float('nan')):.1f} h{'  (déjà fait)' if fait else ''}", flush=True)
        print(f"  total {pl.get('heures', float('nan')):.1f} h\n", flush=True)
        if a.estimer:
            return
        # 3. runs complets
        for code in codes:
            p = os.path.join(S.OPTIM, f"optim_{code}.json")
            if os.path.exists(p):
                print(f"  {code} : déjà fait", flush=True)
                continue
            con, t0 = CONCEPTS[code], time.time()
            if a.depuis:                          # point de départ : l'optimum d'un autre dossier (variantes)
                d = S.lire(os.path.join(a.depuis, f"optim_{code}.json"))
                u = np.clip(con.valeurs_vers_curseur(d["valeurs"]), 0, 1)
                print(f"  {code} : départ depuis {a.depuis} (score d'origine {d['score']:.1f})", flush=True)
                finir_optim(code, [u], [], 0.0, depuis=os.path.relpath(a.depuis, S.RACINE))
                continue
            print(f"  === {code} ===", flush=True)
            dossier = os.path.join(CHECK, os.path.basename(S.OPTIM), "complet", code)
            nd = pl["departs"][code]
            m = cmaes_multistart(np.array(x0[code]), n_runs=nd, budget_total=nd * pl["budget"],
                                 executor=ex, verbose=False, score_fn=functools.partial(_score2, code),
                                 valider=functools.partial(_valider2, code), noms=con.variables, dossier=dossier)
            # le point de départ (run court) et l'optimum de phase 1 restent candidats
            cand = [m["go_x"], m["best_x"], x0[code], con.valeurs_vers_curseur(avant[code]["valeurs"])]
            finir_optim(code, cand, [dossier], time.time() - t0)
        # 4. départs supplémentaires sur un concept déjà optimisé : graines suivantes, même budget par
        #    départ, checkpoints à part (reprise possible) ; l'optimum précédent reste candidat
        sup = dict(x.split("=") for x in a.departs_sup) if a.departs_sup else {}
        for code, n in sup.items():
            n, p = int(n), os.path.join(S.OPTIM, f"optim_{code}.json")
            d0 = S.lire(p)
            if d0 is None:
                sys.exit(f"{code} : pas encore optimisé, départs supplémentaires impossibles")
            if d0.get("departs_sup", 0) >= n:
                print(f"  {code} : {n} départs supplémentaires déjà faits", flush=True)
                continue
            con, t0 = CONCEPTS[code], time.time()
            base = os.path.join(CHECK, os.path.basename(S.OPTIM), "complet", code)
            dossier = base + "_sup"
            premier = len(lire_convergence(os.path.join(base, "essais.jsonl")))
            print(f"  === {code} : {n} départs supplémentaires (départs {premier + 1} à {premier + n}) ===", flush=True)
            m = cmaes_multistart(np.array(x0[code]), n_runs=n, budget_total=n * pl["budget"],
                                 executor=ex, verbose=False, score_fn=functools.partial(_score2, code),
                                 valider=functools.partial(_valider2, code), noms=con.variables, dossier=dossier,
                                 premier=premier)
            cand = [m["go_x"], m["best_x"], con.valeurs_vers_curseur(d0["valeurs"])]
            finir_optim(code, cand, [base, dossier], d0.get("duree_s", 0.0) + time.time() - t0, departs_sup=n)
        # 5. affinage jusqu'au bout : un run CMA-ES de plus depuis l'optimum courant, pas réduit, tant qu'une
        #    passe gagne plus de --affiner-seuil points de score pénalisé (au plus --affiner-max passes)
        for code in a.affiner or []:
            con, p = CONCEPTS[code], os.path.join(S.OPTIM, f"optim_{code}.json")
            base = os.path.join(CHECK, os.path.basename(S.OPTIM), "complet", code)
            while True:
                d0 = S.lire(p)
                if d0 is None:
                    sys.exit(f"{code} : pas encore optimisé, affinage impossible")
                hist = d0.get("affinage", [])
                bloque = bool(hist) and hist[-1]["gain"] < a.affiner_seuil
                if bloque and d0.get("tout_tenu"):
                    print(f"  {code} : affinage terminé, dernière passe +{hist[-1]['gain']:.2f} < {a.affiner_seuil}", flush=True)
                    break
                # optimum qui ne tient pas tout et n'avance plus : passe exploratoire, pas initial plus grand
                sigma = a.affiner_sigma_explo if bloque else a.affiner_sigma
                if len(hist) >= a.affiner_max:
                    print(f"  {code} : affinage arrêté au maximum de {a.affiner_max} passes", flush=True)
                    break
                k = len(hist) + 1
                dossiers = [d for d in [base, base + "_sup"] + [f"{base}_aff{j}" for j in range(1, k + 1)]
                            if os.path.exists(os.path.join(d, "essais.jsonl")) or d.endswith(f"_aff{k}")]
                premier = sum(len(lire_convergence(os.path.join(d, "essais.jsonl"))) for d in dossiers[:-1])
                u0 = con.valeurs_vers_curseur(d0["valeurs"])
                t0 = time.time()
                print(f"  === {code} : affinage, passe {k} (run {premier + 1}, sigma {sigma}), "
                      f"départ {d0['score']:.2f} ===", flush=True)
                m = cmaes_multistart(np.array(u0), n_runs=1, budget_total=a.budget, executor=ex, verbose=False,
                                     score_fn=functools.partial(_score2, code), valider=functools.partial(_valider2, code),
                                     noms=con.variables, dossier=dossiers[-1], sigma0=sigma, premier=premier)
                finir_optim(code, [m["go_x"], m["best_x"], u0], dossiers, d0.get("duree_s", 0.0) + time.time() - t0,
                            departs_sup=d0.get("departs_sup", 0), affinage=hist,
                            **({"depuis": d0["depuis"]} if "depuis" in d0 else {}))
                d1 = S.lire(p)
                d1["affinage"] = hist + [dict(passe=k, avant=d0["score"], apres=d1["score"], gain=d1["score"] - d0["score"],
                                              duree_s=time.time() - t0, **S.provenance())]
                S.ecrire(p, d1)
                print(f"  {code} : passe {k}, {d0['score']:.2f} -> {d1['score']:.2f} ({d1['score'] - d0['score']:+.2f})", flush=True)
    sorties_phase2()


def finir_optim(code, cand, dossiers, duree, **extra):
    """Valide les candidats, garde le meilleur (tout tenu, puis score) et écrit les sorties du concept."""
    res = [_valider2(code, np.clip(u, 0, 1)) for u in cand if u is not None]
    r = max(res, key=lambda r: (r["go"], r["score"]))
    d = S.serialiser({**r, "go": r["go_intact"]})
    d.update(tout_tenu=r["go"], duree_s=duree, **extra)
    conv = {}
    for dos in dossiers:
        conv.update(lire_convergence(os.path.join(dos, "essais.jsonl")))
    S.ecrire(os.path.join(S.OPTIM, f"convergence_{code}.json"), conv)
    S.exporter_stl(r["asm"], os.path.join(S.OPTIM, f"optim_{code}.stl"))
    S.ecrire(os.path.join(S.OPTIM, f"valeurs_{code}.json"), r["valeurs"])
    S.ecrire(os.path.join(S.OPTIM, f"optim_{code}.json"), d)
    print(f"  {code} : GO={d['go']} tout tenu={d['tout_tenu']} score {d['score_prop']:.1f} pénalisé {d['score']:.1f} "
          f"({d['duree_s'] / 60:.0f} min)", flush=True)


def lire_convergence(chemin):
    """{run: [(évaluation, meilleur score)]}, un point par génération."""
    out, vus = {}, {}
    with open(chemin) as fh:
        for ligne in fh:
            e = json.loads(ligne)
            run = out.setdefault(e["run"], {})
            run[e["gen"]] = max(run.get(e["gen"], -1e9), e["score"])
            vus[e["run"], e["gen"]] = vus.get((e["run"], e["gen"]), 0) + 1
    conv = {}
    for run, gens in out.items():
        best, n, pts = -1e9, 0, []
        for g in sorted(gens):
            best, n = max(best, gens[g]), n + 16
            pts.append((n, best))
        pas = max(1, len(pts) // 150)
        conv[run] = pts[::pas] + [pts[-1]]
    return conv


def avis_convergence(conv):
    """dict(departs, meilleur, gain, proches, avis) à partir de {run: [(éval, meilleur score)]}."""
    fins = {k: v[-1][1] for k, v in conv.items()}
    kb = max(fins, key=fins.get)
    p = np.array(conv[kb], dtype=float)
    avant = p[p[:, 0] <= 0.75 * p[-1, 0], 1]
    gain = float(p[-1, 1] - (avant[-1] if len(avant) else p[0, 1]))
    best = fins[kb]
    proches = sum(f >= best - 0.02 * abs(best) for f in fins.values())
    if gain > max(1.0, 0.005 * abs(best)):
        avis = "encore en progression"
    elif proches >= 2:
        avis = "convergé (optimum retrouvé par plusieurs départs)"
    else:
        avis = "plateau, optimum d'un seul départ"
    return dict(departs=len(fins), meilleur=float(best), gain=gain, proches=int(proches), avis=avis)


def recommander(rs):
    """Meilleur concept optimisé : tout tenu, puis le score."""
    tenus = [r for r in rs if r["tout_tenu"]] or sorted(rs, key=lambda r: r["n_echecs"])[:1]
    return max(tenus, key=lambda r: r["score_prop"])


def tableau_cotes(cotes):
    """Cotes grandeur nature et maquette 1:3, une paire de colonnes par (libellé, résultat)."""
    def echelle(k, x):
        return x / 9 if k in AIRES else x if k in SANS_ECHELLE else x / 3
    l = ["| Cote | " + " | ".join(f"{lib} 1:1 | {lib} 1:3" for lib, _ in cotes) + " |", "|---|" + "---:|---:|" * len(cotes)]
    for k in cotes[0][1]["valeurs"]:
        if k == "LEST":
            continue
        l.append(f"| {k} | " + " | ".join(f"{r['valeurs'][k]:.3f} | {echelle(k, r['valeurs'][k]):.4f}" for _, r in cotes) + " |")
    lignes = [("Tirant d'eau coque (m)", lambda r: r["T"], 3), ("Tirant d'eau maxi, aileron compris (m)",
              lambda r: r["tirant_eau_max"], 3), ("Largeur hors-tout (m)", lambda r: r["largeur"], 3),
              ("LOA (m)", lambda r: r["LOA"], 3), ("Masse totale (kg)", lambda r: r["M"], 27),
              ("Lest (kg)", lambda r: r["valeurs"]["LEST"], 27), ("KG (m)", lambda r: r["KG"], 3),
              ("LCG (m)", lambda r: r["LCG"], 3)]
    for lib, f, k in lignes:
        l.append(f"| {lib} | " + " | ".join(f"{f(r):.3f} | {f(r) / k:.4f}" for _, r in cotes) + " |")
    return l


def comparabilite_scores(rs, avant):
    """Section du rapport : quel score comparer entre phase 1 et phase 2."""
    l = ["## Scores de phase 1 et de phase 2 : comparer la même colonne", "",
         "Deux scores coexistent. Le **score Testa brut** (production solaire / énergie par km, en km/j) est la "
         "colonne « Score » des tableaux de phase 1 (243 pour C1-bas). Le **score pénalisé** est ce que les "
         "optimiseurs maximisent : score brut moins les pénalités (contraintes, manques de puissance au vent). La "
         "phase 2 y retire en plus les pénalités des cas dégradés éliminatoires, nulles pour un concept qui les tient "
         "tous (c'est le cas de tous les concepts à crête optimisés). Le 208,5 de C1-bas en phase 2 est ce score "
         "pénalisé : il n'est **pas comparable** au 243 de la phase 1, qui est un score brut. À colonne égale, les "
         "deux phases se comparent :", "",
         "| Concept | Phase 1 brut | Phase 2 brut | Phase 1 pénalisé | Phase 2 pénalisé | dont pénalité vent (ph. 2) | "
         "dont cas dégradés (ph. 2) |", "|---|---:|---:|---:|---:|---:|---:|"]
    for r in rs:
        a = avant.get(r["code"])
        if a is None:
            continue
        l.append(f"| {r['code']} | {a['score_prop']:.1f} | {r['score_prop']:.1f} | {a['score']:.1f} | {r['score']:.1f} | "
                 f"{r['penalite_vent']:.1f} | {r.get('penalite_degrades', 0.0):.1f} |")
    return l + ["", "Le pénalisé de phase 1 ne contient pas les cas dégradés (même s'il en manque, il ne baisse pas) : "
                "pour un concept qui ne les tient pas tous (R0), seuls les scores bruts se comparent.", ""]


def sorties_phase2():
    rs = charger(S.OPTIM, "optim_")
    avant = {r["code"]: r for r in charger()}
    S.ecrire_tableaux(rs, S.OPTIM, "tableau_optim_complet")
    for r in rs:
        F.gz_degrades(r, os.path.join(S.OPTIM, f"gz_degrades_{r['code']}.png"))
        F.coupes(r, os.path.join(S.OPTIM, f"coupes_{r['code']}.png"))
    F.gz_superposees(rs, os.path.join(S.OPTIM, "gz_intact.png"))
    cols = [c for c in S.COLONNES if c[1] in ("go", "n_echecs", "score_prop", "production", "E_Wh_km", "F_lat", "v_utile", "derive_deg", "v_fond_12", "P_dispo_brut", "P_dispo", "P_dispo_mauvais", "penalite_vent", "aileron_aire", "gite_7",
                                              "gite_10", "GZ_max", "GZ_min", "AVS", "GM0", "M", "KG", "aire_proj", "largeur_flottaison_retournee",
                                              "LOA", "largeur")]
    md = ["# Avant / après optimisation", ""]
    for r in rs:
        a = avant[r["code"]]
        md += [f"## {r['code']} – {r['nom']}", "", "| Indicateur | Avant | Après |", "|---|---:|---:|"]
        md += [f"| {c[0]} | {S.valeur(a, *c[1:])} | {S.valeur(r, *c[1:])} |" for c in cols]
        md += [f"| {c} {CAS[c]} | {S.cellule_cas(a, c)} | {S.cellule_cas(r, c)} |" for c in r["degrades"]]
        md += ["", "| Variable | Avant | Après | Borne mini | Borne maxi | |", "|---|---:|---:|---:|---:|---|"]
        for k, (lo, hi) in CONCEPTS[r["code"]].variables.items():
            but = next((b for b in r["butees"] if b.startswith(k + " ")), "")
            md.append(f"| {k} | {a['valeurs'][k]:.4g} | {r['valeurs'][k]:.4g} | {lo:g} | {hi:g} | {'butée' if but else ''} |")
        md += ["", "| Contrainte | Valeur | Seuil | Marge |", "|---|---:|---:|---:|"]
        md += [f"| {c['nom']} | {c['valeur']:.2f} | {c['sens']} {c['seuil']:.2f} | {c['marge']:+.2f} {c['unite']} |" for c in r["contraintes"]]
        md.append("")
    S.texte(os.path.join(S.OPTIM, "tableau_optim.md"), "\n".join(md))
    sel = S.lire(os.path.join(S.SORTIE, "selection.json"))["retenus"]
    regle = recommander([r for r in rs if r["code"] in sel])
    b = recommander(rs)               # tous les concepts optimisés, compléments compris
    S.ecrire(os.path.join(S.OPTIM, "recommandation.json"),
             dict(code=b["code"], tout_tenu=b["tout_tenu"], code_selection_stricte=regle["code"], **S.provenance()))
    v, h = b["valeurs"], b["hydro"]
    l = ["# Résultats de la phase 2", ""]
    if P.B_HORS_TOUT_MAX_PLATEAUX > P.B_HORS_TOUT_MAX_CONCEPTS + 1e-9:
        l += [f"> **Variante plateaux larges (jusqu'à {P.B_HORS_TOUT_MAX_PLATEAUX:.2f} m hors-tout).** La tenue "
              "structurelle des plateaux n'est PAS modélisée : ni les chocs de vagues sur les plateaux en porte-à-faux, "
              "ni leur flexion, ni le renfort qu'il faudrait (seule la masse surfacique des plateaux est comptée).", ""]
    l += [S.tableau_transpose(rs), ""]
    l += comparabilite_scores(rs, avant)
    duo = {r["code"]: r for r in rs if r["code"] in ("C1", "C1-bas") and r["tout_tenu"]}
    if len(duo) == 2 and b["code"] in duo:
        l += ["## Recommandation pour la maquette 1:3 : C1 et C1-bas, deux variantes d'un même concept", "",
              "C1 et C1-bas partagent la même coque de base, les mêmes plateaux et la même crête en mousse ; ils ne "
              "diffèrent que par la forme et la position de la crête. Leurs scores optimisés sont dans l'incertitude du "
              f"modèle (score Testa brut {duo['C1']['score_prop']:.1f} contre {duo['C1-bas']['score_prop']:.1f}, pénalisé "
              f"{duo['C1']['score']:.1f} contre {duo['C1-bas']['score']:.1f}) : le calcul ne peut pas les départager. "
              "**Les deux sont à tester sur la maquette 1:3, avec des crêtes interchangeables sur une même coque** "
              "(fixation démontable, même plan de pont).", ""]
        cotes = [("C1", duo["C1"]), ("C1-bas", duo["C1-bas"])]
    else:
        l += [f"## Concept recommandé pour la maquette 1:3 : {b['code']} – {b['nom']}", "",
              "Règle : tous les cas dégradés tenus, puis meilleur score Testa (un écart de moins de 5 % est dans "
              "l'incertitude du modèle).", "",
              f"Parmi les seuls concepts retenus en phase 1 ({', '.join(sel)}), la même règle désigne **{regle['code']}**.", ""]
        cotes = [(b["code"], b)]
    if not b["tout_tenu"]:
        l += ["**Attention : aucun concept optimisé ne tient tous les cas dégradés.**", ""]
    large = S.lire(os.path.join(S.SORTIE, "optim_plateaux110", "optim_C1-bas.json"))
    if large and os.path.basename(S.OPTIM) != "optim_plateaux110":
        cotes.append(("C1-bas plateaux 1,1 m (option)", large))
    l += tableau_cotes(cotes)
    if len(cotes) > 2:
        l += ["", "> **Option C1-bas à plateaux de 1,1 m : la tenue structurelle des plateaux n'est pas modélisée** "
              "(chocs de vagues sur les plateaux en porte-à-faux, flexion, renfort nécessaire). À ne construire qu'avec "
              "un essai de tenue des plateaux."]
    l += ["", "Échelle 1:3 (similitude de Froude) : longueurs /3, surfaces /9, masses /27 ; angles et rapports "
          "sans dimension inchangés.", "",
          "Incertitudes restantes : coefficients de traînée des tuyères, masse et densité de la crête et des plateaux, "
          "centre de gravité réel, eau embarquée en mouvement, vagues. Voir docs/07-hypotheses-et-limites.md.", ""]
    crete = [r for r in rs if "D4mc" in r["degrades"] and "D8" in r["degrades"]]
    if crete:
        l += ["## Eau concentrée dans la crête : D4m (d'un bloc) et D4mc (cloisonnée)", "",
              f"Tests extrêmes, non éliminatoires. D4mc : crête découpée en {P.TRONCONS_CRETE} tronçons de même longueur, "
              f"{P.EAU_D4_MOUSSE * 100:.0f} % d'eau concentrée dans un seul (le pire des {P.TRONCONS_CRETE}). Alerte si le GZ "
              f"minimal passe sous {P.ALERTE_D4_MOUSSE * 100:.0f} cm.", "",
              "| Concept | D4m, GZ min | D4mc, GZ min |", "|---|---:|---:|"]
        l += [f"| {r['code']} | {S.cellule_cas(r, 'D4m')} | {S.cellule_cas(r, 'D4mc')} |" for r in crete] + [""]
    l += ["## Convergence", "", "Avis automatique : un run est « en progression » si son meilleur départ a encore gagné plus "
          "de 1 point (ou 0,5 %) sur le dernier quart de ses évaluations ; sinon il est « convergé » si au moins deux départs "
          "arrivent à 2 % du meilleur score, « plateau, optimum d'un seul départ » dans le cas contraire.", "",
          "| Concept | Départs | Meilleur score pénalisé | Gain sur le dernier quart | Départs à 2 % du meilleur | Avis | Courbe |",
          "|---|---:|---:|---:|---:|---|---|"]
    for r in rs:
        conv = S.lire(os.path.join(S.OPTIM, f"convergence_{r['code']}.json"))
        if not conv:
            continue
        png = f"convergence_{r['code']}.png"
        F.convergence(conv, r["code"], os.path.join(S.OPTIM, png))
        a = avis_convergence(conv)
        l.append(f"| {r['code']} | {a['departs']} | {a['meilleur']:.1f} | {a['gain']:+.1f} | {a['proches']} | {a['avis']} | {png} |")
    l.append("")
    S.texte(os.path.join(S.OPTIM, "RESULTATS_PHASE2.md"), "\n".join(l))
    print("\n".join(l))


AIRES = {"AILERON_AIRE"}   # surfaces : échelle 1/9
SANS_ECHELLE = {"DEADRISE", "FLARE", "F_BOUCHAIN", "W_BOUCHAIN", "X_MAITRE", "REMPL_AV", "REMPL_AR", "B_ETRAVE", "B_TABLEAU", "CRETE_X"}


# ------------------------------------------------------------------ sensibilité
HYPOTHESES = [  # (libellé, {paramètre: facteur ou valeur absolue "="})
    ("base", {}),
    ("panneaux ×0,5 (1 kg/m²)", {"M_SURF_SOLAIRE": 0.5}), ("panneaux ×1,5 (3 kg/m²)", {"M_SURF_SOLAIRE": 1.5}),
    ("traînée appendices ×0,5", {"FACTEUR_TRAINEE_APPENDICES": 0.5}), ("traînée appendices ×2", {"FACTEUR_TRAINEE_APPENDICES": 2.0}),
    ("mousse crête 30 kg/m³", {"RHO_MOUSSE_CRETE": 30 / 45}), ("mousse crête 80 kg/m³", {"RHO_MOUSSE_CRETE": 80 / 45}),
    ("peau de crête ×2", {"M_SURF_PEAU_CRETE": 2.0}), ("plateaux ×1,5", {"M_SURF_PLATEAU": 1.5}),
    ("vent apparent 0 m/s", {"VENT_APPARENT": 0.0}), ("vent apparent 5 m/s", {"VENT_APPARENT": 2.5}),
    ("Cd fardage 0,8", {"CD_FARDAGE": 0.8 / 1.1}), ("Cd fardage 1,4", {"CD_FARDAGE": 1.4 / 1.1}),
    ("sans ombrage", {"OMBRAGE": 0.0}), ("eau qui court dans toute la coque (D3/D4)", {"EAU_PONT_CLOISONNE": False}),
    ("sans marge vagues (×1)", {"MARGE_VAGUES": 1 / 1.5}), ("marge vagues ×2", {"MARGE_VAGUES": 2 / 1.5}),
    ("charge de bord 114 Wh/j (servo gardé)", {"CHARGE_BORD": 114 / 78}),
    ("pénalités de vent ignorées", {"K_PUISSANCE_VENT": 0.0}),
    ("portance carène ×0,5", {"K_PORTANCE_CARENE": 0.5}),
    ("KG + 2 cm au lieu de 1", {"MARGE_KG": 2.0}),
]


def _sens(a):
    """Réévalue une coque figée avec des hypothèses modifiées (dans un processus fils)."""
    lib, mods, code, val = a
    sauve = {k: getattr(P, k) for k in mods}
    try:
        for k, f in mods.items():
            setattr(P, k, f if isinstance(f, bool) else sauve[k] * f)
        r = evaluer(code, val, fin=True, phase2=True)
    finally:
        for k, x in sauve.items():
            setattr(P, k, x)
    return dict(score_prop=r.get("score_prop", 0.0), score=r.get("score", 0.0), penalite_vent=r.get("penalite_vent"),
                v_utile=r.get("v_utile"), go=r["go"], n_echecs=r.get("n_echecs", 99),
                ok=bool(r["go"] and r.get("n_echecs", 99) == 0), raison=r["raison"], F_lat=r.get("F_lat"))


def sensibilite(a):
    """Phase 1 (tous les concepts) et phase 2 (optimisés), coques figées."""
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        for nom, rs in (("phase1", charger()), ("phase2", charger(S.OPTIM, "optim_"))):
            if not rs:
                continue
            jobs = [(lib, m, r["code"], r["valeurs"]) for lib, m in HYPOTHESES for r in rs]
            out = {}
            for (lib, _, code, _), x in zip(jobs, ex.map(_sens, jobs)):
                out.setdefault(lib, {})[code] = x
            S.ecrire(os.path.join(S.SORTIE, f"sensibilite_{nom}.json"), out)
            for lib, d in out.items():
                print(f"{nom} {lib:<38}" + "  ".join(f"{c}:{x['score_prop']:.0f}{'' if x['ok'] else '*'}" for c, x in d.items()))


def variantes(a):
    """R0 optimisé avec ses ailes scellées, en mousse (R0-S) ou creuses (R0-SC) : si R0 se redresse trous bouchés (D1),
    ses ouvertures sont-elles encore utiles ?"""
    d = S.lire(os.path.join(S.OPTIM, "optim_R0.json"))
    for code in ("R0-S", "R0-SC") if d else ():
        r = evaluer(code, d["valeurs"], degrades=True, fin=True)
        x = S.serialiser(r)
        x["source"] = "optim_R0.json"
        S.ecrire(os.path.join(S.OPTIM, f"variante_{code}.json"), x)
        print(f"{code} (valeurs de R0 optimisé) : GO={x['go']} {x['raison']} score {x.get('score_prop', 0):.1f} "
              f"échecs {x.get('n_echecs')} " + str({c: v['ok'] for c, v in x.get('degrades', {}).items()}))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--optimiser", action="store_true", help="phase 2")
    ap.add_argument("--sensibilite", action="store_true", help="sensibilité aux hypothèses (phases 1 et 2)")
    ap.add_argument("--variantes", action="store_true", help="R0 optimisé à ailes scellées")
    ap.add_argument("--tableaux", action="store_true", help="réécrit les sorties sans recalculer")
    ap.add_argument("--concepts", nargs="*", help="sous-ensemble de concepts")
    ap.add_argument("--reprendre", action="store_true", help="phase 1 : garder les concepts déjà calculés")
    ap.add_argument("--n", type=int, default=4096, help="tirages Sobol par concept")
    ap.add_argument("--budget-affinage", type=int, default=3200)
    ap.add_argument("--budget-court", type=int, default=1600)
    ap.add_argument("--budget", type=int, default=6000, help="évaluations par départ (phase 2)")
    ap.add_argument("--departs", type=int, default=0, help="0 = réglé sur --heures")
    ap.add_argument("--heures", type=float, default=4.0, help="durée visée de la phase 2")
    ap.add_argument("--court-seulement", action="store_true")
    ap.add_argument("--departs-concept", nargs="*", metavar="CODE=N", help="départs par concept (phase 2)")
    ap.add_argument("--departs-sup", nargs="*", metavar="CODE=N",
                    help="phase 2 : N départs de plus sur un concept déjà optimisé")
    ap.add_argument("--affiner", nargs="*", metavar="CODE",
                    help="phase 2 : affine un concept optimisé depuis son optimum, passe après passe, jusqu'à convergence")
    ap.add_argument("--depuis", metavar="DOSSIER",
                    help="phase 2 : un concept pas encore optimisé part de l'optimum de ce dossier (à affiner ensuite)")
    ap.add_argument("--affiner-seuil", type=float, default=0.3, help="gain mini d'une passe d'affinage (points)")
    ap.add_argument("--affiner-max", type=int, default=8, help="nombre maxi de passes d'affinage")
    ap.add_argument("--affiner-sigma", type=float, default=0.08, help="pas initial de CMA-ES pour l'affinage")
    ap.add_argument("--affiner-sigma-explo", type=float, default=0.3,
                    help="pas initial d'une passe exploratoire (optimum qui ne tient pas tout et n'avance plus)")
    ap.add_argument("--estimer", action="store_true", help="phase 2 : runs courts, plan et estimation, puis arrêt")
    ap.add_argument("--replanifier", action="store_true")
    ap.add_argument("--workers", type=int, default=int(os.environ.get("WORKERS") or max(1, (os.cpu_count() or 2) - 2)))
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    if a.tableaux:
        sorties_phase1(charger())
        if charger(S.OPTIM, "optim_"):
            sorties_phase2()
    elif a.variantes:
        variantes(a)
    elif a.sensibilite:
        sensibilite(a)
    elif a.optimiser:
        optimiser(a)
    else:
        phase1(a)


if __name__ == "__main__":
    main()
