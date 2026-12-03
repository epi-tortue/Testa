# Logement des batteries et du lest : C1

Coque : `outputs\comparaison_concepts\optim\arrondi_C1.json`. Cotes z depuis l'origine du maillage ; quille extérieure au maître-bau z = 0.0 cm, fond intérieur du V z = 2.6 cm (paroi 23 mm). Masse 50.3 kg, KG 16.0 cm (sans la marge de calcul de 1 cm).

## Ce que le calcul suppose

- **Lest** : 9.90 kg de plomb **coulé** au fond du V sur 0.42 L, CG à z = 4.9 cm.
- **Batteries** : 2 blocs en file dans l'axe, 8.0 kg au total, poses possibles 18.1 × 16.7 × 7.7 cm, 16.7 × 18.1 × 7.7 cm, 18.1 × 7.7 × 16.7 cm (long × large × haut), posées au plus bas au-dessus du lest ; CG à z = 10.9 cm.
- **Électronique** : boîtier 25 × 15 × 10 cm, CG à z = 12.6 cm.

## 1. Contrôle fin (une section tous les 5 mm)

- **Lest coulé : tient.** Section de plomb 8.8 cm² sur 99 cm ; hauteur de remplissage 2.1 à 2.1 cm selon la section, largeur au dessus 8.6 cm au plus ; dessus à z = 6.8 cm. CG contrôlé finement 4.6 cm contre 4.9 cm dans le calcul.
- **Batteries : tiennent**, pose 18.1 × 16.7 × 7.7 cm, dessous à z = 7.1 cm (calcul : 7.1 cm), jeu mini à la paroi 1 mm, dessus à z = 14.8 cm sous un pont intérieur à z = 22.2 cm.

## 2. Positions réalistes et effet sur G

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
