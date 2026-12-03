# Résultats de la phase 2

| Indicateur | C1 |
|---|---:|
| GO | oui |
| Échecs cas dégradés | 0 |
| GZ max (cm) | 8.4 |
| GZ min 90-170° (cm) | 3.1 |
| GZ min 0-180° (cm) | 1.5 |
| AVS (°) | 180 |
| GM0 (cm) | 17.9 |
| Aire GZ 0-60° (mm.rad) | 63 |
| Gîte 7 m/s (°) | 4.6 |
| Gîte 10 m/s (°) | 10.8 |
| Stable à 90° | non |
| Flottaison retournée (m) | 0.27 |
| Panneaux proj. (m²) | 1.53 |
| Panneaux dév. (m²) | 1.53 |
| Perte ombrage (%) | 18 |
| Production (Wh/j) | 654 |
| Wh/km | 3.20 |
| Carène (N) | 2.72 |
| Appendices (N) | 1.61 |
| Air (N) | 0.57 |
| Score Testa | 204 |
| Score pénalisé (objectif) | 144.5 |
| Surface au vent (m²) | 0.67 |
| Force lat. 10 m/s (N) | 57 |
| V utile travers 10 m/s (m/s) | 0.79 |
| Dérive en crabe (°) | 32 |
| V fond debout 10 m/s (m/s) | 0.28 |
| V fond debout 12 m/s (m/s) | 0.00 |
| Pénalité vent (pts) | 60 |
| P dispo brute, journée moyenne (W) | 24.0 |
| P dispo moyenne / marge vagues (W) | 16.0 |
| P dispo mauvais mois / marge (W) | 5.6 |
| P mini travers 0,3 m/s (W) | 11 |
| P mini debout 10 m/s (W) | 10 |
| P mini debout 12 m/s (W) | 18 |
| Aileron (m²) | 0.020 |
| Aileron prof. (cm) | 14 |
| Tirant d'eau maxi (m) | 0.27 |
| Masse (kg) | 53.7 |
| Masse panneaux (kg) | 4.58 |
| KG (cm) | 16.2 |
| Stratifié (m²) | 6.75 |
| Volumes creux | 1 |
| Ouvertures vitales | 0 |
| Immersion tuyères 15° (cm) | 11.4 |
| LOA (m) | 2.38 |
| Largeur (m) | 0.89 |
| Remplissage aile (s) | - |
| Bouchage (jours) | - |
| D1 Tous les trous bouchés | - |
| D2 Trous d'une seule aile bouchés | - |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK |
| D4 Volume creux : 25 % d'eau | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -5.4 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | ÉCHEC (alerte) -0.1 cm |
| D5 +5 % de masse sur le pont | OK |
| D6 +5 % de masse sous la coque | OK |
| D7 Lest décalé de 3 cm | OK |
| D8 Un plateau arraché | OK |


## Scores de phase 1 et de phase 2 : comparer la même colonne

Deux scores coexistent. Le **score Testa brut** (production solaire / énergie par km, en km/j) est la colonne « Score » des tableaux de phase 1 (243 pour C1-bas). Le **score pénalisé** est ce que les optimiseurs maximisent : score brut moins les pénalités (contraintes, manques de puissance au vent). La phase 2 y retire en plus les pénalités des cas dégradés éliminatoires, nulles pour un concept qui les tient tous (c'est le cas de tous les concepts à crête optimisés). Le 208,5 de C1-bas en phase 2 est ce score pénalisé : il n'est **pas comparable** au 243 de la phase 1, qui est un score brut. À colonne égale, les deux phases se comparent :

| Concept | Phase 1 brut | Phase 2 brut | Phase 1 pénalisé | Phase 2 pénalisé | dont pénalité vent (ph. 2) | dont cas dégradés (ph. 2) |
|---|---:|---:|---:|---:|---:|---:|
| C1 | 229.4 | 204.3 | 179.1 | 144.5 | 59.8 | 0.0 |

Le pénalisé de phase 1 ne contient pas les cas dégradés (même s'il en manque, il ne baisse pas) : pour un concept qui ne les tient pas tous (R0), seuls les scores bruts se comparent.

## Concept recommandé pour la maquette 1:3 : C1 – Tortue à crête

Règle : tous les cas dégradés tenus, puis meilleur score Testa (un écart de moins de 5 % est dans l'incertitude du modèle).

Parmi les seuls concepts retenus en phase 1 (C1-bas, C1, C1-court, C5, R0), la même règle désigne **C1**.

| Cote | C1 1:1 | C1 1:3 | C1-bas plateaux 1,1 m (option) 1:1 | C1-bas plateaux 1,1 m (option) 1:3 |
|---|---:|---:|---:|---:|
| L_COQUE | 2.349 | 0.7829 | 2.348 | 0.7828 |
| B_MAX | 0.476 | 0.1586 | 0.467 | 0.1555 |
| CREUX | 0.208 | 0.0694 | 0.209 | 0.0697 |
| DEADRISE | 24.271 | 24.2707 | 25.424 | 25.4236 |
| FLARE | -9.649 | -9.6489 | -9.915 | -9.9149 |
| F_BOUCHAIN | 0.052 | 0.0519 | 0.084 | 0.0843 |
| W_BOUCHAIN | 2.491 | 2.4906 | 2.159 | 2.1588 |
| X_MAITRE | 0.689 | 0.6887 | 0.450 | 0.4501 |
| REMPL_AV | 0.522 | 0.5218 | 0.539 | 0.5389 |
| REMPL_AR | 0.880 | 0.8799 | 0.494 | 0.4943 |
| B_ETRAVE | 0.286 | 0.2862 | 0.165 | 0.1646 |
| B_TABLEAU | 0.441 | 0.4405 | 0.693 | 0.6931 |
| ROCKER_AV | 0.138 | 0.0461 | 0.038 | 0.0125 |
| ROCKER_AR | 0.006 | 0.0021 | 0.099 | 0.0332 |
| HAUTEUR_BOMBE | 0.030 | 0.0100 | 0.030 | 0.0100 |
| CRETE_LARGEUR | 0.285 | 0.0951 | 0.251 | 0.0837 |
| CRETE_HAUTEUR | 0.246 | 0.0821 | 0.220 | 0.0733 |
| CRETE_LONGUEUR | 1.713 | 0.5709 | 2.200 | 0.7333 |
| CRETE_X | 0.604 | 0.6042 | 0.650 | 0.6500 |
| CRETE_RELEVE | 0.001 | 0.0005 | 0.082 | 0.0274 |
| PLATEAUX_LARGEUR | 0.895 | 0.2983 | 1.063 | 0.3544 |
| AILERON_AIRE | 0.020 | 0.0022 | 0.020 | 0.0022 |
| AILERON_PROF | 0.140 | 0.0467 | 0.149 | 0.0496 |
| Tirant d'eau coque (m) | 0.127 | 0.0424 | 0.129 | 0.0429 |
| Tirant d'eau maxi, aileron compris (m) | 0.267 | 0.0891 | 0.278 | 0.0925 |
| Largeur hors-tout (m) | 0.895 | 0.2983 | 1.063 | 0.3544 |
| LOA (m) | 2.379 | 0.7929 | 2.378 | 0.7928 |
| Masse totale (kg) | 53.723 | 1.9897 | 54.414 | 2.0153 |
| Lest (kg) | 9.998 | 0.3703 | 10.000 | 0.3704 |
| KG (m) | 0.162 | 0.0539 | 0.167 | 0.0558 |
| LCG (m) | 1.467 | 0.4890 | 1.201 | 0.4004 |

Échelle 1:3 (similitude de Froude) : longueurs /3, surfaces /9, masses /27 ; angles et rapports sans dimension inchangés.

Incertitudes restantes : coefficients de traînée des tuyères, masse et densité de la crête et des plateaux, centre de gravité réel, eau embarquée en mouvement, vagues. Voir docs/07-hypotheses-et-limites.md.

## Eau concentrée dans la crête : D4m (d'un bloc) et D4mc (cloisonnée)

Tests extrêmes, non éliminatoires. D4mc : crête découpée en 4 tronçons de même longueur, 25 % d'eau concentrée dans un seul (le pire des 4). Alerte si le GZ minimal passe sous 1 cm.

| Concept | D4m, GZ min | D4mc, GZ min |
|---|---:|---:|
| C1 | ÉCHEC (alerte) -5.4 cm | ÉCHEC (alerte) -0.1 cm |

## Convergence

Avis automatique : un run est « en progression » si son meilleur départ a encore gagné plus de 1 point (ou 0,5 %) sur le dernier quart de ses évaluations ; sinon il est « convergé » si au moins deux départs arrivent à 2 % du meilleur score, « plateau, optimum d'un seul départ » dans le cas contraire.

| Concept | Départs | Meilleur score pénalisé | Gain sur le dernier quart | Départs à 2 % du meilleur | Avis | Courbe |
|---|---:|---:|---:|---:|---|---|
| C1 | 7 | 156.5 | +2.3 | 2 | encore en progression | convergence_C1.png |
