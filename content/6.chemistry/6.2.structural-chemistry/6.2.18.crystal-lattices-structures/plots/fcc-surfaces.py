"""Top views of fcc(100), fcc(110) and fcc(111) with surface cells and adsorption sites,
and the Ni(100)-c(2x2)-CO overlayer with its p(1x1), c(2x2) and primitive cells."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

TOP, SECOND = "C0", "#9ecae1"
SITE = dict(marker="X", s=90, color="C3", edgecolors="white", linewidths=0.6, zorder=6)


def layer(ax, a1, a2, origin, color, r, rng=range(-4, 6), alpha=1.0, z=2):
    pts = []
    for m in rng:
        for n in rng:
            p = origin + m * np.asarray(a1) + n * np.asarray(a2)
            if -0.2 < p[0] < 3.4 and -0.2 < p[1] < 3.0:
                ax.add_patch(Circle(p, r, facecolor=color, edgecolor="black", lw=0.5, alpha=alpha, zorder=z))
                pts.append(p)
    return pts


def cell(ax, o, a1, a2, color, ls="-"):
    o, a1, a2 = map(np.asarray, (o, a1, a2))
    ax.add_patch(Polygon([o, o + a1, o + a1 + a2, o + a2], closed=True, fill=False, edgecolor=color, lw=1.8, ls=ls, zorder=5))


def site(ax, p, label, dx=0.1, dy=0.12):
    ax.scatter(*p, **SITE)
    ax.text(p[0] + dx, p[1] + dy, label, fontsize=9, color="C3", zorder=7,
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.75, pad=0.5))


def finish(ax, title):
    ax.set_xlim(-0.3, 3.4)
    ax.set_ylim(-0.3, 3.0)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=11)


fig, axes = plt.subplots(1, 4, figsize=(14, 4.2))
s3 = np.sqrt(3)

ax = axes[0]
layer(ax, (1, 0), (0, 1), np.array([0.5, 0.5]), SECOND, 0.5, z=1)
layer(ax, (1, 0), (0, 1), np.array([0.0, 0.0]), TOP, 0.4)
cell(ax, (1, 1), (1, 0), (0, 1), "black")
site(ax, (1, 1), "top")
site(ax, (1.5, 2), "bridge")
site(ax, (2.5, 1.5), "hollow\n(4-fold)")
finish(ax, "fcc(100)")

ax = axes[1]
r2 = np.sqrt(2)
layer(ax, (1, 0), (0, r2), np.array([0.5, r2 / 2]), SECOND, 0.5, z=1)
layer(ax, (1, 0), (0, r2), np.array([0.0, 0.0]), TOP, 0.4)
cell(ax, (1, 0), (1, 0), (0, r2), "black")
site(ax, (1, 0), "top")
site(ax, (2.5, 0), "short bridge")
site(ax, (1, r2 / 2), "long bridge")
site(ax, (2.5, r2 / 2), "hollow")
finish(ax, "fcc(110)")

ax = axes[2]
a1, a2 = np.array([1, 0]), np.array([0.5, s3 / 2])
layer(ax, a1, a2, (a1 + a2) / 3, SECOND, 0.5, z=1)
layer(ax, a1, a2, np.array([0.0, 0.0]), TOP, 0.4)
o = a1 + a2
cell(ax, o, a1, a2, "black")
site(ax, o, "top")
site(ax, o + a1 / 2, "bridge", dy=-0.3)
site(ax, o + 2 * (a1 + a2) / 3, "fcc hollow")
site(ax, o + (a1 + a2) / 3 + a1, "hcp hollow")
finish(ax, "fcc(111)")

ax = axes[3]
layer(ax, (1, 0), (0, 1), np.array([0.0, 0.0]), TOP, 0.5, alpha=0.55)
for m in range(-2, 6):
    for n in range(-2, 6):
        p = np.array([m, n], float)
        if (m + n) % 2 == 0 and -0.2 < p[0] < 3.4 and -0.2 < p[1] < 3.0:
            ax.add_patch(Circle(p, 0.25, facecolor="0.2", edgecolor="white", lw=0.6, zorder=6))
cell(ax, (0, 1), (1, 0), (0, 1), "black")
cell(ax, (0, 0), (2, 0), (0, 2), "C4", ls="--")
cell(ax, (2, 0), (1, 1), (-1, 1), "C3")
finish(ax, "Ni(100)-c(2$\\times$2)-CO\nblack p(1$\\times$1), purple c(2$\\times$2), red ($\\sqrt{2}\\times\\sqrt{2}$)R45$^\\circ$")
fig.subplots_adjust(left=0.01, right=0.99, top=0.9, bottom=0.02, wspace=0.05)
