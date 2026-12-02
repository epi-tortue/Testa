"""Tenue de route par vent fort, à puissance donnée (comparaison de concepts).

Vent de travers : le bateau tient sa route en crabe. Sa vitesse sur l'eau V est portée par la
route ; le cap est tourné de l'angle de crabe ψ vers le vent, donc la carène et l'aileron voient
une dérive ψ et portent latéralement. Équilibre :
    latéral      vent (composante travers)      = portance aileron + portance carène + écoulement transversal
    longitudinal poussée(V cos ψ)               = carène + appendices + traînée induite + vent (composante de face)
La vitesse utile est la plus grande V qui équilibre les deux. Vent debout : vitesse sur le fond
telle que poussée = carène + appendices + vent.

Simplifications : pas de vagues ni de courant, pas d'équilibre de lacet (les deux propulseurs
le règlent par la différence de poussée), efforts répartis sur les axes du bateau (petits angles),
gîte négligée.
"""
import math

import numpy as np

from . import params as P


def poussee(u, puissance):
    """Poussée totale [N] des deux propulseurs, vitesse d'entrée u [m/s], puissance électrique
    totale [W]. Disque actif sur l'aire de la tuyère : T = 2ρA w (u + w), P_idéale = T (u + w),
    rendement global calé pour retrouver POUSSEE_REF à PUISSANCE_REF au point fixe."""
    k = 2 * P.RHO_EAU * math.pi / 4 * P.TUYERE_DIAMETRE ** 2
    c = math.sqrt(P.POUSSEE_REF ** 3 / (k * P.PUISSANCE_REF ** 2))
    pi, u = c * puissance / 2, max(float(u), 0.0)
    lo, hi = 0.0, 30.0                                     # pi = k w (u + w)²
    for _ in range(60):
        w = 0.5 * (lo + hi)
        lo, hi = (w, hi) if k * w * (u + w) ** 2 < pi else (lo, w)
    w = 0.5 * (lo + hi)
    return 2 * k * w * (u + w)


def puissance_pour(poussee_totale, u):
    """Puissance électrique totale [W] qui donne `poussee_totale` [N] à la vitesse d'entrée u :
    inverse exact de poussee() (t = k w (u + w) par propulseur, P_idéale = t (u + w))."""
    k = 2 * P.RHO_EAU * math.pi / 4 * P.TUYERE_DIAMETRE ** 2
    c = math.sqrt(P.POUSSEE_REF ** 3 / (k * P.PUISSANCE_REF ** 2))
    t, u = max(float(poussee_totale), 0.0) / 2, max(float(u), 0.0)
    w = 0.5 * (-u + math.sqrt(u * u + 4 * t / k))
    return 2 * t * (u + w) / c


def aileron_coefficients(S, b):
    """(pente de portance [/rad], allongement effectif) d'un aileron de surface S et profondeur b.
    DATCOM / Helmbold : CLα = 2πA / (2 + √(A²(1 + tan²Λ) + 4)), A = 2 b²/S (image dans la coque),
    Λ = flèche (corde constante : flèche du bord d'attaque = flèche à mi-corde)."""
    if S <= 1e-6:
        return 0.0, 0.0
    A = 2 * b * b / S
    t = math.tan(math.radians(P.AILERON_FLECHE))
    return 2 * math.pi * A / (2 + math.sqrt(A * A * (1 + t * t) + 4)), A


class Tenue:
    """Efforts d'un bateau évalué. R_eau(u) : carène seule [N] ; R_app(u) : appendices [N]."""

    def __init__(self, R_eau, R_app, A_lat, A_front, A_imm, T, S_aileron=0.0, b_aileron=0.0, *, puissance):
        self.R_eau, self.R_app = R_eau, R_app
        self.A_lat, self.A_front, self.A_imm, self.T = A_lat, A_front, A_imm, T
        self.S = S_aileron
        self.cla, self.A = aileron_coefficients(S_aileron, b_aileron)
        self.puissance = puissance                         # électrique, deux propulseurs [W]

    # -- efforts
    def _air(self, v):
        return 0.5 * P.RHO_AIR * v * abs(v)

    def lateral_eau(self, V, psi):
        """(force latérale [N], traînée induite [N]) à la vitesse V et à la dérive psi [rad]."""
        q = 0.5 * P.RHO_EAU * V * V
        cl = min(self.cla * psi, P.CL_MAX_AILERON)
        y_a = q * self.S * cl
        d_a = q * self.S * cl * cl / (math.pi * P.E_OSWALD_AILERON * self.A) if self.S > 1e-6 else 0.0
        y_h = P.K_PORTANCE_CARENE * q * math.pi * self.T ** 2 * math.sin(psi) * math.cos(psi)
        y_c = 0.5 * P.RHO_EAU * P.CD_DERIVE * self.A_imm * (V * math.sin(psi)) ** 2
        return y_a + y_h + y_c, d_a + 0.5 * y_h * psi

    def vent_travers(self, V, psi, Vw):
        """(force latérale, force de face) du vent de travers, cap tourné de psi vers le vent."""
        lat = Vw * math.cos(psi) - V * math.sin(psi)
        face = Vw * math.sin(psi) + V * math.cos(psi)
        return P.CD_FARDAGE * self.A_lat * self._air(lat), P.CD_AIR * self.A_front * self._air(face)

    # -- vent de travers
    def equilibre_travers(self, V, Vw):
        """(psi [rad], u [m/s], poussée nécessaire [N]) pour tenir la route à V ; psi None si
        l'eau ne porte pas assez même à CRABE_MAX (le 3e terme est alors le manque latéral, < 0)."""
        pm = math.radians(P.CRABE_MAX)

        def g(p):
            return self.lateral_eau(V, p)[0] - self.vent_travers(V, p, Vw)[0]
        if g(pm) < 0:
            return None, 0.0, g(pm)
        lo, hi = 0.0, pm
        for _ in range(40):
            m = 0.5 * (lo + hi)
            lo, hi = (m, hi) if g(m) < 0 else (lo, m)
        psi = 0.5 * (lo + hi)
        u = V * math.cos(psi)
        return psi, u, self.R_eau(u) + self.R_app(u) + self.lateral_eau(V, psi)[1] + self.vent_travers(V, psi, Vw)[1]

    def crabe(self, V, Vw):
        """(psi [rad], réserve de poussée [N]) ; psi None : réserve = manque de force latérale."""
        psi, u, besoin = self.equilibre_travers(V, Vw)
        if psi is None:
            return None, besoin
        return psi, poussee(u, self.puissance) - besoin

    def puissance_requise_travers(self, Vw=None, V_min=None):
        """Puissance mini [W] pour une vitesse utile >= V_min par travers de Vw : min sur
        V >= V_min (grille de vitesse_utile) de la puissance qui équilibre la route à V ; inf si
        aucune vitesse n'est tenable latéralement."""
        Vw = P.VENT_TRAVERS if Vw is None else Vw
        V_min = P.V_UTILE_MIN if V_min is None else V_min
        best = math.inf
        for V in np.arange(0.05, 2.5001, 0.05):
            if V < V_min - 1e-9:
                continue
            psi, u, besoin = self.equilibre_travers(float(V), Vw)
            if psi is not None:
                best = min(best, puissance_pour(besoin, u))
        return best

    def puissance_requise_debout(self, Vw):
        """Puissance mini [W] pour une vitesse sur le fond > 0 face à Vw : au point fixe, la
        poussée doit vaincre le vent sur l'aire frontale (la carène ne freine pas à u = 0)."""
        return puissance_pour(P.CD_AIR * self.A_front * self._air(Vw), 0.0)

    def vitesse_utile(self, Vw=None):
        """dict(V, crabe [°], reserve [N]) : plus grande vitesse le long de la route (0 si aucune) ;
        `reserve` = meilleure réserve de poussée sur la grille (< 0 : ce qui manque)."""
        Vw = P.VENT_TRAVERS if Vw is None else Vw
        grille = np.arange(0.05, 2.5001, 0.05)
        res = [self.crabe(V, Vw) for V in grille]
        ok = [i for i, (p, r) in enumerate(res) if p is not None and r >= 0]
        meilleure = max(r for _, r in res)
        if not ok:
            return dict(V=0.0, crabe=None, reserve=float(meilleure))
        i = ok[-1]
        lo, hi = grille[i], (grille[i + 1] if i + 1 < len(grille) else grille[i])
        for _ in range(20 if hi > lo else 0):
            m = 0.5 * (lo + hi)
            p, r = self.crabe(m, Vw)
            lo, hi = (m, hi) if p is not None and r >= 0 else (lo, m)
        psi, _ = self.crabe(lo, Vw)
        return dict(V=float(lo), crabe=math.degrees(psi), reserve=float(meilleure))

    # -- vent debout
    def vent_debout(self, Vw):
        """dict(V, marge) : vitesse sur le fond face au vent Vw, marge de poussée au point fixe [N]
        (< 0 : le bateau recule ; V vaut alors 0)."""
        def f(u):
            return poussee(u, self.puissance) - self.R_eau(u) - self.R_app(u) - P.CD_AIR * self.A_front * self._air(Vw + u)
        m0 = f(0.0)
        if m0 <= 0:
            return dict(V=0.0, marge=float(m0))
        lo, hi = 0.0, 3.0
        if f(hi) > 0:
            return dict(V=hi, marge=float(m0))
        for _ in range(40):
            m = 0.5 * (lo + hi)
            lo, hi = (m, hi) if f(m) > 0 else (lo, m)
        return dict(V=float(lo), marge=float(m0))


def puissance_disponible(production, mauvais_mois=False, marge_vagues=True):
    """Puissance électrique moyenne disponible pour la propulsion [W] : (production − charge de
    bord) / 24 h, divisée par MARGE_VAGUES si marge_vagues. `production` en Wh/j (journée
    moyenne) ; mauvais_mois : production × FACTEUR_MAUVAIS_MOIS. Jamais négative."""
    prod = production * (P.FACTEUR_MAUVAIS_MOIS if mauvais_mois else 1.0)
    return max(0.0, prod - P.CHARGE_BORD) / 24.0 / (P.MARGE_VAGUES if marge_vagues else 1.0)


def puissance_mini(tenue, critere, hi=2000.0):
    """Plus petite puissance électrique totale [W] qui satisfait `critere(tenue)` (bissection,
    monotone) ; inf au-delà de `hi`."""
    p0 = tenue.puissance
    try:
        tenue.puissance = hi
        if not critere(tenue):
            return math.inf
        lo = 0.0
        for _ in range(16):
            tenue.puissance = 0.5 * (lo + hi)
            lo, hi = (lo, tenue.puissance) if critere(tenue) else (tenue.puissance, hi)
        return hi
    finally:
        tenue.puissance = p0


def puissances_minis(tenue):
    """{critère: puissance mini [W]} pour les trois critères de vent (forme fermée)."""
    return dict(travers=tenue.puissance_requise_travers(),
                debout_10=tenue.puissance_requise_debout(P.VENT_DEBOUT),
                debout_12=tenue.puissance_requise_debout(P.VENT_DEBOUT_FORT))
