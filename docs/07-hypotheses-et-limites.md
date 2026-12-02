# 7. Hypothèses et limites

[Sommaire](README.md) · Précédent : [6. Recommandation](06-recommandation.md)

<!-- auto:entete2 -->
<!-- fin -->

## Ce qui est calculé, estimé, ou à vérifier

| Nature | Exemples |
|---|---|
| **Calculé** (géométrie exacte, physique sûre) | volumes, centres de carène, courbes GZ, angles d'inondation, aires de panneaux, silhouette, masse des mousses, LOA |
| **Estimé** (modèle simple, coefficients sans mesure) | traînée des appendices, Cd de fardage, dérive, ombrage, masses surfaciques, terme de vague, vent apparent, production solaire |
| **À vérifier sur maquette** | redressement réel avec vagues et dynamique, remplissage des ailes, eau embarquée en mouvement, position de G, tenue de cap |

## Toutes les hypothèses numériques

Le tableau est extrait automatiquement de `coque/params.py`. La colonne commentaire dit d'où vient la valeur.
`[cdc]` = cahier des charges de cette étude ; `[à caler]` = estimation sans mesure.

<!-- auto:hypotheses -->
<!-- fin -->

## Étude de sensibilité

Chaque coque est **figée**, puis réévaluée (maillage complet, tous les cas dégradés) en changeant une seule
hypothèse à la fois. On regarde deux choses :

- le score bouge-t-il ?
- surtout, le **classement** change-t-il, et un concept perd-il son statut « GO et tous les cas tenus » ?

Un rond est un concept qui reste GO et tient tous les cas ; une croix, un concept qui perd au moins un critère.
Les coques ne sont pas réoptimisées : une croix dit que la marge de la coque actuelle ne suffit pas, pas que le
concept est impossible.

### Candidats de la phase 1 (tous les concepts)

![Sensibilité, phase 1](img/sensibilite_phase1.png)

<!-- auto:sens_phase1 -->
<!-- fin -->

### Coques optimisées (phase 2)

![Sensibilité, phase 2](img/sensibilite_phase2.png)

<!-- auto:sens_phase2 -->
<!-- fin -->

<!-- auto:lecture_sensibilite -->
<!-- fin -->

## Limites du modèle

Voir aussi [2. Méthode](02-methode.md#ce-que-le-modèle-ignore).

- **Eau calme, quasi statique.** Tous les verdicts portent sur des courbes GZ statiques. Un redressement réel
  dépend de l'inertie, de l'amortissement et surtout des vagues.
- **Propulsion commune.** Les tuyères ont la même position relative partout (0,88 L, 9 cm sous la quille
  locale). Leur traînée de forme est forfaitaire.
- **Maillage allégé pendant la recherche.** Seuils surcotés, résultats revalidés sur le maillage complet.
  Entre les deux maillages, la largeur hors-tout diffère jusqu'à 5 mm (voir le journal de nuit).
- **Masses.** Batteries, électronique et lest aux mêmes positions que dans `masses.py`. L'aménagement réel
  (logement des batteries dans un V de fond) n'est pas vérifié ici. Le travail en cours sur ce sujet, dans
  l'arbre local non commité, n'a pas été intégré.
- **Un seul vent de calcul** pour la gîte (7 et 10 m/s de travers) et pour la force latérale.
- **Bornes.** Beaucoup de variables finissent en butée (longueur maximale, lest maximal, bombé). Les optimums
  sont donc en partie dessinés par les bornes : il faut regarder les tableaux de butées avant de tirer des
  conclusions.
