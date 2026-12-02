"""Résultats de la comparaison de concepts : sérialisation JSON et tableaux. Les figures
(coque/figures.py) ne lisent que ces JSON, jamais le modèle."""
import csv
import json
import math
import os
import subprocess
import time

import numpy as np

from . import params as P
from .concepts import CONCEPTS, coupe
from .evaluation import CAS
from .optim import remplacer

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SORTIE = os.path.join(RACINE, "outputs", os.environ.get("TESTA_SORTIE", "comparaison_concepts"))
OPTIM = os.path.join(SORTIE, os.environ.get("TESTA_OPTIM", "optim"))   # autre dossier : étude du seuil de force


def propre(x):
    """Objet JSON strict : numpy -> python, inf/nan -> None."""
    if isinstance(x, dict):
        return {str(k): propre(v) for k, v in x.items()}
    if isinstance(x, (list, tuple, set, frozenset)):
        return [propre(v) for v in x]
    if isinstance(x, np.ndarray):
        return propre(x.tolist())
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    if isinstance(x, (int, np.integer)):
        return int(x)
    if isinstance(x, (float, np.floating)):
        return round(float(x), 7) if math.isfinite(x) else None
    return x


def ecrire(chemin, obj):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    tmp = chemin + ".tmp"
    with open(tmp, "w", encoding="utf8") as fh:
        json.dump(propre(obj), fh, indent=1, ensure_ascii=False)
    remplacer(tmp, chemin)


def lire(chemin):
    if not os.path.exists(chemin):
        return None
    with open(chemin, encoding="utf8") as fh:
        return json.load(fh)


def texte(chemin, s):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf8", newline="\n") as fh:
        fh.write(s)


def provenance(**kw):
    def git(*a):
        try:
            return subprocess.run(["git", *a], cwd=RACINE, capture_output=True, text=True).stdout.strip()
        except OSError:
            return ""
    return dict(date=time.strftime("%Y-%m-%d %H:%M"), commit=git("rev-parse", "--short", "HEAD"),
                plateaux_max=P.B_HORS_TOUT_MAX_PLATEAUX, **kw)


# ------------------------------------------------------------------ sérialisation
def section(asm, eq, x):
    """Coupe au droit de x dans le repère de l'eau (z = 0 : flottaison) : contours, G, B."""
    r = math.radians(eq["phi"])
    c, s = math.cos(r), math.sin(r)
    zf = eq["zw"] - x * math.tan(eq["theta"])

    def tour(yz):
        yz = np.atleast_2d(yz)
        return np.column_stack([c * yz[:, 0] + s * yz[:, 1], -s * yz[:, 0] + c * yz[:, 1] - zf])
    corps = []
    for i, k in enumerate(asm.corps):
        p = coupe(k, x)
        if p is not None:
            corps.append(dict(nom=k.nom, porte=porte(asm, eq, i), yz=tour(p)))
    if asm.hauts_tuyeres:
        ty = [tour([(h[1], h[2] - P.TUYERE_DIAMETRE / 2)])[0] for h in asm.hauts_tuyeres[::2]]
    else:
        ty = []
    return dict(phi=eq["phi"], corps=corps, G=[eq["G"][1], eq["G"][2] - zf], B=[eq["B"][1], eq["B"][2] - zf],
                tuyeres=ty, zw=zf, theta=eq["theta"], largeur=largeur_flottaison(asm, eq, x))


def porte(asm, eq, i):
    """Le corps i porte-t-il ? Une aile noyée (son vide est actif) ne porte plus que par sa paroi."""
    return i in eq["actifs"] and getattr(asm, "vide_de", {}).get(i) not in eq["actifs"]


def largeur_flottaison(asm, eq, x):
    """Largeur hors-tout de la flottaison (corps qui portent) dans la section x [m]."""
    from shapely.geometry import LineString, Polygon
    r = math.radians(eq["phi"])
    c, s = math.cos(r), math.sin(r)
    zf = eq["zw"] - x * math.tan(eq["theta"])
    y0, y1 = math.inf, -math.inf
    for i in range(len(asm.corps)):
        if not porte(asm, eq, i):
            continue
        p = coupe(asm.corps[i], x)
        if p is None:
            continue
        q = np.column_stack([c * p[:, 0] + s * p[:, 1], -s * p[:, 0] + c * p[:, 1] - zf])
        inter = Polygon(q).buffer(0).intersection(LineString([(-5, 0), (5, 0)]))
        if not inter.is_empty:
            y0, y1 = min(y0, inter.bounds[0]), max(y1, inter.bounds[2])
    return max(0.0, y1 - y0) if y1 > y0 else 0.0


def courbe(v):
    if v["bras"] is None:
        return dict(ok=False, coule=True, AVS=0.0, stables=[], pieges=[], gz_min=v["gz_min"])
    d, g = v["bras"]
    out = dict(ok=v["ok"], coule=False, AVS=v["AVS"], stables=v["stables"], pieges=v["pieges"], gz_min=v["gz_min"],
               phi=d.phi, gz=d.gz, points=d.points())
    if g is not d:
        out.update(gz_bab=g.gz, points_bab=g.points())
    return out


def serialiser(res):
    """Résultat d'evaluation.evaluer -> dict JSON."""
    out = {k: v for k, v in res.items() if isinstance(v, (str, bool, int, float, type(None), np.generic))}
    out["valeurs"] = res["valeurs"]
    out["nom"] = CONCEPTS[res["code"]].nom
    if not res["valide"]:
        return propre(out)
    asm, h = res["asm"], res["hydro"]
    d = res["intact"]["bras"][0]
    out["hydro"] = {k: h[k] for k in ("T", "volume", "S", "Lwl", "Bwl", "Cb", "Cp")}
    out["contraintes"] = [dict(nom=n, valeur=x * f, seuil=s * f, sens=sens, unite=u,
                               marge=(x - s if sens == ">=" else s - x) * f) for n, x, s, sens, _, u, f in res["contraintes"]]
    out["masses"] = [dict(nom=m.name, kg=m.mass_kg, x=m.x, y=m.y, z=m.z) for m in asm.masses]
    out["volumes_L"] = {k.nom: 1000 * k.volume for k in asm.corps} | {"sous le dôme": 1000 * asm.v_dome}
    out["intact"] = courbe(res["intact"])
    out["degrades"] = {c: {**courbe(v), "M": v["M"], "KG": v["KG"], "volume": v["volume"], "tous": v["tous"],
                           "eliminatoire": v.get("eliminatoire", True), "alerte": v.get("alerte", False)}
                       for c, v in res["degrades"].items()}
    out["alertes"] = res.get("alertes", [])
    x = asm.coque.X_MAITRE * asm.coque.L_COQUE
    out["coupes"] = {"endroit": section(asm, d.rows[0], x), "retourne": section(asm, d.rows[-1], x),
                     "gite60": section(asm, d.rows[int(np.argmin(np.abs(d.phi - 60)))], x)}
    xs = np.linspace(0.02, 0.98, 25) * asm.coque.L_COQUE
    out["largeur_flottaison_retournee"] = max(largeur_flottaison(asm, d.rows[-1], u) for u in xs)
    out["butees"] = butees(CONCEPTS[res["code"]], res["valeurs"])
    return propre(out)


def butees(con, val):
    out = []
    for k, (lo, hi) in con.variables.items():
        u = (val[k] - lo) / (hi - lo)
        if u <= 0.02 or u >= 0.98:
            out.append(f"{k} {'mini' if u <= 0.02 else 'maxi'} ({val[k]:.3g})")
    return out


def exporter_stl(asm, chemin):
    import trimesh
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    trimesh.util.concatenate([trimesh.Trimesh(k.v, k.f, process=False) for k in asm.corps]).export(chemin)


# ------------------------------------------------------------------ tableaux
COLONNES = [  # (titre, clé, facteur, format)
    ("GO", "go", None, ""), ("Échecs cas dégradés", "n_echecs", 1, "d"),
    ("GZ max (cm)", "GZ_max", 100, ".1f"), ("GZ min 90-170° (cm)", "GZ_min", 100, ".1f"), ("GZ min 0-180° (cm)", "GZ_min_tot", 100, ".1f"), ("AVS (°)", "AVS", 1, ".0f"),
    ("GM0 (cm)", "GM0", 100, ".1f"), ("Aire GZ 0-60° (mm.rad)", "aire_60", 1000, ".0f"),
    ("Gîte 7 m/s (°)", "gite_7", 1, ".1f"), ("Gîte 10 m/s (°)", "gite_10", 1, ".1f"),
    ("Stable à 90°", "stable_90", None, ""), ("Flottaison retournée (m)", "largeur_flottaison_retournee", 1, ".2f"),
    ("Panneaux proj. (m²)", "aire_proj", 1, ".2f"), ("Panneaux dév. (m²)", "aire_dev", 1, ".2f"),
    ("Perte ombrage (%)", "perte_ombrage", 100, ".0f"),
    ("Production (Wh/j)", "production", 1, ".0f"), ("Wh/km", "E_Wh_km", 1, ".2f"), ("Carène (N)", "R_carene", 1, ".2f"),
    ("Appendices (N)", "R_appendices", 1, ".2f"), ("Air (N)", "R_air", 1, ".2f"), ("Score Testa", "score_prop", 1, ".0f"), ("Score pénalisé (objectif)", "score", 1, ".1f"),
    ("Surface au vent (m²)", "A_lat", 1, ".2f"), ("Force lat. 10 m/s (N)", "F_lat", 1, ".0f"),
    ("V utile travers 10 m/s (m/s)", "v_utile", 1, ".2f"), ("Dérive en crabe (°)", "derive_deg", 1, ".0f"),
    ("V fond debout 10 m/s (m/s)", "v_fond_10", 1, ".2f"), ("V fond debout 12 m/s (m/s)", "v_fond_12", 1, ".2f"),
    ("Pénalité vent (pts)", "penalite_vent", 1, ".0f"),
    ("P dispo brute, journée moyenne (W)", "P_dispo_brut", 1, ".1f"),
    ("P dispo moyenne / marge vagues (W)", "P_dispo", 1, ".1f"), ("P dispo mauvais mois / marge (W)", "P_dispo_mauvais", 1, ".1f"),
    ("P mini travers 0,3 m/s (W)", "P_min_travers", 1, ".0f"), ("P mini debout 10 m/s (W)", "P_min_debout_10", 1, ".0f"),
    ("P mini debout 12 m/s (W)", "P_min_debout_12", 1, ".0f"),
    ("Aileron (m²)", "aileron_aire", 1, ".3f"), ("Aileron prof. (cm)", "aileron_prof", 100, ".0f"),
    ("Tirant d'eau maxi (m)", "tirant_eau_max", 1, ".2f"),
    ("Masse (kg)", "M", 1, ".1f"), ("Masse panneaux (kg)", "M_panneaux", 1, ".2f"),
    ("KG (cm)", "KG", 100, ".1f"), ("Stratifié (m²)", "aire_strat", 1, ".2f"), ("Volumes creux", "n_creux", 1, "d"),
    ("Ouvertures vitales", "n_ouvertures", 1, "d"), ("Immersion tuyères 15° (cm)", "immersion_tuyeres", 100, ".1f"),
    ("LOA (m)", "LOA", 1, ".2f"), ("Largeur (m)", "largeur", 1, ".2f"),
    ("Remplissage aile (s)", "t_remplissage", 1, ".1f"), ("Bouchage (jours)", "jours_bouchage", 1, ".0f"),
]


def valeur(r, cle, f, fmt):
    v = r.get(cle)
    if v is None:
        return "-"
    return ("oui" if v else "non") if f is None else format(int(v) if fmt == "d" else v * f, fmt)


def cellule_cas(r, cas):
    d = r["degrades"].get(cas)
    if d is None:
        return "-"
    s = "OK" if d["ok"] else "ÉCHEC"
    if not d.get("eliminatoire", True):
        s += (" (alerte)" if d.get("alerte") else "") + f" {d['gz_min'] * 100:+.1f} cm"
    return s


def ecrire_tableaux(resultats, dossier, base="tableau"):
    tit = ["Concept", "Nom"] + [c[0] for c in COLONNES] + [f"{c}" for c in CAS]
    lignes = [[r["code"], r["nom"]] + [valeur(r, *c[1:]) for c in COLONNES] + [cellule_cas(r, c) for c in CAS]
              for r in resultats]
    os.makedirs(dossier, exist_ok=True)
    with open(os.path.join(dossier, base + ".csv"), "w", encoding="utf8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(tit)
        w.writerows(lignes)
    md = "| " + " | ".join(tit) + " |\n|" + "---|" * len(tit) + "\n"
    md += "".join("| " + " | ".join(x) + " |\n" for x in lignes)
    texte(os.path.join(dossier, base + ".md"), md)
    return tit, lignes


def tableau_transpose(resultats, colonnes=None, cas=True):
    """Markdown lisible : un concept par colonne."""
    s = "| Indicateur | " + " | ".join(r["code"] for r in resultats) + " |\n|---|" + "---:|" * len(resultats) + "\n"
    for c in COLONNES:
        if colonnes is None or c[1] in colonnes:
            s += f"| {c[0]} | " + " | ".join(valeur(r, *c[1:]) for r in resultats) + " |\n"
    if cas:
        for k, lib in CAS.items():
            s += f"| {k} {lib} | " + " | ".join(cellule_cas(r, k) for r in resultats) + " |\n"
    return s


# ------------------------------------------------------------------ sélection
def selection(resultats, n=4):
    """Règle du cahier des charges. Retourne (retenus, classement filtré, explications)."""
    passe = [r for r in resultats if r["go"] and r["n_echecs"] == 0]
    exp = [f"Filtre (GO intact et tous les cas dégradés) : {', '.join(r['code'] for r in passe) or 'aucun concept'}."]

    passe.sort(key=lambda r: -r["score_prop"])
    ret = [r["code"] for r in passe[:n]]
    if passe:
        exp.append("Classement par score Testa : "
                   + ", ".join(f"{r['code']} ({r['score_prop']:.0f})" for r in passe) + ".")
        proches = [r["code"] for r in passe[1:] if r["score_prop"] > 0.95 * passe[0]["score_prop"]]
        if proches:
            exp.append(f"À moins de 5 % du premier ({passe[0]['code']}) : {', '.join(proches)} ; "
                       "l'écart est dans l'incertitude du modèle.")
    if len(passe) < 2:
        reste = sorted((r for r in resultats if r["code"] not in ret),
                       key=lambda r: (not r["go"], r["n_echecs"], -r["score_prop"]))
        compl = reste[:n - len(ret)]
        ret += [r["code"] for r in compl]
        exp.append("ATTENTION : moins de 2 concepts passent le filtre. Sélection complétée (GO d'abord, puis le moins "
                   "de cas dégradés en échec, puis le score) par : "
                   + ", ".join(f"{r['code']} ({r['n_echecs']} échec(s))" for r in compl) + ".")
    if "R0" not in ret:
        ret.append("R0")
        exp.append("R0 est ajouté comme référence d'optimisation.")
    return ret, [r["code"] for r in passe], exp
