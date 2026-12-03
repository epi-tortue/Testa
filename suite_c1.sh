#!/usr/bin/env bash
# Suite de l'affinage de C1 (après phase2_c1_affinage.sh). Reprenable : relancer reprend aux checkpoints,
# les étapes déjà faites sont sautées.
#   1. version robuste : C1 réaffiné sous les hypothèses prudentes (TESTA_SCENARIO=prudent), depuis l'optimum nominal ;
#   2. moule : run court de C1 sans tumblehome (FLARE >= 0), 2 passes ;
#   3. cotes arrondies (nominal et robuste), revalidées ;
#   4. comparatif nominal / robuste / arrondis / sans tumblehome ;
#   5. logement des batteries et du lest sur les versions arrondies ;
#   6. prédictions de la maquette sur les versions arrondies.
#
#     bash suite_c1.sh
set -u
cd "$(dirname "$0")"
PY=${PY:-.venv-1/Scripts/python}
LOG=outputs/comparaison_concepts
export PYTHONIOENCODING=utf-8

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

(export TESTA_SCENARIO=prudent TESTA_OPTIM=optim_prudent
 etape "$LOG/phase2_c1_prudent.log" --optimiser --concepts C1 --depuis "$LOG/optim" --affiner C1 --affiner-sigma 0.12) || exit 1
(export TESTA_FLARE_MIN=0 TESTA_OPTIM=optim_flare0
 etape "$LOG/phase2_c1_flare0.log" --optimiser --concepts C1 --depuis "$LOG/optim" --affiner C1 --affiner-max 2 --affiner-sigma 0.12) || exit 1

L=$LOG/suite_c1.log
echo "=== $(date '+%F %T') arrondis" >> $L
"$PY" -u arrondir.py C1 --dossier $LOG/optim >> $L 2>&1; echo "arrondi nominal $?" >> $L
TESTA_SCENARIO=prudent "$PY" -u arrondir.py C1 --dossier $LOG/optim_prudent >> $L 2>&1; echo "arrondi robuste $?" >> $L
"$PY" -u comparer_robuste.py C1 >> $L 2>&1; echo "comparatif $?" >> $L
"$PY" -u verif_amenagement.py C1 --valeurs $LOG/optim/arrondi_C1.json --sortie $LOG/optim/AMENAGEMENT_C1_arrondi.md >> $L 2>&1
echo "aménagement nominal $?" >> $L
"$PY" -u verif_amenagement.py C1 --valeurs $LOG/optim_prudent/arrondi_C1.json --sortie $LOG/optim/AMENAGEMENT_C1_robuste_arrondi.md >> $L 2>&1
echo "aménagement robuste $?" >> $L
"$PY" -u maquette.py C1 --valeurs $LOG/optim/arrondi_C1.json --nom arrondi \
    --libelle "C1 nominal, cotes arrondies (optim/arrondi_C1.json)" >> $L 2>&1; echo "maquette nominal $?" >> $L
"$PY" -u maquette.py C1 --valeurs $LOG/optim_prudent/arrondi_C1.json --nom robuste_arrondi \
    --libelle "C1 version robuste, cotes arrondies (optim_prudent/arrondi_C1.json)" >> $L 2>&1; echo "maquette robuste $?" >> $L
echo "FIN suite" >> $L
