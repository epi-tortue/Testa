# 5. Résultats de la phase 2 : optimisation

[Sommaire](README.md) · Précédent : [4. Phase 1](04-resultats-phase1.md) · Suivant : [6. Recommandation](06-recommandation.md)

<!-- auto:entete2 -->
> **Phase 1** : calculé le 2026-12-02 01:23, commit `1be45ba`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
>
> **Phase 2 (fin)** : calculé le 2026-12-02 04:10, commit `3a56ac9`.
<!-- fin -->

## Ce qui a été optimisé

L'objectif de la phase 1 (score Testa moins les pénalités de l'état intact) reçoit deux pénalités de plus :

- **300 points par cas dégradé en échec**, plus 200 points par cm de GZ manquant dans ce cas. Un score
  typique vaut 150 à 300 points : un concept qui échoue un cas est toujours battu par un concept qui les tient
  tous ;
- **5 points par newton** de force latérale sous 10 m/s au-delà de **40 N**. 40 N de trop coûtent autant
  qu'1 cm de GZ manquant. Ce seuil est un choix (« à caler »), voir plus bas.

Pour chaque concept : un run CMA-ES court (1600 évaluations) depuis le candidat de la phase 1, puis plusieurs
départs depuis ce point, avec checkpoints (reprise automatique après interruption). Chaque optimum est revalidé
sur le maillage complet, au pas de 5°, assiette libre, et dans tous les cas dégradés.

<!-- auto:plan -->
- C1, C1-bas, C1-court, C5, C4, C3 : 2 départs de 3000 évaluations, durée estimée 1.3 h (calculé le 2026-12-02 02:51, commit `3a56ac9`).
- R0, C2 : 4 départs de 4000 évaluations, durée estimée 1.0 h (calculé le 2026-12-02 01:29, commit `4dfb9cc`).
- Durées réelles : R0 35 min, C3 13 min, C4 22 min, C2 15 min, C1 10 min, C1-court 10 min, C1-bas 10 min, C5 10 min.
<!-- fin -->

Les concepts retenus par la règle sont **R0 et C2**. Les six autres ont été optimisés **en complément** (hors
règle, budget plus petit), pour savoir si leurs échecs de phase 1 venaient du concept ou d'un manque de marge.

## Avant / après

![Avant et après optimisation](img/avant_apres.png)

*Clair = candidat de la phase 1, foncé = après optimisation. Le score Testa baisse partout : l'optimisation
échange de l'énergie contre de la robustesse (cas dégradés) et contre moins de prise au vent.*

<!-- auto:tableau2 -->
| Indicateur | R0 | C3 | C4 | C2 | C1 | C1-court | C1-bas | C5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GO | oui | oui | oui | oui | oui | oui | oui | oui |
| Échecs cas dégradés | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GZ max (cm) | 10.7 | 11.4 | 10.6 | 16.3 | 9.6 | 10.6 | 9.9 | 10.0 |
| GZ min 90-170° (cm) | 3.1 | 3.1 | 3.1 | 3.1 | 3.4 | 3.8 | 3.2 | 3.4 |
| AVS (°) | 180 | 180 | 180 | 180 | 180 | 180 | 180 | 180 |
| GM0 (cm) | 17.9 | 17.8 | 17.8 | 19.3 | 13.8 | 13.8 | 15.1 | 14.5 |
| Aire GZ 0-60° (mm.rad) | 57 | 67 | 56 | 106 | 69 | 78 | 74 | 65 |
| Gîte 7 m/s (°) | 4.7 | 4.7 | 4.7 | 4.7 | 4.6 | 4.5 | 4.7 | 4.3 |
| Gîte 10 m/s (°) | 10.8 | 10.7 | 10.7 | 9.6 | 10.6 | 10.4 | 10.8 | 10.4 |
| Stable à 90° | non | non | non | non | non | non | non | non |
| Flottaison retournée (m) | 0.34 | 0.35 | 0.35 | 0.43 | 0.30 | 0.32 | 0.25 | 0.28 |
| Panneaux proj. (m²) | 1.07 | 0.95 | 0.92 | 0.89 | 1.26 | 1.35 | 1.33 | 1.30 |
| Panneaux dév. (m²) | 1.39 | 1.29 | 1.26 | 1.37 | 1.26 | 1.35 | 1.33 | 1.30 |
| Perte ombrage (%) | 5 | 4 | 4 | 0 | 16 | 20 | 15 | 15 |
| Production (Wh/j) | 534 | 474 | 457 | 465 | 549 | 561 | 588 | 579 |
| Wh/km | 3.12 | 2.98 | 2.98 | 3.48 | 2.89 | 2.89 | 2.79 | 3.24 |
| Carène (N) | 2.63 | 2.45 | 2.46 | 2.74 | 2.45 | 2.36 | 2.38 | 2.30 |
| Appendices (N) | 1.39 | 1.39 | 1.39 | 1.39 | 1.39 | 1.39 | 1.39 | 2.08 |
| Air (N) | 0.75 | 0.72 | 0.70 | 1.19 | 0.59 | 0.68 | 0.50 | 0.59 |
| Score Testa | 171 | 159 | 154 | 134 | 190 | 194 | 211 | 179 |
| Surface au vent (m²) | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.60 | 0.61 | 0.60 |
| Force lat. 10 m/s (N) | 40 | 40 | 40 | 40 | 40 | 41 | 41 | 40 |
| Dérive (°) | 31 | 31 | 31 | 32 | 29 | 30 | 30 | 28 |
| Masse (kg) | 42.9 | 41.4 | 41.7 | 42.0 | 46.5 | 48.5 | 44.5 | 46.6 |
| Masse panneaux (kg) | 2.78 | 2.58 | 2.52 | 2.75 | 2.52 | 2.70 | 2.66 | 2.61 |
| KG (cm) | 15.4 | 14.7 | 14.5 | 17.1 | 13.7 | 14.1 | 14.8 | 12.9 |
| Stratifié (m²) | 3.64 | 3.33 | 3.23 | 2.76 | 5.76 | 6.15 | 5.80 | 6.01 |
| Volumes creux | 3 | 3 | 2 | 1 | 1 | 1 | 1 | 2 |
| Ouvertures vitales | 24 | 24 | 12 | 0 | 0 | 0 | 0 | 0 |
| Immersion tuyères 15° (cm) | 8.0 | 9.0 | 9.1 | 7.9 | 11.4 | 9.4 | 9.8 | 8.4 |
| LOA (m) | 1.60 | 1.65 | 1.66 | 1.35 | 1.98 | 2.37 | 1.90 | 1.99 |
| Largeur (m) | 0.80 | 0.73 | 0.70 | 0.73 | 0.89 | 0.89 | 0.90 | 0.84 |
| Remplissage aile (s) | 89.7 | 1.3 | 60.4 | - | - | - | - | - |
| Bouchage (jours) | 4 | 10 | 4 | - | - | - | - | - |
| D1 Tous les trous bouchés | OK | OK | OK | - | - | - | - | - |
| D2 Trous d'une seule aile bouchés | OK | OK | - | - | - | - | - | - |
| D3 Volume scellé : 10 % d'eau | OK | OK | OK | OK | OK | OK | OK | OK |
| D4 Volume scellé : 25 % d'eau | OK | OK | OK | OK | OK | OK | OK | OK |
| D5 +5 % de masse sur le pont | OK | OK | OK | OK | OK | OK | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK | OK | OK | OK | OK | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK | OK | OK | OK | OK | OK | OK |
| D8 Un plateau arraché | - | - | - | - | OK | OK | OK | OK |
<!-- fin -->

![Matrice des cas dégradés après optimisation](img/heatmap_optim.png)

![Courbes GZ après optimisation](img/gz_optim.png)

*À retenir :*

- *Les huit concepts optimisés sont GO et se redressent dans tous leurs cas dégradés. Les échecs de la phase 1
  venaient du manque de marge des candidats, pas des concepts.*
- *Tous finissent à environ 40 N de force latérale, le seuil de la pénalité (voir plus bas). Ils ont donc la même
  surface au vent (0,59 à 0,61 m²), et ils se départagent par l'énergie.*
- *Les concepts à crête consomment le moins (2,79 à 2,89 Wh/km, 3,24 pour C5 à cause de son quillon). Ils
  produisent le plus, car leurs plateaux plats portent plus de panneaux pour la même prise au vent.*
- *Les concepts à dôme (R0, C3, C4, C2) raccourcissent beaucoup (LOA de 1,35 à 1,66 m) pour réduire leur
  surface au vent. Les crêtes gardent 1,90 à 2,37 m.*
- *Les marges restent minces : GZ entre 90° et 170°, gîte sous 7 m/s, franc-bord et largeur sont au seuil, et
  les cas dégradés les plus durs sont tenus à quelques millimètres près.*

## R0 – Ailes inondables

![Coupes R0 optimisé](img/optim_coupes_R0.png)

![GZ R0 optimisé, intact et cas dégradés](img/optim_gz_degrades_R0.png)

![Convergence R0](img/convergence_R0.png)

<!-- auto:variables_R0 -->
| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.35 | 1.57 | 1 à 2.35 |  |
| `B_MAX` | 0.4392 | 0.4199 | 0.25 à 0.5 |  |
| `CREUX` | 0.3487 | 0.322 | 0.15 à 0.55 |  |
| `DEADRISE` | 18.76 | 29.51 | 0 à 45 |  |
| `FLARE` | -9.988 | -9.99 | -10 à 30 | **butée** |
| `F_BOUCHAIN` | 0.06602 | 0.06795 | 0.05 à 0.95 | **butée** |
| `W_BOUCHAIN` | 2.759 | 2.205 | 0.2 à 3 |  |
| `X_MAITRE` | 0.4549 | 0.471 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.3052 | 0.3059 | 0.3 à 0.8 | **butée** |
| `REMPL_AR` | 0.6215 | 0.9 | 0.3 à 0.9 | **butée** |
| `B_ETRAVE` | 0.1988 | 0.2978 | 0.02 à 0.3 | **butée** |
| `B_TABLEAU` | 0.981 | 0.9078 | 0.3 à 1 |  |
| `ROCKER_AV` | 0.1146 | 0.1496 | 0 à 0.15 | **butée** |
| `ROCKER_AR` | 0.09331 | 0.09569 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.1998 | 0.1998 | 0.03 à 0.2 | **butée** |
| `AILE_LARGEUR` | 0.1676 | 0.1799 | 0.05 à 0.3 |  |
| `AILE_EPAISSEUR` | 0.04012 | 0.04431 | 0.04 à 0.1 |  |
| `AILE_BORD` | 0.01264 | 0.01025 | 0.01 à 0.08 | **butée** |
| `LEST` | 9.947 | 9.95 | 0 à 10 | **butée** |
<!-- fin -->

**Variables en butée** : <!-- auto:butees_R0 -->
FLARE mini (-9.99), F_BOUCHAIN mini (0.0679), REMPL_AV mini (0.306), REMPL_AR maxi (0.9), B_ETRAVE maxi (0.298), ROCKER_AV maxi (0.15), HAUTEUR_BOMBE maxi (0.2), AILE_BORD mini (0.0102), LEST maxi (9.95)
<!-- fin -->

<!-- auto:marges_R0 -->
| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.12 | >= 3.00 | +0.12 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.53 | >= 0.00 | +1.53 cm |
| GM0 (KG+1cm) | 17.93 | >= 3.00 | +14.93 cm |
| aire GZ 0-60° | 57.28 | >= 15.00 | +42.28 mm.rad |
| gîte sous 10 m/s | 10.80 | <= 12.00 | +1.20 ° |
| gîte sous 7 m/s | 4.69 | <= 5.00 | +0.31 ° |
| franc-bord | 16.51 | >= 8.00 | +8.51 cm |
| immersion des tuyères | 8.03 | >= 0.00 | +8.03 cm |
| assiette au repos | 0.71 | <= 5.00 | +4.29 ° |
| LOA | 1.60 | <= 2.40 | +0.80 m |
| largeur hors-tout | 0.80 | <= 0.80 | +0.00 m |
| garde des ailes/plateaux | 10.39 | >= 0.00 | +10.39 cm |
| contact - gîte moyenne | 10.60 | >= 2.00 | +8.60 ° |
| inondation aile basse | 25.00 | >= 25.00 | +0.00 ° |
| inondation - gîte fort | 14.20 | >= 5.00 | +9.20 ° |
| trous au piège ailes sèches | 100.00 | >= 2.00 | +98.00 cm |
<!-- fin -->

### Les ouvertures de R0 servent-elles encore ?

R0 optimisé se redresse **trous bouchés** (D1) : son dôme suffit. On a donc réévalué la même coque avec des
ailes scellées, en mousse (R0-S) ou creuses (R0-SC).

<!-- auto:variantes -->
| Indicateur | R0 | R0-S | R0-SC |
|---|---:|---:|---:|
| GO | oui | non | non |
| Échecs cas dégradés | 0 | 2 | 2 |
| GZ min 90-170° (cm) | 3.1 | 0.8 | 1.0 |
| Score Testa | 171 | 170 | 171 |
| Masse (kg) | 42.9 | 44.0 | 42.9 |
| KG (cm) | 15.4 | 15.8 | 15.4 |
| Ouvertures vitales | 24 | 0 | 0 |
| D1 Tous les trous bouchés | OK | - | - |
| D2 Trous d'une seule aile bouchés | OK | - | - |
| D3 Volume scellé : 10 % d'eau | OK | ÉCHEC | ÉCHEC |
| D4 Volume scellé : 25 % d'eau | OK | ÉCHEC | ÉCHEC |
| D5 +5 % de masse sur le pont | OK | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK | OK |
| D8 Un plateau arraché | - | - | - |
<!-- fin -->

*Ailes scellées, le bateau perd sa marge de GZ entre 90° et 170° (NO-GO intact), et un peu d'eau dans une aile
(D3/D4) suffit à l'empêcher de se redresser. Les ouvertures restent utiles : elles donnent la marge. Mais elles
ne sont plus le seul mécanisme de redressement, ce qui rend leur bouchage beaucoup moins grave que pour le R0
d'origine.*

## C2 – Dos de baleine

![Coupes C2 optimisé](img/optim_coupes_C2.png)

![GZ C2 optimisé, intact et cas dégradés](img/optim_gz_degrades_C2.png)

![Convergence C2](img/convergence_C2.png)

<!-- auto:variables_C2 -->
| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.349 | 1.324 | 1 à 2.35 |  |
| `B_MAX` | 0.6572 | 0.7319 | 0.3 à 0.75 |  |
| `CREUX` | 0.2104 | 0.2597 | 0.15 à 0.55 |  |
| `DEADRISE` | 24.3 | 33.92 | 0 à 45 |  |
| `FLARE` | 29.99 | 7.099 | -10 à 30 |  |
| `F_BOUCHAIN` | 0.4625 | 0.3307 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 1.875 | 2.549 | 0.2 à 3 |  |
| `X_MAITRE` | 0.4 | 0.4121 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.3087 | 0.3108 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.5606 | 0.5311 | 0.3 à 0.9 |  |
| `B_ETRAVE` | 0.1999 | 0.2998 | 0.02 à 0.3 | **butée** |
| `B_TABLEAU` | 0.9997 | 0.9986 | 0.3 à 1 | **butée** |
| `ROCKER_AV` | 0.09859 | 0.15 | 0 à 0.15 | **butée** |
| `ROCKER_AR` | 0.09986 | 0.09934 | 0 à 0.1 | **butée** |
| `HAUTEUR_BOMBE` | 0.3596 | 0.3488 | 0.1 à 0.45 |  |
| `LEST` | 10 | 9.999 | 0 à 10 | **butée** |
<!-- fin -->

**Variables en butée** : <!-- auto:butees_C2 -->
B_ETRAVE maxi (0.3), B_TABLEAU maxi (0.999), ROCKER_AV maxi (0.15), ROCKER_AR maxi (0.0993), LEST maxi (10)
<!-- fin -->

<!-- auto:marges_C2 -->
| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.11 | >= 3.00 | +0.11 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.59 | >= 0.00 | +1.59 cm |
| GM0 (KG+1cm) | 19.32 | >= 3.00 | +16.32 cm |
| aire GZ 0-60° | 106.11 | >= 15.00 | +91.11 mm.rad |
| gîte sous 10 m/s | 9.58 | <= 12.00 | +2.42 ° |
| gîte sous 7 m/s | 4.74 | <= 5.00 | +0.26 ° |
| franc-bord | 8.15 | >= 8.00 | +0.15 cm |
| immersion des tuyères | 7.85 | >= 0.00 | +7.85 cm |
| assiette au repos | 1.55 | <= 5.00 | +3.45 ° |
| LOA | 1.35 | <= 2.40 | +1.05 m |
| largeur hors-tout | 0.73 | <= 0.80 | +0.07 m |
<!-- fin -->

## Concepts optimisés en complément

<!-- auto:complements -->
### C3 – Ailes inondables durcies

Après optimisation : GO, tient tous les cas dégradés, score Testa 159, force latérale 40 N, masse 41.4 kg. Variables en butée : FLARE mini (-9.96), REMPL_AR maxi (0.893), ROCKER_AV maxi (0.149), HAUTEUR_BOMBE maxi (0.2), AILE_EPAISSEUR mini (0.0403).

| Coupes | Courbes GZ |
|---|---|
| ![coupes C3](img/optim_coupes_C3.png) | ![GZ C3](img/optim_gz_degrades_C3.png) |

![Convergence C3](img/convergence_C3.png)

<details><summary>Variables et marges</summary>

| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.35 | 1.619 | 1 à 2.35 |  |
| `B_MAX` | 0.4567 | 0.431 | 0.25 à 0.5 |  |
| `CREUX` | 0.355 | 0.3095 | 0.15 à 0.55 |  |
| `DEADRISE` | 19.1 | 30.04 | 0 à 45 |  |
| `FLARE` | -9.96 | -9.964 | -10 à 30 | **butée** |
| `F_BOUCHAIN` | 0.1397 | 0.08037 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 2.94 | 2.874 | 0.2 à 3 |  |
| `X_MAITRE` | 0.4717 | 0.5138 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.3953 | 0.3671 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.6373 | 0.8926 | 0.3 à 0.9 | **butée** |
| `B_ETRAVE` | 0.2987 | 0.2777 | 0.02 à 0.3 |  |
| `B_TABLEAU` | 0.85 | 0.3963 | 0.3 à 1 |  |
| `ROCKER_AV` | 0.1224 | 0.1491 | 0 à 0.15 | **butée** |
| `ROCKER_AR` | 0.09859 | 0.09742 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.1993 | 0.2 | 0.03 à 0.2 | **butée** |
| `AILE_LARGEUR` | 0.1519 | 0.1346 | 0.05 à 0.3 |  |
| `AILE_EPAISSEUR` | 0.0811 | 0.04028 | 0.04 à 0.1 | **butée** |
| `AILE_BORD` | 0.01122 | 0.02003 | 0.01 à 0.08 |  |
| `LEST` | 9.989 | 9.73 | 0 à 10 |  |


| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.12 | >= 3.00 | +0.12 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.50 | >= 0.00 | +1.50 cm |
| GM0 (KG+1cm) | 17.81 | >= 3.00 | +14.81 cm |
| aire GZ 0-60° | 66.57 | >= 15.00 | +51.57 mm.rad |
| gîte sous 10 m/s | 10.73 | <= 12.00 | +1.27 ° |
| gîte sous 7 m/s | 4.74 | <= 5.00 | +0.26 ° |
| franc-bord | 15.35 | >= 8.00 | +7.35 cm |
| immersion des tuyères | 8.99 | >= 0.00 | +8.99 cm |
| assiette au repos | 0.22 | <= 5.00 | +4.78 ° |
| LOA | 1.65 | <= 2.40 | +0.75 m |
| largeur hors-tout | 0.73 | <= 0.80 | +0.08 m |
| garde des ailes/plateaux | 9.08 | >= 0.00 | +9.08 cm |
| contact - gîte moyenne | 9.62 | >= 2.00 | +7.62 ° |
| inondation aile basse | 40.94 | >= 25.00 | +15.94 ° |
| inondation - gîte fort | 30.20 | >= 5.00 | +25.20 ° |
| trous au piège ailes sèches | 100.00 | >= 2.00 | +98.00 cm |

</details>

### C4 – Ailes asymétriques

Après optimisation : GO, tient tous les cas dégradés, score Testa 154, force latérale 40 N, masse 41.7 kg. Variables en butée : FLARE mini (-9.98), F_BOUCHAIN mini (0.0675), ROCKER_AV maxi (0.15), HAUTEUR_BOMBE maxi (0.2), AILE_EPAISSEUR mini (0.04), AILE_BORD mini (0.0101), LEST maxi (10).

| Coupes | Courbes GZ |
|---|---|
| ![coupes C4](img/optim_coupes_C4.png) | ![GZ C4](img/optim_gz_degrades_C4.png) |

![Convergence C4](img/convergence_C4.png)

<details><summary>Variables et marges</summary>

| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.35 | 1.625 | 1 à 2.35 |  |
| `B_MAX` | 0.492 | 0.434 | 0.25 à 0.5 |  |
| `CREUX` | 0.3829 | 0.3078 | 0.15 à 0.55 |  |
| `DEADRISE` | 18.1 | 29.49 | 0 à 45 |  |
| `FLARE` | -8.749 | -9.977 | -10 à 30 | **butée** |
| `F_BOUCHAIN` | 0.1839 | 0.06749 | 0.05 à 0.95 | **butée** |
| `W_BOUCHAIN` | 2.735 | 1.852 | 0.2 à 3 |  |
| `X_MAITRE` | 0.4005 | 0.4988 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.381 | 0.3288 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.6617 | 0.733 | 0.3 à 0.9 |  |
| `B_ETRAVE` | 0.1915 | 0.2784 | 0.02 à 0.3 |  |
| `B_TABLEAU` | 0.7727 | 0.3751 | 0.3 à 1 |  |
| `ROCKER_AV` | 0.1153 | 0.1496 | 0 à 0.15 | **butée** |
| `ROCKER_AR` | 0.09985 | 0.08915 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.2 | 0.1998 | 0.03 à 0.2 | **butée** |
| `AILE_LARGEUR` | 0.1311 | 0.1231 | 0.05 à 0.3 |  |
| `AILE_EPAISSEUR` | 0.04016 | 0.04 | 0.04 à 0.1 | **butée** |
| `AILE_BORD` | 0.01001 | 0.01011 | 0.01 à 0.08 | **butée** |
| `LEST` | 9.952 | 10 | 0 à 10 | **butée** |


| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.12 | >= 3.00 | +0.12 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.50 | >= 0.00 | +1.50 cm |
| GM0 (KG+1cm) | 17.79 | >= 3.00 | +14.79 cm |
| aire GZ 0-60° | 56.19 | >= 15.00 | +41.19 mm.rad |
| gîte sous 10 m/s | 10.66 | <= 12.00 | +1.34 ° |
| gîte sous 7 m/s | 4.67 | <= 5.00 | +0.33 ° |
| franc-bord | 15.30 | >= 8.00 | +7.30 cm |
| immersion des tuyères | 9.15 | >= 0.00 | +9.15 cm |
| assiette au repos | 0.35 | <= 5.00 | +4.65 ° |
| LOA | 1.66 | <= 2.40 | +0.74 m |
| largeur hors-tout | 0.70 | <= 0.80 | +0.10 m |
| garde des ailes/plateaux | 9.92 | >= 0.00 | +9.92 cm |
| contact - gîte moyenne | 11.64 | >= 2.00 | +9.64 ° |
| inondation aile basse | 25.94 | >= 25.00 | +0.94 ° |
| inondation - gîte fort | 15.28 | >= 5.00 | +10.28 ° |
| trous au piège ailes sèches | 100.00 | >= 2.00 | +98.00 cm |

</details>

### C1 – Tortue à crête

Après optimisation : GO, tient tous les cas dégradés, score Testa 190, force latérale 40 N, masse 46.5 kg. Variables en butée : FLARE mini (-9.56), LEST maxi (9.96).

| Coupes | Courbes GZ |
|---|---|
| ![coupes C1](img/optim_coupes_C1.png) | ![GZ C1](img/optim_gz_degrades_C1.png) |

![Convergence C1](img/convergence_C1.png)

<details><summary>Variables et marges</summary>

| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.345 | 1.947 | 1 à 2.35 |  |
| `B_MAX` | 0.4761 | 0.419 | 0.25 à 0.5 |  |
| `CREUX` | 0.2064 | 0.2166 | 0.15 à 0.55 |  |
| `DEADRISE` | 23.56 | 28.41 | 0 à 45 |  |
| `FLARE` | -4.605 | -9.563 | -10 à 30 | **butée** |
| `F_BOUCHAIN` | 0.1938 | 0.5225 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 0.5937 | 2.457 | 0.2 à 3 |  |
| `X_MAITRE` | 0.4366 | 0.5949 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.6234 | 0.3786 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.5431 | 0.5914 | 0.3 à 0.9 |  |
| `B_ETRAVE` | 0.155 | 0.2476 | 0.02 à 0.3 |  |
| `B_TABLEAU` | 0.3002 | 0.8149 | 0.3 à 1 |  |
| `ROCKER_AV` | 0.1256 | 0.1278 | 0 à 0.15 |  |
| `ROCKER_AR` | 0.0967 | 0.005282 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.03041 | 0.06089 | 0.03 à 0.2 |  |
| `CRETE_LARGEUR` | 0.2109 | 0.3215 | 0.1 à 0.35 |  |
| `CRETE_HAUTEUR` | 0.1775 | 0.1815 | 0.1 à 0.45 |  |
| `CRETE_LONGUEUR` | 2.2 | 1.602 | 1.5 à 2.2 |  |
| `CRETE_X` | 0.5584 | 0.5219 | 0.35 à 0.65 |  |
| `CRETE_RELEVE` | 0.09516 | 0.0397 | 0 à 0.15 |  |
| `PLATEAUX_LARGEUR` | 0.8997 | 0.8871 | 0.45 à 0.9 |  |
| `LEST` | 6.421 | 9.958 | 0 à 10 | **butée** |


| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.42 | >= 3.00 | +0.42 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.17 | >= 0.00 | +1.17 cm |
| GM0 (KG+1cm) | 13.80 | >= 3.00 | +10.80 cm |
| aire GZ 0-60° | 69.38 | >= 15.00 | +54.38 mm.rad |
| gîte sous 10 m/s | 10.61 | <= 12.00 | +1.39 ° |
| gîte sous 7 m/s | 4.62 | <= 5.00 | +0.38 ° |
| franc-bord | 8.18 | >= 8.00 | +0.18 cm |
| immersion des tuyères | 11.36 | >= 0.00 | +11.36 cm |
| assiette au repos | 0.98 | <= 5.00 | +4.02 ° |
| LOA | 1.98 | <= 2.40 | +0.42 m |
| largeur hors-tout | 0.89 | <= 0.90 | +0.02 m |
| garde des ailes/plateaux | 9.24 | >= 0.00 | +9.24 cm |
| contact - gîte moyenne | 7.15 | >= 2.00 | +5.15 ° |

</details>

### C1-court – Crête courte

Après optimisation : GO, tient tous les cas dégradés, score Testa 194, force latérale 41 N, masse 48.5 kg. Variables en butée : L_COQUE maxi (2.34), W_BOUCHAIN maxi (2.95), ROCKER_AV maxi (0.149), ROCKER_AR maxi (0.0983), HAUTEUR_BOMBE mini (0.0301), PLATEAUX_LARGEUR maxi (0.895), LEST maxi (10).

| Coupes | Courbes GZ |
|---|---|
| ![coupes C1-court](img/optim_coupes_C1-court.png) | ![GZ C1-court](img/optim_gz_degrades_C1-court.png) |

![Convergence C1-court](img/convergence_C1-court.png)

<details><summary>Variables et marges</summary>

| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.35 | 2.337 | 1 à 2.35 | **butée** |
| `B_MAX` | 0.4535 | 0.4521 | 0.25 à 0.5 |  |
| `CREUX` | 0.2049 | 0.2236 | 0.15 à 0.55 |  |
| `DEADRISE` | 25.02 | 25.45 | 0 à 45 |  |
| `FLARE` | -10 | 4.613 | -10 à 30 |  |
| `F_BOUCHAIN` | 0.368 | 0.3566 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 2.679 | 2.954 | 0.2 à 3 | **butée** |
| `X_MAITRE` | 0.5918 | 0.6517 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.5782 | 0.327 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.3773 | 0.4236 | 0.3 à 0.9 |  |
| `B_ETRAVE` | 0.03059 | 0.1663 | 0.02 à 0.3 |  |
| `B_TABLEAU` | 0.4416 | 0.6161 | 0.3 à 1 |  |
| `ROCKER_AV` | 0.138 | 0.149 | 0 à 0.15 | **butée** |
| `ROCKER_AR` | 0.09091 | 0.09825 | 0 à 0.1 | **butée** |
| `HAUTEUR_BOMBE` | 0.03013 | 0.03009 | 0.03 à 0.2 | **butée** |
| `CRETE_LARGEUR` | 0.1943 | 0.3413 | 0.1 à 0.35 |  |
| `CRETE_HAUTEUR` | 0.2688 | 0.237 | 0.1 à 0.45 |  |
| `CRETE_LONGUEUR` | 1.299 | 1.282 | 0.5 à 1.3 |  |
| `CRETE_X` | 0.5622 | 0.6013 | 0.55 à 0.9 |  |
| `CRETE_RELEVE` | 0.04333 | 0.04928 | 0 à 0.15 |  |
| `PLATEAUX_LARGEUR` | 0.8994 | 0.8949 | 0.45 à 0.9 | **butée** |
| `LEST` | 3.654 | 9.999 | 0 à 10 | **butée** |


| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.78 | >= 3.00 | +0.78 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.19 | >= 0.00 | +1.19 cm |
| GM0 (KG+1cm) | 13.79 | >= 3.00 | +10.79 cm |
| aire GZ 0-60° | 77.82 | >= 15.00 | +62.82 mm.rad |
| gîte sous 10 m/s | 10.37 | <= 12.00 | +1.63 ° |
| gîte sous 7 m/s | 4.46 | <= 5.00 | +0.54 ° |
| franc-bord | 8.60 | >= 8.00 | +0.60 cm |
| immersion des tuyères | 9.35 | >= 0.00 | +9.35 cm |
| assiette au repos | 0.72 | <= 5.00 | +4.28 ° |
| LOA | 2.37 | <= 2.40 | +0.03 m |
| largeur hors-tout | 0.89 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 9.09 | >= 0.00 | +9.09 cm |
| contact - gîte moyenne | 7.03 | >= 2.00 | +5.03 ° |

</details>

### C1-bas – Crête basse et large

Après optimisation : GO, tient tous les cas dégradés, score Testa 211, force latérale 41 N, masse 44.5 kg. Variables en butée : F_BOUCHAIN mini (0.0665), REMPL_AR maxi (0.898), B_TABLEAU maxi (0.993), ROCKER_AV maxi (0.149), HAUTEUR_BOMBE mini (0.03), CRETE_HAUTEUR maxi (0.22), CRETE_X maxi (0.644), CRETE_RELEVE mini (0.000524), PLATEAUX_LARGEUR maxi (0.895).

| Coupes | Courbes GZ |
|---|---|
| ![coupes C1-bas](img/optim_coupes_C1-bas.png) | ![GZ C1-bas](img/optim_gz_degrades_C1-bas.png) |

![Convergence C1-bas](img/convergence_C1-bas.png)

<details><summary>Variables et marges</summary>

| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.35 | 1.872 | 1 à 2.35 |  |
| `B_MAX` | 0.4636 | 0.4499 | 0.25 à 0.5 |  |
| `CREUX` | 0.2194 | 0.2315 | 0.15 à 0.55 |  |
| `DEADRISE` | 27.34 | 30.44 | 0 à 45 |  |
| `FLARE` | -9.368 | -2.2 | -10 à 30 |  |
| `F_BOUCHAIN` | 0.0505 | 0.06654 | 0.05 à 0.95 | **butée** |
| `W_BOUCHAIN` | 1.902 | 0.9048 | 0.2 à 3 |  |
| `X_MAITRE` | 0.6554 | 0.6222 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.7929 | 0.6751 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.899 | 0.8981 | 0.3 à 0.9 | **butée** |
| `B_ETRAVE` | 0.1284 | 0.1588 | 0.02 à 0.3 |  |
| `B_TABLEAU` | 0.5079 | 0.9927 | 0.3 à 1 | **butée** |
| `ROCKER_AV` | 0.1388 | 0.1492 | 0 à 0.15 | **butée** |
| `ROCKER_AR` | 0.09797 | 0.07421 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.03068 | 0.03001 | 0.03 à 0.2 | **butée** |
| `CRETE_LARGEUR` | 0.2208 | 0.2638 | 0.22 à 0.42 |  |
| `CRETE_HAUTEUR` | 0.22 | 0.2199 | 0.08 à 0.22 | **butée** |
| `CRETE_LONGUEUR` | 2.2 | 2.049 | 1.5 à 2.2 |  |
| `CRETE_X` | 0.6283 | 0.6441 | 0.35 à 0.65 | **butée** |
| `CRETE_RELEVE` | 0.005515 | 0.000524 | 0 à 0.15 | **butée** |
| `PLATEAUX_LARGEUR` | 0.9 | 0.8954 | 0.45 à 0.9 | **butée** |
| `LEST` | 7.007 | 8.151 | 0 à 10 |  |


| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.23 | >= 3.00 | +0.23 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.29 | >= 0.00 | +1.29 cm |
| GM0 (KG+1cm) | 15.13 | >= 3.00 | +12.13 cm |
| aire GZ 0-60° | 74.11 | >= 15.00 | +59.11 mm.rad |
| gîte sous 10 m/s | 10.75 | <= 12.00 | +1.25 ° |
| gîte sous 7 m/s | 4.71 | <= 5.00 | +0.29 ° |
| franc-bord | 8.13 | >= 8.00 | +0.13 cm |
| immersion des tuyères | 9.79 | >= 0.00 | +9.79 cm |
| assiette au repos | 0.80 | <= 5.00 | +4.20 ° |
| LOA | 1.90 | <= 2.40 | +0.50 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 8.97 | >= 0.00 | +8.97 cm |
| contact - gîte moyenne | 6.62 | >= 2.00 | +4.62 ° |

</details>

### C5 – Quillon porte-batterie (coque C1)

Après optimisation : GO, tient tous les cas dégradés, score Testa 179, force latérale 40 N, masse 46.6 kg. Variables en butée : FLARE mini (-9.61), W_BOUCHAIN maxi (3), B_TABLEAU maxi (0.999), HAUTEUR_BOMBE mini (0.0329), CRETE_RELEVE maxi (0.149).

| Coupes | Courbes GZ |
|---|---|
| ![coupes C5](img/optim_coupes_C5.png) | ![GZ C5](img/optim_gz_degrades_C5.png) |

![Convergence C5](img/convergence_C5.png)

<details><summary>Variables et marges</summary>

| Variable | Avant | Après | Bornes | |
|---|---:|---:|---|---|
| `L_COQUE` | 2.349 | 1.965 | 1 à 2.35 |  |
| `B_MAX` | 0.4838 | 0.4293 | 0.25 à 0.5 |  |
| `CREUX` | 0.2117 | 0.2237 | 0.15 à 0.55 |  |
| `DEADRISE` | 26.31 | 29.32 | 0 à 45 |  |
| `FLARE` | -2.717 | -9.612 | -10 à 30 | **butée** |
| `F_BOUCHAIN` | 0.3494 | 0.4132 | 0.05 à 0.95 |  |
| `W_BOUCHAIN` | 2.215 | 3 | 0.2 à 3 | **butée** |
| `X_MAITRE` | 0.6906 | 0.5915 | 0.4 à 0.7 |  |
| `REMPL_AV` | 0.7314 | 0.6472 | 0.3 à 0.8 |  |
| `REMPL_AR` | 0.7668 | 0.6321 | 0.3 à 0.9 |  |
| `B_ETRAVE` | 0.2293 | 0.2493 | 0.02 à 0.3 |  |
| `B_TABLEAU` | 0.5173 | 0.9994 | 0.3 à 1 | **butée** |
| `ROCKER_AV` | 0.1307 | 0.1423 | 0 à 0.15 |  |
| `ROCKER_AR` | 0.07126 | 0.08966 | 0 à 0.1 |  |
| `HAUTEUR_BOMBE` | 0.03 | 0.03285 | 0.03 à 0.2 | **butée** |
| `CRETE_LARGEUR` | 0.2088 | 0.2987 | 0.1 à 0.35 |  |
| `CRETE_HAUTEUR` | 0.1868 | 0.1176 | 0.1 à 0.45 |  |
| `CRETE_LONGUEUR` | 2.199 | 2.042 | 1.5 à 2.2 |  |
| `CRETE_X` | 0.5291 | 0.5813 | 0.35 à 0.65 |  |
| `CRETE_RELEVE` | 0.07087 | 0.149 | 0 à 0.15 | **butée** |
| `PLATEAUX_LARGEUR` | 0.9 | 0.8445 | 0.45 à 0.9 |  |
| `QUILLON_PROFONDEUR` | 0.1002 | 0.1075 | 0.1 à 0.15 |  |
| `LEST` | 8.552 | 8.678 | 0 à 10 |  |


| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.36 | >= 3.00 | +0.36 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.23 | >= 0.00 | +1.23 cm |
| GM0 (KG+1cm) | 14.50 | >= 3.00 | +11.50 cm |
| aire GZ 0-60° | 65.17 | >= 15.00 | +50.17 mm.rad |
| gîte sous 10 m/s | 10.41 | <= 12.00 | +1.59 ° |
| gîte sous 7 m/s | 4.35 | <= 5.00 | +0.65 ° |
| franc-bord | 8.17 | >= 8.00 | +0.17 cm |
| immersion des tuyères | 8.40 | >= 0.00 | +8.40 cm |
| assiette au repos | 0.25 | <= 5.00 | +4.75 ° |
| LOA | 1.99 | <= 2.40 | +0.41 m |
| largeur hors-tout | 0.84 | <= 0.90 | +0.06 m |
| garde des ailes/plateaux | 9.63 | >= 0.00 | +9.63 cm |
| contact - gîte moyenne | 8.50 | >= 2.00 | +6.50 ° |

</details>
<!-- fin -->

## Le seuil de force latérale dessine l'optimum

Après optimisation, les concepts finissent tous près de 40 N : exactement le seuil de la pénalité. Ce seuil,
choisi sans mesure, décide donc en partie de la taille du bateau. Pour le voir, R0, C2 et C1-bas ont été
réoptimisés **sans pénalité de force** (2 départs de 3000 évaluations).

![Avec et sans pénalité de force](img/seuil_force.png)

<!-- auto:seuil_force -->
| Concept | Seuil de force | Score Testa | Force latérale (N) | Production (Wh/j) | Wh/km | L_COQUE (m) | Masse (kg) | Tous cas tenus |
|---|---|---:|---:|---:|---:|---:|---:|---|
| R0 | 40 N | 171 | 40 | 534 | 3.12 | 1.57 | 42.9 | oui |
| R0 | aucun | 233 | 70 | 796 | 3.42 | 2.35 | 54.1 | oui |
| C2 | 40 N | 134 | 40 | 465 | 3.48 | 1.32 | 42.0 | oui |
| C2 | aucun | 211 | 72 | 735 | 3.49 | 2.35 | 52.4 | oui |
| C1-bas | 40 N | 211 | 41 | 588 | 2.79 | 1.87 | 44.5 | oui |
| C1-bas | aucun | 239 | 48 | 712 | 2.98 | 2.35 | 52.4 | oui |
<!-- fin -->

*À retenir :*

- *Sans pénalité, les trois concepts reprennent leur longueur maximale (2,35 m) et leur score remonte : de 171 à
  233 pour R0, de 134 à 211 pour C2, de 211 à 239 pour C1-bas.*
- *R0 et C2 retrouvent environ 70 N de force latérale. C1-bas ne monte qu'à 48 N : la crête prend moins le vent
  que le dôme pour le même redressement.*
- *Le classement en tête ne change pas. Sans pénalité, C1-bas et R0 sont à moins de 5 % l'un de l'autre, et la
  règle les départage par la force latérale : C1-bas reste devant.*
- *Le seuil de 40 N n'a pas de base mesurée. Il faut le relier à une exigence réelle (dérive acceptable, tenue
  de cap avec la direction différentielle) avant de figer la longueur du bateau.*
