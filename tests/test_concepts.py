"""Comparaison de concepts : non-régression de R0, moteur rapide, redressement, cas dégradés."""
import json
import os

import numpy as np
import pytest

from coque import params as P
from coque.ailes import Ailes
from coque.concepts import CONCEPTS, REF, AILES_REF, Assemblage, Concept, _v
from coque.composants import PanneauxPont, PlateauxSolaires, Crete, Tuyeres, AilesScellees
from coque.evaluation import evaluer, etats_degrades, verdict
from coque.flottaison import Flotteur, eau_libre, volume_centroide
from coque.masses import modele_masses
from coque.mesh import CoqueMesh
from coque.objectif import evaluer as evaluer_r0
from coque.stabilite import construire_vessel

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


@pytest.fixture(scope="module")
def ref():
    with open(os.path.join(RACINE, "references", "go_reference.json")) as fh:
        return json.load(fh)


# ---- non-régression de R0 (valeurs relevées sur origin/main 7ae737e, avant tout changement) ----
@pytest.mark.parametrize("kw, attendu", [({}, 305.50300666406724),
                                         (dict(pas=5.0, assiette_libre=True), 305.50295475554276)])
def test_r0_historique_inchange(ref, kw, attendu):
    r = evaluer_r0(ref, **kw)
    assert r["score"] == pytest.approx(attendu, rel=1e-9)
    assert r["stab"]["go"] and r["stab"]["raison"] == "" and r["penalite"] == 0.0


def test_concept_r0_part_de_la_reference(ref):
    assert {**REF, **AILES_REF} == ref


# ---- moteur rapide -------------------------------------------------------------------------
def test_moteur_rapide_egal_a_gz(ref):
    kc, ka, km = P.separer(ref)
    c = CoqueMesh(**kc)
    c.generate()
    a = Ailes.depuis_coque(c, **ka)
    v = construire_vessel(c, a, modele_masses(c, a, **km))
    F = Flotteur([(b.vertices, b.faces) for b in v.bodies], P.RHO_EAU)
    for phi, act in ((10.0, (0, 1, 2)), (90.0, (0,)), (135.0, (0, 1, 2)), (172.0, (0,))):
        e, g = F.equilibre(phi, v.M, v.cg, act), v.equilibrium(phi, True, act)
        assert e["GZ"] == pytest.approx(g["GZ"], abs=5e-6)
        assert e["zw"] == pytest.approx(g["zw"], abs=5e-5)


def test_eau_libre_boite():
    import trimesh
    m = trimesh.creation.box((2.0, 1.0, 1.0))
    V, c = volume_centroide(m.vertices, m.faces)
    assert V == pytest.approx(2.0) and np.allclose(c, 0, atol=1e-12)
    # moitié pleine, gîte 90° tribord : l'eau va sur le flanc tribord (y > 0)
    assert np.allclose(eau_libre(m.vertices, m.faces, 90.0, 1.0), [0, 0.25, 0], atol=1e-6)
    assert np.allclose(eau_libre(m.vertices, m.faces, 180.0, 1.0), [0, 0, 0.25], atol=1e-6)


# ---- géométrie --------------------------------------------------------------------------------
@pytest.mark.parametrize("code", list(CONCEPTS))
def test_concept_etanche_et_aires(code):
    import trimesh
    con = CONCEPTS[code]
    a = Assemblage(con, con.depart)
    for k in a.corps:
        m = trimesh.Trimesh(k.v, k.f, process=True)
        assert m.is_watertight and m.volume > 0, k.nom
        assert k.volume == pytest.approx(m.volume, rel=1e-6)
    assert a.aire_developpee() >= a.aire_projetee() > 0
    assert len(a.hauts_tuyeres) == 4
    assert 0 <= max(a.ombrage().values()) < 0.6


@pytest.mark.parametrize("code", list(CONCEPTS))
def test_volumes_disjoints(code):
    """Crête, plateaux, ailes et quillon ne recouvrent pas la coque (coupes transversales)."""
    from shapely.geometry import Polygon
    from coque.concepts import coupe
    con = CONCEPTS[code]
    a = Assemblage(con, con.depart)
    for x in np.linspace(0.05, 0.95, 19) * a.coque.L_COQUE:
        ps = [Polygon(c).buffer(0) for c in (coupe(k, x) for k in a.corps) if c is not None]
        for i in range(len(ps)):
            for j in range(i):
                assert ps[i].intersection(ps[j]).area < 2e-5, (x, i, j)


# ---- redressement ------------------------------------------------------------------------------
def _libre(code, composants, depart, **kw):
    con = Concept(code, code, composants, depart, _v({k: (0, 3) for k in depart
                                                      if k not in P.VARIABLES_COQUE and k != "LEST"}), **kw)
    return evaluer(con, depart, degrades=False)


def test_pont_plat_large_stable_a_l_envers():
    r = _libre("plat", [PanneauxPont(), Tuyeres()], {**REF, "B_MAX": 0.60, "HAUTEUR_BOMBE": 0.01, "FLARE": 10.0})
    assert r["valide"] and not r["intact"]["ok"] and not r["go"]
    assert any(abs(a) > 170 for a in r["intact"]["stables"])


def test_crete_etroite_haute_se_redresse():
    c1 = CONCEPTS["C1"]
    r = evaluer("C1", {**c1.depart, "CRETE_LARGEUR": 0.18, "CRETE_HAUTEUR": 0.35})
    assert r["valide"] and r["intact"]["ok"]
    q = r["intact"]["bras"][0].points()
    assert (q[(q[:, 0] > 0.1) & (q[:, 0] < 179.9), 1] > 0).all()


def test_d1_fait_echouer_r0():
    r = evaluer("R0", CONCEPTS["R0"].depart, degrades=True)
    assert r["intact"]["ok"]
    assert not r["degrades"]["D1"]["ok"] and not r["degrades"]["D2"]["ok"]


def test_ailes_scellees_restent_a_l_envers():
    r = _libre("scelle", [PanneauxPont(), AilesScellees(), Tuyeres()], CONCEPTS["R0"].depart)
    assert not r["intact"]["ok"] and any(abs(a) > 100 for a in r["intact"]["stables"])


# ---- cas dégradés --------------------------------------------------------------------------------
def test_cas_applicables():
    assert CONCEPTS["R0"].cas() == ["D1", "D2", "D3", "D4", "D5", "D6", "D7"]
    assert "D2" not in CONCEPTS["C4"].cas() and "D1" in CONCEPTS["C4"].cas()
    assert CONCEPTS["C2"].cas() == ["D3", "D4", "D5", "D6", "D7"]
    assert CONCEPTS["C1"].cas()[-1] == "D8"


def test_effet_des_cas_sur_la_masse():
    r = evaluer("C1", CONCEPTS["C1"].depart, degrades=True)
    a, dg = r["asm"], r["degrades"]
    assert dg["D5"]["M"] == pytest.approx(1.05 * r["M"]) and dg["D5"]["KG"] > r["KG"] > dg["D6"]["KG"]
    assert dg["D8"]["M"] < r["M"]
    crete = next(k for k in a.corps if k.nom == "crête")
    e = dict(etats_degrades(a, "D3", r["e0"]))["crête"]
    assert e.M == pytest.approx(r["M"] + 0.10 * crete.volume * P.RHO_EAU)
    # lest décalé : gîte permanente non nulle, mais faible
    assert 0 < abs(dg["D7"]["stables"][0]) < P.ANGLE_DROIT


def test_verdict_symetrique_egal_cercle():
    """Le cercle complet donne le même verdict que GZ > 0 sur ]0,180[ pour un bateau symétrique."""
    r = evaluer("C2", CONCEPTS["C2"].depart)
    e = etats_degrades(r["asm"], "D5", r["e0"])[0][1]
    v = verdict(e)
    e.symetrique = False
    w = verdict(e)
    assert v["ok"] == w["ok"] and v["gz_min"] == pytest.approx(w["gz_min"], abs=2e-4)


# ---- contraintes nouvelles ------------------------------------------------------------------------
def test_loa_immersion_et_force_laterale():
    d = CONCEPTS["C1"].depart
    r = evaluer("C1", d)
    assert r["LOA"] == pytest.approx(d["L_COQUE"] + P.RESERVE_ANTENNES_LOA, abs=1e-6)
    assert evaluer("C1", {**d, "L_COQUE": 2.35})["LOA"] <= P.LOA_MAX
    assert r["immersion_tuyeres"] > 0 and r["R_appendices"] > 0
    haut = evaluer("C1", {**d, "CRETE_HAUTEUR": 0.45})
    assert haut["F_lat"] > r["F_lat"] and haut["derive_deg"] > r["derive_deg"]
    assert r["F_lat"] == pytest.approx(0.5 * P.RHO_AIR * P.VENT_GITE ** 2 * P.CD_FARDAGE * r["A_lat"])


def test_c3_fentes():
    r0, c3 = (evaluer(k, CONCEPTS[k].depart) for k in ("R0", "C3"))
    assert c3["inondation"] > r0["inondation"]          # ouvertures côté pont : immergées plus tard
    assert c3["t_remplissage"] < r0["t_remplissage"]
    assert c3["jours_bouchage"] > r0["jours_bouchage"]


def test_maillage_rapide_proche_du_complet():
    for code in ("R0", "C1"):
        a, b = (evaluer(code, CONCEPTS[code].depart, fin=f) for f in (False, True))
        # le maillage rapide est surcoté de MARGE_MAILLAGE sur KG
        assert a["GZ_min"] == pytest.approx(b["GZ_min"], abs=2.5e-3)
        assert a["score_prop"] == pytest.approx(b["score_prop"], rel=0.01)
