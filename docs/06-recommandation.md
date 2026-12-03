# 6. Recommandation pour la maquette 1:3

[Sommaire](README.md) · Précédent : [5. Optimisation](05-resultats-optimisation.md) · Suivant : [7. Hypothèses et limites](07-hypotheses-et-limites.md)

<!-- auto:entete2 -->
> **Phase 1** : calculé le 2026-12-02 15:45, commit `6dea92e`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
>
> **Phase 2 (fin)** : calculé le 2026-12-03 00:16, commit `7c200d0`.
<!-- fin -->

## Le concept : une coque à crête, C1 ou C1-bas

Les quatre concepts à crête (C1, C1-bas, C1-court, C5) sont GO et tiennent tous les cas dégradés
éliminatoires ; les concepts à ailes (R0, C3, C4) et le dos de baleine (C2) ne le sont pas à 0,90 m de largeur
hors-tout. C1 et C1-bas sont en tête, à 4,6 points l'un de l'autre (213,1 et 208,5).

**C1 et C1-bas sont deux variantes d'un même concept** : même modèle (coque, crête en mousse sans ouverture,
deux plateaux solaires, aileron), même crête optimale d'environ 22 × 22 cm. Ils diffèrent par la **forme de la
coque** (fond, tableau, bouchain, évasement) et la profondeur d'aileron.

<!-- texte:choix -->
**Résultat du calcul : C1 devant.** Après 8 départs chacun, C1 obtient 213,1 points de score pénalisé et C1-bas
208,5, soit 2,2 % d'écart. Leur score brut est le même (248 contre 247) : l'écart vient entièrement de la
tenue au vent (pénalité de 34 points contre 38). C1-bas a convergé ; C1 progressait encore un peu, ce qui ne
pourrait que creuser l'écart. Ce classement dépend du modèle de vent (voir ci-dessous) : **C1 est le choix par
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
**C1, optimum de phase 2**.
<!-- fin -->

<!-- texte:coque_maquette -->
**Pourquoi C1 :** c'est la coque qui gagne après les 5 départs supplémentaires, avec un écart pénalisé de 2,2 %,
au-dessus du seuil de 2 % fixé pour départager. La règle « à moins de 2 %, prendre la plus simple à fabriquer »
ne s'applique donc pas. Elle n'aurait d'ailleurs rien tranché : le nouvel optimum de C1 a autant de tumblehome
que C1-bas (`FLARE` -9,9° contre -10,0°, tous deux en butée). Côté fabrication, C1 a un fond plus en V, un
aileron moins profond (5 cm contre 13) et un tirant d'eau plus faible (0,19 m contre 0,25 m). Comme la maquette
valide le redressement et non la coque, ses résultats valent pour les deux variantes, à quelques millimètres de
GZ près.

Crêtes interchangeables (fixation démontable, même plan de pont), toutes en **8 tronçons étanches** :

1. une crête **basse de 16 cm**, nettement sous la limite de redressement prédite (18,9 cm avec le KG prévu,
   jamais moins de 18,1 cm pour une erreur de KG de ±2 cm) : la maquette ne doit PAS se redresser ;
2. la crête de **22 cm**, celle de l'optimum : elle doit se redresser ;
3. une crête **haute de 28 cm** : elle doit se redresser, avec une courbe GZ différente ;
4. en option, une crête de **17,5 cm**, juste sous la limite prédite de 18,9 cm (environ 5 mm sur la maquette) : son résultat
   dépend surtout de l'erreur sur G, elle ne sert qu'à affiner la limite une fois G mesuré.

La hauteur de crête limite dépend du G réel de la maquette : le tableau « La limite dépend du G réel » ci-dessous
la donne pour une erreur de KG de −2 à +2 cm (grandeur réelle). Si la maquette se comporte comme prévu avec les
crêtes de 16, 22 et 28 cm, le modèle de redressement est validé de part et d'autre de sa limite. Les lest, batteries et masses restent les mêmes d'une crête à l'autre.

### Prédictions Testa à comparer aux mesures

<!-- auto:maquette -->
Coque : optimum de phase 2 de C1 (optim), lest et aménagement inchangés ; seule la hauteur de crête change (crêtes interchangeables). Crête en 8 tronçons étanches, masse des 7 cloisons comptée (0.73 kg en grandeur réelle pour la crête de 22 cm).

**Prédictions nominales** : KG tel que construit, sans la marge de 1 cm des optimisations. La maquette doit mesurer son KG réel (essai d'inclinaison ou bascule) et corriger la prédiction : GZ corrigé = GZ prédit − (KG mesuré − KG prédit) × sin(gîte).

Masses données pour l'eau de mer (1025 kg/m³). En eau douce, toutes les masses sont à multiplier par 0.976 (ligne « eau douce ») : les GZ prédits restent alors valables.

Échelle 1:3 : longueurs et GZ / 3, masses / 27, moments / 81. L'hydrostatique (redressement, équilibres) se transpose exactement ; seuls les effets dynamiques (vagues, roulis) ne se transposent pas.

#### Limite de redressement prédite

Avec le KG prédit, hauteur de crête minimale qui se redresse encore : **18.9 cm** (maquette 6.3 cm).

##### La limite dépend du G réel

Un G plus haut que prévu relève la crête limite. Mesurer le KG de la maquette (avec la crête montée) et lire la limite dans ce tableau ; une crête nettement sous la limite ne doit pas se redresser, une crête nettement au-dessus doit se redresser. Écart de KG mesuré moins prédit, grandeur nature et maquette :

| Erreur de KG 1:1 (cm) | Erreur de KG maquette (mm) | Crête limite 1:1 (cm) | Crête limite maquette (cm) | 16 cm | 17,5 cm |
|---:|---:|---:|---:|---|---|
| -2.0 | -6.7 | 18.1 | 6.05 | **ne se redresse pas** | **ne se redresse pas** |
| -1.5 | -5.0 | 18.3 | 6.10 | **ne se redresse pas** | **ne se redresse pas** |
| -1.0 | -3.3 | 18.6 | 6.19 | **ne se redresse pas** | **ne se redresse pas** |
| -0.5 | -1.7 | 18.7 | 6.25 | **ne se redresse pas** | **ne se redresse pas** |
| +0.0 | +0.0 | 18.9 | 6.30 | **ne se redresse pas** | **ne se redresse pas** |
| +0.5 | +1.7 | 19.1 | 6.36 | **ne se redresse pas** | **ne se redresse pas** |
| +1.0 | +3.3 | 19.3 | 6.42 | **ne se redresse pas** | **ne se redresse pas** |
| +1.5 | +5.0 | 19.4 | 6.48 | **ne se redresse pas** | **ne se redresse pas** |
| +2.0 | +6.7 | 19.6 | 6.53 | **ne se redresse pas** | **ne se redresse pas** |

La crête basse de **16 cm** (maquette 5.3 cm) est la crête de validation : elle reste sous la limite tant que le G réel n'est pas plus bas que prévu de plus de 2 cm (en grandeur réelle). La crête de 17,5 cm est une **option** : trop près de la limite (environ -4.6 mm sur la maquette), son résultat dépend surtout de l'erreur sur G.

Balayage de la hauteur de crête avec le KG prédit :

| Crête 1:1 (cm) | Crête 1:3 (cm) | Se redresse | GZ min ]0°,180°[ 1:3 (mm) |
|---:|---:|---|---:|
| 6 | 2.0 | non | -23.7 |
| 7 | 2.3 | non | -22.3 |
| 8 | 2.7 | non | -20.8 |
| 9 | 3.0 | non | -20.2 |
| 10 | 3.3 | non | -19.2 |
| 11 | 3.7 | non | -17.5 |
| 12 | 4.0 | non | -15.0 |
| 13 | 4.3 | non | -13.4 |
| 14 | 4.7 | non | -11.4 |
| 15 | 5.0 | non | -9.0 |
| 16 | 5.3 | non | -6.4 |
| 17 | 5.7 | non | -4.2 |
| 18 | 6.0 | non | -2.0 |
| 19 | 6.3 | oui | +0.3 |
| 20 | 6.7 | oui | +2.8 |
| 21 | 7.0 | oui | +5.1 |
| 22 | 7.3 | oui | +5.0 |
| 23 | 7.7 | oui | +5.0 |
| 24 | 8.0 | oui | +4.9 |
| 25 | 8.3 | oui | +4.8 |
| 26 | 8.7 | oui | +4.8 |
| 27 | 9.0 | oui | +4.7 |
| 28 | 9.3 | oui | +4.6 |
| 29 | 9.7 | oui | +4.5 |
| 30 | 10.0 | oui | +4.5 |

#### Prédictions par crête

| Grandeur | crête 16.0 cm (1:3 : 5.3 cm) | crête 17.5 cm (1:3 : 5.8 cm) | crête 22.0 cm (1:3 : 7.3 cm) | crête 28.0 cm (1:3 : 9.3 cm) |
|---|---:|---:|---:|---:|
| Masse maquette (g) | 1818 | 1834 | 1882 | 1946 |
| Masse maquette en eau douce (g) | 1774 | 1789 | 1836 | 1899 |
| dont lest (g) | 370 | 370 | 370 | 370 |
| KG maquette (mm) | 50.1 | 51.0 | 53.7 | 57.7 |
| Tirant d'eau coque (mm) | 44.5 | 44.7 | 45.2 | 45.8 |
| GM0 (mm) | 65.3 | 64.2 | 60.7 | 55.6 |
| GZ max (mm) à (°) | 36.2 à 40 | 35.5 à 40 | 33.2 à 40 | 35.1 à 135 |
| AVS (°) | 154 | 158 | 180 | 180 |
| GZ min ]0°,180°[ (mm) | -6.4 | -3.1 | +5.0 | +4.6 |
| **Se redresse (intact)** | **non** (équilibres stables +0°, +180°) | **non** (équilibres stables -172°, +0°, +172°) | **oui** | **oui** |
| D4mc Crête cloisonnée en 8 : 25 % d'eau dans un tronçon | ÉCHEC, GZ min -7.7 mm, gîte d'équilibre +0°, +180° | ÉCHEC, GZ min -4.3 mm, gîte d'équilibre -173°, +0°, +173° | OK, GZ min +5.2 mm | OK, GZ min +4.1 mm |
| D5 +5 % de masse sur le pont | ÉCHEC, GZ min -7.4 mm, gîte d'équilibre +0°, +180° | ÉCHEC, GZ min -3.8 mm, gîte d'équilibre -174°, +0°, +174° | OK, GZ min +5.7 mm | OK, GZ min +7.1 mm |
| D7 Lest décalé de 3 cm | ÉCHEC, GZ min -8.4 mm, gîte d'équilibre +2°, +174° | ÉCHEC, GZ min -5.0 mm, gîte d'équilibre -175°, +2°, +170° | OK, GZ min +4.0 mm, gîte d'équilibre +2° | OK, GZ min +5.5 mm, gîte d'équilibre +2° |
| D8 Un plateau arraché | OK, GZ min -1.2 mm, gîte d'équilibre -5° | OK, GZ min -0.7 mm, gîte d'équilibre -5° | OK, GZ min +0.5 mm, gîte d'équilibre -6° | OK, GZ min +2.0 mm, gîte d'équilibre -6° |
| D4mc : eau à mettre dans le tronçon (g, 1:3) | 82 (crête 2/8) | 90 (crête 2/8) | 113 (crête 7/8) | 144 (crête 5/8) |
| D5 : masse à poser sur le pont (g, 1:3) | 91 | 92 | 94 | 97 |

Cas testables en piscine :

- **D4mc** : 25 % du volume d'un seul tronçon rempli d'eau (le pire, indiqué ; sur la maquette, remplir réellement ce tronçon ou y fixer la même masse d'eau en sac souple, qui doit pouvoir se déplacer dans le tronçon).
- **D5** : 5 % de la masse posé sur le pont (centre des panneaux).
- **D7** : lest décalé latéralement de 3 cm grandeur réelle, soit 1.0 cm sur la maquette : mesurer la gîte d'équilibre.
- Pour un cas dissymétrique (D7, D8), « OK » signifie un seul équilibre stable, à moins de 20° ; le GZ min est celui du côté le plus faible et peut être négatif sans chavirage durable (le bateau revient par l'autre bord).
- **D8** : plateau tribord démonté (avec ses panneaux) : mesurer la gîte d'équilibre et le redressement.

À mesurer sur la maquette, pour chaque crête et chaque cas : se redresse ou non depuis le chavirage complet (180°), gîte(s) d'équilibre, et si possible la courbe GZ (moment de redressement mesuré à gîte imposée / poids). Courbes prédites : img/maquette_C1_gz_intact_cretes.png, img/maquette_C1_gz_crete_*mm.png ; valeurs : donnees/optim/maquette_C1/gz_maquette.csv (GZ en mm à l'échelle 1:3).


![gz_crete_160mm](img/maquette_C1_gz_crete_160mm.png)

![gz_crete_175mm](img/maquette_C1_gz_crete_175mm.png)

![gz_crete_220mm](img/maquette_C1_gz_crete_220mm.png)

![gz_crete_280mm](img/maquette_C1_gz_crete_280mm.png)

![gz_intact_cretes](img/maquette_C1_gz_intact_cretes.png)
<!-- fin -->

**En eau douce (piscine)**, toutes les masses de la maquette sont à multiplier par 1000/1025 = 0,976 pour garder
le même enfoncement : les GZ prédits restent alors valables tels quels.

## Consignes de construction

> **Travail local non intégré.** L'optimum ne tient pas compte du travail local en cours sur le pont trapèze et le
> logement du lest, postérieur au commit `5e6757e` de `pont-trapeze`. Ce travail peut déplacer G, et toutes les
> prédictions de cette page dépendent de G : repasser la coque retenue dans le modèle à jour avant de construire.

- **Crête en 8 tronçons étanches** (environ 27 cm de long en grandeur réelle, 9 cm sur la maquette). C'est le
  découpage qui garde une marge nette (+1,4 cm de GZ sur C1, masse des 7 cloisons comprise, soit environ 0,8 kg) quand 25 % d'un
  tronçon est plein d'eau ; voir [5. Optimisation](05-resultats-optimisation.md#eau-dans-la-crête--d4m-d4mc-et-nombre-de-tronçons).
- **Aucune ouverture** dans la crête ni dans la coque : le redressement ne dépend que de la forme.
- **Longueur hors-tout.** La règle de classe compte tout ce qui dépasse. Les tuyères sont comptées dans le calcul
  de la LOA ; elles sont sous la coque, à 88 % de la longueur, et ne dépassent pas le tableau. Une réserve de
  3 cm est prise pour ce qui dépasse encore (antennes, fixations) :

<!-- auto:loa -->
- C1 : LOA 2.380 m pour 2.40 m autorisés (marge 2.0 cm).
- C1-bas : LOA 2.380 m pour 2.40 m autorisés (marge 2.0 cm).
- C1-bas 1,1 m (option) : LOA 2.378 m pour 2.40 m autorisés (marge 2.2 cm).
<!-- fin -->

## Cotes, grandeur nature et à l'échelle 1:3

C1 et C1-bas, plus **C1-bas à plateaux de 1,1 m en option**.

> **Option C1-bas à plateaux de 1,1 m : la tenue structurelle des plateaux n'est pas modélisée** (chocs de
> vagues sur les plateaux en porte-à-faux, flexion, renfort nécessaire). À ne construire qu'avec un essai de
> tenue des plateaux. Elle tient aussi moins bien la crête noyée : même en 8 tronçons, le pire tronçon ne
> garde que +0,7 cm de GZ, sous le seuil d'alerte de 1 cm.

À l'échelle 1:3 (similitude de Froude) : longueurs divisées par 3, surfaces par 9, masses par 27 ; angles et
fractions (`DEADRISE`, `FLARE`, `X_MAITRE`…) inchangés. La maquette doit respecter **la masse et la hauteur de
G** à l'échelle, sinon elle ne dit rien sur le redressement.

<!-- auto:cotes_maquette -->
| Cote | C1 1:1 | C1 1:3 | C1-bas 1:1 | C1-bas 1:3 | C1-bas 1,1 m (option) 1:1 | C1-bas 1,1 m (option) 1:3 |
|---|---:|---:|---:|---:|---:|---:|
| L_COQUE | 2.350 | 0.7833 | 2.350 | 0.7833 | 2.348 | 0.7828 |
| B_MAX | 0.459 | 0.1529 | 0.468 | 0.1561 | 0.467 | 0.1555 |
| CREUX | 0.216 | 0.0720 | 0.206 | 0.0687 | 0.209 | 0.0697 |
| DEADRISE | 26.663 | 26.6626 | 22.741 | 22.7412 | 25.424 | 25.4236 |
| FLARE | -9.896 | -9.8958 | -9.976 | -9.9760 | -9.915 | -9.9149 |
| F_BOUCHAIN | 0.167 | 0.1668 | 0.501 | 0.5006 | 0.084 | 0.0843 |
| W_BOUCHAIN | 1.402 | 1.4019 | 2.780 | 2.7796 | 2.159 | 2.1588 |
| X_MAITRE | 0.593 | 0.5934 | 0.642 | 0.6419 | 0.450 | 0.4501 |
| REMPL_AV | 0.416 | 0.4160 | 0.623 | 0.6233 | 0.539 | 0.5389 |
| REMPL_AR | 0.836 | 0.8361 | 0.878 | 0.8780 | 0.494 | 0.4943 |
| B_ETRAVE | 0.050 | 0.0497 | 0.030 | 0.0304 | 0.165 | 0.1646 |
| B_TABLEAU | 0.405 | 0.4053 | 0.441 | 0.4407 | 0.693 | 0.6931 |
| ROCKER_AV | 0.135 | 0.0450 | 0.126 | 0.0419 | 0.038 | 0.0125 |
| ROCKER_AR | 0.079 | 0.0263 | 0.052 | 0.0175 | 0.099 | 0.0332 |
| HAUTEUR_BOMBE | 0.030 | 0.0100 | 0.030 | 0.0100 | 0.030 | 0.0100 |
| CRETE_LARGEUR | 0.214 | 0.0712 | 0.220 | 0.0734 | 0.251 | 0.0837 |
| CRETE_HAUTEUR | 0.234 | 0.0779 | 0.220 | 0.0733 | 0.220 | 0.0733 |
| CRETE_LONGUEUR | 2.199 | 0.7330 | 2.199 | 0.7332 | 2.200 | 0.7333 |
| CRETE_X | 0.648 | 0.6483 | 0.593 | 0.5930 | 0.650 | 0.6500 |
| CRETE_RELEVE | 0.000 | 0.0000 | 0.024 | 0.0079 | 0.082 | 0.0274 |
| PLATEAUX_LARGEUR | 0.896 | 0.2987 | 0.896 | 0.2986 | 1.063 | 0.3544 |
| AILERON_AIRE | 0.020 | 0.0022 | 0.020 | 0.0022 | 0.020 | 0.0022 |
| AILERON_PROF | 0.050 | 0.0167 | 0.126 | 0.0419 | 0.149 | 0.0496 |
| Tirant d'eau coque (m) | 0.135 | 0.0450 | 0.125 | 0.0417 | 0.129 | 0.0429 |
| Tirant d'eau maxi, aileron compris (m) | 0.185 | 0.0617 | 0.251 | 0.0836 | 0.278 | 0.0925 |
| Largeur hors-tout (m) | 0.896 | 0.2987 | 0.896 | 0.2986 | 1.063 | 0.3544 |
| LOA (m) | 2.380 | 0.7933 | 2.380 | 0.7933 | 2.378 | 0.7928 |
| Masse totale (kg) | 50.436 | 1.8680 | 49.961 | 1.8504 | 54.414 | 2.0153 |
| Lest (kg) | 10.000 | 0.3704 | 9.822 | 0.3638 | 10.000 | 0.3704 |
| KG (m) | 0.161 | 0.0536 | 0.153 | 0.0511 | 0.167 | 0.0558 |
| LCG (m) | 1.347 | 0.4488 | 1.411 | 0.4704 | 1.201 | 0.4004 |
<!-- fin -->

Masses détaillées de la coque de la maquette :

<!-- auto:cotes -->
| Cote | Grandeur nature | Maquette 1:3 |
|---|---:|---:|
| `L_COQUE` | 2.350 | 0.783 m |
| `B_MAX` | 0.459 | 0.153 m |
| `CREUX` | 0.216 | 0.072 m |
| `DEADRISE` | 26.663 | 26.663 (sans échelle) |
| `FLARE` | -9.896 | -9.896 (sans échelle) |
| `F_BOUCHAIN` | 0.167 | 0.167 (sans échelle) |
| `W_BOUCHAIN` | 1.402 | 1.402 (sans échelle) |
| `X_MAITRE` | 0.593 | 0.593 (sans échelle) |
| `REMPL_AV` | 0.416 | 0.416 (sans échelle) |
| `REMPL_AR` | 0.836 | 0.836 (sans échelle) |
| `B_ETRAVE` | 0.050 | 0.050 (sans échelle) |
| `B_TABLEAU` | 0.405 | 0.405 (sans échelle) |
| `ROCKER_AV` | 0.135 | 0.045 m |
| `ROCKER_AR` | 0.079 | 0.026 m |
| `HAUTEUR_BOMBE` | 0.030 | 0.010 m |
| `CRETE_LARGEUR` | 0.214 | 0.071 m |
| `CRETE_HAUTEUR` | 0.234 | 0.078 m |
| `CRETE_LONGUEUR` | 2.199 | 0.733 m |
| `CRETE_X` | 0.648 | 0.648 (sans échelle) |
| `CRETE_RELEVE` | 0.000 | 0.000 m |
| `PLATEAUX_LARGEUR` | 0.896 | 0.299 m |
| `AILERON_AIRE` | 0.020 | 0.007 m |
| `AILERON_PROF` | 0.050 | 0.017 m |
| Longueur hors-tout (réserve antennes comprise) | 2.380 m | 0.7933 m |
| Largeur hors-tout | 0.896 m | 0.2987 m |
| Tirant d'eau | 0.135 m | 0.0450 m |
| Franc-bord | 0.081 m | 0.0270 m |
| Masse totale | 50.436 kg | 1.8680 kg |
| KG (hauteur de G au-dessus de la quille) | 0.161 m | 0.0536 m |
| LCG (G depuis l'étrave) | 1.347 m | 0.4488 m |
| Écart des tuyères | 0.300 m | 0.1000 m |

| Masse | kg (réel) | g (1:3) | x (m, réel) | z (m, réel) |
|---|---:|---:|---:|---:|
| structure coque | 12.87 | 477 | 1.285 | 0.157 |
| batteries | 8.00 | 296 | 1.394 | 0.109 |
| electronique | 2.00 | 74 | 1.068 | 0.130 |
| divers | 1.50 | 56 | 1.394 | 0.076 |
| tuyère tribord | 1.00 | 37 | 2.068 | -0.051 |
| tuyère bâbord | 1.00 | 37 | 2.068 | -0.051 |
| aileron | 0.12 | 4 | 1.292 | -0.024 |
| crête peau | 3.05 | 113 | 1.250 | 0.356 |
| crête mousse | 4.27 | 158 | 1.250 | 0.356 |
| plateau tribord | 1.63 | 60 | 1.304 | 0.251 |
| plateau bâbord | 1.63 | 60 | 1.304 | 0.251 |
| panneaux crête | 0.65 | 24 | 1.251 | 0.485 |
| panneaux plateau tribord | 1.35 | 50 | 1.304 | 0.265 |
| panneaux plateau bâbord | 1.35 | 50 | 1.304 | 0.265 |
| lest interne | 10.00 | 370 | 1.394 | 0.049 |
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
