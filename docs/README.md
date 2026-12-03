# Comparaison des concepts de coque d'Epi'Tortue

> **Résumé, 3 décembre 2026**
>
> - **Résultat.** Les 4 concepts à crête sont GO et tiennent tous les cas dégradés éliminatoires ; R0 et les
>   concepts à dôme ne le sont pas à 0,90 m de large. Score pénalisé (objectif) : **C1 213,7** (10 départs puis affinage, convergé),
>   C1-bas 208,5 (8 départs, convergé), C5 196,1, C1-court 169,5, R0 NO-GO.
> - **C1 contre C1-bas : 2,5 % d'écart, au-dessus du seuil de 2 %.** Même score brut (248 / 247), même énergie
>   par km. Tout l'écart vient du **modèle de vent** (pénalité 34 contre 38 points), qui dépend d'hypothèses à
>   caler : puissance disponible, marge vagues, pas de vagues dans le calcul. Sans pénalités de vent, l'écart
>   tombe à 1 point ; avec ou sans marge vagues, il reste de 4,6 points. C1 est le choix par défaut, C1-bas une
>   alternative de même valeur.
> - **Coque de la maquette 1:3 : C1, cotes arrondies** (crête au cm, coque au mm, angles au degré) :
>   209,9 points, tout tenu et revalidé dans tous les cas dégradés. Choisie sur le score. La règle « moins de tumblehome si < 2 % » ne s'est
>   pas appliquée. Elle n'aurait rien tranché : après les départs supplémentaires, C1 a autant de tumblehome que
>   C1-bas (`FLARE` −9,9° contre −10,0°).
> - **La maquette valide le redressement, elle ne départage pas C1 et C1-bas.** Ses crêtes interchangeables, en
>   8 tronçons :
>   - **16 cm** : ne doit pas se redresser ;
>   - **22 cm** et **28 cm** : doivent se redresser et tenir D4mc, D5, D7 et D8 ;
>   - **17,5 cm**, en option.
> - **Limite de redressement prédite : 18,4 cm** de hauteur de crête (6,1 cm sur la maquette). Elle va de
>   17,7 à 19,2 cm pour une erreur de KG de −2 à +2 cm : la crête de 16 cm reste nettement en dessous dans
>   toute la plage. Le tableau en fonction du G mesuré et toutes les prédictions 1:3 (GZ, masses, eau douce)
>   sont dans [6. Recommandation](06-recommandation.md).
> - **Version robuste : trop chère.** Réaffiné sous hypothèses prudentes (G +2 cm, panneaux 3 kg/m², crête
>   +20 %, Cd 1,4), C1 tient tout mais ne fait plus que 145,9 points sous hypothèses nominales (−32 %) : la
>   maquette reste sur l'optimum nominal. Sous hypothèses prudentes, celui-ci perd des marges mais se redresse
>   toujours (GZ ]0°,180°[ +1,2 cm).
> - **Batteries et lest logent** dans le V au plus bas, si le plomb est **coulé** dans le V. Avec des lingots du
>   commerce et un berceau, G monte de 0,5 à 0,9 cm : la marge de 3 cm entre 90° et 170° est perdue, pas le
>   redressement.
> - **Sans tumblehome** (`FLARE` ≥ 0, pour le moule) : −1,7 point (−0,8 %). Pour information.
> - **Travail local** (pont trapèze, lest logé, sur `pont-trapeze`) : pas intégré ; G peut changer.
> - **Crête en 8 tronçons étanches** (consigne de construction). Avec la masse des 7 cloisons (≈ 0,8 kg), le
>   pire tronçon à 25 % d'eau garde +1,4 cm de GZ sur C1. En 4 tronçons, il ne reste que +0,2 cm.
> - **LOA :** les tuyères sont comptées. Elles sont sous la coque et ne dépassent pas le tableau ; LOA 2,380 m,
>   réserve antennes de 3 cm comprise, marge 2,0 cm.
> - **Option C1-bas à plateaux de 1,1 m** : 216,8 points, mais encore en progression.
>   - Structure des plateaux non modélisée.
>   - Même en 8 tronçons, la crête noyée ne garde que +0,7 cm de GZ, sous le seuil d'alerte.
>   - Option secondaire.
> - **Sensibilité refaite** sur les optimums finaux (page 7). C1 reste devant C1-bas sous toutes les hypothèses
>   où les deux restent GO. Une crête plus lourde, des panneaux à 3 kg/m², un Cd de fardage de 1,4 ou G 2 cm
>   plus haut font perdre un critère à toutes les crêtes : il faut peser une éprouvette avant de construire.
>   Ce sont des marges, pas le redressement : le GZ reste positif de 0° à 180° dans tous les cas. Ce qui est
>   perdu :
>   - la marge de 3 cm de GZ entre 90° et 170° (il manque jusqu'à 0,8 cm) ;
>   - la gîte maxi (+4° sous 10 m/s avec un Cd de 1,4) ;
>   - le franc-bord (il manque jusqu'à 0,3 cm).
>
>   La largeur n'est jamais touchée. Détail critère par critère : page 7.
> - **Ce qui reste incertain :**
>   - la version robuste, qui n'a pas convergé ;
>   - C5 et C1-court, qui n'ont eu que 3 départs ;
>   - le modèle de vent ;
>   - la traînée des appendices ;
>   - l'ombrage.

Ces pages expliquent une étude faite avec Testa : quelle forme de coque pour un bateau autonome, électrique et
solaire, de moins de 2,40 m, qui doit **se redresser seul** après un chavirage en traversée de l'Atlantique
(Microtransat, classe Non-sailing). Elles s'adressent à quelqu'un de l'équipe qui a de bonnes bases de physique
sans être architecte naval.

<!-- auto:entete2 -->
> **Phase 1** : calculé le 2026-12-02 15:45, commit `6dea92e`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
>
> **Phase 2 (fin)** : calculé le 2026-12-03 17:44, commit `396e5d4`.
<!-- fin -->

## En 10 lignes

1. Le concept actuel (R0) se redresse parce que ses ailes creuses **se remplissent par des trous**. Si les trous
   se bouchent, le R0 d'origine reste couché presque à l'envers, sans signe avant-coureur.
2. Huit concepts ont été comparés avec la même propulsion (deux tuyères), les mêmes critères et huit cas
   dégradés (trous bouchés, eau dans un volume étanche, fouling, lest décalé, plateau arraché).
3. Ce qui compte pour se redresser : une **flottaison retournée étroite**.
4. Une crête haute et étroite redresse sans aucune ouverture : son redressement ne dépend pas de trous qui
   peuvent se boucher, ni de l'endroit où va l'eau embarquée.
5. À largeur hors-tout égale (0,90 m) et avec les critères de vent recalibrés, seuls les **concepts à crête**
   (C1, C1-bas, C1-court, C5) sont GO ; R0 n'atteint pas la vitesse utile minimale par travers de 10 m/s.
6. Optimisés avec la pénalité des cas dégradés, les quatre concepts à crête tiennent tous les cas
   éliminatoires. Une crête noyée d'un bloc (D4m) les fait tous chavirer : il faut la cloisonner.
7. Score pénalisé après optimisation : C1 214, C1-bas 209, C5 196, C1-court 170. C1 et C1-bas ont le même
   score brut ; l'écart vient du modèle de vent, encore à caler.
8. Une crête en **8 tronçons étanches** garde +1,4 cm de GZ avec un tronçon à 25 % d'eau, cloisons comprises.
9. Les marges finales sont minces : l'optimiseur s'arrête au bord de chaque critère (gîte, GZ minimal). Une crête
   plus lourde ou un G plus haut que prévu fait perdre un critère : il faut peser avant de construire.
10. **Maquette 1:3 : coque C1, crêtes interchangeables de 16, 22 et 28 cm** (17,5 cm en option), sans aucune
    ouverture, pour **valider le redressement prédit** (limite prédite : 18,4 cm), sur les cotes arrondies de C1.

## Pages

| Page | Contenu |
|---|---|
| [1. Principes](01-principes.md) | G, B, GZ, AVS ; pourquoi la flottaison retournée doit être étroite ; pourquoi les trous sont un risque |
| [2. Méthode](02-methode.md) | Ce que calcule Testa, critères, cas dégradés, traînée, vent, score, ce que le modèle ignore |
| [3. Concepts](03-concepts.md) | Les huit concepts : principe, coupes, origine, avantages et risques |
| [4. Résultats de la phase 1](04-resultats-phase1.md) | Comparaison, matrice des cas dégradés, énergie, vent, sélection |
| [5. Optimisation](05-resultats-optimisation.md) | Deux scores, convergence, C1 contre C1-bas, crête cloisonnée (4, 6, 8 tronçons), variante 1,1 m |
| [6. Recommandation](06-recommandation.md) | Coque de la maquette, crêtes interchangeables, prédictions 1:3 par crête, limite selon G, consignes de construction, LOA, cotes |
| [7. Hypothèses et limites](07-hypotheses-et-limites.md) | Toutes les hypothèses, étude de sensibilité (score brut et pénalisé), limites |
| [Journal de nuit](JOURNAL_DE_NUIT.md) | Déroulé du travail, choix faits sans validation, erreurs rencontrées |

## Refaire les calculs

```bash
python3 comparer_concepts.py                # phase 1 (environ 35 min sur 14 cœurs)
bash phase2.sh                              # phase 2 (C1-bas, C1, C1-court, C5, R0) puis variante 1,1 m ; reprise automatique
bash phase2_c1.sh                           # 5 départs supplémentaires sur C1 (--departs-sup C1=5)
bash phase2_c1_affinage.sh                  # affinage de C1 jusqu'à convergence (--affiner C1)
bash suite_c1.sh                            # version robuste, FLARE >= 0, cotes arrondies, logement, maquettes
python3 troncons_crete.py outputs/comparaison_concepts/optim outputs/comparaison_concepts/optim_plateaux110
                                            # D4mc à 4, 6, 8 tronçons, avec et sans masse des cloisons
python3 maquette.py C1 --valeurs outputs/comparaison_concepts/optim/arrondi_C1.json --nom arrondi
                                            # prédictions de la maquette 1:3 (crêtes 16, 17,5, 22, 28 cm)
python3 comparer_concepts.py --sensibilite  # sensibilité sur les candidats de phase 1 et les optimums
python3 docs/generer_figures.py             # régénère docs/img/ et les tableaux de ces pages
```

Les résultats bruts vont dans `outputs/comparaison_concepts/` (non commité). `docs/generer_figures.py` en
recopie les JSON dans `docs/donnees/` (commité), d'où il régénère les figures. Dans les pages, seuls les blocs
entre `<!-- auto:… -->` et `<!-- fin -->` sont réécrits. **Le texte autour cite des chiffres du run décrit en
tête de page : il faut le relire après un nouveau run.**
