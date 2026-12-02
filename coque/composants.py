"""Composants assemblés par un concept sur une CoqueMesh : ailes inondables ou scellées, crête,
plateaux solaires, quillon, tuyères. Chaque composant ajoute à l'assemblage des corps flottants,
des masses, des panneaux et des appendices. Aucun ne se recouvre : les volumes s'additionnent.
"""
import math
from dataclasses import dataclass, field

import numpy as np

from . import params as P
from .ailes import Ailes
from .gz import PointMass
from .geometrie import loft
from .flottaison import volume_centroide
from .propulsion import Propulsion


@dataclass
class Corps:
    nom: str
    v: np.ndarray
    f: np.ndarray
    anneaux: np.ndarray                 # (n, m, 3) : silhouette et coupes
    inondable: bool = False
    cote: int = 0                       # +1 tribord, -1 bâbord, 0 axial
    trou: np.ndarray | None = None
    mousse: bool = False                # volume scellé plein : D3/D4
    caisson: bool = False               # volume scellé creux : D3/D4, eau libre
    plateau: bool = False
    vide: tuple | None = None           # (sommets, faces retournées) : vide d'une aile noyée
    masses: list = field(default_factory=list)      # masses solidaires du corps

    @property
    def volume(self):
        return volume_centroide(self.v, self.f)[0]

    @property
    def aire(self):
        t = self.v[self.f]
        return float(0.5 * np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1).sum())


@dataclass
class Panneau:
    nom: str
    aire_proj: float
    aire_dev: float
    c: tuple                            # centroïde (x, y, z)
    cote: int = 0
    y: tuple | None = None              # (y0, y1, z) de la bande : ombrage ; None = pas d'ombre portée


@dataclass
class Appendice:
    nom: str
    S: float                            # surface mouillée [m2]
    L: float                            # longueur de référence (Reynolds) [m]
    A_front: float
    cd_forme: float
    A_lat: float = 0.0

    def trainee(self, V):
        q = 0.5 * P.RHO_EAU * V * V
        return q * (self.S * Propulsion._cf(V * self.L / P.NU_EAU) + self.cd_forme * self.A_front)


def corps_loft(nom, anneaux, **kw):
    """Corps fermé orienté vers l'extérieur depuis des anneaux (le bouchon du loft suffit)."""
    v, f, _ = loft(anneaux)
    if volume_centroide(v, f)[0] < 0:
        f = f[:, ::-1]
    return Corps(nom, v, f, np.asarray(anneaux), **kw)


def pont_z(coque, x, y):
    """Cote du pont en (x, y), lue sur les anneaux de la coque (trapèze ou pont bombé) ; CREUX
    au-delà du livet. x scalaire ou tableau, y scalaire."""
    xs = np.atleast_1d(np.asarray(x, float))
    X = coque.anneaux[:, 0, 0]
    out = np.empty(len(xs))
    for j, u in enumerate(xs):
        i = int(np.clip(np.searchsorted(X, u), 1, len(X) - 1))
        t = float(np.clip((u - X[i - 1]) / (X[i] - X[i - 1]), 0.0, 1.0))
        r = (1 - t) * coque.anneaux[i - 1] + t * coque.anneaux[i]
        h = r[r[:, 2] >= coque.CREUX - 1e-6]
        o = np.argsort(h[:, 1])
        out[j] = np.interp(y, h[o, 1], h[o, 2], left=coque.CREUX, right=coque.CREUX)
    return out if np.ndim(x) else float(out[0])


def bande_pont(coque):
    """(x0, x1, largeur) de la bande de panneaux du pont trapézoïdal : stations où le dessus a
    sa pleine largeur, moins LONG_TRAPPE à l'avant (même règle qu'energie.bande_pont, mais avec la
    largeur de dessus de cette coque). None sans bande."""
    w = coque.PONT_DESSUS
    if w <= 0:
        return None
    x = coque.X[coque.demi_dessus >= w / 2 - 1e-9]
    if len(x) == 0 or x[0] + P.LONG_TRAPPE >= x[-1]:
        return None
    return float(x[0] + P.LONG_TRAPPE), float(x[-1]), float(w)


def bande(nom, aire, dev, c, s, y0, y1, z):
    return Panneau(nom, float(aire), float(dev), c, s, (s * y0, s * y1, z))


class AilesInondables:
    """Modèle de ailes.py, inchangé. `cotes` : les ailes inondables ; les autres sont scellées en
    mousse. `fentes` : ouvertures côté pont (C3) au lieu de la rive extérieure (R0)."""

    def __init__(self, cotes=(+1, -1), fentes=False, creuses=False):
        self.cotes, self.fentes, self.creuses = tuple(cotes), fentes, creuses

    def ajouter(self, a, val):
        c = a.coque
        ailes = Ailes.depuis_coque(c, val["AILE_LARGEUR"], val["AILE_EPAISSEUR"], val["AILE_BORD"])
        a.ailes = ailes
        xs = np.linspace(ailes.x0, ailes.x1, P.N_SECTIONS_AILE)
        y_flanc = c.demi_largeur_max(c.CREUX - val["AILE_EPAISSEUR"] - val["AILE_BORD"] - 0.005,
                                     c.CREUX + 0.005) + P.AILE_JEU
        y_in = np.interp(xs, c.X, y_flanc)
        zt = c.CREUX
        zi, ze = zt - val["AILE_EPAISSEUR"], zt - val["AILE_EPAISSEUR"] - val["AILE_BORD"]
        for s in (+1, -1):
            contour = ((y_in, zt), (y_in + ailes.largeur, zt), (y_in + ailes.largeur, ze), (y_in, zi))
            an = np.stack([np.column_stack([xs, s * y, np.full_like(xs, z)]) for y, z in contour], axis=1)
            inond = s in self.cotes
            k = corps_loft(f"aile {'tribord' if s > 0 else 'bâbord'}", an, inondable=inond, cote=s,
                           mousse=not inond and not self.creuses, caisson=not inond and self.creuses)
            if inond:
                trou = ailes.trous[s].copy()
                if self.fentes:
                    trou[1] = s * (np.interp(trou[0], xs, y_in) + P.C3_RETRAIT_FENTE)
                k.trou = trou
                # vide intérieur (paroi EP_PAROI_AILE sans mousse, comme ailes.py) : noyée, l'aile
                # porte encore par sa paroi ; le vide est retranché (faces retournées)
                e = P.EP_PAROI_AILE
                xi = xs.copy()
                xi[0] += e
                xi[-1] -= e
                ci = ((y_in + e, zt - e), (y_in + ailes.largeur - e, zt - e), (y_in + ailes.largeur - e, ze + e),
                      (y_in + e, zi + e))
                vd = corps_loft("vide", np.stack([np.column_stack([xi, s * y, np.full_like(xi, z)]) for y, z in ci], axis=1))
                k.vide = (vd.v, vd.f[:, ::-1].copy())
            cg = volume_centroide(k.v, k.f)[1]
            k.masses.append(PointMass(k.nom, ailes.aire_coque(s) * P.M_SURF_AILE, *ailes.centroide(s)))
            if not inond and not self.creuses:
                k.masses.append(PointMass(f"mousse {k.nom}", k.volume * P.RHO_MOUSSE, *cg))
            a.corps.append(k)
            im = len(xs) // 2
            ym = s * (y_in.mean() + ailes.largeur / 2)
            a.panneaux.append(bande(k.nom, ailes.aire_plan(s), ailes.aire_plan(s),
                                    (0.5 * (xs[0] + xs[-1]), ym, zt + 0.005), s,
                                    y_in[im], y_in[im] + ailes.largeur, zt))
        a.frontal += ailes.aire_frontale()
        if self.cotes:
            n, A, d = ((P.C3_N_FENTES, P.C3_FENTE_LARGEUR * P.C3_FENTE_LONGUEUR, P.C3_FENTE_LARGEUR) if self.fentes
                       else (P.R0_N_TROUS, math.pi / 4 * P.R0_DIAMETRE ** 2, P.R0_DIAMETRE))
            # Remplissage : l'eau par les trous, l'air par les évents (air ~840 fois moins dense,
            # donc rarement limitant). R0 : la moitié des trous sert d'évents.
            A_ev = P.C3_N_EVENTS * math.pi / 4 * P.C3_EVENT_DIAMETRE ** 2 if self.fentes else n * A / 2
            A_eau = n * A if self.fentes else n * A / 2
            A_eff = min(A_eau, A_ev * math.sqrt(P.RHO_EAU / P.RHO_AIR))
            h = ailes.epaisseur + ailes.bord
            a.t_remplissage = ailes.volume(+1) / (P.CD_ORIFICE * A_eff * math.sqrt(P.G * h))
            a.n_ouvertures = len(self.cotes) * (n + (P.C3_N_EVENTS if self.fentes else 0))
            a.jours_bouchage = 1000 * d / (2.0 * 1000 * P.CROISSANCE_ANATIFES)
            a.n_creux += len(self.cotes)
        if self.creuses:
            a.n_creux += 2


class AilesScellees(AilesInondables):
    """Mêmes caissons, étanches et remplis de mousse (ou creux : `creuses`)."""

    def __init__(self, creuses=False):
        super().__init__(cotes=(), creuses=creuses)


class PanneauxPont:
    """Panneaux sur la bande plate du pont trapézoïdal (les flancs ne portent rien)."""

    def ajouter(self, a, val):
        c = a.coque
        b = bande_pont(c)
        if b is None:
            return
        x0, x1, w = b
        A = w * (x1 - x0)
        z = float(pont_z(c, 0.5 * (x0 + x1), 0.0))
        a.panneaux.append(Panneau("pont", A, A, (0.5 * (x0 + x1), 0.0, z + 0.005)))


class Crete:
    """Bloc étanche sur le pont, biseauté aux deux bouts, relevé de CRETE_RELEVE à l'arrière."""

    def __init__(self, creuse=False):
        self.creuse = creuse

    def ajouter(self, a, val):
        c = a.coque
        lg = min(val["CRETE_LONGUEUR"], c.L_COQUE)
        x0 = min(max(val["CRETE_X"] * c.L_COQUE - lg / 2, 0.0), c.L_COQUE - lg)
        w, h, dh = val["CRETE_LARGEUR"], val["CRETE_HAUTEUR"], val["CRETE_RELEVE"]
        r = min(P.CRETE_RAMPE, lg / 3)
        xs = np.concatenate([np.linspace(x0, x0 + r, 7), np.linspace(x0 + r, x0 + lg - r, 16)[1:],
                             np.linspace(x0 + lg - r, x0 + lg, 7)[1:]])
        t = np.clip(np.minimum((xs - x0) / r, (x0 + lg - xs) / r), 0.0, 1.0)
        hx = (h + dh * (xs - x0) / lg) * (P.CRETE_RAMPE_FRAC + (1 - P.CRETE_RAMPE_FRAC) * t)
        zt = c.CREUX + c.HAUTEUR_BOMBE + hx
        wt = w * P.CRETE_DEPOUILLE
        o = np.ones_like(xs)
        # dessous : suit le pont (9 points). Le pont est convexe : une corde entre deux points posés
        # dessus passerait dedans. Chaque point prend donc le maximum du pont sur ses voisins (en y et
        # sur les stations voisines) : enveloppe garantie, quel que soit le pont (trapèze ou bombé).
        ys = np.linspace(-w / 2, w / 2, 9)
        yf = np.linspace(-w / 2, w / 2, 65)
        Z = np.array([pont_z(c, xs, y) for y in yf]).T                   # (stations, y fins)
        Z = np.maximum(Z, np.maximum(np.roll(Z, 1, 0), np.roll(Z, -1, 0)))
        Z[0], Z[-1] = Z[:2].max(0), Z[-2:].max(0)
        pas = ys[1] - ys[0]
        dessous = [(y, Z[:, np.abs(yf - y) <= pas + 1e-9].max(1) + P.AILE_JEU) for y in ys]
        contour = [(w / 2 * 1.0, dessous[-1][1]), (wt / 2, zt), (-wt / 2, zt)] + dessous[:-1]
        an = np.stack([np.column_stack([xs, y * o, z]) for y, z in contour], axis=1)
        k = corps_loft("crête", an, mousse=not self.creuse, caisson=self.creuse)
        V, cg = volume_centroide(k.v, k.f)
        k.masses.append(PointMass("crête peau", k.aire * (P.M_SURF_COQUE if self.creuse else P.M_SURF_PEAU_CRETE), *cg))
        if self.creuse:
            a.n_creux += 1
        else:
            k.masses.append(PointMass("crête mousse", V * P.RHO_MOUSSE_CRETE, *cg))
            n = P.CLOISONS_CRETE                        # cloisons étanches : n tronçons de même longueur
            for j in range(1, n if n > 1 else 0):
                xb = x0 + lg * j / n
                y = np.array([np.interp(xb, xs, an[:, i, 1]) for i in range(an.shape[1])])
                z = np.array([np.interp(xb, xs, an[:, i, 2]) for i in range(an.shape[1])])
                cr = y * np.roll(z, -1) - np.roll(y, -1) * z
                A = cr.sum() / 2
                zc = ((z + np.roll(z, -1)) * cr).sum() / (6 * A)
                k.masses.append(PointMass(f"cloison crête {j}", abs(A) * P.M_SURF_CLOISON_CRETE, xb, 0.0, zc))
        a.corps.append(k)
        a.frontal += w * (h + dh)
        x1, x2 = x0 + r, x0 + lg - r
        zm = c.CREUX + c.HAUTEUR_BOMBE + h + dh / 2
        a.panneaux.append(Panneau("crête", wt * (x2 - x1), wt * math.hypot(x2 - x1, dh * (x2 - x1) / lg),
                                  ((x1 + x2) / 2, 0.0, zm + 0.005)))


class PlateauxSolaires:
    """Plateaux minces pleins, posés sur le pont de part et d'autre de la crête."""

    def ajouter(self, a, val):
        c = a.coque
        y0 = val.get("CRETE_LARGEUR", 0.0) / 2 + P.AILE_JEU
        y1 = max(val["PLATEAUX_LARGEUR"] / 2, y0 + 0.02)
        x0, x1 = P.PLATEAU_X0_FRAC * c.L_COQUE, P.PLATEAU_X1_FRAC * c.L_COQUE
        xs = np.linspace(x0, x1, 13)
        zb = float(pont_z(c, c.X_MAITRE * c.L_COQUE, y0)) + P.AILE_JEU
        zt = zb + P.EP_PLATEAU
        for s in (+1, -1):
            an = np.stack([np.column_stack([xs, np.full_like(xs, s * y), np.full_like(xs, z)])
                           for y, z in ((y0, zt), (y1, zt), (y1, zb), (y0, zb))], axis=1)
            k = corps_loft(f"plateau {'tribord' if s > 0 else 'bâbord'}", an, cote=s, plateau=True)
            A = (y1 - y0) * (x1 - x0)
            cg = (0.5 * (x0 + x1), s * 0.5 * (y0 + y1), 0.5 * (zb + zt))
            k.masses.append(PointMass(k.nom, A * P.M_SURF_PLATEAU, *cg))
            a.corps.append(k)
            a.panneaux.append(bande(k.nom, A, A, (cg[0], cg[1], zt + 0.005), s, y0, y1, zt))
        a.frontal += 2 * (y1 - y0) * P.EP_PLATEAU
        a.aire_plateaux = 2 * (y1 - y0) * (x1 - x0)


class Quillon:
    """Quillon court sous la quille, bord d'attaque incliné : il loge les batteries."""

    def ajouter(self, a, val):
        c, d = a.coque, val["QUILLON_PROFONDEUR"]
        xm, lg, w = c.X_MAITRE * c.L_COQUE, P.QUILLON_LONGUEUR, P.QUILLON_LARGEUR
        x0, x1 = xm - lg / 2, min(xm + lg / 2, c.L_COQUE)
        xs = np.linspace(x0, x1, 15)
        zq = np.interp(xs, c.X, c.z_quille)
        pr = d * np.clip((xs - x0) / P.QUILLON_ELANCEMENT, 0.05, 1.0)
        u = (xs - x0) / (x1 - x0)
        dw = w / 2 * np.clip(np.sqrt(np.clip(4 * u * (1 - u), 0, 1)) * 1.1, 0.1, 1.0)
        an = np.stack([np.column_stack([xs, s * dw, z]) for s, z in
                       ((1, zq), (1, zq - pr), (-1, zq - pr), (-1, zq))], axis=1)
        k = corps_loft("quillon", an)
        k.masses.append(PointMass("quillon", k.aire * P.M_SURF_COQUE, *volume_centroide(k.v, k.f)[1]))
        a.corps.append(k)
        a.n_creux += 1
        a.z_batteries = float(zq.min()) - d + P.QUILLON_Z_BATTERIE
        a.appendices.append(Appendice("quillon", k.aire - float(np.trapezoid(2 * dw, xs)), lg, w * d,
                                      P.CD_FORME_QUILLON, lg * d))


class Tuyeres:
    """Deux propulseurs en tuyère sous l'arrière, à y = ±ECART_MOTEURS/2."""

    def ajouter(self, a, val):
        c = a.coque
        x = P.TUYERE_X_FRAC * c.L_COQUE
        z = float(np.interp(x, c.X, c.z_quille)) - P.TUYERE_PROFONDEUR
        D, L = P.TUYERE_DIAMETRE, P.TUYERE_LONGUEUR
        hs = P.TUYERE_PROFONDEUR - D / 2
        for s in (+1, -1):
            y = s * P.ECART_MOTEURS / 2
            a.masses.append(PointMass(f"tuyère {'tribord' if s > 0 else 'bâbord'}", P.M_TUYERE, x, y, z))
            a.hauts_tuyeres += [(x - L / 2, y, z + D / 2), (x + L / 2, y, z + D / 2)]
            a.appendices.append(Appendice("tuyère", 2 * math.pi * D * L, L,
                                          math.pi * D * P.TUYERE_EP_ANNEAU + math.pi / 4 * P.TUYERE_D_MOYEU ** 2,
                                          P.CD_FORME_TUYERE, D * L))
            a.appendices.append(Appendice("support", 2 * hs * P.SUPPORT_CORDE, P.SUPPORT_CORDE,
                                          hs * P.SUPPORT_EPAISSEUR, P.CD_FORME_SUPPORT, hs * P.SUPPORT_CORDE))
        a.x_max = x + L / 2


class Aileron:
    """Aileron dans l'axe sous la quille, bord d'attaque incliné de AILERON_FLECHE, corde constante.
    Mince : compté comme appendice (traînée, surface latérale) et comme masse, pas comme volume."""

    def ajouter(self, a, val):
        S, b = val.get("AILERON_AIRE", 0.0), val.get("AILERON_PROF", 0.0)
        a.aileron = (0.0, 0.0)
        if S <= 1e-4 or b <= 0:
            return
        c = a.coque
        corde = S / b
        x = P.AILERON_X_FRAC * c.L_COQUE
        zq = float(np.interp(x, c.X, c.z_quille))
        a.aileron = (S, b)
        a.masses.append(PointMass("aileron", S * P.M_SURF_AILERON, x, 0.0, zq - b / 2))
        a.appendices.append(Appendice("aileron", 2 * S, corde, P.AILERON_EP_REL * corde * b, P.CD_FORME_AILERON, S))
