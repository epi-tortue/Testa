# 7. Hypothèses et limites

[Sommaire](README.md) · Précédent : [6. Recommandation](06-recommandation.md)

<!-- auto:entete2 -->
> **Phase 1** : calculé le 2026-12-02 01:23, commit `1be45ba`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
>
> **Phase 2 (fin)** : calculé le 2026-12-02 04:10, commit `3a56ac9`.
<!-- fin -->

## Ce qui est calculé, estimé, ou à vérifier

| Nature | Exemples |
|---|---|
| **Calculé** (géométrie exacte, physique sûre) | volumes, centres de carène, courbes GZ, angles d'inondation, aires de panneaux, silhouette, masse des mousses, LOA |
| **Estimé** (modèle simple, coefficients sans mesure) | traînée des appendices, Cd de fardage, dérive, ombrage, masses surfaciques, terme de vague, vent apparent, production solaire |
| **À vérifier sur maquette** | redressement réel avec vagues et dynamique, remplissage des ailes, eau embarquée en mouvement, position de G, tenue de cap |

## Toutes les hypothèses numériques

Le tableau est extrait automatiquement de `coque/params.py`. La colonne commentaire dit d'où vient la valeur.
`[cdc]` = cahier des charges de cette étude ; `[à caler]` = estimation sans mesure.

<!-- auto:hypotheses -->
| Paramètre | Valeur | Commentaire (source ou « à caler ») |
|---|---:|---|
| `RHO_EAU` | 1025 | eau de mer [kg/m3] |
| `RHO_AIR` | 1.225 | air [kg/m3] |
| `NU_EAU` | 1.19e-06 | viscosité cinématique eau de mer ~15 °C [m2/s] |
| `LOA_MAX` | 2.4 | longueur hors-tout maximale (règlement) [m] |
| `B_HORS_TOUT_MAX` | 0.8 | largeur hors-tout ailes comprises (S1) [m] |
| `RHO_MOUSSE` | 45 | âme mousse rigide PIR/PU [kg/m3] |
| `RHO_STRATIFIE` | 1600 | stratifié verre/époxy [kg/m3] |
| `EP_STRATIFIE` | 0.003 | épaisseur stratifié de coque [m] |
| `EP_MOUSSE` | 0.02 | épaisseur âme mousse de coque [m] |
| `M_SURF_COQUE` | 5.7 | [kg/m2] ≈ 5,7 |
| `M_SURF_AILE` | 2.5 | caisson d'aile : peau verre légère + âme [kg/m2] |
| `M_SURF_SOLAIRE` | 2 | panneaux souples + câblage, par m² de pont [kg/m2] |
| `M_BATTERIES` | 8 | pack LiFePO4 (~480 Wh + marge) [kg] |
| `M_MOTEUR` | 1.5 | moteur brushless + pod [kg] |
| `M_ELECTRONIQUE` | 2 | calculateur, capteurs, Iridium, AIS [kg] |
| `M_DIVERS` | 1.5 | câblage, fixations, étanchéité, marge [kg] |
| `MARGE_KG` | 0.01 | marge sur la hauteur du centre de gravité [m] |
| `FRANC_BORD_MINI` | 0.08 | franc-bord mini au repos (réserve) [m] |
| `MARGE_GZ_MIN` | 0.03 | GZ >= 3 cm sur [90°,170°] ailes inondées [m] |
| `GM0_MIN` | 0.03 | stabilité initiale mini (état réel, ailes sèches) [m] |
| `PLAGE_GZ_MIN` | (90.0, 170.0) | plage d'angles où la marge s'applique [°] |
| `PHI_INONDATION_MIN` | 25 | gîte mini avant immersion des trous de l'aile basse [°] |
| `CD_FARDAGE` | 1.1 | Cd de plaque plane (œuvres mortes + plateau) [-] |
| `VENT_MOYEN` | 7 | vent vrai moyen Atlantique N. -> gîte moyenne, |
| `VENT_GITE` | 10 | vent de calcul (~20 nds, la moitié du temps) [m/s] |
| `GITE_VENT_MAX` | 12 | gîte statique maxi sous VENT_GITE [°] |
| `MARGE_INOND_VENT` | 5 | l'aile basse reste hors d'eau sous VENT_GITE |
| `GITE_MOYENNE_MAX` | 5 | gîte statique maxi sous VENT_MOYEN [°] |
| `MARGE_CONTACT_AILE` | 2 | l'aile basse touche l'eau au plus tôt à |
| `AIRE_GZ_MIN` | 0.015 | aire sous GZ_robuste de 0 à PHI_AIRE (énergie |
| `PHI_AIRE` | 60 | borne de l'aire dynamique [°] |
| `PROFONDEUR_TROU_MIN` | 0.02 | immersion mini des trous à chaque équilibre stable |
| `PHI_PIEGE_MIN` | 90 | début de la plage examinée [°] |
| `PENALITE_FILTRE` | 3000 | surcoût fixe d'un rejet par le filtre rapide [points] |
| `SOLAIRE_WH_M2_JOUR` | 615 | production moyenne par m² de panneau et par jour |
| `TAUX_COUVERTURE` | 0.85 | fraction du pont réellement couverte de cellules [-] |
| `V_CROISIERE` | 1 | vitesse de référence du bilan énergie [m/s] |
| `RENDEMENT_PROP` | 0.5 | hélice + interaction coque [-] |
| `RENDEMENT_CHAINE` | 0.85 | moteur + variateur + réducteur [-] |
| `VENT_APPARENT` | 2 | vent apparent moyen pour la traînée aérienne [m/s] |
| `CD_AIR` | 0.8 | coefficient de traînée aérienne des œuvres mortes [-] |
| `AILE_X0_FRAC` | 0.13 | début des ailes, fraction de L depuis l'étrave [-] |
| `AILE_X1_FRAC` | 0.98 | fin des ailes [-] |
| `TROUS_Z_FRAC` | 1 | hauteur des trous sur la face extérieure de l'aile : |
| `AILE_JEU` | 0.002 | jeu coque/aile pour éviter tout chevauchement [m] |
| `PAS_GZ_OPTIM` | 10 | pas de la courbe GZ pendant l'optimisation [°] |
| `PAS_GZ_RAPPORT` | 5 | pas pour les rapports / tracés [°] |
| `PHI_GM0` | 2 | gîte de mesure de GM0, hors grille GZ [°] |
| `MARGE_GRILLE` | 0.002 | surcote des seuils GZ/GM0 quand pas > PAS_GZ_RAPPORT [m] |
| `N_BISSECT_INOND` | 3 | affinage par bissection de l'angle d'inondation |
| `ECART_MOTEURS` | 0.3 | entraxe des tuyères [à caler] [m] |
| `TUYERE_DIAMETRE` | 0.1 | ordre de grandeur T200 [à caler sur la pièce] [m] |
| `TUYERE_LONGUEUR` | 0.11 | idem [à caler sur la pièce] [m] |
| `TUYERE_X_FRAC` | 0.88 | même abscisse que le moteur de masses.py [-] |
| `TUYERE_PROFONDEUR` | 0.09 | axe sous la quille locale : rayon + 4 cm [à caler] [m] |
| `M_TUYERE` | 1 | propulseur + support + câble, l'unité [à caler] [kg] |
| `SUPPORT_CORDE` | 0.05 | support profilé [à caler] [m] |
| `SUPPORT_EPAISSEUR` | 0.012 | [à caler] [m] |
| `TUYERE_EP_ANNEAU` | 0.008 | épaisseur frontale de l'anneau [à caler] [m] |
| `TUYERE_D_MOYEU` | 0.035 | moyeu [à caler] [m] |
| `CD_FORME_TUYERE` | 0.2 | traînée de forme, aire frontale anneau + moyeu [à caler] |
| `CD_FORME_SUPPORT` | 0.1 | traînée de forme, aire frontale du support [à caler] |
| `CD_FORME_QUILLON` | 0.05 | traînée de forme, aire frontale du quillon [à caler] |
| `AILERON_SURFACE` | 0 | dérives fixes : aucune dans la propulsion commune [m2] |
| `FACTEUR_TRAINEE_APPENDICES` | 1 | multiplicateur (étude de sensibilité) [-] |
| `GITE_IMMERSION_MOTEURS` | 15 | haut des tuyères immergé jusque-là [cdc : 15-20] [°] |
| `ANTENNES_AIRE` | 0.02 | surface latérale des antennes [à caler] [m2] |
| `ANTENNES_Z` | 0.25 | centre au-dessus du pont [à caler] [m] |
| `CD_DERIVE` | 1 | traînée transversale de la carène (plaque) [à caler] |
| `K_FORCE_LATERALE` | 5 | 40 N de trop = 200 points = 1 cm de GZ manquant [à caler] [points/N] |
| `RESERVE_ANTENNES_LOA` | 0.03 | longueur réservée à ce qui dépasse [à caler] [m] |
| `B_HORS_TOUT_MAX_PLATEAUX` | 0.9 | concepts à plateaux [cdc : ~0,90] [m] |
| `ASSIETTE_MAX` | 5 | assiette au repos ; le modèle R0 ne la borne pas, or un |
| `RHO_MOUSSE_CRETE` | 45 | même mousse que l'âme de coque [kg/m3] |
| `M_SURF_PEAU_CRETE` | 1.6 | peau de 1 mm [à caler] [kg/m2] |
| `CRETE_DEPOUILLE` | 0.85 | largeur du dessus / largeur de base [à caler] [-] |
| `CRETE_RAMPE` | 0.2 | longueur du biseau à chaque bout [à caler] [m] |
| `CRETE_RAMPE_FRAC` | 0.35 | hauteur en bout de biseau / hauteur [à caler] [-] |
| `EP_PLATEAU` | 0.018 | [cdc : 15-20 mm] [m] |
| `QUILLON_LONGUEUR` | 0.5 | loge 2 blocs en file (0,36 m) + pointes [à caler] [m] |
| `QUILLON_LARGEUR` | 0.1 | bloc de 77 mm + parois [à caler] [m] |
| `QUILLON_ELANCEMENT` | 0.12 | recul du bord d'attaque sur la profondeur [à caler] [m] |
| `QUILLON_Z_BATTERIE` | 0.094 | CG batteries au-dessus du dessous du quillon : bloc de 167 mm |
| `R0_N_TROUS, R0_DIAMETRE` | 12, 0.008 | trous du modèle R0 (ailes.temps_vidange_s) [-, m] |
| `C3_N_FENTES` | 8 | fentes par aile [à caler] |
| `C3_FENTE_LARGEUR` | 0.02 | [cdc : >= 15-25 mm] [m] |
| `C3_FENTE_LONGUEUR` | 0.1 | [à caler] [m] |
| `C3_N_EVENTS, C3_EVENT_DIAMETRE` | 4, 0.02 | évents dédiés par aile [à caler] [-, m] |
| `C3_RETRAIT_FENTE` | 0.015 | fente en retrait du bord intérieur de l'aile [à caler] [m] |
| `CD_ORIFICE` | 0.6 | même valeur que ailes.temps_vidange_s [-] |
| `CROISSANCE_ANATIFES` | 0.001 | [cdc : environ 1 mm/jour] [m/jour] |
| `OMBRAGE` | 1 | 1 = perte de vue du ciel par la crête / le dôme (ciel isotrope, |
| `EAU_D3, EAU_D4` | 0.1, 0.25 | fraction du volume scellé [cdc] |
| `FOULING_FRAC` | 0.05 | D5, D6 [cdc] |
| `DECALAGE_LEST` | 0.03 | D7 [cdc] [m] |
| `EAU_PONT_CLOISONNE` | False | D3/D4 du pont intérieur : False = l'eau court dans toute la coque |
| `ANGLE_DROIT` | 20 | un cas dissymétrique (D2, D7, D8...) laisse une gîte permanente : |
| `PENALITE_CAS_DEGRADE` | 300 | par cas en échec, plus 200 points par cm de GZ manquant : |
| `MARGE_MAILLAGE` | 0.001 | surcote des critères GZ et longueurs sur le maillage rapide [m] |
| `MARGE_MAILLAGE_DEG` | 0.1 | surcote des critères d'angle [°] |
| `MARGE_LARGEUR_RAPIDE` | 0.008 | le maillage complet mesure jusqu'à 5 mm de plus en largeur que le |
<!-- fin -->

## Étude de sensibilité

Chaque coque est **figée**, puis réévaluée (maillage complet, tous les cas dégradés) en changeant une seule
hypothèse à la fois. On regarde deux choses :

- le score bouge-t-il ?
- surtout, le **classement** change-t-il, et un concept perd-il son statut « GO et tous les cas tenus » ?

Un rond est un concept qui reste GO et tient tous les cas ; une croix, un concept qui perd au moins un critère.
Les coques ne sont pas réoptimisées : une croix dit que la marge de la coque actuelle ne suffit pas, pas que le
concept est impossible.

### Candidats de la phase 1 (tous les concepts)

![Sensibilité, phase 1](img/sensibilite_phase1.png)

<!-- auto:sens_phase1 -->
| Hypothèse | R0 | C3 | C4 | C2 | C1 | C1-court | C1-bas | C5 | Ordre (GO et tous cas tenus) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| base | 233 | 225 (6 éch.) | 217 (1 éch.) | 211 | 270 (1 éch.) | 239 (1 éch.) | 270 (1 éch.) | 233 (1 éch.) | R0 > C2 |
| panneaux ×0,5 (1 kg/m²) | 235 | 227 (5 éch.) | 219 (1 éch.) | 214 | 272 (1 éch.) | 241 (1 éch.) | 272 (1 éch.) | 235 (1 éch.) | R0 > C2 |
| panneaux ×1,5 (3 kg/m²) | 230 (NO-GO) | 223 (NO-GO) | 215 (NO-GO) | 208 (NO-GO) | 267 (NO-GO) | 237 (NO-GO) | 267 (NO-GO) | 231 (NO-GO) | aucun |
| traînée appendices ×0,5 | 268 | 259 (6 éch.) | 249 (1 éch.) | 242 | 322 (1 éch.) | 288 (1 éch.) | 323 (1 éch.) | 295 (1 éch.) | R0 > C2 |
| traînée appendices ×2 | 184 | 178 (6 éch.) | 173 (1 éch.) | 167 | 203 (1 éch.) | 178 (1 éch.) | 203 (1 éch.) | 164 (1 éch.) | R0 > C2 |
| mousse crête 30 kg/m³ | 233 | 225 (6 éch.) | 217 (1 éch.) | 211 | 272 (1 éch.) | 240 (1 éch.) | 272 (1 éch.) | 234 (1 éch.) | R0 > C2 |
| mousse crête 80 kg/m³ | 233 | 225 (6 éch.) | 217 (1 éch.) | 211 | 265 (NO-GO) | 236 (NO-GO) | 265 (NO-GO) | 229 (NO-GO) | R0 > C2 |
| peau de crête ×2 | 233 | 225 (6 éch.) | 217 (1 éch.) | 211 | 265 (NO-GO) | 236 (NO-GO) | 265 (NO-GO) | 229 (NO-GO) | R0 > C2 |
| plateaux ×1,5 | 233 | 225 (6 éch.) | 217 (1 éch.) | 211 | 267 (NO-GO) | 237 (NO-GO) | 267 (NO-GO) | 231 (NO-GO) | R0 > C2 |
| vent apparent 0 m/s | 276 | 270 (6 éch.) | 262 (1 éch.) | 257 | 302 (1 éch.) | 269 (1 éch.) | 300 (1 éch.) | 256 (1 éch.) | R0 > C2 |
| vent apparent 5 m/s | 152 | 143 (6 éch.) | 137 (1 éch.) | 130 | 198 (1 éch.) | 172 (1 éch.) | 201 (1 éch.) | 178 (1 éch.) | R0 > C2 |
| Cd fardage 0,8 | 233 | 225 (6 éch.) | 217 (1 éch.) | 211 | 270 (1 éch.) | 239 (1 éch.) | 270 (1 éch.) | 233 (1 éch.) | R0 > C2 |
| Cd fardage 1,4 | 232 (NO-GO) | 224 (NO-GO) | 216 (NO-GO) | 210 (NO-GO) | 269 (NO-GO) | 238 (NO-GO) | 269 (NO-GO) | 233 (NO-GO) | aucun |
| sans ombrage | 243 | 234 (6 éch.) | 225 (1 éch.) | 211 | 317 (1 éch.) | 303 (1 éch.) | 319 (1 éch.) | 278 (1 éch.) | R0 > C2 |
| eau cloisonnée sous le dôme (D3/D4) | 233 (2 éch.) | 225 (6 éch.) | 217 (2 éch.) | 211 (2 éch.) | 270 (1 éch.) | 239 (1 éch.) | 270 (1 éch.) | 233 (1 éch.) | aucun |
| KG + 2 cm au lieu de 1 | 233 (NO-GO) | 225 (NO-GO) | 217 (NO-GO) | 210 (NO-GO) | 270 (NO-GO) | 239 (NO-GO) | 270 (NO-GO) | 233 (NO-GO) | aucun |
<!-- fin -->

### Coques optimisées (phase 2)

![Sensibilité, phase 2](img/sensibilite_phase2.png)

<!-- auto:sens_phase2 -->
| Hypothèse | R0 | C3 | C4 | C2 | C1 | C1-court | C1-bas | C5 | Ordre (GO et tous cas tenus) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| base | 171 | 159 | 154 | 134 | 190 | 194 | 211 | 179 | C1-bas > C1-court > C1 > C5 > R0 > C3 > C4 > C2 |
| panneaux ×0,5 (1 kg/m²) | 173 | 161 | 155 | 135 | 191 | 195 | 213 | 180 | C1-bas > C1-court > C1 > C5 > R0 > C3 > C4 > C2 |
| panneaux ×1,5 (3 kg/m²) | 169 (NO-GO) | 157 (NO-GO) | 152 (NO-GO) | 133 (NO-GO) | 188 | 193 | 209 (NO-GO) | 177 (NO-GO) | C1-court > C1 |
| traînée appendices ×0,5 | 200 | 188 | 181 | 154 | 225 | 230 | 252 | 226 | C1-bas > C1-court > C5 > C1 > R0 > C3 > C4 > C2 |
| traînée appendices ×2 | 133 | 122 | 118 | 106 | 145 | 148 | 159 | 126 | C1-bas > C1-court > C1 > R0 > C5 > C3 > C4 > C2 |
| mousse crête 30 kg/m³ | 171 | 159 | 154 | 134 | 192 | 195 | 213 | 180 | C1-bas > C1-court > C1 > C5 > R0 > C3 > C4 > C2 |
| mousse crête 80 kg/m³ | 171 | 159 | 154 | 134 | 186 (NO-GO) | 191 (1 éch.) | 206 (NO-GO) | 175 (NO-GO) | R0 > C3 > C4 > C2 |
| peau de crête ×2 | 171 | 159 | 154 | 134 | 186 (NO-GO) | 192 (1 éch.) | 207 (NO-GO) | 175 (NO-GO) | R0 > C3 > C4 > C2 |
| plateaux ×1,5 | 171 | 159 | 154 | 134 | 188 | 193 | 209 (NO-GO) | 178 | C1-court > C1 > C5 > R0 > C3 > C4 > C2 |
| vent apparent 0 m/s | 199 | 185 | 178 | 167 | 215 | 224 | 235 | 200 | C1-bas > C1-court > C1 > C5 > R0 > C3 > C4 > C2 |
| vent apparent 5 m/s | 116 | 108 | 105 | 80 | 136 | 133 | 156 | 132 | C1-bas > C1 > C1-court > C5 > R0 > C3 > C4 > C2 |
| Cd fardage 0,8 | 172 | 159 | 154 | 134 | 190 | 194 | 211 | 179 | C1-bas > C1-court > C1 > C5 > R0 > C3 > C4 > C2 |
| Cd fardage 1,4 | 171 (NO-GO) | 159 (NO-GO) | 153 (NO-GO) | 134 (NO-GO) | 189 (NO-GO) | 193 (NO-GO) | 211 (NO-GO) | 178 (NO-GO) | aucun |
| sans ombrage | 180 | 166 | 161 | 134 | 226 | 243 | 248 | 209 | C1-bas > C1-court > C1 > C5 > R0 > C3 > C4 > C2 |
| eau cloisonnée sous le dôme (D3/D4) | 171 (1 éch.) | 159 (1 éch.) | 154 (1 éch.) | 134 (2 éch.) | 190 | 194 | 211 | 179 | C1-bas > C1-court > C1 > C5 |
| KG + 2 cm au lieu de 1 | 171 (NO-GO) | 159 (NO-GO) | 154 (NO-GO) | 134 (NO-GO) | 190 (NO-GO) | 194 (1 éch.) | 211 (NO-GO) | 179 (1 éch.) | aucun |
<!-- fin -->

### Ce qu'il faut en retenir

- **Le classement par le score ne change sous aucune hypothèse testée** pour les coques optimisées : C1-bas
  reste devant. Seuls l'ordre de C1 et C1-court et la place de R0 et C5 bougent avec la traînée des appendices
  et l'ombrage.
- **La traînée des appendices** change tous les scores de −25 % (traînée doublée) à +20 % (traînée divisée par deux) : c'est le coefficient le plus influent
  sur la valeur absolue du score, mais il touche tous les concepts pareil (même propulsion).
- **L'ombrage** pèse sur les crêtes : sans ombrage, C1-bas passerait de 211 à 248. Le modèle d'ombrage (ciel
  uniforme, section du maître-bau) est une estimation à vérifier.
- **L'eau d'une voie d'eau qui reste sous le dôme** (au lieu de courir dans la coque) suffit à faire échouer
  D3 ou D4 aux quatre concepts à dôme (R0, C3, C4, C2). Les concepts à crête, dont le dôme est minuscule
  (13 à 28 L), ne bougent pas. C'est l'argument le plus fort pour la crête : son redressement ne dépend pas de
  l'endroit où va l'eau embarquée.
- **Une crête plus lourde** (mousse de 80 kg/m³ au lieu de 45, ou peau deux fois plus lourde) fait perdre un
  critère aux quatre concepts à crête. Il faut peser une éprouvette de crête avant de construire.
- **Des panneaux à 3 kg/m², un Cd de fardage de 1,4, ou G 2 cm plus haut** font perdre un critère à presque tous
  les concepts. Ce n'est pas un défaut d'un concept : les optimums sont tous calés au seuil de ces critères (gîte
  sous le vent, GZ minimal, franc-bord). Le jour où l'une de ces valeurs est mesurée, il faut réoptimiser.
- Croix ne veut pas dire impossible : la coque est figée. Réoptimisée avec la nouvelle hypothèse, elle trouverait
  sans doute une autre forme GO.

Deux hypothèses nouvelles ne figurent pas dans le tableau automatique, car elles sont calculées ou lues dans
l'environnement :

- `M_SURF_PLATEAU` = 18 mm de mousse à 45 kg/m³ plus deux peaux de 0,5 mm (2,41 kg/m², à caler) ;
- `SEUIL_FORCE_LATERALE` = 40 N (à caler ; variable d'environnement `TESTA_SEUIL_FORCE` pour l'étude du seuil).

## Limites du modèle

Voir aussi [2. Méthode](02-methode.md#ce-que-le-modèle-ignore).

- **Eau calme, quasi statique.** Tous les verdicts portent sur des courbes GZ statiques. Un redressement réel
  dépend de l'inertie, de l'amortissement et surtout des vagues.
- **Propulsion commune.** Les tuyères ont la même position relative partout (0,88 L, 9 cm sous la quille
  locale). Leur traînée de forme est forfaitaire.
- **Maillage allégé pendant la recherche.** Seuils surcotés, résultats revalidés sur le maillage complet.
  Entre les deux maillages, la largeur hors-tout diffère jusqu'à 5 mm (voir le journal de nuit).
- **Masses.** Batteries, électronique et lest aux mêmes positions que dans `masses.py`. L'aménagement réel
  (logement des batteries dans un V de fond) n'est pas vérifié ici. Le travail en cours sur ce sujet, dans
  l'arbre local non commité, n'a pas été intégré.
- **Un seul vent de calcul** pour la gîte (7 et 10 m/s de travers) et pour la force latérale.
- **Bornes.** Beaucoup de variables finissent en butée (longueur maximale, lest maximal, bombé). Les optimums
  sont donc en partie dessinés par les bornes : il faut regarder les tableaux de butées avant de tirer des
  conclusions.
