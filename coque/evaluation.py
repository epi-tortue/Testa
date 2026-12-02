"""Évaluation commune des concepts : stabilité, cas dégradés, vent, énergie, score.

Différences volontaires avec objectif.evaluer (conservé tel quel pour R0 historique) : fardage
latéral complet (silhouette), traînée d'appendices, masse des panneaux sur l'aire développée et
au vrai centroïde, deux tuyères, contrainte d'immersion des tuyères, LOA, ombrage, et cercle
complet de gîte (les cas dissymétriques sont calculés des deux bords).
"""
import math
from dataclasses import dataclass, field

import numpy as np
import trimesh
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

from . import params as P
from . import vent as W
from .composants import corps_loft
from .concepts import CONCEPTS, Assemblage
from .flottaison import Flotteur, eau_libre, volume_centroide
from .gz import PointMass, total_mass_and_cg, roll_inertia
from .manoeuvre import Tenue, puissance_disponible, puissances_minis
from .propulsion import Propulsion
from .stabilite import aire_gz, courbe_dense, equilibres_stables
from .objectif import K_PENALITE, SCORE_INVALIDE

def troncons(v, f, n):
    """Découpe un corps fermé (v, f) en n tronçons de même longueur selon x, chacun fermé par
    ses cloisons (plans de coupe bouchés). Liste de (v, f)."""
    m = trimesh.Trimesh(vertices=np.asarray(v, float), faces=np.asarray(f), process=True)
    x0, x1 = m.bounds[:, 0]
    out = []
    for i in range(n):
        a, b = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n
        t = m
        if i > 0:
            t = trimesh.intersections.slice_mesh_plane(t, plane_normal=[1, 0, 0], plane_origin=[a, 0, 0], cap=True)
        if i < n - 1:
            t = trimesh.intersections.slice_mesh_plane(t, plane_normal=[-1, 0, 0], plane_origin=[b, 0, 0], cap=True)
        out.append((np.asarray(t.vertices), np.asarray(t.faces)))
    return out


CAS = {"D1": "Tous les trous bouchés", "D2": "Trous d'une seule aile bouchés",
       "D3": "Eau : 10 % d'un creux, 3 % réparti dans une mousse", "D4": "Volume creux : 25 % d'eau",
       "D4m": "Mousse : 25 % d'eau concentrée (test extrême)",
       "D4mc": "Mousse cloisonnée en 4 : 25 % d'eau dans un tronçon (test extrême)",
       "D5": "+5 % de masse sur le pont", "D6": "+5 % de masse sous la coque",
       "D7": "Lest décalé de 3 cm", "D8": "Un plateau arraché"}
NON_ELIMINATOIRES = ("D4m", "D4mc")           # tests extrêmes : rapportés, signalés, jamais éliminatoires


@dataclass
class Etat:
    """Un bateau éventuellement dégradé : masses, corps présents, ailes bouchées, eau libre."""
    asm: Assemblage
    masses: list
    corps: tuple
    bouchees: frozenset = frozenset()
    eau: tuple | None = None               # (sommets, faces, volume) : eau libre
    symetrique: bool = True
    mk: float = P.MARGE_KG                 # marge sur KG, surcotée sur le maillage rapide
    mc: float = 0.0                        # surcote constante de GZ (maillage rapide)

    def __post_init__(self):
        self.M, self.cg = total_mass_and_cg(self.masses)
        self.flot = self.asm.flotteur
        self.inondables = [i for i in self.corps
                           if self.asm.corps[i].inondable and self.asm.corps[i].cote not in self.bouchees]

    def charge(self, phi):
        if self.eau is None:
            return self.M, self.cg
        v, f, vol = self.eau
        m = vol * P.RHO_EAU
        c = eau_libre(v, f, phi, vol)
        return self.M + m, (self.M * self.cg + m * c) / (self.M + m)

    def equilibre(self, phi, pleines=(), theta0=0.0, zg=0.0):
        """Une aile noyée garde son enveloppe et ajoute son vide (retranché) : seule sa paroi porte."""
        M, cg = self.charge(phi)
        vd = self.asm.vide_de
        act = tuple(i for i in self.corps if i not in pleines or i in vd) + tuple(sorted(vd[i] for i in pleines if i in vd))
        return self.flot.equilibre(phi, M, cg, act, theta0, True, zg)


@dataclass
class Bras:
    """Un bord de la courbe GZ : |phi| croissant, GZ orienté (> 0 = ramène à l'endroit)."""
    phi: np.ndarray
    gz: np.ndarray
    rows: list
    inond: dict = field(default_factory=dict)          # corps -> (dernier angle sec, angle noyé)
    apres: list = field(default_factory=list)          # (angle, gz) juste après noyade
    mk: float = P.MARGE_KG
    mc: float = 0.0

    def retire(self, phi):
        """Marge retranchée à GZ : KG relevé (en sin phi) et, sur le maillage rapide, une surcote
        constante (la marge en sin phi s'annule vers 180°, là où se jouent les pièges)."""
        phi = np.asarray(phi, float)
        return self.mk * np.sin(np.radians(phi)) + self.mc * np.minimum(phi / 10.0, 1.0)

    @property
    def rob(self):
        return self.gz - self.retire(self.phi)

    def points(self):
        """(phi, gz robuste) avec les points post-inondation, triés."""
        pts = list(zip(self.phi, self.rob)) + [(a, g - float(self.retire(a))) for a, g in self.apres]
        return np.array(sorted(pts))


def balayer(etat, angles, s=+1, sec=False):
    """Courbe d'un bord s, ailes noyées définitivement quand leur trou passe sous l'eau (sauf `sec`)."""
    pleines, rows, inond, apres = set(), [], {}, []
    th, zg, prec = 0.0, 0.0, 0.0

    def noye(i, e):
        return Flotteur.hauteur(etat.asm.corps[i].trou, e)[0] < 0

    for a in angles:
        while True:
            e = etat.equilibre(s * a, pleines, th, zg)
            neuf = [] if sec else [i for i in etat.inondables if i not in pleines and noye(i, e)]
            if not neuf:
                break
            lo, hi = prec, a
            for _ in range(P.N_BISSECT_INOND + 1):
                if hi <= lo:
                    break
                m = 0.5 * (lo + hi)
                em = etat.equilibre(s * m, pleines, th, zg)
                lo, hi = (lo, m) if any(noye(i, em) for i in neuf) else (m, hi)
            for i in neuf:
                inond[i] = (lo, hi)
            pleines.update(neuf)
            if hi < a:
                apres.append((hi, s * etat.equilibre(s * hi, pleines, th, zg)["GZ"]))
        rows.append(e)
        th, zg, prec = e["theta"], e["zw"], a
    return Bras(np.asarray(angles, float), s * np.array([r["GZ"] for r in rows]), rows, inond, apres, etat.mk, etat.mc)


def equilibres_cercle(br_d, br_g):
    """Équilibres stables sur ]-180°, 180°] de la courbe robuste (angles signés)."""
    d, g = br_d.points(), br_g.points()
    d, g = d[(d[:, 0] > 0.1) & (d[:, 0] < 179.9)], g[(g[:, 0] > 0.1) & (g[:, 0] < 179.9)]
    phi = np.concatenate([-g[::-1, 0], d[:, 0]])
    gz = np.concatenate([-g[::-1, 1], d[:, 1]])
    phi = np.append(phi, phi[0] + 360.0)               # bouclage par 180°
    gz = np.append(gz, gz[0])
    out = []
    for k in range(len(phi) - 1):
        if gz[k] < 0 <= gz[k + 1]:
            x = phi[k] + (phi[k + 1] - phi[k]) * (-gz[k]) / (gz[k + 1] - gz[k])
            out.append(float(x - 360.0 if x > 180.0 else x))
    return out


def pieges_secs(etat, angles):
    """Équilibres stables ailes sèches au-delà de PHI_PIEGE_MIN : (angle, immersion du trou le plus bas)."""
    out = []
    if not etat.inondables:
        return out
    ang = [a for a in angles if a >= P.PHI_PIEGE_MIN - 1e-9]
    for s in (+1,) if etat.symetrique else (+1, -1):
        b = balayer(etat, ang, s, sec=True)
        for a in equilibres_stables(b.phi, b.gz):
            e = etat.equilibre(s * a, (), b.rows[-1]["theta"], b.rows[-1]["zw"])
            out.append((s * a, max(-float(Flotteur.hauteur(etat.asm.corps[i].trou, e)[0]) for i in etat.inondables)))
    return out


def verdict(etat, pas=5.0):
    """Se redresse-t-il ? Unique équilibre stable, à moins de ANGLE_DROIT, et aucun piège ailes
    sèches. Pour un bateau symétrique, équivaut à GZ robuste > 0 sur ]0°, 180°[."""
    ang = np.arange(0.0, 180.0 + 1e-9, pas)
    try:
        d = balayer(etat, ang, +1)
        g = d if etat.symetrique else balayer(etat, ang, -1)
        if etat.symetrique:
            pts = d.points()
            m = (pts[:, 0] > 0.1) & (pts[:, 0] < 179.9)
            ok = bool(pts[m, 1].min() > 0)
            stables = [0.0] if ok else equilibres_cercle(d, d)
        else:
            stables = equilibres_cercle(d, g)
            ok = len(stables) == 1 and abs(stables[0]) <= P.ANGLE_DROIT
        pieges = pieges_secs(etat, ang)
    except ValueError:
        return dict(ok=False, coule=True, deficit=0.1, AVS=0.0, stables=[], pieges=[], bras=None, gz_min=-0.1)
    ok_p = all(p >= P.PROFONDEUR_TROU_MIN for _, p in pieges)
    gz_min, avs = np.inf, 180.0
    for b in (d, g):
        q = b.points()
        m = (q[:, 0] >= P.ANGLE_DROIT) & (q[:, 0] < 179.9)
        gz_min = min(gz_min, float(q[m, 1].min()))
        i = int(np.argmax(q[:, 1]))
        for k in range(i, len(q) - 1):
            if q[k, 1] > 0 >= q[k + 1, 1] and q[k + 1, 0] < 179.9:
                avs = min(avs, float(q[k, 0] + (q[k + 1, 0] - q[k, 0]) * q[k, 1] / (q[k, 1] - q[k + 1, 1])))
                break
    deficit = 0.0 if ok and ok_p else max(0.0, -gz_min) + sum(max(0.0, P.PROFONDEUR_TROU_MIN - p) for _, p in pieges)
    return dict(ok=bool(ok and ok_p), coule=False, deficit=deficit, AVS=avs, stables=stables, pieges=pieges,
                bras=(d, g), gz_min=gz_min)


# ------------------------------------------------------------------ cas dégradés
def etat_intact(asm):
    return Etat(asm, asm.masses, tuple(range(len(asm.corps))), symetrique=asm.symetrique, mk=asm.mk, mc=asm.mc)


def dome(asm):
    """Volume fermé sous le dôme (livet -> pont), pour EAU_PONT_CLOISONNE."""
    c = asm.coque
    an = [r[r[:, 2] >= c.CREUX - 1e-6] for r in c.anneaux]
    if len({len(r) for r in an}) != 1:
        return None
    return corps_loft("dôme", np.array(an))


def etats_degrades(asm, cas, e0):
    """Liste de (libellé, Etat) pour un cas : plusieurs si plusieurs volumes sont concernés."""
    base = dict(asm=asm, masses=asm.masses, corps=tuple(range(len(asm.corps))), symetrique=asm.symetrique, mk=asm.mk, mc=asm.mc)
    cotes = {k.cote for k in asm.corps if k.inondable}
    M = sum(m.mass_kg for m in asm.masses)

    def avec(*ajouts, **kw):
        return Etat(**{**base, "masses": asm.masses + list(ajouts), **kw})

    if cas == "D1":
        return [("", avec(bouchees=frozenset(cotes)))]
    if cas == "D2":
        return [("", avec(bouchees=frozenset({+1}), symetrique=False))]
    if cas == "D4m":                                    # mousse : 25 % concentrés, le plus loin possible
        out = []
        c0 = volume_centroide(asm.corps[0].v, asm.corps[0].f)[1]
        for k in asm.corps:
            if k.mousse:
                V, c = volume_centroide(k.v, k.f)
                phi = math.degrees(math.atan2(c[1] - c0[1], -(c[2] - c0[2])))   # « bas » = vers l'extérieur
                ce = eau_libre(k.v, k.f, phi, P.EAU_D4_MOUSSE * V)
                out.append((k.nom, avec(PointMass("eau " + k.nom, P.EAU_D4_MOUSSE * V * P.RHO_EAU, *ce))))
        return out
    if cas == "D4mc":                                   # mousse cloisonnée : 25 % d'un seul tronçon sur N
        out = []
        c0 = volume_centroide(asm.corps[0].v, asm.corps[0].f)[1]
        for k in asm.corps:
            if not k.mousse:
                continue
            for j, (v, f) in enumerate(troncons(k.v, k.f, P.TRONCONS_CRETE)):
                V, c = volume_centroide(v, f)
                if V < 1e-7:
                    continue
                phi = math.degrees(math.atan2(c[1] - c0[1], -(c[2] - c0[2])))
                ce = eau_libre(v, f, phi, P.EAU_D4_MOUSSE * V)
                out.append((f"{k.nom} {j + 1}/{P.TRONCONS_CRETE}",
                            avec(PointMass(f"eau {k.nom} {j + 1}", P.EAU_D4_MOUSSE * V * P.RHO_EAU, *ce))))
        return out
    if cas in ("D3", "D4"):
        fr, out = (P.EAU_D3 if cas == "D3" else P.EAU_D4), []
        for k in asm.corps:
            if k.mousse and cas == "D3":                # mousse : eau absorbée, répartie, au centroïde
                V, c = volume_centroide(k.v, k.f)
                out.append((k.nom, avec(PointMass("eau " + k.nom, P.EAU_D3_MOUSSE * V * P.RHO_EAU, *c))))
            elif k.caisson:
                out.append((k.nom, avec(eau=(k.v, k.f, fr * k.volume))))
        if asm.v_dome > 1e-6:
            k = (dome(asm) if P.EAU_PONT_CLOISONNE else None) or asm.corps[0]
            out.append(("pont intérieur", avec(eau=(k.v, k.f, fr * asm.v_dome))))
        return out
    if cas == "D5":
        a = np.array([p.aire_proj for p in asm.panneaux])
        c = (np.array([p.c for p in asm.panneaux]) * a[:, None]).sum(0) / a.sum()
        return [("", avec(PointMass("fouling pont", P.FOULING_FRAC * M, c[0], 0.0, c[2])))]
    if cas == "D6":
        k = asm.corps[0]
        t = k.v[k.f]
        ar = 0.5 * np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1)
        cc = t.mean(1)
        m = Flotteur.hauteur(cc, e0) < 0
        c = (cc[m] * ar[m, None]).sum(0) / ar[m].sum()
        return [("", avec(PointMass("fouling coque", P.FOULING_FRAC * M, c[0], 0.0, c[2])))]
    if cas == "D7":
        ms = [PointMass(m.name, m.mass_kg, m.x, m.y + P.DECALAGE_LEST * (m.name == "lest interne"), m.z)
              for m in asm.masses]
        return [("", avec(masses=ms, symetrique=False))]
    if cas == "D8":
        i = next(i for i, k in enumerate(asm.corps) if k.plateau and k.cote > 0)
        nom = asm.corps[i].nom
        ms = [m for m in asm.masses if m.name not in (nom, "panneaux " + nom)]
        return [("", avec(masses=ms, corps=tuple(j for j in base["corps"] if j != i), symetrique=False))]
    raise KeyError(cas)


def evaluer_degrades(asm, e0, pas=5.0):
    """{cas: verdict du pire volume concerné} pour tous les cas applicables."""
    out = {}
    for cas in asm.concept.cas():
        vs = []
        etats = etats_degrades(asm, cas, e0)
        if not etats:
            continue
        for lib, et in etats:
            v = verdict(et, pas)
            M, cg = et.charge(0.0)
            v.update(volume=lib, M=float(M), KG=float(cg[2]))
            vs.append(v)
        out[cas] = min(vs, key=lambda v: (v["ok"], v["gz_min"]))
        out[cas]["tous"] = {v["volume"]: v["ok"] for v in vs}
        if cas in NON_ELIMINATOIRES:
            out[cas]["eliminatoire"] = False
            out[cas]["alerte"] = bool(not out[cas]["ok"] or out[cas]["gz_min"] < P.ALERTE_D4_MOUSSE)
    return out


# ------------------------------------------------------------------ vent
def silhouette(asm, e0):
    """(aire émergée, hauteur du centroïde au-dessus de l'eau, aire immergée) de la silhouette
    latérale au repos, tous corps confondus (union : rien n'est compté deux fois)."""
    polys = []
    ct, st = math.cos(e0["theta"]), math.sin(e0["theta"])
    for k in asm.corps:
        z, x = k.anneaux[:, :, 2], k.anneaux[:, 0, 0]
        c = np.vstack([np.column_stack([x, z.max(1)]), np.column_stack([x, z.min(1)])[::-1]])
        polys.append(Polygon(np.column_stack([c[:, 0], st * c[:, 0] + ct * (c[:, 1] - e0["zw"])])).buffer(0))
    u = unary_union(polys)
    x0, z0, x1, z1 = u.bounds
    haut, bas = u.intersection(box(x0 - 1, 0, x1 + 1, z1 + 1)), u.intersection(box(x0 - 1, z0 - 1, x1 + 1, 0))
    return haut.area, haut.centroid.y, bas.area


# ------------------------------------------------------------------ évaluation
def evaluer(code, val, pas=5.0, degrades=False, fin=False, phase2=False):
    """Évaluation complète d'un concept. `fin` = maillage complet ; `phase2` = score pénalisé par
    les cas dégradés éliminatoires. Géométrie impossible ou aménagement impossible -> score invalide."""
    con = CONCEPTS[code] if isinstance(code, str) else code
    res = dict(code=con.code, valeurs=dict(val), valide=False, go=False, score=SCORE_INVALIDE, raison="")
    if not P.section_valide(val["B_MAX"], val["CREUX"], val["DEADRISE"], val["FLARE"]):
        res["raison"] = "section dégénérée"
        return res
    try:
        return _evaluer(con, Assemblage(con, val, fin), res, pas, degrades or phase2, phase2, fin)
    except (ValueError, AssertionError, np.linalg.LinAlgError) as exc:
        res.update(raison=f"rejeté : {exc}", valide=False, go=False, score=SCORE_INVALIDE)
        return res


def _evaluer(con, asm, res, pas, degrades, phase2, fin):
    c = asm.coque
    ml, md = (0.0, 0.0) if fin else (P.MARGE_MAILLAGE, P.MARGE_MAILLAGE_DEG)
    asm.mk, asm.mc = P.MARGE_KG + ml, ml
    vides = [(i, k.vide) for i, k in enumerate(asm.corps) if k.vide is not None]
    asm.vide_de = {i: len(asm.corps) + j for j, (i, _) in enumerate(vides)}
    asm.flotteur = Flotteur([(k.v, k.f) for k in asm.corps] + [vd for _, vd in vides], P.RHO_EAU)
    et = etat_intact(asm)
    M, cg = et.M, et.cg
    res.update(asm=asm, M=float(M), KG=float(cg[2]), LCG=float(cg[0]))
    v = verdict(et, pas)
    if v["coule"]:
        res.update(raison="coule", score=0.9 * SCORE_INVALIDE)
        return res
    d, g = v["bras"]
    e0 = d.rows[0]
    res.update(e0=e0, intact=v)
    T = -float(Flotteur.hauteur(asm.corps[0].v, e0).min())
    fb = float(Flotteur.hauteur([c.X_MAITRE * c.L_COQUE, 0.0, c.CREUX], e0)[0])
    gz2 = [et.equilibre(s * P.PHI_GM0, (), e0["theta"], e0["zw"])["GZ"] for s in (+1, -1)]
    gm0 = (gz2[0] - gz2[1]) / (2 * math.radians(P.PHI_GM0)) - asm.mk

    # ---- vent
    a_lat, z_lat, a_imm = silhouette(asm, e0)
    a_tot = a_lat + P.ANTENNES_AIRE
    z_ant = fb + c.HAUTEUR_BOMBE + P.ANTENNES_Z
    h_lat = (a_lat * z_lat + P.ANTENNES_AIRE * z_ant) / a_tot + 0.5 * T
    larges = [k for k in asm.corps if k.cote]
    contact, garde = 90.0, math.inf
    for k in larges:
        h = Flotteur.hauteur(k.v, e0)
        garde = min(garde, float(h.min()))
        contact = min(contact, float(np.degrees(np.arctan2(np.clip(h, 0, None), np.abs(k.v[:, 1]) + 1e-9)).min()))
    fard = (a_tot, h_lat, asm.aire_plan(), fb + 0.5 * T)
    gite7 = gite10 = 0.0
    aire60 = math.inf
    for b in (d,) if et.symetrique else (d, g):
        inon, apr = {+1: None, -1: None}, {+1: None, -1: None}
        for s, (a, gz) in zip((+1, -1), b.apres):
            inon[s], apr[s] = a, gz - float(b.retire(a))
        pd, gd = courbe_dense(b.phi, b.rob, gm0, inon, apr, contact=contact if larges else None)
        gite7 = max(gite7, W.gite_sous_vent(pd, gd, P.VENT_MOYEN, M, *fard))
        gite10 = max(gite10, W.gite_sous_vent(pd, gd, P.VENT_GITE, M, *fard))
        aire60 = min(aire60, aire_gz(pd, gd))
    F_lat = 0.5 * P.RHO_AIR * P.VENT_GITE ** 2 * P.CD_FARDAGE * a_tot

    # ---- tuyères, longueur, largeur
    im = math.inf
    for s in (+1, -1):
        e = et.equilibre(s * P.GITE_IMMERSION_MOTEURS, (), e0["theta"], e0["zw"])
        im = min(im, -float(Flotteur.hauteur(np.array(asm.hauts_tuyeres), e).max()))
    x1 = max([asm.x_max] + [float(k.v[:, 0].max()) for k in asm.corps])
    x0 = min(float(k.v[:, 0].min()) for k in asm.corps)
    loa = x1 - x0 + P.RESERVE_ANTENNES_LOA
    largeur = 2 * max(float(np.abs(k.v[:, 1]).max()) for k in asm.corps)

    if asm.aire_projetee() <= 0:
        res.update(raison="aucune bande de panneaux (dessus du pont trop large pour la coque)", score=0.9 * SCORE_INVALIDE)
        return res

    # ---- énergie
    v_q = sum(k.volume for k in asm.corps if k.nom == "quillon")
    prop = Propulsion(c.mesh, masse=M - P.RHO_EAU * v_q, x_cg=res["LCG"], deadrise_deg=asm.val["DEADRISE"],
                      vent=P.VENT_APPARENT, aire_frontale_extra=asm.frontal)
    h = prop.carene.resoudre()
    if h is None:
        res.update(raison="coule (hydro)", score=0.9 * SCORE_INVALIDE)
        return res
    e = prop.energie(P.V_CROISIERE, 1000.0)
    R_app = P.FACTEUR_TRAINEE_APPENDICES * sum(a.trainee(P.V_CROISIERE) for a in asm.appendices)

    # ---- tenue de route par vent fort (le quillon est déjà dans la silhouette immergée)
    def r_eau(u):
        return prop.resistance(u)[0] - prop._r_air(u) if u > 1e-3 else 0.0

    def r_app(u):
        return P.FACTEUR_TRAINEE_APPENDICES * sum(a.trainee(u) for a in asm.appendices) if u > 1e-3 else 0.0
    a_der = a_imm + sum(a.A_lat for a in asm.appendices if a.nom != "quillon")
    omb = asm.ombrage()
    utile = sum(p.aire_proj * (1 - omb[p.nom]) for p in asm.panneaux)
    prod = P.TAUX_COUVERTURE * utile * P.SOLAIRE_WH_M2_JOUR * math.cos(math.radians(min(gite7, 90.0)))
    p_brut = puissance_disponible(prod, marge_vagues=False)            # éliminatoire
    p_moy, p_mauvais = puissance_disponible(prod), puissance_disponible(prod, mauvais_mois=True)
    tn = Tenue(r_eau, r_app, a_tot, prop.aire_frontale(), a_der, T, *asm.aileron, puissance=p_brut)
    vu = tn.vitesse_utile()                                # journée moyenne, sans marge : éliminatoire
    tn.puissance = p_moy
    vd10 = tn.vent_debout(P.VENT_DEBOUT)                   # journée moyenne, avec marge
    tn.puissance = p_mauvais
    vd12 = tn.vent_debout(P.VENT_DEBOUT_FORT)              # mauvais mois, avec marge
    # valeur du critère : la vitesse ; sans solution, la poussée qui manque / 100 N (< 0, continu)
    k_vu = vu["V"] if vu["V"] > 0 else min(0.0, vu["reserve"]) / 100.0
    pmin = puissances_minis(tn)
    manque = dict(travers=max(0.0, pmin["travers"] - p_moy), debout_10=max(0.0, pmin["debout_10"] - p_moy),
                  debout_12=max(0.0, pmin["debout_12"] - p_mauvais))
    if math.isinf(manque["travers"]):                      # aucune route tenable : borné, le critère éliminatoire joue
        manque["travers"] = p_moy + 50.0
    pen_vent = P.K_PUISSANCE_VENT * sum(manque.values())
    Rt = e["Rt"] + R_app
    E_km = Rt * 1000.0 / (P.RENDEMENT_PROP * P.RENDEMENT_CHAINE) / 3600.0
    sp = prod / E_km

    # ---- contraintes : (nom, valeur, seuil, sens, points par unité, unité, échelle d'affichage)
    kk, ka = K_PENALITE, K_PENALITE * 1e-3
    q = np.vstack([d.points(), g.points()])
    gz_tot = float(q[(q[:, 0] > 0.5) & (q[:, 0] < 179.5), 1].min())
    gz_b = float(min(b.rob[(b.phi >= P.PLAGE_GZ_MIN[0]) & (b.phi <= P.PLAGE_GZ_MIN[1])].min() for b in (d, g)))
    ct = [("GZ_min [90°,170°] (KG+1cm)", gz_b, P.MARGE_GZ_MIN, ">=", kk, "cm", 100),
          ("GZ_min ]0°,180°[ (KG+1cm)", gz_tot, 0.0, ">=", kk, "cm", 100),
          ("GM0 (KG+1cm)", gm0, P.GM0_MIN, ">=", kk, "cm", 100),
          ("aire GZ 0-60°", aire60, P.AIRE_GZ_MIN, ">=", kk, "mm.rad", 1000),
          (f"gîte sous {P.VENT_GITE:.0f} m/s", gite10, P.GITE_VENT_MAX, "<=", ka, "°", 1),
          (f"gîte sous {P.VENT_MOYEN:.0f} m/s", gite7, P.GITE_MOYENNE_MAX, "<=", ka, "°", 1),
          ("franc-bord", fb, P.FRANC_BORD_MINI, ">=", kk, "cm", 100),
          ("immersion des tuyères", im, 0.0, ">=", kk, "cm", 100),
          (f"vitesse utile, travers {P.VENT_TRAVERS:.0f} m/s", k_vu, P.V_UTILE_MIN, ">=", P.K_V_UTILE, "m/s", 1),
          ("assiette au repos", abs(math.degrees(e0["theta"])), P.ASSIETTE_MAX, "<=", ka, "°", 1),
          ("LOA", loa, P.LOA_MAX, "<=", kk, "m", 1),
          ("largeur hors-tout", largeur, con.b_max + 2 * P.AILE_JEU - (P.MARGE_LARGEUR_RAPIDE if ml else 0.0), "<=", kk, "m", 1)]
    if larges:
        ct += [("garde des ailes/plateaux", garde, 0.0, ">=", kk, "cm", 100),
               ("contact - gîte moyenne", contact - gite7, P.MARGE_CONTACT_AILE, ">=", ka, "°", 1)]
    if con.ouvertures:
        bas = min((b.inond[i][0] for b in (d, g) for i in b.inond), default=180.0)
        prof = min((p for _, p in v["pieges"]), default=math.inf)
        res.update(inondation=bas, profondeur_trou=None if math.isinf(prof) else prof)
        ct += [("inondation aile basse", bas, P.PHI_INONDATION_MIN, ">=", ka, "°", 1),
               ("inondation - gîte fort", bas - gite10, P.MARGE_INOND_VENT, ">=", ka, "°", 1),
               ("trous au piège ailes sèches", min(prof, 1.0), P.PROFONDEUR_TROU_MIN, ">=", kk, "cm", 100)]
    ct = [(n, x, s + (1 if sens == ">=" else -1) * (md if u == "°" else ml if u == "cm" and "GZ" not in n else 0.0),
           sens, k, u, f) for n, x, s, sens, k, u, f in ct]
    deficits = [(n, max(0.0, (s - x) if sens == ">=" else (x - s)) * k) for n, x, s, sens, k, _, _ in ct]
    pen = sum(p for _, p in deficits)
    viol = [n for n, p in deficits if p > 1e-9]
    pen += pen_vent                                    # manques de puissance au vent : pénalités douces, pas un NO-GO
    if not v["ok"] and not viol:
        viol.append("ne se redresse pas (équilibre stable hors de ±20°)")
        pen += P.PENALITE_CAS_DEGRADE
    q90 = [a for a in v["stables"] if 60 <= abs(a) <= 120] + [a for a, _ in v["pieges"] if 60 <= abs(a) <= 120]
    pm = d.points() if d.rob.max() <= g.rob.max() else g.points()
    res.update(valide=True, go=not viol, raison=" ; ".join(viol), contraintes=ct, score_prop=float(sp),
               penalite=float(pen), score=float(sp - pen), T=T, franc_bord=fb, GM0=gm0, aire_60=aire60, gite_7=gite7,
               gite_10=gite10, GZ_max=float(pm[:, 1].max()), phi_GZmax=float(pm[pm[:, 1].argmax(), 0]), GZ_min=gz_b,
               GZ_min_tot=gz_tot, AVS=v["AVS"], stable_90=bool(q90), contact=contact,
               periode_roulis=W.periode_roulis(roll_inertia(asm.masses, cg), M, gm0),
               assiette=math.degrees(e0["theta"]), immersion_tuyeres=im, LOA=loa, largeur=largeur,
               A_lat=a_tot, F_lat=F_lat, derive_deg=vu["crabe"], v_utile=vu["V"], reserve_travers=vu["reserve"],
               v_fond_10=vd10["V"], marge_debout_10=vd10["marge"], v_fond_12=vd12["V"], marge_debout_12=vd12["marge"],
               penalite_vent=float(pen_vent), P_dispo_brut=p_brut, P_dispo=p_moy, P_dispo_mauvais=p_mauvais,
               manque_P_travers=manque["travers"], manque_P_debout_10=manque["debout_10"], manque_P_debout_12=manque["debout_12"], P_min_travers=pmin.get("travers"), P_min_debout_10=pmin.get("debout_10"),
               P_min_debout_12=pmin.get("debout_12"), aileron_aire=asm.aileron[0], aileron_prof=asm.aileron[1],
               tirant_eau_max=T + asm.aileron[1], aire_plan=asm.aire_plan(),
               hydro=h, Rt=float(Rt), R_air=float(e["R_air"]), R_appendices=float(R_app),
               R_carene=float(e["Rt"] - e["R_air"]), E_Wh_km=float(E_km), aire_proj=asm.aire_projetee(),
               aire_dev=asm.aire_developpee(), production=float(prod), perte_ombrage=1 - utile / asm.aire_projetee(),
               M_panneaux=P.M_SURF_SOLAIRE * asm.aire_developpee(), aire_strat=asm.aire_strat,
               n_creux=asm.n_creux, n_ouvertures=asm.n_ouvertures, t_remplissage=asm.t_remplissage,
               jours_bouchage=asm.jours_bouchage)
    if degrades:
        res["degrades"] = dg = evaluer_degrades(asm, e0, pas)
        elim = {c: x for c, x in dg.items() if c not in NON_ELIMINATOIRES}
        res["n_echecs"] = sum(not x["ok"] for x in elim.values())
        res["alertes"] = [c for c, x in dg.items() if x.get("alerte")]
        res["penalite_degrades"] = float(sum(P.PENALITE_CAS_DEGRADE + kk * x["deficit"]
                                             for x in elim.values() if not x["ok"]))
        if phase2:
            res["score"] -= res["penalite_degrades"]
    return res
