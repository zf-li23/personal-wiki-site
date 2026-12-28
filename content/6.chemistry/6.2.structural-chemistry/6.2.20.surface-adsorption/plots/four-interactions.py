"""Two-orbital interactions: occupied-empty, occupied-occupied, and how a metal Fermi sea changes the last two cases."""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


def level(ax, x, y, n_el, w=0.5):
    ax.plot([x - w / 2, x + w / 2], [y, y], color="black", lw=1.8)
    dx = 0.08
    if n_el >= 1:
        ax.annotate("", xy=(x - dx, y + 0.32), xytext=(x - dx, y - 0.14),
                    arrowprops=dict(arrowstyle="-|>", color="C3", lw=1.1, mutation_scale=7))
    if n_el == 2:
        ax.annotate("", xy=(x + dx, y - 0.14), xytext=(x + dx, y + 0.32),
                    arrowprops=dict(arrowstyle="-|>", color="C3", lw=1.1, mutation_scale=7))


def link(ax, x0, y0, x1, y1):
    ax.plot([x0, x1], [y0, y1], color="0.55", lw=0.8, ls="--")


def diagram(ax, ya, yb, n_a, n_b, n_bond, n_anti, title, fermi=None):
    xa, xm, xb = 0.0, 1.3, 2.6
    ym = min(ya, yb) - 0.9
    yp = max(ya, yb) + 1.1
    level(ax, xa, ya, n_a)
    level(ax, xb, yb, n_b)
    level(ax, xm, ym, n_bond)
    level(ax, xm, yp, n_anti)
    for y in (ym, yp):
        link(ax, xa + 0.25, ya, xm - 0.25, y)
        link(ax, xm + 0.25, y, xb - 0.25, yb)
    if fermi is not None:
        ax.axhline(fermi, xmin=0.02, xmax=0.98, color="C0", lw=1.0, ls=":")
        ax.add_patch(Rectangle((3.15, fermi - 2.6), 0.45, 2.6, facecolor="C0", alpha=0.35,
                               edgecolor="C0", hatch="///"))
        ax.add_patch(Rectangle((3.15, fermi), 0.45, 1.4, facecolor="none", edgecolor="C0"))
        ax.text(3.75, fermi, r"$\varepsilon_{\mathrm{F}}$", va="center", color="C0")
        ax.text(3.375, fermi - 3.0, "metal", ha="center", fontsize=8, color="C0")
    ax.set_title(title, fontsize=9)
    ax.set_xlim(-0.6, 4.2)
    ax.set_ylim(-3.6, 3.2)
    ax.axis("off")


fig, axes = plt.subplots(1, 4, figsize=(11, 3.4))
diagram(axes[0], -0.6, 0.6, 2, 0, 2, 0, "(a) occupied + empty:\nnet bonding")
diagram(axes[1], -0.3, 0.3, 2, 2, 2, 2, "(b) occupied + occupied:\nnet repulsive")
diagram(axes[2], -0.9, -0.5, 2, 2, 2, 0,
        "(c) occupied + occupied at a metal:\nantibonding level empties", fermi=0.1)
diagram(axes[3], 0.6, 1.0, 0, 0, 2, 0,
        "(d) empty + empty at a metal:\nbonding level fills", fermi=0.0)
fig.tight_layout()
