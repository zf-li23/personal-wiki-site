import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Ellipse

POS = "#2563eb"
NEG = "#dc2626"
BOND = "#94a3b8"

ang = np.radians([0, 120, 240])
H = 1.15 * np.column_stack([np.cos(ang), np.sin(ang)])
s6, s2, s3 = np.sqrt(6), np.sqrt(2), np.sqrt(3)
salcs = [
    (np.array([1, 1, 1]) / s3, "s", r"$a_1$:  $s_1=(s_\mathrm{A}+s_\mathrm{B}+s_\mathrm{C})/\sqrt{3}$" + "\n" + r"with N 2s"),
    (np.array([2, -1, -1]) / s6, "px", r"$e$:  $s_2=(2s_\mathrm{A}-s_\mathrm{B}-s_\mathrm{C})/\sqrt{6}$" + "\n" + r"with N 2p$_x$"),
    (np.array([0, 1, -1]) / s2, "py", r"$e$:  $s_3=(s_\mathrm{B}-s_\mathrm{C})/\sqrt{2}$" + "\n" + r"with N 2p$_y$"),
]


def p_orbital(ax, direction):
    d = np.array(direction, float)
    angle = np.degrees(np.arctan2(d[1], d[0]))
    for sign, col in [(1, POS), (-1, NEG)]:
        c = sign * 0.33 * d
        ax.add_patch(Ellipse(c, 0.62, 0.36, angle=angle, color=col, alpha=0.75, lw=0))


fig, axes = plt.subplots(1, 3, figsize=(12, 4.6))
for ax, (coef, n_orb, title) in zip(axes, salcs):
    for p in H:
        ax.plot([0, p[0]], [0, p[1]], color=BOND, lw=2.5, zorder=0)
    for p, c, name in zip(H, coef, "ABC"):
        if abs(c) > 1e-9:
            ax.add_patch(Circle(p, 0.42 * abs(c) / 0.82, color=POS if c > 0 else NEG, alpha=0.8, lw=0, zorder=2))
        else:
            ax.add_patch(Circle(p, 0.06, color=BOND, zorder=2))
        off = 1.3 * p / np.linalg.norm(p) * 0.45
        ax.text(*(p + off), name, ha="center", va="center", fontsize=11)
    if n_orb == "s":
        ax.add_patch(Circle((0, 0), 0.3, color=POS, alpha=0.75, lw=0, zorder=1))
    elif n_orb == "px":
        p_orbital(ax, (1, 0))
    else:
        p_orbital(ax, (0, 1))
    ax.text(0, 0, "N", ha="center", va="center", fontsize=11, zorder=3)
    ax.set_xlim(-1.6, 1.9)
    ax.set_ylim(-1.75, 1.75)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=11)

axes[0].annotate("", xy=(1.85, -1.55), xytext=(1.35, -1.55), arrowprops=dict(arrowstyle="->", color="#7c3aed"))
axes[0].text(1.6, -1.42, "$x$", color="#7c3aed", ha="center")
fig.subplots_adjust(left=0.01, right=0.99, top=0.86, bottom=0.02, wspace=0.05)
