"""Figures de la comparaison de concepts. N'utilise que les JSON écrits par sorties.py."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from . import params as P
from .evaluation import CAS

ORDRE = ["R0", "C3", "C4", "C2", "C1", "C1-court", "C1-bas", "C5"]
# palette catégorielle vérifiée (daltonisme) ; un concept garde sa couleur partout
COULEUR = dict(zip(ORDRE, ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]))
COULEUR["R0-S"], COULEUR["R0-SC"] = "#666666", "#9c9c9c"
TRAIT = dict(zip(ORDRE, ["-", "--", "-.", "-", "-", "--", "-.", ":"]))
COUL_CAS = dict(zip([c for c in CAS if c not in ("D4m", "D4mc")],
                    ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]))
COUL_CAS["D4m"] = COUL_CAS["D4mc"] = COUL_CAS["D4"]        # version extrême de D4 : même teinte, trait mixte
ENCRE, ENCRE2 = "#191919", "#666666"
EAU, OK, KO = "#cce3fd", "#0aac23", "#dc3c3d"

plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": ENCRE2,
                     "axes.labelcolor": ENCRE, "xtick.color": ENCRE2, "ytick.color": ENCRE2, "text.color": ENCRE,
                     "grid.color": "#e4e4e4", "font.size": 10, "axes.titlesize": 12, "axes.titlelocation": "left",
                     "legend.frameon": False})


def sauver(fig, chemin, dpi=150):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    fig.savefig(chemin, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return chemin


def axe_gz(ax):
    ax.axhline(0, color=ENCRE, lw=1)
    ax.axvspan(0, 180, color="white", zorder=-1)
    ax.set_xlim(0, 180)
    ax.set_xticks(range(0, 181, 30))
    ax.set_xlabel("Gîte (°)")
    ax.set_ylabel("Bras de redressement GZ (cm)")
    ax.grid(True, lw=0.6)
    ax.set_axisbelow(True)


def bas(c, rob=True):
    """Courbe tracée : la plus défavorable des deux bords, point par point de la courbe robuste."""
    p = np.array(c["points"])
    return p[:, 0], p[:, 1] * 100


def gz_superposees(rs, chemin, titre="Courbes GZ à l'état intact (KG relevé de 1 cm)"):
    fig, ax = plt.subplots(figsize=(10, 5.6))
    for r in rs:
        x, y = bas(r["intact"])
        ax.plot(x, y, TRAIT[r["code"]], color=COULEUR[r["code"]], lw=2, label=f"{r['code']} – {r['nom']}")
    axe_gz(ax)
    ax.set_title(titre)
    ax.legend(loc="upper left", bbox_to_anchor=(1.0, 1.0), fontsize=9)
    return sauver(fig, chemin)


def gz_degrades(r, chemin, titre=None):
    fig, ax = plt.subplots(figsize=(10, 5.6))
    x, y = bas(r["intact"])
    ax.plot(x, y, color=ENCRE, lw=2.6, label="Intact")
    for c, d in r["degrades"].items():
        if d.get("coule"):
            ax.plot([], [], color=COUL_CAS[c], label=f"{c} {CAS[c]} : COULE")
            continue
        q = np.array(d["points"])
        lib = f"{c} {CAS[c]}" + (f" ({d['volume']})" if d.get("volume") else "")
        extreme = d.get("eliminatoire", True) is False
        ax.plot(q[:, 0], q[:, 1] * 100, "-." if extreme else "-" if d["ok"] else "--", color=COUL_CAS[c],
                lw=1.4 if extreme else 1.8,
                label=f"{lib} : {'se redresse' if d['ok'] else 'NE SE REDRESSE PAS'}" + (" (non éliminatoire)" if extreme else ""))
        if "points_bab" in d:
            q = np.array(d["points_bab"])
            ax.plot(q[:, 0], q[:, 1] * 100, ":", color=COUL_CAS[c], lw=1.4)
    axe_gz(ax)
    ax.set_title(titre or f"{r['code']} – {r['nom']} : intact et cas dégradés (KG + 1 cm ; pointillé fin = autre bord)")
    ax.legend(loc="upper left", bbox_to_anchor=(1.0, 1.0), fontsize=8)
    return sauver(fig, chemin)


def _section(ax, s, coul, titre, marge=0.06):
    ys = np.concatenate([np.array(c["yz"])[:, 0] for c in s["corps"]])
    zs = np.concatenate([np.array(c["yz"])[:, 1] for c in s["corps"]])
    l = max(abs(ys).max(), 0.3) + marge
    ax.axhspan(min(zs.min(), -0.1) - marge, 0, color=EAU, zorder=0)
    for c in s["corps"]:
        q = np.array(c["yz"])
        ax.fill(q[:, 0], q[:, 1], facecolor=coul if c["porte"] else "white", alpha=0.35 if c["porte"] else 0.8,
                edgecolor=ENCRE, lw=1.2, hatch=None if c["porte"] else "////", zorder=2)
    ax.axhline(0, color="#1b64be", lw=1.2, zorder=3)
    if s["largeur"] > 0:
        ax.plot([-s["largeur"] / 2, s["largeur"] / 2], [0, 0], color="#dc3c3d", lw=4, solid_capstyle="butt", zorder=4)
        ax.annotate(f"flottaison {s['largeur']:.2f} m", (l - 0.01, 0.01), ha="right", va="bottom", fontsize=8, color=ENCRE)
    for lab, (y, z), mk in (("G", s["G"], "o"), ("B", s["B"], "s")):
        ax.plot(y, z, mk, color=ENCRE, ms=7, mec="white", zorder=6)
        ax.annotate(lab, (y, z), xytext=(8, -3), textcoords="offset points", fontweight="bold", zorder=6)
    ax.set_xlim(-l, l)
    ax.set_ylim(min(zs.min(), -0.1) - marge, zs.max() + marge)
    ax.set_aspect("equal")
    ax.set_xlabel("y (m)")
    ax.set_ylabel("z au-dessus de l'eau (m)")
    ax.set_title(titre, fontsize=10)


def coupes(r, chemin):
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5))
    _section(a, r["coupes"]["endroit"], COULEUR[r["code"]], "À l'endroit")
    _section(b, r["coupes"]["retourne"], COULEUR[r["code"]], "Retourné (hachuré = aile noyée)")
    fig.suptitle(f"{r['code']} – {r['nom']} : coupe au maître-bau", x=0.02, ha="left")
    fig.tight_layout()
    return sauver(fig, chemin)


def schema_gz(r, chemin):
    """Principe : coupe réelle à 60° de gîte, avec G, B et le bras GZ."""
    s = r["coupes"]["gite60"]
    fig, ax = plt.subplots(figsize=(7, 6))
    s = {**s, "largeur": 0}
    _section(ax, s, COULEUR[r["code"]], f"{r['code']} à 60° de gîte : le bras de levier GZ")
    (yg, zg), (yb, zb) = s["G"], s["B"]
    zt = max(zg, zb) + 0.12
    ax.plot([yb, yb], [zb, zt], "--", color="#1b64be", lw=1.2)
    ax.plot([yg, yg], [zg, zt], "--", color="#dc3c3d", lw=1.2)
    ax.annotate("", (yb, zt - 0.02), (yg, zt - 0.02), arrowprops=dict(arrowstyle="<->", color=ENCRE))
    ax.text((yb + yg) / 2, zt, f"GZ = {abs(yb - yg) * 100:.1f} cm", ha="center", va="bottom", fontweight="bold")
    ax.annotate("", (yg, zg - 0.12), (yg, zg), arrowprops=dict(arrowstyle="-|>", color="#dc3c3d", lw=2), zorder=5)
    ax.text(yg - 0.015, zg - 0.11, "poids", ha="right", color=ENCRE)
    ax.annotate("", (yb, zb + 0.12), (yb, zb), arrowprops=dict(arrowstyle="-|>", color="#1b64be", lw=2), zorder=5)
    ax.text(yb + 0.02, zb + 0.10, "poussée", ha="left", color=ENCRE)
    return sauver(fig, chemin)


def large_etroit(r_large, r_etroit, chemin):
    """Flottaison retournée large (ailes restées sèches, cas D1) contre étroite."""
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 5))
    _section(a, r_large["section"], "#257de0", f"{r_large['titre']}\nappuyé sur une aile sèche, il y reste")
    _section(b, r_etroit["section"], COULEUR[r_etroit["code"]], f"{r_etroit['titre']}\nflottaison étroite, il bascule")
    fig.tight_layout()
    return sauver(fig, chemin)


def heatmap(rs, chemin, titre="Le bateau se redresse-t-il ? (concepts × cas dégradés)"):
    cas = list(CAS)
    fig, ax = plt.subplots(figsize=(10, 0.55 * len(rs) + 2.2))
    ax.set_xlim(0, len(cas) + 1)
    ax.set_ylim(len(rs), 0)
    for i, r in enumerate(rs):
        for j, c in enumerate(["intact"] + cas):
            d = r["intact"] if c == "intact" else r["degrades"].get(c)
            coul, t = ("#efefef", "s.o.") if d is None else ((OK, "oui") if d["ok"] else (KO, "NON"))
            if d is not None and not d["ok"] and d.get("eliminatoire", True) is False:
                coul, t = ENCRE2, "non\n(extrême)"        # test extrême : pas une élimination
            ax.add_patch(plt.Rectangle((j + 0.03, i + 0.05), 0.94, 0.90, color=coul, lw=0))
            ax.text(j + 0.5, i + 0.5, t, ha="center", va="center", fontsize=9, fontweight="bold",
                    color=ENCRE2 if d is None else "white")
    ax.set_yticks(np.arange(len(rs)) + 0.5, [f"{r['code']} ({r['n_echecs']} échec{'s' if r['n_echecs'] > 1 else ''})" for r in rs])
    noms = {"D1": "trous\nbouchés", "D2": "une aile\nbouchée", "D3": "eau 10 %\nmousse 3 %", "D4": "creux\n25 %",
            "D4m": "mousse 25 %\nextrême", "D4mc": "mousse 25 %\ncloisonnée", "D5": "masse\npont",
            "D6": "masse\nsous coque", "D7": "lest\ndécalé", "D8": "plateau\narraché"}
    ax.set_xticks(np.arange(len(cas) + 1) + 0.5, ["intact"] + [f"{c}\n{noms[c]}" for c in cas])
    ax.xaxis.tick_top()
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(titre, pad=14)
    return sauver(fig, chemin)


def barres(rs, chemin, champs, titre):
    """champs : [(clé, libellé, facteur, format)]. Un panneau par grandeur."""
    n = len(champs)
    fig, axs = plt.subplots(1, n, figsize=(3.6 * n + 0.8, 0.42 * len(rs) + 1.6), sharey=True)
    for ax, (k, lib, f, fmt) in zip(np.atleast_1d(axs), champs):
        v = [(r[k] or 0) * f for r in rs]
        ax.barh(range(len(rs)), v, height=0.62, color=[COULEUR[r["code"]] for r in rs])
        for i, x in enumerate(v):
            ax.text(x, i, " " + format(x, fmt), va="center", fontsize=9)
        ax.set_yticks(range(len(rs)), [r["code"] for r in rs])
        ax.invert_yaxis()
        ax.set_xlim(0, max(v) * 1.2 if max(v) > 0 else 1)
        ax.set_xlabel(lib)
        ax.grid(True, axis="x", lw=0.6)
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
    if n > 1:
        np.atleast_1d(axs)[0].invert_yaxis()
        np.atleast_1d(axs)[0].set_ylim(len(rs) - 0.5, -0.5)
    fig.suptitle(titre, x=0.02, ha="left")
    fig.tight_layout()
    return sauver(fig, chemin)


def avant_apres(avants, apres, chemin):
    champs = [("score_prop", "Score Testa", 1, ".0f"), ("F_lat", "Force latérale 10 m/s (N)", 1, ".0f"),
              ("production", "Production (Wh/j)", 1, ".0f"), ("E_Wh_km", "Wh/km", 1, ".2f"), ("n_echecs", "Cas dégradés en échec", 1, ".0f")]
    fig, axs = plt.subplots(1, len(champs), figsize=(17, 0.8 * len(apres) + 1.8), sharey=True)
    for ax, (k, lib, f, fmt) in zip(axs, champs):
        mx = 1e-9
        for i, (a, b) in enumerate(zip(avants, apres)):
            for dy, r, al in ((-0.19, a, 0.40), (0.19, b, 1.0)):
                v = r[k] * f
                mx = max(mx, v)
                ax.barh(i + dy, v, height=0.34, color=COULEUR[r["code"]], alpha=al)
                ax.text(max(v, 0), i + dy, f" {format(v, fmt)}" + ("" if r["go"] else " NO-GO"), va="center", fontsize=8)
        ax.set_xlim(0, mx * 1.45)
        ax.set_yticks(range(len(apres)), [b["code"] for b in apres])
        ax.set_xlabel(lib)
        ax.tick_params(axis="y", length=0)
    axs[0].set_ylim(len(apres) - 0.5, -0.5)
    fig.suptitle("Avant (clair) et après (foncé) optimisation", x=0.02, ha="left")
    fig.tight_layout()
    return sauver(fig, chemin)


def convergence(conv, code, chemin):
    """conv : {run: [(éval, meilleur score)]}."""
    fig, ax = plt.subplots(figsize=(9, 4.8))
    fin = max(v[-1][1] for v in conv.values())
    for run, pts in conv.items():
        p = np.array(pts)
        best = p[-1, 1] >= fin - 1e-9
        ax.plot(p[:, 0], p[:, 1], color=COULEUR[code], lw=2.2 if best else 1.0, alpha=1 if best else 0.45)
        if best:
            ax.annotate(f"départ {run} : {p[-1, 1]:.0f}", (p[-1, 0], p[-1, 1]), xytext=(-4, 6),
                        textcoords="offset points", ha="right")
    ax.set_ylim(max(-600, min(v[0][1] for v in conv.values())) , fin + 40)
    ax.set_xlabel("Évaluations")
    ax.set_ylabel("Meilleur score pénalisé")
    ax.grid(True, lw=0.6)
    ax.set_title(f"{code} : convergence de CMA-ES (un trait par départ)")
    return sauver(fig, chemin)


def sensibilite(data, chemin, titre, cle="score_prop", xlabel="Score Testa"):
    """data : {hypothèse: {code: score}}, première entrée = base."""
    hyp = list(data)
    codes = [c for c in ORDRE if c in data[hyp[0]]]
    fig, ax = plt.subplots(figsize=(11, 0.42 * len(hyp) + 1.8))
    for i, h in enumerate(hyp):
        for c in codes:
            r = data[h][c]
            ax.plot(r[cle], i, marker="o" if r["ok"] else "x", color=COULEUR[c], ms=8 if r["ok"] else 7, mew=2,
                    ls="", label=c if i == 0 else None)
    ax.axhspan(-0.5, 0.5, color="#f3f3f3", zorder=0)
    ax.set_yticks(range(len(hyp)), hyp)
    ax.set_ylim(len(hyp) - 0.5, -0.5)
    ax.grid(True, axis="x", lw=0.6)
    ax.set_xlabel(f"{xlabel} (rond = GO et tous les cas dégradés tenus ; croix = au moins un critère perdu)")
    ax.set_title(titre)
    hs, ls = ax.get_legend_handles_labels()
    ax.legend([plt.Line2D([], [], marker="o", ls="", ms=8, color=COULEUR[c]) for c in codes], codes,
              loc="upper left", bbox_to_anchor=(1.0, 1.0))
    return sauver(fig, chemin)


def vue_3d(maillage, chemin, code, titre):
    v, f = maillage
    fig = plt.figure(figsize=(11, 8))
    for k, (el, az, t) in enumerate(((22, -50, "trois quarts avant"), (0, -90, "profil"), (90, -90, "dessus"), (0, 180, "face"))):
        ax = fig.add_subplot(2, 2, k + 1, projection="3d")
        ax.plot_trisurf(v[:, 0], v[:, 1], v[:, 2], triangles=f, color=COULEUR[code], edgecolor="none", shade=True,
                        linewidth=0, antialiased=False)
        ax.set_box_aspect(np.ptp(v, axis=0), zoom=0.9)
        ax.view_init(el, az)
        ax.set_proj_type("ortho" if k else "persp")
        ax.set_title(t, fontsize=10)
        ax.set_axis_off()
    fig.suptitle(titre, x=0.02, ha="left")
    return sauver(fig, chemin, 130)
