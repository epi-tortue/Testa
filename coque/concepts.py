"""Concepts de coque : assemblage de composants sur la coque paramétrique (CoqueMesh).

Chaque concept a ses propres variables et bornes (VARIABLES_LIBRES de params.py ne bouge pas :
c'est le contrat de R0), un point de départ et une boîte de balayage Sobol.
"""
from dataclasses import dataclass

import numpy as np

from . import params as P
from .mesh import CoqueMesh
from .gz import PointMass
from .composants import (Corps, AilesInondables, AilesScellees, PanneauxPont, Crete, PlateauxSolaires, Quillon, Tuyeres,
                         Aileron)
from .flottaison import _moments, volume_centroide
from .masses import fond_bloc, lest_z, poser_batteries

# references/go_reference.json, sans les ailes
REF = {"L_COQUE": 2.0134, "B_MAX": 0.44, "CREUX": 0.3404, "DEADRISE": 20.2702, "FLARE": -9.5238,
       "F_BOUCHAIN": 0.4385, "W_BOUCHAIN": 2.9431, "X_MAITRE": 0.6843, "REMPL_AV": 0.5522, "REMPL_AR": 0.658,
       "B_ETRAVE": 0.1575, "B_TABLEAU": 0.3118, "ROCKER_AV": 0.1303, "ROCKER_AR": 0.0853,
       "HAUTEUR_BOMBE": 0.2, "LEST": 9.981}
AILES_REF = {"AILE_LARGEUR": 0.18, "AILE_EPAISSEUR": 0.05, "AILE_BORD": 0.05}
AIL = P.AILERON_REF
CRETE_REF = {"CRETE_LARGEUR": 0.20, "CRETE_HAUTEUR": 0.30, "CRETE_LONGUEUR": 1.80, "CRETE_X": 0.52,
             "CRETE_RELEVE": 0.0, "PLATEAUX_LARGEUR": 0.90}
V_CRETE = {"CRETE_LARGEUR": (0.10, 0.35), "CRETE_HAUTEUR": (0.10, 0.45), "CRETE_LONGUEUR": (1.5, 2.2),
           "CRETE_X": (0.35, 0.65), "CRETE_RELEVE": (0.0, 0.15),
           "PLATEAUX_LARGEUR": (0.45, P.B_HORS_TOUT_MAX_PLATEAUX)}
COQUE_CRETE = {**REF, "B_MAX": 0.50, "HAUTEUR_BOMBE": 0.05}


@dataclass
class Concept:
    code: str
    nom: str
    composants: list
    depart: dict
    variables: dict                        # bornes {nom: (min, max)}
    ouvertures: bool = False               # D1, D2
    plateaux: bool = False                 # D8
    b_max: float = P.B_HORS_TOUT_MAX_CONCEPTS      # identique pour tous (variante plateaux : _crete)
    sonde: tuple = ()                      # variables de coque balayées en plus des variables propres

    def curseur_vers_valeurs(self, c):
        return {k: lo + (hi - lo) * float(u) for (k, (lo, hi)), u in zip(self.variables.items(), c)}

    def valeurs_vers_curseur(self, v):
        return [min(1.0, max(0.0, (v[k] - lo) / (hi - lo))) for k, (lo, hi) in self.variables.items()]

    def boite(self):
        """Boîte du balayage : bornes complètes des variables propres, ±30 % de l'intervalle autour
        du départ pour les variables de coque de la sonde."""
        b = {}
        for k, (lo, hi) in self.variables.items():
            if k not in P.VARIABLES_COQUE:
                b[k] = (lo, hi)
            elif k in self.sonde:
                d, c = 0.30 * (hi - lo), self.depart[k]
                b[k] = (max(lo, c - d), min(hi, c + d))
        return b

    def cas(self):
        """Cas dégradés applicables."""
        c = []
        if self.ouvertures:
            c.append("D1")
            if sum(len(k.cotes) for k in self.composants if isinstance(k, AilesInondables)) == 2:
                c.append("D2")             # une seule aile inondable (C4) : D2 = D1
        c += ["D3", "D4", "D4m", "D4mc", "D5", "D6", "D7"]   # D4m/D4mc : sans objet sans volume en mousse
        if self.plateaux:
            c.append("D8")
        return c


class Assemblage:
    """Coque + composants : corps flottants, masses, panneaux, appendices."""

    def __init__(self, concept, val, fin=False):
        self.concept, self.val = concept, val
        kc = {k: val[k] for k in P.VARIABLES_COQUE}
        if "PONT_DESSUS" in val:                              # C2 : largeur du dessus variable
            kc["PONT_DESSUS"] = val["PONT_DESSUS"]
        self.coque = c = CoqueMesh(**kc, **({} if fin else P.MAILLAGE_RAPIDE))
        m = c.generate()
        self.corps = [Corps("coque", np.asarray(m.vertices), np.asarray(m.faces), c.anneaux)]
        self.masses, self.panneaux, self.appendices, self.hauts_tuyeres = [], [], [], []
        self.frontal, self.aire_plateaux, self.x_max = 0.0, 0.0, 0.0
        self.n_creux, self.n_ouvertures = 1, 0                # la coque est un volume creux
        self.t_remplissage = self.jours_bouchage = None
        self.z_batteries = self.ailes = None
        self.aileron = (0.0, 0.0)
        for k in concept.composants:
            k.ajouter(self, val)
        z0 = float(m.bounds[0, 2])
        co = self.corps[0]
        self.v_coque = volume_centroide(co.v, co.f)[0]
        self.v_dome = self.v_coque - _moments(np.ascontiguousarray(co.v, dtype=np.float64),
                                              np.ascontiguousarray(co.f, dtype=np.int64), c.CREUX, 0.0)[0]
        # masses embarquées : logées comme dans masses.modele_masses (lest coulé au fond, batteries
        # et boîtier posés au plus bas au-dessus du lest) ; masses.NeLogePas si ça ne rentre pas.
        # Pas de « T200+embase » : les deux tuyères portent leur masse (composants.Tuyeres).
        L, xc = c.L_COQUE, c.X_MAITRE * c.L_COQUE
        tri, ar = m.triangles_center, m.area_faces
        z_lest, z_dessus = lest_z(c, xc, val["LEST"]) if val["LEST"] > 0 else (0.0, -1.0)
        if self.z_batteries is None:
            z_bat, long_bat = poser_batteries(c, xc, z_dessus)
        else:                                                 # C5 : batteries dans le quillon
            z_bat, long_bat = self.z_batteries, P.N_BATTERIES * P.BATTERIE_POSES[0][0]
        lg, la, h = P.ELEC_BOITIER
        x_elec = xc - long_bat / 2 - lg / 2 - P.JEU_ELEC
        z_elec = max(fond_bloc(c, x_elec, lg, la, h), z_dessus) + h / 2
        self.masses = [PointMass("structure coque", float(ar.sum()) * P.M_SURF_COQUE,
                                 *((tri * ar[:, None]).sum(0) / ar.sum())),
                       PointMass("batteries", P.M_BATTERIES, xc, 0.0, z_bat),
                       PointMass("electronique", P.M_ELECTRONIQUE, x_elec, 0.0, z_elec),
                       PointMass("divers", P.M_DIVERS, xc, 0.0, 0.35 * c.CREUX)] + self.masses
        for k in self.corps:
            self.masses += k.masses
        for p in self.panneaux:
            self.masses.append(PointMass(f"panneaux {p.nom}", P.M_SURF_SOLAIRE * p.aire_dev, *p.c))
        self.aire_strat = sum(k.aire for k in self.corps)
        if val["LEST"] > 0:
            # ailes dissymétriques (C4) : le lest est décalé pour ramener G dans l'axe
            y = -sum(q.mass_kg * q.y for q in self.masses) / val["LEST"]
            y = min(max(y, -0.10), 0.10) if abs(y) > 1e-4 else 0.0
            self.masses.append(PointMass("lest interne", val["LEST"], xc, y, z_lest))

    @property
    def symetrique(self):
        return len({k.inondable for k in self.corps if k.cote}) <= 1

    def aire_projetee(self):
        return sum(p.aire_proj for p in self.panneaux)

    def aire_developpee(self):
        return sum(p.aire_dev for p in self.panneaux)

    def aire_plan(self):
        """Aire en plan de tout ce qui est hors de l'eau, vue de dessus (union : rien n'est compté
        deux fois) : le plateau qui prend le vent quand le bateau gîte (comme stabilite.py, tout le
        pont et pas seulement les panneaux)."""
        from shapely.geometry import Polygon
        from shapely.ops import unary_union
        ps = []
        for k in self.corps:
            x, y = k.anneaux[:, 0, 0], k.anneaux[:, :, 1]
            ps.append(Polygon(np.vstack([np.column_stack([x, y.max(1)]), np.column_stack([x, y.min(1)])[::-1]])).buffer(0))
        return float(unary_union(ps).area)

    def ombrage(self, n=9):
        """Fraction de ciel isotrope perdue par chaque bande de panneaux, masquée par le profil de
        section du maître-bau (dôme, crête). 2D : l'obstacle est supposé long."""
        x = self.coque.X_MAITRE * self.coque.L_COQUE
        prof = np.vstack([densifie(p) for p in (coupe(k, x) for k in self.corps) if p is not None])
        out = {}
        for p in self.panneaux:
            if p.y is None or P.OMBRAGE == 0:
                out[p.nom] = 0.0
                continue
            y0, y1, z = p.y
            pertes = []
            for y in np.linspace(y0, y1, n + 2)[1:-1]:
                for sens in (+1, -1):
                    m = (prof[:, 0] - y) * sens > 1e-4
                    e = np.arctan2(prof[m, 1] - z, np.abs(prof[m, 0] - y)).max(initial=0.0)
                    pertes.append(0.5 * (1 - np.cos(max(e, 0.0))))
            out[p.nom] = P.OMBRAGE * 2 * float(np.mean(pertes))
        return out


def coupe(corps, x):
    """Contour (y, z) d'un corps à l'abscisse x (interpolation entre anneaux), None hors du corps."""
    xs = corps.anneaux[:, 0, 0]
    if not xs[0] <= x <= xs[-1]:
        return None
    i = int(np.clip(np.searchsorted(xs, x), 1, len(xs) - 1))
    t = (x - xs[i - 1]) / (xs[i] - xs[i - 1])
    return ((1 - t) * corps.anneaux[i - 1] + t * corps.anneaux[i])[:, 1:]


def densifie(poly, n=8):
    q = np.roll(poly, -1, axis=0)
    return np.vstack([poly + (q - poly) * t for t in np.linspace(0, 1, n, endpoint=False)])


# ------------------------------------------------------------------ définitions
def _v(propres, **modifs):
    return {**P.VARIABLES_COQUE, **modifs, **propres, **P.VARIABLES_AILERON, **P.VARIABLES_MASSE}


SONDE = ("L_COQUE", "B_MAX", "CREUX", "FLARE", "HAUTEUR_BOMBE", "B_TABLEAU")
_crete = dict(plateaux=True, b_max=P.B_HORS_TOUT_MAX_PLATEAUX, sonde=SONDE)
_comp_crete = [Crete(), PlateauxSolaires(), Tuyeres(), Aileron()]
_aile = dict(depart={**REF, **AILES_REF, **AIL}, variables=_v(P.VARIABLES_AILES), ouvertures=True, sonde=SONDE)

CONCEPTS = {c.code: c for c in [
    Concept("R0", "Ailes inondables (actuel)", [PanneauxPont(), AilesInondables(), Tuyeres(), Aileron()], **_aile),
    Concept("C3", "Ailes inondables durcies", [PanneauxPont(), AilesInondables(fentes=True), Tuyeres(), Aileron()], **_aile),
    Concept("C4", "Ailes asymétriques", [PanneauxPont(), AilesInondables(cotes=(+1,)), Tuyeres(), Aileron()], **_aile),
    # C2 : la largeur du dessus du trapèze (seule partie qui porte des panneaux) est libre
    Concept("C2", "Dos de baleine", [PanneauxPont(), Tuyeres(), Aileron()],
            {**REF, "B_MAX": 0.55, "HAUTEUR_BOMBE": 0.28, "PONT_DESSUS": 0.30, **AIL},
            # dessus limité à PONT_DESSUS_FRAC de la largeur locale : au-delà de 1,2 × B_MAX/2, pas de bande
            _v({"PONT_DESSUS": (P.PONT_DESSUS, 0.45)}, B_MAX=(0.30, 0.75), HAUTEUR_BOMBE=(0.10, 0.45)), sonde=SONDE),
    Concept("C1", "Tortue à crête", _comp_crete, {**COQUE_CRETE, **CRETE_REF, **AIL}, _v(V_CRETE), **_crete),
    Concept("C1-court", "Crête courte", _comp_crete,
            {**COQUE_CRETE, **CRETE_REF, "CRETE_LONGUEUR": 1.0, "CRETE_X": 0.70, "CRETE_RELEVE": 0.05, **AIL},
            _v({**V_CRETE, "CRETE_LONGUEUR": (0.5, 1.3), "CRETE_X": (0.55, 0.90)}), **_crete),
    Concept("C1-bas", "Crête basse et large", _comp_crete,
            {**COQUE_CRETE, **CRETE_REF, "CRETE_HAUTEUR": 0.18, "CRETE_LARGEUR": 0.28, **AIL},
            _v({**V_CRETE, "CRETE_HAUTEUR": (0.08, 0.22), "CRETE_LARGEUR": (0.22, 0.42)}), **_crete),
    Concept("C5", "Quillon porte-batterie (coque C1)", [Crete(), PlateauxSolaires(), Quillon(), Tuyeres(), Aileron()],
            {**COQUE_CRETE, **CRETE_REF, "QUILLON_PROFONDEUR": 0.13, **AIL},
            _v({**V_CRETE, "QUILLON_PROFONDEUR": (0.10, 0.15)}), **_crete),
    # variante, hors comparaison : géométrie R0, ailes étanches remplies de mousse
    Concept("R0-S", "R0 à ailes scellées en mousse", [PanneauxPont(), AilesScellees(), Tuyeres(), Aileron()],
            **{**_aile, "ouvertures": False}),
    Concept("R0-SC", "R0 à ailes scellées creuses", [PanneauxPont(), AilesScellees(creuses=True), Tuyeres(), Aileron()],
            **{**_aile, "ouvertures": False}),
]}
