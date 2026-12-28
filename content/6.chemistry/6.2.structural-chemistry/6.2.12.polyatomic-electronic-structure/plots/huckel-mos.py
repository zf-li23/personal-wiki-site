"""Hueckel pi MOs of butadiene and benzene: levels (E - alpha)/|beta| = -x and
coefficients drawn on the carbon skeleton (circle area ~ c^2, colour = sign)."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

POS, NEG, BOND = "#2563eb", "#dc2626", "#94a3b8"


def huckel(adj):
    x, c = np.linalg.eigh(adj)
    order = np.argsort(-x)          # bonding (large x) first
    return x[order], c[:, order]


def skeleton(ax, pos, edges, coef, x0, y0, scale):
    p = pos * scale + np.array([x0, y0])
    for i, j in edges:
        ax.plot(*zip(p[i], p[j]), color=BOND, lw=1.5, zorder=1)
    for (px, py), c in zip(p, coef):
        r = 0.48 * scale * abs(c)
        if r > 1e-3:
            ax.add_patch(Circle((px, py), r, color=POS if c > 0 else NEG, alpha=0.8, lw=0, zorder=2))
        else:
            ax.add_patch(Circle((px, py), 0.04 * scale, color=BOND, zorder=2))


fig, axes = plt.subplots(1, 2, figsize=(11, 6.2))

# butadiene (s-cis drawn as zigzag for clarity)
A = np.zeros((4, 4))
for i in range(3):
    A[i, i + 1] = A[i + 1, i] = 1
x, c = huckel(A)
pos = np.array([[0, 0], [0.87, 0.5], [1.73, 0], [2.6, 0.5]]) - np.array([1.3, 0.25])
edges = [(0, 1), (1, 2), (2, 3)]
ax = axes[0]
for k in range(4):
    y = -x[k]
    ax.plot([-0.6, 0.6], [y, y], color="black", lw=1.8)
    ax.text(-0.75, y, f"{y:+.3f}", ha="right", va="center", fontsize=9)
    if k < 2:
        for dx, up in ((-0.12, True), (0.12, False)):
            y1, y2 = (y - 0.2, y + 0.2) if up else (y + 0.2, y - 0.2)
            ax.annotate("", xy=(dx, y2), xytext=(dx, y1),
                        arrowprops=dict(arrowstyle="-|>", color="C3", lw=1.1, mutation_scale=9))
    sign = 1 if np.sum(c[:, k]) >= 0 else -1
    skeleton(ax, pos, edges, sign * c[:, k], 2.6, y, 0.55)
    ax.text(4.4, y, rf"$\psi_{k + 1}$", va="center", fontsize=10)
ax.set_title("butadiene", fontsize=11)
ax.set_xlim(-2.0, 5.0)
ax.set_ylim(-2.6, 2.6)
ax.set_ylabel(r"$(E-\alpha)/|\beta|$")
ax.set_xticks([])
for side in ("top", "right", "bottom"):
    ax.spines[side].set_visible(False)

# benzene: use real combinations matching the text
s6, s12 = np.sqrt(6), np.sqrt(12)
mos = [
    (2, np.array([1, 1, 1, 1, 1, 1]) / s6, r"$a_{2\mathrm{u}}$"),
    (1, np.array([2, 1, -1, -2, -1, 1]) / s12, r"$e_{1\mathrm{g}}$"),
    (1, np.array([0, 1, 1, 0, -1, -1]) / 2, ""),
    (-1, np.array([2, -1, -1, 2, -1, -1]) / s12, r"$e_{2\mathrm{u}}$"),
    (-1, np.array([0, 1, -1, 0, 1, -1]) / 2, ""),
    (-2, np.array([1, -1, 1, -1, 1, -1]) / s6, r"$b_{2\mathrm{g}}$"),
]
ang = np.pi / 2 - np.arange(6) * np.pi / 3
ring = np.column_stack([np.cos(ang), np.sin(ang)])
redges = [(i, (i + 1) % 6) for i in range(6)]
ax = axes[1]
seen = {}
for xk, coef, lab in mos:
    y = -xk
    n = seen.get(y, 0)
    seen[y] = n + 1
    degenerate = sum(1 for m in mos if m[0] == xk) == 2
    xc = (-0.45 + 0.9 * n) if degenerate else 0.0
    ax.plot([xc - 0.35, xc + 0.35], [y, y], color="black", lw=1.8)
    if y < 0:
        for dx, up in ((-0.09, True), (0.09, False)):
            y1, y2 = (y - 0.2, y + 0.2) if up else (y + 0.2, y - 0.2)
            ax.annotate("", xy=(xc + dx, y2), xytext=(xc + dx, y1),
                        arrowprops=dict(arrowstyle="-|>", color="C3", lw=1.1, mutation_scale=9))
    skeleton(ax, ring, redges, coef, 2.2 + 1.5 * n, y, 0.38)
    if lab:
        ax.text(-1.05, y, lab + f"  {y:+.0f}", ha="right", va="center", fontsize=10)
ax.set_title("benzene", fontsize=11)
ax.set_xlim(-2.6, 4.6)
ax.set_ylim(-2.6, 2.6)
ax.set_xticks([])
ax.set_yticks([])
for side in ("top", "right", "bottom", "left"):
    ax.spines[side].set_visible(False)
for a in axes:
    a.set_aspect("equal")
fig.tight_layout()
