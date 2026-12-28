"""The five plane (2D) Bravais lattices with a conventional cell for each."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

LATTICES = [
    ("oblique\n$a \\neq b$, $\\gamma \\neq 90^\\circ$\npoint group 2", (1.0, 0.0), (0.45, 0.8), False),
    ("rectangular\n$a \\neq b$, $\\gamma = 90^\\circ$\npoint group 2mm", (1.0, 0.0), (0.0, 0.7), False),
    ("centered rectangular\n$a \\neq b$, $\\gamma = 90^\\circ$\npoint group 2mm", (1.2, 0.0), (0.0, 0.75), True),
    ("square\n$a = b$, $\\gamma = 90^\\circ$\npoint group 4mm", (0.85, 0.0), (0.0, 0.85), False),
    ("hexagonal\n$a = b$, $\\gamma = 120^\\circ$\npoint group 6mm", (0.9, 0.0), (-0.45, 0.9 * np.sqrt(3) / 2), False),
]

fig, axes = plt.subplots(1, 5, figsize=(13, 3.6))
for ax, (title, a, b, centered) in zip(axes, LATTICES):
    a, b = np.array(a), np.array(b)
    pts = [m * a + n * b for m in range(-4, 5) for n in range(-4, 5)]
    if centered:
        pts += [p + (a + b) / 2 for p in pts]
    pts = np.array(pts)
    keep = (np.abs(pts[:, 0]) < 1.9) & (np.abs(pts[:, 1]) < 1.45)
    origin = np.zeros(2)
    ax.add_patch(Polygon([origin, a, a + b, b], closed=True, facecolor="C0", alpha=0.18, edgecolor="C0", lw=1.4))
    ax.scatter(pts[keep, 0], pts[keep, 1], s=22, color="black", zorder=3)
    for v, name in [(a, "$\\mathbf{a}$"), (b, "$\\mathbf{b}$")]:
        ax.annotate("", xy=v, xytext=origin, arrowprops=dict(arrowstyle="->", color="C3", lw=1.6), zorder=4)
        perp = np.array([-v[1], v[0]]) / np.linalg.norm(v)
        side = -1 if name.endswith("a}$") else 1
        ax.text(*(v * 0.5 + side * 0.16 * perp), name, color="C3", fontsize=11, ha="center", va="center")
    if centered:
        p1 = (a + b) / 2
        ax.add_patch(Polygon([origin, p1, b, (b - a) / 2], closed=True, fill=False, edgecolor="C2", lw=1.2, ls="--"))
    ax.set_xlim(-1.9, 1.9)
    ax.set_ylim(-1.6, 1.6)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=10)
fig.subplots_adjust(left=0.01, right=0.99, top=0.78, bottom=0.02, wspace=0.05)
