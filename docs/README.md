# Comparaison des concepts de coque d'Epi'Tortue

Ces pages expliquent une étude faite avec Testa : quelle forme de coque pour un bateau autonome, électrique et
solaire, de moins de 2,40 m, qui doit **se redresser seul** après un chavirage en traversée de l'Atlantique
(Microtransat, classe Non-sailing). Elles s'adressent à quelqu'un de l'équipe qui a de bonnes bases de physique
sans être architecte naval.

<!-- auto:entete2 -->
> **Phase 1** : calculé le 2026-12-02 01:23, commit `1be45ba`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
>
> **Phase 2 (fin)** : calculé le 2026-12-02 04:10, commit `3a56ac9`.
<!-- fin -->

## En 10 lignes

1. Le concept actuel (R0) se redresse parce que ses ailes creuses **se remplissent par des trous**. Si les trous
   se bouchent, le R0 d'origine reste couché presque à l'envers, sans signe avant-coureur.
2. Huit concepts ont été comparés avec la même propulsion (deux tuyères), les mêmes critères et huit cas
   dégradés (trous bouchés, eau dans un volume étanche, fouling, lest décalé, plateau arraché).
3. Ce qui compte pour se redresser : une **flottaison retournée étroite**.
4. Dans le modèle commun, le R0 GO trouvé a toujours un **dôme** de 20 cm (la borne). C'est alors le dôme qui le
   redresse, même trous bouchés.
5. Calés au plus juste sur l'état intact, la plupart des candidats échouent un cas dégradé, surtout D4
   (25 % d'eau dans la crête).
6. Optimisés avec la pénalité des cas dégradés, **les huit concepts tiennent tous les cas**.
7. Les concepts à **crête** consomment le moins et ont la meilleure production nette : C1-bas a le meilleur
   score (211), devant C1-court (194), C1 (190), C5 (179) et R0 (171).
8. Si l'eau d'une voie d'eau reste sous le dôme, les concepts à dôme ne se redressent plus ; les crêtes, si.
9. Les marges finales sont minces : l'optimiseur s'arrête au bord de chaque critère. La taille du bateau dépend
   du seuil de force latérale choisi (40 N).
10. **Recommandation pour la maquette 1:3 : C1-bas, crête basse et large**, sans aucune ouverture.

## Pages

| Page | Contenu |
|---|---|
| [1. Principes](01-principes.md) | G, B, GZ, AVS ; pourquoi la flottaison retournée doit être étroite ; pourquoi les trous sont un risque |
| [2. Méthode](02-methode.md) | Ce que calcule Testa, critères, cas dégradés, traînée, vent, score, ce que le modèle ignore |
| [3. Concepts](03-concepts.md) | Les huit concepts : principe, coupes, origine, avantages et risques |
| [4. Résultats de la phase 1](04-resultats-phase1.md) | Comparaison, matrice des cas dégradés, énergie, vent, sélection |
| [5. Optimisation](05-resultats-optimisation.md) | Avant/après, convergence, marges, variantes, seuil de force latérale |
| [6. Recommandation](06-recommandation.md) | Concept retenu, cotes à l'échelle 1:3, essais prioritaires |
| [7. Hypothèses et limites](07-hypotheses-et-limites.md) | Toutes les hypothèses, étude de sensibilité, limites |
| [Journal de nuit](JOURNAL_DE_NUIT.md) | Déroulé du travail, choix faits sans validation, erreurs rencontrées |

## Refaire les calculs

```bash
python3 comparer_concepts.py                # phase 1 (environ 35 min sur 14 cœurs)
python3 comparer_concepts.py --optimiser    # phase 2 sur la sélection, reprise automatique
python3 comparer_concepts.py --optimiser --concepts C1 C1-bas C1-court C5 C4 C3 --budget 3000 --departs 2
python3 comparer_concepts.py --sensibilite
python3 comparer_concepts.py --variantes
python3 docs/generer_figures.py             # régénère docs/img/ et les tableaux de ces pages
```

Les résultats bruts vont dans `outputs/comparaison_concepts/` (non commité). `docs/generer_figures.py` en
recopie les JSON dans `docs/donnees/` (commité), d'où il régénère les figures. Dans les pages, seuls les blocs
entre `<!-- auto:… -->` et `<!-- fin -->` sont réécrits. **Le texte autour cite des chiffres du run décrit en
tête de page : il faut le relire après un nouveau run.**
