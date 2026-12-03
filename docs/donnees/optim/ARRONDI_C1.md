# Cotes constructibles : C1 arrondi

Optimum de `optim`, arrondi : coque au mm, angles au degré, crête et plateaux au cm, coefficients de forme au centième, lest au 100 g. Les cotes bornées par une règle (longueur de coque, largeur des plateaux) sont arrondies vers le bas. Revalidé sur le maillage complet, au pas de 5°, dans tous les cas dégradés.

Arrondi d'abord au plus proche ; si la coque ne tient plus tout, le sens d'arrondi d'une variable à la fois est basculé (celle qui rapporte le plus), jusqu'à ce qu'elle tienne tout.

- tour 1 : `CRETE_LARGEUR` arrondi vers le haut -> score pénalisé 209.9, tout tenu

| Variable | Optimum | Arrondi | Écart |
|---|---:|---:|---:|
| `L_COQUE` | 2.3500 | 2.3490 | -0.0010 |
| `B_MAX` | 0.4621 | 0.4620 | -0.0001 |
| `CREUX` | 0.2152 | 0.2150 | -0.0002 |
| `DEADRISE` | 26.4606 | 26.0000 | -0.4606 |
| `FLARE` | -9.6409 | -10.0000 | -0.3591 |
| `F_BOUCHAIN` | 0.2260 | 0.2300 | +0.0040 |
| `W_BOUCHAIN` | 2.0279 | 2.0300 | +0.0021 |
| `X_MAITRE` | 0.6360 | 0.6360 | -0.0000 |
| `REMPL_AV` | 0.4209 | 0.4200 | -0.0009 |
| `REMPL_AR` | 0.8854 | 0.8900 | +0.0046 |
| `B_ETRAVE` | 0.0212 | 0.0216 | +0.0005 |
| `B_TABLEAU` | 0.3748 | 0.3745 | -0.0004 |
| `ROCKER_AV` | 0.1342 | 0.1340 | -0.0002 |
| `ROCKER_AR` | 0.0668 | 0.0670 | +0.0002 |
| `HAUTEUR_BOMBE` | 0.0300 | 0.0300 | -0.0000 |
| `CRETE_LARGEUR` | 0.2140 | 0.2200 | +0.0060 |
| `CRETE_HAUTEUR` | 0.2330 | 0.2300 | -0.0030 |
| `CRETE_LONGUEUR` | 2.1996 | 2.2000 | +0.0004 |
| `CRETE_X` | 0.5371 | 0.5364 | -0.0007 |
| `CRETE_RELEVE` | 0.0000 | 0.0000 | -0.0000 |
| `PLATEAUX_LARGEUR` | 0.8960 | 0.8900 | -0.0060 |
| `AILERON_AIRE` | 0.0200 | 0.0200 | -0.0000 |
| `AILERON_PROF` | 0.0530 | 0.0530 | +0.0000 |
| `LEST` | 9.9204 | 9.9000 | -0.0204 |

| Grandeur | Optimum | Arrondi | Seuil |
|---|---:|---:|---|
| GZ_min [90°,170°] (KG+1cm) (cm) | 3.117 | 3.123 | >= 3.000 |
| GZ_min ]0°,180°[ (KG+1cm) (cm) | 1.433 | 1.459 | >= 0.000 |
| GM0 (KG+1cm) (cm) | 17.300 | 17.583 | >= 3.000 |
| aire GZ 0-60° (mm.rad) | 70.480 | 70.271 | >= 15.000 |
| gîte sous 10 m/s (°) | 10.690 | 10.578 | <= 12.000 |
| gîte sous 7 m/s (°) | 4.623 | 4.436 | <= 5.000 |
| franc-bord (cm) | 8.105 | 8.196 | >= 8.000 |
| immersion des tuyères (cm) | 9.519 | 9.411 | >= 0.000 |
| vitesse utile, travers 10 m/s (m/s) | 0.934 | 0.930 | >= 0.300 |
| assiette au repos (°) | 0.013 | 0.020 | <= 5.000 |
| LOA (m) | 2.380 | 2.379 | <= 2.400 |
| largeur hors-tout (m) | 0.896 | 0.890 | <= 0.904 |
| garde des ailes/plateaux (cm) | 10.629 | 10.648 | >= 0.000 |
| contact - gîte moyenne (°) | 8.724 | 9.021 | >= 2.000 |
| Score Testa | 248.2 | 245.7 | |
| Score pénalisé | 213.7 | 209.9 | |
| GO (état intact) | True | True | |
| Tous les cas éliminatoires tenus | True | True | |
| Critères perdus | aucun | aucun | |
| Cas dégradés en échec (D4m, D4mc : tests extrêmes) | D4m | D4m | |
| Masse (kg) | 50.27 | 50.28 | |
| KG (cm) | 15.98 | 15.96 | |
| LOA (m) | 2.380 | 2.379 | |
| Largeur hors-tout (m) | 0.896 | 0.890 | |
