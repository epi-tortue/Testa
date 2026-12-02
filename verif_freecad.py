"""Contrôle croisé Python / FreeCAD de la coque exportée.

Recalcule avec le noyau OpenCASCADE de FreeCAD (aucun import de `coque` ni de trimesh) les
dimensions, volumes, surfaces, masses, la flottaison et quelques points de la courbe GZ, puis
les compare à <prefixe>.json.

    FreeCADCmd.exe verif_freecad.py                      # ou, dans FreeCAD : Macro > Exécuter
Variables d'environnement facultatives : VERIF_PREFIXE (défaut outputs/optim),
VERIF_ANGLES (défaut "10,30,60,90,130,160").
Écrit <prefixe>_verif.FCStd : les solides en mm, à ouvrir dans FreeCAD.
"""
import json
import math
import os

import FreeCAD as App
import Mesh
import Part

ICI = os.path.dirname(os.path.abspath(__file__))
PREFIXE = os.path.join(ICI, os.environ.get("VERIF_PREFIXE", "outputs/optim"))
ANGLES = [float(a) for a in os.environ.get("VERIF_ANGLES", "10,30,60,90,130,160").split(",")]

RHO_EAU = 1025.0                    # kg/m3
M_SURF_COQUE, M_SURF_AILE = 5.7, 2.5   # kg/m2 (params.py)
X = App.Vector(1, 0, 0)
ecarts = []


def dire(texte):
    App.Console.PrintMessage(texte + "\n")


def comparer(nom, freecad, python, tolerance, unite):
    d = freecad - python
    ok = abs(d) <= tolerance
    if not ok:
        ecarts.append(nom)
    dire(f"{nom:<30}{freecad:>11.4f}{python:>11.4f}{d:>+11.4f}  {unite:<4}"
         f"{'OK' if ok else 'ECART'}")


def solides(chemin):
    """STL (mètres) -> liste de solides FreeCAD, toujours en mètres (1 unité = 1 m)."""
    out = []
    for composant in Mesh.Mesh(chemin).getSeparateComponents():
        forme = Part.Shape()
        forme.makeShapeFromMesh(composant.Topology, 1e-6)
        s = Part.Solid(Part.Shell(forme.Faces))
        if s.Volume < 0:
            s.reverse()
        if not s.isValid():
            raise RuntimeError(f"solide invalide : {chemin}")
        out.append(s)
    return out


def immerge(corps, zw, theta):
    """(volume, centre) sous le plan passant par (0,0,zw), incliné de theta (assiette)."""
    k = 10.0
    boite = Part.makeBox(2 * k, 2 * k, k, App.Vector(-k, -k, -k))
    boite.rotate(App.Vector(0, 0, 0), App.Vector(0, 1, 0), math.degrees(theta))
    boite.translate(App.Vector(0, 0, zw))
    volume, moment = 0.0, App.Vector(0, 0, 0)
    for c in corps:
        for s in c.common(boite).Solids:
            volume += s.Volume
            moment += s.CenterOfMass * s.Volume
    return volume, (moment * (1.0 / volume) if volume > 0 else moment)


def equilibre(corps, g, masse, phi, z0, theta0):
    """Gîte phi imposée ; Newton sur (zw, theta) : volume = M/rho et x_B = x_G.
    Même condition longitudinale que coque/gz.py."""
    tournes = [c.copy() for c in corps]
    for c in tournes:
        c.rotate(App.Vector(0, 0, 0), X, -phi)
    g_r = App.Rotation(X, -phi).multVec(g)
    cible = masse / RHO_EAU
    # première hauteur par dichotomie (la flottaison bouge beaucoup avec la gîte)
    bas = min(c.BoundBox.ZMin for c in tournes)
    haut = max(c.BoundBox.ZMax for c in tournes)
    for _ in range(10):
        z0 = 0.5 * (bas + haut)
        if immerge(tournes, z0, theta0)[0] < cible:
            bas = z0
        else:
            haut = z0
    p = [0.5 * (bas + haut), theta0]

    def residu(q):
        v, b = immerge(tournes, q[0], q[1])
        return (v - cible) / cible, b.x - g_r.x, b

    for _ in range(25):
        r0, r1, b = residu(p)
        if abs(r0) < 1e-5 and abs(r1) < 1e-4:
            return b.y - g_r.y, p[0], p[1]
        a0, a1, _b = residu([p[0] + 1e-4, p[1]])
        c0, c1, _b = residu([p[0], p[1] + 1e-4])
        j00, j10 = (a0 - r0) / 1e-4, (a1 - r1) / 1e-4
        j01, j11 = (c0 - r0) / 1e-4, (c1 - r1) / 1e-4
        det = j00 * j11 - j01 * j10
        dz = (-r0 * j11 + r1 * j01) / det
        dt = (-r1 * j00 + r0 * j10) / det
        borne = min(1.0, 0.03 / max(abs(dz), 1e-12), 0.05 / max(abs(dt), 1e-12))
        p = [p[0] + borne * dz, p[1] + borne * dt]
    raise RuntimeError(f"pas d'équilibre trouvé à {phi}°")


def main():
    with open(PREFIXE + ".json", encoding="utf-8") as fh:
        ref = json.load(fh)
    st, hy, val = ref["stabilite"], ref["hydro"], ref["valeurs"]
    coque = solides(PREFIXE + ".stl")
    ailes = solides(PREFIXE + "_ailes.stl")
    assert len(coque) == 1 and len(ailes) == 2, "attendu : 1 coque et 2 ailes"

    dire(f"{'grandeur':<30}{'FreeCAD':>11}{'Python':>11}{'diff':>11}")
    bb = coque[0].BoundBox
    for a in ailes:
        bb.add(a.BoundBox)
    comparer("longueur", coque[0].BoundBox.XLength, val["L_COQUE"], 0.002, "m")
    comparer("largeur hors-tout", bb.YLength, ref["largeur_hors_tout"], 0.002, "m")
    comparer("volume des ailes", 1000 * sum(a.Volume for a in ailes), ref["volume_ailes_L"], 0.1, "L")

    masses = {m["nom"]: m for m in ref["masses"]}
    comparer("masse structure coque", coque[0].Area * M_SURF_COQUE,
             masses["structure coque"]["kg"], 0.05, "kg")
    comparer("masse des 2 ailes", sum(a.Area for a in ailes) * M_SURF_AILE,
             masses["aile tribord"]["kg"] + masses["aile bâbord"]["kg"], 0.02, "kg")
    M = sum(m["kg"] for m in ref["masses"])
    g = App.Vector(*[sum(m["kg"] * m[k] for m in ref["masses"]) / M for k in "xyz"])
    comparer("masse totale", M, st["M"], 0.01, "kg")
    comparer("G depuis l'étrave (LCG)", g.x, st["LCG"], 0.001, "m")
    comparer("G au-dessus de z=0 (KG)", g.z, st["KG"], 0.001, "m")

    # flottaison droite, assiette nulle (comme coque/hydro.py), coque seule
    bas, haut = coque[0].BoundBox.ZMin, coque[0].BoundBox.ZMax
    for _ in range(18):
        z = 0.5 * (bas + haut)
        if immerge(coque, z, 0.0)[0] < M / RHO_EAU:
            bas = z
        else:
            haut = z
    comparer("tirant d'eau (assiette nulle)", z - coque[0].BoundBox.ZMin, hy["T"], 0.001, "m")
    comparer("volume immergé", 1000 * immerge(coque, z, 0.0)[0], 1000 * hy["volume"], 0.1, "L")

    zw, theta = equilibre(coque, g, M, 0.0, z, 0.0)[1:]
    dire(f"assiette libre au repos : {math.degrees(theta):+.2f}°  (flottaison z(x=0) = {zw:.4f} m)")

    # GZ : A = coque + ailes sèches ; B = ailes noyées (coque seule porte)
    for courbe, corps in (("GZ_B", coque), ("GZ_A", coque + ailes)):
        for phi in ANGLES:
            attendu = st[courbe][st["phi"].index(phi)]
            gz = equilibre(corps, g, M, phi, zw, theta)[0]
            comparer(f"{courbe} à {phi:.0f}°", 100 * gz, 100 * attendu, 0.2, "cm")

    doc = App.newDocument("verif")
    for nom, s in [("coque", coque[0]), ("aile_1", ailes[0]), ("aile_2", ailes[1])]:
        mm = s.copy()
        mm.scale(1000.0)
        doc.addObject("Part::Feature", nom).Shape = mm
    g_obj = doc.addObject("Part::Feature", "G_centre_de_gravite")
    g_obj.Shape = Part.makeSphere(15.0, g * 1000.0)
    doc.recompute()
    doc.saveAs(PREFIXE + "_verif.FCStd")

    dire(f"\n{len(ecarts)} écart(s) hors tolérance : {', '.join(ecarts) or 'aucun'}")


main()
