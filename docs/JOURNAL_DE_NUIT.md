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
