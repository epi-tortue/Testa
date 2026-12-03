# C1 : version nominale, version robuste, cotes arrondies

Hypothèses **prudentes**, toutes à la fois : G 2 cm plus haut que prévu (`MARGE_KG` = 2 cm au lieu de 1), panneaux à 3 kg/m² (au lieu de 2), crête 20 % plus lourde (mousse et peau), Cd de fardage 1,4 (au lieu de 1,1). La **version robuste** est l'optimum de C1 réaffiné sous ces hypothèses, depuis l'optimum nominal. Chaque version est évaluée sous les deux jeux d'hypothèses ; « écart » = score pénalisé sous hypothèses nominales, comparé à l'optimum nominal.

| Grandeur | Optimum nominal | Nominal arrondi | Version robuste | Robuste arrondie | Sans tumblehome (FLARE ≥ 0) |
|---|---:|---:|---:|---:|---:|
| Score pénalisé, hypothèses nominales | 213.7 | 209.9 | 145.9 | 140.2 | 212.0 |
| Écart à l'optimum nominal | +0.0 (+0.0 %) | -3.8 (-1.8 %) | -67.8 (-31.7 %) | -73.5 (-34.4 %) | -1.7 (-0.8 %) |
| Score Testa brut, nominales | 248.2 | 245.7 | 207.2 | 203.9 | 247.4 |
| Tout tenu, hypothèses nominales | **oui** | **oui** | **oui** | **oui** | **oui** |
| Score pénalisé, hypothèses prudentes | -231.7 | -200.0 | 144.5 | 138.8 | -229.0 |
| Tout tenu, hypothèses prudentes | non (GZ_min [90°,170°] (KG+1cm) ; gîte sous 10 m/s ; gîte sous 7 m/s ; franc-bord) | non (GZ_min [90°,170°] (KG+1cm) ; gîte sous 10 m/s ; gîte sous 7 m/s ; franc-bord) | **oui** | **oui** | non (GZ_min [90°,170°] (KG+1cm) ; gîte sous 10 m/s ; gîte sous 7 m/s ; franc-bord) |
| GZ min 90-170° (cm), nominales / prudentes | 3.12 / 1.61 | 3.12 / 1.67 | 3.51 / 3.13 | 3.52 / 3.15 | 3.13 / 1.63 |
| GZ min 0-180° (cm), nominales / prudentes | 1.43 / 1.22 | 1.46 / 1.24 | 1.70 / 1.48 | 1.72 / 1.49 | 1.43 / 1.21 |
| Gîte 10 m/s (°), nominales / prudentes | 10.7 / 16.3 | 10.6 / 16.2 | 6.9 / 10.8 | 6.9 / 10.8 | 10.7 / 16.0 |
| Gîte 7 m/s (°), nominales / prudentes | 4.62 / 6.47 | 4.44 / 6.28 | 3.07 / 4.59 | 3.07 / 4.59 | 4.64 / 6.58 |
| Franc-bord (cm), nominales / prudentes | 8.10 / 7.75 | 8.20 / 7.84 | 8.46 / 8.12 | 8.50 / 8.16 | 8.10 / 7.74 |
| V utile travers 10 m/s (m/s) | 0.93 | 0.93 | 0.83 | 0.82 | 0.93 |
| Pénalité vent (pts), nominales | 34.5 | 35.7 | 61.2 | 63.7 | 35.5 |
| Masse (kg), nominales | 50.3 | 50.3 | 50.7 | 50.8 | 50.7 |
| KG (cm), nominales | 16.0 | 16.0 | 15.2 | 15.2 | 16.3 |
| LOA (m) | 2.380 | 2.379 | 2.379 | 2.378 | 2.380 |
| Largeur hors-tout (m) | 0.896 | 0.890 | 0.895 | 0.890 | 0.896 |

Cotes :

| Variable | Optimum nominal | Nominal arrondi | Version robuste | Robuste arrondie | Sans tumblehome (FLARE ≥ 0) |
|---|---:|---:|---:|---:|---:|
| `L_COQUE` | 2.3500 | 2.3490 | 2.3487 | 2.3480 | 2.3500 |
| `B_MAX` | 0.4621 | 0.4620 | 0.4759 | 0.4760 | 0.4934 |
| `CREUX` | 0.2152 | 0.2150 | 0.2083 | 0.2080 | 0.2180 |
| `DEADRISE` | 26.4606 | 26.0000 | 24.2707 | 24.0000 | 26.7499 |
| `FLARE` | -9.6409 | -10.0000 | -9.6489 | -10.0000 | 1.4868 |
| `F_BOUCHAIN` | 0.2260 | 0.2300 | 0.0519 | 0.0500 | 0.1828 |
| `W_BOUCHAIN` | 2.0279 | 2.0300 | 2.4906 | 2.4900 | 2.5498 |
| `X_MAITRE` | 0.6360 | 0.6360 | 0.6887 | 0.6887 | 0.6221 |
| `REMPL_AV` | 0.4209 | 0.4200 | 0.5218 | 0.5200 | 0.5780 |
| `REMPL_AR` | 0.8854 | 0.8900 | 0.8799 | 0.8800 | 0.8439 |
| `B_ETRAVE` | 0.0212 | 0.0216 | 0.2862 | 0.2857 | 0.0900 |
| `B_TABLEAU` | 0.3748 | 0.3745 | 0.4405 | 0.4412 | 0.5743 |
| `ROCKER_AV` | 0.1342 | 0.1340 | 0.1384 | 0.1380 | 0.1373 |
| `ROCKER_AR` | 0.0668 | 0.0670 | 0.0064 | 0.0060 | 0.0819 |
| `HAUTEUR_BOMBE` | 0.0300 | 0.0300 | 0.0300 | 0.0300 | 0.0300 |
| `CRETE_LARGEUR` | 0.2140 | 0.2200 | 0.2854 | 0.2900 | 0.2168 |
| `CRETE_HAUTEUR` | 0.2330 | 0.2300 | 0.2463 | 0.2500 | 0.2327 |
| `CRETE_LONGUEUR` | 2.1996 | 2.2000 | 1.7128 | 1.7100 | 2.1987 |
| `CRETE_X` | 0.5371 | 0.5364 | 0.6042 | 0.6048 | 0.6500 |
| `CRETE_RELEVE` | 0.0000 | 0.0000 | 0.0014 | 0.0000 | 0.0002 |
| `PLATEAUX_LARGEUR` | 0.8960 | 0.8900 | 0.8948 | 0.8900 | 0.8959 |
| `AILERON_AIRE` | 0.0200 | 0.0200 | 0.0201 | 0.0200 | 0.0200 |
| `AILERON_PROF` | 0.0530 | 0.0530 | 0.1401 | 0.1400 | 0.0500 |
| `LEST` | 9.9204 | 9.9000 | 9.9984 | 10.0000 | 9.9571 |
