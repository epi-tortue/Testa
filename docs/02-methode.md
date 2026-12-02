# 2. Ce que calcule Testa, et comment

[Sommaire](README.md) · Précédent : [1. Principes](01-principes.md) · Suivant : [3. Concepts](03-concepts.md)

## Géométrie

- **Coque** (`coque/mesh.py`) : 15 paramètres (longueur, largeur, creux, V du fond, évasement, bouchain,
  plan de forme, relèvement de quille, pont bombé). Les sections sont des courbes de Bézier, lissées en un
  maillage fermé (étanche).
- **Composants** (`coque/composants.py`) : ailes inondables (modèle `ailes.py` inchangé), ailes scellées en
  mousse, crête étanche, plateaux solaires minces, quillon porte-batterie, deux tuyères. Chaque composant est un
  volume fermé, posé sans recouvrement : les volumes s'additionnent (testé).
- **Concept** (`coque/concepts.py`) : une coque plus une liste de composants, ses propres variables et bornes,
  et un point de départ.

## Masses

Le modèle de masses reprend `masses.py` :

- batteries, électronique, divers et lest aux mêmes positions ;
- structure calculée sur les surfaces (sandwich de coque, caissons d'ailes, peau de crête, plateaux) ;
- volumes de mousse calculés sur les maillages.

Différences avec le modèle R0 historique :

- les **panneaux** sont comptés sur leur aire **développée** (la vraie surface de cellules) et placés à leur
  vrai centroïde (le modèle historique les mettait tous au sommet du pont) ;
- **deux tuyères** de `M_TUYERE` chacune remplacent le moteur unique ;
- un lest légèrement décalé latéralement ramène G dans l'axe quand le concept est dissymétrique (C4).

## Carènes inclinées et assiette libre

Pour chaque gîte, on cherche le plan d'eau qui équilibre :

1. **le poids** : le volume immergé × la masse volumique de l'eau égale la masse du bateau ;
2. **l'assiette** : le centre de carène est à l'aplomb de G dans le sens de la longueur (assiette libre).

GZ est l'écart transversal entre B et G. La courbe est calculée de 0° à 180° tous les 5°. Les deux bords sont
calculés séparément quand le bateau n'est pas symétrique.

Le calcul de volume (`coque/flottaison.py`) applique le théorème de la divergence sur les seuls triangles
immergés, sans découper le maillage. Il donne les mêmes équilibres que le moteur historique `gz.py`, à 5
micromètres près (test `test_moteur_rapide_egal_a_gz`), en environ 1 ms au lieu de 0,3 s. C'est ce qui rend
possibles le balayage de 8192 coques par concept et l'optimisation avec tous les cas dégradés.

**Ailes inondables** : une aile se remplit dès que son ouverture passe sous l'eau, et reste pleine. On repère
l'angle exact par bissection. **Piège ailes sèches** : juste après un chavirage, les ailes ne sont pas encore
pleines. Si la courbe « ailes sèches » a une position stable entre 90° et 180°, l'ouverture doit y être à au
moins 2 cm sous l'eau, sinon l'aile ne se remplit jamais.

## Critères (identiques pour tous les concepts)

Tous les critères de GZ sont évalués avec **G relevé de 1 cm** (`MARGE_KG` : environ 300 g oubliés sur le
pont).

| Critère | Seuil |
|---|---|
| GZ > 0 sur ]0°, 180°[ | aucun retour possible à l'envers |
| GZ minimal entre 90° et 170° | ≥ 3 cm |
| GM0 | ≥ 3 cm |
| Aire sous GZ de 0 à 60° | ≥ 15 mm·rad |
| Gîte sous 7 m/s (vent moyen) | ≤ 5° (production des panneaux) |
| Gîte sous 10 m/s | ≤ 12° |
| Franc-bord au repos | ≥ 8 cm |
| Ailes ou plateaux hors de l'eau | au repos, et sous 7 m/s avec 2° de marge |
| Ouvertures des ailes | immergées à plus de 25°, et 5° au-delà de la gîte sous 10 m/s |
| Haut des tuyères immergé | jusqu'à 15° de gîte, sur le plan d'eau réel |
| Assiette au repos | ≤ 5° |
| LOA, réserve antennes comprise | ≤ 2,40 m |
| Largeur hors-tout | ≤ 0,80 m (0,90 m pour les concepts à plateaux) |

Un concept est **GO** quand il respecte tous ces critères à l'état intact.

## Cas dégradés D1 à D8

Ce sont des défaillances qu'on peut avoir en mer sans le savoir. Chacune est appliquée seule.

| Code | Cas | Modèle |
|---|---|---|
| D1 | Tous les trous bouchés | les ailes inondables ne se remplissent jamais |
| D2 | Trous d'une seule aile bouchés | aile tribord sèche, bâbord normale ; deux bords calculés |
| D3 | Volume scellé avec 10 % d'eau | chaque volume testé seul, le pire retenu. Mousse : eau absorbée, fixe, au centre du volume. Pont intérieur : 10 % du volume sous le dôme, en eau libre (surface horizontale) dans toute la coque |
| D4 | Même chose avec 25 % d'eau | idem |
| D5 | +5 % du déplacement sur le pont | au centroïde des panneaux |
| D6 | +5 % du déplacement sous la coque | au centroïde de la carène mouillée |
| D7 | Lest décalé de 3 cm sur le côté | deux bords calculés |
| D8 | Un plateau solaire arraché | volume, masse et panneaux d'un côté retirés |

**Verdict « se redresse »** : la courbe GZ (G relevé de 1 cm) ne laisse qu'**une** position stable, et à moins
de 20° de la verticale. Aucun piège ailes sèches ne doit exister.

Pour un cas symétrique, ce verdict est exactement « GZ > 0 sur ]0°, 180°[ ». Pour un cas dissymétrique (D2,
D7, D8), le bateau prend une petite gîte permanente : GZ est alors forcément négatif d'un côté près de 0°, et
le critère strict serait toujours faux. C'est pourquoi on regarde les positions stables sur le tour complet.

## Traînée

Énergie pour parcourir 1 km à 1 m/s, en Wh/km. Elle compte trois termes :

- **Carène** : modèle historique (`propulsion.py`). Frottement ITTC-57, facteur de forme, terme de vague
  forfaitaire.
- **Appendices** (nouveau) : tuyères, supports, quillon. Pour chacun, surface mouillée × coefficient de
  frottement, plus une traînée de forme forfaitaire `Cd × aire frontale`. Les coefficients sont **estimés**
  (« à caler »).
- **Air** : surface frontale (coque, ailes, crête, chant des plateaux) dans un vent apparent de 2 m/s.

Rendements : hélice 0,50, chaîne électrique 0,85.

## Vent

- **Silhouette latérale** : réunion des profils de tous les volumes hors de l'eau, plus `ANTENNES_AIRE`.
- **Force latérale sous 10 m/s** : `½ ρ_air V² Cd S`, avec Cd = 1,1 (plaque).
- **Gîte sous le vent** : modèle historique (`vent.py`). Couple du vent sur la silhouette et, quand le bateau
  gîte, sur le plateau solaire, comparé à `M g GZ`.
- **Dérive estimée** : vitesse transversale à laquelle la traînée de la carène, poussée de côté (Cd = 1), égale
  la force du vent. Elle est exprimée en angle par rapport à une route à 1 m/s. C'est un **ordre de grandeur** :
  aucun concept n'a de plan anti-dérive.

## Production et score

- **Production** : aire projetée des panneaux × 85 % de couverture × 615 Wh/m²/jour × cos(gîte sous 7 m/s).
- **Ombrage** (nouveau) : un dôme ou une crête cache une partie du ciel aux panneaux voisins. La perte est
  calculée sur la coupe au maître-bau, pour un ciel uniforme : c'est une **estimation**.
- **Score Testa** = production (Wh/jour) / consommation (Wh/km). Il se lit en « km parcourus par jour avec
  l'énergie du jour ».

Dans l'optimisation, chaque critère violé retire des points : **200 points par cm de GZ manquant** et 20
points par degré. En phase 2 s'ajoutent :

- **300 points par cas dégradé en échec**, plus 200 points par cm de GZ manquant dans ce cas. 300 points,
  c'est l'ordre de grandeur d'un score entier : un concept qui échoue un cas est donc toujours battu par un
  concept qui les tient tous ;
- **5 points par newton** de force latérale au-delà de 40 N (40 N de trop coûtent autant qu'1 cm de GZ).

## Deux précisions de maillage

- Le balayage et l'optimisation utilisent un maillage allégé (41 stations), avec des seuils surcotés de 1 mm, de
  0,1° et de 8 mm sur la largeur.
- Tout résultat publié est **revalidé sur le maillage complet** (61 stations) : c'est ce chiffre qui figure
  dans les tableaux.

## Ce que le modèle ignore

- **Les vagues** : tout est calculé en eau calme. Un bateau peut chavirer plus tôt dans une vague déferlante,
  et se redresser grâce à elle.
- **La dynamique** : la courbe GZ est quasi statique. Inertie, amortissement, durée du chavirage et période de
  roulis ne sont pas modélisés (la période n'est qu'estimée).
- **L'eau embarquée qui bouge** : dans D3/D4, l'eau libre suit la gîte instantanément. Son mouvement réel, en
  retard et en ballottement, n'est pas modélisé. L'eau qui entre ou sort des ailes pendant le roulis non plus.
- **La vitesse de remplissage des ailes** : elle est calculée à part (Torricelli) et ne modifie pas la courbe.
- **La structure** : aucun calcul de résistance. Les masses de structure viennent de masses surfaciques
  forfaitaires.
- **La tenue de cap** : la dérive est un ordre de grandeur. La direction différentielle n'est pas simulée.
- **Le fouling** n'est vu que par sa masse (D5, D6), pas par la traînée qu'il ajoute.
