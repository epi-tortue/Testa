#!/usr/bin/env bash
# Phase 2, complément : 5 départs de plus sur C1 (départs 4 à 8) pour départager C1 et C1-bas,
# à budget égal par départ. Reprenable comme phase2.sh : relancer reprend au checkpoint.
#
#     bash phase2_c1.sh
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

etape "$LOG/phase2_c1_sup.log" --optimiser --concepts C1 --departs-sup C1=5
