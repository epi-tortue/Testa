#!/usr/bin/env python3
"""Tableau côte à côte des scénarios de phase 1 (critères de vent strict / recalibré, variante
plateaux larges) -> outputs/comparaison_concepts/SCENARIOS.md

    python3 tableau_scenarios.py
"""
import json
import os
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
SCENARIOS = [  # (libellé, dossier sous outputs/)
    ("strict", "phase1_strict"),
    ("recalibré", "comparaison_concepts"),
    ("recalibré, plateaux 1,2 m", "comparaison_concepts_plateaux120"),
]
ORDRE = ["R0", "C3", "C4", "C2", "C1", "C1-court", "C1-bas", "C5"]
COLONNES = [  # (titre, clé ou fonction, format)
    ("GO", lambda r: "oui" if r["go"] else "non", "{}"),
    ("Échecs dégradés", "n_echecs", "{:d}"),
    ("Score", "score_prop", "{:.0f}"),
    ("Production (Wh/j)", "production", "{:.0f}"),
    # le scénario strict n'enregistrait pas la puissance brute : recalculée (CHARGE_BORD = 78 Wh/j)
    ("P brute (W)", lambda r: r.get("P_dispo_brut", max(0.0, r["production"] - 78.0) / 24.0), "{:.1f}"),
    ("P moy./marge (W)", "P_dispo", "{:.1f}"),
    ("P mauvais mois/marge (W)", "P_dispo_mauvais", "{:.1f}"),
    ("P mini travers (W)", "P_min_travers", "{:.0f}"),
    ("P mini face 10 (W)", "P_min_debout_10", "{:.0f}"),
    ("P mini face 12 (W)", "P_min_debout_12", "{:.0f}"),
    ("V utile travers (m/s)", "v_utile", "{:.2f}"),
    ("Crabe (°)", "derive_deg", "{:.0f}"),
    ("V fond face 10 (m/s)", "v_fond_10", "{:.2f}"),
    ("V fond face 12 (m/s)", "v_fond_12", "{:.2f}"),
    ("Pénalité vent (pts)", "penalite_vent", "{:.0f}"),
    ("Aileron (m²)", "aileron_aire", "{:.3f}"),
    ("Aileron prof. (cm)", lambda r: r["aileron_prof"] * 100, "{:.0f}"),
    ("Largeur (m)", "largeur", "{:.2f}"),
    ("Gîte 10 m/s (°)", "gite_10", "{:.1f}"),
    ("Raison NO-GO", "raison", "{}"),
]


def lire(dossier, code):
    p = os.path.join(RACINE, "outputs", dossier, f"concept_{code}.json")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def cellule(r, cle, fmt):
    try:
        v = cle(r) if callable(cle) else r.get(cle)
    except (KeyError, TypeError):
        v = None
    if v is None or v == "":
        return "-"
    if isinstance(v, float) and v == float("inf"):
        return "∞"
    return fmt.format(v)


def main():
    l = ["# Phase 1 : scénarios côte à côte", "",
         "- **strict** : travers 10 m/s et face à 10 m/s éliminatoires, puissance de la journée moyenne / 1,5 ; "
         "face à 12 m/s en mauvais mois, pénalité douce.",
         "- **recalibré** : seul le travers 10 m/s (V utile ≥ 0,3 m/s, puissance brute de la journée moyenne, sans marge "
         "vagues) est éliminatoire ; le même avec marge, la face à 10 m/s (journée moyenne) et la face à 12 m/s (mauvais "
         "mois) sont des pénalités douces proportionnelles à la puissance qui manque.",
         "- **plateaux 1,2 m** : recalibré, plateaux et largeur hors-tout jusqu'à 1,2 m (concepts à crête seulement). "
         "**La tenue structurelle des plateaux (chocs de vagues, flexion) n'est pas modélisée.**", ""]
    entete = "| Concept | Scénario | " + " | ".join(t for t, _, _ in COLONNES) + " |"
    l += [entete, "|" + "---|" * (2 + len(COLONNES))]
    for code in ORDRE:
        for lib, dossier in SCENARIOS:
            r = lire(dossier, code)
            if r is None:
                continue
            l.append(f"| {code} | {lib} | " + " | ".join(cellule(r, k, f) for _, k, f in COLONNES) + " |")
    md = "\n".join(l) + "\n"
    sortie = os.path.join(RACINE, "outputs", "comparaison_concepts", "SCENARIOS.md")
    with open(sortie, "w", encoding="utf-8") as f:
        f.write(md)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    print(md)


if __name__ == "__main__":
    main()
