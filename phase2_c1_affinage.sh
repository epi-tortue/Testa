#!/usr/bin/env bash
# Phase 2, affinage de C1 jusqu'à convergence : passes CMA-ES depuis l'optimum, pas réduit,
# arrêt quand une passe gagne moins de 0,3 point (8 passes au plus). Reprenable.
#
#     bash phase2_c1_affinage.sh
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

etape "$LOG/phase2_c1_affinage.log" --optimiser --concepts C1 --affiner C1 || exit 1
L=$LOG/finalisation_affinage.log
"$PY" -u troncons_crete.py $LOG/optim $LOG/optim_plateaux110 > $L 2>&1
"$PY" -u maquette.py C1 >> $L 2>&1
"$PY" -u comparer_concepts.py --sensibilite >> $L 2>&1
PYTHONIOENCODING=utf-8 "$PY" -u sensibilite_criteres.py >> $L 2>&1
"$PY" -u docs/generer_figures.py >> $L 2>&1
echo "FIN finalisation" >> $L
