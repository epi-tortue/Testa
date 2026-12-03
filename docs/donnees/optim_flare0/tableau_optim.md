# Avant / après optimisation

## C1 – Tortue à crête

| Indicateur | Avant | Après |
|---|---:|---:|
| GO | oui | oui |
| Échecs cas dégradés | 0 | 0 |
| GZ max (cm) | 9.9 | 9.6 |
| GZ min 90-170° (cm) | 3.2 | 3.1 |
| AVS (°) | 180 | 180 |
| GM0 (cm) | 16.5 | 17.0 |
| Gîte 7 m/s (°) | 4.6 | 4.6 |
| Gîte 10 m/s (°) | 10.7 | 10.7 |
| Flottaison retournée (m) | 0.21 | 0.21 |
| Panneaux proj. (m²) | 1.62 | 1.68 |
| Production (Wh/j) | 696 | 734 |
| Wh/km | 3.03 | 2.97 |
| Score Testa | 229 | 247 |
| Force lat. 10 m/s (N) | 49 | 51 |
| V utile travers 10 m/s (m/s) | 0.85 | 0.93 |
| Dérive en crabe (°) | 27 | 27 |
| V fond debout 12 m/s (m/s) | 0.00 | 0.00 |
| Pénalité vent (pts) | 50 | 35 |
| P dispo brute, journée moyenne (W) | 25.7 | 27.3 |
| P dispo moyenne / marge vagues (W) | 17.2 | 18.2 |
| P dispo mauvais mois / marge (W) | 6.1 | 6.6 |
| Aileron (m²) | 0.021 | 0.020 |
| Masse (kg) | 49.9 | 50.7 |
| KG (cm) | 15.9 | 16.3 |
| LOA (m) | 2.38 | 2.38 |
| Largeur (m) | 0.89 | 0.90 |
| D3 Eau : 10 % d'un creux, 3 % réparti dans une mousse | OK | OK |
| D4 Volume creux : 25 % d'eau | OK | OK |
| D4m Mousse : 25 % d'eau concentrée (test extrême) | ÉCHEC (alerte) -4.5 cm | ÉCHEC (alerte) -4.6 cm |
| D4mc Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême) | - | OK (alerte) +0.3 cm |
| D5 +5 % de masse sur le pont | OK | OK |
| D6 +5 % de masse sous la coque | OK | OK |
| D7 Lest décalé de 3 cm | OK | OK |
| D8 Un plateau arraché | OK | OK |

| Variable | Avant | Après | Borne mini | Borne maxi | |
|---|---:|---:|---:|---:|---|
| L_COQUE | 2.347 | 2.35 | 1 | 2.35 | butée |
| B_MAX | 0.4942 | 0.4934 | 0.25 | 0.5 |  |
| CREUX | 0.2167 | 0.218 | 0.15 | 0.55 |  |
| DEADRISE | 22.42 | 26.75 | 0 | 45 |  |
| FLARE | -7.213 | 1.487 | 0 | 30 |  |
| F_BOUCHAIN | 0.8865 | 0.1828 | 0.05 | 0.95 |  |
| W_BOUCHAIN | 2.878 | 2.55 | 0.2 | 3 |  |
| X_MAITRE | 0.6717 | 0.6221 | 0.4 | 0.7 |  |
| REMPL_AV | 0.3443 | 0.578 | 0.3 | 0.8 |  |
| REMPL_AR | 0.4018 | 0.8439 | 0.3 | 0.9 |  |
| B_ETRAVE | 0.2889 | 0.09002 | 0.02 | 0.3 |  |
| B_TABLEAU | 0.3394 | 0.5743 | 0.3 | 1 |  |
| ROCKER_AV | 0.1459 | 0.1373 | 0 | 0.15 |  |
| ROCKER_AR | 0.09654 | 0.08188 | 0 | 0.1 |  |
| HAUTEUR_BOMBE | 0.03015 | 0.03001 | 0.03 | 0.2 | butée |
| CRETE_LARGEUR | 0.2188 | 0.2168 | 0.1 | 0.35 |  |
| CRETE_HAUTEUR | 0.2045 | 0.2327 | 0.1 | 0.45 |  |
| CRETE_LONGUEUR | 1.942 | 2.199 | 1.5 | 2.2 | butée |
| CRETE_X | 0.562 | 0.65 | 0.35 | 0.65 | butée |
| CRETE_RELEVE | 0.07222 | 0.0001601 | 0 | 0.15 | butée |
| PLATEAUX_LARGEUR | 0.8921 | 0.8959 | 0.45 | 0.9 | butée |
| AILERON_AIRE | 0.02094 | 0.02003 | 0.02 | 0.12 | butée |
| AILERON_PROF | 0.1481 | 0.05001 | 0.05 | 0.15 | butée |
| LEST | 9.769 | 9.957 | 0 | 10 | butée |

| Contrainte | Valeur | Seuil | Marge |
|---|---:|---:|---:|
| GZ_min [90°,170°] (KG+1cm) | 3.13 | >= 3.00 | +0.13 cm |
| GZ_min ]0°,180°[ (KG+1cm) | 1.43 | >= 0.00 | +1.43 cm |
| GM0 (KG+1cm) | 17.04 | >= 3.00 | +14.04 cm |
| aire GZ 0-60° | 71.80 | >= 15.00 | +56.80 mm.rad |
| gîte sous 10 m/s | 10.71 | <= 12.00 | +1.29 ° |
| gîte sous 7 m/s | 4.64 | <= 5.00 | +0.36 ° |
| franc-bord | 8.10 | >= 8.00 | +0.10 cm |
| immersion des tuyères | 8.78 | >= 0.00 | +8.78 cm |
| vitesse utile, travers 10 m/s | 0.93 | >= 0.30 | +0.63 m/s |
| assiette au repos | 0.09 | <= 5.00 | +4.91 ° |
| LOA | 2.38 | <= 2.40 | +0.02 m |
| largeur hors-tout | 0.90 | <= 0.90 | +0.01 m |
| garde des ailes/plateaux | 10.48 | >= 0.00 | +10.48 cm |
| contact - gîte moyenne | 8.52 | >= 2.00 | +6.52 ° |
