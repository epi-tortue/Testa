# Phase 1 : scénarios côte à côte

- **strict** : travers 10 m/s et face à 10 m/s éliminatoires, puissance de la journée moyenne / 1,5 ; face à 12 m/s en mauvais mois, pénalité douce.
- **recalibré** : seul le travers 10 m/s (V utile ≥ 0,3 m/s, puissance brute de la journée moyenne, sans marge vagues) est éliminatoire ; le même avec marge, la face à 10 m/s (journée moyenne) et la face à 12 m/s (mauvais mois) sont des pénalités douces proportionnelles à la puissance qui manque.
- **plateaux 1,2 m** : recalibré, plateaux et largeur hors-tout jusqu'à 1,2 m (concepts à crête seulement). **La tenue structurelle des plateaux (chocs de vagues, flexion) n'est pas modélisée.**

| Concept | Scénario | GO | Échecs dégradés | Score | Production (Wh/j) | P brute (W) | P moy./marge (W) | P mauvais mois/marge (W) | P mini travers (W) | P mini face 10 (W) | P mini face 12 (W) | V utile travers (m/s) | Crabe (°) | V fond face 10 (m/s) | V fond face 12 (m/s) | Pénalité vent (pts) | Aileron (m²) | Aileron prof. (cm) | Largeur (m) | Gîte 10 m/s (°) | Raison NO-GO |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R0 | strict | non | 2 | 143 | 483 | 16.9 | 11.2 | 3.6 | 16 | 16 | 28 | 0.00 | - | 0.00 | 0.00 | 46 | 0.020 | 13 | 0.80 | 11.7 | gîte sous 7 m/s ; vitesse utile, travers 10 m/s ; vitesse sur le fond, debout 10 m/s |
| R0 | recalibré | non | 2 | 147 | 492 | 17.3 | 11.5 | 3.7 | 14 | 14 | 25 | 0.56 | 46 | 0.00 | 0.00 | 135 | 0.020 | 14 | 0.81 | 11.8 | gîte sous 7 m/s ; largeur hors-tout |
| C3 | strict | non | 2 | 143 | 480 | 16.7 | 11.2 | 3.6 | 18 | 16 | 27 | 0.00 | - | 0.00 | 0.00 | 45 | 0.020 | 8 | 0.80 | 11.7 | gîte sous 7 m/s ; vitesse utile, travers 10 m/s ; vitesse sur le fond, debout 10 m/s |
| C3 | recalibré | non | 6 | 133 | 469 | 16.3 | 10.9 | 3.4 | 11 | 11 | 19 | 0.67 | 36 | 0.00 | 0.00 | 79 | 0.109 | 5 | 0.78 | 11.6 | GZ_min [90°,170°] (KG+1cm) ; gîte sous 7 m/s |
| C4 | strict | non | 2 | 117 | 386 | 12.8 | 8.6 | 2.4 | 17 | 16 | 28 | 0.00 | - | 0.00 | 0.00 | 49 | 0.029 | 5 | 0.74 | 11.4 | gîte sous 7 m/s ; vitesse utile, travers 10 m/s ; vitesse sur le fond, debout 10 m/s |
| C4 | recalibré | non | 2 | 109 | 414 | 14.0 | 9.3 | 2.8 | 13 | 14 | 24 | 0.46 | 48 | 0.00 | 0.00 | 146 | 0.120 | 5 | 0.71 | 11.9 | gîte sous 7 m/s |
| C2 | strict | non | 2 | 47 | 158 | 3.3 | 2.2 | 0.0 | 13 | 10 | 17 | 0.00 | - | 0.00 | 0.00 | 45 | 0.087 | 11 | 0.44 | 11.2 | vitesse utile, travers 10 m/s ; vitesse sur le fond, debout 10 m/s |
| C2 | recalibré | non | 2 | 20 | 64 | 0.0 | 0.0 | 0.0 | 8 | 8 | 14 | 0.00 | - | 0.00 | 0.00 | 152 | 0.115 | 5 | 0.43 | 10.7 | vitesse utile, travers 10 m/s |
| C1 | strict | oui | 0 | 242 | 732 | 27.3 | 18.2 | 6.6 | 10 | 8 | 14 | 0.73 | 34 | 0.44 | 0.00 | 16 | 0.020 | 5 | 0.90 | 10.7 | - |
| C1 | recalibré | oui | 0 | 229 | 696 | 25.7 | 17.2 | 6.1 | 10 | 9 | 16 | 0.85 | 27 | 0.36 | 0.00 | 50 | 0.021 | 15 | 0.89 | 10.7 | - |
| C1 | recalibré, plateaux 1,2 m | non | 0 | 298 | 965 | 37.0 | 24.7 | 9.4 | 14 | 12 | 20 | 1.00 | 25 | 0.45 | 0.00 | 55 | 0.022 | 8 | 1.19 | 10.4 | gîte sous 7 m/s |
| C1-court | strict | oui | 0 | 213 | 619 | 22.5 | 15.0 | 5.2 | 10 | 9 | 16 | 0.61 | 38 | 0.30 | 0.00 | 22 | 0.020 | 8 | 0.89 | 10.8 | - |
| C1-court | recalibré | oui | 0 | 211 | 618 | 22.5 | 15.0 | 5.2 | 10 | 9 | 16 | 0.85 | 28 | 0.29 | 0.00 | 54 | 0.022 | 6 | 0.90 | 10.8 | - |
| C1-court | recalibré, plateaux 1,2 m | oui | 0 | 241 | 870 | 33.0 | 22.0 | 8.2 | 14 | 12 | 21 | 0.90 | 22 | 0.37 | 0.00 | 64 | 0.109 | 13 | 1.20 | 10.5 | - |
| C1-bas | strict | oui | 0 | 244 | 732 | 27.2 | 18.2 | 6.6 | 10 | 8 | 14 | 0.70 | 35 | 0.44 | 0.00 | 16 | 0.020 | 5 | 0.90 | 10.7 | - |
| C1-bas | recalibré | oui | 0 | 243 | 731 | 27.2 | 18.2 | 6.6 | 10 | 8 | 14 | 0.87 | 28 | 0.44 | 0.00 | 38 | 0.020 | 11 | 0.89 | 10.7 | - |
| C1-bas | recalibré, plateaux 1,2 m | oui | 0 | 265 | 887 | 33.7 | 22.5 | 8.4 | 14 | 11 | 20 | 0.90 | 26 | 0.41 | 0.00 | 57 | 0.050 | 11 | 1.07 | 10.7 | - |
| C5 | strict | oui | 0 | 228 | 736 | 27.4 | 18.3 | 6.6 | 10 | 8 | 14 | 0.70 | 35 | 0.45 | 0.00 | 15 | 0.020 | 8 | 0.90 | 10.7 | - |
| C5 | recalibré | oui | 0 | 208 | 734 | 27.3 | 18.2 | 6.6 | 9 | 7 | 13 | 0.88 | 26 | 0.47 | 0.00 | 30 | 0.055 | 11 | 0.89 | 10.7 | - |
| C5 | recalibré, plateaux 1,2 m | oui | 0 | 267 | 983 | 37.7 | 25.1 | 9.6 | 11 | 10 | 17 | 1.03 | 25 | 0.52 | 0.00 | 38 | 0.035 | 7 | 1.19 | 10.5 | - |
