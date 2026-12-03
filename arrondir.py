"""Cotes constructibles : arrondit un optimum (crête au cm, coque au mm, angles au degré) et le revalide.

Règles :
- longueurs de coque (m) au mm ; fractions de longueur (X_MAITRE, de L ; B_ETRAVE, B_TABLEAU, de B_MAX) arrondies
  pour que la cote qu'elles donnent tombe au mm ;
- coefficients de forme sans dimension (F_BOUCHAIN, W_BOUCHAIN, REMPL_AV, REMPL_AR) au centième ;
- angles (DEADRISE, FLARE) au degré ;
- crête (largeur, hauteur, longueur, relevé, position CRETE_X de L) au cm ;
- plateaux au cm, aileron au mm (profondeur) et au 10 cm² (aire), lest au 100 g.
Les cotes bornées par une règle (L_COQUE, largeur des plateaux) sont arrondies vers le bas pour ne pas dépasser.

La coque arrondie est revalidée comme un optimum (maillage complet, pas de 5°, tous les cas dégradés).

    python arrondir.py C1 [--dossier outputs/comparaison_concepts/optim]
    -> <dossier>/arrondi_C1.json (valeurs), ARRONDI_C1.md
"""
import argparse
import math
import os
import sys

from coque import sorties as S
from coque.concepts import CONCEPTS

MM, CM = 0.001, 0.01
# variable -> (pas, échelle) : la cote physique x * échelle est arrondie au pas ; échelle "L" ou "B" = L_COQUE, B_MAX
GRILLE = {"L_COQUE": (MM, 1), "B_MAX": (MM, 1), "CREUX": (MM, 1), "ROCKER_AV": (MM, 1), "ROCKER_AR": (MM, 1),
          "HAUTEUR_BOMBE": (MM, 1), "AILERON_PROF": (MM, 1),
          "F_BOUCHAIN": (0.01, 1), "W_BOUCHAIN": (0.01, 1), "REMPL_AV": (0.01, 1), "REMPL_AR": (0.01, 1),
          "DEADRISE": (1.0, 1), "FLARE": (1.0, 1),
          "CRETE_LARGEUR": (CM, 1), "CRETE_HAUTEUR": (CM, 1), "CRETE_LONGUEUR": (CM, 1), "CRETE_RELEVE": (CM, 1),
          "PLATEAUX_LARGEUR": (CM, 1), "AILERON_AIRE": (0.001, 1), "LEST": (0.1, 1),
          "X_MAITRE": (MM, "L"), "CRETE_X": (CM, "L"), "B_ETRAVE": (MM, "B"), "B_TABLEAU": (MM, "B")}
VERS_LE_BAS = ("L_COQUE", "PLATEAUX_LARGEUR")          # bornés par une règle : jamais arrondis vers le haut


def arrondir(v, bornes, sens=None):
    """sens[k] = -1 (vers le bas), +1 (vers le haut), 0 ou absent (au plus proche)."""
    sens = {**{k: -1 for k in VERS_LE_BAS}, **(sens or {})}
    r = dict(v)
    for k in ("L_COQUE", "B_MAX"):                     # d'abord les échelles des fractions
        r[k] = _arr(k, v[k], 1.0, sens.get(k, 0))
    for k, (pas, ech) in GRILLE.items():
        if k in r and k not in ("L_COQUE", "B_MAX"):
            e = r["L_COQUE"] if ech == "L" else r["B_MAX"] if ech == "B" else 1.0
            r[k] = _arr(k, v[k], e, sens.get(k, 0))
    for k, (lo, hi) in bornes.items():                 # l'arrondi ne doit pas sortir des bornes
        if k in r:
            r[k] = min(max(r[k], lo), hi)
    return r


def _arr(k, x, e, s):
    pas = GRILLE[k][0]
    q = x * e / pas
    q = math.floor(q + 1e-9) if s < 0 else math.ceil(q - 1e-9) if s > 0 else round(q)
    return round(q * pas, 6) / e


def _merite(r):
    return (r["go"], r["score"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("code")
    ap.add_argument("--dossier", default=S.OPTIM)
    ap.add_argument("--tours", type=int, default=6, help="bascules de sens d'arrondi au plus")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    from comparer_concepts import _valider2
    con = CONCEPTS[a.code]
    d = S.lire(os.path.join(a.dossier, f"optim_{a.code}.json"))
    v0 = d["valeurs"]
    from concurrent.futures import ProcessPoolExecutor

    sens, journal = {}, []
    with ProcessPoolExecutor(max_workers=a.workers) as ex:
        r0, r1 = ex.map(_valider2, [a.code] * 2, [con.valeurs_vers_curseur(v0), con.valeurs_vers_curseur(arrondir(v0, con.variables))])
        v1 = arrondir(v0, con.variables)
        # réparation gloutonne : bascule le sens d'arrondi d'une variable à la fois, garde la meilleure, jusqu'à GO
        for tour in range(a.tours):
            if r1["go"]:
                break
            libres = [k for k in con.variables if k in GRILLE and k not in VERS_LE_BAS
                      and abs(arrondir(v0, con.variables, {**sens, k: -1})[k] - arrondir(v0, con.variables, {**sens, k: 1})[k]) > 1e-12]
            essais = []
            for k in libres:
                s_ = -1 if v1[k] > v0[k] else 1             # l'autre voisin de la grille
                essais.append(({**sens, k: s_}, k))
            vs = [arrondir(v0, con.variables, se) for se, _ in essais]
            rs = list(ex.map(_valider2, [a.code] * len(vs), [con.valeurs_vers_curseur(v) for v in vs]))
            j = max(range(len(rs)), key=lambda i: _merite(rs[i]))
            if _merite(rs[j]) <= _merite(r1):
                break
            sens, v1, r1 = essais[j][0], vs[j], rs[j]
            journal.append(f"tour {tour + 1} : `{essais[j][1]}` arrondi vers le {'haut' if sens[essais[j][1]] > 0 else 'bas'} "
                           f"-> score pénalisé {r1['score']:.1f}, {'tout tenu' if r1['go'] else r1['raison'] or 'cas dégradé en échec'}")
            print(journal[-1], flush=True)
    S.ecrire(os.path.join(a.dossier, f"arrondi_{a.code}.json"), v1)
    S.ecrire(os.path.join(a.dossier, f"arrondi_{a.code}_resultat.json"), S.serialiser({**r1, "go": r1["go_intact"]}))

    L = [f"# Cotes constructibles : {a.code} arrondi", "",
         f"Optimum de `{os.path.basename(a.dossier)}`, arrondi : coque au mm, angles au degré, crête et plateaux au cm, "
         "coefficients de forme au centième, lest au 100 g. Les cotes bornées par une règle (longueur de coque, "
         "largeur des plateaux) sont arrondies vers le bas. Revalidé sur le maillage complet, au pas de 5°, dans tous "
         "les cas dégradés.", "",
         "Arrondi d'abord au plus proche ; si la coque ne tient plus tout, le sens d'arrondi d'une variable à la fois "
         "est basculé (celle qui rapporte le plus), jusqu'à ce qu'elle tienne tout.", ""] + [f"- {j}" for j in journal] + ["",
         "| Variable | Optimum | Arrondi | Écart |", "|---|---:|---:|---:|"]
    for k in con.variables:
        L.append(f"| `{k}` | {v0[k]:.4f} | {v1[k]:.4f} | {v1[k] - v0[k]:+.4f} |")
    L += ["", "| Grandeur | Optimum | Arrondi | Seuil |", "|---|---:|---:|---|"]
    c0 = {n: (x, s, sens, f, u) for n, x, s, sens, _, u, f in r0["contraintes"]}
    c1 = {n: x for n, x, *_ in r1["contraintes"]}
    for n, (x, s, sens, f, u) in c0.items():
        L.append(f"| {n} ({u}) | {x * f:.3f} | {c1[n] * f:.3f} | {sens} {s * f:.3f} |")
    ech0 = [k for k, x in r0["degrades"].items() if not x["ok"]]
    ech1 = [k for k, x in r1["degrades"].items() if not x["ok"]]
    L += [f"| Score Testa | {r0['score_prop']:.1f} | {r1['score_prop']:.1f} | |",
          f"| Score pénalisé | {r0['score']:.1f} | {r1['score']:.1f} | |",
          f"| GO (état intact) | {r0['go_intact']} | {r1['go_intact']} | |",
          f"| Tous les cas éliminatoires tenus | {r0['go']} | {r1['go']} | |",
          f"| Critères perdus | {r0['raison'] or 'aucun'} | {r1['raison'] or 'aucun'} | |",
          f"| Cas dégradés en échec (D4m, D4mc : tests extrêmes) | {', '.join(ech0) or 'aucun'} | {', '.join(ech1) or 'aucun'} | |",
          f"| Masse (kg) | {r0['M']:.2f} | {r1['M']:.2f} | |",
          f"| KG (cm) | {r0['KG'] * 100:.2f} | {r1['KG'] * 100:.2f} | |",
          f"| LOA (m) | {r0['LOA']:.3f} | {r1['LOA']:.3f} | |",
          f"| Largeur hors-tout (m) | {r0['largeur']:.3f} | {r1['largeur']:.3f} | |", ""]
    if not r1["go"]:
        L.append("**La version arrondie ne tient pas tous les critères : ne pas l'utiliser telle quelle.**")
    S.texte(os.path.join(a.dossier, f"ARRONDI_{a.code}.md"), "\n".join(L))
    print("\n".join(L))
    return 0 if r1["go"] else 1


if __name__ == "__main__":
    sys.exit(main())
