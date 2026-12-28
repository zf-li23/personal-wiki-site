import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

COL = {"O": "#dc2626", "N": "#2563eb", "C": "#64748b", "S": "#ca8a04", "F": "#16a34a", "H": "#a3a3a3"}
SIZE = {"O": 260, "N": 260, "C": 220, "S": 300, "F": 200, "H": 110}
AXIS = {"C": "#7c3aed", "S": "#ea580c", "C2": "#0891b2"}
PLANE = "#3b82f6"


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def draw_molecule(ax, atoms, bonds):
    for i, j in bonds:
        p, q = atoms[i][1], atoms[j][1]
        ax.plot(*zip(p, q), color="#94a3b8", lw=3, zorder=1)
    for el, p in atoms:
        ax.scatter(*p, s=SIZE[el], color=COL[el], depthshade=False, edgecolors="none", zorder=3)


def draw_axis(ax, direction, length, label, color, label_end=1.12, ls="-"):
    d = unit(direction)
    ax.plot(*zip(-length * d, length * d), color=color, lw=1.8, ls=ls, zorder=2)
    ax.text(*(label_end * length * d), label, color=color, fontsize=12, ha="center", va="center")


def draw_plane(ax, normal, half, label=None, label_pos=None):
    # all planes drawn here are vertical (they contain the z axis)
    n = unit(normal)
    a = unit(np.cross(n, [0, 0, 1]))
    b = np.array([0.0, 0.0, 1.0])
    corners = [s * half * a + t * half * b for s, t in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
    poly = Poly3DCollection([corners], alpha=0.16, facecolor=PLANE, edgecolor=PLANE, lw=0.8)
    ax.add_collection3d(poly)
    if label:
        ax.text(*label_pos, label, color=PLANE, fontsize=12)


def finish(ax, title, lim=1.5, elev=18, azim=-60):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    ax.set_title(title, fontsize=12)


fig = plt.figure(figsize=(15, 3.6))

# H2O, C2v: molecule in the xz plane
ax = fig.add_subplot(1, 5, 1, projection="3d")
atoms = [("O", (0, 0, 0.12)), ("H", (0.76, 0, -0.47)), ("H", (-0.76, 0, -0.47))]
draw_plane(ax, (0, 1, 0), 1.05, r"$\sigma_{\mathrm{v}}(xz)$", (0.6, 0, 1.15))
draw_plane(ax, (1, 0, 0), 1.05, r"$\sigma_{\mathrm{v}}'(yz)$", (0, -0.7, -1.45))
draw_axis(ax, (0, 0, 1), 1.25, r"$C_2$", AXIS["C"])
draw_molecule(ax, atoms, [(0, 1), (0, 2)])
finish(ax, r"H$_2$O  ($C_{2\mathrm{v}}$)")

# NH3, C3v
ax = fig.add_subplot(1, 5, 2, projection="3d")
ang = np.radians([0, 120, 240])
hs = [("H", (0.94 * np.cos(a), 0.94 * np.sin(a), -0.38)) for a in ang]
atoms = [("N", (0, 0, 0.2))] + hs
for a in ang:
    draw_plane(ax, (-np.sin(a), np.cos(a), 0), 0.95)
ax.text(0.9, 0.0, 0.95, r"$3\sigma_{\mathrm{v}}$", color=PLANE, fontsize=12)
draw_axis(ax, (0, 0, 1), 1.25, r"$C_3$", AXIS["C"])
draw_molecule(ax, atoms, [(0, 1), (0, 2), (0, 3)])
finish(ax, r"NH$_3$  ($C_{3\mathrm{v}}$)")

# staggered ethane, D3d
ax = fig.add_subplot(1, 5, 3, projection="3d")
top = [("H", (1.02 * np.cos(a), 1.02 * np.sin(a), 1.16)) for a in np.radians([0, 120, 240])]
bot = [("H", (1.02 * np.cos(a), 1.02 * np.sin(a), -1.16)) for a in np.radians([60, 180, 300])]
atoms = [("C", (0, 0, 0.77)), ("C", (0, 0, -0.77))] + top + bot
draw_plane(ax, (0, 1, 0), 1.35, r"$\sigma_{\mathrm{d}}$", (1.1, 0, 1.45))
draw_axis(ax, (0, 0, 1), 1.6, r"$C_3,\ S_6$", AXIS["C"], label_end=1.15)
draw_axis(ax, (0, 1, 0), 1.45, r"$C_2$", AXIS["C2"])
draw_molecule(ax, atoms, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (1, 6), (1, 7)])
finish(ax, r"staggered C$_2$H$_6$  ($D_{3\mathrm{d}}$)", lim=1.7)

# CH4, Td
ax = fig.add_subplot(1, 5, 4, projection="3d")
v = 0.63 * np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)
atoms = [("C", (0, 0, 0))] + [("H", tuple(p)) for p in v]
draw_plane(ax, (1, -1, 0), 1.1, r"$\sigma_{\mathrm{d}}$", (-0.9, -0.9, 1.15))
draw_axis(ax, (1, 1, 1), 1.3, r"$C_3$", AXIS["C"])
draw_axis(ax, (0, 0, 1), 1.25, r"$S_4,\ C_2$", AXIS["S"], label_end=1.18)
draw_molecule(ax, atoms, [(0, k) for k in range(1, 5)])
finish(ax, r"CH$_4$  ($T_{\mathrm{d}}$)")

# SF6, Oh
ax = fig.add_subplot(1, 5, 5, projection="3d")
f = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
atoms = [("S", (0, 0, 0))] + [("F", p) for p in f]
for d in f[::2]:
    draw_axis(ax, d, 1.35, r"$C_4$", AXIS["C"])
draw_axis(ax, (1, 1, 1), 1.3, r"$C_3$", AXIS["C2"])
draw_molecule(ax, atoms, [(0, k) for k in range(1, 7)])
finish(ax, r"SF$_6$  ($O_{\mathrm{h}}$)")

fig.subplots_adjust(left=0, right=1, top=0.9, bottom=0, wspace=0)
