"""Modèle de masses : budget embarqué (params) + structure CALCULÉE sur la géométrie
(coque sandwich, caissons d'ailes, panneaux) + lest interne.

Repère du maillage (x = 0 étrave, z = 0 quille au maître-bau). Batteries, boîtier et lest
sont LOGÉS dans la section intérieure (paroi EP_COQUE déduite) : leur z dépend du V du fond.
Le T200 est sous la coque ; les panneaux sont sur les ailes et sur la bande du pont."""
import numpy as np
from shapely.geometry import Polygon, box

from .gz import PointMass, total_mass_and_cg
from .energie import aire_bande_pont, bande_pont
from . import params as P


class NeLogePas(ValueError):
    """Un équipement ne rentre pas dans la coque."""


def section_interieure(coque, x):
    """Polygone (y, z) de l'intérieur de la coque à l'abscisse x."""
    i = int(np.clip(np.searchsorted(coque.X, x), 1, len(coque.X) - 1))
    t = (x - coque.X[i - 1]) / (coque.X[i] - coque.X[i - 1])
    yz = (1 - t) * coque.anneaux[i - 1][:, 1:] + t * coque.anneaux[i][:, 1:]
    p = Polygon(yz).buffer(-P.EP_COQUE, join_style=2)
    if p.geom_type == "MultiPolygon":
        p = max(p.geoms, key=lambda g: g.area)
    return p


def fond_bloc(coque, x, longueur, largeur, hauteur, pas=0.002):
    """Cote la plus basse du dessous d'un bloc centré dans l'axe, sur toute sa longueur."""
    secs = [section_interieure(coque, u) for u in (x - longueur / 2, x, x + longueur / 2)
            if 0.0 < u < coque.L_COQUE]
    if len(secs) < 3 or any(s.is_empty for s in secs):
        raise NeLogePas("hors de la coque")
    z = max(s.bounds[1] for s in secs)
    haut = min(s.bounds[3] for s in secs) - hauteur
    while z <= haut:
        b = box(-largeur / 2, z, largeur / 2, z + hauteur)
        if all(s.covers(b) for s in secs):
            return z
        z += pas
    raise NeLogePas(f"bloc {longueur*1000:.0f} x {largeur*1000:.0f} x {hauteur*1000:.0f} mm")


def lest_z(coque, x, masse):
    """(z du CG, z du dessus) d'un lest de plomb coulé au fond, section d'aire constante."""
    longueur = P.LEST_LONG_FRAC * coque.L_COQUE
    aire = masse / P.RHO_PLOMB / longueur
    cgs, tops = [], []
    for u in np.linspace(x - longueur / 2, x + longueur / 2, 5):
        s = section_interieure(coque, min(max(u, 1e-3), coque.L_COQUE - 1e-3))
        if s.is_empty or s.area < aire:
            raise NeLogePas("lest")
        lo, hi = s.bounds[1], s.bounds[3]
        a, b = lo, hi
        for _ in range(16):
            m = 0.5 * (a + b)
            if s.intersection(box(-9, lo - 1, 9, m)).area < aire:
                a = m
            else:
                b = m
        cgs.append(s.intersection(box(-9, lo - 1, 9, b)).centroid.y)
        tops.append(b)
    return float(np.mean(cgs)), float(max(tops[1:4]))


def masse_structure_coque(mesh):
    return mesh.area * P.M_SURF_COQUE


def poser_batteries(coque, x, z_min):
    """(z du CG, longueur de la file) dans la pose la plus basse, au-dessus de z_min."""
    poses = []
    for lg, la, h in P.BATTERIE_POSES:
        try:
            z = max(fond_bloc(coque, x, lg * P.N_BATTERIES, la, h), z_min)
        except NeLogePas:
            continue
        poses.append((z + h / 2, lg * P.N_BATTERIES))
    if not poses:
        raise NeLogePas("batteries")
    return min(poses)


def modele_masses(coque, ailes, LEST=P.DEFAUTS["LEST"], ailes_structure=True):
    """Liste de PointMass pour une CoqueMesh générée et ses Ailes."""
    mesh = coque.mesh
    L, creux = coque.L_COQUE, coque.CREUX
    x_cg = coque.X_MAITRE * L
    z_pont = float(mesh.bounds[1, 2])
    c_surf = (mesh.triangles_center * mesh.area_faces[:, None]).sum(0) / mesh.area

    z_lest, z_dessus = lest_z(coque, x_cg, LEST) if LEST > 0 else (0.0, -1.0)
    z_bat, long_bat = poser_batteries(coque, x_cg, z_dessus)
    lg, la, h = P.ELEC_BOITIER
    x_elec = x_cg - long_bat / 2 - lg / 2 - P.JEU_ELEC
    z_elec = max(fond_bloc(coque, x_elec, lg, la, h), z_dessus) + h / 2
    x_mot = 0.88 * L
    z_mot = float(np.interp(x_mot, coque.X, coque.z_quille)) - P.Z_MOTEUR

    ms = [
        PointMass("structure coque", masse_structure_coque(mesh), *c_surf),
        PointMass("batteries", P.M_BATTERIES, x_cg, 0.0, z_bat),
        PointMass("T200+embase", P.M_MOTEUR, x_mot, 0.0, z_mot),
        PointMass("electronique", P.M_ELECTRONIQUE, x_elec, 0.0, z_elec),
        PointMass("divers", P.M_DIVERS, x_cg, 0.0, 0.35 * creux),
        PointMass("panneaux ailes", P.M_SURF_SOLAIRE * ailes.aire_plan_totale(),
                  0.5 * (ailes.x0 + ailes.x1), 0.0, creux + 0.005),
    ]
    bande = bande_pont(coque)
    if bande:
        ms.append(PointMass("panneaux pont", P.M_SURF_SOLAIRE * aire_bande_pont(coque),
                            0.5 * sum(bande), 0.0, z_pont + 0.005))
    if LEST > 0:
        ms.append(PointMass("lest interne", LEST, x_cg, 0.0, z_lest))
    if ailes_structure:
        for s in (+1, -1):
            c = ailes.centroide(s)
            ms.append(PointMass(f"aile {'tribord' if s > 0 else 'bâbord'}",
                                ailes.aire_coque(s) * P.M_SURF_AILE, *c))
    return ms


def bilan(masses):
    """Tableau lisible du modèle de masses."""
    M, cg = total_mass_and_cg(masses)
    lignes = [f"{'poste':<18}{'kg':>7}{'x':>8}{'z':>8}"]
    for m in masses:
        lignes.append(f"{m.name:<18}{m.mass_kg:7.2f}{m.x:8.3f}{m.z:8.3f}")
    lignes.append(f"{'TOTAL':<18}{M:7.2f}{cg[0]:8.3f}{cg[2]:8.3f}")
    return "\n".join(lignes)
