# 6. Recommandation pour la maquette 1:3

[Sommaire](README.md) · Précédent : [5. Optimisation](05-resultats-optimisation.md) · Suivant : [7. Hypothèses et limites](07-hypotheses-et-limites.md)

<!-- auto:entete2 -->
> **Phase 1** : calculé le 2026-12-02 15:45, commit `6dea92e`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
>
> **Phase 2 (fin)** : calculé le 2026-12-03 17:44, commit `396e5d4`.
<!-- fin -->

## Le concept : une coque à crête, C1 ou C1-bas

Les quatre concepts à crête (C1, C1-bas, C1-court, C5) sont GO et tiennent tous les cas dégradés
éliminatoires ; les concepts à ailes (R0, C3, C4) et le dos de baleine (C2) ne le sont pas à 0,90 m de largeur
hors-tout. C1 et C1-bas sont en tête : 213,7 points pour C1 après affinage, 208,5 pour C1-bas.

**C1 et C1-bas sont deux variantes d'un même concept** : même modèle (coque, crête en mousse sans ouverture,
deux plateaux solaires, aileron), même crête optimale d'environ 22 × 22 cm. Ils diffèrent par la **forme de la
coque** (fond, tableau, bouchain, évasement) et la profondeur d'aileron.

<!-- texte:choix -->
**Résultat du calcul : C1 devant.** Après 8 départs chacun, C1 obtenait 213,1 points de score pénalisé et
C1-bas 208,5, soit 2,2 % d'écart. Leur score brut est le même (248 contre 247) : l'écart vient entièrement de la
tenue au vent (pénalité de 34 points contre 38). C1 a ensuite été affiné jusqu'à convergence (213,1 → 213,7 ;
7 départs sur 10 à moins de 2 % du meilleur), ce qui creuse l'écart à 2,5 %. Ce classement dépend du modèle de vent (voir ci-dessous) : **C1 est le choix par
défaut, C1-bas reste une alternative de même valeur** tant que ce modèle n'est pas calé.

### Ce que la maquette ne fait pas : départager C1 et C1-bas

C1 et C1-bas **se départagent par le calcul**, pas par la maquette : la forme de coque change la traînée de carène
et d'appendices et la tenue au vent. Aujourd'hui, leur score brut et leur énergie par kilomètre sont identiques :
**tout l'écart vient du modèle de vent** (pénalités de puissance au vent de travers et de face). Ce modèle dépend
d'hypothèses à caler : puissance réellement disponible (production, charge de bord, mauvais mois), marge vagues
×1,5, et **aucune vague dans le calcul** (eau plate, vent seul). L'écart C1 / C1-bas n'est donc pas plus solide
que ces hypothèses ; l'étude de sensibilité ([7. Hypothèses](07-hypotheses-et-limites.md)) montre quand il
s'inverse. Une maquette 1:3 ne mesure pas ces écarts de quelques pour cent (la
traînée ne se transpose pas à l'échelle sans correction). Voir
[5. Optimisation](05-resultats-optimisation.md#c1-et-c1-bas--le-calcul-les-départage-par-la-coque).

### Ce que la maquette fait : valider le redressement prédit

Le calcul de redressement (courbes GZ, équilibres, cas dégradés) est de l'hydrostatique : il se transpose
exactement à l'échelle 1:3. La maquette sert à **vérifier ces prédictions**, pas à choisir la coque.

## La maquette : une coque, des crêtes interchangeables

Coque de la maquette :

<!-- auto:maquette_coque -->
**C1, optimum nominal, cotes arrondies**.
<!-- fin -->

Ce sont les **cotes constructibles** de l'optimum de C1 (crête au cm, coque au mm, angles au degré), revalidées
sur tous les critères et tous les cas dégradés : 209,9 points au lieu de 213,7 (−1,8 %), tout tenu. Voir
[Cotes constructibles](#cotes-constructibles--c1-arrondi) plus bas.

<!-- texte:coque_maquette -->
**Pourquoi C1 :** c'est la coque qui gagne après les 5 départs supplémentaires, avec un écart pénalisé de 2,2 %,
au-dessus du seuil de 2 % fixé pour départager. La règle « à moins de 2 %, prendre la plus simple à fabriquer »
ne s'applique donc pas. Elle n'aurait d'ailleurs rien tranché : le nouvel optimum de C1 a autant de tumblehome
que C1-bas (`FLARE` -9,9° contre -10,0°, tous deux en butée). Côté fabrication, C1 a un fond plus en V, un
aileron moins profond (5 cm contre 13) et un tirant d'eau plus faible (0,19 m contre 0,25 m). Comme la maquette
valide le redressement et non la coque, ses résultats valent pour les deux variantes, à quelques millimètres de
GZ près.

Crêtes interchangeables (fixation démontable, même plan de pont), toutes en **8 tronçons étanches** :

1. une crête **basse de 16 cm**, nettement sous la limite de redressement prédite (18,4 cm avec le KG prévu,
   jamais moins de 17,7 cm pour une erreur de KG de ±2 cm) : la maquette ne doit PAS se redresser ;
2. la crête de **22 cm**, proche de celle de l'optimum (23 cm) : elle doit se redresser ;
3. une crête **haute de 28 cm** : elle doit se redresser, avec une courbe GZ différente ;
4. en option, une crête de **17,5 cm**, juste sous la limite prédite de 18,4 cm (environ 3 mm sur la maquette) : son résultat
   dépend surtout de l'erreur sur G, elle ne sert qu'à affiner la limite une fois G mesuré.

La hauteur de crête limite dépend du G réel de la maquette : le tableau « La limite dépend du G réel » ci-dessous
la donne pour une erreur de KG de −2 à +2 cm (grandeur réelle). Si la maquette se comporte comme prévu avec les
crêtes de 16, 22 et 28 cm, le modèle de redressement est validé de part et d'autre de sa limite. Les lest, batteries et masses restent les mêmes d'une crête à l'autre.

### Prédictions Testa à comparer aux mesures

<!-- auto:maquette -->
Coque : C1 nominal, cotes arrondies (optim/arrondi_C1.json), lest et aménagement inchangés ; seule la hauteur de crête change (crêtes interchangeables). Crête en 8 tronçons étanches, masse des 7 cloisons comptée (0.75 kg en grandeur réelle pour la crête de 22 cm).

**Prédictions nominales** : KG tel que construit, sans la marge de 1 cm des optimisations. La maquette doit mesurer son KG réel (essai d'inclinaison ou bascule) et corriger la prédiction : GZ corrigé = GZ prédit − (KG mesuré − KG prédit) × sin(gîte).

Masses données pour l'eau de mer (1025 kg/m³). En eau douce, toutes les masses sont à multiplier par 0.976 (ligne « eau douce ») : les GZ prédits restent alors valables.

Échelle 1:3 : longueurs et GZ / 3, masses / 27, moments / 81. L'hydrostatique (redressement, équilibres) se transpose exactement ; seuls les effets dynamiques (vagues, roulis) ne se transposent pas.

#### Limite de redressement prédite

Avec le KG prédit, hauteur de crête minimale qui se redresse encore : **18.4 cm** (maquette 6.1 cm).

##### La limite dépend du G réel

Un G plus haut que prévu relève la crête limite. Mesurer le KG de la maquette (avec la crête montée) et lire la limite dans ce tableau ; une crête nettement sous la limite ne doit pas se redresser, une crête nettement au-dessus doit se redresser. Écart de KG mesuré moins prédit, grandeur nature et maquette :

| Erreur de KG 1:1 (cm) | Erreur de KG maquette (mm) | Crête limite 1:1 (cm) | Crête limite maquette (cm) | 16 cm | 17,5 cm |
|---:|---:|---:|---:|---|---|
| -2.0 | -6.7 | 17.7 | 5.90 | **ne se redresse pas** | **ne se redresse pas** |
| -1.5 | -5.0 | 17.9 | 5.96 | **ne se redresse pas** | **ne se redresse pas** |
| -1.0 | -3.3 | 18.1 | 6.05 | **ne se redresse pas** | **ne se redresse pas** |
| -0.5 | -1.7 | 18.3 | 6.10 | **ne se redresse pas** | **ne se redresse pas** |
| +0.0 | +0.0 | 18.5 | 6.16 | **ne se redresse pas** | **ne se redresse pas** |
| +0.5 | +1.7 | 18.7 | 6.22 | **ne se redresse pas** | **ne se redresse pas** |
| +1.0 | +3.3 | 18.8 | 6.28 | **ne se redresse pas** | **ne se redresse pas** |
| +1.5 | +5.0 | 19.0 | 6.33 | **ne se redresse pas** | **ne se redresse pas** |
| +2.0 | +6.7 | 19.2 | 6.39 | **ne se redresse pas** | **ne se redresse pas** |

La crête basse de **16 cm** (maquette 5.3 cm) est la crête de validation : elle reste sous la limite tant que le G réel n'est pas plus bas que prévu de plus de 2 cm (en grandeur réelle). La crête de 17,5 cm est une **option** : trop près de la limite (environ -3.1 mm sur la maquette), son résultat dépend surtout de l'erreur sur G.

Balayage de la hauteur de crête avec le KG prédit :

| Crête 1:1 (cm) | Crête 1:3 (cm) | Se redresse | GZ min ]0°,180°[ 1:3 (mm) |
|---:|---:|---|---:|
| 6 | 2.0 | non | -23.7 |
| 7 | 2.3 | non | -22.0 |
| 8 | 2.7 | non | -20.6 |
| 9 | 3.0 | non | -19.1 |
| 10 | 3.3 | non | -17.4 |
| 11 | 3.7 | non | -15.6 |
| 12 | 4.0 | non | -13.8 |
| 13 | 4.3 | non | -12.0 |
| 14 | 4.7 | non | -10.0 |
| 15 | 5.0 | non | -7.5 |
| 16 | 5.3 | non | -5.3 |
| 17 | 5.7 | non | -3.2 |
| 18 | 6.0 | non | -1.0 |
| 19 | 6.3 | oui | +1.4 |
| 20 | 6.7 | oui | +3.9 |
| 21 | 7.0 | oui | +5.2 |
| 22 | 7.3 | oui | +5.1 |
| 23 | 7.7 | oui | +5.0 |
| 24 | 8.0 | oui | +5.0 |
| 25 | 8.3 | oui | +4.9 |
| 26 | 8.7 | oui | +4.8 |
| 27 | 9.0 | oui | +4.7 |
| 28 | 9.3 | oui | +4.7 |
| 29 | 9.7 | oui | +4.6 |
| 30 | 10.0 | oui | +4.5 |

#### Prédictions par crête

| Grandeur | crête 16.0 cm (1:3 : 5.3 cm) | crête 17.5 cm (1:3 : 5.8 cm) | crête 22.0 cm (1:3 : 7.3 cm) | crête 28.0 cm (1:3 : 9.3 cm) |
|---|---:|---:|---:|---:|
| Masse maquette (g) | 1815 | 1831 | 1880 | 1946 |
| Masse maquette en eau douce (g) | 1771 | 1787 | 1835 | 1898 |
| dont lest (g) | 367 | 367 | 367 | 367 |
| KG maquette (mm) | 49.8 | 50.7 | 53.5 | 57.6 |
| Tirant d'eau coque (mm) | 43.9 | 44.0 | 44.5 | 45.2 |
| GM0 (mm) | 66.1 | 64.9 | 61.3 | 55.9 |
| GZ max (mm) à (°) | 36.0 à 40 | 35.3 à 40 | 33.0 à 40 | 34.3 à 135 |
| AVS (°) | 153 | 159 | 180 | 180 |
| GZ min ]0°,180°[ (mm) | -5.3 | -2.1 | +5.1 | +4.7 |
| **Se redresse (intact)** | **non** (équilibres stables +0°, +180°) | **non** (équilibres stables -171°, +0°, +171°) | **oui** | **oui** |
| D4mc Crête cloisonnée en 8 : 25 % d'eau dans un tronçon | ÉCHEC, GZ min -6.5 mm, gîte d'équilibre +0°, +180° | ÉCHEC, GZ min -3.5 mm, gîte d'équilibre -173°, +0°, +173° | OK, GZ min +4.7 mm | OK, GZ min +4.0 mm |
| D5 +5 % de masse sur le pont | ÉCHEC, GZ min -5.9 mm, gîte d'équilibre +0°, +180° | ÉCHEC, GZ min -2.9 mm, gîte d'équilibre -174°, +0°, +174° | OK, GZ min +5.6 mm | OK, GZ min +7.0 mm |
| D7 Lest décalé de 3 cm | ÉCHEC, GZ min -7.3 mm, gîte d'équilibre +2°, +174° | ÉCHEC, GZ min -4.1 mm, gîte d'équilibre +2°, +166° | OK, GZ min +4.0 mm, gîte d'équilibre +2° | OK, GZ min +5.4 mm, gîte d'équilibre +2° |
| D8 Un plateau arraché | OK, GZ min -1.1 mm, gîte d'équilibre -5° | OK, GZ min -0.7 mm, gîte d'équilibre -5° | OK, GZ min +0.5 mm, gîte d'équilibre -5° | OK, GZ min +2.0 mm, gîte d'équilibre -6° |
| D4mc : eau à mettre dans le tronçon (g, 1:3) | 84 (crête 2/8) | 92 (crête 2/8) | 116 (crête 7/8) | 148 (crête 5/8) |
| D5 : masse à poser sur le pont (g, 1:3) | 91 | 92 | 94 | 97 |

Cas testables en piscine :

- **D4mc** : 25 % du volume d'un seul tronçon rempli d'eau (le pire, indiqué ; sur la maquette, remplir réellement ce tronçon ou y fixer la même masse d'eau en sac souple, qui doit pouvoir se déplacer dans le tronçon).
- **D5** : 5 % de la masse posé sur le pont (centre des panneaux).
- **D7** : lest décalé latéralement de 3 cm grandeur réelle, soit 1.0 cm sur la maquette : mesurer la gîte d'équilibre.
- Pour un cas dissymétrique (D7, D8), « OK » signifie un seul équilibre stable, à moins de 20° ; le GZ min est celui du côté le plus faible et peut être négatif sans chavirage durable (le bateau revient par l'autre bord).
- **D8** : plateau tribord démonté (avec ses panneaux) : mesurer la gîte d'équilibre et le redressement.

À mesurer sur la maquette, pour chaque crête et chaque cas : se redresse ou non depuis le chavirage complet (180°), gîte(s) d'équilibre, et si possible la courbe GZ (moment de redressement mesuré à gîte imposée / poids). Courbes prédites : img/maquette_C1_arrondi_gz_intact_cretes.png, img/maquette_C1_arrondi_gz_crete_*mm.png ; valeurs : donnees/optim/maquette_C1_arrondi/gz_maquette.csv (GZ en mm à l'échelle 1:3).


![gz_crete_160mm](img/maquette_C1_arrondi_gz_crete_160mm.png)

![gz_crete_175mm](img/maquette_C1_arrondi_gz_crete_175mm.png)

![gz_crete_220mm](img/maquette_C1_arrondi_gz_crete_220mm.png)

![gz_crete_280mm](img/maquette_C1_arrondi_gz_crete_280mm.png)

![gz_intact_cretes](img/maquette_C1_arrondi_gz_intact_cretes.png)
<!-- fin -->

**En eau douce (piscine)**, toutes les masses de la maquette sont à multiplier par 1000/1025 = 0,976 pour garder
le même enfoncement : les GZ prédits restent alors valables tels quels.

## Version robuste, cotes arrondies, logement des batteries et du lest

### Version robuste : trop chère pour construire dessus

La **version robuste** est C1 réaffiné sous des hypothèses prudentes, toutes à la fois : G 2 cm plus haut
(`MARGE_KG` = 2 cm), panneaux à 3 kg/m², crête 20 % plus lourde (mousse et peau), Cd de fardage 1,4.

- **Elle tient tout sous ces hypothèses** (144,5 points), mais sous les hypothèses nominales elle ne fait que
  **145,9 points contre 213,7, soit −68 points (−32 %)**. Arrondie : 140,2.
- Pour tenir la gîte sous 7 m/s (≤ 5°) avec un Cd de 1,4, l'optimiseur élargit la coque (0,476 m) et la crête
  (29 cm), raccourcit la crête (1,71 m) et approfondit l'aileron (14 cm). Le score brut tombe de 248 à 207 et la
  pénalité de vent passe de 34 à 61 points (vitesse utile par travers de 10 m/s 0,83 m/s au lieu de 0,93).
- **Elle n'est pas convergée** : la première passe s'est arrêtée sur une coque NO-GO (gîte sous 7 m/s 5,4°),
  cinq passes exploratoires y sont restées bloquées, la septième a trouvé une coque qui tient tout. Une meilleure version robuste existe peut-être, mais l'écart est
  trop grand pour qu'elle le comble.
- **Inversement, l'optimum nominal sous hypothèses prudentes** perd des marges mais **se redresse toujours** :
  GZ ]0°,180°[ +1,2 cm. Il perd la marge de 3 cm entre 90° et 170° (1,6 cm), la gîte maxi (16° sous 10 m/s,
  6,5° sous 7 m/s) et le franc-bord (7,75 cm).

**Choix : la maquette est construite sur l'optimum nominal arrondi.** L'écart est loin d'être faible ; ce sont
les hypothèses prudentes qu'il faut lever, en pesant une éprouvette de crête et de panneau et en mesurant G.

<!-- auto:robuste -->
Hypothèses **prudentes**, toutes à la fois : G 2 cm plus haut que prévu (`MARGE_KG` = 2 cm au lieu de 1), panneaux à 3 kg/m² (au lieu de 2), crête 20 % plus lourde (mousse et peau), Cd de fardage 1,4 (au lieu de 1,1). La **version robuste** est l'optimum de C1 réaffiné sous ces hypothèses, depuis l'optimum nominal. Chaque version est évaluée sous les deux jeux d'hypothèses ; « écart » = score pénalisé sous hypothèses nominales, comparé à l'optimum nominal.

| Grandeur | Optimum nominal | Nominal arrondi | Version robuste | Robuste arrondie | Sans tumblehome (FLARE ≥ 0) |
|---|---:|---:|---:|---:|---:|
| Score pénalisé, hypothèses nominales | 213.7 | 209.9 | 145.9 | 140.2 | 212.0 |
| Écart à l'optimum nominal | +0.0 (+0.0 %) | -3.8 (-1.8 %) | -67.8 (-31.7 %) | -73.5 (-34.4 %) | -1.7 (-0.8 %) |
| Score Testa brut, nominales | 248.2 | 245.7 | 207.2 | 203.9 | 247.4 |
| Tout tenu, hypothèses nominales | **oui** | **oui** | **oui** | **oui** | **oui** |
| Score pénalisé, hypothèses prudentes | -231.7 | -200.0 | 144.5 | 138.8 | -229.0 |
| Tout tenu, hypothèses prudentes | non (GZ_min [90°,170°] (KG+1cm) ; gîte sous 10 m/s ; gîte sous 7 m/s ; franc-bord) | non (GZ_min [90°,170°] (KG+1cm) ; gîte sous 10 m/s ; gîte sous 7 m/s ; franc-bord) | **oui** | **oui** | non (GZ_min [90°,170°] (KG+1cm) ; gîte sous 10 m/s ; gîte sous 7 m/s ; franc-bord) |
| GZ min 90-170° (cm), nominales / prudentes | 3.12 / 1.61 | 3.12 / 1.67 | 3.51 / 3.13 | 3.52 / 3.15 | 3.13 / 1.63 |
| GZ min 0-180° (cm), nominales / prudentes | 1.43 / 1.22 | 1.46 / 1.24 | 1.70 / 1.48 | 1.72 / 1.49 | 1.43 / 1.21 |
| Gîte 10 m/s (°), nominales / prudentes | 10.7 / 16.3 | 10.6 / 16.2 | 6.9 / 10.8 | 6.9 / 10.8 | 10.7 / 16.0 |
| Gîte 7 m/s (°), nominales / prudentes | 4.62 / 6.47 | 4.44 / 6.28 | 3.07 / 4.59 | 3.07 / 4.59 | 4.64 / 6.58 |
| Franc-bord (cm), nominales / prudentes | 8.10 / 7.75 | 8.20 / 7.84 | 8.46 / 8.12 | 8.50 / 8.16 | 8.10 / 7.74 |
| V utile travers 10 m/s (m/s) | 0.93 | 0.93 | 0.83 | 0.82 | 0.93 |
| Pénalité vent (pts), nominales | 34.5 | 35.7 | 61.2 | 63.7 | 35.5 |
| Masse (kg), nominales | 50.3 | 50.3 | 50.7 | 50.8 | 50.7 |
| KG (cm), nominales | 16.0 | 16.0 | 15.2 | 15.2 | 16.3 |
| LOA (m) | 2.380 | 2.379 | 2.379 | 2.378 | 2.380 |
| Largeur hors-tout (m) | 0.896 | 0.890 | 0.895 | 0.890 | 0.896 |

Cotes :

| Variable | Optimum nominal | Nominal arrondi | Version robuste | Robuste arrondie | Sans tumblehome (FLARE ≥ 0) |
|---|---:|---:|---:|---:|---:|
| `L_COQUE` | 2.3500 | 2.3490 | 2.3487 | 2.3480 | 2.3500 |
| `B_MAX` | 0.4621 | 0.4620 | 0.4759 | 0.4760 | 0.4934 |
| `CREUX` | 0.2152 | 0.2150 | 0.2083 | 0.2080 | 0.2180 |
| `DEADRISE` | 26.4606 | 26.0000 | 24.2707 | 24.0000 | 26.7499 |
| `FLARE` | -9.6409 | -10.0000 | -9.6489 | -10.0000 | 1.4868 |
| `F_BOUCHAIN` | 0.2260 | 0.2300 | 0.0519 | 0.0500 | 0.1828 |
| `W_BOUCHAIN` | 2.0279 | 2.0300 | 2.4906 | 2.4900 | 2.5498 |
| `X_MAITRE` | 0.6360 | 0.6360 | 0.6887 | 0.6887 | 0.6221 |
| `REMPL_AV` | 0.4209 | 0.4200 | 0.5218 | 0.5200 | 0.5780 |
| `REMPL_AR` | 0.8854 | 0.8900 | 0.8799 | 0.8800 | 0.8439 |
| `B_ETRAVE` | 0.0212 | 0.0216 | 0.2862 | 0.2857 | 0.0900 |
| `B_TABLEAU` | 0.3748 | 0.3745 | 0.4405 | 0.4412 | 0.5743 |
| `ROCKER_AV` | 0.1342 | 0.1340 | 0.1384 | 0.1380 | 0.1373 |
| `ROCKER_AR` | 0.0668 | 0.0670 | 0.0064 | 0.0060 | 0.0819 |
| `HAUTEUR_BOMBE` | 0.0300 | 0.0300 | 0.0300 | 0.0300 | 0.0300 |
| `CRETE_LARGEUR` | 0.2140 | 0.2200 | 0.2854 | 0.2900 | 0.2168 |
| `CRETE_HAUTEUR` | 0.2330 | 0.2300 | 0.2463 | 0.2500 | 0.2327 |
| `CRETE_LONGUEUR` | 2.1996 | 2.2000 | 1.7128 | 1.7100 | 2.1987 |
| `CRETE_X` | 0.5371 | 0.5364 | 0.6042 | 0.6048 | 0.6500 |
| `CRETE_RELEVE` | 0.0000 | 0.0000 | 0.0014 | 0.0000 | 0.0002 |
| `PLATEAUX_LARGEUR` | 0.8960 | 0.8900 | 0.8948 | 0.8900 | 0.8959 |
| `AILERON_AIRE` | 0.0200 | 0.0200 | 0.0201 | 0.0200 | 0.0200 |
| `AILERON_PROF` | 0.0530 | 0.0530 | 0.1401 | 0.1400 | 0.0500 |
| `LEST` | 9.9204 | 9.9000 | 9.9984 | 10.0000 | 9.9571 |
<!-- fin -->

### Sans tumblehome (FLARE ≥ 0), pour le moule

Pour information, sans changer la recommandation : C1 réaffiné avec un flanc droit ou évasé (`FLARE` ≥ 0, plus
simple à démouler) tient tout et fait **212,0 points, soit −1,7 point (−0,8 %)** par rapport à 213,7. Ses cotes
sont dans le tableau ci-dessus (dernière colonne).

### Cotes constructibles : C1 arrondi

<!-- auto:arrondi_nominal -->
Optimum de `optim`, arrondi : coque au mm, angles au degré, crête et plateaux au cm, coefficients de forme au centième, lest au 100 g. Les cotes bornées par une règle (longueur de coque, largeur des plateaux) sont arrondies vers le bas. Revalidé sur le maillage complet, au pas de 5°, dans tous les cas dégradés.

Arrondi d'abord au plus proche ; si la coque ne tient plus tout, le sens d'arrondi d'une variable à la fois est basculé (celle qui rapporte le plus), jusqu'à ce qu'elle tienne tout.

- tour 1 : `CRETE_LARGEUR` arrondi vers le haut -> score pénalisé 209.9, tout tenu

| Variable | Optimum | Arrondi | Écart |
|---|---:|---:|---:|
| `L_COQUE` | 2.3500 | 2.3490 | -0.0010 |
| `B_MAX` | 0.4621 | 0.4620 | -0.0001 |
| `CREUX` | 0.2152 | 0.2150 | -0.0002 |
| `DEADRISE` | 26.4606 | 26.0000 | -0.4606 |
| `FLARE` | -9.6409 | -10.0000 | -0.3591 |
| `F_BOUCHAIN` | 0.2260 | 0.2300 | +0.0040 |
| `W_BOUCHAIN` | 2.0279 | 2.0300 | +0.0021 |
| `X_MAITRE` | 0.6360 | 0.6360 | -0.0000 |
| `REMPL_AV` | 0.4209 | 0.4200 | -0.0009 |
| `REMPL_AR` | 0.8854 | 0.8900 | +0.0046 |
| `B_ETRAVE` | 0.0212 | 0.0216 | +0.0005 |
| `B_TABLEAU` | 0.3748 | 0.3745 | -0.0004 |
| `ROCKER_AV` | 0.1342 | 0.1340 | -0.0002 |
| `ROCKER_AR` | 0.0668 | 0.0670 | +0.0002 |
| `HAUTEUR_BOMBE` | 0.0300 | 0.0300 | -0.0000 |
| `CRETE_LARGEUR` | 0.2140 | 0.2200 | +0.0060 |
| `CRETE_HAUTEUR` | 0.2330 | 0.2300 | -0.0030 |
| `CRETE_LONGUEUR` | 2.1996 | 2.2000 | +0.0004 |
| `CRETE_X` | 0.5371 | 0.5364 | -0.0007 |
| `CRETE_RELEVE` | 0.0000 | 0.0000 | -0.0000 |
| `PLATEAUX_LARGEUR` | 0.8960 | 0.8900 | -0.0060 |
| `AILERON_AIRE` | 0.0200 | 0.0200 | -0.0000 |
| `AILERON_PROF` | 0.0530 | 0.0530 | +0.0000 |
| `LEST` | 9.9204 | 9.9000 | -0.0204 |

| Grandeur | Optimum | Arrondi | Seuil |
|---|---:|---:|---|
| GZ_min [90°,170°] (KG+1cm) (cm) | 3.117 | 3.123 | >= 3.000 |
| GZ_min ]0°,180°[ (KG+1cm) (cm) | 1.433 | 1.459 | >= 0.000 |
| GM0 (KG+1cm) (cm) | 17.300 | 17.583 | >= 3.000 |
| aire GZ 0-60° (mm.rad) | 70.480 | 70.271 | >= 15.000 |
| gîte sous 10 m/s (°) | 10.690 | 10.578 | <= 12.000 |
| gîte sous 7 m/s (°) | 4.623 | 4.436 | <= 5.000 |
| franc-bord (cm) | 8.105 | 8.196 | >= 8.000 |
| immersion des tuyères (cm) | 9.519 | 9.411 | >= 0.000 |
| vitesse utile, travers 10 m/s (m/s) | 0.934 | 0.930 | >= 0.300 |
| assiette au repos (°) | 0.013 | 0.020 | <= 5.000 |
| LOA (m) | 2.380 | 2.379 | <= 2.400 |
| largeur hors-tout (m) | 0.896 | 0.890 | <= 0.904 |
| garde des ailes/plateaux (cm) | 10.629 | 10.648 | >= 0.000 |
| contact - gîte moyenne (°) | 8.724 | 9.021 | >= 2.000 |
| Score Testa | 248.2 | 245.7 | |
| Score pénalisé | 213.7 | 209.9 | |
| GO (état intact) | True | True | |
| Tous les cas éliminatoires tenus | True | True | |
| Critères perdus | aucun | aucun | |
| Cas dégradés en échec (D4m, D4mc : tests extrêmes) | D4m | D4m | |
| Masse (kg) | 50.27 | 50.28 | |
| KG (cm) | 15.98 | 15.96 | |
| LOA (m) | 2.380 | 2.379 | |
| Largeur hors-tout (m) | 0.896 | 0.890 | |
<!-- fin -->

<details><summary>Arrondi de la version robuste</summary>

<!-- auto:arrondi_robuste -->
Optimum de `optim_prudent`, arrondi : coque au mm, angles au degré, crête et plateaux au cm, coefficients de forme au centième, lest au 100 g. Les cotes bornées par une règle (longueur de coque, largeur des plateaux) sont arrondies vers le bas. Revalidé sur le maillage complet, au pas de 5°, dans tous les cas dégradés.

Arrondi d'abord au plus proche ; si la coque ne tient plus tout, le sens d'arrondi d'une variable à la fois est basculé (celle qui rapporte le plus), jusqu'à ce qu'elle tienne tout.


| Variable | Optimum | Arrondi | Écart |
|---|---:|---:|---:|
| `L_COQUE` | 2.3487 | 2.3480 | -0.0007 |
| `B_MAX` | 0.4759 | 0.4760 | +0.0001 |
| `CREUX` | 0.2083 | 0.2080 | -0.0003 |
| `DEADRISE` | 24.2707 | 24.0000 | -0.2707 |
| `FLARE` | -9.6489 | -10.0000 | -0.3511 |
| `F_BOUCHAIN` | 0.0519 | 0.0500 | -0.0019 |
| `W_BOUCHAIN` | 2.4906 | 2.4900 | -0.0006 |
| `X_MAITRE` | 0.6887 | 0.6887 | +0.0000 |
| `REMPL_AV` | 0.5218 | 0.5200 | -0.0018 |
| `REMPL_AR` | 0.8799 | 0.8800 | +0.0001 |
| `B_ETRAVE` | 0.2862 | 0.2857 | -0.0005 |
| `B_TABLEAU` | 0.4405 | 0.4412 | +0.0007 |
| `ROCKER_AV` | 0.1384 | 0.1380 | -0.0004 |
| `ROCKER_AR` | 0.0064 | 0.0060 | -0.0004 |
| `HAUTEUR_BOMBE` | 0.0300 | 0.0300 | -0.0000 |
| `CRETE_LARGEUR` | 0.2854 | 0.2900 | +0.0046 |
| `CRETE_HAUTEUR` | 0.2463 | 0.2500 | +0.0037 |
| `CRETE_LONGUEUR` | 1.7128 | 1.7100 | -0.0028 |
| `CRETE_X` | 0.6042 | 0.6048 | +0.0006 |
| `CRETE_RELEVE` | 0.0014 | 0.0000 | -0.0014 |
| `PLATEAUX_LARGEUR` | 0.8948 | 0.8900 | -0.0048 |
| `AILERON_AIRE` | 0.0201 | 0.0200 | -0.0001 |
| `AILERON_PROF` | 0.1401 | 0.1400 | -0.0001 |
| `LEST` | 9.9984 | 10.0000 | +0.0016 |

| Grandeur | Optimum | Arrondi | Seuil |
|---|---:|---:|---|
| GZ_min [90°,170°] (KG+1cm) (cm) | 3.131 | 3.151 | >= 3.000 |
| GZ_min ]0°,180°[ (KG+1cm) (cm) | 1.480 | 1.492 | >= 0.000 |
| GM0 (KG+1cm) (cm) | 17.876 | 17.971 | >= 3.000 |
| aire GZ 0-60° (mm.rad) | 63.030 | 62.392 | >= 15.000 |
| gîte sous 10 m/s (°) | 10.771 | 10.767 | <= 12.000 |
| gîte sous 7 m/s (°) | 4.595 | 4.594 | <= 5.000 |
| franc-bord (cm) | 8.124 | 8.157 | >= 8.000 |
| immersion des tuyères (cm) | 11.431 | 11.398 | >= 0.000 |
| vitesse utile, travers 10 m/s (m/s) | 0.793 | 0.783 | >= 0.300 |
| assiette au repos (°) | 0.248 | 0.251 | <= 5.000 |
| LOA (m) | 2.379 | 2.378 | <= 2.400 |
| largeur hors-tout (m) | 0.895 | 0.890 | <= 0.904 |
| garde des ailes/plateaux (cm) | 9.465 | 9.448 | >= 0.000 |
| contact - gîte moyenne (°) | 7.350 | 7.392 | >= 2.000 |
| Score Testa | 204.3 | 201.0 | |
| Score pénalisé | 144.5 | 138.8 | |
| GO (état intact) | True | True | |
| Tous les cas éliminatoires tenus | True | True | |
| Critères perdus | aucun | aucun | |
| Cas dégradés en échec (D4m, D4mc : tests extrêmes) | D4m, D4mc | D4m, D4mc | |
| Masse (kg) | 53.72 | 53.86 | |
| KG (cm) | 16.18 | 16.24 | |
| LOA (m) | 2.379 | 2.378 | |
| Largeur hors-tout (m) | 0.895 | 0.890 | |
<!-- fin -->

</details>

### Logement des batteries et du lest

Le modèle loge les deux batteries LiFePO4 12 V 20 Ah (18,1 × 16,7 × 7,7 cm à plat, 8 kg pour les deux) au plus bas
au-dessus d'un lest de 9,9 kg en plomb **coulé** au fond du V. Contrôlé finement sur la coque arrondie :

- **Tout tient.** Le plomb coulé forme une bande de 2,1 cm de haut sur 99 cm. Les batteries, à plat, ont 1 mm de
  jeu à la paroi : c'est juste, il faut prévoir 5 mm.
- **Avec des lingots du commerce** (rectangulaires, ils restent plus haut dans le V), 5 mm de jeu et un berceau de
  15 mm sous les batteries, G monte de **+0,5 à +0,9 cm**. Dans le pire cas (+0,92 cm), la coque se redresse
  toujours (GZ ]0°,180°[ +1,4 cm) et tient la gîte, mais elle perd la marge de 3 cm entre 90° et 170° (2,35 cm)
  et la crête noyée en 4 tronçons (D4mc).
- **Recommandation : couler le lest dans le V** (ou le mouler à sa forme), et poser les batteries directement
  dessus. La version robuste, calculée avec 1 cm de G en plus, tient même avec des lingots.
- Les batteries sont comptées 8 kg ; deux LiFePO4 12 V 20 Ah du commerce pèsent plutôt 2,5 à 3 kg chacune. À peser.

<details><summary>Détail : coque nominale arrondie</summary>

<!-- auto:amenagement_nominal -->
Coque : `outputs\comparaison_concepts\optim\arrondi_C1.json`. Cotes z depuis l'origine du maillage ; quille extérieure au maître-bau z = 0.0 cm, fond intérieur du V z = 2.6 cm (paroi 23 mm). Masse 50.3 kg, KG 16.0 cm (sans la marge de calcul de 1 cm).

#### Ce que le calcul suppose

- **Lest** : 9.90 kg de plomb **coulé** au fond du V sur 0.42 L, CG à z = 4.9 cm.
- **Batteries** : 2 blocs en file dans l'axe, 8.0 kg au total, poses possibles 18.1 × 16.7 × 7.7 cm, 16.7 × 18.1 × 7.7 cm, 18.1 × 7.7 × 16.7 cm (long × large × haut), posées au plus bas au-dessus du lest ; CG à z = 10.9 cm.
- **Électronique** : boîtier 25 × 15 × 10 cm, CG à z = 12.6 cm.

#### 1. Contrôle fin (une section tous les 5 mm)

- **Lest coulé : tient.** Section de plomb 8.8 cm² sur 99 cm ; hauteur de remplissage 2.1 à 2.1 cm selon la section, largeur au dessus 8.6 cm au plus ; dessus à z = 6.8 cm. CG contrôlé finement 4.6 cm contre 4.9 cm dans le calcul.
- **Batteries : tiennent**, pose 18.1 × 16.7 × 7.7 cm, dessous à z = 7.1 cm (calcul : 7.1 cm), jeu mini à la paroi 1 mm, dessus à z = 14.8 cm sous un pont intérieur à z = 22.2 cm.

#### 2. Positions réalistes et effet sur G

Le plomb coulé suppose de couler le lest en place (ou de le mouler dans le V). Avec des lingots du commerce, le bloc rectangulaire reste plus haut dans le V ; les batteries, posées sur le lest, montent d'autant.

| Variante | Δz lest (cm) | Δz batteries (cm) | ΔKG (cm) |
|---|---:|---:|---:|
| plomb coulé, contrôle fin, batteries contre la paroi | -0.3 | +0.0 | **-0.06** |
| plomb coulé, batteries à 5 mm de la paroi | -0.3 | +0.6 | **+0.04** |
| lingots 40 × 6 × 3.6 cm, jeu 5 mm | +2.1 | +1.7 | **+0.68** |
| lingots 40 × 6 × 3.6 cm, jeu 5 mm, batteries sur berceau de 15 mm | +2.1 | +3.2 | **+0.92** |
| lingots 40 × 8 × 2.7 cm, jeu 5 mm | +2.0 | +1.2 | **+0.59** |
| lingots 40 × 8 × 2.7 cm, jeu 5 mm, batteries sur berceau de 15 mm | +2.0 | +2.7 | **+0.83** |
| lingots 60 × 5 × 2.9 cm, jeu 5 mm | +1.8 | +1.0 | **+0.51** |
| lingots 60 × 5 × 2.9 cm, jeu 5 mm, batteries sur berceau de 15 mm | +1.8 | +2.5 | **+0.75** |

Réévaluation complète avec la variante la plus défavorable (« lingots 40 × 6 × 3.6 cm, jeu 5 mm, batteries sur berceau de 15 mm », G relevé de 0.92 cm), contre la coque telle que calculée :

| Grandeur | Calcul | Variante | Seuil |
|---|---:|---:|---|
| GZ_min [90°,170°] (KG+1cm) | 3.12 | 2.35 | >= 3.00 |
| GZ_min ]0°,180°[ (KG+1cm) | 1.46 | 1.38 | >= 0.00 |
| GM0 (KG+1cm) | 17.58 | 16.67 | >= 3.00 |
| gîte sous 10 m/s | 10.58 | 10.81 | <= 12.00 |
| gîte sous 7 m/s | 4.44 | 4.81 | <= 5.00 |
| franc-bord | 8.20 | 8.20 | >= 8.00 |
| Score pénalisé | 209.9 | 79.6 | |
| Critères perdus | aucun | GZ_min [90°,170°] (KG+1cm) | |
| Cas dégradés en échec | D4m | D4m, D4mc | |

Batteries : le modèle compte 8.0 kg pour les deux ; deux LiFePO4 12 V 20 Ah du commerce pèsent plutôt 2,5 à 3 kg chacune. Des batteries plus légères, placées bas, remonteraient un peu G : à peser.
<!-- fin -->

</details>

<details><summary>Détail : version robuste arrondie</summary>

<!-- auto:amenagement_robuste -->
Coque : `outputs\comparaison_concepts\optim_prudent\arrondi_C1.json`. Cotes z depuis l'origine du maillage ; quille extérieure au maître-bau z = 0.0 cm, fond intérieur du V z = 2.5 cm (paroi 23 mm). Masse 50.8 kg, KG 15.2 cm (sans la marge de calcul de 1 cm).

#### Ce que le calcul suppose

- **Lest** : 10.00 kg de plomb **coulé** au fond du V sur 0.42 L, CG à z = 4.3 cm.
- **Batteries** : 2 blocs en file dans l'axe, 8.0 kg au total, poses possibles 18.1 × 16.7 × 7.7 cm, 16.7 × 18.1 × 7.7 cm, 18.1 × 7.7 × 16.7 cm (long × large × haut), posées au plus bas au-dessus du lest ; CG à z = 10.3 cm.
- **Électronique** : boîtier 25 × 15 × 10 cm, CG à z = 12.0 cm.

#### 1. Contrôle fin (une section tous les 5 mm)

- **Lest coulé : tient.** Section de plomb 8.9 cm² sur 99 cm ; hauteur de remplissage 2.0 à 2.1 cm selon la section, largeur au dessus 9.0 cm au plus ; dessus à z = 5.8 cm. CG contrôlé finement 4.1 cm contre 4.3 cm dans le calcul.
- **Batteries : tiennent**, pose 18.1 × 16.7 × 7.7 cm, dessous à z = 6.5 cm (calcul : 6.5 cm), jeu mini à la paroi 1 mm, dessus à z = 14.2 cm sous un pont intérieur à z = 21.5 cm.

#### 2. Positions réalistes et effet sur G

Le plomb coulé suppose de couler le lest en place (ou de le mouler dans le V). Avec des lingots du commerce, le bloc rectangulaire reste plus haut dans le V ; les batteries, posées sur le lest, montent d'autant.

| Variante | Δz lest (cm) | Δz batteries (cm) | ΔKG (cm) |
|---|---:|---:|---:|
| plomb coulé, contrôle fin, batteries contre la paroi | -0.1 | +0.0 | **-0.03** |
| plomb coulé, batteries à 5 mm de la paroi | -0.1 | +0.6 | **+0.07** |
| lingots 40 × 6 × 3.7 cm, jeu 5 mm | +2.3 | +1.9 | **+0.75** |
| lingots 40 × 6 × 3.7 cm, jeu 5 mm, batteries sur berceau de 15 mm | +2.3 | +3.4 | **+0.99** |
| lingots 40 × 8 × 2.8 cm, jeu 5 mm | +2.2 | +1.4 | **+0.66** |
| lingots 40 × 8 × 2.8 cm, jeu 5 mm, batteries sur berceau de 15 mm | +2.2 | +2.9 | **+0.90** |
| lingots 60 × 5 × 2.9 cm, jeu 5 mm | +2.0 | +1.2 | **+0.59** |
| lingots 60 × 5 × 2.9 cm, jeu 5 mm, batteries sur berceau de 15 mm | +2.0 | +2.7 | **+0.82** |

Réévaluation complète avec la variante la plus défavorable (« lingots 40 × 6 × 3.7 cm, jeu 5 mm, batteries sur berceau de 15 mm », G relevé de 0.99 cm), contre la coque telle que calculée :

| Grandeur | Calcul | Variante | Seuil |
|---|---:|---:|---|
| GZ_min [90°,170°] (KG+1cm) | 3.52 | 3.35 | >= 3.00 |
| GZ_min ]0°,180°[ (KG+1cm) | 1.72 | 1.63 | >= 0.00 |
| GM0 (KG+1cm) | 21.10 | 20.11 | >= 3.00 |
| gîte sous 10 m/s | 6.86 | 7.26 | <= 12.00 |
| gîte sous 7 m/s | 3.07 | 3.24 | <= 5.00 |
| franc-bord | 8.50 | 8.50 | >= 8.00 |
| Score pénalisé | 140.2 | 140.1 | |
| Critères perdus | aucun | aucun | |
| Cas dégradés en échec | D4m | D4m | |

Batteries : le modèle compte 8.0 kg pour les deux ; deux LiFePO4 12 V 20 Ah du commerce pèsent plutôt 2,5 à 3 kg chacune. Des batteries plus légères, placées bas, remonteraient un peu G : à peser.
<!-- fin -->

</details>

## Consignes de construction

> **Travail local non intégré.** L'optimum, la version robuste et les cotes arrondies ne tiennent pas compte du travail local en cours sur le pont trapèze et le
> logement du lest, postérieur au commit `5e6757e` de `pont-trapeze`. Ce travail peut déplacer G, et toutes les
> prédictions de cette page dépendent de G : repasser la coque retenue dans le modèle à jour avant de construire.

- **Crête en 8 tronçons étanches** (environ 27 cm de long en grandeur réelle, 9 cm sur la maquette). C'est le
  découpage qui garde une marge nette (+1,4 cm de GZ sur C1, masse des 7 cloisons comprise, soit environ 0,8 kg) quand 25 % d'un
  tronçon est plein d'eau ; voir [5. Optimisation](05-resultats-optimisation.md#eau-dans-la-crête--d4m-d4mc-et-nombre-de-tronçons).
- **Lest coulé dans le V**, batteries posées dessus avec 5 mm de jeu à la paroi (voir plus haut).
- **Aucune ouverture** dans la crête ni dans la coque : le redressement ne dépend que de la forme.
- **Longueur hors-tout.** La règle de classe compte tout ce qui dépasse. Les tuyères sont comptées dans le calcul
  de la LOA ; elles sont sous la coque, à 88 % de la longueur, et ne dépassent pas le tableau. Une réserve de
  3 cm est prise pour ce qui dépasse encore (antennes, fixations) :

<!-- auto:loa -->
- C1 arrondi (maquette) : LOA 2.379 m pour 2.40 m autorisés (marge 2.1 cm).
- C1 : LOA 2.380 m pour 2.40 m autorisés (marge 2.0 cm).
- C1-bas : LOA 2.380 m pour 2.40 m autorisés (marge 2.0 cm).
- C1-bas 1,1 m (option) : LOA 2.378 m pour 2.40 m autorisés (marge 2.2 cm).
<!-- fin -->

## Cotes, grandeur nature et à l'échelle 1:3

C1 arrondi (la coque de la maquette), l'optimum C1 dont il est tiré, C1-bas, plus **C1-bas à plateaux de 1,1 m
en option**.

> **Option C1-bas à plateaux de 1,1 m : la tenue structurelle des plateaux n'est pas modélisée** (chocs de
> vagues sur les plateaux en porte-à-faux, flexion, renfort nécessaire). À ne construire qu'avec un essai de
> tenue des plateaux. Elle tient aussi moins bien la crête noyée : même en 8 tronçons, le pire tronçon ne
> garde que +0,7 cm de GZ, sous le seuil d'alerte de 1 cm.

À l'échelle 1:3 (similitude de Froude) : longueurs divisées par 3, surfaces par 9, masses par 27 ; angles et
fractions (`DEADRISE`, `FLARE`, `X_MAITRE`…) inchangés. La maquette doit respecter **la masse et la hauteur de
G** à l'échelle, sinon elle ne dit rien sur le redressement.

<!-- auto:cotes_maquette -->
| Cote | C1 arrondi (maquette) 1:1 | C1 arrondi (maquette) 1:3 | C1 1:1 | C1 1:3 | C1-bas 1:1 | C1-bas 1:3 | C1-bas 1,1 m (option) 1:1 | C1-bas 1,1 m (option) 1:3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| L_COQUE | 2.349 | 0.7830 | 2.350 | 0.7833 | 2.350 | 0.7833 | 2.348 | 0.7828 |
| B_MAX | 0.462 | 0.1540 | 0.462 | 0.1540 | 0.468 | 0.1561 | 0.467 | 0.1555 |
| CREUX | 0.215 | 0.0717 | 0.215 | 0.0717 | 0.206 | 0.0687 | 0.209 | 0.0697 |
| DEADRISE | 26.000 | 26.0000 | 26.461 | 26.4606 | 22.741 | 22.7412 | 25.424 | 25.4236 |
| FLARE | -10.000 | -10.0000 | -9.641 | -9.6409 | -9.976 | -9.9760 | -9.915 | -9.9149 |
| F_BOUCHAIN | 0.230 | 0.2300 | 0.226 | 0.2260 | 0.501 | 0.5006 | 0.084 | 0.0843 |
| W_BOUCHAIN | 2.030 | 2.0300 | 2.028 | 2.0279 | 2.780 | 2.7796 | 2.159 | 2.1588 |
| X_MAITRE | 0.636 | 0.6360 | 0.636 | 0.6360 | 0.642 | 0.6419 | 0.450 | 0.4501 |
| REMPL_AV | 0.420 | 0.4200 | 0.421 | 0.4209 | 0.623 | 0.6233 | 0.539 | 0.5389 |
| REMPL_AR | 0.890 | 0.8900 | 0.885 | 0.8854 | 0.878 | 0.8780 | 0.494 | 0.4943 |
| B_ETRAVE | 0.022 | 0.0216 | 0.021 | 0.0212 | 0.030 | 0.0304 | 0.165 | 0.1646 |
| B_TABLEAU | 0.374 | 0.3745 | 0.375 | 0.3748 | 0.441 | 0.4407 | 0.693 | 0.6931 |
| ROCKER_AV | 0.134 | 0.0447 | 0.134 | 0.0447 | 0.126 | 0.0419 | 0.038 | 0.0125 |
| ROCKER_AR | 0.067 | 0.0223 | 0.067 | 0.0223 | 0.052 | 0.0175 | 0.099 | 0.0332 |
| HAUTEUR_BOMBE | 0.030 | 0.0100 | 0.030 | 0.0100 | 0.030 | 0.0100 | 0.030 | 0.0100 |
| CRETE_LARGEUR | 0.220 | 0.0733 | 0.214 | 0.0713 | 0.220 | 0.0734 | 0.251 | 0.0837 |
| CRETE_HAUTEUR | 0.230 | 0.0767 | 0.233 | 0.0777 | 0.220 | 0.0733 | 0.220 | 0.0733 |
| CRETE_LONGUEUR | 2.200 | 0.7333 | 2.200 | 0.7332 | 2.199 | 0.7332 | 2.200 | 0.7333 |
| CRETE_X | 0.536 | 0.5364 | 0.537 | 0.5371 | 0.593 | 0.5930 | 0.650 | 0.6500 |
| CRETE_RELEVE | 0.000 | 0.0000 | 0.000 | 0.0000 | 0.024 | 0.0079 | 0.082 | 0.0274 |
| PLATEAUX_LARGEUR | 0.890 | 0.2967 | 0.896 | 0.2987 | 0.896 | 0.2986 | 1.063 | 0.3544 |
| AILERON_AIRE | 0.020 | 0.0022 | 0.020 | 0.0022 | 0.020 | 0.0022 | 0.020 | 0.0022 |
| AILERON_PROF | 0.053 | 0.0177 | 0.053 | 0.0177 | 0.126 | 0.0419 | 0.149 | 0.0496 |
| Tirant d'eau coque (m) | 0.133 | 0.0443 | 0.134 | 0.0447 | 0.125 | 0.0417 | 0.129 | 0.0429 |
| Tirant d'eau maxi, aileron compris (m) | 0.186 | 0.0620 | 0.187 | 0.0624 | 0.251 | 0.0836 | 0.278 | 0.0925 |
| Largeur hors-tout (m) | 0.890 | 0.2967 | 0.896 | 0.2987 | 0.896 | 0.2986 | 1.063 | 0.3544 |
| LOA (m) | 2.379 | 0.7930 | 2.380 | 0.7933 | 2.380 | 0.7933 | 2.378 | 0.7928 |
| Masse totale (kg) | 50.283 | 1.8623 | 50.272 | 1.8619 | 49.961 | 1.8504 | 54.414 | 2.0153 |
| Lest (kg) | 9.900 | 0.3667 | 9.920 | 0.3674 | 9.822 | 0.3638 | 10.000 | 0.3704 |
| KG (m) | 0.160 | 0.0532 | 0.160 | 0.0533 | 0.153 | 0.0511 | 0.167 | 0.0558 |
| LCG (m) | 1.394 | 0.4646 | 1.395 | 0.4649 | 1.411 | 0.4704 | 1.201 | 0.4004 |
<!-- fin -->

Masses détaillées de la coque de la maquette (C1 arrondi) :

<!-- auto:cotes -->
| Cote | Grandeur nature | Maquette 1:3 |
|---|---:|---:|
| `L_COQUE` | 2.349 | 0.783 m |
| `B_MAX` | 0.462 | 0.154 m |
| `CREUX` | 0.215 | 0.072 m |
| `DEADRISE` | 26.000 | 26.000 (sans échelle) |
| `FLARE` | -10.000 | -10.000 (sans échelle) |
| `F_BOUCHAIN` | 0.230 | 0.230 (sans échelle) |
| `W_BOUCHAIN` | 2.030 | 2.030 (sans échelle) |
| `X_MAITRE` | 0.636 | 0.636 (sans échelle) |
| `REMPL_AV` | 0.420 | 0.420 (sans échelle) |
| `REMPL_AR` | 0.890 | 0.890 (sans échelle) |
| `B_ETRAVE` | 0.022 | 0.022 (sans échelle) |
| `B_TABLEAU` | 0.374 | 0.374 (sans échelle) |
| `ROCKER_AV` | 0.134 | 0.045 m |
| `ROCKER_AR` | 0.067 | 0.022 m |
| `HAUTEUR_BOMBE` | 0.030 | 0.010 m |
| `CRETE_LARGEUR` | 0.220 | 0.073 m |
| `CRETE_HAUTEUR` | 0.230 | 0.077 m |
| `CRETE_LONGUEUR` | 2.200 | 0.733 m |
| `CRETE_X` | 0.536 | 0.536 (sans échelle) |
| `CRETE_RELEVE` | 0.000 | 0.000 m |
| `PLATEAUX_LARGEUR` | 0.890 | 0.297 m |
| `AILERON_AIRE` | 0.020 | 0.007 m |
| `AILERON_PROF` | 0.053 | 0.018 m |
| Longueur hors-tout (réserve antennes comprise) | 2.379 m | 0.7930 m |
| Largeur hors-tout | 0.890 m | 0.2967 m |
| Tirant d'eau | 0.133 m | 0.0443 m |
| Franc-bord | 0.082 m | 0.0273 m |
| Masse totale | 50.283 kg | 1.8623 kg |
| KG (hauteur de G au-dessus de la quille) | 0.160 m | 0.0532 m |
| LCG (G depuis l'étrave) | 1.394 m | 0.4646 m |
| Écart des tuyères | 0.300 m | 0.1000 m |

| Masse | kg (réel) | g (1:3) | x (m, réel) | z (m, réel) |
|---|---:|---:|---:|---:|
| structure coque | 12.82 | 475 | 1.306 | 0.155 |
| batteries | 8.00 | 296 | 1.494 | 0.109 |
| electronique | 2.00 | 74 | 1.168 | 0.126 |
| divers | 1.50 | 56 | 1.494 | 0.075 |
| tuyère tribord | 1.00 | 37 | 2.067 | -0.060 |
| tuyère bâbord | 1.00 | 37 | 2.067 | -0.060 |
| aileron | 0.12 | 4 | 1.292 | -0.024 |
| crête peau | 3.07 | 114 | 1.248 | 0.353 |
| crête mousse | 4.34 | 161 | 1.248 | 0.353 |
| plateau tribord | 1.60 | 59 | 1.304 | 0.249 |
| plateau bâbord | 1.60 | 59 | 1.304 | 0.249 |
| panneaux crête | 0.67 | 25 | 1.249 | 0.480 |
| panneaux plateau tribord | 1.33 | 49 | 1.304 | 0.263 |
| panneaux plateau bâbord | 1.33 | 49 | 1.304 | 0.263 |
| lest interne | 9.90 | 367 | 1.494 | 0.049 |
<!-- fin -->

![Vue 3D de la coque](img/vue_3d.png)

## Ce que la maquette doit tester, dans l'ordre

1. **La masse et la position de G** de la maquette, avant tout essai (pesée, essai d'inclinaison). Tous les
   verdicts dépendent de G : un écart d'1 cm réel (3 mm sur la maquette) pèse plus que toutes les incertitudes
   de forme. Corriger les prédictions avec : GZ corrigé = GZ prédit − (KG mesuré − KG prédit) × sin(gîte).
2. **Le redressement depuis 180° avec chaque crête**, en eau calme : se redresse ou non, équilibres où elle
   reste, temps de redressement. Filmer la phase près de 180°, où le GZ est faible.
3. **Les cas de panne testables** pour chaque crête : D4mc (un tronçon à 25 % d'eau), D5 (masse sur le pont),
   D7 (lest décalé de 1 cm), D8 (un plateau démonté). Mesurer la gîte d'équilibre de D7 et D8.
4. **Si possible, la courbe GZ** à quelques gîtes imposées (moment de redressement / poids), à comparer aux
   courbes prédites.
5. Puis, en vagues : hors du modèle, c'est ce que la maquette apporte de nouveau.

## Incertitudes restantes

- **Traînée des tuyères et supports** : environ un tiers de la traînée, coefficient estimé. Il compte pour
  départager C1 et C1-bas, pas pour le redressement.
- **Densité de la mousse et peau de crête, masse des plateaux et des cloisons** : à peser sur une éprouvette de
  la construction réelle.
- **Eau embarquée** : modèle quasi statique. D4m et D4mc sont des tests extrêmes.
- **Structure des plateaux** : non modélisée, en particulier pour l'option à 1,1 m.
- **Vagues et dynamique** : rien de ce qui précède n'en tient compte.
