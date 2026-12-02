# 4. Résultats de la phase 1 : comparaison des concepts

[Sommaire](README.md) · Précédent : [3. Concepts](03-concepts.md) · Suivant : [5. Optimisation](05-resultats-optimisation.md)

<!-- auto:entete1 -->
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
<!-- fin -->

*La colonne « tiennent tous les cas » compte, parmi les 64 meilleurs GO du balayage, ceux qui se redressent
aussi dans tous les cas dégradés. C2 : tous ceux testés. Variantes à crête : une minorité. Concepts à ailes :
pas de GO à tester.*

## Tableau de comparaison

<!-- auto:tableau1 -->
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
<!-- fin -->

**Hors règle**, les six autres concepts ont aussi été optimisés, avec un budget plus petit. Le candidat de phase
1 est le meilleur GO **intact** : il est calé sur les seuils et peut échouer un cas dégradé par simple manque de
marge, pas par principe. L'optimisation avec la pénalité des cas dégradés permet de séparer les deux. Voir
[5. Optimisation](05-resultats-optimisation.md).
