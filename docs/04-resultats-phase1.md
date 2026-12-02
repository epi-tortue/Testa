# 4. Résultats de la phase 1 : comparaison des concepts

[Sommaire](README.md) · Précédent : [3. Concepts](03-concepts.md) · Suivant : [5. Optimisation](05-resultats-optimisation.md)

<!-- auto:entete1 -->
> **Phase 1** : calculé le 2026-12-02 15:45, commit `6dea92e`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
<!-- fin -->

## Comment les candidats ont été choisis

Une géométrie de départ arbitraire avantagerait certains concepts. Pour chacun, la recherche se fait en deux
temps, avec les mêmes réglages pour tous :

1. **Balayage Sobol** de 8192 tirages, graine fixe. Les variables propres au concept balayent tout leur
   intervalle. Six variables de coque (longueur, largeur, creux, évasement, bombé, tableau) varient de ±30 %
   de leur intervalle autour du départ.
2. **Affinage CMA-ES** court (3200 évaluations, même graine), à partir du meilleur tirage.

On garde le meilleur candidat **GO à l'état intact**, revalidé sur le maillage complet.

Campagne « recalibrée » : seul le travers 10 m/s (vitesse utile d'au moins 0,3 m/s avec la puissance brute de
la journée moyenne) est un critère de vent éliminatoire ; la même chose avec la marge vagues ×1,5, la face à
10 m/s et la face à 12 m/s en mauvais mois sont des pénalités douces. Tous les concepts ont la même largeur
hors-tout maxi, 0,90 m. Voir [2. Méthode](02-methode.md).

Le cahier des charges proposait 64 tirages. Même avec 8192, les concepts à ailes (R0, C3, C4) et le dos de
baleine (C2) ne trouvent **aucun** candidat GO : leur région faisable est vide ou très étroite dans ce modèle.

<!-- auto:balayage -->
| Concept | Tirages | GO | Tiennent tous les cas (sur les meilleurs GO testés) | Butées |
|---|---:|---:|---:|---|
| R0 | 8193 | 0 | 0 / 0 | L_COQUE maxi (2.35), REMPL_AR maxi (0.9), ROCKER_AV maxi (0.149), AILE_LARGEUR maxi (0.3), AILE_EPAISSEUR maxi (0.1), AILERON_AIRE mini (0.0205) |
| C3 | 8193 | 0 | 0 / 0 | L_COQUE maxi (2.35), FLARE mini (-10), REMPL_AV mini (0.308), B_TABLEAU maxi (1), ROCKER_AR mini (3.46e-05), HAUTEUR_BOMBE maxi (0.2), AILE_EPAISSEUR mini (0.04), AILE_BORD mini (0.0102), AILERON_PROF mini (0.05), LEST maxi (10) |
| C4 | 8193 | 0 | 0 / 0 | L_COQUE maxi (2.35), FLARE mini (-9.97), B_ETRAVE maxi (0.298), B_TABLEAU maxi (1), ROCKER_AV mini (0.000555), HAUTEUR_BOMBE maxi (0.2), AILE_EPAISSEUR mini (0.04), AILE_BORD mini (0.0102), AILERON_AIRE maxi (0.12), AILERON_PROF mini (0.0501), LEST maxi (9.99) |
| C2 | 8193 | 0 | 0 / 0 | FLARE mini (-9.73), PONT_DESSUS mini (0.195), AILERON_PROF mini (0.0511), LEST maxi (10) |
| C1 | 8193 | 0 | 0 / 0 | L_COQUE maxi (2.35), HAUTEUR_BOMBE mini (0.0301), PLATEAUX_LARGEUR maxi (0.892), AILERON_AIRE mini (0.0209), AILERON_PROF maxi (0.148) |
| C1-court | 8193 | 0 | 0 / 0 | L_COQUE maxi (2.35), HAUTEUR_BOMBE mini (0.03), CRETE_LONGUEUR maxi (1.3), CRETE_RELEVE mini (0.00119), PLATEAUX_LARGEUR maxi (0.895) |
| C1-bas | 8193 | 0 | 0 / 0 | L_COQUE maxi (2.35), HAUTEUR_BOMBE mini (0.03), CRETE_HAUTEUR maxi (0.219), CRETE_LONGUEUR maxi (2.2), PLATEAUX_LARGEUR maxi (0.894), AILERON_AIRE mini (0.0201), LEST maxi (9.99) |
| C5 | 8193 | 2 | 2 / 2 | L_COQUE maxi (2.35), HAUTEUR_BOMBE mini (0.0301), CRETE_LONGUEUR maxi (2.2), CRETE_X maxi (0.647), CRETE_RELEVE mini (0.00227), PLATEAUX_LARGEUR maxi (0.893) |
<!-- fin -->

*La colonne « tiennent tous les cas » compte, parmi les meilleurs GO du balayage Sobol, ceux qui se redressent
aussi dans tous les cas dégradés. Les candidats GO des crêtes viennent surtout de l'affinage CMA-ES, pas du
balayage.*

## Tableau de comparaison

<!-- auto:tableau1 -->
| Indicateur | R0 | C3 | C4 | C2 | C1 | C1-court | C1-bas | C5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GO | non | non | non | non | oui | oui | oui | oui |
| Échecs cas dégradés | 6 | 6 | 2 | 2 | 0 | 0 | 0 | 0 |
| GZ max (cm) | 15.4 | 12.5 | 9.2 | 10.0 | 9.9 | 10.0 | 9.3 | 9.6 |
| GZ min 90-170° (cm) | 3.1 | 3.1 | 3.1 | 3.1 | 3.2 | 3.2 | 3.2 | 3.1 |
| GZ min 0-180° (cm) | 0.2 | 1.6 | 1.5 | 1.2 | 1.4 | 1.3 | 1.4 | 1.4 |
| AVS (°) | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |
| GM0 (cm) | 16.1 | 19.2 | 18.2 | 13.8 | 16.5 | 15.8 | 16.3 | 16.7 |
| Aire GZ 0-60° (mm.rad) | 31 | 75 | 41 | 46 | 73 | 74 | 70 | 72 |
| Gîte 7 m/s (°) | 3.2 | 5.2 | 5.3 | 4.8 | 4.6 | 4.6 | 4.7 | 4.6 |
| Gîte 10 m/s (°) | 5.3 | 11.8 | 11.9 | 10.7 | 10.7 | 10.8 | 10.7 | 10.7 |
| Stable à 90° | non | non | non | non | non | non | non | non |
| Flottaison retournée (m) | 0.23 | 0.30 | 0.29 | 0.29 | 0.21 | 0.21 | 0.21 | 0.19 |
| Panneaux proj. (m²) | 1.20 | 1.14 | 0.90 | 0.12 | 1.62 | 1.51 | 1.67 | 1.68 |
| Panneaux dév. (m²) | 1.20 | 1.14 | 0.90 | 0.12 | 1.62 | 1.51 | 1.67 | 1.68 |
| Perte ombrage (%) | 15 | 10 | 11 | 0 | 18 | 21 | 16 | 16 |
| Production (Wh/j) | 528 | 532 | 414 | 64 | 696 | 618 | 731 | 734 |
| Wh/km | 2.81 | 3.80 | 3.80 | 3.22 | 3.03 | 2.93 | 3.01 | 3.53 |
| Carène (N) | 2.05 | 2.84 | 2.87 | 2.22 | 2.48 | 2.36 | 2.52 | 2.37 |
| Appendices (N) | 1.61 | 2.22 | 2.25 | 2.22 | 1.62 | 1.59 | 1.60 | 2.57 |
| Air (N) | 0.64 | 0.76 | 0.69 | 0.49 | 0.54 | 0.53 | 0.49 | 0.45 |
| Score Testa | 188 | 140 | 109 | 20 | 229 | 211 | 243 | 208 |
| Score pénalisé (objectif) | -32.9 | -394.8 | -43.1 | -432.2 | 179.1 | 156.8 | 204.5 | 178.2 |
| Surface au vent (m²) | 0.77 | 0.91 | 0.90 | 0.51 | 0.73 | 0.65 | 0.76 | 0.76 |
| Force lat. 10 m/s (N) | 52 | 61 | 61 | 35 | 49 | 44 | 51 | 51 |
| V utile travers 10 m/s (m/s) | 0.62 | 0.63 | 0.46 | 0.00 | 0.85 | 0.85 | 0.87 | 0.88 |
| Dérive en crabe (°) | 35 | 40 | 48 | - | 27 | 28 | 28 | 26 |
| V fond debout 10 m/s (m/s) | 0.02 | 0.00 | 0.00 | 0.00 | 0.36 | 0.29 | 0.44 | 0.47 |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| Pénalité vent (pts) | 85 | 141 | 146 | 152 | 50 | 54 | 38 | 30 |
| P dispo brute, journée moyenne (W) | 18.7 | 18.9 | 14.0 | 0.0 | 25.7 | 22.5 | 27.2 | 27.3 |
| P dispo moyenne / marge vagues (W) | 12.5 | 12.6 | 9.3 | 0.0 | 17.2 | 15.0 | 18.2 | 18.2 |
| P dispo mauvais mois / marge (W) | 4.1 | 4.2 | 2.8 | 0.0 | 6.1 | 5.2 | 6.6 | 6.6 |
| P mini travers 0,3 m/s (W) | 12 | 15 | 13 | 8 | 10 | 10 | 10 | 9 |
| P mini debout 10 m/s (W) | 12 | 16 | 14 | 8 | 9 | 9 | 8 | 7 |
| P mini debout 12 m/s (W) | 21 | 27 | 24 | 14 | 16 | 16 | 14 | 13 |
| Aileron (m²) | 0.021 | 0.115 | 0.120 | 0.115 | 0.021 | 0.022 | 0.020 | 0.055 |
| Aileron prof. (cm) | 13 | 5 | 5 | 5 | 15 | 6 | 11 | 11 |
| Tirant d'eau maxi (m) | 0.29 | 0.16 | 0.15 | 0.17 | 0.28 | 0.18 | 0.24 | 0.21 |
| Masse (kg) | 48.6 | 52.1 | 50.9 | 36.1 | 49.9 | 46.2 | 50.8 | 48.0 |
| Masse panneaux (kg) | 2.39 | 2.28 | 1.80 | 0.25 | 3.24 | 3.02 | 3.34 | 3.37 |
| KG (cm) | 16.8 | 16.1 | 15.2 | 11.8 | 15.9 | 14.9 | 15.7 | 12.3 |
| Stratifié (m²) | 6.08 | 5.69 | 5.16 | 2.05 | 6.91 | 6.37 | 7.04 | 7.18 |
| Volumes creux | 3 | 3 | 2 | 1 | 1 | 1 | 1 | 2 |
| Ouvertures vitales | 24 | 24 | 12 | 0 | 0 | 0 | 0 | 0 |
| Immersion tuyères 15° (cm) | 8.3 | 7.3 | 6.6 | 8.2 | 9.5 | 8.7 | 6.5 | 7.6 |
| LOA (m) | 2.38 | 2.38 | 2.38 | 1.64 | 2.38 | 2.38 | 2.38 | 2.38 |
| Largeur (m) | 0.88 | 0.85 | 0.71 | 0.43 | 0.89 | 0.90 | 0.89 | 0.89 |
| Remplissage aile (s) | 335.0 | 2.9 | 108.2 | - | - | - | - | - |
| Bouchage (jours) | 4 | 10 | 4 | - | - | - | - | - |
| D1 Tous les trous bouchés | ÉCHEC | ÉCHEC | OK | - | - | - | - | - |
| D2 Trous d'une seule aile bouchés | ÉCHEC | ÉCHEC | - | - | - | - | - | - |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | ÉCHEC | ÉCHEC | ÉCHEC | ÉCHEC | OK | OK | OK | OK |
| D4 Volume creux : 25 % d'eau | ÉCHEC | ÉCHEC | ÉCHEC | ÉCHEC | OK | OK | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | - | - | ÉCHEC (alerte) -0.6 cm | - | ÉCHEC (alerte) -4.5 cm | ÉCHEC (alerte) -4.9 cm | ÉCHEC (alerte) -4.7 cm | ÉCHEC (alerte) -4.2 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | - | - | OK (alerte) +1.0 cm | - | - | - | - | - |
| D5 +5 % de masse sur le pont | ÉCHEC | ÉCHEC | OK | OK | OK | OK | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK | OK | OK | OK | OK | OK | OK |
| D7 Lest décalé de 3 cm | ÉCHEC | ÉCHEC | OK | OK | OK | OK | OK | OK |
| D8 Un plateau arraché | - | - | - | - | OK | OK | OK | OK |
<!-- fin -->

*Seuls les quatre concepts à crête (C1, C1-court, C1-bas, C5) sont GO, et tous tiennent leurs cas dégradés
éliminatoires. Leurs critères de raideur (GZ minimal entre 90° et 170°, gîte sous 7 m/s) sont **au seuil** :
c'est attendu, puisque le score pousse vers le plus de panneaux et le moins de traînée. La ligne « Score
Testa » est le score **brut** ; la ligne « Score pénalisé » retire les pénalités (voir
[5. Optimisation](05-resultats-optimisation.md#deux-scores--comparer-la-même-colonne)).*

## Courbes GZ

![Courbes GZ intactes superposées](img/gz_intact.png)

*Toutes les courbes restent positives de 0° à 180°, avec au moins 3 cm entre 90° et 170° (c'était le critère).
Les crêtes (C1, C1-court, C1-bas, C5) ont une bosse vers 30°-40°, quand les plateaux touchent l'eau, puis un creux
vers 90°. Les concepts à ailes et le dos de baleine gagnent leur second maximum vers 130°, sur le dôme.*

Les courbes de chaque concept avec ses cas dégradés :

| | |
|---|---|
| ![R0](img/gz_degrades_R0.png) | ![C3](img/gz_degrades_C3.png) |
| ![C4](img/gz_degrades_C4.png) | ![C2](img/gz_degrades_C2.png) |
| ![C1](img/gz_degrades_C1.png) | ![C1-court](img/gz_degrades_C1-court.png) |
| ![C1-bas](img/gz_degrades_C1-bas.png) | ![C5](img/gz_degrades_C5.png) |

*Trait tireté = le cas ne se redresse pas. Pointillé fin = l'autre bord, pour les cas dissymétriques. Quand deux
cas donnent la même courbe (D1 et D2 côté tribord pour R0), une seule est visible.*

## Matrice des cas dégradés

![Concepts × cas dégradés](img/heatmap_cas.png)

*Vert : se redresse. Rouge : ne se redresse plus. Gris : sans objet. À retenir :*

- *Les concepts à crête tiennent tous les cas éliminatoires. Ils échouent tous le test extrême **D4m** (25 %
  d'eau dans toute la crête en mousse, non éliminatoire) : ce sont plusieurs kilos d'eau en haut du bateau. Le
  remède, une crête cloisonnée (D4mc), est étudié en phase 2.*
- *R0 et C3 échouent six cas (dont trous bouchés, D1 et D2) : leur redressement dépend des ailes inondables.*

## Énergie et vent

![Bilan énergie](img/barres_energie.png)

*Les concepts à crête produisent le plus (620 à 735 Wh/jour) : leurs plateaux plats portent 1,5 à 1,7 m² de
panneaux, malgré l'ombre de la crête (16 à 21 %). Les appendices (tuyères, supports, aileron) font environ un
tiers de la traînée : leur coefficient, **estimé**, pèse lourd.*

![Vent et masse](img/barres_vent_masse.png)

*Par travers de 10 m/s, les concepts à crête tiennent une vitesse utile d'environ 0,85 m/s, en crabe de 26 à
28°, avec l'aileron minimal (0,02 m²). Aucun concept ne remonte un vent de face de 12 m/s avec la puissance d'un
mauvais mois : c'est une pénalité douce pour tous. La gîte sous 10 m/s est la même partout, parce que c'est une
contrainte au seuil. Dérive et vitesse sont des **ordres de grandeur**.*

## R0 n'est pas GO à 0,90 m

À largeur hors-tout maxi égale pour tous (0,90 m), aucun R0 GO n'est trouvé : son meilleur candidat échoue
la gîte moyenne contre le contact des ailes, l'inondation de l'aile basse, et six cas dégradés. Il est gardé en
phase 2 comme **référence**, avec le plus petit budget.

## Sélection pour la phase 2

Règle appliquée :

1. filtre : GO à l'état intact **et** se redresse dans tous les cas dégradés éliminatoires qui le concernent ;
2. classement par score Testa (un écart de moins de 5 % est signalé, il est dans l'incertitude du modèle) ;
3. les quatre concepts qui passent sont retenus, et R0 est gardé comme référence.

<!-- auto:selection -->
- Filtre (GO intact et tous les cas dégradés) : C1, C1-court, C1-bas, C5.
- Classement par score Testa : C1-bas (243), C1 (229), C1-court (211), C5 (208).
- R0 est ajouté comme référence d'optimisation.
<!-- fin -->
