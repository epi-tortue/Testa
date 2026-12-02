# Avant / après optimisation

## C1-bas – Crête basse et large

| Indicateur | Avant | Après |
|---|---:|---:|
| GO | oui | oui |
| Échecs cas dégradés | 0 | 0 |
| GZ max (cm) | 9.3 | 10.8 |
| GZ min 90-170° (cm) | 3.2 | 3.1 |
| AVS (°) | 180 | 180 |
| GM0 (cm) | 16.3 | 18.1 |
| Gîte 7 m/s (°) | 4.7 | 4.6 |
| Gîte 10 m/s (°) | 10.7 | 11.0 |
| Flottaison retournée (m) | 0.21 | 0.23 |
| Panneaux proj. (m²) | 1.67 | 2.00 |
| Production (Wh/j) | 731 | 881 |
| Wh/km | 3.01 | 3.25 |
| Score Testa | 243 | 271 |
| Force lat. 10 m/s (N) | 51 | 55 |
| V utile travers 10 m/s (m/s) | 0.87 | 0.97 |
| Dérive en crabe (°) | 28 | 24 |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 |
| Pénalité vent (pts) | 38 | 54 |
| P dispo brute, journée moyenne (W) | 27.2 | 33.5 |
| P dispo moyenne / marge vagues (W) | 18.2 | 22.3 |
| P dispo mauvais mois / marge (W) | 6.6 | 8.4 |
| Aileron (m²) | 0.020 | 0.020 |
| Masse (kg) | 50.8 | 54.4 |
| KG (cm) | 15.7 | 16.7 |
| LOA (m) | 2.38 | 2.38 |
| Largeur (m) | 0.89 | 1.06 |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK | OK |
| D4 Volume creux : 25 % d'eau | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -4.7 cm | ÉCHEC (alerte) -6.1 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | - | ÉCHEC (alerte) -0.5 cm |
| D5 +5 % de masse sur le pont | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK |
| D8 Un plateau arraché | OK | OK |

| Variable | Avant | Après | Borne mini | Borne maxi | |
|---|---:|---:|---:|---:|---|
| L_COQUE | 2.349 | 2.348 | 1 | 2.35 | butée |
| B_MAX | 0.4527 | 0.4665 | 0.25 | 0.5 |  |
| CREUX | 0.2094 | 0.2091 | 0.15 | 0.55 |  |
| DEADRISE | 23.46 | 25.42 | 0 | 45 |  |
| FLARE | -8.535 | -9.915 | -10 | 30 | butée |
| F_BOUCHAIN | 0.4498 | 0.0843 | 0.05 | 0.95 |  |
| W_BOUCHAIN | 2.491 | 2.159 | 0.2 | 3 |  |
| X_MAITRE | 0.5181 | 0.4501 | 0.4 | 0.7 |  |
| REMPL_AV | 0.5817 | 0.5389 | 0.3 | 0.8 |  |
| REMPL_AR | 0.876 | 0.4943 | 0.3 | 0.9 |  |
| B_ETRAVE | 0.1121 | 0.1646 | 0.02 | 0.3 |  |
| B_TABLEAU | 0.6109 | 0.6931 | 0.3 | 1 |  |
| ROCKER_AV | 0.1133 | 0.03752 | 0 | 0.15 |  |
| ROCKER_AR | 0.09443 | 0.09949 | 0 | 0.1 | butée |
| HAUTEUR_BOMBE | 0.03001 | 0.03001 | 0.03 | 0.2 | butée |
| CRETE_LARGEUR | 0.2298 | 0.2512 | 0.22 | 0.42 |  |
| CRETE_HAUTEUR | 0.2193 | 0.22 | 0.08 | 0.22 | butée |
| CRETE_LONGUEUR | 2.2 | 2.2 | 1.5 | 2.2 | butée |
| CRETE_X | 0.6139 | 0.65 | 0.35 | 0.65 | butée |
| CRETE_RELEVE | 0.02088 | 0.08218 | 0 | 0.15 |  |
| PLATEAUX_LARGEUR | 0.8938 | 1.063 | 0.45 | 1.1 |  |
| AILERON_AIRE | 0.02013 | 0.02 | 0.02 | 0.12 | butée |
| AILERON_PROF | 0.1097 | 0.1489 | 0.05 | 0.15 | butée |
| LEST | 9.987 | 10 | 0 | 10 | butée |

| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.15 | >= 3.00 | +0.15 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.47 | >= 0.00 | +1.47 cm |
| GM0 (KG+1cm) | 18.07 | >= 3.00 | +15.07 cm |
| aire GZ 0-60° | 81.42 | >= 15.00 | +66.42 mm.rad |
| gîte sous 10 m/s | 10.97 | <= 12.00 | +1.03 ° |
| gîte sous 7 m/s | 4.62 | <= 5.00 | +0.38 ° |
| franc-bord | 8.10 | >= 8.00 | +0.10 cm |
| immersion des tuyères | 6.35 | >= 0.00 | +6.35 cm |
| vitesse utile, travers 10 m/s | 0.97 | >= 0.30 | +0.67 m/s |
| assiette au repos | 0.66 | <= 5.00 | +4.34 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 1.06 | <= 1.10 | +0.04 m |
| garde des ailes/plateaux | 8.88 | >= 0.00 | +8.88 cm |
| contact - gîte moyenne | 4.86 | >= 2.00 | +2.86 ° |
