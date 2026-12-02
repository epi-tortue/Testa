# Journal de nuit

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
- **Ombrage** : non demandé, mais la crête masque 13 à 23 % du ciel des plateaux. L'ignorer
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
crête échouent **D4** (crête en mousse gorgée d'eau à 25 % : 25 kg haut placés). Le R0 retenu par le balayage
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
