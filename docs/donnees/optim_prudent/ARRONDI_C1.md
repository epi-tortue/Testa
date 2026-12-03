# Cotes constructibles : C1 arrondi

Optimum de `optim_prudent`, arrondi : coque au mm, angles au degré, crête et plateaux au cm, coefficients de forme au centième, lest au 100 g. Les cotes bornées par une règle (longueur de coque, largeur des plateaux) sont arrondies vers le bas. Revalidé sur le maillage complet, au pas de 5°, dans tous les cas dégradés.

Arrondi d'abord au plus proche ; si la coque ne tient plus tout, le sens d'arrondi d'une variable à la fois est basculé (celle qui rapporte le plus), jusqu'à ce qu'elle tienne tout.


| Variable | Optimum | Arrondi | Écart |
|---|---:|---:|---:|
| `L_COQUE` | 2.3487 | 2.3480 | -0.0007 |
| `B_MAX` | 0.4759 | 0.4760 | +0.0001 |
| `CREUX` | 0.2083 | 0.2080 | -0.0003 |
| `DEADRISE` | 24.2707 | 24.0000 | -0.2707 |
| `FLARE` | -9.6489 | -10.0000 | -0.3511 |
| `F_BOUCHAIN` | 0.0519 | 0.0500 | -0.0019 |
| `W_BOUCHAIN` | 2.4906 | 2.4900 | -0.0006 |
| `X_MAITRE` | 0.6887 | 0.6887 | +0.0000 |
| `REMPL_AV` | 0.5218 | 0.5200 | -0.0018 |
| `REMPL_AR` | 0.8799 | 0.8800 | +0.0001 |
| `B_ETRAVE` | 0.2862 | 0.2857 | -0.0005 |
| `B_TABLEAU` | 0.4405 | 0.4412 | +0.0007 |
| `ROCKER_AV` | 0.1384 | 0.1380 | -0.0004 |
| `ROCKER_AR` | 0.0064 | 0.0060 | -0.0004 |
| `HAUTEUR_BOMBE` | 0.0300 | 0.0300 | -0.0000 |
| `CRETE_LARGEUR` | 0.2854 | 0.2900 | +0.0046 |
| `CRETE_HAUTEUR` | 0.2463 | 0.2500 | +0.0037 |
| `CRETE_LONGUEUR` | 1.7128 | 1.7100 | -0.0028 |
| `CRETE_X` | 0.6042 | 0.6048 | +0.0006 |
| `CRETE_RELEVE` | 0.0014 | 0.0000 | -0.0014 |
| `PLATEAUX_LARGEUR` | 0.8948 | 0.8900 | -0.0048 |
| `AILERON_AIRE` | 0.0201 | 0.0200 | -0.0001 |
| `AILERON_PROF` | 0.1401 | 0.1400 | -0.0001 |
| `LEST` | 9.9984 | 10.0000 | +0.0016 |

| Grandeur | Optimum | Arrondi | Seuil |
|---|---:|---:|---|
| GZ_min [90°,170°] (KG+1cm) (cm) | 3.131 | 3.151 | >= 3.000 |
| GZ_min ]0°,180°[ (KG+1cm) (cm) | 1.480 | 1.492 | >= 0.000 |
| GM0 (KG+1cm) (cm) | 17.876 | 17.971 | >= 3.000 |
| aire GZ 0-60° (mm.rad) | 63.030 | 62.392 | >= 15.000 |
| gîte sous 10 m/s (°) | 10.771 | 10.767 | <= 12.000 |
| gîte sous 7 m/s (°) | 4.595 | 4.594 | <= 5.000 |
| franc-bord (cm) | 8.124 | 8.157 | >= 8.000 |
| immersion des tuyères (cm) | 11.431 | 11.398 | >= 0.000 |
| vitesse utile, travers 10 m/s (m/s) | 0.793 | 0.783 | >= 0.300 |
| assiette au repos (°) | 0.248 | 0.251 | <= 5.000 |
| LOA (m) | 2.379 | 2.378 | <= 2.400 |
| largeur hors-tout (m) | 0.895 | 0.890 | <= 0.904 |
| garde des ailes/plateaux (cm) | 9.465 | 9.448 | >= 0.000 |
| contact - gîte moyenne (°) | 7.350 | 7.392 | >= 2.000 |
| Score Testa | 204.3 | 201.0 | |
| Score pénalisé | 144.5 | 138.8 | |
| GO (état intact) | True | True | |
| Tous les cas éliminatoires tenus | True | True | |
| Critères perdus | aucun | aucun | |
| Cas dégradés en échec (D4m, D4mc : tests extrêmes) | D4m, D4mc | D4m, D4mc | |
| Masse (kg) | 53.72 | 53.86 | |
| KG (cm) | 16.18 | 16.24 | |
| LOA (m) | 2.379 | 2.378 | |
| Largeur hors-tout (m) | 0.895 | 0.890 | |
