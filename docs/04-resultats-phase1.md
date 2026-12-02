# 4. Résultats de la phase 1 : comparaison des concepts

[Sommaire](README.md) · Précédent : [3. Concepts](03-concepts.md) · Suivant : [5. Optimisation](05-resultats-optimisation.md)

<!-- auto:entete1 -->
> **Phase 1** : calculé le 2026-12-02 01:23, commit `1be45ba`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
<!-- fin -->

## Comment les candidats ont été choisis

Une géométrie de départ arbitraire avantagerait certains concepts. Pour chacun, la recherche se fait en deux
temps, avec les mêmes réglages pour tous :

1. **Balayage Sobol** de 8192 tirages, graine fixe. Les variables propres au concept balayent tout leur
   intervalle. Six variables de coque (longueur, largeur, creux, évasement, bombé, tableau) varient de ±30 %
   de leur intervalle autour du départ.
2. **Affinage CMA-ES** court (3200 évaluations, même graine), à partir du meilleur tirage.

On garde le meilleur candidat **GO à l'état intact**, revalidé sur le maillage complet.

Le cahier des charges proposait 64 tirages. Avec les 8192 tirages, R0, C3 et C4 n'ont **aucun** GO : la région
faisable des concepts à ailes est très étroite. 64 tirages n'auraient rien donné.

<!-- auto:balayage -->
| Concept | Tirages | GO | Tiennent tous les cas (sur les meilleurs GO testés) | Butées |
|---|---:|---:|---:|---|
| R0 | 8193 | 0 | 0 / 0 | L_COQUE maxi (2.35), FLARE mini (-9.99), F_BOUCHAIN mini (0.066), REMPL_AV mini (0.305), HAUTEUR_BOMBE maxi (0.2), AILE_EPAISSEUR mini (0.0401), LEST maxi (9.95) |
| C3 | 8193 | 0 | 0 / 0 | L_COQUE maxi (2.35), FLARE mini (-9.96), B_ETRAVE maxi (0.299), ROCKER_AR maxi (0.0986), HAUTEUR_BOMBE maxi (0.199), AILE_BORD mini (0.0112), LEST maxi (9.99) |
| C4 | 8193 | 0 | 0 / 0 | L_COQUE maxi (2.35), X_MAITRE mini (0.4), ROCKER_AR maxi (0.0999), HAUTEUR_BOMBE maxi (0.2), AILE_EPAISSEUR mini (0.0402), AILE_BORD mini (0.01), LEST maxi (9.95) |
| C2 | 8193 | 194 | 64 / 64 | L_COQUE maxi (2.35), FLARE maxi (30), X_MAITRE mini (0.4), REMPL_AV mini (0.309), B_TABLEAU maxi (1), ROCKER_AR maxi (0.0999), LEST maxi (10) |
| C1 | 8193 | 15 | 3 / 15 | L_COQUE maxi (2.35), B_TABLEAU mini (0.3), HAUTEUR_BOMBE mini (0.0304), CRETE_LONGUEUR maxi (2.2), PLATEAUX_LARGEUR maxi (0.9) |
| C1-court | 8193 | 128 | 11 / 64 | L_COQUE maxi (2.35), FLARE mini (-10), HAUTEUR_BOMBE mini (0.0301), CRETE_LONGUEUR maxi (1.3), PLATEAUX_LARGEUR maxi (0.899) |
| C1-bas | 8193 | 49 | 8 / 49 | L_COQUE maxi (2.35), FLARE mini (-9.37), F_BOUCHAIN mini (0.0505), REMPL_AV maxi (0.793), REMPL_AR maxi (0.899), HAUTEUR_BOMBE mini (0.0307), CRETE_LARGEUR mini (0.221), CRETE_HAUTEUR maxi (0.22), CRETE_LONGUEUR maxi (2.2), PLATEAUX_LARGEUR maxi (0.9) |
| C5 | 8193 | 17 | 3 / 17 | L_COQUE maxi (2.35), HAUTEUR_BOMBE mini (0.03), CRETE_LONGUEUR maxi (2.2), PLATEAUX_LARGEUR maxi (0.9), QUILLON_PROFONDEUR mini (0.1) |
<!-- fin -->

*La colonne « tiennent tous les cas » compte, parmi les 64 meilleurs GO du balayage, ceux qui se redressent
aussi dans tous les cas dégradés. C2 : tous ceux testés. Variantes à crête : une minorité. Concepts à ailes :
pas de GO à tester.*

## Tableau de comparaison

<!-- auto:tableau1 -->
| Indicateur | R0 | C3 | C4 | C2 | C1 | C1-court | C1-bas | C5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GO | oui | oui | oui | oui | oui | oui | oui | oui |
| Échecs cas dégradés | 0 | 6 | 1 | 0 | 1 | 1 | 1 | 1 |
| GZ max (cm) | 9.8 | 14.7 | 9.7 | 11.2 | 10.5 | 11.1 | 10.3 | 9.9 |
| GZ min 90-170° (cm) | 3.0 | 3.0 | 3.0 | 3.0 | 3.1 | 3.1 | 3.0 | 3.1 |
| AVS (°) | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |
| GM0 (cm) | 24.7 | 24.9 | 28.0 | 25.1 | 17.5 | 17.1 | 17.2 | 15.8 |
| Aire GZ 0-60° (mm.rad) | 57 | 93 | 67 | 87 | 78 | 82 | 76 | 74 |
| Gîte 7 m/s (°) | 4.9 | 4.9 | 4.9 | 4.8 | 4.7 | 4.8 | 4.9 | 4.9 |
| Gîte 10 m/s (°) | 11.0 | 10.9 | 10.9 | 10.7 | 10.7 | 10.8 | 10.8 | 10.9 |
| Stable à 90° | non | non | non | non | non | non | non | non |
| Flottaison retournée (m) | 0.34 | 0.35 | 0.37 | 0.36 | 0.20 | 0.19 | 0.21 | 0.20 |
| Panneaux proj. (m²) | 1.60 | 1.55 | 1.53 | 1.41 | 1.69 | 1.55 | 1.69 | 1.69 |
| Panneaux dév. (m²) | 2.06 | 2.00 | 1.97 | 2.33 | 1.69 | 1.55 | 1.69 | 1.69 |
| Perte ombrage (%) | 4 | 4 | 4 | 0 | 15 | 21 | 16 | 16 |
| Production (Wh/j) | 796 | 776 | 765 | 735 | 747 | 635 | 742 | 738 |
| Wh/km | 3.42 | 3.45 | 3.53 | 3.49 | 2.77 | 2.66 | 2.75 | 3.17 |
| Carène (N) | 2.92 | 2.89 | 2.96 | 2.86 | 2.34 | 2.16 | 2.34 | 2.31 |
| Appendices (N) | 1.39 | 1.39 | 1.39 | 1.39 | 1.39 | 1.39 | 1.39 | 2.04 |
| Air (N) | 0.93 | 1.00 | 1.05 | 1.10 | 0.51 | 0.52 | 0.48 | 0.50 |
| Score Testa | 233 | 225 | 217 | 211 | 270 | 239 | 270 | 233 |
| Surface au vent (m²) | 1.03 | 1.04 | 1.11 | 1.06 | 0.75 | 0.63 | 0.74 | 0.74 |
| Force lat. 10 m/s (N) | 70 | 70 | 75 | 72 | 50 | 43 | 50 | 50 |
| Dérive (°) | 38 | 38 | 39 | 37 | 33 | 31 | 32 | 30 |
| Masse (kg) | 54.1 | 54.6 | 55.0 | 52.4 | 46.1 | 40.0 | 46.9 | 49.4 |
| Masse panneaux (kg) | 4.11 | 4.00 | 3.94 | 4.65 | 3.38 | 3.10 | 3.37 | 3.38 |
| KG (cm) | 18.6 | 18.9 | 20.2 | 18.4 | 14.7 | 14.4 | 15.2 | 13.0 |
| Stratifié (m²) | 5.63 | 5.85 | 5.55 | 4.26 | 6.97 | 6.24 | 6.97 | 7.18 |
| Volumes creux | 3 | 3 | 2 | 1 | 1 | 1 | 1 | 2 |
| Ouvertures vitales | 24 | 24 | 12 | 0 | 0 | 0 | 0 | 0 |
| Immersion tuyères 15° (cm) | 4.8 | 5.0 | 4.2 | 4.2 | 6.2 | 7.3 | 8.5 | 9.3 |
| LOA (m) | 2.38 | 2.38 | 2.38 | 2.38 | 2.38 | 2.38 | 2.38 | 2.38 |
| Largeur (m) | 0.80 | 0.80 | 0.77 | 0.66 | 0.90 | 0.90 | 0.90 | 0.90 |
| Remplissage aile (s) | 119.4 | 2.9 | 93.2 | - | - | - | - | - |
| Bouchage (jours) | 4 | 10 | 4 | - | - | - | - | - |
| D1 Tous les trous bouchés | OK | ÉCHEC | OK | - | - | - | - | - |
| D2 Trous d'une seule aile bouchés | OK | ÉCHEC | - | - | - | - | - | - |
| D3 Volume scellé : 10 % d'eau | OK | ÉCHEC | OK | OK | OK | OK | OK | OK |
| D4 Volume scellé : 25 % d'eau | OK | ÉCHEC | ÉCHEC | OK | ÉCHEC | ÉCHEC | ÉCHEC | ÉCHEC |
| D5 +5 % de masse sur le pont | OK | ÉCHEC | OK | OK | OK | OK | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK | OK | OK | OK | OK | OK | OK |
| D7 Lest décalé de 3 cm | OK | ÉCHEC | OK | OK | OK | OK | OK | OK |
| D8 Un plateau arraché | - | - | - | - | OK | OK | OK | OK |
<!-- fin -->

*Tous les candidats sont GO à l'état intact. Leurs critères de raideur (GZ minimal entre 90° et 170°, gîte
sous 7 m/s) sont presque tous **au seuil** : c'est attendu, puisque le score pousse vers le plus de panneaux et
le moins de traînée possible. La ligne « Échecs cas dégradés » est la plus importante du tableau.*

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

- *Les variantes à crête échouent toutes **D4** : 25 % d'eau dans une crête en mousse pleine, ce sont plusieurs
  kilos d'eau fixés en haut du bateau. 10 % (D3) passent.*
- *Le candidat R0 passe D1 (trous bouchés). Ce n'est **pas** le R0 de référence (voir plus bas) : c'est un dos
  bombé avec des ailes, et c'est le dôme, pas l'inondation des ailes, qui le redresse.*
- *C3 échoue six cas : son candidat est calé au seuil du piège ailes sèches, la moindre dégradation le fait
  basculer.*

## Énergie et vent

![Bilan énergie](img/barres_energie.png)

*Les concepts à crête consomment le moins (Wh/km) : ils sont plus légers (40 à 49 kg contre 52 à 55 kg), donc moins enfoncés.
Leur production est comparable à celle des concepts à ailes, malgré l'ombre de la crête. Les appendices
(tuyères, supports) font environ un tiers de la traînée de tous les concepts : leur coefficient, **estimé**,
pèse lourd.*

![Vent et masse](img/barres_vent_masse.png)

*Les concepts à crête prennent environ 30 % de force latérale en moins que les concepts à dôme (R0, C3, C4,
C2). C'est l'inverse de ce qu'on attendait : ici, ce qui prend le vent est le grand dôme bombé que le
balayage choisit pour les concepts sans crête, pas la crête. La gîte sous 10 m/s est la même partout,
parce que c'est une contrainte au seuil. La dérive estimée (30 à 40°) est grande pour tous : aucun concept n'a
de plan anti-dérive. C'est un **ordre de grandeur**.*

## Une surprise : le « R0 » retenu a un dôme

Le R0 de référence (`go_reference.json`) n'est **plus GO** dans le modèle commun. Le fardage complet, les
tuyères et la largeur réellement mesurée le font sortir des critères de gîte et de largeur. Le balayage trouve
un R0 GO, mais il a :

- un pont bombé en butée (`HAUTEUR_BOMBE` à 0,20 m) ;
- des ailes minces (épaisseur en butée basse).

C'est presque un dos de baleine avec de petites ailes. Il tient le cas D1 grâce à son dôme. L'idée d'origine
d'aXatlantic (pas de dôme, des ailes qui font tout) n'apparaît pas dans les solutions GO de ce modèle.

**À vérifier sur maquette** : un R0 sans dôme, trous bouchés, reste à l'envers (voir
[1. Principes](01-principes.md), figure « large contre étroite »).

## Sélection pour la phase 2

Règle du cahier des charges, appliquée telle quelle :

1. filtre : GO à l'état intact **et** se redresse dans tous les cas dégradés qui le concernent ;
2. classement par score Testa ; à moins de 5 % d'écart, la plus faible force latérale l'emporte ;
3. les 3 premiers sont retenus ;
4. si moins de 2 concepts passent, on complète par ceux qui ont le moins d'échecs ;
5. R0 est toujours gardé comme référence.

<!-- auto:selection -->
- Filtre (GO intact et tous les cas dégradés) : R0, C2.
- Classement par score Testa (écart < 5 % : plus faible force latérale) : R0 (233, 70 N), C2 (211, 72 N).
<!-- fin -->

**Hors règle**, les six autres concepts ont aussi été optimisés, avec un budget plus petit. Le candidat de phase
1 est le meilleur GO **intact** : il est calé sur les seuils et peut échouer un cas dégradé par simple manque de
marge, pas par principe. L'optimisation avec la pénalité des cas dégradés permet de séparer les deux. Voir
[5. Optimisation](05-resultats-optimisation.md).
