# Avant / après optimisation

## R0 – Ailes inondables (actuel)

| Indicateur | Avant | Après |
|---|---:|---:|
| GO | non | non |
| Échecs cas dégradés | 6 | 0 |
| GZ max (cm) | 15.4 | 10.9 |
| GZ min 90-170° (cm) | 3.1 | 3.1 |
| AVS (°) | 180 | 180 |
| GM0 (cm) | 16.1 | 12.8 |
| Gîte 7 m/s (°) | 3.2 | 4.3 |
| Gîte 10 m/s (°) | 5.3 | 9.2 |
| Flottaison retournée (m) | 0.23 | 0.34 |
| Panneaux proj. (m²) | 1.20 | 0.18 |
| Production (Wh/j) | 528 | 83 |
| Wh/km | 2.81 | 3.36 |
| Score Testa | 188 | 25 |
| Force lat. 10 m/s (N) | 52 | 24 |
| V utile travers 10 m/s (m/s) | 0.62 | 0.00 |
| Dérive en crabe (°) | 35 | - |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 |
| Pénalité vent (pts) | 85 | 177 |
| P dispo brute, journée moyenne (W) | 18.7 | 0.2 |
| P dispo moyenne / marge vagues (W) | 12.5 | 0.1 |
| P dispo mauvais mois / marge (W) | 4.1 | 0.0 |
| Aileron (m²) | 0.021 | 0.120 |
| Masse (kg) | 48.6 | 35.1 |
| KG (cm) | 16.8 | 13.8 |
| LOA (m) | 2.38 | 1.08 |
| Largeur (m) | 0.88 | 0.54 |
| D1 Tous les trous bouchés | ÉCHEC | OK |
| D2 Trous d'une seule aile bouchés | ÉCHEC | OK |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | ÉCHEC | OK |
| D4 Volume creux : 25 % d'eau | ÉCHEC | OK |
| D5 +5 % de masse sur le pont | ÉCHEC | OK |
| D6 +5 % de masse sous la coque | OK | OK |
| D7 Lest décalé de 3 cm | ÉCHEC | OK |

| Variable | Avant | Après | Borne mini | Borne maxi | |
|---|---:|---:|---:|---:|---|
| L_COQUE | 2.35 | 1.052 | 1 | 2.35 |  |
| B_MAX | 0.2634 | 0.3816 | 0.25 | 0.5 |  |
| CREUX | 0.2794 | 0.3015 | 0.15 | 0.55 |  |
| DEADRISE | 23.6 | 31.06 | 0 | 45 |  |
| FLARE | -2.812 | -9.994 | -10 | 30 | butée |
| F_BOUCHAIN | 0.609 | 0.2247 | 0.05 | 0.95 |  |
| W_BOUCHAIN | 2.389 | 1.907 | 0.2 | 3 |  |
| X_MAITRE | 0.6642 | 0.5105 | 0.4 | 0.7 |  |
| REMPL_AV | 0.673 | 0.3002 | 0.3 | 0.8 | butée |
| REMPL_AR | 0.9 | 0.6411 | 0.3 | 0.9 |  |
| B_ETRAVE | 0.214 | 0.2999 | 0.02 | 0.3 | butée |
| B_TABLEAU | 0.7115 | 1 | 0.3 | 1 | butée |
| ROCKER_AV | 0.1486 | 0.0621 | 0 | 0.15 |  |
| ROCKER_AR | 0.08729 | 0.07321 | 0 | 0.1 |  |
| HAUTEUR_BOMBE | 0.1945 | 0.179 | 0.03 | 0.2 |  |
| AILE_LARGEUR | 0.2995 | 0.05021 | 0.05 | 0.3 | butée |
| AILE_EPAISSEUR | 0.09997 | 0.0961 | 0.04 | 0.1 |  |
| AILE_BORD | 0.01894 | 0.01003 | 0.01 | 0.08 | butée |
| AILERON_AIRE | 0.02052 | 0.1199 | 0.02 | 0.12 | butée |
| AILERON_PROF | 0.1304 | 0.0551 | 0.05 | 0.15 |  |
| LEST | 8.811 | 9.999 | 0 | 10 | butée |

| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.11 | >= 3.00 | +0.11 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.11 | >= 0.00 | +1.11 cm |
| GM0 (KG+1cm) | 12.85 | >= 3.00 | +9.85 cm |
| aire GZ 0-60° | 51.46 | >= 15.00 | +36.46 mm.rad |
| gîte sous 10 m/s | 9.23 | <= 12.00 | +2.77 ° |
| gîte sous 7 m/s | 4.30 | <= 5.00 | +0.70 ° |
| franc-bord | 13.63 | >= 8.00 | +5.63 cm |
| immersion des tuyères | 11.21 | >= 0.00 | +11.21 cm |
| vitesse utile, travers 10 m/s | -0.00 | >= 0.30 | -0.30 m/s |
| assiette au repos | 0.10 | <= 5.00 | +4.90 ° |
| LOA | 1.08 | <= 2.40 | +1.32 m |
| largeur hors-tout | 0.54 | <= 0.90 | +0.37 m |
| garde des ailes/plateaux | 2.94 | >= 0.00 | +2.94 cm |
| contact - gîte moyenne | 2.24 | >= 2.00 | +0.24 ° |
| inondation aile basse | 31.25 | >= 25.00 | +6.25 ° |
| inondation - gîte fort | 22.02 | >= 5.00 | +17.02 ° |
| trous au piège ailes sèches | 100.00 | >= 2.00 | +98.00 cm |

## C1 – Tortue à crête

| Indicateur | Avant | Après |
|---|---:|---:|
| GO | oui | oui |
| Échecs cas dégradés | 0 | 0 |
| GZ max (cm) | 9.9 | 9.4 |
| GZ min 90-170° (cm) | 3.2 | 3.1 |
| AVS (°) | 180 | 180 |
| GM0 (cm) | 16.5 | 17.3 |
| Gîte 7 m/s (°) | 4.6 | 4.6 |
| Gîte 10 m/s (°) | 10.7 | 10.7 |
| Flottaison retournée (m) | 0.21 | 0.20 |
| Panneaux proj. (m²) | 1.62 | 1.68 |
| Production (Wh/j) | 696 | 734 |
| Wh/km | 3.03 | 2.97 |
| Score Testa | 229 | 248 |
| Force lat. 10 m/s (N) | 49 | 51 |
| V utile travers 10 m/s (m/s) | 0.85 | 0.93 |
| Dérive en crabe (°) | 27 | 27 |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 |
| Pénalité vent (pts) | 50 | 34 |
| P dispo brute, journée moyenne (W) | 25.7 | 27.3 |
| P dispo moyenne / marge vagues (W) | 17.2 | 18.2 |
| P dispo mauvais mois / marge (W) | 6.1 | 6.6 |
| Aileron (m²) | 0.021 | 0.020 |
| Masse (kg) | 49.9 | 50.4 |
| KG (cm) | 15.9 | 16.1 |
| LOA (m) | 2.38 | 2.38 |
| Largeur (m) | 0.89 | 0.90 |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK | OK |
| D4 Volume creux : 25 % d'eau | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -4.5 cm | ÉCHEC (alerte) -4.7 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | - | OK (alerte) +0.3 cm |
| D5 +5 % de masse sur le pont | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK |
| D8 Un plateau arraché | OK | OK |

| Variable | Avant | Après | Borne mini | Borne maxi | |
|---|---:|---:|---:|---:|---|
| L_COQUE | 2.347 | 2.35 | 1 | 2.35 | butée |
| B_MAX | 0.4942 | 0.4586 | 0.25 | 0.5 |  |
| CREUX | 0.2167 | 0.2161 | 0.15 | 0.55 |  |
| DEADRISE | 22.42 | 26.66 | 0 | 45 |  |
| FLARE | -7.213 | -9.896 | -10 | 30 | butée |
| F_BOUCHAIN | 0.8865 | 0.1668 | 0.05 | 0.95 |  |
| W_BOUCHAIN | 2.878 | 1.402 | 0.2 | 3 |  |
| X_MAITRE | 0.6717 | 0.5934 | 0.4 | 0.7 |  |
| REMPL_AV | 0.3443 | 0.416 | 0.3 | 0.8 |  |
| REMPL_AR | 0.4018 | 0.8361 | 0.3 | 0.9 |  |
| B_ETRAVE | 0.2889 | 0.04966 | 0.02 | 0.3 |  |
| B_TABLEAU | 0.3394 | 0.4053 | 0.3 | 1 |  |
| ROCKER_AV | 0.1459 | 0.135 | 0 | 0.15 |  |
| ROCKER_AR | 0.09654 | 0.079 | 0 | 0.1 |  |
| HAUTEUR_BOMBE | 0.03015 | 0.03 | 0.03 | 0.2 | butée |
| CRETE_LARGEUR | 0.2188 | 0.2137 | 0.1 | 0.35 |  |
| CRETE_HAUTEUR | 0.2045 | 0.2336 | 0.1 | 0.45 |  |
| CRETE_LONGUEUR | 1.942 | 2.199 | 1.5 | 2.2 | butée |
| CRETE_X | 0.562 | 0.6483 | 0.35 | 0.65 | butée |
| CRETE_RELEVE | 0.07222 | 2.95e-05 | 0 | 0.15 | butée |
| PLATEAUX_LARGEUR | 0.8921 | 0.896 | 0.45 | 0.9 | butée |
| AILERON_AIRE | 0.02094 | 0.02 | 0.02 | 0.12 | butée |
| AILERON_PROF | 0.1481 | 0.05012 | 0.05 | 0.15 | butée |
| LEST | 9.769 | 10 | 0 | 10 | butée |

| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.14 | >= 3.00 | +0.14 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.43 | >= 0.00 | +1.43 cm |
| GM0 (KG+1cm) | 17.32 | >= 3.00 | +14.32 cm |
| aire GZ 0-60° | 70.30 | >= 15.00 | +55.30 mm.rad |
| gîte sous 10 m/s | 10.69 | <= 12.00 | +1.31 ° |
| gîte sous 7 m/s | 4.62 | <= 5.00 | +0.38 ° |
| franc-bord | 8.11 | >= 8.00 | +0.11 cm |
| immersion des tuyères | 8.67 | >= 0.00 | +8.67 cm |
| vitesse utile, travers 10 m/s | 0.93 | >= 0.30 | +0.63 m/s |
| assiette au repos | 0.03 | <= 5.00 | +4.97 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 10.60 | >= 0.00 | +10.60 cm |
| contact - gîte moyenne | 8.69 | >= 2.00 | +6.69 ° |

## C1-court – Crête courte

| Indicateur | Avant | Après |
|---|---:|---:|
| GO | oui | oui |
| Échecs cas dégradés | 0 | 0 |
| GZ max (cm) | 10.0 | 9.8 |
| GZ min 90-170° (cm) | 3.2 | 3.1 |
| AVS (°) | 180 | 180 |
| GM0 (cm) | 15.8 | 15.1 |
| Gîte 7 m/s (°) | 4.6 | 4.6 |
| Gîte 10 m/s (°) | 10.8 | 10.8 |
| Flottaison retournée (m) | 0.21 | 0.21 |
| Panneaux proj. (m²) | 1.51 | 1.51 |
| Production (Wh/j) | 618 | 623 |
| Wh/km | 2.93 | 2.88 |
| Score Testa | 211 | 216 |
| Force lat. 10 m/s (N) | 44 | 42 |
| V utile travers 10 m/s (m/s) | 0.85 | 0.88 |
| Dérive en crabe (°) | 28 | 27 |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 |
| Pénalité vent (pts) | 54 | 46 |
| P dispo brute, journée moyenne (W) | 22.5 | 22.7 |
| P dispo moyenne / marge vagues (W) | 15.0 | 15.1 |
| P dispo mauvais mois / marge (W) | 5.2 | 5.3 |
| Aileron (m²) | 0.022 | 0.020 |
| Masse (kg) | 46.2 | 44.1 |
| KG (cm) | 14.9 | 14.1 |
| LOA (m) | 2.38 | 2.38 |
| Largeur (m) | 0.90 | 0.90 |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK | OK |
| D4 Volume creux : 25 % d'eau | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -4.9 cm | ÉCHEC (alerte) -4.8 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | - | OK (alerte) +0.2 cm |
| D5 +5 % de masse sur le pont | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK |
| D8 Un plateau arraché | OK | OK |

| Variable | Avant | Après | Borne mini | Borne maxi | |
|---|---:|---:|---:|---:|---|
| L_COQUE | 2.346 | 2.35 | 1 | 2.35 | butée |
| B_MAX | 0.4515 | 0.3979 | 0.25 | 0.5 |  |
| CREUX | 0.2074 | 0.1931 | 0.15 | 0.55 |  |
| DEADRISE | 22.4 | 23.31 | 0 | 45 |  |
| FLARE | -4.309 | -8.876 | -10 | 30 |  |
| F_BOUCHAIN | 0.4433 | 0.3446 | 0.05 | 0.95 |  |
| W_BOUCHAIN | 2.19 | 2.986 | 0.2 | 3 | butée |
| X_MAITRE | 0.6791 | 0.6892 | 0.4 | 0.7 |  |
| REMPL_AV | 0.7024 | 0.3817 | 0.3 | 0.8 |  |
| REMPL_AR | 0.777 | 0.8967 | 0.3 | 0.9 | butée |
| B_ETRAVE | 0.2047 | 0.07289 | 0.02 | 0.3 |  |
| B_TABLEAU | 0.8422 | 0.9985 | 0.3 | 1 | butée |
| ROCKER_AV | 0.1061 | 0.1129 | 0 | 0.15 |  |
| ROCKER_AR | 0.08651 | 0.01772 | 0 | 0.1 |  |
| HAUTEUR_BOMBE | 0.03 | 0.03004 | 0.03 | 0.2 | butée |
| CRETE_LARGEUR | 0.2166 | 0.2195 | 0.1 | 0.35 |  |
| CRETE_HAUTEUR | 0.2931 | 0.2819 | 0.1 | 0.45 |  |
| CRETE_LONGUEUR | 1.297 | 1.3 | 0.5 | 1.3 | butée |
| CRETE_X | 0.6097 | 0.6151 | 0.55 | 0.9 |  |
| CRETE_RELEVE | 0.001194 | 0.0002924 | 0 | 0.15 | butée |
| PLATEAUX_LARGEUR | 0.8955 | 0.896 | 0.45 | 0.9 | butée |
| AILERON_AIRE | 0.02214 | 0.02001 | 0.02 | 0.12 | butée |
| AILERON_PROF | 0.05661 | 0.07876 | 0.05 | 0.15 |  |
| LEST | 8.485 | 7.012 | 0 | 10 |  |

| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.13 | >= 3.00 | +0.13 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.28 | >= 0.00 | +1.28 cm |
| GM0 (KG+1cm) | 15.08 | >= 3.00 | +12.08 cm |
| aire GZ 0-60° | 72.29 | >= 15.00 | +57.29 mm.rad |
| gîte sous 10 m/s | 10.84 | <= 12.00 | +1.16 ° |
| gîte sous 7 m/s | 4.63 | <= 5.00 | +0.37 ° |
| franc-bord | 8.10 | >= 8.00 | +0.10 cm |
| immersion des tuyères | 9.74 | >= 0.00 | +9.74 cm |
| vitesse utile, travers 10 m/s | 0.88 | >= 0.30 | +0.58 m/s |
| assiette au repos | 0.14 | <= 5.00 | +4.86 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 10.21 | >= 0.00 | +10.21 cm |
| contact - gîte moyenne | 8.21 | >= 2.00 | +6.21 ° |

## C1-bas – Crête basse et large

| Indicateur | Avant | Après |
|---|---:|---:|
| GO | oui | oui |
| Échecs cas dégradés | 0 | 0 |
| GZ max (cm) | 9.3 | 9.5 |
| GZ min 90-170° (cm) | 3.2 | 3.1 |
| AVS (°) | 180 | 180 |
| GM0 (cm) | 16.3 | 16.6 |
| Gîte 7 m/s (°) | 4.7 | 4.6 |
| Gîte 10 m/s (°) | 10.7 | 10.7 |
| Flottaison retournée (m) | 0.21 | 0.21 |
| Panneaux proj. (m²) | 1.67 | 1.68 |
| Production (Wh/j) | 731 | 733 |
| Wh/km | 3.01 | 2.97 |
| Score Testa | 243 | 247 |
| Force lat. 10 m/s (N) | 51 | 51 |
| V utile travers 10 m/s (m/s) | 0.87 | 0.88 |
| Dérive en crabe (°) | 28 | 27 |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 |
| Pénalité vent (pts) | 38 | 38 |
| P dispo brute, journée moyenne (W) | 27.2 | 27.3 |
| P dispo moyenne / marge vagues (W) | 18.2 | 18.2 |
| P dispo mauvais mois / marge (W) | 6.6 | 6.6 |
| Aileron (m²) | 0.020 | 0.020 |
| Masse (kg) | 50.8 | 50.0 |
| KG (cm) | 15.7 | 15.3 |
| LOA (m) | 2.38 | 2.38 |
| Largeur (m) | 0.89 | 0.90 |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK | OK |
| D4 Volume creux : 25 % d'eau | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -4.7 cm | ÉCHEC (alerte) -4.7 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | - | OK (alerte) +0.2 cm |
| D5 +5 % de masse sur le pont | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK |
| D8 Un plateau arraché | OK | OK |

| Variable | Avant | Après | Borne mini | Borne maxi | |
|---|---:|---:|---:|---:|---|
| L_COQUE | 2.349 | 2.35 | 1 | 2.35 | butée |
| B_MAX | 0.4527 | 0.4683 | 0.25 | 0.5 |  |
| CREUX | 0.2094 | 0.2062 | 0.15 | 0.55 |  |
| DEADRISE | 23.46 | 22.74 | 0 | 45 |  |
| FLARE | -8.535 | -9.976 | -10 | 30 | butée |
| F_BOUCHAIN | 0.4498 | 0.5006 | 0.05 | 0.95 |  |
| W_BOUCHAIN | 2.491 | 2.78 | 0.2 | 3 |  |
| X_MAITRE | 0.5181 | 0.6419 | 0.4 | 0.7 |  |
| REMPL_AV | 0.5817 | 0.6233 | 0.3 | 0.8 |  |
| REMPL_AR | 0.876 | 0.878 | 0.3 | 0.9 |  |
| B_ETRAVE | 0.1121 | 0.0304 | 0.02 | 0.3 |  |
| B_TABLEAU | 0.6109 | 0.4407 | 0.3 | 1 |  |
| ROCKER_AV | 0.1133 | 0.1257 | 0 | 0.15 |  |
| ROCKER_AR | 0.09443 | 0.05244 | 0 | 0.1 |  |
| HAUTEUR_BOMBE | 0.03001 | 0.03 | 0.03 | 0.2 | butée |
| CRETE_LARGEUR | 0.2298 | 0.2201 | 0.22 | 0.42 | butée |
| CRETE_HAUTEUR | 0.2193 | 0.22 | 0.08 | 0.22 | butée |
| CRETE_LONGUEUR | 2.2 | 2.199 | 1.5 | 2.2 | butée |
| CRETE_X | 0.6139 | 0.593 | 0.35 | 0.65 |  |
| CRETE_RELEVE | 0.02088 | 0.02368 | 0 | 0.15 |  |
| PLATEAUX_LARGEUR | 0.8938 | 0.8959 | 0.45 | 0.9 | butée |
| AILERON_AIRE | 0.02013 | 0.02001 | 0.02 | 0.12 | butée |
| AILERON_PROF | 0.1097 | 0.1257 | 0.05 | 0.15 |  |
| LEST | 9.987 | 9.822 | 0 | 10 | butée |

| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.14 | >= 3.00 | +0.14 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.40 | >= 0.00 | +1.40 cm |
| GM0 (KG+1cm) | 16.58 | >= 3.00 | +13.58 cm |
| aire GZ 0-60° | 70.98 | >= 15.00 | +55.98 mm.rad |
| gîte sous 10 m/s | 10.72 | <= 12.00 | +1.28 ° |
| gîte sous 7 m/s | 4.64 | <= 5.00 | +0.36 ° |
| franc-bord | 8.11 | >= 8.00 | +0.11 cm |
| immersion des tuyères | 9.05 | >= 0.00 | +9.05 cm |
| vitesse utile, travers 10 m/s | 0.88 | >= 0.30 | +0.58 m/s |
| assiette au repos | 0.30 | <= 5.00 | +4.70 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 9.98 | >= 0.00 | +9.98 cm |
| contact - gîte moyenne | 7.91 | >= 2.00 | +5.91 ° |

## C5 – Quillon porte-batterie (coque C1)

| Indicateur | Avant | Après |
|---|---:|---:|
| GO | oui | oui |
| Échecs cas dégradés | 0 | 0 |
| GZ max (cm) | 9.6 | 9.3 |
| GZ min 90-170° (cm) | 3.1 | 3.1 |
| AVS (°) | 180 | 180 |
| GM0 (cm) | 16.7 | 17.4 |
| Gîte 7 m/s (°) | 4.6 | 4.7 |
| Gîte 10 m/s (°) | 10.7 | 10.7 |
| Flottaison retournée (m) | 0.19 | 0.16 |
| Panneaux proj. (m²) | 1.68 | 1.70 |
| Production (Wh/j) | 734 | 734 |
| Wh/km | 3.53 | 3.34 |
| Score Testa | 208 | 220 |
| Force lat. 10 m/s (N) | 51 | 53 |
| V utile travers 10 m/s (m/s) | 0.88 | 0.97 |
| Dérive en crabe (°) | 26 | 28 |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 |
| Pénalité vent (pts) | 30 | 24 |
| P dispo brute, journée moyenne (W) | 27.3 | 27.3 |
| P dispo moyenne / marge vagues (W) | 18.2 | 18.2 |
| P dispo mauvais mois / marge (W) | 6.6 | 6.6 |
| Aileron (m²) | 0.055 | 0.020 |
| Masse (kg) | 48.0 | 47.0 |
| KG (cm) | 12.3 | 12.0 |
| LOA (m) | 2.38 | 2.38 |
| Largeur (m) | 0.89 | 0.90 |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK | OK |
| D4 Volume creux : 25 % d'eau | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -4.2 cm | ÉCHEC (alerte) -5.1 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | - | OK (alerte) +0.3 cm |
| D5 +5 % de masse sur le pont | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK |
| D8 Un plateau arraché | OK | OK |

| Variable | Avant | Après | Borne mini | Borne maxi | |
|---|---:|---:|---:|---:|---|
| L_COQUE | 2.35 | 2.35 | 1 | 2.35 | butée |
| B_MAX | 0.4685 | 0.4229 | 0.25 | 0.5 |  |
| CREUX | 0.1882 | 0.1773 | 0.15 | 0.55 |  |
| DEADRISE | 20.55 | 17.68 | 0 | 45 |  |
| FLARE | -4.103 | -9.986 | -10 | 30 | butée |
| F_BOUCHAIN | 0.4221 | 0.4817 | 0.05 | 0.95 |  |
| W_BOUCHAIN | 1.479 | 1.824 | 0.2 | 3 |  |
| X_MAITRE | 0.6234 | 0.4017 | 0.4 | 0.7 | butée |
| REMPL_AV | 0.6731 | 0.533 | 0.3 | 0.8 |  |
| REMPL_AR | 0.7279 | 0.8119 | 0.3 | 0.9 |  |
| B_ETRAVE | 0.1728 | 0.1677 | 0.02 | 0.3 |  |
| B_TABLEAU | 0.7778 | 0.7647 | 0.3 | 1 |  |
| ROCKER_AV | 0.1107 | 0.00684 | 0 | 0.15 |  |
| ROCKER_AR | 0.02617 | 0.09992 | 0 | 0.1 | butée |
| HAUTEUR_BOMBE | 0.03014 | 0.03 | 0.03 | 0.2 | butée |
| CRETE_LARGEUR | 0.1954 | 0.1728 | 0.1 | 0.35 |  |
| CRETE_HAUTEUR | 0.2322 | 0.2454 | 0.1 | 0.45 |  |
| CRETE_LONGUEUR | 2.196 | 2.198 | 1.5 | 2.2 | butée |
| CRETE_X | 0.6471 | 0.3524 | 0.35 | 0.65 | butée |
| CRETE_RELEVE | 0.00227 | 0.001242 | 0 | 0.15 | butée |
| PLATEAUX_LARGEUR | 0.893 | 0.8958 | 0.45 | 0.9 | butée |
| QUILLON_PROFONDEUR | 0.1086 | 0.1112 | 0.1 | 0.15 |  |
| AILERON_AIRE | 0.05523 | 0.02 | 0.02 | 0.12 | butée |
| AILERON_PROF | 0.1058 | 0.06706 | 0.05 | 0.15 |  |
| LEST | 6.866 | 6.141 | 0 | 10 |  |

| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.13 | >= 3.00 | +0.13 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.47 | >= 0.00 | +1.47 cm |
| GM0 (KG+1cm) | 17.38 | >= 3.00 | +14.38 cm |
| aire GZ 0-60° | 69.77 | >= 15.00 | +54.77 mm.rad |
| gîte sous 10 m/s | 10.69 | <= 12.00 | +1.31 ° |
| gîte sous 7 m/s | 4.67 | <= 5.00 | +0.33 ° |
| franc-bord | 8.12 | >= 8.00 | +0.12 cm |
| immersion des tuyères | 3.71 | >= 0.00 | +3.71 cm |
| vitesse utile, travers 10 m/s | 0.97 | >= 0.30 | +0.67 m/s |
| assiette au repos | 0.82 | <= 5.00 | +4.18 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 9.01 | >= 0.00 | +9.01 cm |
| contact - gîte moyenne | 6.71 | >= 2.00 | +4.71 ° |
