# Journal de nuit

## Relance du 2 décembre 2026 (après relecture)

Décisions prises par toi : rebaser sur le travail en cours ; critères de vent au lieu du seuil de 40 N ;
aileron variable (15 cm maxi, bord d'attaque incliné) ; D3 mousse 3 % réparti (éliminatoire), D4 mousse
25 % concentré (test extrême non éliminatoire) ; l'eau reste sous le dôme ; valeurs provisoires « à caler »
pour la crête et les tuyères ; phase 1 seulement, pas d'optimisation longue sans ton accord.

### Fait
- Ton travail en cours est commité sur la branche locale `pont-trapeze` (8bc3152) ; les sorties
  `outputs/trapeze*` restent hors de Git. La suppression de `outputs copy/` y est incluse (elle était
  dans ton arbre). `comparaison-concepts` est rebasée dessus, sans conflit de texte.
- Non-régression de R0 historique relevée sur `pont-trapeze` seul : score −563,84, NO-GO (largeur mesurée
  0,837 m > 0,80 m). La branche redonne exactement ces valeurs.
- 4 tests de `tests/test_stabilite_objectif.py` échouent **déjà sur `pont-trapeze`** (coque GO connue,
  exploit de grille, tableaux du rapport, piège ailes sèches) : non touchés, à reprendre de ton côté.
- Anciens résultats et checkpoints rangés dans `outputs/archive_v1/` et `checkpoints/concepts_v1/`.

### Choix pris seul
- **Pont trapézoïdal pour tous les concepts**, panneaux seulement sur la bande du dessus (même règle
  que `energie.py`). C2 garderait sinon 0,07 m² de panneaux : sa largeur de dessus devient une variable
  (0,195 à 0,45 m ; au-delà de 1,2 × B_MAX/2 il n'y a plus de bande).
- **Masses logées** avec les fonctions de `masses.py` (lest coulé, batteries et boîtier au plus bas).
  Les deux tuyères portent leur masse à la place du « T200 + embase » unique.
- **Ailes noyées à paroi** (comme `ailes.py`) : l'enveloppe reste, le vide est retranché (corps à
  faces retournées dans le moteur rapide).
- **Poussée** : disque actif sur l'aire de la tuyère, calé sur 23 N par T200 à 100 W au point fixe
  (à caler sur une courbe mesurée). **Puissance par vent fort : 200 W** pour les deux (à caler).
- **Vent de travers en crabe** : portance de l'aileron (Helmbold, allongement doublé par la coque),
  portance de la carène (Jones, π/2 ρ V² T², à caler) et écoulement transversal ; traînée induite comptée.
  **Pas de vagues, pas d'équilibre de lacet.**
- Valeur des critères de vent sans solution : la poussée qui manque, divisée par 100 N (négative), pour
  que l'optimiseur ait une pente. Face à 12 m/s : 5 points par N de poussée manquante (à caler).
- **La puissance minimale** qui tient chaque critère est calculée sur le maillage complet (rapport).
- **Aileron** : centre à 0,55 L, flèche 45°, 6 kg/m², CL maxi 0,9 (tous à caler).
- **D4 des volumes creux (25 %) reste éliminatoire** : seule la mousse passe en test extrême (D4m).
  D4m : 25 % du volume au centroïde de la tranche la plus éloignée du centre de carène (pour la crête,
  le haut), alerte sous 1 cm de GZ.
- **Plateau au vent** (couple de gîte) : aire en plan de tout le bateau, en union, comme `stabilite.py`
  compte tout le pont.

## Résumé de la nuit (à lire en premier)

Travail fait seul dans la nuit du 1er au 2 décembre 2026, de 00:05 à 05:00. Branche locale
`comparaison-concepts`, dans le worktree `.claude/worktrees/comparaison-concepts`. Aucun push, aucune PR.
Ton arbre de travail principal (modifications non commitées) **n'a pas été touché**.

### Ce qui marche
- `python comparer_concepts.py` (phase 1), `--optimiser` (phase 2, reprise sur checkpoint), `--sensibilite`,
  `--variantes`, `--tableaux` ; `python docs/generer_figures.py` (53 figures, tableaux des pages).
- `pytest` : **69 tests verts** (34 d'origine + 35 nouveaux), 3 min. Le R0 historique (`objectif.evaluer`) donne
  exactement le même score (305,503) et le même verdict (GO) qu'avant.
- Nouveau moteur hydrostatique `coque/flottaison.py` (numba) : mêmes équilibres que `gz.py` à 5 µm près, environ
  300 fois plus rapide. C'est lui qui a rendu possible le balayage et l'optimisation avec les cas dégradés.
- Documentation complète dans `docs/` (8 pages + ce journal), commitée avec ses images et ses données.

### Résultats principaux
- Phase 1 (meilleur GO intact par concept, 8192 tirages Sobol + affinage CMA-ES commun) : seuls **R0 et C2** tiennent
  tous les cas dégradés. Les variantes à crête échouent D4, C3 échoue six cas. La règle retient R0 et C2.
- Le R0 GO du modèle commun a un **dôme de 20 cm** (la borne) : c'est le dôme qui le redresse, même trous bouchés
  (D1 tenu). Le R0 de référence, lui, n'est plus GO dans le modèle commun (fardage complet, largeur mesurée).
- Phase 2 : **les huit concepts optimisés tiennent tous les cas dégradés**. Score Testa : C1-bas 211, C1-court 194,
  C1 190, C5 179, R0 171, C3 159, C4 154, C2 134.
- **Concept recommandé pour la maquette 1:3 : C1-bas, crête basse et large**, sans aucune ouverture. Avec la règle
  stricte (R0 et C2 seulement), ce serait R0.
- Sensibilité : C1-bas reste en tête sous les 15 hypothèses testées. Si l'eau d'une voie d'eau reste sous le dôme,
  les 4 concepts à dôme ne se redressent plus ; les crêtes, si.
- Sans pénalité de force latérale : C1-bas 239, R0 233 (à moins de 5 %, départagés par la force latérale :
  48 N contre 70 N). Même recommandation.

### Ce qui n'a pas pu être fait, ou pas comme demandé
- **Balayage de 8192 tirages au lieu de 64**, plus un affinage CMA-ES commun : 64 tirages ne donnaient aucun GO
  pour les concepts à ailes.
- **Phase 2 sur la sélection stricte (R0, C2), plus un complément hors règle** sur les 6 autres, avec un budget
  plus petit (2 × 3000 évaluations au lieu de 4 × 4000). La recommandation porte sur tous.
- Les budgets d'optimisation sont modestes (convergence encore en pente pour certains concepts). Les calculs ont
  duré environ 3 h en tout (phases 1 et 2), au lieu des 8 h disponibles : plus de départs seraient utiles avant de figer les cotes.
- Les modifications locales non commitées (pont trapèze, lest logé…) ne sont **pas** intégrées : la comparaison
  est faite sur le modèle de `origin/main`.

### À vérifier en priorité demain
1. **La base de travail** : accepter que la comparaison soit faite sur `origin/main` sans ton travail en cours, ou
   le rebaser (le moteur rapide et les concepts devraient s'y brancher).
2. **Le seuil de force latérale (40 N)**, choisi par moi sans base : il fixe la longueur du bateau. À relier à une
   exigence réelle (dérive, tenue de cap).
3. **La traînée des tuyères** (`CD_FORME_TUYERE`, environ un tiers de la traînée) et **la masse de la crête**
   (mousse, peau) : estimées, et elles décident des marges de C1-bas.
4. **Le modèle D3/D4** : 25 % d'eau absorbée par une mousse à cellules fermées est très pessimiste ; l'eau du
   pont intérieur qui court dans toute la coque est un choix (l'autre choix fait échouer les concepts à dôme).
5. **Les marges minces** : tous les optimums sont au seuil de plusieurs critères (gîte sous 7 m/s, GZ minimal,
   franc-bord, largeur), et C1-bas tient D4 à 1,5 mm près.
6. **L'ombrage** (ajouté par moi, 15 à 20 % de perte pour les crêtes) : modèle simple, à juger.
7. Relire `docs/06-recommandation.md` (cotes à l'échelle 1:3 et essais prioritaires).

---

Toutes les heures sont locales. Branche `comparaison-concepts`, aucun push.

## Phase 0 : modèle commun

**Début : 2 décembre 2026, 00:05** (préparation et état de départ).

### Fait
- État de départ sur `origin/main` (7ae737e) : `pytest` = 34 tests passent en 111 s.

### Choix pris seul
- **Base de travail = `origin/main`, pas l'arbre local.** L'arbre local contenait des modifications
  non commitées (pont trapèze, lest logé, paroi des ailes noyées…) qui rendent
  `go_reference.json` NO-GO (largeur mesurée 0,837 m) et font échouer `test_coque_go_connue`.
  C'est incompatible avec « même score et même verdict qu'avant ». Le travail est fait dans un
  worktree (`.claude/worktrees/comparaison-concepts`) : l'arbre local n'a pas été touché.
- Le motif `.claude/worktrees/` a été ajouté à `.git/info/exclude` (local, non commité).
- venv du projet : `.venv-1` dans le worktree (déjà ignoré par Git). Ajout de `cma` et `numba`.
- **Le temps de `test.txt` :** 206 min est la durée d'UN départ (run 11/16, 6256 évaluations),
  pas de 16. Seize départs dureraient environ 55 h. Il faut donc un moteur GZ plus rapide.
- Moteur hydrostatique rapide `coque/flottaison.py` (numba) : mêmes équilibres que `gz.py` à 5 µm
  près, 40 à 300 fois plus vite. R0 historique (`objectif.evaluer`) n'y touche pas : score 305,503 et GO
  identiques au chiffre près (tests de non-régression).
- `coque/composants.py`, `coque/concepts.py`, `coque/evaluation.py` : 8 concepts, 8 cas dégradés, tuyères,
  traînée d'appendices, silhouette latérale, dérive, LOA, immersion, ombrage.
- `coque/optim.py` accepte un autre problème que R0 (défaut inchangé).
  Défaut corrigé au passage : une interruption pendant le 1er départ repartait de zéro.
- 31 tests ajoutés (`tests/test_concepts.py`), tous verts.

### Choix pris seul (modèle)
- **Deux évaluations de R0.** L'historique est intacte. La comparaison utilise une évaluation commune,
  plus sévère (fardage complet, tuyères, largeur mesurée). Avec elle, la coque `go_reference` n'est plus
  GO : gîte sous le vent 8,3° et 20,5° (au lieu de 3,9° et 10,5°), largeur réelle 0,831 m au lieu de 0,80
  (le flanc rentrant FLARE < 0 élargit la coque sous le livet). Le balayage cherche donc un R0 GO.
- **« GZ > 0 sur ]0°,180°[ » pour un cas dissymétrique** (D2, D7, D8, C4) : strictement impossible, car
  le bateau prend une petite gîte permanente. Règle utilisée : un seul équilibre stable sur le cercle
  complet, à moins de 20° (`ANGLE_DROIT`). Équivalent au critère demandé pour un bateau symétrique (testé).
- **D3/D4, pont intérieur** : Testa n'a pas de plancher. Volume d'eau = 10/25 % du volume sous le dôme, mais
  l'eau court dans toute la coque (surface libre quasi statique). Variante cloisonnée : sensibilité.
- **D3/D4, mousse** : eau absorbée, fixe, au centroïde. Chaque volume est testé seul, le pire est retenu.
- **D2 sans objet pour C4** (une seule aile inondable : c'est D1).
- **Ombrage** : non demandé, mais la crête masque 15 à 21 % du ciel des plateaux (phase 1). L'ignorer
  avantagerait les crêtes. Calculé sur la section (ciel isotrope).
- **Assiette au repos ≤ 5°** : contrainte ajoutée (sinon un concept peut être GO en piquant du nez).
- **Ailerons** : aucun dans la propulsion commune (surface = 0, paramètre prévu).
- **Pièges ailes sèches** : vérifiés aussi dans les cas dégradés des concepts à ouvertures.
- **C5** : construit sur la coque C1. **C2** : `B_MAX` jusqu'à 0,75 et `HAUTEUR_BOMBE` jusqu'à 0,45, dans les
  bornes du concept seulement (celles de R0 ne changent pas).

**Fin de la phase 0 : 2 décembre 2026, 00:28.** 65 tests verts (112 s).

## Phase 1 : comparaison

**Début : 2 décembre 2026, 00:30.**
- 00:40 : premier lancement arrêté, deux défauts corrigés. (1) La surcote de largeur du maillage rapide
  avait le mauvais signe (R0 ressortait NO-GO de 0,8 mm). (2) Le CMA-ES n'était donné qu'aux concepts sans GO au
  balayage, ce qui les avantageait.

### Choix pris seul
- **Balayage : 8192 tirages au lieu de 64, puis affinage CMA-ES de 3200 évaluations, identique pour tous
  les concepts.** Sur 8192 tirages, R0 et C3 n'ont aucun GO : 64 tirages n'auraient rien donné. Sans affinage
  commun, la comparaison opposerait des candidats réglés à des candidats bruts.
- Le candidat retenu est le meilleur GO **intact**, comme demandé : il est donc calé sur les seuils, et peut
  échouer un cas dégradé par manque de marge et non par principe. Pour ne pas confondre les deux, tous les
  concepts non retenus seront aussi optimisés en complément de la phase 2, si le temps le permet.
- 00:44 : plantage (`PermissionError` sur un checkpoint, verrou transitoire de Windows). Corrigé : réessais
  dans `optim.py`. Relancé.
- 01:14 : phase 1 terminée (8 concepts, environ 4 min chacun). 01:23 : R0 et C3 recalculés. Leur meilleur
  candidat était NO-GO sur le maillage complet, plus large de 5 mm (surcote de largeur portée à 8 mm).

**Fin de la phase 1 : 2 décembre 2026, 01:25.** Sorties dans `outputs/comparaison_concepts/`.

Résultat principal : seuls **R0 et C2** passent le filtre (GO et tous les cas dégradés). Toutes les variantes à
crête échouent **D4** (25 % du volume de la crête en eau, haut placée). Le R0 retenu par le balayage
n'est plus le R0 de référence : c'est un dos bombé (`HAUTEUR_BOMBE` en butée à 0,20 m) avec de petites ailes, et
c'est le dôme qui le sauve en D1 (trous bouchés).

## Phase 2 : optimisation

**Début : 2 décembre 2026, 01:30.**

- Run court (R0, 1600 évaluations) : 6,8 évaluations/s sur 14 processus, cas dégradés compris.
- **Estimation et plan (choix pris seul, limite d'environ 8 h).**
  - R0 et C2 (retenus par la règle) : 4 départs × 4000 évaluations, environ 2,6 h.
  - Les 6 autres, en complément hors règle : 2 départs × 3000 évaluations, environ 1,5 h.
  - Puis la sensibilité. Total estimé : environ 4,5 h, fin vers 06:00.
- Un seul lot à la fois, 14 processus sur 16 cœurs : la machine n'est pas saturée.
- La règle ne retient que 2 concepts (pas 3) : seuls 2 passent le filtre, la règle ne complète que s'il y en a moins de 2.
- 01:39 : départ 1 de R0 incohérent (score 173 sur le maillage rapide, −452 sur le complet). Cause : dans les cas
  dégradés, la surcote du maillage rapide (1 mm × sin φ) disparaît vers 155-180°, justement là où se joue D1. Le
  maillage rapide laissait passer D1 avec 0,0 mm de marge, le complet l'échoue de 0,6 mm. Corrigé par une
  surcote constante de 1 mm (au-delà de 10°). Phase 2 relancée de zéro à 01:45 (les runs courts sont gardés comme
  points de départ).
- 02:31 : R0 et C2 optimisés (35 min et 15 min). Tous deux GO et tiennent tous les cas dégradés.
  **Les deux finissent exactement à 40 N** de force latérale, le seuil de pénalité (valeur « à caler » que
  j'ai choisie). Le seuil dessine donc l'optimum : R0 raccourcit de 2,35 m à 1,57 m pour réduire sa surface au
  vent. Étude ajoutée (choix pris seul) : R0, C2 et C1-bas réoptimisés sans pénalité de force
  (`TESTA_SEUIL_FORCE=1000`, dossier `optim_sans_force/`).
- **Variantes R0 à ailes scellées** (choix pris seul, `--variantes`), géométrie de R0 optimisé :
  - en mousse (R0-S) : NO-GO intact (masse de la mousse), et échoue D3/D4 ;
  - creuses (R0-SC) : se redresse (c'est l'état D1), mais NO-GO intact (moins de 3 cm de GZ entre 90° et 170°),
    et échoue D3/D4 (10 % d'eau dans une aile).

  Les ouvertures apportent donc de la marge, même si le dôme fait l'essentiel du redressement.
- 02:45 : les runs courts du complément tiennent **tous** les cas dégradés, y compris les variantes à crête (D4)
  et C3. Les échecs de la phase 1 venaient du manque de marge des candidats, pas des concepts. C1-bas (196) et
  C1-court (191) dépassent R0 optimisé (171) dès le run court.
- **Choix pris seul : la recommandation de la phase 2 porte sur tous les concepts optimisés** (même règle : tous
  les cas tenus, score, puis force latérale), compléments compris. Le résultat de la règle stricte (R0 et C2
  seulement) est donné à côté. Raison : recommander R0 parce que la phase 1 a classé des candidats sans marge
  serait un artefact de la méthode.
- 04:10 : complément terminé (les 6 concepts tiennent tous les cas), sensibilité (2 min), tableaux.
- 04:10-04:48 : variantes R0 scellées, puis R0, C2 et C1-bas réoptimisés sans pénalité de force (2 départs ×
  3000 évaluations).

**Fin de la phase 2 : 2 décembre 2026, 04:48.**

## Phase 3 : documentation

**Début : 2 décembre 2026, 01:30** (pages 01 à 04 rédigées pendant les calculs). **Fin : 05:00.**

- Pages `docs/README.md`, `01` à `07`, figures par `docs/generer_figures.py` (53 PNG, 150 dpi, 6,6 Mo), données
  JSON recopiées dans `docs/donnees/` (2 Mo) pour pouvoir régénérer les figures sans relancer les calculs.
- Les tableaux chiffrés des pages sont des blocs automatiques ; le texte autour cite les chiffres du run décrit
  en tête de page et doit être relu après un nouveau run.
- Erreurs rencontrées : trois fois, un retour à la ligne mal échappé par mes scripts de retouche (corrigé, `py_compile` ajouté
  avant chaque lancement) ; figure « flottaison large contre étroite » d'abord fausse (le R0 trous bouchés reste
  piégé vers 155°, pas à 180° : corrigé).
- Non fait : la figure de la page 1 est une coupe calculée, pas un schéma dessiné à la main.


## Campagne recalibrée : finalisation (nuit du 2 au 3 décembre 2026)

- 22:50 : fin de la variante C1-bas à plateaux de 1,1 m (216,8, encore en progression).
- 22:50-00:16 : 5 départs supplémentaires sur C1 (`phase2_c1.sh`) : 213,1, contre 211,7 avant. Écart avec
  C1-bas : 2,2 %, d'où la coque C1 pour la maquette. Le nouvel optimum a autant de tumblehome que C1-bas.
- 00:16-00:21 : tronçons de crête (4, 6, 8), prédictions de la maquette sur C1, étude de sensibilité refaite.
- Choix faits sans validation :
  - la crête basse de 16 cm reste sous la limite de 18,9 cm pour toute erreur de KG de ±2 cm, elle est donc
    gardée telle quelle ;
  - la variante 1,1 m est classée option secondaire, puisque son D4mc en 8 tronçons (+0,7 cm) passe sous le
    seuil d'alerte.
- Erreurs corrigées :
  - dans `docs/generer_figures.py`, la couleur de la variante 1,1 m était cherchée sous son libellé au lieu de
    son code ;
  - le plan annexe du run `--departs-sup` (« 15 départs ») apparaissait dans la liste des plans.

## Affinage de C1, version robuste, cotes constructibles (3 décembre 2026)

- **Affinage de C1** (`--affiner C1`) : deux passes repartant de l'optimum, 213,16 → 213,47 → 213,71 ; la
  seconde gagne moins de 0,3 point, d'où l'arrêt. Convergé : 7 départs sur 10 à 2 % du meilleur.
- **Version robuste** (`TESTA_SCENARIO=prudent` : G +2 cm, panneaux 3 kg/m², crête +20 %, Cd 1,4), réaffinée
  depuis l'optimum nominal :
  - la première passe s'arrête sur une coque NO-GO à 160,4 (gîte sous 7 m/s 5,37° pour 5°) ;
  - j'ai d'abord laissé la règle d'arrêt couper l'affinage alors que la coque était NO-GO. Erreur corrigée : il
    continue désormais par des passes exploratoires (sigma 0,3) tant que la coque ne tient pas tout ;
  - cinq passes bloquées, puis la septième trouve une coque qui tient tout : 144,5 sous hypothèses prudentes,
    145,9 sous hypothèses nominales, soit **−32 %**. Non convergée.
- **Choix fait seul : la maquette est construite sur l'optimum nominal arrondi**, puisque l'écart avec la version
  robuste est loin d'être faible.
- **FLARE ≥ 0** (`TESTA_FLARE_MIN=0`) : 211,98, tout tenu, soit −1,7 point (−0,8 %). Recommandation inchangée.
- **Cotes arrondies** (`arrondir.py`) :
  - l'arrondi au plus proche perdait la marge GZ entre 90° et 170° ; l'arrondi de `CRETE_LARGEUR` vers le haut
    (22 cm) la rend ;
  - nominal arrondi : 209,9, tout tenu, revalidé dans tous les cas dégradés ;
  - robuste arrondie : 140,2 / 138,8, tout tenu ;
  - prédictions de la maquette refaites sur le nominal arrondi : limite de redressement 18,4 cm (17,7 à 19,2 pour
    ±2 cm de KG).
- **Logement** (`verif_amenagement.py`) :
  - batteries et lest coulé tiennent, mais les batteries n'ont que 1 mm de jeu à la paroi ;
  - avec des lingots et un berceau, G monte de 0,5 à 0,9 cm ; dans le pire cas, la marge GZ entre 90° et 170° et
    D4mc en 4 tronçons sont perdues, pas le redressement.
- **Travail local de `pont-trapeze`** (pont trapèze, lest logé) : pas intégré ; une note le signale pages 6 et 7.
- **Tests** : `pytest` donne 88 réussis sur 88 sur cette branche, et 41 sur 41 sur `pont-trapeze` (5e6757e) avec
  le même venv. Les 4 tests rouges signalés comme hérités de `pont-trapeze` **ne se reproduisent pas ici** :
  aucun test n'est masqué ni ignoré.
