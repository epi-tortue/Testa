# Maquette 1:3 de validation du redressement : C1

Coque : C1 nominal, cotes arrondies (optim/arrondi_C1.json), lest et aménagement inchangés ; seule la hauteur de crête change (crêtes interchangeables). Crête en 8 tronçons étanches, masse des 7 cloisons comptée (0.75 kg en grandeur réelle pour la crête de 22 cm).

**Prédictions nominales** : KG tel que construit, sans la marge de 1 cm des optimisations. La maquette doit mesurer son KG réel (essai d'inclinaison ou bascule) et corriger la prédiction : GZ corrigé = GZ prédit − (KG mesuré − KG prédit) × sin(gîte).

Masses données pour l'eau de mer (1025 kg/m³). En eau douce, toutes les masses sont à multiplier par 0.976 (ligne « eau douce ») : les GZ prédits restent alors valables.

Échelle 1:3 : longueurs et GZ / 3, masses / 27, moments / 81. L'hydrostatique (redressement, équilibres) se transpose exactement ; seuls les effets dynamiques (vagues, roulis) ne se transposent pas.

## Limite de redressement prédite

Avec le KG prédit, hauteur de crête minimale qui se redresse encore : **18.4 cm** (maquette 6.1 cm).

### La limite dépend du G réel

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

## Prédictions par crête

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

À mesurer sur la maquette, pour chaque crête et chaque cas : se redresse ou non depuis le chavirage complet (180°), gîte(s) d'équilibre, et si possible la courbe GZ (moment de redressement mesuré à gîte imposée / poids). Courbes prédites : gz_intact_cretes.png, gz_crete_*mm.png ; valeurs : gz_maquette.csv (GZ en mm à l'échelle 1:3).
