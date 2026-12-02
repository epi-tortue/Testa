# 7. Hypothèses et limites

[Sommaire](README.md) · Précédent : [6. Recommandation](06-recommandation.md)

<!-- auto:entete2 -->
> **Phase 1** : calculé le 2026-12-02 15:45, commit `6dea92e`, graine = 20261202, n_sobol = 8192, budget_affinage = 3200.
>
> **Phase 2 (fin)** : calculé le 2026-12-03 00:16, commit `7c200d0`.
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
| `EP_PAROI_AILE` | 0.0015 | peau verre/époxy des ailes, SANS mousse [m] |
| `M_SURF_AILE` | 2.5 | caisson d'aile : 1,5 mm × 1600 + cloisons [kg/m2] |
| `M_SURF_SOLAIRE` | 2 | panneaux souples + câblage, par m² de pont [kg/m2] |
| `M_BATTERIES` | 8 | pack LiFePO4 (~480 Wh + marge) [kg] |
| `M_MOTEUR` | 1 | T200 (0,43 kg) + embase, pylône, câble : estimé [kg] |
| `Z_MOTEUR` | 0.09 | axe du T200 sous la quille locale (Ø100 + pylône) [m] |
| `M_ELECTRONIQUE` | 2 | calculateur, capteurs, Iridium, AIS [kg] |
| `M_DIVERS` | 1.5 | câblage, fixations, étanchéité, marge [kg] |
| `EP_COQUE` | 0.023 | paroi de coque [m] |
| `N_BATTERIES` | 2 | en file dans l'axe |
| `ELEC_BOITIER` | (0.25, 0.15, 0.1) | boîtier électronique (à confirmer) |
| `JEU_ELEC` | 0.02 | jeu batteries / boîtier [m] |
| `RHO_PLOMB` | 1.134e+04 | [kg/m3] |
| `LEST_LONG_FRAC` | 0.42 | longueur du lest / L [-] |
| `MARGE_KG` | 0.01 | marge sur la hauteur du centre de gravité [m] |
| `FRANC_BORD_MINI` | 0.08 | franc-bord mini au repos (réserve) [m] |
| `MARGE_GZ_MIN` | 0.03 | GZ >= 3 cm sur [90°,170°] ailes inondées [m] |
| `GM0_MIN` | 0.03 | stabilité initiale mini (état réel, ailes sèches) [m] |
| `PLAGE_GZ_MIN` | (90.0, 170.0) | plage d'angles où la marge s'applique [°] |
| `PHI_INONDATION_MIN` | 25 | gîte mini avant immersion des trous de l'aile basse [°] |
| `CD_FARDAGE` | 1.1 | Cd de plaque plane (œuvres mortes + plateau) [-] |
| `FARDAGE_FLANCS` | False | True = compter la face latérale du pont bombé/trapèze dans |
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
| `PONT_DESSUS` | 0.195 | largeur du dessus [m] |
| `PONT_DESSUS_FRAC` | 0.6 | ... limitée à cette fraction de la largeur locale [-] |
| `PONT_PENTE_BORD` | 5 | pente du bombé au bord du dessus [°] |
| `LONG_TRAPPE` | 0.36 | longueur de dessus réservée à la trappe, à |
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
| `FACTEUR_TRAINEE_APPENDICES` | 1 | multiplicateur (étude de sensibilité) [-] |
| `POUSSEE_REF` | 23 | poussée au point fixe d'UN propulseur... [N] |
| `PUISSANCE_REF` | 100 | ... à cette puissance électrique [à caler : ordre de grandeur |
| `AILERON_AIRE_MIN` | 0.02 | surface minimale imposée (tenue de cap dans les vagues) [à caler] [m2] |
| `VARIABLES_AILERON` | {'AILERON_AIRE': (0.02, 0.12), 'AILERON_PROF': (0.05, 0.15)} | surface latérale [m2] |
| `AILERON_REF` | {'AILERON_AIRE': 0.04, 'AILERON_PROF': 0.15} | point de départ |
| `AILERON_FLECHE` | 45 | inclinaison du bord d'attaque [à caler] [°] |
| `AILERON_X_FRAC` | 0.55 | centre de l'aileron / L, en arrière du CG [à caler] [-] |
| `AILERON_EP_REL` | 0.12 | épaisseur relative du profil [à caler] [-] |
| `M_SURF_AILERON` | 6 | masse par m² de surface latérale (stratifié plein |
| `CD_FORME_AILERON` | 0.05 | traînée de forme, aire frontale [à caler] [-] |
| `CL_MAX_AILERON` | 0.9 | décrochage d'une dérive de faible allongement [à caler] [-] |
| `E_OSWALD_AILERON` | 0.9 | [à caler] [-] |
| `GITE_IMMERSION_MOTEURS` | 15 | haut des tuyères immergé jusque-là [cdc : 15-20] [°] |
| `ANTENNES_AIRE` | 0.02 | surface latérale des antennes [à caler] [m2] |
| `ANTENNES_Z` | 0.25 | centre au-dessus du pont [à caler] [m] |
| `CD_DERIVE` | 1 | traînée transversale de la carène (plaque) [à caler] |
| `K_PORTANCE_CARENE` | 1 | portance de la carène en dérive : K × π/2 ρ V² T² × angle |
| `CHARGE_BORD` | 78 | consommation de bord hors propulsion : 114 Wh/j (docs S7) |
| `FACTEUR_MAUVAIS_MOIS` | 0.43 | production d'un mauvais mois / moyenne (octobre, docs S7) [-] |
| `MARGE_VAGUES` | 1.5 | la puissance utile est divisée par ce facteur pour couvrir |
| `VENT_TRAVERS` | 10 | vent de travers de calcul [cdc] [m/s] |
| `V_UTILE_MIN` | 0.3 | vitesse le long de la route, en crabe [cdc] [m/s] |
| `VENT_DEBOUT` | 10 | vitesse sur le fond > 0 face à ce vent [cdc] [m/s] |
| `VENT_DEBOUT_FORT` | 12 | ... et face à celui-ci (mauvais mois) [cdc] [m/s] |
| `K_PUISSANCE_VENT` | 5 | points par W manquant, par critère [à caler] |
| `K_V_UTILE` | 1000 | points par m/s manquant sous V_UTILE_MIN [à caler] |
| `CRABE_MAX` | 60 | angle de crabe maxi [°] |
| `RESERVE_ANTENNES_LOA` | 0.03 | longueur réservée à ce qui dépasse [à caler] [m] |
| `B_HORS_TOUT_MAX_CONCEPTS` | 0.9 | même largeur hors-tout maxi pour TOUS les concepts comparés [m] |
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
| `EAU_D3, EAU_D4` | 0.1, 0.25 | volumes creux : fraction du volume, eau libre [cdc] |
| `EAU_D3_MOUSSE` | 0.03 | volumes en mousse : eau absorbée, répartie dans la mousse, |
| `EAU_D4_MOUSSE` | 0.25 | ... concentrée dans la tranche la plus éloignée du centre de |
| `TRONCONS_CRETE` | 4 | D4mc : crête cloisonnée en N tronçons de même longueur [-] |
| `CLOISONS_CRETE` | 0 | cloisons étanches dans la crête (N tronçons) ; 0 = masse non comptée, |
| `M_SURF_CLOISON_CRETE` | 2.4 | cloison : 1,5 mm de stratifié, collage compris [à caler] [kg/m2] |
| `ALERTE_D4_MOUSSE` | 0.01 | D4m signalé si son GZ minimal robuste passe sous cette marge [m] |
| `FOULING_FRAC` | 0.05 | D5, D6 [cdc] |
| `DECALAGE_LEST` | 0.03 | D7 [cdc] [m] |
| `EAU_PONT_CLOISONNE` | True | D3/D4 du pont intérieur : True = l'eau reste sous le dôme |
| `ANGLE_DROIT` | 20 | un cas dissymétrique (D2, D7, D8...) laisse une gîte permanente : |
| `PENALITE_CAS_DEGRADE` | 300 | par cas en échec, plus 200 points par cm de GZ manquant : |
| `MARGE_MAILLAGE` | 0.001 | surcote des critères GZ et longueurs sur le maillage rapide [m] |
| `MARGE_MAILLAGE_DEG` | 0.1 | surcote des critères d'angle [°] |
| `MARGE_LARGEUR_RAPIDE` | 0.008 | le maillage complet mesure jusqu'à 5 mm de plus en largeur que le |
<!-- fin -->

## Étude de sensibilité

Étude refaite le 2026-12-03 sur les coques finales de la campagne recalibrée : candidats de la phase 1, et
optimums de phase 2 après les départs supplémentaires de C1.

Chaque coque est **figée**, puis réévaluée (maillage complet, tous les cas dégradés) en changeant une seule
hypothèse à la fois. On regarde deux choses :

- le score bouge-t-il ? On donne le **score Testa brut** et le **score pénalisé** (l'objectif des
  optimisations, qui contient les pénalités de vent : c'est lui qui départage C1 et C1-bas) ;
- surtout, le **classement** change-t-il, et un concept perd-il son statut « GO et tous les cas tenus » ?

Un rond est un concept qui reste GO et tient tous les cas ; une croix, un concept qui perd au moins un critère.
Les coques ne sont pas réoptimisées : une croix dit que la marge de la coque actuelle ne suffit pas, pas que le
concept est impossible.

### Candidats de la phase 1 (tous les concepts)

![Sensibilité, phase 1](img/sensibilite_phase1.png)

<!-- auto:sens_phase1 -->
| Hypothèse | R0 | C3 | C4 | C2 | C1 | C1-court | C1-bas | C5 | Ordre (GO et tous cas tenus) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| base | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 229 | 211 | 243 | 208 | C1-bas > C1 > C1-court > C5 |
| panneaux ×0,5 (1 kg/m²) | 189 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 231 | 213 | 245 | 209 | C1-bas > C1 > C1-court > C5 |
| panneaux ×1,5 (3 kg/m²) | 186 (NO-GO) | 139 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 228 (NO-GO) | 209 | 241 (NO-GO) | 207 (NO-GO) | C1-court |
| traînée appendices ×0,5 | 231 (NO-GO) | 173 (NO-GO) | 135 (NO-GO) | 26 (NO-GO) | 278 | 256 | 294 | 273 | C1-bas > C1 > C5 > C1-court |
| traînée appendices ×2 | 137 (NO-GO) | 101 (NO-GO) | 79 (NO-GO) | 14 (NO-GO) | 170 | 156 | 180 | 141 | C1-bas > C1 > C1-court > C5 |
| mousse crête 30 kg/m³ | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 231 | 212 | 245 | 209 | C1-bas > C1 > C1-court > C5 |
| mousse crête 80 kg/m³ | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 226 (NO-GO) | 208 (NO-GO) | 239 (NO-GO) | 206 (NO-GO) | aucun |
| peau de crête ×2 | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 227 (NO-GO) | 209 (NO-GO) | 239 (NO-GO) | 206 (NO-GO) | aucun |
| plateaux ×1,5 | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 228 (NO-GO) | 209 | 241 (NO-GO) | 207 (NO-GO) | C1-court |
| vent apparent 0 m/s | 216 (NO-GO) | 158 (NO-GO) | 122 (NO-GO) | 22 (NO-GO) | 256 | 236 | 268 | 225 | C1-bas > C1 > C1-court > C5 |
| vent apparent 5 m/s | 130 (NO-GO) | 101 (NO-GO) | 80 (NO-GO) | 15 (NO-GO) | 170 | 155 | 184 | 166 | C1-bas > C1 > C5 > C1-court |
| Cd fardage 0,8 | 188 (NO-GO) | 140 (NO-GO) | 109 (2 éch.) | 20 (NO-GO) | 230 | 211 | 243 | 208 | C1-bas > C1 > C1-court > C5 |
| Cd fardage 1,4 | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 229 (NO-GO) | 210 (NO-GO) | 242 (NO-GO) | 208 (NO-GO) | aucun |
| sans ombrage | 222 (NO-GO) | 156 (NO-GO) | 123 (NO-GO) | 20 (NO-GO) | 279 | 269 | 289 | 249 | C1-bas > C1 > C1-court > C5 |
| eau qui court dans toute la coque (D3/D4) | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 229 | 211 | 243 | 208 | C1-bas > C1 > C1-court > C5 |
| sans marge vagues (×1) | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 229 | 211 | 243 | 208 | C1-bas > C1 > C1-court > C5 |
| marge vagues ×2 | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 229 | 211 | 243 | 208 | C1-bas > C1 > C1-court > C5 |
| charge de bord 114 Wh/j (servo gardé) | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 229 | 211 | 243 | 208 | C1-bas > C1 > C1-court > C5 |
| pénalités de vent ignorées | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 229 | 211 | 243 | 208 | C1-bas > C1 > C1-court > C5 |
| portance carène ×0,5 | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 229 | 211 | 243 | 208 | C1-bas > C1 > C1-court > C5 |
| KG + 2 cm au lieu de 1 | 188 (NO-GO) | 140 (NO-GO) | 109 (NO-GO) | 20 (NO-GO) | 229 (NO-GO) | 211 (NO-GO) | 243 (NO-GO) | 208 (NO-GO) | aucun |
<!-- fin -->

Score pénalisé des mêmes candidats. Il est calculé comme en phase 2, cas dégradés compris : les concepts NO-GO
y prennent 300 points par cas éliminatoire en échec, d'où leurs scores très négatifs. Seuls les concepts à
crête s'y comparent. Ce sont les candidats de phase 1 : C1-bas y était devant C1, avant les optimisations.

<!-- auto:sens_phase1_penalise -->
| Hypothèse | R0 | C3 | C4 | C2 | C1 | C1-court | C1-bas | C5 | Ordre (GO et tous cas tenus) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| base | -14598 (NO-GO) | -11013 (NO-GO) | -10342 (NO-GO) | -1195 (NO-GO) | 179 | 157 | 205 | 178 | C1-bas > C1 > C5 > C1-court |
| panneaux ×0,5 (1 kg/m²) | -14796 (NO-GO) | -10847 (NO-GO) | -10389 (NO-GO) | -1191 (NO-GO) | 180 | 158 | 206 | 179 | C1-bas > C1 > C5 > C1-court |
| panneaux ×1,5 (3 kg/m²) | -14412 (NO-GO) | -11147 (NO-GO) | -15096 (NO-GO) | -1199 (NO-GO) | 143 (NO-GO) | 156 | 167 (NO-GO) | 146 (NO-GO) | C1-court |
| traînée appendices ×0,5 | -14555 (NO-GO) | -10979 (NO-GO) | -10315 (NO-GO) | -1189 (NO-GO) | 228 | 202 | 255 | 243 | C1-bas > C5 > C1 > C1-court |
| traînée appendices ×2 | -14649 (NO-GO) | -11053 (NO-GO) | -10373 (NO-GO) | -1202 (NO-GO) | 120 | 102 | 142 | 111 | C1-bas > C1 > C5 > C1-court |
| mousse crête 30 kg/m³ | -14598 (NO-GO) | -11013 (NO-GO) | -10342 (NO-GO) | -1195 (NO-GO) | 180 | 158 | 206 | 179 | C1-bas > C1 > C5 > C1-court |
| mousse crête 80 kg/m³ | -14598 (NO-GO) | -11013 (NO-GO) | -10342 (NO-GO) | -1195 (NO-GO) | -12 (NO-GO) | 49 (NO-GO) | 24 (NO-GO) | 48 (NO-GO) | aucun |
| peau de crête ×2 | -14598 (NO-GO) | -11013 (NO-GO) | -10342 (NO-GO) | -1195 (NO-GO) | 14 (NO-GO) | 70 (NO-GO) | 50 (NO-GO) | 57 (NO-GO) | aucun |
| plateaux ×1,5 | -14598 (NO-GO) | -11013 (NO-GO) | -10342 (NO-GO) | -1195 (NO-GO) | 161 (NO-GO) | 156 | 184 (NO-GO) | 152 (NO-GO) | C1-court |
| vent apparent 0 m/s | -14569 (NO-GO) | -10994 (NO-GO) | -10329 (NO-GO) | -1193 (NO-GO) | 206 | 182 | 230 | 195 | C1-bas > C1 > C5 > C1-court |
| vent apparent 5 m/s | -14656 (NO-GO) | -11052 (NO-GO) | -10370 (NO-GO) | -1199 (NO-GO) | 120 | 101 | 146 | 136 | C1-bas > C5 > C1 > C1-court |
| Cd fardage 0,8 | -14587 (NO-GO) | -11001 (NO-GO) | -10329 (2 éch.) | -1199 (NO-GO) | 180 | 157 | 205 | 179 | C1-bas > C1 > C5 > C1-court |
| Cd fardage 1,4 | -14616 (NO-GO) | -11245 (NO-GO) | -10456 (NO-GO) | -1295 (NO-GO) | 92 (NO-GO) | 61 (NO-GO) | 114 (NO-GO) | 93 (NO-GO) | aucun |
| sans ombrage | -14558 (NO-GO) | -10976 (NO-GO) | -10310 (NO-GO) | -1195 (NO-GO) | 237 | 225 | 259 | 227 | C1-bas > C1 > C5 > C1-court |
| eau qui court dans toute la coque (D3/D4) | -13159 (NO-GO) | -10279 (NO-GO) | -418 (NO-GO) | -432 (NO-GO) | 179 | 157 | 205 | 178 | C1-bas > C1 > C5 > C1-court |
| sans marge vagues (×1) | -14588 (NO-GO) | -10975 (NO-GO) | -10293 (NO-GO) | -1195 (NO-GO) | 195 | 170 | 221 | 195 | C1-bas > C5 > C1 > C1-court |
| marge vagues ×2 | -14633 (NO-GO) | -11049 (NO-GO) | -10368 (NO-GO) | -1195 (NO-GO) | 171 | 150 | 196 | 170 | C1-bas > C1 > C5 > C1-court |
| charge de bord 114 Wh/j (servo gardé) | -14611 (NO-GO) | -11028 (NO-GO) | -10659 (NO-GO) | -1195 (NO-GO) | 174 | 152 | 200 | 173 | C1-bas > C1 > C5 > C1-court |
| pénalités de vent ignorées | -14513 (NO-GO) | -10871 (NO-GO) | -10196 (NO-GO) | -1043 (NO-GO) | 229 | 211 | 243 | 208 | C1-bas > C1 > C1-court > C5 |
| portance carène ×0,5 | -14598 (NO-GO) | -11010 (NO-GO) | -10339 (NO-GO) | -1196 (NO-GO) | 179 | 157 | 205 | 178 | C1-bas > C1 > C5 > C1-court |
| KG + 2 cm au lieu de 1 | -15928 (NO-GO) | -11767 (NO-GO) | -10830 (NO-GO) | -1337 (NO-GO) | 22 (NO-GO) | 0 (NO-GO) | 49 (NO-GO) | 139 (NO-GO) | aucun |
<!-- fin -->

### Coques optimisées (phase 2)

Score Testa brut :

![Sensibilité, phase 2](img/sensibilite_phase2.png)

<!-- auto:sens_phase2 -->
| Hypothèse | R0 | C1 | C1-court | C1-bas | C5 | Ordre (GO et tous cas tenus) |
|---|---:|---:|---:|---:|---:|---|
| base | 25 (NO-GO) | 248 | 216 | 247 | 220 | C1 > C1-bas > C5 > C1-court |
| panneaux ×0,5 (1 kg/m²) | 25 (NO-GO) | 249 | 217 | 248 | 222 | C1 > C1-bas > C5 > C1-court |
| panneaux ×1,5 (3 kg/m²) | 25 (NO-GO) | 245 (NO-GO) | 214 (NO-GO) | 245 (NO-GO) | 218 (NO-GO) | aucun |
| traînée appendices ×0,5 | 32 (NO-GO) | 299 | 263 | 300 | 283 | C1-bas > C1 > C5 > C1-court |
| traînée appendices ×2 | 17 (NO-GO) | 184 | 159 | 182 | 152 | C1 > C1-bas > C1-court > C5 |
| mousse crête 30 kg/m³ | 25 (NO-GO) | 249 | 217 | 248 | 221 | C1 > C1-bas > C5 > C1-court |
| mousse crête 80 kg/m³ | 25 (NO-GO) | 243 (NO-GO) | 213 (NO-GO) | 243 (NO-GO) | 217 (NO-GO) | aucun |
| peau de crête ×2 | 25 (NO-GO) | 244 (NO-GO) | 214 (NO-GO) | 243 (NO-GO) | 217 (NO-GO) | aucun |
| plateaux ×1,5 | 25 (NO-GO) | 246 (NO-GO) | 214 (NO-GO) | 245 (NO-GO) | 218 (NO-GO) | aucun |
| vent apparent 0 m/s | 27 (NO-GO) | 273 | 240 | 273 | 237 | C1 > C1-bas > C1-court > C5 |
| vent apparent 5 m/s | 19 (NO-GO) | 188 | 161 | 186 | 176 | C1 > C1-bas > C5 > C1-court |
| Cd fardage 0,8 | 25 (NO-GO) | 248 | 216 | 247 | 220 | C1 > C1-bas > C5 > C1-court |
| Cd fardage 1,4 | 25 (NO-GO) | 247 (NO-GO) | 216 (NO-GO) | 246 (NO-GO) | 219 (NO-GO) | aucun |
| sans ombrage | 27 (NO-GO) | 295 | 273 | 294 | 265 | C1 > C1-bas > C1-court > C5 |
| eau qui court dans toute la coque (D3/D4) | 25 (NO-GO) | 248 | 216 | 247 | 220 | C1 > C1-bas > C5 > C1-court |
| sans marge vagues (×1) | 25 (NO-GO) | 248 | 216 | 247 | 220 | C1 > C1-bas > C5 > C1-court |
| marge vagues ×2 | 25 (NO-GO) | 248 | 216 | 247 | 220 | C1 > C1-bas > C5 > C1-court |
| charge de bord 114 Wh/j (servo gardé) | 25 (NO-GO) | 248 | 216 | 247 | 220 | C1 > C1-bas > C5 > C1-court |
| pénalités de vent ignorées | 25 (NO-GO) | 248 | 216 | 247 | 220 | C1 > C1-bas > C5 > C1-court |
| portance carène ×0,5 | 25 (NO-GO) | 248 | 216 | 247 | 220 | C1 > C1-bas > C5 > C1-court |
| KG + 2 cm au lieu de 1 | 25 (NO-GO) | 247 (NO-GO) | 216 (NO-GO) | 246 (NO-GO) | 220 (NO-GO) | aucun |
<!-- fin -->

Score pénalisé (objectif des optimisations) :

![Sensibilité du score pénalisé, phase 2](img/sensibilite_phase2_penalise.png)

<!-- auto:sens_phase2_penalise -->
| Hypothèse | R0 | C1 | C1-court | C1-bas | C5 | Ordre (GO et tous cas tenus) |
|---|---:|---:|---:|---:|---:|---|
| base | -452 (NO-GO) | 213 | 170 | 209 | 196 | C1 > C1-bas > C5 > C1-court |
| panneaux ×0,5 (1 kg/m²) | -453 (NO-GO) | 214 | 170 | 209 | 197 | C1 > C1-bas > C5 > C1-court |
| panneaux ×1,5 (3 kg/m²) | -477 (NO-GO) | 169 (NO-GO) | 84 (NO-GO) | 164 (NO-GO) | 126 (NO-GO) | aucun |
| traînée appendices ×0,5 | -445 (NO-GO) | 265 | 217 | 261 | 260 | C1 > C1-bas > C5 > C1-court |
| traînée appendices ×2 | -461 (NO-GO) | 149 | 112 | 144 | 128 | C1 > C1-bas > C5 > C1-court |
| mousse crête 30 kg/m³ | -452 (NO-GO) | 214 | 170 | 209 | 197 | C1 > C1-bas > C5 > C1-court |
| mousse crête 80 kg/m³ | -452 (NO-GO) | 41 (NO-GO) | -3 (NO-GO) | 40 (NO-GO) | -5 (NO-GO) | aucun |
| peau de crête ×2 | -452 (NO-GO) | 60 (NO-GO) | 27 (NO-GO) | 61 (NO-GO) | -5 (NO-GO) | aucun |
| plateaux ×1,5 | -452 (NO-GO) | 184 (NO-GO) | 82 (NO-GO) | 180 (NO-GO) | 133 (NO-GO) | aucun |
| vent apparent 0 m/s | -450 (NO-GO) | 239 | 194 | 235 | 214 | C1 > C1-bas > C5 > C1-court |
| vent apparent 5 m/s | -458 (NO-GO) | 154 | 115 | 148 | 152 | C1 > C5 > C1-bas > C1-court |
| Cd fardage 0,8 | -455 (NO-GO) | 214 | 170 | 209 | 197 | C1 > C1-bas > C5 > C1-court |
| Cd fardage 1,4 | -505 (NO-GO) | 114 (NO-GO) | 82 (NO-GO) | 120 (NO-GO) | 107 (NO-GO) | aucun |
| sans ombrage | -447 (NO-GO) | 269 | 236 | 265 | 251 | C1 > C1-bas > C5 > C1-court |
| eau qui court dans toute la coque (D3/D4) | -452 (NO-GO) | 213 | 170 | 209 | 196 | C1 > C1-bas > C5 > C1-court |
| sans marge vagues (×1) | -452 (NO-GO) | 230 | 183 | 225 | 213 | C1 > C1-bas > C5 > C1-court |
| marge vagues ×2 | -453 (NO-GO) | 205 | 163 | 200 | 188 | C1 > C1-bas > C5 > C1-court |
| charge de bord 114 Wh/j (servo gardé) | -454 (NO-GO) | 208 | 165 | 204 | 191 | C1 > C1-bas > C5 > C1-court |
| pénalités de vent ignorées | -275 (NO-GO) | 248 | 216 | 247 | 220 | C1 > C1-bas > C5 > C1-court |
| portance carène ×0,5 | -453 (NO-GO) | 213 | 170 | 209 | 196 | C1 > C1-bas > C5 > C1-court |
| KG + 2 cm au lieu de 1 | -1123 (NO-GO) | 53 (NO-GO) | 9 (NO-GO) | 54 (NO-GO) | 35 (NO-GO) | aucun |
<!-- fin -->

### Ce qu'il faut en retenir

- **C1 reste devant C1-bas sous toutes les hypothèses où les deux restent GO**, au score pénalisé. L'écart
  est de 4 à 6 points (2 à 3 %) dans presque tous les cas.
- **La marge vagues et la charge de bord ne changent pas cet écart.** Sans marge vagues, avec une marge ×2, ou
  avec une charge de bord de 114 Wh/j, les pénalités de vent montent ou baissent d'autant pour les deux coques :
  C1 garde 4,6 à 4,7 points d'avance (par exemple 229,7 contre 225,0 sans marge, 204,9 contre 200,3 avec ×2).
- **Sans les pénalités de vent, l'écart disparaît presque** : 247,6 contre 246,6, soit 1 point (0,4 %).
  L'écart C1 / C1-bas tient donc entièrement au modèle de vent. Ce modèle repose sur la puissance disponible,
  la marge vagues et un calcul sans vagues, trois hypothèses encore à caler (voir
  [5. Optimisation](05-resultats-optimisation.md#c1-et-c1-bas--le-calcul-les-départage-par-la-coque)).
- **Où l'ordre s'inverse :** au score brut avec une traînée d'appendices divisée par deux (C1-bas 300, C1 299),
  et au score pénalisé avec une crête plus lourde, un Cd de fardage de 1,4 ou G 2 cm plus haut. Dans ces trois
  derniers cas, les deux coques perdent un critère et les écarts (1 à 6 points) sont noyés dans des pénalités de
  150 à 170 points. Avec un vent apparent de 5 m/s, C5 passe devant C1-bas (152 contre 148), derrière C1 (154).
- **La traînée des appendices** est le coefficient le plus influent sur la valeur absolue : de −30 % (traînée
  doublée) à +25 % (divisée par deux) sur le score pénalisé de C1. Elle touche tous les concepts à peu près
  pareil (même propulsion).
- **L'ombrage** pèse sur les crêtes : sans ombrage, C1 passerait de 213 à 269 points pénalisés. Le modèle
  d'ombrage (ciel uniforme, section du maître-bau) est une estimation à vérifier.
- **Où va l'eau embarquée** (dans toute la coque ou sous le dôme) ne change rien aux concepts à crête, dont le
  dôme est minuscule. Les concepts à dôme (R0, C3, C4, C2) sont déjà NO-GO à 0,90 m de large.
- **Une crête plus lourde** (mousse de 80 kg/m³ au lieu de 45, ou peau deux fois plus lourde) fait perdre un
  critère aux quatre concepts à crête. Il faut peser une éprouvette de crête avant de construire.
- **Des panneaux ou plateaux plus lourds de 50 %, un Cd de fardage de 1,4, ou G 2 cm plus haut** font perdre un
  critère à tous les concepts à crête. Ce n'est pas le défaut d'un concept : les optimums sont tous calés au
  seuil de ces critères (gîte sous le vent, GZ minimal). Le jour où l'une de ces valeurs est mesurée, il faut
  réoptimiser.
- Une croix ne veut pas dire impossible : la coque est figée. Réoptimisée avec la nouvelle hypothèse, elle
  trouverait sans doute une autre forme GO.

Trois hypothèses nouvelles ne figurent pas dans le tableau automatique, car elles sont calculées ou lues dans
l'environnement :

- `M_SURF_PLATEAU` = 18 mm de mousse à 45 kg/m³ plus deux peaux de 0,5 mm (2,41 kg/m², à caler) ;
- `SEUIL_FORCE_LATERALE` = 40 N (campagne précédente seulement ; la campagne recalibrée n'a plus de pénalité de
  force latérale, le vent est traité par la puissance disponible) ;
- `TESTA_PLATEAUX_MAX` (variable d'environnement) : largeur maxi des plateaux pour les variantes à plateaux
  larges (1,1 m et 1,2 m).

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
- **Structure des plateaux non modélisée.** Ni chocs de vagues, ni flexion, ni renfort : seule la masse
  surfacique est comptée. Cela pèse surtout sur les variantes à plateaux de 1,1 m et 1,2 m.
- **Cloisons de crête.** Leur masse (`CLOISONS_CRETE`, `M_SURF_CLOISON_CRETE`) n'est pas comptée dans les
  optimisations ; son effet (environ 0,8 kg pour 8 tronçons) est calculé après coup, voir
  [5. Optimisation](05-resultats-optimisation.md#eau-dans-la-crête--d4m-d4mc-et-nombre-de-tronçons).
- **Longueur hors-tout.** Tout ce qui dépasse compte : la LOA calculée prend la coque, la crête, les plateaux et
  les tuyères, plus une réserve forfaitaire de 3 cm (`RESERVE_ANTENNES_LOA`, à caler) pour les antennes et
  fixations.
- **Un seul vent de calcul** pour la gîte (7 et 10 m/s de travers) et pour la force latérale.
- **Bornes.** Beaucoup de variables finissent en butée (longueur maximale, lest maximal, bombé). Les optimums
  sont donc en partie dessinés par les bornes : il faut regarder les tableaux de butées avant de tirer des
  conclusions.
