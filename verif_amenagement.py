"""Vérification géométrique du logement des batteries et du lest au fond du V, et effet sur G.

Le modèle (coque/masses.py) coule le lest au fond du V (section d'aire constante sur 0,42 L, contrôlée
en 5 sections) et pose les batteries au plus bas au-dessus du lest (contrôle en 3 sections). Ici :

1. contrôle fin, une section tous les 5 mm : chaque bloc tient-il, avec quel jeu à la paroi intérieure ?
2. variantes réalistes de lest : lingots rectangulaires (plomb du commerce) au lieu de plomb coulé ;
   batteries posées sur un berceau ; G recalculé, puis GZ, critères et cas dégradés réévalués avec ce G
   (un déplacement vertical de G équivaut exactement à une marge de KG).

    python verif_amenagement.py C1 [--dossier outputs/.../optim] [--valeurs fichier.json] [--sortie nom.md]
"""
import argparse
import json
import os

import numpy as np
from shapely.geometry import box

from coque import params as P
from coque import sorties as S
from coque.concepts import CONCEPTS, Assemblage
from coque.masses import NeLogePas, fond_bloc, lest_z, section_interieure

PAS = 0.005
LINGOTS = ((0.40, 0.06), (0.40, 0.08), (0.60, 0.05))     # (longueur, largeur) du bloc de lingots [m]
BERCEAU = 0.015                                         # épaisseur d'un berceau sous les batteries [m]
JEU = 0.005                                             # jeu mini réaliste à la paroi intérieure [m]


def stations(c, x, longueur):
    return [u for u in np.arange(x - longueur / 2, x + longueur / 2 + 1e-9, PAS) if 0 < u < c.L_COQUE]


def jeu_bloc(c, x, longueur, largeur, hauteur, z):
    """(tient partout, jeu mini à la paroi intérieure en m) d'un bloc posé à la cote z, section tous les 5 mm."""
    b = box(-largeur / 2, z, largeur / 2, z + hauteur)
    jeux = []
    for u in stations(c, x, longueur):
        s = section_interieure(c, u)
        if s.is_empty or not s.covers(b):
            return False, 0.0
        jeux.append(s.exterior.distance(b))
    return True, float(min(jeux))


def pose_batteries(c, x, z_min, fin=True, jeu_min=0.0):
    """Pose la plus basse (comme masses.poser_batteries), contrôlée finement si fin : (z bas, pose, jeu)."""
    poses = []
    for lg, la, h in P.BATTERIE_POSES:
        lt = lg * P.N_BATTERIES
        try:
            z = max(fond_bloc(c, x, lt, la, h), z_min)
        except NeLogePas:
            continue
        if fin:
            while True:
                ok, jeu = jeu_bloc(c, x, lt, la, h, z)
                if (ok and jeu >= jeu_min - 1e-9) or z > c.CREUX:
                    break
                z += 0.002
            if not ok:
                continue
        else:
            jeu = jeu_bloc(c, x, lt, la, h, z)[1]
        poses.append((z + h / 2, z, (lg, la, h), jeu))
    if not poses:
        raise NeLogePas("batteries")
    zc, z, pose, jeu = min(poses)
    return z, pose, jeu


def lest_coule_fin(c, x, masse):
    """Plomb coulé : hauteur de remplissage par section (5 mm), cote du dessus, CG."""
    lg = P.LEST_LONG_FRAC * c.L_COQUE
    aire = masse / P.RHO_PLOMB / lg
    zs, cgs, larg = [], [], []
    for u in stations(c, x, lg):
        s = section_interieure(c, u)
        if s.is_empty or s.area < aire:
            return None
        lo, hi = s.bounds[1], s.bounds[3]
        a, b = lo, hi
        for _ in range(20):
            m = 0.5 * (a + b)
            a, b = (m, b) if s.intersection(box(-9, lo - 1, 9, m)).area < aire else (a, m)
        p = s.intersection(box(-9, lo - 1, 9, b))
        zs.append((b - lo, b))
        cgs.append(p.centroid.y)
        larg.append(p.bounds[2] - p.bounds[0])
    return dict(longueur=lg, aire=aire, h_max=max(h for h, _ in zs), h_min=min(h for h, _ in zs),
                dessus=max(t for _, t in zs), cg=float(np.mean(cgs)), largeur_max=max(larg))


def lest_lingots(c, x, masse, longueur, largeur, jeu_min=JEU):
    """Bloc rectangulaire de plomb, posé au plus bas : (z bas, z dessus, z CG, jeu)."""
    h = masse / P.RHO_PLOMB / longueur / largeur
    z = fond_bloc(c, x, longueur, largeur, h)
    while True:
        ok, jeu = jeu_bloc(c, x, longueur, largeur, h, z)
        if (ok and jeu >= jeu_min - 1e-9) or z > c.CREUX:
            break
        z += 0.002
    if not ok:
        raise NeLogePas("lingots")
    return dict(z=z, dessus=z + h, cg=z + h / 2, hauteur=h, jeu=jeu)


def reevaluer(code, val, dkg):
    """Évaluation complète (phase 2) avec G relevé de dkg : marge de KG = MARGE_KG + dkg."""
    from comparer_concepts import evaluer
    m0 = P.MARGE_KG
    try:
        P.MARGE_KG = m0 + dkg
        r = evaluer(code, val, fin=True, phase2=True)
    finally:
        P.MARGE_KG = m0
    return r


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("code")
    ap.add_argument("--dossier", default=S.OPTIM)
    ap.add_argument("--valeurs", help="fichier JSON de valeurs (sinon optim_<code>.json du dossier)")
    ap.add_argument("--sortie", default=None)
    a = ap.parse_args()
    val = (json.load(open(a.valeurs, encoding="utf8")) if a.valeurs
           else S.lire(os.path.join(a.dossier, f"optim_{a.code}.json"))["valeurs"])
    asm = Assemblage(CONCEPTS[a.code], val, fin=True)
    c = asm.coque
    L, xc, ML = c.L_COQUE, c.X_MAITRE * c.L_COQUE, val["LEST"]
    ms = asm.masses
    M = sum(m.mass_kg for m in ms)
    KG = sum(m.mass_kg * m.z for m in ms) / M
    par = {m.name: m for m in ms}
    z_quille = float(np.interp(xc, c.X, c.z_quille))
    s0 = section_interieure(c, xc)
    z_int = s0.bounds[1]

    L_ = [f"# Logement des batteries et du lest : {a.code}", "",
          f"Coque : `{os.path.relpath(a.valeurs or os.path.join(a.dossier, f'optim_{a.code}.json'), S.RACINE)}`. "
          f"Cotes z depuis l'origine du maillage ; quille extérieure au maître-bau z = {z_quille * 100:.1f} cm, "
          f"fond intérieur du V z = {z_int * 100:.1f} cm (paroi {P.EP_COQUE * 1000:.0f} mm). "
          f"Masse {M:.1f} kg, KG {KG * 100:.1f} cm (sans la marge de calcul de {P.MARGE_KG * 100:.0f} cm).", "",
          "## Ce que le calcul suppose", "",
          f"- **Lest** : {ML:.2f} kg de plomb **coulé** au fond du V sur {P.LEST_LONG_FRAC:.2f} L, CG à "
          f"z = {par['lest interne'].z * 100:.1f} cm.",
          f"- **Batteries** : {P.N_BATTERIES} blocs en file dans l'axe, {P.M_BATTERIES:.1f} kg au total, poses possibles "
          + ", ".join(f"{lg * 100:.1f} × {la * 100:.1f} × {h * 100:.1f} cm" for lg, la, h in P.BATTERIE_POSES)
          + f" (long × large × haut), posées au plus bas au-dessus du lest ; CG à z = {par['batteries'].z * 100:.1f} cm.",
          f"- **Électronique** : boîtier {' × '.join(f'{v * 100:.0f}' for v in P.ELEC_BOITIER)} cm, CG à "
          f"z = {par['electronique'].z * 100:.1f} cm.", ""]

    # 1. contrôle fin
    lc = lest_coule_fin(c, xc, ML)
    zb, pose, jeu_b = pose_batteries(c, xc, lc["dessus"] if lc else -1.0)
    zb_mod = par["batteries"].z - pose[2] / 2
    L_ += ["## 1. Contrôle fin (une section tous les 5 mm)", ""]
    if lc is None:
        L_ += ["- **Lest coulé : ne tient pas** (une section du V est plus petite que la section de plomb).", ""]
    else:
        L_ += [f"- **Lest coulé : tient.** Section de plomb {lc['aire'] * 1e4:.1f} cm² sur {lc['longueur'] * 100:.0f} cm ; "
               f"hauteur de remplissage {lc['h_min'] * 100:.1f} à {lc['h_max'] * 100:.1f} cm selon la section, largeur "
               f"au dessus {lc['largeur_max'] * 100:.1f} cm au plus ; dessus à z = {lc['dessus'] * 100:.1f} cm. "
               f"CG contrôlé finement {lc['cg'] * 100:.1f} cm contre {par['lest interne'].z * 100:.1f} cm dans le calcul.",
               f"- **Batteries : tiennent**, pose {pose[0] * 100:.1f} × {pose[1] * 100:.1f} × {pose[2] * 100:.1f} cm, dessous "
               f"à z = {zb * 100:.1f} cm (calcul : {zb_mod * 100:.1f} cm), jeu mini à la paroi {jeu_b * 1000:.0f} mm, "
               f"dessus à z = {(zb + pose[2]) * 100:.1f} cm sous un pont intérieur à "
               f"z = {section_interieure(c, xc).bounds[3] * 100:.1f} cm.", ""]

    # 2. variantes réalistes
    def bilan(dz_lest, dz_bat, lib):
        dz_elec = 0.0                                  # le boîtier est hors de la file : il ne bouge pas
        dkg = (ML * dz_lest + P.M_BATTERIES * dz_bat + P.M_ELECTRONIQUE * dz_elec) / M
        return dict(lib=lib, dz_lest=dz_lest, dz_bat=dz_bat, dkg=dkg)

    vars_ = [bilan((lc["cg"] if lc else par["lest interne"].z) - par["lest interne"].z,
                   zb + pose[2] / 2 - par["batteries"].z, "plomb coulé, contrôle fin, batteries contre la paroi")]
    if lc:
        zbj, posej, _ = pose_batteries(c, xc, lc["dessus"], jeu_min=JEU)
        vars_.append(bilan(lc["cg"] - par["lest interne"].z, zbj + posej[2] / 2 - par["batteries"].z,
                           f"plomb coulé, batteries à {JEU * 1000:.0f} mm de la paroi"))
    for lg, la in LINGOTS:
        try:
            li = lest_lingots(c, xc, ML, lg, la)
        except NeLogePas:
            L_.append(f"- Lingots {lg * 100:.0f} × {la * 100:.0f} cm : ne tiennent pas.")
            continue
        zb2, pose2, _ = pose_batteries(c, xc, li["dessus"], jeu_min=JEU)
        for berceau in (0.0, BERCEAU):
            vars_.append(bilan(li["cg"] - par["lest interne"].z, zb2 + berceau + pose2[2] / 2 - par["batteries"].z,
                               f"lingots {lg * 100:.0f} × {la * 100:.0f} × {li['hauteur'] * 100:.1f} cm, jeu {JEU * 1000:.0f} mm"
                               + (f", batteries sur berceau de {berceau * 1000:.0f} mm" if berceau else "")))
    L_ += ["## 2. Positions réalistes et effet sur G", "",
           "Le plomb coulé suppose de couler le lest en place (ou de le mouler dans le V). Avec des lingots du commerce, "
           "le bloc rectangulaire reste plus haut dans le V ; les batteries, posées sur le lest, montent d'autant.", "",
           "| Variante | Δz lest (cm) | Δz batteries (cm) | ΔKG (cm) |", "|---|---:|---:|---:|"]
    L_ += [f"| {v['lib']} | {v['dz_lest'] * 100:+.1f} | {v['dz_bat'] * 100:+.1f} | **{v['dkg'] * 100:+.2f}** |" for v in vars_]
    pire = max(vars_, key=lambda v: v["dkg"])
    base = reevaluer(a.code, val, 0.0)
    r = reevaluer(a.code, val, pire["dkg"])
    L_ += ["", f"Réévaluation complète avec la variante la plus défavorable (« {pire['lib']} », G relevé de "
           f"{pire['dkg'] * 100:.2f} cm), contre la coque telle que calculée :", "",
           "| Grandeur | Calcul | Variante | Seuil |", "|---|---:|---:|---|"]
    ct = {n: (x, s, sens, f) for n, x, s, sens, _, u, f in base["contraintes"]}
    cv = {n: x for n, x, *_ in r["contraintes"]}
    for n in ("GZ_min [90°,170°] (KG+1cm)", "GZ_min ]0°,180°[ (KG+1cm)", "GM0 (KG+1cm)", "gîte sous 10 m/s",
              "gîte sous 7 m/s", "franc-bord"):
        if n in ct:
            x, s, sens, f = ct[n]
            L_.append(f"| {n} | {x * f:.2f} | {cv[n] * f:.2f} | {sens} {s * f:.2f} |")
    ech = [k for k, d in r["degrades"].items() if not d["ok"]]
    ech0 = [k for k, d in base["degrades"].items() if not d["ok"]]
    L_ += [f"| Score pénalisé | {base['score']:.1f} | {r['score']:.1f} | |",
           f"| Critères perdus | {base['raison'] or 'aucun'} | {r['raison'] or 'aucun'} | |",
           f"| Cas dégradés en échec | {', '.join(ech0) or 'aucun'} | {', '.join(ech) or 'aucun'} | |", ""]
    L_ += ["Batteries : le modèle compte "
           f"{P.M_BATTERIES:.1f} kg pour les deux ; deux LiFePO4 12 V 20 Ah du commerce pèsent plutôt 2,5 à 3 kg "
           "chacune. Des batteries plus légères, placées bas, remonteraient un peu G : à peser.", ""]
    out = a.sortie or os.path.join(a.dossier, f"AMENAGEMENT_{a.code}.md")
    with open(out, "w", encoding="utf8") as fh:
        fh.write("\n".join(L_))
    S.ecrire(os.path.splitext(out)[0] + ".json", dict(variantes=vars_, pire=pire, score_base=base["score"],
                                                     score_pire=r["score"], raison_pire=r["raison"], echecs_pire=ech))
    print("\n".join(L_))


if __name__ == "__main__":
    main()
