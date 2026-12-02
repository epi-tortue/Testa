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


# ---- non-régression de R0 (valeurs relevées sur la branche pont-trapeze 8bc3152, avant tout
# changement de la comparaison ; sur origin/main 7ae737e c'était 305,503 et GO). La coque de
# référence y est NO-GO : largeur mesurée 0,837 m (pont trapèze, tumblehome).
@pytest.mark.parametrize("kw, attendu", [({}, -563.8413062451773),
                                         (dict(pas=5.0, assiette_libre=True), -563.8457051130121)])
def test_r0_historique_inchange(ref, kw, attendu):
    r = evaluer_r0(ref, **kw)
    assert r["score"] == pytest.approx(attendu, rel=1e-9)
    assert not r["stab"]["go"] and r["stab"]["raison"] == "largeur hors-tout 0.837 m > 0.80 m"
    assert r["penalite"] == pytest.approx(749.9124796390699, rel=1e-9)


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
def test_meme_largeur_maxi_pour_tous():
    assert {c.b_max for c in CONCEPTS.values()} == {P.B_HORS_TOUT_MAX_CONCEPTS} == {0.90}


def test_cas_applicables():
    assert CONCEPTS["R0"].cas() == ["D1", "D2", "D3", "D4", "D4m", "D4mc", "D5", "D6", "D7"]
    assert "D2" not in CONCEPTS["C4"].cas() and "D1" in CONCEPTS["C4"].cas()
    assert CONCEPTS["C2"].cas() == ["D3", "D4", "D4m", "D4mc", "D5", "D6", "D7"]
    assert CONCEPTS["C1"].cas()[-1] == "D8"


def test_effet_des_cas_sur_la_masse():
    r = evaluer("C1", CONCEPTS["C1"].depart, degrades=True)
    a, dg = r["asm"], r["degrades"]
    assert dg["D5"]["M"] == pytest.approx(1.05 * r["M"]) and dg["D5"]["KG"] > r["KG"] > dg["D6"]["KG"]
    assert dg["D8"]["M"] < r["M"]
    crete = next(k for k in a.corps if k.nom == "crête")
    e = dict(etats_degrades(a, "D3", r["e0"]))["crête"]
    assert e.M == pytest.approx(r["M"] + P.EAU_D3_MOUSSE * crete.volume * P.RHO_EAU)
    # D4m : 25 % concentrés dans le haut de la crête, rapporté mais jamais éliminatoire
    e = dict(etats_degrades(a, "D4m", r["e0"]))["crête"]
    eau = next(m for m in e.masses if m.name == "eau crête")
    assert eau.mass_kg == pytest.approx(P.EAU_D4_MOUSSE * crete.volume * P.RHO_EAU)
    assert eau.z > volume_centroide(crete.v, crete.f)[1][2]
    assert dg["D4m"]["eliminatoire"] is False
    assert r["n_echecs"] == sum(not x["ok"] for c, x in dg.items() if c not in ("D4m", "D4mc"))
    # D4mc : crête cloisonnée en N tronçons, 25 % d'un seul ; les tronçons redonnent la crête
    from coque.evaluation import troncons
    parts = troncons(crete.v, crete.f, P.TRONCONS_CRETE)
    assert sum(volume_centroide(v, f)[0] for v, f in parts) == pytest.approx(crete.volume, rel=1e-6)
    etats = etats_degrades(a, "D4mc", r["e0"])
    assert len(etats) == P.TRONCONS_CRETE and dg["D4mc"]["eliminatoire"] is False
    for (lib, e), (v, f) in zip(etats, parts):
        eau = next(m for m in e.masses if m.name.startswith("eau crête"))
        assert eau.mass_kg == pytest.approx(P.EAU_D4_MOUSSE * volume_centroide(v, f)[0] * P.RHO_EAU)
        assert v[:, 0].min() - 1e-9 <= eau.x <= v[:, 0].max() + 1e-9      # l'eau reste dans son tronçon
    # D3/D4 du pont intérieur : l'eau reste sous le dôme (hypothèse de base)
    assert P.EAU_PONT_CLOISONNE
    e = dict(etats_degrades(a, "D3", r["e0"]))["pont intérieur"]
    assert e.eau[2] == pytest.approx(P.EAU_D3 * a.v_dome) and e.eau[0][:, 2].min() >= a.coque.CREUX - 1e-6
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
def test_loa_immersion_et_force_laterale(monkeypatch):
    monkeypatch.setattr(P, "CHARGE_BORD", -20000.0)    # assez de puissance pour faire route à pleine vitesse
    d = CONCEPTS["C1"].depart
    r = evaluer("C1", d)
    assert r["LOA"] == pytest.approx(d["L_COQUE"] + P.RESERVE_ANTENNES_LOA, abs=1e-6)
    assert evaluer("C1", {**d, "L_COQUE": 2.35})["LOA"] <= P.LOA_MAX
    assert r["immersion_tuyeres"] > 0 and r["R_appendices"] > 0
    haut = evaluer("C1", {**d, "CRETE_HAUTEUR": 0.45})
    assert haut["F_lat"] > r["F_lat"] and haut["derive_deg"] > r["derive_deg"]
    assert haut["v_utile"] <= r["v_utile"]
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


# ---- rebase sur le pont trapézoïdal ---------------------------------------------------------------
def test_pont_z_suit_le_maillage():
    from coque.composants import pont_z
    c = Assemblage(CONCEPTS["R0"], CONCEPTS["R0"].depart, fin=True).coque
    i = len(c.X) // 2
    r = c.anneaux[i]
    h = r[r[:, 2] >= c.CREUX - 1e-6]
    for y, z in h[:, 1:]:
        assert pont_z(c, c.X[i], y) == pytest.approx(z, abs=1e-9)
    assert pont_z(c, c.X[i], 0.0) == pytest.approx(c.CREUX + c.HAUTEUR_BOMBE)


def test_panneaux_sur_la_bande_du_pont():
    from coque.energie import aire_bande_pont
    a = Assemblage(CONCEPTS["R0"], CONCEPTS["R0"].depart, fin=True)
    pont = next(p for p in a.panneaux if p.nom == "pont")
    assert pont.aire_proj == pytest.approx(aire_bande_pont(a.coque))        # même règle que energie.py


def test_aile_noyee_porte_par_sa_paroi():
    r = evaluer("R0", CONCEPTS["R0"].depart)
    a = r["asm"]
    i = next(i for i, k in enumerate(a.corps) if k.inondable and k.cote > 0)
    vd = a.flotteur.corps[a.vide_de[i]]
    v_vide = volume_centroide(*vd)[0]
    assert v_vide < 0                                                      # faces retournées : retranché
    paroi = a.corps[i].volume + v_vide
    assert 0 < paroi < 0.1 * a.corps[i].volume
    et = etats_degrades(a, "D5", r["e0"])[0][1]
    sec, noye = et.equilibre(170.0), et.equilibre(170.0, pleines={i})
    assert a.vide_de[i] in noye["actifs"] and i in noye["actifs"]
    assert sec["V"] == pytest.approx(noye["V"], rel=1e-6)                   # même déplacement, autre carène


def test_masses_logees_comme_masses_py():
    from coque.masses import lest_z, poser_batteries
    a = Assemblage(CONCEPTS["R0"], CONCEPTS["R0"].depart, fin=True)
    c, v = a.coque, a.val
    m = {q.name: q for q in a.masses}
    z_lest, z_dessus = lest_z(c, c.X_MAITRE * c.L_COQUE, v["LEST"])
    assert m["lest interne"].z == pytest.approx(z_lest)
    assert m["batteries"].z == pytest.approx(poser_batteries(c, c.X_MAITRE * c.L_COQUE, z_dessus)[0])


def test_poussee_calee_et_decroissante():
    from coque.manoeuvre import poussee
    assert poussee(0.0, 2 * P.PUISSANCE_REF) == pytest.approx(2 * P.POUSSEE_REF, rel=1e-6)
    assert poussee(1.0, 200.0) < poussee(0.0, 200.0) and poussee(0.0, 400.0) > poussee(0.0, 200.0)


def test_puissance_disponible():
    from coque.manoeuvre import puissance_disponible
    assert puissance_disponible(732.0) == pytest.approx((732.0 - P.CHARGE_BORD) / 24 / P.MARGE_VAGUES)
    assert puissance_disponible(732.0, mauvais_mois=True) == pytest.approx(
        (732.0 * P.FACTEUR_MAUVAIS_MOIS - P.CHARGE_BORD) / 24 / P.MARGE_VAGUES)
    assert puissance_disponible(50.0) == 0.0


def test_puissances_requises_forme_fermee():
    """L'inverse exact de la poussée redonne la puissance mini trouvée par bissection."""
    from coque.manoeuvre import poussee, puissance_pour, puissance_mini, Tenue
    for u, p in ((0.0, 37.0), (0.8, 120.0)):
        assert puissance_pour(poussee(u, p), u) == pytest.approx(p, rel=1e-6)
    tn = Tenue(lambda u: 6.0 * u * u, lambda u: 1.0 * u * u, 0.8, 0.15, 0.25, 0.12, 0.03, 0.12, puissance=50.0)
    bis = puissance_mini(tn, lambda t: t.vitesse_utile()["V"] >= P.V_UTILE_MIN)
    assert tn.puissance_requise_travers() == pytest.approx(bis, abs=0.05)    # résolution de la bissection
    bis = puissance_mini(tn, lambda t: t.vent_debout(P.VENT_DEBOUT)["marge"] > 0)
    assert tn.puissance_requise_debout(P.VENT_DEBOUT) == pytest.approx(bis, abs=0.05)


def test_seul_le_travers_est_eliminatoire(monkeypatch):
    d = CONCEPTS["C1-bas"].depart
    monkeypatch.setattr(P, "FACTEUR_MAUVAIS_MOIS", 0.0)   # rien face à 12 m/s : pénalité, pas NO-GO
    r = evaluer("C1-bas", d)
    assert r["manque_P_debout_12"] == pytest.approx(r["P_min_debout_12"])
    assert r["penalite_vent"] >= P.K_PUISSANCE_VENT * r["P_min_debout_12"]
    assert not any("debout" in n for n, *_ in r["contraintes"])


def test_aileron_minimal_impose():
    for c in CONCEPTS.values():
        assert c.variables["AILERON_AIRE"][0] == P.AILERON_AIRE_MIN > 0


def test_aileron_reduit_le_crabe(monkeypatch):
    monkeypatch.setattr(P, "CHARGE_BORD", -20000.0)    # assez de puissance pour faire route à pleine vitesse
    d = CONCEPTS["C1-bas"].depart
    sans, avec = (evaluer("C1-bas", {**d, "AILERON_AIRE": s}) for s in (P.AILERON_AIRE_MIN, 0.08))
    assert avec["derive_deg"] < sans["derive_deg"]
    assert avec["R_appendices"] > sans["R_appendices"] and avec["M"] > sans["M"]
    assert avec["tirant_eau_max"] == pytest.approx(avec["T"] + d["AILERON_PROF"])


def test_criteres_de_vent_eliminatoires():
    d = CONCEPTS["C1-bas"].depart
    sauve = P.CHARGE_BORD
    try:
        P.CHARGE_BORD = 5000.0                       # plus rien pour la propulsion
        r = evaluer("C1-bas", d)
    finally:
        P.CHARGE_BORD = sauve
    assert r["P_dispo"] == 0.0 and r["P_dispo_mauvais"] == 0.0
    assert not r["go"] and "vitesse" in r["raison"] and r["penalite_vent"] > 0
