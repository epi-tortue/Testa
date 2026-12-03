# 5. Résultats de la phase 2 : optimisation

[Sommaire](README.md) · Précédent : [4. Phase 1](04-resultats-phase1.md) · Suivant : [6. Recommandation](06-recommandation.md)

<!-- auto:entete2 -->
> **Phase 1** : calculé le 2026-12-02 15:45, commit `6dea92e`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
>
> **Phase 2 (fin)** : calculé le 2026-12-03 17:44, commit `396e5d4`.
<!-- fin -->

## Ce qui a été optimisé

Phase 2 de la campagne « recalibrée » (critères de vent revus, même largeur hors-tout maxi de 0,90 m pour tous
les concepts). L'optimiseur maximise le **score pénalisé** :

- le **score Testa brut** (production solaire / énergie par km, en km/jour) ;
- moins les pénalités des **contraintes de l'état intact** (GZ, gîte, franc-bord, largeur, LOA…) ;
- moins les **pénalités douces de vent** : 5 points par watt qui manque pour tenir le travers 10 m/s avec la
  marge vagues ×1,5, la face à 10 m/s (journée moyenne) et la face à 12 m/s (mauvais mois) ;
- moins **300 points par cas dégradé éliminatoire en échec**, plus 200 points par cm de GZ manquant.

Le seul critère de vent éliminatoire est le travers 10 m/s : vitesse utile d'au moins 0,3 m/s avec la puissance
brute de la journée moyenne, sans marge vagues. D4m (25 % d'eau dans la crête d'un bloc) et D4mc (crête
cloisonnée, 25 % d'eau dans un tronçon) sont des tests extrêmes : **rapportés, jamais éliminatoires**.

Méthode : un run CMA-ES court (1600 évaluations) depuis le candidat de phase 1, puis plusieurs départs de
6000 évaluations, avec reprise automatique après interruption. Le budget est inégal, par choix : C1-bas en a le
plus, R0 (référence) le moins. C1 a reçu 5 départs de plus après coup pour le départager de C1-bas à budget
égal. Chaque optimum est revalidé sur le maillage complet, au pas de 5°, dans tous les cas dégradés.

<!-- auto:plan -->
- C1-bas 8, C1 3, C1-court 3, C5 3, R0 2 départs de 6000 évaluations, durée estimée 5.0 h (calculé le 2026-12-02 16:06, commit `6dea92e`).
- C1 : 5 départs supplémentaires, lancés après coup.
- Durées réelles : R0 37 min, C1 167 min, C1-court 52 min, C1-bas 131 min, C5 58 min.
<!-- fin -->

## Deux scores : comparer la même colonne

Le **score Testa brut** est la colonne « Score Testa » des tableaux de phase 1 (243 pour C1-bas). Le **score
pénalisé** est ce que l'optimiseur maximise (208,5 pour C1-bas en phase 2). **Ces deux nombres ne sont pas
comparables.** L'objectif lui-même ne change presque pas d'une phase à l'autre : la phase 2 ajoute seulement la
pénalité des cas dégradés éliminatoires, nulle pour tous les concepts à crête optimisés. À colonne égale, la
phase 2 améliore tous les concepts à crête :

<!-- auto:scores_phases -->
Deux scores coexistent. Le **score Testa brut** (production solaire / énergie par km, en km/j) est la colonne « Score » des tableaux de phase 1 (243 pour C1-bas). Le **score pénalisé** est ce que les optimiseurs maximisent : score brut moins les pénalités (contraintes, manques de puissance au vent). La phase 2 y retire en plus les pénalités des cas dégradés éliminatoires, nulles pour un concept qui les tient tous (c'est le cas de tous les concepts à crête optimisés). Le 208,5 de C1-bas en phase 2 est ce score pénalisé : il n'est **pas comparable** au 243 de la phase 1, qui est un score brut. À colonne égale, les deux phases se comparent :

| Concept | Phase 1 brut | Phase 2 brut | Phase 1 pénalisé | Phase 2 pénalisé | dont pénalité vent (ph. 2) | dont cas dégradés (ph. 2) |
|---|---:|---:|---:|---:|---:|---:|
| R0 | 187.7 | 24.8 | -32.9 | -452.3 | 177.1 | 0.0 |
| C1 | 229.4 | 248.2 | 179.1 | 213.7 | 34.5 | 0.0 |
| C1-court | 210.9 | 216.1 | 156.8 | 169.6 | 46.5 | 0.0 |
| C1-bas | 242.7 | 246.6 | 204.5 | 208.5 | 38.1 | 0.0 |
| C5 | 208.1 | 219.8 | 178.2 | 196.2 | 23.6 | 0.0 |

Le pénalisé de phase 1 ne contient pas les cas dégradés (même s'il en manque, il ne baisse pas) : pour un concept qui ne les tient pas tous (R0), seuls les scores bruts se comparent.
<!-- fin -->

## Tableau après optimisation

<!-- auto:tableau2 -->
| Indicateur | R0 | C1 | C1-court | C1-bas | C5 |
|---|---:|---:|---:|---:|---:|
| GO | non | oui | oui | oui | oui |
| Échecs cas dégradés | 0 | 0 | 0 | 0 | 0 |
| GZ max (cm) | 10.9 | 9.4 | 9.8 | 9.5 | 9.3 |
| GZ min 90-170° (cm) | 3.1 | 3.1 | 3.1 | 3.1 | 3.1 |
| GZ min 0-180° (cm) | 1.1 | 1.4 | 1.3 | 1.4 | 1.5 |
| AVS (°) | 180 | 180 | 180 | 180 | 180 |
| GM0 (cm) | 12.8 | 17.3 | 15.1 | 16.6 | 17.4 |
| Aire GZ 0-60° (mm.rad) | 51 | 70 | 72 | 71 | 70 |
| Gîte 7 m/s (°) | 4.3 | 4.6 | 4.6 | 4.6 | 4.7 |
| Gîte 10 m/s (°) | 9.2 | 10.7 | 10.8 | 10.7 | 10.7 |
| Stable à 90° | non | non | non | non | non |
| Flottaison retournée (m) | 0.34 | 0.20 | 0.21 | 0.21 | 0.16 |
| Panneaux proj. (m²) | 0.18 | 1.68 | 1.51 | 1.68 | 1.70 |
| Panneaux dév. (m²) | 0.18 | 1.68 | 1.51 | 1.68 | 1.70 |
| Perte ombrage (%) | 10 | 16 | 21 | 16 | 17 |
| Production (Wh/j) | 83 | 735 | 623 | 733 | 734 |
| Wh/km | 3.36 | 2.96 | 2.88 | 2.97 | 3.34 |
| Carène (N) | 2.32 | 2.48 | 2.32 | 2.45 | 2.39 |
| Appendices (N) | 2.26 | 1.57 | 1.59 | 1.61 | 2.29 |
| Air (N) | 0.56 | 0.48 | 0.50 | 0.49 | 0.42 |
| Score Testa | 25 | 248 | 216 | 247 | 220 |
| Score pénalisé (objectif) | -452.3 | 213.7 | 169.6 | 208.5 | 196.2 |
| Surface au vent (m²) | 0.35 | 0.76 | 0.62 | 0.76 | 0.78 |
| Force lat. 10 m/s (N) | 24 | 51 | 42 | 51 | 53 |
| V utile travers 10 m/s (m/s) | 0.00 | 0.93 | 0.88 | 0.88 | 0.97 |
| Dérive en crabe (°) | - | 27 | 27 | 27 | 28 |
| V fond debout 10 m/s (m/s) | 0.00 | 0.47 | 0.34 | 0.45 | 0.51 |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Pénalité vent (pts) | 177 | 34 | 46 | 38 | 24 |
| P dispo brute, journée moyenne (W) | 0.2 | 27.4 | 22.7 | 27.3 | 27.3 |
| P dispo moyenne / marge vagues (W) | 0.1 | 18.2 | 15.1 | 18.2 | 18.2 |
| P dispo mauvais mois / marge (W) | 0.0 | 6.6 | 5.3 | 6.6 | 6.6 |
| P mini travers 0,3 m/s (W) | 9 | 9 | 9 | 9 | 8 |
| P mini debout 10 m/s (W) | 10 | 8 | 8 | 8 | 7 |
| P mini debout 12 m/s (W) | 17 | 14 | 15 | 14 | 11 |
| Aileron (m²) | 0.120 | 0.020 | 0.020 | 0.020 | 0.020 |
| Aileron prof. (cm) | 6 | 5 | 8 | 13 | 7 |
| Tirant d'eau maxi (m) | 0.22 | 0.19 | 0.19 | 0.25 | 0.16 |
| Masse (kg) | 35.1 | 50.3 | 44.1 | 50.0 | 47.0 |
| Masse panneaux (kg) | 0.35 | 3.36 | 3.02 | 3.36 | 3.40 |
| KG (cm) | 13.8 | 16.0 | 14.1 | 15.3 | 12.0 |
| Stratifié (m²) | 2.17 | 7.02 | 6.25 | 6.97 | 7.26 |
| Volumes creux | 3 | 1 | 1 | 1 | 2 |
| Ouvertures vitales | 24 | 0 | 0 | 0 | 0 |
| Immersion tuyères 15° (cm) | 11.2 | 9.5 | 9.7 | 9.1 | 3.7 |
| LOA (m) | 1.08 | 2.38 | 2.38 | 2.38 | 2.38 |
| Largeur (m) | 0.54 | 0.90 | 0.90 | 0.90 | 0.90 |
| Remplissage aile (s) | 24.6 | - | - | - | - |
| Bouchage (jours) | 4 | - | - | - | - |
| D1 Tous les trous bouchés | OK | - | - | - | - |
| D2 Trous d'une seule aile bouchés | OK | - | - | - | - |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK | OK | OK | OK | OK |
| D4 Volume creux : 25 % d'eau | OK | OK | OK | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | - | ÉCHEC (alerte) -4.7 cm | ÉCHEC (alerte) -4.8 cm | ÉCHEC (alerte) -4.7 cm | ÉCHEC (alerte) -5.1 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | - | OK (alerte) +0.3 cm | OK (alerte) +0.2 cm | OK (alerte) +0.2 cm | OK (alerte) +0.3 cm |
| D5 +5 % de masse sur le pont | OK | OK | OK | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK | OK | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK | OK | OK | OK |
| D8 Un plateau arraché | - | OK | OK | OK | OK |
<!-- fin -->

![Matrice des cas dégradés après optimisation](img/heatmap_optim.png)

![Courbes GZ après optimisation](img/gz_optim.png)

## Convergence

Avis automatique, pour chaque run : « encore en progression » si le meilleur départ a gagné plus de 1 point
(ou 0,5 %) sur le dernier quart de ses évaluations ; sinon « convergé » si au moins deux départs arrivent à 2 %
du meilleur score ; sinon « plateau, optimum d'un seul départ ».

<!-- auto:convergence -->
| Concept | Départs | Meilleur score pénalisé | Gain sur le dernier quart | Départs à 2 % du meilleur | Avis |
|---|---:|---:|---:|---:|---|
| R0 | 2 | -451.7 | +1.9 | 2 | **convergé (optimum retrouvé par plusieurs départs)** |
| C1 | 10 | 213.7 | +0.2 | 7 | **convergé (optimum retrouvé par plusieurs départs)** |
| C1-court | 3 | 169.5 | +1.6 | 1 | **encore en progression** |
| C1-bas | 8 | 208.5 | +0.9 | 5 | **convergé (optimum retrouvé par plusieurs départs)** |
| C5 | 3 | 196.1 | +1.3 | 1 | **encore en progression** |
| C1-bas, plateaux 1,1 m | 4 | 216.8 | +2.2 | 1 | **encore en progression** |
<!-- fin -->

| | |
|---|---|
| ![C1-bas](img/convergence_C1-bas.png) | ![C1](img/convergence_C1.png) |
| ![C1-court](img/convergence_C1-court.png) | ![C5](img/convergence_C5.png) |
| ![R0](img/convergence_R0.png) | ![C1-bas, plateaux 1,1 m](img/convergence_C1-bas_plateaux110.png) |

<!-- texte:convergence -->
**Lecture.** C1-bas a convergé : 5 de ses 8 départs arrivent à 2 % du meilleur score. C1, après ses 5 départs
supplémentaires, avait 5 départs sur 8 à 2 % du meilleur (213,1), mais son meilleur départ gagnait encore
1,4 point sur le dernier quart. Il a donc été **affiné jusqu'à convergence** : deux passes repartant de
l'optimum, 213,1 → 213,5 → 213,7, la seconde gagnant moins de 0,3 point. Il a convergé (7 départs sur 10 à 2 % du
meilleur), et son avance sur C1-bas passe à 2,5 %. C1-court et C5 n'ont eu que 3 départs et progressent encore, mais leur retard sur C1 (44 et
17 points) dépasse largement ce qui reste à gagner au vu des courbes. La variante à 1,1 m (4 départs) progresse
encore aussi : son 216,8 est un minimum.

## C1 et C1-bas : le calcul les départage par la coque

C1 et C1-bas sont **le même modèle paramétrique** (coque, crête en mousse, deux plateaux solaires, aileron). Ils
ne diffèrent que par les bornes de la crête : C1-bas est limité à 22 cm de haut et 22 à 42 cm de large. Les deux
optimums finissent pourtant avec presque la même crête, environ 22 cm sur 22 cm. Ce qui les sépare, c'est la
**forme de la coque** et l'aileron :

<!-- auto:duo_variables -->
| Variable | C1 | C1-bas |
|---|---:|---:|
| `DEADRISE` | 26.461 | 22.741 |
| `FLARE` | -9.641 | -9.976 |
| `F_BOUCHAIN` | 0.226 | 0.501 |
| `W_BOUCHAIN` | 2.028 | 2.780 |
| `REMPL_AV` | 0.421 | 0.623 |
| `B_TABLEAU` | 0.375 | 0.441 |
| `ROCKER_AR` | 0.067 | 0.052 |
| `CRETE_HAUTEUR` | 0.233 | 0.220 |
| `CRETE_X` | 0.537 | 0.593 |
| `CRETE_RELEVE` | 0.000 | 0.024 |
| `AILERON_PROF` | 0.053 | 0.126 |
<!-- fin -->

Échanger les crêtes entre les deux coques optimisées ne change le score pénalisé que de 1 à 2 points. Le choix
entre C1 et C1-bas est donc un choix de **coque** : forme du fond, du tableau, traînée, tenue au vent. C'est ce
que le calcul sait comparer, pas la maquette.

**L'écart vient du modèle de vent.** Les deux coques ont le même score brut et la même énergie par kilomètre ;
l'écart de score pénalisé est presque entièrement celui des pénalités de vent (vitesse utile par travers de
10 m/s, puissance pour tenir face au vent). Ce modèle repose sur des hypothèses **à caler** : la puissance
disponible (production solaire, charge de bord de 78 Wh/j, facteur du mauvais mois), la marge vagues ×1,5, et
un calcul **sans vagues** (vent seul, eau plate, dérive et traînée d'aileron estimées). Un écart de quelques
points n'est pas plus solide que ces hypothèses : voir l'étude de sensibilité, page
[7. Hypothèses](07-hypotheses-et-limites.md#étude-de-sensibilité), où l'on voit quand l'ordre s'inverse.

<!-- auto:duo -->
| Indicateur | C1 | C1-bas | C1-bas 1,1 m |
|---|---:|---:|---:|
| GZ min 0-180° (cm) | 1.4 | 1.4 | 1.5 |
| Flottaison retournée (m) | 0.20 | 0.21 | 0.23 |
| Production (Wh/j) | 735 | 733 | 881 |
| Wh/km | 2.96 | 2.97 | 3.25 |
| Carène (N) | 2.48 | 2.45 | 2.76 |
| Appendices (N) | 1.57 | 1.61 | 1.61 |
| Air (N) | 0.48 | 0.49 | 0.60 |
| Score Testa | 248 | 247 | 271 |
| Score pénalisé (objectif) | 213.7 | 208.5 | 216.9 |
| V utile travers 10 m/s (m/s) | 0.93 | 0.88 | 0.97 |
| Dérive en crabe (°) | 27 | 27 | 24 |
| Pénalité vent (pts) | 34 | 38 | 54 |
| Tirant d'eau maxi (m) | 0.19 | 0.25 | 0.28 |
| Masse (kg) | 50.3 | 50.0 | 54.4 |
| KG (cm) | 16.0 | 15.3 | 16.7 |
<!-- fin -->

<!-- texte:duo -->
**Lecture.** Même production (734 Wh/j), même énergie par km (2,97 Wh/km), même score brut (248 contre 247).
L'écart de score pénalisé, 213,7 contre 208,5 (2,5 %), vient de la pénalité de vent (34 contre 38 points) : C1
garde 0,93 m/s de vitesse utile par travers de 10 m/s, C1-bas 0,88 m/s. C1 l'obtient avec un fond plus en V
(`DEADRISE` 26,7° contre 22,7°), un bouchain plus bas et plus vif, et un aileron court (5 cm de profondeur
contre 13). Son tirant d'eau maxi est aussi plus faible (0,19 m contre 0,25 m). Après les départs
supplémentaires, C1 a autant de tumblehome que C1-bas (`FLARE` -9,9° contre -10,0°) : les deux coques sont
aussi simples, ou aussi compliquées, à fabriquer.

## Eau dans la crête : D4m, D4mc et nombre de tronçons

25 % du volume de la crête plein d'eau (D4m) fait chavirer tous les concepts à crête : c'est plusieurs kilos
d'eau tout en haut du bateau. Cloisonner la crête en tronçons étanches limite l'eau à un seul tronçon (D4mc).

<!-- auto:d4mc -->
| Concept | D4m, crête d'un bloc | D4mc, crête en 4 tronçons |
|---|---:|---:|
| C1 | ÉCHEC (alerte) -4.7 cm | OK (alerte) +0.3 cm |
| C1-court | ÉCHEC (alerte) -4.8 cm | OK (alerte) +0.2 cm |
| C1-bas | ÉCHEC (alerte) -4.7 cm | OK (alerte) +0.2 cm |
| C5 | ÉCHEC (alerte) -5.1 cm | OK (alerte) +0.3 cm |
<!-- fin -->

Sur les optimums finaux, sans réoptimisation, avec 4, 6 et 8 tronçons :

<!-- auto:troncons -->
Optimums de phase 2 (optim), sans réoptimisation. Un seul tronçon contient 25 % de son volume en eau, à la gîte où cette eau pèse le plus ; on garde le pire tronçon. GZ min = plus petit bras de redressement sur ]0°, 180°[ (KG + 1 cm). Seuil d'alerte 1 cm. Premier tableau : cloisons étanches et sans masse.

| Concept | D4m (crête d'un bloc) | 4 tronçons (pire) | 6 tronçons (pire) | 8 tronçons (pire) |
|---|---:|---:|---:|---:|
| C1 | -4.7 cm | +0.3 cm (3/4) | +1.2 cm (4/6) | +1.5 cm (7/8) |
| C1-court | -4.8 cm | +0.2 cm (2/4) | +1.1 cm (2/6) | +1.4 cm (7/8) |
| C1-bas | -4.7 cm | +0.2 cm (3/4) | +1.0 cm (5/6) | +1.5 cm (7/8) |
| C5 | -5.1 cm | +0.3 cm (3/4) | +1.0 cm (5/6) | +1.5 cm (7/8) |

Avec la masse des cloisons (2.4 kg/m², n - 1 cloisons à la section locale de la crête) : GZ min du pire tronçon, masse ajoutée, et GZ min intact (sans cloisons -> avec).

| Concept | 4 tronçons | 6 tronçons | 8 tronçons |
|---|---|---|---|
| C1 | **+0.3 cm**, +0.33 kg, intact +1.4 -> +1.4 cm | **+1.0 cm**, +0.55 kg, intact +1.4 -> +1.4 cm | **+1.4 cm**, +0.77 kg, intact +1.4 -> +1.4 cm |
| C1-court | **+0.0 cm**, +0.41 kg, intact +1.3 -> +1.3 cm | **+0.8 cm**, +0.68 kg, intact +1.3 -> +1.2 cm | **+1.2 cm**, +0.92 kg, intact +1.3 -> +1.2 cm |
| C1-bas | **+0.1 cm**, +0.34 kg, intact +1.4 -> +1.4 cm | **+0.9 cm**, +0.56 kg, intact +1.4 -> +1.4 cm | **+1.3 cm**, +0.79 kg, intact +1.4 -> +1.4 cm |
| C5 | **+0.2 cm**, +0.28 kg, intact +1.5 -> +1.5 cm | **+0.9 cm**, +0.47 kg, intact +1.5 -> +1.4 cm | **+1.3 cm**, +0.66 kg, intact +1.5 -> +1.4 cm |

GZ min de chaque tronçon, tronçon 1 = x minimal (cm) :

| Concept | Tronçons | GZ min |
|---|---:|---|
| C1 | 4 | +0.9 ; +0.4 ; +0.3 ; +0.8 |
| C1 | 6 | +1.7 ; +1.2 ; +1.2 ; +1.2 ; +1.2 ; +1.4 |
| C1 | 8 | +1.7 ; +1.7 ; +1.7 ; +1.6 ; +1.6 ; +1.6 ; +1.5 ; +1.6 |
| C1-court | 4 | +0.9 ; +0.2 ; +0.2 ; +0.9 |
| C1-court | 6 | +1.8 ; +1.1 ; +1.1 ; +1.1 ; +1.1 ; +1.3 |
| C1-court | 8 | +1.9 ; +1.6 ; +1.5 ; +1.5 ; +1.5 ; +1.5 ; +1.4 ; +1.6 |
| C1-bas | 4 | +1.1 ; +0.5 ; +0.2 ; +0.5 |
| C1-bas | 6 | +1.6 ; +1.4 ; +1.2 ; +1.1 ; +1.0 ; +1.4 |
| C1-bas | 8 | +1.7 ; +1.6 ; +1.6 ; +1.6 ; +1.5 ; +1.5 ; +1.5 ; +1.6 |
| C5 | 4 | +1.2 ; +0.6 ; +0.3 ; +0.5 |
| C5 | 6 | +1.8 ; +1.5 ; +1.4 ; +1.2 ; +1.0 ; +1.4 |
| C5 | 8 | +1.9 ; +1.8 ; +1.8 ; +1.8 ; +1.7 ; +1.6 ; +1.5 ; +1.9 |
<!-- fin -->

**Consigne de construction : crête en 8 tronçons étanches** (environ 27 cm de long chacun en grandeur réelle,
9 cm sur la maquette). Avec la masse des 7 cloisons (environ 0,8 kg), le pire tronçon garde +1,4 cm de
GZ sur C1 (+1,2 à +1,3 cm sur les autres), au-dessus du seuil d'alerte de 1 cm. Avec 4 tronçons, la marge
tombe à +0,2 cm ; avec 6, elle est juste au seuil (+1,0 cm sur C1). Au-delà de 8, le gain est faible : le GZ minimal avec un tronçon noyé est alors presque celui de l'état
intact. Les cloisons ne sont **pas** comptées dans les optimisations (elles ajoutent environ 0,8 kg et relèvent
KG d'environ 3 mm) : leur effet est mesuré ici, après coup.

## Variante C1-bas à plateaux de 1,1 m

> **La tenue structurelle des plateaux n'est pas modélisée** : ni les chocs de vagues sur les plateaux en
> porte-à-faux, ni leur flexion, ni le renfort qu'il faudrait. Seule la masse surfacique des plateaux est
> comptée. Cette variante n'est qu'une option, à n'envisager qu'avec un essai de tenue des plateaux.

<!-- auto:variante110 -->
| Indicateur | C1-bas | C1-bas 1,1 m |
|---|---:|---:|
| GZ min 0-180° (cm) | 1.4 | 1.5 |
| Gîte 10 m/s (°) | 10.7 | 11.0 |
| Flottaison retournée (m) | 0.21 | 0.23 |
| Panneaux proj. (m²) | 1.68 | 2.00 |
| Production (Wh/j) | 733 | 881 |
| Wh/km | 2.97 | 3.25 |
| Carène (N) | 2.45 | 2.76 |
| Appendices (N) | 1.61 | 1.61 |
| Air (N) | 0.49 | 0.60 |
| Score Testa | 247 | 271 |
| Score pénalisé (objectif) | 208.5 | 216.9 |
| V utile travers 10 m/s (m/s) | 0.88 | 0.97 |
| Dérive en crabe (°) | 27 | 24 |
| Pénalité vent (pts) | 38 | 54 |
| Tirant d'eau maxi (m) | 0.25 | 0.28 |
| Masse (kg) | 50.0 | 54.4 |
| KG (cm) | 15.3 | 16.7 |
| Largeur (m) | 0.90 | 1.06 |
| D1 Tous les trous bouchés | - | - |
| D2 Trous d'une seule aile bouchés | - | - |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK | OK |
| D4 Volume creux : 25 % d'eau | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -4.7 cm | ÉCHEC (alerte) -6.1 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | OK (alerte) +0.2 cm | ÉCHEC (alerte) -0.5 cm |
| D5 +5 % de masse sur le pont | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK |
| D8 Un plateau arraché | OK | OK |
<!-- fin -->

| Coupes | Courbes GZ |
|---|---|
| ![coupes C1-bas 1,1 m](img/optim_coupes_C1-bas_plateaux110.png) | ![GZ C1-bas 1,1 m](img/optim_gz_degrades_C1-bas_plateaux110.png) |

<!-- texte:variante110 -->
**Lecture.** Des plateaux de 1,1 m de large (au lieu de 0,90 m) produisent 20 % de plus (881 contre 733 Wh/j)
pour 4,4 kg de plus. Le score brut monte de 247 à 271, mais le fardage et la pénalité de vent aussi (54 contre
38 points) : le score pénalisé ne gagne que 8 points (216,8 au lieu de 208,5, 4 départs, encore en
progression). La crête noyée tient moins bien : avec 4 tronçons D4mc échoue (-0,5 cm) et, **même en
8 tronçons avec la masse des cloisons, le pire tronçon ne garde que +0,7 cm de GZ, sous le seuil d'alerte de
1 cm** (contre +1,3 à +1,4 cm à 0,90 m ; détail dans `donnees/optim_plateaux110/TRONCONS_CRETE.md`). Ajouté à la
structure non modélisée, cela fait de la variante 1,1 m une option secondaire.

## R0 : la référence reste NO-GO

À largeur hors-tout égale (0,90 m), R0 reste NO-GO, avant comme après optimisation (2 départs) : il n'atteint pas
la vitesse utile minimale par travers de 10 m/s, et ses scores (brut et pénalisé) s'effondrent quand
l'optimiseur essaie de satisfaire ses contraintes. Il est gardé comme référence : la comparaison est équitable.

## Coupes et courbes GZ des concepts optimisés

| Coupes | Courbes GZ, intact et cas dégradés |
|---|---|
| ![C1](img/optim_coupes_C1.png) | ![C1](img/optim_gz_degrades_C1.png) |
| ![C1-bas](img/optim_coupes_C1-bas.png) | ![C1-bas](img/optim_gz_degrades_C1-bas.png) |
| ![C1-court](img/optim_coupes_C1-court.png) | ![C1-court](img/optim_gz_degrades_C1-court.png) |
| ![C5](img/optim_coupes_C5.png) | ![C5](img/optim_gz_degrades_C5.png) |
| ![R0](img/optim_coupes_R0.png) | ![R0](img/optim_gz_degrades_R0.png) |

<details><summary>Variables et marges de chaque concept</summary>

### C1

<!-- auto:variables_C1 -->
| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.347 | 2.35 | 1 à 2.35 | **butée** |
| `B_MAX` | 0.4942 | 0.4621 | 0.25 à 0.5 |  |
| `CREUX` | 0.2167 | 0.2152 | 0.15 à 0.55 |  |
| `DEADRISE` | 22.42 | 26.46 | 0 à 45 |  |
| `FLARE` | -7.213 | -9.641 | -10 à 30 | **butée** |
| `F_BOUCHAIN` | 0.8865 | 0.226 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 2.878 | 2.028 | 0.2 à 3 |  |
| `X_MAITRE` | 0.6717 | 0.636 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.3443 | 0.4209 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.4018 | 0.8854 | 0.3 à 0.9 |  |
| `B_ETRAVE` | 0.2889 | 0.02115 | 0.02 à 0.3 | **butée** |
| `B_TABLEAU` | 0.3394 | 0.3748 | 0.3 à 1 |  |
| `ROCKER_AV` | 0.1459 | 0.1342 | 0 à 0.15 |  |
| `ROCKER_AR` | 0.09654 | 0.06676 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.03015 | 0.03 | 0.03 à 0.2 | **butée** |
| `CRETE_LARGEUR` | 0.2188 | 0.214 | 0.1 à 0.35 |  |
| `CRETE_HAUTEUR` | 0.2045 | 0.233 | 0.1 à 0.45 |  |
| `CRETE_LONGUEUR` | 1.942 | 2.2 | 1.5 à 2.2 | **butée** |
| `CRETE_X` | 0.562 | 0.5371 | 0.35 à 0.65 |  |
| `CRETE_RELEVE` | 0.07222 | 2.08e-05 | 0 à 0.15 | **butée** |
| `PLATEAUX_LARGEUR` | 0.8921 | 0.896 | 0.45 à 0.9 | **butée** |
| `AILERON_AIRE` | 0.02094 | 0.02004 | 0.02 à 0.12 | **butée** |
| `AILERON_PROF` | 0.1481 | 0.05297 | 0.05 à 0.15 |  |
| `LEST` | 9.769 | 9.92 | 0 à 10 | **butée** |
<!-- fin -->

<!-- auto:marges_C1 -->
| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.12 | >= 3.00 | +0.12 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.43 | >= 0.00 | +1.43 cm |
| GM0 (KG+1cm) | 17.30 | >= 3.00 | +14.30 cm |
| aire GZ 0-60° | 70.48 | >= 15.00 | +55.48 mm.rad |
| gîte sous 10 m/s | 10.69 | <= 12.00 | +1.31 ° |
| gîte sous 7 m/s | 4.62 | <= 5.00 | +0.38 ° |
| franc-bord | 8.10 | >= 8.00 | +0.10 cm |
| immersion des tuyères | 9.52 | >= 0.00 | +9.52 cm |
| vitesse utile, travers 10 m/s | 0.93 | >= 0.30 | +0.63 m/s |
| assiette au repos | 0.01 | <= 5.00 | +4.99 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 10.63 | >= 0.00 | +10.63 cm |
| contact - gîte moyenne | 8.72 | >= 2.00 | +6.72 ° |
<!-- fin -->

### C1-bas

<!-- auto:variables_C1-bas -->
| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.349 | 2.35 | 1 à 2.35 | **butée** |
| `B_MAX` | 0.4527 | 0.4683 | 0.25 à 0.5 |  |
| `CREUX` | 0.2094 | 0.2062 | 0.15 à 0.55 |  |
| `DEADRISE` | 23.46 | 22.74 | 0 à 45 |  |
| `FLARE` | -8.535 | -9.976 | -10 à 30 | **butée** |
| `F_BOUCHAIN` | 0.4498 | 0.5006 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 2.491 | 2.78 | 0.2 à 3 |  |
| `X_MAITRE` | 0.5181 | 0.6419 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.5817 | 0.6233 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.876 | 0.878 | 0.3 à 0.9 |  |
| `B_ETRAVE` | 0.1121 | 0.0304 | 0.02 à 0.3 |  |
| `B_TABLEAU` | 0.6109 | 0.4407 | 0.3 à 1 |  |
| `ROCKER_AV` | 0.1133 | 0.1257 | 0 à 0.15 |  |
| `ROCKER_AR` | 0.09443 | 0.05244 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.03001 | 0.03 | 0.03 à 0.2 | **butée** |
| `CRETE_LARGEUR` | 0.2298 | 0.2201 | 0.22 à 0.42 | **butée** |
| `CRETE_HAUTEUR` | 0.2193 | 0.22 | 0.08 à 0.22 | **butée** |
| `CRETE_LONGUEUR` | 2.2 | 2.199 | 1.5 à 2.2 | **butée** |
| `CRETE_X` | 0.6139 | 0.593 | 0.35 à 0.65 |  |
| `CRETE_RELEVE` | 0.02088 | 0.02368 | 0 à 0.15 |  |
| `PLATEAUX_LARGEUR` | 0.8938 | 0.8959 | 0.45 à 0.9 | **butée** |
| `AILERON_AIRE` | 0.02013 | 0.02001 | 0.02 à 0.12 | **butée** |
| `AILERON_PROF` | 0.1097 | 0.1257 | 0.05 à 0.15 |  |
| `LEST` | 9.987 | 9.822 | 0 à 10 | **butée** |
<!-- fin -->

<!-- auto:marges_C1-bas -->
| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.14 | >= 3.00 | +0.14 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.40 | >= 0.00 | +1.40 cm |
| GM0 (KG+1cm) | 16.58 | >= 3.00 | +13.58 cm |
| aire GZ 0-60° | 70.98 | >= 15.00 | +55.98 mm.rad |
| gîte sous 10 m/s | 10.72 | <= 12.00 | +1.28 ° |
| gîte sous 7 m/s | 4.64 | <= 5.00 | +0.36 ° |
| franc-bord | 8.11 | >= 8.00 | +0.11 cm |
| immersion des tuyères | 9.05 | >= 0.00 | +9.05 cm |
| vitesse utile, travers 10 m/s | 0.88 | >= 0.30 | +0.58 m/s |
| assiette au repos | 0.30 | <= 5.00 | +4.70 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 9.98 | >= 0.00 | +9.98 cm |
| contact - gîte moyenne | 7.91 | >= 2.00 | +5.91 ° |
<!-- fin -->

### C1-court

<!-- auto:variables_C1-court -->
| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.346 | 2.35 | 1 à 2.35 | **butée** |
| `B_MAX` | 0.4515 | 0.3979 | 0.25 à 0.5 |  |
| `CREUX` | 0.2074 | 0.1931 | 0.15 à 0.55 |  |
| `DEADRISE` | 22.4 | 23.31 | 0 à 45 |  |
| `FLARE` | -4.309 | -8.876 | -10 à 30 |  |
| `F_BOUCHAIN` | 0.4433 | 0.3446 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 2.19 | 2.986 | 0.2 à 3 | **butée** |
| `X_MAITRE` | 0.6791 | 0.6892 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.7024 | 0.3817 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.777 | 0.8967 | 0.3 à 0.9 | **butée** |
| `B_ETRAVE` | 0.2047 | 0.07289 | 0.02 à 0.3 |  |
| `B_TABLEAU` | 0.8422 | 0.9985 | 0.3 à 1 | **butée** |
| `ROCKER_AV` | 0.1061 | 0.1129 | 0 à 0.15 |  |
| `ROCKER_AR` | 0.08651 | 0.01772 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.03 | 0.03004 | 0.03 à 0.2 | **butée** |
| `CRETE_LARGEUR` | 0.2166 | 0.2195 | 0.1 à 0.35 |  |
| `CRETE_HAUTEUR` | 0.2931 | 0.2819 | 0.1 à 0.45 |  |
| `CRETE_LONGUEUR` | 1.297 | 1.3 | 0.5 à 1.3 | **butée** |
| `CRETE_X` | 0.6097 | 0.6151 | 0.55 à 0.9 |  |
| `CRETE_RELEVE` | 0.001194 | 0.0002924 | 0 à 0.15 | **butée** |
| `PLATEAUX_LARGEUR` | 0.8955 | 0.896 | 0.45 à 0.9 | **butée** |
| `AILERON_AIRE` | 0.02214 | 0.02001 | 0.02 à 0.12 | **butée** |
| `AILERON_PROF` | 0.05661 | 0.07876 | 0.05 à 0.15 |  |
| `LEST` | 8.485 | 7.012 | 0 à 10 |  |
<!-- fin -->

<!-- auto:marges_C1-court -->
| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.13 | >= 3.00 | +0.13 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.28 | >= 0.00 | +1.28 cm |
| GM0 (KG+1cm) | 15.08 | >= 3.00 | +12.08 cm |
| aire GZ 0-60° | 72.29 | >= 15.00 | +57.29 mm.rad |
| gîte sous 10 m/s | 10.84 | <= 12.00 | +1.16 ° |
| gîte sous 7 m/s | 4.63 | <= 5.00 | +0.37 ° |
| franc-bord | 8.10 | >= 8.00 | +0.10 cm |
| immersion des tuyères | 9.74 | >= 0.00 | +9.74 cm |
| vitesse utile, travers 10 m/s | 0.88 | >= 0.30 | +0.58 m/s |
| assiette au repos | 0.14 | <= 5.00 | +4.86 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 10.21 | >= 0.00 | +10.21 cm |
| contact - gîte moyenne | 8.21 | >= 2.00 | +6.21 ° |
<!-- fin -->

### C5

<!-- auto:variables_C5 -->
| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.35 | 2.35 | 1 à 2.35 | **butée** |
| `B_MAX` | 0.4685 | 0.4229 | 0.25 à 0.5 |  |
| `CREUX` | 0.1882 | 0.1773 | 0.15 à 0.55 |  |
| `DEADRISE` | 20.55 | 17.68 | 0 à 45 |  |
| `FLARE` | -4.103 | -9.986 | -10 à 30 | **butée** |
| `F_BOUCHAIN` | 0.4221 | 0.4817 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 1.479 | 1.824 | 0.2 à 3 |  |
| `X_MAITRE` | 0.6234 | 0.4017 | 0.4 à 0.7 | **butée** |
| `REMPL_AV` | 0.6731 | 0.533 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.7279 | 0.8119 | 0.3 à 0.9 |  |
| `B_ETRAVE` | 0.1728 | 0.1677 | 0.02 à 0.3 |  |
| `B_TABLEAU` | 0.7778 | 0.7647 | 0.3 à 1 |  |
| `ROCKER_AV` | 0.1107 | 0.00684 | 0 à 0.15 |  |
| `ROCKER_AR` | 0.02617 | 0.09992 | 0 à 0.1 | **butée** |
| `HAUTEUR_BOMBE` | 0.03014 | 0.03 | 0.03 à 0.2 | **butée** |
| `CRETE_LARGEUR` | 0.1954 | 0.1728 | 0.1 à 0.35 |  |
| `CRETE_HAUTEUR` | 0.2322 | 0.2454 | 0.1 à 0.45 |  |
| `CRETE_LONGUEUR` | 2.196 | 2.198 | 1.5 à 2.2 | **butée** |
| `CRETE_X` | 0.6471 | 0.3524 | 0.35 à 0.65 | **butée** |
| `CRETE_RELEVE` | 0.00227 | 0.001242 | 0 à 0.15 | **butée** |
| `PLATEAUX_LARGEUR` | 0.893 | 0.8958 | 0.45 à 0.9 | **butée** |
| `QUILLON_PROFONDEUR` | 0.1086 | 0.1112 | 0.1 à 0.15 |  |
| `AILERON_AIRE` | 0.05523 | 0.02 | 0.02 à 0.12 | **butée** |
| `AILERON_PROF` | 0.1058 | 0.06706 | 0.05 à 0.15 |  |
| `LEST` | 6.866 | 6.141 | 0 à 10 |  |
<!-- fin -->

<!-- auto:marges_C5 -->
| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.13 | >= 3.00 | +0.13 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.47 | >= 0.00 | +1.47 cm |
| GM0 (KG+1cm) | 17.38 | >= 3.00 | +14.38 cm |
| aire GZ 0-60° | 69.77 | >= 15.00 | +54.77 mm.rad |
| gîte sous 10 m/s | 10.69 | <= 12.00 | +1.31 ° |
| gîte sous 7 m/s | 4.67 | <= 5.00 | +0.33 ° |
| franc-bord | 8.12 | >= 8.00 | +0.12 cm |
| immersion des tuyères | 3.71 | >= 0.00 | +3.71 cm |
| vitesse utile, travers 10 m/s | 0.97 | >= 0.30 | +0.67 m/s |
| assiette au repos | 0.82 | <= 5.00 | +4.18 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 9.01 | >= 0.00 | +9.01 cm |
| contact - gîte moyenne | 6.71 | >= 2.00 | +4.71 ° |
<!-- fin -->

### R0

<!-- auto:variables_R0 -->
| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.35 | 1.052 | 1 à 2.35 |  |
| `B_MAX` | 0.2634 | 0.3816 | 0.25 à 0.5 |  |
| `CREUX` | 0.2794 | 0.3015 | 0.15 à 0.55 |  |
| `DEADRISE` | 23.6 | 31.06 | 0 à 45 |  |
| `FLARE` | -2.812 | -9.994 | -10 à 30 | **butée** |
| `F_BOUCHAIN` | 0.609 | 0.2247 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 2.389 | 1.907 | 0.2 à 3 |  |
| `X_MAITRE` | 0.6642 | 0.5105 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.673 | 0.3002 | 0.3 à 0.8 | **butée** |
| `REMPL_AR` | 0.9 | 0.6411 | 0.3 à 0.9 |  |
| `B_ETRAVE` | 0.214 | 0.2999 | 0.02 à 0.3 | **butée** |
| `B_TABLEAU` | 0.7115 | 1 | 0.3 à 1 | **butée** |
| `ROCKER_AV` | 0.1486 | 0.0621 | 0 à 0.15 |  |
| `ROCKER_AR` | 0.08729 | 0.07321 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.1945 | 0.179 | 0.03 à 0.2 |  |
| `AILE_LARGEUR` | 0.2995 | 0.05021 | 0.05 à 0.3 | **butée** |
| `AILE_EPAISSEUR` | 0.09997 | 0.0961 | 0.04 à 0.1 |  |
| `AILE_BORD` | 0.01894 | 0.01003 | 0.01 à 0.08 | **butée** |
| `AILERON_AIRE` | 0.02052 | 0.1199 | 0.02 à 0.12 | **butée** |
| `AILERON_PROF` | 0.1304 | 0.0551 | 0.05 à 0.15 |  |
| `LEST` | 8.811 | 9.999 | 0 à 10 | **butée** |
<!-- fin -->

<!-- auto:marges_R0 -->
| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.11 | >= 3.00 | +0.11 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.11 | >= 0.00 | +1.11 cm |
| GM0 (KG+1cm) | 12.85 | >= 3.00 | +9.85 cm |
| aire GZ 0-60° | 51.46 | >= 15.00 | +36.46 mm.rad |
| gîte sous 10 m/s | 9.23 | <= 12.00 | +2.77 ° |
| gîte sous 7 m/s | 4.30 | <= 5.00 | +0.70 ° |
| franc-bord | 13.63 | >= 8.00 | +5.63 cm |
| immersion des tuyères | 11.21 | >= 0.00 | +11.21 cm |
| vitesse utile, travers 10 m/s | -0.00 | >= 0.30 | -0.30 m/s |
| assiette au repos | 0.10 | <= 5.00 | +4.90 ° |
| LOA | 1.08 | <= 2.40 | +1.32 m |
| largeur hors-tout | 0.54 | <= 0.90 | +0.37 m |
| garde des ailes/plateaux | 2.94 | >= 0.00 | +2.94 cm |
| contact - gîte moyenne | 2.24 | >= 2.00 | +0.24 ° |
| inondation aile basse | 31.25 | >= 25.00 | +6.25 ° |
| inondation - gîte fort | 22.02 | >= 5.00 | +17.02 ° |
| trous au piège ailes sèches | 100.00 | >= 2.00 | +98.00 cm |
<!-- fin -->

</details>
