"""Bilan énergie : production solaire de la plateforme (pont de coque + ailes)."""
from . import params as P


def surface_panneaux(coque, ailes):
    """Surface de cellules [m2] : bande plate du pont + dessus des ailes, multipliée par le
    taux de couverture. Les flancs du trapèze ne portent rien."""
    return P.TAUX_COUVERTURE * (aire_bande_pont(coque) + ailes.aire_plan_totale())


def bande_pont(coque):
    """(x0, x1) de la bande de panneaux : stations où le dessus a sa pleine largeur, moins
    LONG_TRAPPE réservé à l'avant. None si elle n'existe pas."""
    x = coque.X[coque.demi_dessus >= P.PONT_DESSUS / 2 - 1e-9]
    if len(x) == 0 or x[0] + P.LONG_TRAPPE >= x[-1]:
        return None
    return float(x[0] + P.LONG_TRAPPE), float(x[-1])


def aire_bande_pont(coque):
    b = bande_pont(coque)
    return 0.0 if b is None else P.PONT_DESSUS * (b[1] - b[0])


def production_journaliere(coque, ailes):
    """Énergie moyenne produite par jour [Wh/j]."""
    return surface_panneaux(coque, ailes) * P.SOLAIRE_WH_M2_JOUR
