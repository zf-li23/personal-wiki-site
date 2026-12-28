"""Side view of close-packed stacking sequences: ccp (ABC), hcp (AB) and dhcp (ABAC)."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

SHIFT = {"A": 0.0, "B": 1 / 3, "C": 2 / 3}
COLOR = {"A": "C0", "B": "C1", "C": "C2"}
CASES = [
    ("ccp (fcc): ABC ABC", "ABCABCAB", 3),
    ("hcp: AB AB", "ABABABAB", 2),
    ("dhcp: ABAC ABAC", "ABACABAC", 4),
]
dz = np.sqrt(2 / 3)  # layer spacing for touching spheres of diameter 1 (projected schematic)

fig, axes = plt.subplots(1, 3, figsize=(12, 5.2))
for ax, (title, seq, period) in zip(axes, CASES):
    for k, letter in enumerate(seq):
        z = k * dz
        for i in range(-1, 5):
            x = i + SHIFT[letter]
            if -0.6 < x < 4.0:
                ax.add_patch(Circle((x, z), 0.48, facecolor=COLOR[letter], edgecolor="black", lw=0.6, alpha=0.85))
        ax.text(4.35, z, letter, fontsize=13, va="center", color=COLOR[letter], fontweight="bold")
    top = period * dz
    ax.annotate("", xy=(-1.0, top), xytext=(-1.0, 0), arrowprops=dict(arrowstyle="<->", color="0.3"))
    ax.text(-1.15, top / 2, "repeat", ha="right", va="center", fontsize=10, rotation=90)
    ax.set_xlim(-1.6, 4.8)
    ax.set_ylim(-0.7, len(seq) * dz)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=11)
fig.subplots_adjust(left=0.01, right=0.99, top=0.92, bottom=0.02, wspace=0.05)
