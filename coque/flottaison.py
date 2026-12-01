"""Moteur hydrostatique rapide, utilisé par la comparaison de concepts.

Même problème physique que gz.Vessel (carènes inclinées, équilibre vertical, assiette x_B = x_G)
mais sans découper ni refermer de maillage : avec z mesuré depuis le plan de flottaison, le
théorème de la divergence appliqué à (0,0,z), (0,0,xz), (0,0,yz), (0,0,z²/2) donne volume et
moments par une somme sur les seuls triangles immergés, le couvercle contribuant pour zéro.
Le résultat est exact pour un polyèdre fermé. Équivalence avec gz.Vessel : tests/test_concepts.py.
"""
import math

import numpy as np
from numba import njit


@njit(cache=True, fastmath=False)
def _moments(pts, tri, zw, theta):
    """(V, Mx, My, Mz) immergés dans le repère incliné. pts : sommets tournés en gîte."""
    ct, st = math.cos(theta), math.sin(theta)
    n = pts.shape[0]
    d = np.empty(n)                       # hauteur signée au-dessus du plan
    t = np.empty(n)                       # abscisse dans le plan
    for i in range(n):
        d[i] = st * pts[i, 0] + ct * (pts[i, 2] - zw)
        t[i] = ct * pts[i, 0] - st * (pts[i, 2] - zw)
    V = 0.0; Mt = 0.0; My = 0.0; Md = 0.0
    px = np.empty(4); py = np.empty(4); pz = np.empty(4)
    for k in range(tri.shape[0]):
        a, b, c = tri[k, 0], tri[k, 1], tri[k, 2]
        if d[a] >= 0.0 and d[b] >= 0.0 and d[c] >= 0.0:
            continue
        m = 0
        for j in range(3):
            p = tri[k, j]; q = tri[k, (j + 1) % 3]
            if d[p] < 0.0:
                px[m] = t[p]; py[m] = pts[p, 1]; pz[m] = d[p]; m += 1
            if (d[p] < 0.0) != (d[q] < 0.0):
                s = d[p] / (d[p] - d[q])
                px[m] = t[p] + s * (t[q] - t[p])
                py[m] = pts[p, 1] + s * (pts[q, 1] - pts[p, 1])
                pz[m] = 0.0
                m += 1
        for j in range(1, m - 1):
            x0, y0, z0 = px[0], py[0], pz[0]
            x1, y1, z1 = px[j], py[j], pz[j]
            x2, y2, z2 = px[j + 1], py[j + 1], pz[j + 1]
            A = 0.5 * ((x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0))   # aire projetée signée
            sz = z0 + z1 + z2
            V += A * sz / 3.0
            Mt += A * ((x0 + x1 + x2) * sz + x0 * z0 + x1 * z1 + x2 * z2) / 12.0
            My += A * ((y0 + y1 + y2) * sz + y0 * z0 + y1 * z1 + y2 * z2) / 12.0
            Md += 0.5 * A * (sz * sz + z0 * z0 + z1 * z1 + z2 * z2) / 12.0
    return V, ct * Mt + st * Md, My, zw * V - st * Mt + ct * Md


@njit(cache=True)
def _tourne(v, phi):
    c, s = math.cos(-phi), math.sin(-phi)
    out = np.empty_like(v)
    for i in range(v.shape[0]):
        out[i, 0] = v[i, 0]
        out[i, 1] = c * v[i, 1] - s * v[i, 2]
        out[i, 2] = s * v[i, 1] + c * v[i, 2]
    return out


@njit(cache=True)
def _zw(pts, tri, cible, theta, zg):
    """Plan de flottaison tel que V = cible (sécante encadrée). nan si le volume ne suffit pas."""
    tt = math.tan(theta)
    lo, hi = 1e9, -1e9
    for i in range(pts.shape[0]):
        h = pts[i, 2] + pts[i, 0] * tt
        lo = min(lo, h); hi = max(hi, h)
    lo -= 1e-6; hi += 1e-6
    fhi = _moments(pts, tri, hi, theta)[0] - cible
    if fhi < 0:
        return np.nan
    flo = -cible
    z = zg if lo < zg < hi else 0.5 * (lo + hi)
    for _ in range(80):
        f = _moments(pts, tri, z, theta)[0] - cible
        if abs(f) < 1e-8 * cible or hi - lo < 1e-10:
            break
        if f > 0:
            hi, fhi = z, f
        else:
            lo, flo = z, f
        # dérivée = aire de flottaison, par différence locale
        e = 1e-5
        df = (_moments(pts, tri, z + e, theta)[0] - cible - f) / e
        z2 = z - f / df if df > 1e-9 else lo - 1.0
        z = z2 if lo < z2 < hi else 0.5 * (lo + hi)
    return z


@njit(cache=True)
def _equilibre(v, tri, phi, M_V, g, theta0, zg, libre):
    """zw, theta, V, B (3). Assiette libre : B_x = G_x (même convention que gz.py), par sécante
    amortie sur theta ; retombe sur theta0 si elle ne converge pas."""
    pts = _tourne(v, phi)
    th = theta0
    zw = _zw(pts, tri, M_V, th, zg)
    if np.isnan(zw):
        return zw, th, 0.0, 0.0, 0.0, 0.0
    if libre:
        V, mx, my, mz = _moments(pts, tri, zw, th)
        r = mx / V - g[0]
        pas = 1e-3
        t2 = th + pas
        ok = abs(r) < 1e-6
        z2 = zw
        for _ in range(40):
            if ok:
                break
            z2 = _zw(pts, tri, M_V, t2, z2)
            if np.isnan(z2):
                break
            V, mx, my, mz = _moments(pts, tri, z2, t2)
            r2 = mx / V - g[0]
            if abs(r2) < 1e-6:
                th, zw, ok = t2, z2, True
                break
            dr = r2 - r
            dt = -r2 * (t2 - th) / dr if dr != 0.0 else 0.01
            if dr * (t2 - th) >= 0.0 and abs(dt) > 0.02:     # pente anormale : petit pas
                dt = 0.02 if r2 > 0 else -0.02
            dt = min(max(dt, -0.06), 0.06)
            th, zw, r = t2, z2, r2
            t2 = min(max(t2 + dt, -0.44), 0.44)
            if t2 == th:
                break
        if not ok:
            th = theta0
            zw = _zw(pts, tri, M_V, th, zg)
    V, mx, my, mz = _moments(pts, tri, zw, th)
    return zw, th, V, mx / V, my / V, mz / V


class Flotteur:
    """Corps fermés (sommets, triangles orientés vers l'extérieur) + masse ; corps actifs au choix."""

    def __init__(self, corps, rho):
        self.corps = [(np.ascontiguousarray(v, dtype=np.float64), np.ascontiguousarray(f, dtype=np.int64))
                      for v, f in corps]
        self.rho = rho
        self._cache = {}

    def _actifs(self, actifs):
        if actifs not in self._cache:
            vs, fs, n = [], [], 0
            for i in actifs:
                v, f = self.corps[i]
                vs.append(v); fs.append(f + n); n += len(v)
            self._cache[actifs] = (np.vstack(vs), np.vstack(fs))
        return self._cache[actifs]

    def equilibre(self, phi, M, cg, actifs, theta0=0.0, libre=True, zg=0.0):
        """Équilibre à la gîte phi [°]. ValueError si le bateau coule."""
        v, f = self._actifs(actifs)
        r = math.radians(phi)
        c, s = math.cos(-r), math.sin(-r)
        g = np.array([cg[0], c * cg[1] - s * cg[2], s * cg[1] + c * cg[2]])
        zw, th, V, bx, by, bz = _equilibre(v, f, r, M / self.rho, g, theta0, zg, libre)
        if np.isnan(zw):
            raise ValueError("coule")
        return dict(phi=phi, GZ=by - g[1], zw=zw, theta=th, V=V, B=(bx, by, bz), G=tuple(g), actifs=actifs)

    @staticmethod
    def hauteur(points, eq):
        """Hauteur signée (> 0 = émergé) de points du repère bateau."""
        r = math.radians(eq["phi"])
        p = np.atleast_2d(points)
        z = -math.sin(r) * p[:, 1] + math.cos(r) * p[:, 2]
        return math.sin(eq["theta"]) * p[:, 0] + math.cos(eq["theta"]) * (z - eq["zw"])


def eau_libre(v, f, phi, volume):
    """Centroïde (repère bateau) d'un volume d'eau libre dans le contenant fermé (v, f), surface
    horizontale à la gîte phi (quasi statique, assiette négligée)."""
    r = math.radians(phi)
    pts = _tourne(np.ascontiguousarray(v, dtype=np.float64), r)
    f = np.ascontiguousarray(f, dtype=np.int64)
    zw = _zw(pts, f, volume, 0.0, float(pts[:, 2].min()) + 0.02)
    V, mx, my, mz = _moments(pts, f, zw, 0.0)
    x, y, z = mx / V, my / V, mz / V
    c, s = math.cos(r), math.sin(r)
    return np.array([x, c * y - s * z, s * y + c * z])


def volume_centroide(v, f):
    """(volume, centroïde) d'un corps fermé."""
    v = np.ascontiguousarray(v, dtype=np.float64)
    V, mx, my, mz = _moments(v, np.ascontiguousarray(f, dtype=np.int64), float(v[:, 2].max()) + 1e-6, 0.0)
    return V, np.array([mx, my, mz]) / V
