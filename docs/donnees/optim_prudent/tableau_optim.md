# Avant / après optimisation

## C1 – Tortue à crête

| Indicateur | Avant | Après |
|---|---:|---:|
| GO | oui | oui |
| Échecs cas dégradés | 0 | 0 |
| GZ max (cm) | 9.9 | 8.4 |
| GZ min 90-170° (cm) | 3.2 | 3.1 |
| AVS (°) | 180 | 180 |
| GM0 (cm) | 16.5 | 17.9 |
| Gîte 7 m/s (°) | 4.6 | 4.6 |
| Gîte 10 m/s (°) | 10.7 | 10.8 |
| Flottaison retournée (m) | 0.21 | 0.27 |
| Panneaux proj. (m²) | 1.62 | 1.53 |
| Production (Wh/j) | 696 | 654 |
| Wh/km | 3.03 | 3.20 |
| Score Testa | 229 | 204 |
| Force lat. 10 m/s (N) | 49 | 57 |
| V utile travers 10 m/s (m/s) | 0.85 | 0.79 |
| Dérive en crabe (°) | 27 | 32 |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 |
| Pénalité vent (pts) | 50 | 60 |
| P dispo brute, journée moyenne (W) | 25.7 | 24.0 |
| P dispo moyenne / marge vagues (W) | 17.2 | 16.0 |
| P dispo mauvais mois / marge (W) | 6.1 | 5.6 |
| Aileron (m²) | 0.021 | 0.020 |
| Masse (kg) | 49.9 | 53.7 |
| KG (cm) | 15.9 | 16.2 |
| LOA (m) | 2.38 | 2.38 |
| Largeur (m) | 0.89 | 0.89 |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK | OK |
| D4 Volume creux : 25 % d'eau | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -4.5 cm | ÉCHEC (alerte) -5.4 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | - | ÉCHEC (alerte) -0.1 cm |
| D5 +5 % de masse sur le pont | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK |
| D8 Un plateau arraché | OK | OK |

| Variable | Avant | Après | Borne mini | Borne maxi | |
|---|---:|---:|---:|---:|---|
| L_COQUE | 2.347 | 2.349 | 1 | 2.35 | butée |
| B_MAX | 0.4942 | 0.4759 | 0.25 | 0.5 |  |
| CREUX | 0.2167 | 0.2083 | 0.15 | 0.55 |  |
| DEADRISE | 22.42 | 24.27 | 0 | 45 |  |
| FLARE | -7.213 | -9.649 | -10 | 30 | butée |
| F_BOUCHAIN | 0.8865 | 0.05191 | 0.05 | 0.95 | butée |
| W_BOUCHAIN | 2.878 | 2.491 | 0.2 | 3 |  |
| X_MAITRE | 0.6717 | 0.6887 | 0.4 | 0.7 |  |
| REMPL_AV | 0.3443 | 0.5218 | 0.3 | 0.8 |  |
| REMPL_AR | 0.4018 | 0.8799 | 0.3 | 0.9 |  |
| B_ETRAVE | 0.2889 | 0.2862 | 0.02 | 0.3 |  |
| B_TABLEAU | 0.3394 | 0.4405 | 0.3 | 1 |  |
| ROCKER_AV | 0.1459 | 0.1384 | 0 | 0.15 |  |
| ROCKER_AR | 0.09654 | 0.006377 | 0 | 0.1 |  |
| HAUTEUR_BOMBE | 0.03015 | 0.03001 | 0.03 | 0.2 | butée |
| CRETE_LARGEUR | 0.2188 | 0.2854 | 0.1 | 0.35 |  |
| CRETE_HAUTEUR | 0.2045 | 0.2463 | 0.1 | 0.45 |  |
| CRETE_LONGUEUR | 1.942 | 1.713 | 1.5 | 2.2 |  |
| CRETE_X | 0.562 | 0.6042 | 0.35 | 0.65 |  |
| CRETE_RELEVE | 0.07222 | 0.001435 | 0 | 0.15 | butée |
| PLATEAUX_LARGEUR | 0.8921 | 0.8948 | 0.45 | 0.9 | butée |
| AILERON_AIRE | 0.02094 | 0.02009 | 0.02 | 0.12 | butée |
| AILERON_PROF | 0.1481 | 0.1401 | 0.05 | 0.15 |  |
| LEST | 9.769 | 9.998 | 0 | 10 | butée |

| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.13 | >= 3.00 | +0.13 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.48 | >= 0.00 | +1.48 cm |
| GM0 (KG+1cm) | 17.88 | >= 3.00 | +14.88 cm |
| aire GZ 0-60° | 63.03 | >= 15.00 | +48.03 mm.rad |
| gîte sous 10 m/s | 10.77 | <= 12.00 | +1.23 ° |
| gîte sous 7 m/s | 4.59 | <= 5.00 | +0.41 ° |
| franc-bord | 8.12 | >= 8.00 | +0.12 cm |
| immersion des tuyères | 11.43 | >= 0.00 | +11.43 cm |
| vitesse utile, travers 10 m/s | 0.79 | >= 0.30 | +0.49 m/s |
| assiette au repos | 0.25 | <= 5.00 | +4.75 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.89 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 9.47 | >= 0.00 | +9.47 cm |
| contact - gîte moyenne | 7.35 | >= 2.00 | +5.35 ° |
