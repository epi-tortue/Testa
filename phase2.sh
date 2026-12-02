#!/usr/bin/env bash
# Phase 2 complète, reprenable : relancer ce script après une interruption (coupure, reboot)
# reprend là où le calcul s'était arrêté (concepts finis sautés, départs CMA-ES repris sur
# leur checkpoint). En cas d'erreur, chaque étape est relancée automatiquement (5 essais).
#
#     bash phase2.sh
set -u
cd "$(dirname "$0")"
PY=${PY:-.venv-1/Scripts/python}
LOG=outputs/comparaison_concepts

etape() {  # etape <journal> <arguments...>
    local journal=$1; shift
    for essai in 1 2 3 4 5; do
        echo "=== essai $essai, $(date '+%F %T')" >> "$journal"
        "$PY" -u comparer_concepts.py "$@" >> "$journal" 2>&1 && { echo "FIN 0" >> "$journal"; return 0; }
        echo "ÉCHEC (code $?), reprise dans 60 s" >> "$journal"
        sleep 60
    done
    echo "FIN abandon" >> "$journal"
    return 1
}

# 1. Concepts retenus, plateaux 0,90 m : départs inégaux (C1-bas en priorité, R0 en référence)
etape "$LOG/phase2.log" --optimiser --concepts C1-bas C1 C1-court C5 R0 \
    --departs-concept C1-bas=8 C1=3 C1-court=3 C5=3 R0=2

# 2. Variante C1-bas, plateaux jusqu'à 1,1 m (tenue structurelle des plateaux non modélisée)
(
    export TESTA_PLATEAUX_MAX=1.1 TESTA_OPTIM=optim_plateaux110
    etape "$LOG/phase2_plateaux110.log" --optimiser --concepts C1-bas --departs-concept C1-bas=4
)
