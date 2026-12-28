import numpy as np
import matplotlib.pyplot as plt

H_UP = "#2563eb"
H_DOWN = "#dc2626"
C_COL = "#64748b"
AX_COL = "#ea580c"
GHOST = "#a3a3a3"

base = 0.68 * np.array([(1, 1, 1), (-1, -1, 1), (1, -1, -1), (-1, 1, -1)], float)


def rot_z(p, deg):
    t = np.radians(deg)
    c, s = np.cos(t), np.sin(t)
    return np.array([c * p[0] - s * p[1], s * p[0] + c * p[1], p[2]])


def panel(ax, pts, title):
    for p in base:
        ax.scatter(*p, s=260, facecolors="none", edgecolors=GHOST, linestyles="--", depthshade=False)
    ax.plot([0, 0], [0, 0], [-1.3, 1.3], color=AX_COL, lw=1.6)
    ax.text(0, 0, 1.45, r"$S_4$ axis", color=AX_COL, ha="center", fontsize=11)
    for k, p in enumerate(pts):
        ax.plot([0, p[0]], [0, p[1]], [0, p[2]], color="#94a3b8", lw=2.5)
        col = H_UP if k < 2 else H_DOWN
        ax.scatter(*p, s=150, color=col, depthshade=False, edgecolors="none")
        ax.text(*(1.25 * p), str(k + 1), fontsize=11, ha="center", va="center")
    ax.scatter(0, 0, 0, s=230, color=C_COL, depthshade=False, edgecolors="none")
    ax.set_xlim(-1.2, 1.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_zlim(-1.2, 1.2)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=14, azim=-55)
    ax.set_axis_off()
    ax.set_title(title, fontsize=12)


fig = plt.figure(figsize=(11, 3.9))
step1 = np.array([rot_z(p, 90) for p in base])
step2 = step1 * np.array([1, 1, -1])
panel(fig.add_subplot(1, 3, 1, projection="3d"), base, "CH$_4$")
panel(fig.add_subplot(1, 3, 2, projection="3d"), step1, r"after $C_4$: no match")
panel(fig.add_subplot(1, 3, 3, projection="3d"), step2, r"after $\sigma_{\mathrm{h}}C_4 = S_4$: match")
fig.legend(
    handles=[
        plt.Line2D([], [], marker="o", ls="", color=H_UP, markersize=9, label="H 1, 2 (initially upper)"),
        plt.Line2D([], [], marker="o", ls="", color=H_DOWN, markersize=9, label="H 3, 4 (initially lower)"),
        plt.Line2D([], [], marker="o", ls="", markerfacecolor="none", markeredgecolor=GHOST, markersize=11, label="original H positions"),
    ],
    loc="lower center",
    ncol=3,
    frameon=False,
)
fig.subplots_adjust(left=0, right=1, top=0.92, bottom=0.1, wspace=0)
