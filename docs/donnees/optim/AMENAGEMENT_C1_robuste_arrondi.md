# Logement des batteries et du lest : C1

Coque : `outputs\comparaison_concepts\optim_prudent\arrondi_C1.json`. Cotes z depuis l'origine du maillage ; quille extérieure au maître-bau z = 0.0 cm, fond intérieur du V z = 2.5 cm (paroi 23 mm). Masse 50.8 kg, KG 15.2 cm (sans la marge de calcul de 1 cm).

## Ce que le calcul suppose

- **Lest** : 10.00 kg de plomb **coulé** au fond du V sur 0.42 L, CG à z = 4.3 cm.
- **Batteries** : 2 blocs en file dans l'axe, 8.0 kg au total, poses possibles 18.1 × 16.7 × 7.7 cm, 16.7 × 18.1 × 7.7 cm, 18.1 × 7.7 × 16.7 cm (long × large × haut), posées au plus bas au-dessus du lest ; CG à z = 10.3 cm.
- **Électronique** : boîtier 25 × 15 × 10 cm, CG à z = 12.0 cm.

## 1. Contrôle fin (une section tous les 5 mm)

- **Lest coulé : tient.** Section de plomb 8.9 cm² sur 99 cm ; hauteur de remplissage 2.0 à 2.1 cm selon la section, largeur au dessus 9.0 cm au plus ; dessus à z = 5.8 cm. CG contrôlé finement 4.1 cm contre 4.3 cm dans le calcul.
- **Batteries : tiennent**, pose 18.1 × 16.7 × 7.7 cm, dessous à z = 6.5 cm (calcul : 6.5 cm), jeu mini à la paroi 1 mm, dessus à z = 14.2 cm sous un pont intérieur à z = 21.5 cm.

## 2. Positions réalistes et effet sur G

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
