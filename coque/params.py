"""
================================================================================
 Epi'Tortue - Paramètres de conception (coque S1 : ailes inondables, sans quille)
================================================================================
Bateau autonome électrique < 2,4 m (Microtransat), coque à DÉPLACEMENT,
AUTO-REDRESSANTE PAR LA FORME (solution S1, façon aXatlantic) :
    coque étroite + ailes latérales creuses percées de trous + lest interne.
Référence : https://epi-tortue.github.io/docs/solutions/s1-coque/

TROIS CATÉGORIES
----------------
1) INTOUCHABLES   -> valeur fixe. Le programme ne les change JAMAIS.
2) TOUCHABLES     -> tuple (min, max). L'optimiseur explore cet intervalle.
                     Trois groupes : forme de COQUE (arguments de CoqueMesh),
                     AILES (arguments de Ailes), MASSES (lest).
3) CALCULÉS       -> mesurés sur le maillage (tirant d'eau, franc-bord, GZ...).
                     On ne les choisit pas, on les CONTRÔLE.

Unités SI : mètres, kilogrammes, secondes, degrés si précisé.
"""
import os
from math import radians, tan, cos

# ##############################################################################
#  1) PARAMÈTRES INTOUCHABLES
# ##############################################################################

# ---- 1.1 Physique ------------------------------------------------------------
RHO_EAU  = 1025.0      # eau de mer                                    [kg/m3]
RHO_AIR  = 1.225       # air                                           [kg/m3]
G        = 9.81        # pesanteur                                     [m/s2]
NU_EAU   = 1.19e-6     # viscosité cinématique eau de mer ~15 °C       [m2/s]

# ---- 1.2 Règlement Microtransat + choix S1 -----------------------------------
LOA_MAX          = 2.40   # longueur hors-tout maximale (règlement)     [m]
B_HORS_TOUT_MAX  = 0.80   # largeur hors-tout ailes comprises (S1)       [m]
                          # (le règlement ne borne pas la largeur ; 0,80 m
                          #  est la cible S1 : plateforme solaire ~1,15 m²)

# ---- 1.3 Matériaux (sandwich mousse / verre-époxy) ---------------------------
RHO_MOUSSE     = 45.0     # âme mousse rigide PIR/PU                    [kg/m3]
RHO_STRATIFIE  = 1600.0   # stratifié verre/époxy                       [kg/m3]
EP_STRATIFIE   = 0.003    # épaisseur stratifié de coque                [m]
EP_MOUSSE      = 0.020    # épaisseur âme mousse de coque               [m]
M_SURF_COQUE   = EP_STRATIFIE * RHO_STRATIFIE + EP_MOUSSE * RHO_MOUSSE  # [kg/m2] ≈ 5,7
EP_PAROI_AILE  = 0.0015   # peau verre/époxy des ailes, SANS mousse      [m]
                          # (une paroi en mousse flotte encore aile noyée et
                          #  réduit le redressement)
M_SURF_AILE    = 2.5      # caisson d'aile : 1,5 mm × 1600 + cloisons   [kg/m2]
M_SURF_SOLAIRE = 2.0      # panneaux souples + câblage, par m² de pont  [kg/m2]

# ---- 1.4 Budget de masse embarquée (matériel à transporter) -------------------
M_BATTERIES    = 8.0      # pack LiFePO4 (~480 Wh + marge)              [kg]
M_MOTEUR       = 1.0      # T200 (0,43 kg) + embase, pylône, câble : estimé [kg]
Z_MOTEUR       = 0.09     # axe du T200 sous la quille locale (Ø100 + pylône) [m]
M_ELECTRONIQUE = 2.0      # calculateur, capteurs, Iridium, AIS         [kg]
M_DIVERS       = 1.5      # câblage, fixations, étanchéité, marge       [kg]
# Encombrements [m] (longueur, largeur, hauteur) : le z de ces masses est CALCULÉ en les
# logeant au plus bas dans la section intérieure (masses.py).
EP_COQUE       = EP_STRATIFIE + EP_MOUSSE   # paroi de coque              [m]
N_BATTERIES    = 2                          # en file dans l'axe
BATTERIE_POSES = ((0.181, 0.167, 0.077), (0.167, 0.181, 0.077), (0.181, 0.077, 0.167))
ELEC_BOITIER   = (0.250, 0.150, 0.100)      # boîtier électronique (à confirmer)
JEU_ELEC       = 0.02                       # jeu batteries / boîtier     [m]
RHO_PLOMB      = 11340.0                    # [kg/m3]
LEST_LONG_FRAC = 0.42                       # longueur du lest / L        [-]
# Structure (coque + ailes) et panneaux : CALCULÉS sur la géométrie (masses.py).
# Lest interne : VARIABLE (cat. 2, groupe MASSES).

# ---- 1.5 Exigences de mission ---------------------------------------------------
# Tous les critères GZ sont évalués avec KG relevé de MARGE_KG (incertitude de devis de
# masse : ~300 g oubliés sur le pont) : GZ_robuste(phi) = GZ(phi) - MARGE_KG sin(phi).
MARGE_KG        = 0.010   # marge sur la hauteur du centre de gravité     [m]
FRANC_BORD_MINI = 0.08    # franc-bord mini au repos (réserve)          [m]
MARGE_GZ_MIN    = 0.030   # GZ >= 3 cm sur [90°,170°] ailes inondées    [m]
                          # (1 cm = 3,5 N.m pour 36 kg : rien ne garantit
                          #  le retour à l'endroit avec une aile mal vidée)
GM0_MIN         = 0.03    # stabilité initiale mini (état réel, ailes sèches) [m]
                          # (plancher ; en pratique c'est la gîte sous
                          #  VENT_GITE qui dimensionne la raideur)
PLAGE_GZ_MIN    = (90.0, 170.0)   # plage d'angles où la marge s'applique [°]
PHI_INONDATION_MIN = 25.0 # gîte mini avant immersion des trous de l'aile basse [°]
                          # (en dessous, l'aile sous le vent se remplit au
                          #  premier coup de gîte et la coque perd sa raideur)
# Tenue au vent (vent.py) : le plateau solaire est une voile dès que le bateau gîte.
CD_FARDAGE      = 1.1     # Cd de plaque plane (œuvres mortes + plateau)  [-]
FARDAGE_FLANCS  = False  # True = compter la face latérale du pont bombé/trapèze dans
                         # le couple de gîte (L x HAUTEUR_BOMBE) : bien plus sévère
VENT_MOYEN      = 7.0     # vent vrai moyen Atlantique N. -> gîte moyenne,
                          # production solaire × cos(gîte)               [m/s]
VENT_GITE       = 10.0    # vent de calcul (~20 nds, la moitié du temps) [m/s]
GITE_VENT_MAX   = 12.0    # gîte statique maxi sous VENT_GITE            [°]
MARGE_INOND_VENT = 5.0    # l'aile basse reste hors d'eau sous VENT_GITE
                          # avec cette marge d'angle                     [°]
# Rendement des panneaux : sous le vent MOYEN le bateau doit rester presque droit et
# l'aile sous le vent hors de l'eau (une aile qui traîne n'est pas dans le modèle de
# traînée, et des panneaux inclinés produisent en cos de la gîte).
GITE_MOYENNE_MAX  = 5.0   # gîte statique maxi sous VENT_MOYEN           [°]
MARGE_CONTACT_AILE = 2.0  # l'aile basse touche l'eau au plus tôt à
                          # gîte(VENT_MOYEN) + cette marge               [°]
AIRE_GZ_MIN     = 0.015   # aire sous GZ_robuste de 0 à PHI_AIRE (énergie
                          # de gîte / Mg : réserve dynamique en vagues)  [m.rad]
PHI_AIRE        = 60.0    # borne de l'aire dynamique                    [°]
# Piège ailes sèches : après un chavirage, les ailes mettent des minutes à se remplir.
# Tant qu'elles portent, la courbe "état A" peut avoir un équilibre STABLE entre 90° et
# 180° (bateau couché sur une aile). Il n'en sort que si, dans cette position, les trous
# d'une aile sont franchement sous l'eau : l'aile se remplit, on retombe sur la courbe
# réelle. Sinon c'est un piège définitif.
PROFONDEUR_TROU_MIN = 0.02  # immersion mini des trous à chaque équilibre stable
                            # ailes sèches de [90°,180°]                  [m]
PHI_PIEGE_MIN   = 90.0      # début de la plage examinée                 [°]
# Le filtre rapide (GZ(172°) < 0, coque seule) rejette sans calculer la courbe : sa
# pénalité ne porte que sur le déficit à 172°, alors qu'une coque voisine évaluée en
# entier encaisse TOUTES les autres pénalités. Sans surcoût fixe, l'optimiseur se réfugie
# juste sous le filtre (score ~ prop - 600). Le surcoût doit dépasser la pénalité totale
# d'une coque complètement évaluée mais médiocre.
PENALITE_FILTRE = 3000.0    # surcoût fixe d'un rejet par le filtre rapide  [points]

# ---- 1.6 Énergie (objectif) ------------------------------------------------------
SOLAIRE_WH_M2_JOUR = 615.0  # production moyenne par m² de panneau et par jour
                            # (plt/pont/pont_solaire.py, route Atlantique N.) [Wh/m2/j]
TAUX_COUVERTURE    = 0.85   # fraction du pont réellement couverte de cellules [-]
V_CROISIERE        = 1.0    # vitesse de référence du bilan énergie        [m/s]
RENDEMENT_PROP     = 0.50   # hélice + interaction coque                   [-]
RENDEMENT_CHAINE   = 0.85   # moteur + variateur + réducteur               [-]
VENT_APPARENT      = 2.0    # vent apparent moyen pour la traînée aérienne [m/s]
                            # (0 = ignorer le fardage ; valeur à caler)
CD_AIR             = 0.8    # coefficient de traînée aérienne des œuvres mortes [-]

# Pont trapézoïdal : dessus presque plat qui porte la bande de panneaux, flancs sans panneaux.
PONT_DESSUS        = 0.195  # largeur du dessus                            [m]
PONT_DESSUS_FRAC   = 0.60   # ... limitée à cette fraction de la largeur locale [-]
PONT_PENTE_BORD    = 5.0    # pente du bombé au bord du dessus             [°]
LONG_TRAPPE        = 0.36   # longueur de dessus réservée à la trappe, à
                            # l'avant de la bande (hors panneaux)          [m]

# ---- 1.7 Ailes : ce qui n'est PAS optimisé ------------------------------------------
AILE_X0_FRAC   = 0.13     # début des ailes, fraction de L depuis l'étrave [-]
AILE_X1_FRAC   = 0.98     # fin des ailes                                  [-]
TROUS_Z_FRAC   = 1.0      # hauteur des trous sur la face extérieure de l'aile :
                          # 1 = bord supérieur (CDC §4.6), 0 = bord inférieur [-]
AILE_JEU       = 0.002    # jeu coque/aile pour éviter tout chevauchement  [m]

# ---- 1.8 Discrétisation (précision, pas la forme) --------------------------------
N_SECTIONS = 61
M_FOND     = 20
M_BOUCHAIN = 80
M_BORDE    = 20
M_PONT     = 9
N_SECTIONS_AILE = 25
PAS_GZ_OPTIM    = 10.0    # pas de la courbe GZ pendant l'optimisation    [°]
PAS_GZ_RAPPORT  = 5.0     # pas pour les rapports / tracés                [°]
PHI_GM0         = 2.0     # gîte de mesure de GM0, hors grille GZ         [°]
                          # (GM0 = GZ(PHI_GM0)/PHI_GM0 ; un GM0 tiré du 1er
                          #  point de la grille à 10° confondait la pente à
                          #  l'origine avec l'appui de l'aile sur l'eau)
MARGE_GRILLE    = 0.002   # surcote des seuils GZ/GM0 quand pas > PAS_GZ_RAPPORT [m]
                          # (l'optimiseur se cale pile sur les seuils ; la
                          #  grille grossière rate les creux entre deux points)
N_BISSECT_INOND = 3       # affinage par bissection de l'angle d'inondation
                          # (précision = pas / 2**N)
MARGE_GRILLE_DEG = PAS_GZ_RAPPORT / 2 ** N_BISSECT_INOND
                          # surcote du seuil d'inondation sur la grille grossière [°]
                          # = résolution de la bissection au pas fin : un candidat
                          #   accepté sur la grille l'est aussi au pas fin

# ##############################################################################
#  2) PARAMÈTRES TOUCHABLES  {nom: (min, max)}
# ##############################################################################

# ---- 2.1 Forme de coque : arguments de CoqueMesh ------------------------------------
VARIABLES_COQUE = {
    "L_COQUE":       (1.00, 2.35),   # longueur hors-tout                [m]
    "B_MAX":         (0.25, 0.50),   # largeur de coque au pont          [m]
                                     # (S1 : ~0,45 ; CDC : 0,25 ; les ailes
                                     #  complètent jusqu'à B_HORS_TOUT_MAX)
    "CREUX":         (0.15, 0.55),   # hauteur quille -> pont            [m]
    "DEADRISE":      (0.0, 45.0),    # V du fond                         [°]
    "FLARE":         (-10.0, 30.0),  # évasement (négatif = tumblehome)  [°]
    "F_BOUCHAIN":    (0.05, 0.95),   # étendue de l'arrondi du bouchain  [-]
    "W_BOUCHAIN":    (0.20, 3.00),   # poids NURBS du bouchain           [-]
    "X_MAITRE":      (0.40, 0.70),   # position du maître-bau            [-]
    "REMPL_AV":      (0.30, 0.80),   # remplissage avant                 [-]
    "REMPL_AR":      (0.30, 0.90),   # remplissage arrière               [-]
    "B_ETRAVE":      (0.02, 0.30),   # largeur résiduelle à l'étrave     [frac B_MAX]
    "B_TABLEAU":     (0.30, 1.00),   # largeur au tableau                [frac B_MAX]
    "ROCKER_AV":     (0.000, 0.150), # relèvement de quille à l'étrave   [m]
    "ROCKER_AR":     (0.000, 0.100), # relèvement de quille au tableau   [m]
    "HAUTEUR_BOMBE": (0.030, 0.200), # flèche du pont bombé = "pont intérieur"
                                     # (mini 3 cm : un pont plat n'est pas
                                     #  un pont intérieur, S1 §3)
                                     # S1 : volume étanche qui porte seul
                                     # quand les ailes sont noyées       [m]
}

if os.environ.get("TESTA_FLARE_MIN"):     # variante de moule : borne basse de l'évasement (0 = sans tumblehome)
    VARIABLES_COQUE["FLARE"] = (float(os.environ["TESTA_FLARE_MIN"]), VARIABLES_COQUE["FLARE"][1])

# ---- 2.2 Ailes : arguments de Ailes (S1 §7 : volume + épaississement du bord) ----
VARIABLES_AILES = {
    "AILE_LARGEUR":   (0.05, 0.30),  # largeur d'une aile                [m]
    "AILE_EPAISSEUR": (0.04, 0.10),  # épaisseur à l'emplanture          [m]
                                     # (mini 4 cm : caisson sandwich de
                                     #  0,27 × 1,8 m ; 2 cm n'est pas
                                     #  constructible)
    "AILE_BORD":      (0.01, 0.08),  # sur-épaisseur du bord extérieur   [m]
                                     # (mini 1 cm : nervure de rive)
}

# ---- 2.3 Masses ------------------------------------------------------------------
VARIABLES_MASSE = {
    "LEST":           (0.0, 10.0),   # lest interne au fond (S1 : 5-10)  [kg]
}

VARIABLES_LIBRES = {**VARIABLES_COQUE, **VARIABLES_AILES, **VARIABLES_MASSE}

# Coque de référence : point de départ de l'optimiseur.
DEFAUTS = {
    "L_COQUE": 2.35, "B_MAX": 0.45, "CREUX": 0.30,
    "DEADRISE": 22.0, "FLARE": 10.0, "F_BOUCHAIN": 0.45, "W_BOUCHAIN": 0.60,
    "X_MAITRE": 0.58, "REMPL_AV": 0.55, "REMPL_AR": 0.55,
    "B_ETRAVE": 0.04, "B_TABLEAU": 0.70,
    "ROCKER_AV": 0.075, "ROCKER_AR": 0.025,
    "HAUTEUR_BOMBE": 0.03,
    "AILE_LARGEUR": 0.175, "AILE_EPAISSEUR": 0.04, "AILE_BORD": 0.01,
    "LEST": 4.0,
}

MAILLAGE_FIXE = {
    "N_SECTIONS": N_SECTIONS, "M_FOND": M_FOND, "M_BOUCHAIN": M_BOUCHAIN,
    "M_BORDE": M_BORDE, "M_PONT": M_PONT,
}

# ##############################################################################
#  3) CONTRÔLES CALCULÉS  (plages "saines", coque à déplacement lente)
# ##############################################################################
PLAGE_CP = (0.52, 0.68)
PLAGE_CB = (0.30, 0.55)


# ##############################################################################
#  4) OUTILS : curseur <-> valeurs, découpage, validité
# ##############################################################################

def curseur_vers_valeurs(curseur):
    """Curseur normalisé [0,1]^n (ordre de VARIABLES_LIBRES) -> dict de valeurs."""
    return {k: lo + (hi - lo) * float(c)
            for (k, (lo, hi)), c in zip(VARIABLES_LIBRES.items(), curseur)}


def valeurs_vers_curseur(valeurs):
    """dict de valeurs -> curseur normalisé (0,5 si l'intervalle est nul)."""
    out = []
    for k, (lo, hi) in VARIABLES_LIBRES.items():
        out.append(0.5 if hi == lo else (valeurs[k] - lo) / (hi - lo))
    return out


def separer(valeurs):
    """Découpe un dict complet en (kwargs coque, kwargs ailes, kwargs masse)."""
    return ({k: valeurs[k] for k in VARIABLES_COQUE},
            {k: valeurs[k] for k in VARIABLES_AILES},
            {k: valeurs[k] for k in VARIABLES_MASSE})


def section_valide(B_MAX, CREUX, DEADRISE, FLARE, marge=0.05):
    """Le fond (angle DEADRISE) et le bordé (angle FLARE) doivent se croiser
    ENTRE la quille et le livet, sinon la section est dégénérée sans qu'aucune
    erreur ne soit levée. Condition : tan(DEADRISE) * B/2 < CREUX."""
    if tan(radians(DEADRISE)) * B_MAX / 2.0 >= CREUX * (1.0 - marge):
        return False
    if cos(radians(DEADRISE + FLARE)) <= 1e-6:      # fond et bordé parallèles
        return False
    return True


def candidat_valide(p):
    """Contraintes DURES (géométrie impossible ou règlement) -> (bool, message).
    Les contraintes SOUPLES (largeur hors-tout, franc-bord) sont pénalisées
    de façon continue dans objectif.py, pas rejetées ici."""
    for nom, (lo, hi) in VARIABLES_LIBRES.items():
        if nom not in p:
            return False, f"{nom} manquant"
        if not (lo <= p[nom] <= hi):
            return False, f"{nom} = {p[nom]} hors de [{lo}, {hi}]"
    if p["L_COQUE"] > LOA_MAX:
        return False, "L_COQUE dépasse LOA_MAX (Microtransat)"
    if not section_valide(p["B_MAX"], p["CREUX"], p["DEADRISE"], p["FLARE"]):
        return False, "section dégénérée (DEADRISE trop fort pour B_MAX/CREUX)"
    return True, "OK"


def largeur_hors_tout(p):
    """Largeur NOMINALE. La vraie (tumblehome, jeu) est mesurée sur les maillages :
    voir objectif.largeur_mesuree."""
    return p["B_MAX"] + 2.0 * p["AILE_LARGEUR"]


# ##############################################################################
#  5) COMPARAISON DE CONCEPTS (concepts.py, composants.py, evaluation.py)
#     Rien ici n'est lu par le modèle R0 historique (objectif.evaluer).
#     [cdc]     = valeur donnée dans le cahier des charges de la comparaison
#     [à caler] = estimation sans mesure, à vérifier
# ##############################################################################

# ---- 5.1 Propulsion commune : deux tuyères, direction différentielle, sans safran -----
ECART_MOTEURS      = 0.30   # entraxe des tuyères [à caler]                     [m]
TUYERE_DIAMETRE    = 0.10   # ordre de grandeur T200 [à caler sur la pièce]     [m]
TUYERE_LONGUEUR    = 0.11   # idem [à caler sur la pièce]                       [m]
TUYERE_X_FRAC      = 0.88   # même abscisse que le moteur de masses.py          [-]
TUYERE_PROFONDEUR  = 0.09   # axe sous la quille locale : rayon + 4 cm [à caler] [m]
M_TUYERE           = 1.0    # propulseur + support + câble, l'unité [à caler]   [kg]
SUPPORT_CORDE      = 0.05   # support profilé [à caler]                         [m]
SUPPORT_EPAISSEUR  = 0.012  # [à caler]                                         [m]
TUYERE_EP_ANNEAU   = 0.008  # épaisseur frontale de l'anneau [à caler]          [m]
TUYERE_D_MOYEU     = 0.035  # moyeu [à caler]                                   [m]
CD_FORME_TUYERE    = 0.20   # traînée de forme, aire frontale anneau + moyeu [à caler]
CD_FORME_SUPPORT   = 0.10   # traînée de forme, aire frontale du support [à caler]
CD_FORME_QUILLON   = 0.05   # traînée de forme, aire frontale du quillon [à caler]
FACTEUR_TRAINEE_APPENDICES = 1.0   # multiplicateur (étude de sensibilité)      [-]
# Poussée : disque actif (quantité de mouvement) sur l'aire de la tuyère, calé sur un point fixe.
POUSSEE_REF        = 23.0   # poussée au point fixe d'UN propulseur...           [N]
PUISSANCE_REF      = 100.0  # ... à cette puissance électrique [à caler : ordre de grandeur
                            # des courbes T200 sous 16 V, environ 2,3 kgf à 100 W] [W]

# ---- 5.1 bis Aileron : variable de chaque concept ---------------------------------------
# Un aileron dans l'axe, bord d'attaque incliné (laisse glisser algues et filins), corde
# constante : parallélogramme. Surface nulle = pas d'aileron.
AILERON_AIRE_MIN   = 0.02   # surface minimale imposée (tenue de cap dans les vagues) [à caler] [m2]
VARIABLES_AILERON  = {"AILERON_AIRE": (AILERON_AIRE_MIN, 0.12),   # surface latérale [m2]
                      "AILERON_PROF": (0.05, 0.15)}   # profondeur sous la quille, 15 cm maxi [cdc] [m]
AILERON_REF        = {"AILERON_AIRE": 0.04, "AILERON_PROF": 0.15}   # point de départ
AILERON_FLECHE     = 45.0   # inclinaison du bord d'attaque [à caler]            [°]
AILERON_X_FRAC     = 0.55   # centre de l'aileron / L, en arrière du CG [à caler] [-]
AILERON_EP_REL     = 0.12   # épaisseur relative du profil [à caler]            [-]
M_SURF_AILERON     = 6.0    # masse par m² de surface latérale (stratifié plein
                            # d'environ 4 mm) [à caler]                          [kg/m2]
CD_FORME_AILERON   = 0.05   # traînée de forme, aire frontale [à caler]          [-]
CL_MAX_AILERON     = 0.9    # décrochage d'une dérive de faible allongement [à caler] [-]
E_OSWALD_AILERON   = 0.9    # [à caler]                                         [-]
# allongement effectif = 2 × profondeur² / surface : la coque fait plaque de bout (image)
GITE_IMMERSION_MOTEURS = 15.0      # haut des tuyères immergé jusque-là [cdc : 15-20] [°]

# ---- 5.2 Vent ------------------------------------------------------------------------
ANTENNES_AIRE      = 0.02   # surface latérale des antennes [à caler]           [m2]
ANTENNES_Z         = 0.25   # centre au-dessus du pont [à caler]                [m]
CD_DERIVE          = 1.0    # traînée transversale de la carène (plaque) [à caler]
K_PORTANCE_CARENE  = 1.0    # portance de la carène en dérive : K × π/2 ρ V² T² × angle
                            # (Jones, corps élancé, image de surface) [à caler]  [-]
# Tenue de route par vent fort (manoeuvre.py), à la place d'un seuil de force latérale.
# Puissance disponible pour les critères de vent : calculée PAR CONCEPT (evaluation.py),
#   P = (production − CHARGE_BORD) / 24 h [/ MARGE_VAGUES].
CHARGE_BORD        = 78.0   # consommation de bord hors propulsion : 114 Wh/j (docs S7)
                            # moins 36 Wh/j de servo de barre (plus de safran) [à caler] [Wh/j]
FACTEUR_MAUVAIS_MOIS = 0.43 # production d'un mauvais mois / moyenne (octobre, docs S7) [-]
MARGE_VAGUES       = 1.5    # la puissance utile est divisée par ce facteur pour couvrir
                            # la traînée ajoutée dans les vagues [à caler]      [-]
VENT_TRAVERS       = 10.0   # vent de travers de calcul [cdc]                    [m/s]
V_UTILE_MIN        = 0.3    # vitesse le long de la route, en crabe [cdc]        [m/s]
VENT_DEBOUT        = 10.0   # vitesse sur le fond > 0 face à ce vent [cdc]       [m/s]
VENT_DEBOUT_FORT   = 12.0   # ... et face à celui-ci (mauvais mois) [cdc]        [m/s]
# Seul critère ÉLIMINATOIRE : V utile >= V_UTILE_MIN par travers de VENT_TRAVERS, journée
# moyenne, SANS marge vagues. Pénalités douces, proportionnelles à la puissance qui manque :
#   travers avec marge vagues (journée moyenne), face à VENT_DEBOUT avec marge (journée
#   moyenne), face à VENT_DEBOUT_FORT avec marge (mauvais mois).
K_PUISSANCE_VENT   = 5.0    # points par W manquant, par critère [à caler]
K_V_UTILE          = 1000.0 # points par m/s manquant sous V_UTILE_MIN [à caler]
CRABE_MAX          = 60.0   # angle de crabe maxi                                [°]

# ---- 5.3 Règlement, flottaison ----------------------------------------------------------
RESERVE_ANTENNES_LOA = 0.03 # longueur réservée à ce qui dépasse [à caler]      [m]
B_HORS_TOUT_MAX_CONCEPTS = 0.90    # même largeur hors-tout maxi pour TOUS les concepts comparés [m]
B_HORS_TOUT_MAX_PLATEAUX = float(os.environ.get("TESTA_PLATEAUX_MAX", B_HORS_TOUT_MAX_CONCEPTS))
                                   # concepts à plateaux [cdc : ~0,90] ; variante de sensibilité
                                   # par la variable d'environnement (héritée des processus fils) [m]
ASSIETTE_MAX       = 5.0    # assiette au repos ; le modèle R0 ne la borne pas, or un
                            # concept libre peut piquer du nez [à caler]         [°]

# ---- 5.4 Crête, plateaux, quillon -----------------------------------------------------
RHO_MOUSSE_CRETE   = RHO_MOUSSE    # même mousse que l'âme de coque            [kg/m3]
M_SURF_PEAU_CRETE  = 0.001 * RHO_STRATIFIE   # peau de 1 mm [à caler]           [kg/m2]
CRETE_DEPOUILLE    = 0.85   # largeur du dessus / largeur de base [à caler]      [-]
CRETE_RAMPE        = 0.20   # longueur du biseau à chaque bout [à caler]         [m]
CRETE_RAMPE_FRAC   = 0.35   # hauteur en bout de biseau / hauteur [à caler]      [-]
EP_PLATEAU         = 0.018  # [cdc : 15-20 mm]                                  [m]
M_SURF_PLATEAU     = EP_PLATEAU * RHO_MOUSSE + 2 * 0.0005 * RHO_STRATIFIE
                            # âme mousse + 2 peaux de 0,5 mm [à caler]          [kg/m2]
PLATEAU_X0_FRAC, PLATEAU_X1_FRAC = AILE_X0_FRAC, AILE_X1_FRAC
QUILLON_LONGUEUR   = 0.50   # loge 2 blocs en file (0,36 m) + pointes [à caler]  [m]
QUILLON_LARGEUR    = 0.10   # bloc de 77 mm + parois [à caler]                  [m]
QUILLON_ELANCEMENT = 0.12   # recul du bord d'attaque sur la profondeur [à caler] [m]
QUILLON_Z_BATTERIE = 0.094  # CG batteries au-dessus du dessous du quillon : bloc de 167 mm
                            # debout + 10 mm de fond [à caler]                  [m]

# ---- 5.5 Ouvertures et bouchage -----------------------------------------------------
R0_N_TROUS, R0_DIAMETRE = 12, 0.008      # trous du modèle R0 (ailes.temps_vidange_s) [-, m]
C3_N_FENTES        = 8      # fentes par aile [à caler]
C3_FENTE_LARGEUR   = 0.020  # [cdc : >= 15-25 mm]                              [m]
C3_FENTE_LONGUEUR  = 0.10   # [à caler]                                         [m]
C3_N_EVENTS, C3_EVENT_DIAMETRE = 4, 0.020   # évents dédiés par aile [à caler]  [-, m]
C3_RETRAIT_FENTE   = 0.015  # fente en retrait du bord intérieur de l'aile [à caler] [m]
CD_ORIFICE         = 0.6    # même valeur que ailes.temps_vidange_s             [-]
CROISSANCE_ANATIFES = 0.001 # [cdc : environ 1 mm/jour]                        [m/jour]

# ---- 5.6 Ombrage et panneaux -----------------------------------------------------------
OMBRAGE            = 1.0    # 1 = perte de vue du ciel par la crête / le dôme (ciel isotrope,
                            # calculée sur la section) ; 0 = ignorée

# ---- 5.7 Cas dégradés -------------------------------------------------------------------
EAU_D3, EAU_D4     = 0.10, 0.25    # volumes creux : fraction du volume, eau libre [cdc]
EAU_D3_MOUSSE      = 0.03   # volumes en mousse : eau absorbée, répartie dans la mousse,
                            # éliminatoire [cdc]                                 [-]
EAU_D4_MOUSSE      = 0.25   # ... concentrée dans la tranche la plus éloignée du centre de
                            # carène : test extrême, NON éliminatoire [cdc]      [-]
TRONCONS_CRETE     = 4      # D4mc : crête cloisonnée en N tronçons de même longueur [-]
CLOISONS_CRETE     = 0      # cloisons étanches dans la crête (N tronçons) ; 0 = masse non comptée,
                            # réglage des optimisations de phase 2. Consigne de construction : 8 [-]
M_SURF_CLOISON_CRETE = 0.0015 * RHO_STRATIFIE   # cloison : 1,5 mm de stratifié, collage compris [à caler] [kg/m2]
ALERTE_D4_MOUSSE   = 0.01   # D4m signalé si son GZ minimal robuste passe sous cette marge [m]
FOULING_FRAC       = 0.05   # D5, D6 [cdc]
DECALAGE_LEST      = 0.03   # D7 [cdc]                                          [m]
EAU_PONT_CLOISONNE = True   # D3/D4 du pont intérieur : True = l'eau reste sous le dôme
                            # (hypothèse de base [cdc]), False = elle court dans toute la coque
ANGLE_DROIT        = 20.0   # un cas dissymétrique (D2, D7, D8...) laisse une gîte permanente :
                            # l'équilibre doit être unique et à moins de cet angle [à caler] [°]
PENALITE_CAS_DEGRADE = 300.0       # par cas en échec, plus 200 points par cm de GZ manquant :
                            # l'ordre de grandeur d'un score entier (~300), donc un concept qui
                            # échoue un cas est battu par un concept qui les passe tous

# ---- 5.8 Maillage des concepts ----------------------------------------------------------
MARGE_MAILLAGE     = 0.001  # surcote des critères GZ et longueurs sur le maillage rapide   [m]
MARGE_MAILLAGE_DEG = 0.1    # surcote des critères d'angle                                 [°]
                            # (l'optimiseur se cale sur les seuils : sans surcote un candidat
                            #  GO sur le maillage rapide peut être NO-GO sur le complet)
MARGE_LARGEUR_RAPIDE = 0.008   # le maillage complet mesure jusqu'à 5 mm de plus en largeur que le
                            # rapide (bouchain mieux décrit, ailes repoussées d'autant)   [m]
MAILLAGE_RAPIDE = dict(N_SECTIONS=41, M_FOND=6, M_BOUCHAIN=20, M_BORDE=6, M_PONT=9)


# ---- Scénario d'hypothèses, lu dans l'environnement (hérité des processus fils) ----
# « prudent » : toutes les hypothèses défavorables à la fois, pour une version robuste de l'optimum.
PRUDENT = dict(MARGE_KG=0.020,                       # G 2 cm plus haut que prévu (au lieu de 1 cm)
               M_SURF_SOLAIRE=3.0,                   # panneaux à 3 kg/m² (au lieu de 2)
               RHO_MOUSSE_CRETE=RHO_MOUSSE_CRETE * 1.2,   # crête 20 % plus lourde : mousse...
               M_SURF_PEAU_CRETE=M_SURF_PEAU_CRETE * 1.2,  # ... et peau
               CD_FARDAGE=1.4)                       # Cd de fardage 1,4 (au lieu de 1,1)
SCENARIO = os.environ.get("TESTA_SCENARIO", "")
if SCENARIO == "prudent":
    globals().update(PRUDENT)
elif SCENARIO:
    raise ValueError(f"TESTA_SCENARIO inconnu : {SCENARIO}")


if __name__ == "__main__":
    ok, msg = candidat_valide(DEFAUTS)
    print(f"Coque de référence : {msg}   largeur hors-tout = {largeur_hors_tout(DEFAUTS):.2f} m")
    print(f"Variables libres : {len(VARIABLES_LIBRES)}")
    for nom, (lo, hi) in VARIABLES_LIBRES.items():
        val = DEFAUTS[nom]
        pos = (val - lo) / (hi - lo)
        print(f"  {nom:<15} {lo:>7.3f} |{'-' * int(pos * 20):<20}| {hi:>7.3f}   défaut = {val}")
