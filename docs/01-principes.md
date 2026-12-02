# 1. Comment un bateau se redresse

[Sommaire](README.md) · Suivant : [2. Méthode](02-methode.md)

## Deux forces, un bras de levier

Un bateau qui flotte subit deux forces égales et opposées :

- son **poids**, appliqué au **centre de gravité G**. G ne dépend que de la répartition des masses à bord ;
- la **poussée d'Archimède**, appliquée au **centre de carène B**, le centre du volume d'eau déplacé.

Bateau droit, G et B sont sur la même verticale. Quand le bateau gîte, la forme de la partie immergée change et
B se déplace. Les deux forces ne sont plus alignées : elles forment un **couple**.

La distance horizontale entre les deux verticales s'appelle le **bras de levier GZ**. Le couple vaut
`M × g × GZ` (M : masse du bateau).

- GZ > 0 : le couple ramène le bateau vers la position droite ;
- GZ < 0 : le couple l'en éloigne ;
- GZ = 0 : le bateau est en équilibre (stable ou instable).

![Coupe à 60° de gîte, avec G, B et GZ](img/principe_gz60.png)

*Coupe réelle de la coque R0 de référence à 60° de gîte, calculée par Testa. La poussée (en B) est décalée
vers le bord qui plonge : le couple redresse le bateau. Retenir : GZ se lit directement sur la coupe, comme
l'écart horizontal entre G et B.*

## La courbe GZ et l'AVS

On calcule GZ pour toutes les gîtes de 0° (droit) à 180° (retourné) : c'est la **courbe de stabilité**.
Quelques repères :

| Grandeur | Signification |
|---|---|
| GM0 | Pente de la courbe à l'origine. Raideur pour les petites gîtes (le bateau « dur » ou « mou »). |
| GZ max | Le plus grand couple de redressement disponible. |
| AVS | *Angle of Vanishing Stability* : angle où GZ repasse à zéro. Au-delà, le bateau part à l'envers. |
| Aire sous GZ | Énergie qu'une vague doit fournir pour coucher le bateau. |

Pour un bateau **auto-redressant**, on veut GZ > 0 sur tout l'intervalle ]0°, 180°[ : il n'y a alors aucune
position stable autre que la position droite, et l'AVS vaut 180°.

## Pourquoi la flottaison retournée doit être étroite

À 180°, le bateau flotte sur son pont. La question est de savoir si cette position est stable. Comme pour un
bateau à l'endroit, la raideur à l'envers dépend surtout de la **largeur de la flottaison** : elle croît comme
le cube de cette largeur (moment d'inertie de la surface de flottaison).

- **Flottaison retournée large** : à l'envers, le bateau est aussi raide qu'un radeau. G est haut (le lest est
  maintenant en haut), mais la flottaison large suffit à le retenir. Il **reste à l'envers**.
- **Flottaison retournée étroite** : la raideur à l'envers est trop faible pour retenir un G haut placé. La
  moindre vague le fait basculer, et il **se redresse**.

![Flottaison retournée large contre étroite](img/flottaison_large_etroite.png)

*En rouge : la largeur de la flottaison, au maître-bau. À gauche, la coque R0 de référence dont les trous
sont bouchés : couchée presque à l'envers, elle s'appuie sur une aile restée sèche, loin de l'axe, et trouve là
une position stable. À droite, le concept recommandé retourné : il ne flotte que sur une surface étroite.
Retenir : un bateau se redresse s'il n'a, une fois retourné, qu'une surface étroite sur laquelle
s'appuyer.*

## Pourquoi les trous des ailes sont un risque

Le concept actuel (R0, hérité d'aXatlantic) obtient une flottaison retournée étroite d'une manière astucieuse.
Ses ailes latérales creuses sont percées de trous. Bateau à l'endroit, les ailes sont sèches et donnent de la
raideur. Bateau retourné, l'eau entre par les trous, les ailes se remplissent et ne portent plus : il ne reste
que la coque, étroite, et le bateau se redresse.

Tout repose sur **l'entrée de l'eau**. Si les trous se bouchent, les ailes restent sèches. Causes possibles :

- les anatifes, qui poussent d'environ 1 mm par jour ;
- les sargasses ou le sel ;
- un évent d'air bouché, qui empêche l'air de sortir et donc l'eau d'entrer.

Le bateau retourné flotte alors sur toute sa largeur et **reste à l'envers**. C'est une **défaillance
silencieuse** : rien ne l'annonce tant que le bateau n'a pas chaviré. Le cas dégradé D1 de cette étude teste
exactement cette défaillance.

Une piste opposée est la **forme seule** : un volume étanche haut placé (dôme, crête), sans ouverture, qui
garde la flottaison retournée étroite. Elle ne dépend d'aucune ouverture, mais ce volume prend le vent. Le
but de l'étude est de chiffrer ce compromis.
