# Résultats de la phase 2

| Indicateur | C1 |
|---|---:|
| GO | oui |
| Échecs cas dégradés | 0 |
| GZ max (cm) | 9.6 |
| GZ min 90-170° (cm) | 3.1 |
| GZ min 0-180° (cm) | 1.4 |
| AVS (°) | 180 |
| GM0 (cm) | 17.0 |
| Aire GZ 0-60° (mm.rad) | 72 |
| Gîte 7 m/s (°) | 4.6 |
| Gîte 10 m/s (°) | 10.7 |
| Stable à 90° | non |
| Flottaison retournée (m) | 0.21 |
| Panneaux proj. (m²) | 1.68 |
| Panneaux dév. (m²) | 1.68 |
| Perte ombrage (%) | 16 |
| Production (Wh/j) | 734 |
| Wh/km | 2.97 |
| Carène (N) | 2.49 |
| Appendices (N) | 1.57 |
| Air (N) | 0.48 |
| Score Testa | 247 |
| Score pénalisé (objectif) | 212.0 |
| Surface au vent (m²) | 0.76 |
| Force lat. 10 m/s (N) | 51 |
| V utile travers 10 m/s (m/s) | 0.93 |
| Dérive en crabe (°) | 27 |
| V fond debout 10 m/s (m/s) | 0.46 |
| V fond debout 12 m/s (m/s) | 0.00 |
| Pénalité vent (pts) | 35 |
| P dispo brute, journée moyenne (W) | 27.3 |
| P dispo moyenne / marge vagues (W) | 18.2 |
| P dispo mauvais mois / marge (W) | 6.6 |
| P mini travers 0,3 m/s (W) | 10 |
| P mini debout 10 m/s (W) | 8 |
| P mini debout 12 m/s (W) | 14 |
| Aileron (m²) | 0.020 |
| Aileron prof. (cm) | 5 |
| Tirant d'eau maxi (m) | 0.19 |
| Masse (kg) | 50.7 |
| Masse panneaux (kg) | 3.36 |
| KG (cm) | 16.3 |
| Stratifié (m²) | 7.08 |
| Volumes creux | 1 |
| Ouvertures vitales | 0 |
| Immersion tuyères 15° (cm) | 8.8 |
| LOA (m) | 2.38 |
| Largeur (m) | 0.90 |
| Remplissage aile (s) | - |
| Bouchage (jours) | - |
| D1 Tous les trous bouchés | - |
| D2 Trous d'une seule aile bouchés | - |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK |
| D4 Volume creux : 25 % d'eau | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -4.6 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | OK (alerte) +0.3 cm |
| D5 +5 % de masse sur le pont | OK |
| D6 +5 % de masse sous la coque | OK |
| D7 Lest décalé de 3 cm | OK |
| D8 Un plateau arraché | OK |


## Scores de phase 1 et de phase 2 : comparer la même colonne

Deux scores coexistent. Le **score Testa brut** (production solaire / énergie par km, en km/j) est la colonne « Score » des tableaux de phase 1 (243 pour C1-bas). Le **score pénalisé** est ce que les optimiseurs maximisent : score brut moins les pénalités (contraintes, manques de puissance au vent). La phase 2 y retire en plus les pénalités des cas dégradés éliminatoires, nulles pour un concept qui les tient tous (c'est le cas de tous les concepts à crête optimisés). Le 208,5 de C1-bas en phase 2 est ce score pénalisé : il n'est **pas comparable** au 243 de la phase 1, qui est un score brut. À colonne égale, les deux phases se comparent :

| Concept | Phase 1 brut | Phase 2 brut | Phase 1 pénalisé | Phase 2 pénalisé | dont pénalité vent (ph. 2) | dont cas dégradés (ph. 2) |
|---|---:|---:|---:|---:|---:|---:|
| C1 | 229.4 | 247.4 | 179.1 | 212.0 | 35.5 | 0.0 |

Le pénalisé de phase 1 ne contient pas les cas dégradés (même s'il en manque, il ne baisse pas) : pour un concept qui ne les tient pas tous (R0), seuls les scores bruts se comparent.

## Concept recommandé pour la maquette 1:3 : C1 – Tortue à crête

Règle : tous les cas dégradés tenus, puis meilleur score Testa (un écart de moins de 5 % est dans l'incertitude du modèle).

Parmi les seuls concepts retenus en phase 1 (C1-bas, C1, C1-court, C5, R0), la même règle désigne **C1**.

| Cote | C1 1:1 | C1 1:3 | C1-bas plateaux 1,1 m (option) 1:1 | C1-bas plateaux 1,1 m (option) 1:3 |
|---|---:|---:|---:|---:|
| L_COQUE | 2.350 | 0.7833 | 2.348 | 0.7828 |
| B_MAX | 0.493 | 0.1645 | 0.467 | 0.1555 |
| CREUX | 0.218 | 0.0727 | 0.209 | 0.0697 |
| DEADRISE | 26.750 | 26.7499 | 25.424 | 25.4236 |
| FLARE | 1.487 | 1.4868 | -9.915 | -9.9149 |
| F_BOUCHAIN | 0.183 | 0.1828 | 0.084 | 0.0843 |
| W_BOUCHAIN | 2.550 | 2.5498 | 2.159 | 2.1588 |
| X_MAITRE | 0.622 | 0.6221 | 0.450 | 0.4501 |
| REMPL_AV | 0.578 | 0.5780 | 0.539 | 0.5389 |
| REMPL_AR | 0.844 | 0.8439 | 0.494 | 0.4943 |
| B_ETRAVE | 0.090 | 0.0900 | 0.165 | 0.1646 |
| B_TABLEAU | 0.574 | 0.5743 | 0.693 | 0.6931 |
| ROCKER_AV | 0.137 | 0.0458 | 0.038 | 0.0125 |
| ROCKER_AR | 0.082 | 0.0273 | 0.099 | 0.0332 |
| HAUTEUR_BOMBE | 0.030 | 0.0100 | 0.030 | 0.0100 |
| CRETE_LARGEUR | 0.217 | 0.0723 | 0.251 | 0.0837 |
| CRETE_HAUTEUR | 0.233 | 0.0776 | 0.220 | 0.0733 |
| CRETE_LONGUEUR | 2.199 | 0.7329 | 2.200 | 0.7333 |
| CRETE_X | 0.650 | 0.6500 | 0.650 | 0.6500 |
| CRETE_RELEVE | 0.000 | 0.0001 | 0.082 | 0.0274 |
| PLATEAUX_LARGEUR | 0.896 | 0.2986 | 1.063 | 0.3544 |
| AILERON_AIRE | 0.020 | 0.0022 | 0.020 | 0.0022 |
| AILERON_PROF | 0.050 | 0.0167 | 0.149 | 0.0496 |
| Tirant d'eau coque (m) | 0.137 | 0.0457 | 0.129 | 0.0429 |
| Tirant d'eau maxi, aileron compris (m) | 0.187 | 0.0623 | 0.278 | 0.0925 |
| Largeur hors-tout (m) | 0.896 | 0.2986 | 1.063 | 0.3544 |
| LOA (m) | 2.380 | 0.7933 | 2.378 | 0.7928 |
| Masse totale (kg) | 50.713 | 1.8782 | 54.414 | 2.0153 |
| Lest (kg) | 9.957 | 0.3688 | 10.000 | 0.3704 |
| KG (m) | 0.163 | 0.0542 | 0.167 | 0.0558 |
| LCG (m) | 1.384 | 0.4614 | 1.201 | 0.4004 |

Échelle 1:3 (similitude de Froude) : longueurs /3, surfaces /9, masses /27 ; angles et rapports sans dimension inchangés.

Incertitudes restantes : coefficients de traînée des tuyères, masse et densité de la crête et des plateaux, centre de gravité réel, eau embarquée en mouvement, vagues. Voir docs/07-hypotheses-et-limites.md.

## Eau concentrée dans la crête : D4m (d'un bloc) et D4mc (cloisonnée)

Tests extrêmes, non éliminatoires. D4mc : crête découpée en 4 tronçons de même longueur, 25 % d'eau concentrée dans un seul (le pire des 4). Alerte si le GZ minimal passe sous 1 cm.

| Concept | D4m, GZ min | D4mc, GZ min |
|---|---:|---:|
| C1 | ÉCHEC (alerte) -4.6 cm | OK (alerte) +0.3 cm |

## Convergence

Avis automatique : un run est « en progression » si son meilleur départ a encore gagné plus de 1 point (ou 0,5 %) sur le dernier quart de ses évaluations ; sinon il est « convergé » si au moins deux départs arrivent à 2 % du meilleur score, « plateau, optimum d'un seul départ » dans le cas contraire.

| Concept | Départs | Meilleur score pénalisé | Gain sur le dernier quart | Départs à 2 % du meilleur | Avis | Courbe |
|---|---:|---:|---:|---:|---|---|
| C1 | 2 | 211.9 | +1.3 | 2 | encore en progression | convergence_C1.png |
