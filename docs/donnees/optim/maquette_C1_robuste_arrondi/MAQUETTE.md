# Maquette 1:3 de validation du redressement : C1

Coque : C1 version robuste, cotes arrondies (optim_prudent/arrondi_C1.json), lest et aménagement inchangés ; seule la hauteur de crête change (crêtes interchangeables). Crête en 8 tronçons étanches, masse des 7 cloisons comptée (0.99 kg en grandeur réelle pour la crête de 22 cm).

**Prédictions nominales** : KG tel que construit, sans la marge de 1 cm des optimisations. La maquette doit mesurer son KG réel (essai d'inclinaison ou bascule) et corriger la prédiction : GZ corrigé = GZ prédit − (KG mesuré − KG prédit) × sin(gîte).

Masses données pour l'eau de mer (1025 kg/m³). En eau douce, toutes les masses sont à multiplier par 0.976 (ligne « eau douce ») : les GZ prédits restent alors valables.

Échelle 1:3 : longueurs et GZ / 3, masses / 27, moments / 81. L'hydrostatique (redressement, équilibres) se transpose exactement ; seuls les effets dynamiques (vagues, roulis) ne se transposent pas.

## Limite de redressement prédite

Avec le KG prédit, hauteur de crête minimale qui se redresse encore : **18.6 cm** (maquette 6.2 cm).

### La limite dépend du G réel

Un G plus haut que prévu relève la crête limite. Mesurer le KG de la maquette (avec la crête montée) et lire la limite dans ce tableau ; une crête nettement sous la limite ne doit pas se redresser, une crête nettement au-dessus doit se redresser. Écart de KG mesuré moins prédit, grandeur nature et maquette :

| Erreur de KG 1:1 (cm) | Erreur de KG maquette (mm) | Crête limite 1:1 (cm) | Crête limite maquette (cm) | 16 cm | 17,5 cm |
|---:|---:|---:|---:|---|---|
| -2.0 | -6.7 | 18.0 | 5.99 | **ne se redresse pas** | **ne se redresse pas** |
| -1.5 | -5.0 | 18.1 | 6.05 | **ne se redresse pas** | **ne se redresse pas** |
| -1.0 | -3.3 | 18.3 | 6.10 | **ne se redresse pas** | **ne se redresse pas** |
| -0.5 | -1.7 | 18.5 | 6.16 | **ne se redresse pas** | **ne se redresse pas** |
| +0.0 | +0.0 | 18.7 | 6.22 | **ne se redresse pas** | **ne se redresse pas** |
| +0.5 | +1.7 | 18.8 | 6.28 | **ne se redresse pas** | **ne se redresse pas** |
| +1.0 | +3.3 | 19.1 | 6.36 | **ne se redresse pas** | **ne se redresse pas** |
| +1.5 | +5.0 | 19.3 | 6.45 | **ne se redresse pas** | **ne se redresse pas** |
| +2.0 | +6.7 | 19.7 | 6.56 | **ne se redresse pas** | **ne se redresse pas** |

La crête basse de **16 cm** (maquette 5.3 cm) est la crête de validation : elle reste sous la limite tant que le G réel n'est pas plus bas que prévu de plus de 2 cm (en grandeur réelle). La crête de 17,5 cm est une **option** : trop près de la limite (environ -3.7 mm sur la maquette), son résultat dépend surtout de l'erreur sur G.

Balayage de la hauteur de crête avec le KG prédit :

| Crête 1:1 (cm) | Crête 1:3 (cm) | Se redresse | GZ min ]0°,180°[ 1:3 (mm) |
|---:|---:|---|---:|
| 6 | 2.0 | non | -25.4 |
| 7 | 2.3 | non | -23.3 |
| 8 | 2.7 | non | -21.0 |
| 9 | 3.0 | non | -19.0 |
| 10 | 3.3 | non | -17.3 |
| 11 | 3.7 | non | -15.5 |
| 12 | 4.0 | non | -13.8 |
| 13 | 4.3 | non | -12.1 |
| 14 | 4.7 | non | -9.8 |
| 15 | 5.0 | non | -8.0 |
| 16 | 5.3 | non | -6.0 |
| 17 | 5.7 | non | -3.8 |
| 18 | 6.0 | non | -1.5 |
| 19 | 6.3 | oui | +1.0 |
| 20 | 6.7 | oui | +3.1 |
| 21 | 7.0 | oui | +5.1 |
| 22 | 7.3 | oui | +5.3 |
| 23 | 7.7 | oui | +5.6 |
| 24 | 8.0 | oui | +5.8 |
| 25 | 8.3 | oui | +5.8 |
| 26 | 8.7 | oui | +5.7 |
| 27 | 9.0 | oui | +5.7 |
| 28 | 9.3 | oui | +5.6 |
| 29 | 9.7 | oui | +5.5 |
| 30 | 10.0 | oui | +5.4 |

## Prédictions par crête

| Grandeur | crête 16.0 cm (1:3 : 5.3 cm) | crête 17.5 cm (1:3 : 5.8 cm) | crête 22.0 cm (1:3 : 7.3 cm) | crête 28.0 cm (1:3 : 9.3 cm) |
|---|---:|---:|---:|---:|
| Masse maquette (g) | 1827 | 1843 | 1891 | 1956 |
| Masse maquette en eau douce (g) | 1782 | 1798 | 1845 | 1909 |
| dont lest (g) | 370 | 370 | 370 | 370 |
| KG maquette (mm) | 46.7 | 47.5 | 50.3 | 54.4 |
| Tirant d'eau coque (mm) | 40.5 | 40.6 | 41.1 | 41.8 |
| GM0 (mm) | 79.6 | 78.2 | 73.8 | 67.5 |
| GZ max (mm) à (°) | 37.9 à 40 | 37.2 à 40 | 34.9 à 40 | 31.8 à 35 |
| AVS (°) | 131 | 154 | 180 | 180 |
| GZ min ]0°,180°[ (mm) | -6.0 | -2.7 | +5.3 | +5.6 |
| **Se redresse (intact)** | **non** (équilibres stables -174°, +0°, +174°) | **non** (équilibres stables -169°, +0°, +169°) | **oui** | **oui** |
| D4mc Crête cloisonnée en 8 : 25 % d'eau dans un tronçon | ÉCHEC, GZ min -7.3 mm, gîte d'équilibre -174°, +0°, +174° | ÉCHEC, GZ min -4.3 mm, gîte d'équilibre -172°, -142°, +0°, +142°, +172° | OK, GZ min +4.8 mm | OK, GZ min +6.0 mm |
| D5 +5 % de masse sur le pont | ÉCHEC, GZ min -6.7 mm, gîte d'équilibre -174°, +0°, +174° | ÉCHEC, GZ min -3.6 mm, gîte d'équilibre -171°, +0°, +171° | OK, GZ min +5.1 mm | OK, GZ min +6.5 mm |
| D7 Lest décalé de 3 cm | ÉCHEC, GZ min -8.0 mm, gîte d'équilibre +2°, +172° | ÉCHEC, GZ min -4.6 mm, gîte d'équilibre -172°, +2°, +166° | OK, GZ min +3.4 mm, gîte d'équilibre +2° | OK, GZ min +4.9 mm, gîte d'équilibre +2° |
| D8 Un plateau arraché | ÉCHEC, GZ min -1.5 mm, gîte d'équilibre -165°, -4° | OK, GZ min -1.1 mm, gîte d'équilibre -4° | OK, GZ min +0.2 mm, gîte d'équilibre -4° | OK, GZ min +1.8 mm, gîte d'équilibre -4° |
| D4mc : eau à mettre dans le tronçon (g, 1:3) | 87 (crête 2/8) | 95 (crête 2/8) | 119 (crête 7/8) | 152 (crête 7/8) |
| D5 : masse à poser sur le pont (g, 1:3) | 91 | 92 | 95 | 98 |

Cas testables en piscine :

- **D4mc** : 25 % du volume d'un seul tronçon rempli d'eau (le pire, indiqué ; sur la maquette, remplir réellement ce tronçon ou y fixer la même masse d'eau en sac souple, qui doit pouvoir se déplacer dans le tronçon).
- **D5** : 5 % de la masse posé sur le pont (centre des panneaux).
- **D7** : lest décalé latéralement de 3 cm grandeur réelle, soit 1.0 cm sur la maquette : mesurer la gîte d'équilibre.
- Pour un cas dissymétrique (D7, D8), « OK » signifie un seul équilibre stable, à moins de 20° ; le GZ min est celui du côté le plus faible et peut être négatif sans chavirage durable (le bateau revient par l'autre bord).
- **D8** : plateau tribord démonté (avec ses panneaux) : mesurer la gîte d'équilibre et le redressement.

À mesurer sur la maquette, pour chaque crête et chaque cas : se redresse ou non depuis le chavirage complet (180°), gîte(s) d'équilibre, et si possible la courbe GZ (moment de redressement mesuré à gîte imposée / poids). Courbes prédites : gz_intact_cretes.png, gz_crete_*mm.png ; valeurs : gz_maquette.csv (GZ en mm à l'échelle 1:3).
