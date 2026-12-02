# 6. Recommandation pour la maquette 1:3

[Sommaire](README.md) · Précédent : [5. Optimisation](05-resultats-optimisation.md) · Suivant : [7. Hypothèses et limites](07-hypotheses-et-limites.md)

<!-- auto:entete2 -->
> **Phase 1** : calculé le 2026-12-02 01:23, commit `1be45ba`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
>
> **Phase 2 (fin)** : calculé le 2026-12-02 04:10, commit `3a56ac9`.
<!-- fin -->

## Concept recommandé : C1-bas, crête basse et large

**Règle appliquée** :

1. seuls les concepts optimisés qui sont GO et tiennent **tous** les cas dégradés ;
2. puis le meilleur score Testa ;
3. à moins de 5 % d'écart, la plus faible force latérale.

Après optimisation, les huit concepts tiennent tous les cas. C1-bas a le meilleur score (211), devant C1-court
(194), C1 (190), C5 (179) et R0 (171).

**Attention à la façon dont on y arrive.** La règle de sélection de la phase 1, appliquée telle quelle, n'avait
retenu que R0 et C2. C1-bas avait été écarté parce que son candidat de phase 1, calé sur les seuils de l'état
intact, échouait D4. Optimisé en complément, avec un budget plus petit que R0 et C2, il tient tous les cas et
les dépasse. Sur les seuls R0 et C2, la règle aurait désigné R0. Ce choix de recommander sur tous les concepts
optimisés est noté dans le [journal de nuit](JOURNAL_DE_NUIT.md).

### Pourquoi C1-bas

- **Aucune ouverture.** Le redressement ne dépend que de la forme. Rien ne peut se boucher.
- **Une flottaison retournée étroite** : 0,25 m, la plus étroite des concepts optimisés (0,34 m pour R0,
  0,43 m pour C2). Retourné, il ne flotte que sur sa crête.
- **Moins d'énergie par kilomètre** : 2,79 Wh/km, contre 3,12 pour R0 et 3,48 pour C2. La coque est plus légère
  et moins enfoncée.
- **Assez de panneaux** malgré l'ombre de la crête (perte estimée : 15 %).
- **Le meilleur score sous toutes les hypothèses testées** dans l'étude de sensibilité. Si l'eau d'une voie d'eau reste sous le dôme au lieu de courir dans la coque, les quatre
  concepts à dôme (R0, C3, C4, C2) ne se redressent plus ; les concepts à crête, si (voir
  [7. Hypothèses](07-hypotheses-et-limites.md)).

### Ses points faibles

- Il tient D4 (25 % d'eau dans la crête) **de justesse** : 1,5 mm de GZ au plus bas. L'optimiseur s'arrête au
  bord de chaque cas, comme il le fait pour les critères de l'état intact.
- La crête mesure 22 cm de haut, la borne du concept : elle voudrait être plus haute. La crête « C1 », moins
  bornée, n'a pas fait mieux avec le même budget. C'est à revoir avec un budget plus grand.
- La force latérale est au seuil de pénalité (40 N), comme pour tous les concepts : la taille du bateau est en
  partie fixée par ce seuil (voir [5. Optimisation](05-resultats-optimisation.md#le-seuil-de-force-latérale-dessine-loptimum)).
- Franc-bord au seuil (8,1 cm pour 8 cm) et largeur au seuil (0,90 m).

![Vue 3D de la coque recommandée](img/vue_3d.png)

*Vue de la coque recommandée, avec la crête, les deux plateaux et les panneaux sur le dessus. Les tuyères ne
sont pas dessinées.*

![Coupes C1-bas optimisé](img/optim_coupes_C1-bas.png)

![Courbes GZ de C1-bas optimisé, intact et cas dégradés](img/optim_gz_degrades_C1-bas.png)

## Cotes principales, grandeur nature et à l'échelle 1:3

À l'échelle 1:3 :

- les longueurs sont divisées par 3 ;
- les surfaces, par 9 ;
- les volumes et les masses, par 27, si la maquette flotte en eau de mer. En eau douce (1000 kg/m³ au lieu de
  1025), toutes les masses de la maquette sont à multiplier en plus par 1000/1025 = 0,976 ;
- les angles et les fractions (`DEADRISE`, `FLARE`, `X_MAITRE`…) ne changent pas.

La maquette doit respecter **la masse et la hauteur de G** à l'échelle, sinon elle ne dit rien sur le
redressement.

<!-- auto:cotes -->
| Cote | Grandeur nature | Maquette 1:3 |
|---|---:|---:|
| `L_COQUE` | 1.872 | 0.624 m |
| `B_MAX` | 0.450 | 0.150 m |
| `CREUX` | 0.232 | 0.077 m |
| `DEADRISE` | 30.437 | 30.437 (sans échelle) |
| `FLARE` | -2.200 | -2.200 (sans échelle) |
| `F_BOUCHAIN` | 0.067 | 0.067 (sans échelle) |
| `W_BOUCHAIN` | 0.905 | 0.905 (sans échelle) |
| `X_MAITRE` | 0.622 | 0.622 (sans échelle) |
| `REMPL_AV` | 0.675 | 0.675 (sans échelle) |
| `REMPL_AR` | 0.898 | 0.898 (sans échelle) |
| `B_ETRAVE` | 0.159 | 0.159 (sans échelle) |
| `B_TABLEAU` | 0.993 | 0.993 (sans échelle) |
| `ROCKER_AV` | 0.149 | 0.050 m |
| `ROCKER_AR` | 0.074 | 0.025 m |
| `HAUTEUR_BOMBE` | 0.030 | 0.010 m |
| `CRETE_LARGEUR` | 0.264 | 0.088 m |
| `CRETE_HAUTEUR` | 0.220 | 0.073 m |
| `CRETE_LONGUEUR` | 2.049 | 0.683 m |
| `CRETE_X` | 0.644 | 0.644 (sans échelle) |
| `CRETE_RELEVE` | 0.001 | 0.000 m |
| `PLATEAUX_LARGEUR` | 0.895 | 0.298 m |
| Longueur hors-tout (réserve antennes comprise) | 1.902 m | 0.6341 m |
| Largeur hors-tout | 0.895 m | 0.2985 m |
| Tirant d'eau | 0.151 m | 0.0502 m |
| Franc-bord | 0.081 m | 0.0271 m |
| Masse totale | 44.472 kg | 1.6471 kg |
| KG (hauteur de G au-dessus de la quille) | 0.148 m | 0.0492 m |
| LCG (G depuis l'étrave) | 1.098 m | 0.3661 m |
| Écart des tuyères | 0.300 m | 0.1000 m |

| Masse | kg (réel) | g (1:3) | x (m, réel) | z (m, réel) |
|---|---:|---:|---:|---:|
| structure coque | 10.55 | 391 | 1.085 | 0.168 |
| batteries | 8.00 | 296 | 1.165 | 0.045 |
| electronique | 2.00 | 74 | 0.843 | 0.093 |
| divers | 1.50 | 56 | 1.165 | 0.081 |
| tuyère tribord | 1.00 | 37 | 1.648 | -0.055 |
| tuyère bâbord | 1.00 | 37 | 1.648 | -0.055 |
| crête peau | 2.90 | 107 | 0.925 | 0.361 |
| crête mousse | 4.31 | 160 | 0.925 | 0.361 |
| plateau tribord | 1.20 | 45 | 1.039 | 0.262 |
| plateau bâbord | 1.20 | 45 | 1.039 | 0.262 |
| panneaux crête | 0.66 | 24 | 0.936 | 0.487 |
| panneaux plateau tribord | 1.00 | 37 | 1.039 | 0.276 |
| panneaux plateau bâbord | 1.00 | 37 | 1.039 | 0.276 |
| lest interne | 8.15 | 302 | 1.165 | 0.015 |
<!-- fin -->

Volumes étanches :

<!-- auto:volumes -->
| Volume | Litres (réel) | Litres (1:3) |
|---|---:|---:|
| coque | 110.5 | 4.09 |
| crête | 95.7 | 3.55 |
| plateau tribord | 9.0 | 0.33 |
| plateau bâbord | 9.0 | 0.33 |
| sous le dôme | 13.2 | 0.49 |
<!-- fin -->

## Ce que la maquette doit tester en priorité

Dans l'ordre :

1. **Le redressement depuis 180°, en eau calme puis avec vagues.** Lâcher la maquette retournée, puis la
   coucher à 90°, 120° et 150°. Le calcul dit qu'aucune position n'est stable en dehors de la verticale.
   L'aire sous GZ près de 180° est faible : c'est la phase qu'il faut filmer. Mesurer le temps de
   redressement.
2. **Le cas D4 : la crête alourdie.** Ajouter dans la crête, à son centre, une masse égale à 25 % de son volume
   en eau, à l'échelle : 23,9 L réels, soit 0,89 L sur la maquette (0,91 kg en eau de mer, 0,89 kg en eau douce). C'est le cas tenu avec le moins de marge.
   Puis 10 % (D3).
3. **Le cas D8 : un plateau arraché.** Retirer un plateau et vérifier le redressement des deux côtés. La gîte
   permanente qui en résulte est un résultat à mesurer.
4. **Les cas D5 et D7** : une masse de 5 % du déplacement sur le pont, puis le lest décalé de 1 cm sur la
   maquette (3 cm réels).
5. **La position de G.** Avant tout essai, mesurer la masse et le KG réels de la maquette (pesée, essai
   d'inclinaison). Tous les verdicts dépendent de G : un écart d'1 cm réel (3 mm sur la maquette) fait plus
   que toutes les incertitudes de forme.
6. **La gîte sous le vent** (ventilateur), à comparer aux 4,7° et 10,8° calculés pour 7 et 10 m/s. C'est le
   critère qui dimensionne la raideur.

Pour comparer, une maquette de **R0 optimisé** (dôme et ailes inondables), trous ouverts puis bouchés, montrerait
directement le compromis ouvertures contre forme.

## Incertitudes restantes

- **Coefficients de traînée des tuyères et supports** : ils pèsent environ un tiers de la traînée. Ils
  changent le score de ±25 %, mais pas le classement.
- **Densité de la mousse de crête, peau de crête, masse des plateaux** : dans la sensibilité, une mousse de
  80 kg/m³ ou une peau deux fois plus lourde fait perdre un critère à C1-bas. Il faut peser une éprouvette de
  la construction réelle.
- **Eau embarquée** : modèle quasi statique. Une mousse à cellules fermées n'absorbe sans doute pas 25 % de son
  volume. D4 est alors pessimiste pour la crête, mais il couvre une crête creuse ou délaminée.
- **Vagues et dynamique** : rien de ce qui précède n'en tient compte. C'est l'objet de la maquette.
