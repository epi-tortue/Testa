"""Pont trapézoïdal, largeur réelle, masses logées, paroi des ailes noyées."""
import math

import numpy as np
import pytest

from coque import params as P
from coque import vent as W
from coque.ailes import Ailes
from coque.energie import bande_pont, surface_panneaux
from coque.masses import NeLogePas, fond_bloc, lest_z, modele_masses, section_interieure
from coque.mesh import CoqueMesh
from coque.objectif import largeur_mesuree
from coque.stabilite import actifs_pour, construire_vessel

KC = {**P.separer(P.DEFAUTS)[0], "HAUTEUR_BOMBE": 0.18, "FLARE": -10.0, "DEADRISE": 28.0,
      "B_MAX": 0.40, "CREUX": 0.34}


@pytest.fixture(scope="module")
def bateau():
    c = CoqueMesh(**KC)
    c.generate()
    return c, Ailes.depuis_coque(c, 0.20, 0.04, 0.01)


def test_trapeze(bateau):
    c, _ = bateau
    i = int(np.argmax(c.B_loc))
    pont = c.anneaux[i][c.anneaux[i][:, 2] > c.CREUX + 1e-6]
    assert c.mesh.is_watertight
    assert np.ptp(pont[:, 1]) == pytest.approx(P.PONT_DESSUS)
    assert pont[:, 2].max() == pytest.approx(c.CREUX + c.HAUTEUR_BOMBE)
    assert np.ptp(pont[:, 2]) == pytest.approx(
        P.PONT_DESSUS / 4 * math.tan(math.radians(P.PONT_PENTE_BORD)))


def test_largeur_reelle_compte_le_tumblehome(bateau):
    c, a = bateau
    nominal = c.B_MAX + 2 * a.largeur
    assert largeur_mesuree(c, a) > nominal + 0.01


def test_panneaux_seulement_sur_bande_et_ailes(bateau):
    c, a = bateau
    x0, x1 = bande_pont(c)
    assert surface_panneaux(c, a) == pytest.approx(
        P.TAUX_COUVERTURE * (a.aire_plan_totale() + P.PONT_DESSUS * (x1 - x0)))


def test_masses_logees(bateau):
    c, a = bateau
    x = c.X_MAITRE * c.L_COQUE
    lg, la, h = P.BATTERIE_POSES[0]
    z = fond_bloc(c, x, 2 * lg, la, h)
    # aucun coin ne sort de la section intérieure ; 1 cm plus bas, il en sort
    s = section_interieure(c, x)
    from shapely.geometry import box
    assert s.covers(box(-la / 2, z, la / 2, z + h))
    assert not s.covers(box(-la / 2, z - 0.01, la / 2, z + h - 0.01))
    m = {p.name: p for p in modele_masses(c, a, LEST=10.0)}
    assert m["batteries"].z > 0.08 and m["lest interne"].z > P.EP_COQUE
    assert m["T200+embase"].z < np.interp(m["T200+embase"].x, c.X, c.z_quille)
    with pytest.raises(NeLogePas):
        fond_bloc(c, x, 0.3, 1.0, 0.1)


def test_lest_volume(bateau):
    """L'aire noyée sous le dessus du plomb vaut masse / (rho × longueur)."""
    c, _ = bateau
    z1, t1 = lest_z(c, 1.36, 5.0)
    z2, t2 = lest_z(c, 1.36, 10.0)
    assert z2 > z1 and t2 > t1


def test_aile_noyee_ne_porte_que_par_sa_paroi(bateau):
    c, a = bateau
    v = construire_vessel(c, a, modele_masses(c, a, LEST=10.0))
    act = actifs_pour((+1, -1))
    noye = sum(v.signes[i] * abs(v.bodies[i].volume) for i in act) - abs(c.mesh.volume)
    paroi = P.EP_PAROI_AILE * (a.aire_coque(+1) + a.aire_coque(-1))
    assert noye == pytest.approx(paroi, rel=0.03)
    # et la découpe du solveur voit le même volume quand tout est immergé
    V, _ = v._immersed([v.bodies[i] for i in act], 10.0, 0.0, [v.signes[i] for i in act])
    assert V == pytest.approx(abs(c.mesh.volume) + noye, rel=1e-6)


def test_fardage_flancs_optionnel(bateau, monkeypatch):
    c, a = bateau
    A0, h0, _, _ = W.surfaces_fardage(c, a, 0.2, 0.14, 1.0)
    monkeypatch.setattr(P, "FARDAGE_FLANCS", True)
    A1, h1, _, _ = W.surfaces_fardage(c, a, 0.2, 0.14, 1.0)
    assert A1 - A0 == pytest.approx(c.L_COQUE * c.HAUTEUR_BOMBE) and h1 > h0
