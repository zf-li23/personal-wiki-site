"""Lattice planes (100), (110), (111) and (210) in a cubic cell, with their axis intercepts."""

import itertools

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

corners = np.array(list(itertools.product([0, 1], repeat=3)), float)
PLANES = [
    ("(100)", [[1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 0, 1]], "intercepts 1, $\\infty$, $\\infty$"),
    ("(110)", [[1, 0, 0], [0, 1, 0], [0, 1, 1], [1, 0, 1]], "intercepts 1, 1, $\\infty$"),
    ("(111)", [[1, 0, 0], [0, 1, 0], [0, 0, 1]], "intercepts 1, 1, 1"),
    ("(210)", [[0.5, 0, 0], [0, 1, 0], [0, 1, 1], [0.5, 0, 1]], "intercepts 1/2, 1, $\\infty$"),
]

fig = plt.figure(figsize=(12, 3.8))
for k, (name, poly, note) in enumerate(PLANES):
    ax = fig.add_subplot(1, 4, k + 1, projection="3d")
    for a, b in itertools.combinations(range(8), 2):
        if np.sum(np.abs(corners[a] - corners[b])) == 1:
            ax.plot(*zip(corners[a], corners[b]), color="0.55", lw=0.9)
    ax.add_collection3d(Poly3DCollection([poly], facecolor="C0", alpha=0.45, edgecolor="C0", lw=1.5))
    for v, lab in [((1.35, 0, 0), "$\\mathbf{a}$"), ((0, 1.35, 0), "$\\mathbf{b}$"), ((0, 0, 1.35), "$\\mathbf{c}$")]:
        ax.quiver(0, 0, 0, *v, color="C3", arrow_length_ratio=0.12, lw=1.3)
        ax.text(*(np.array(v) * 1.08), lab, color="C3", fontsize=11)
    ax.set_xlim(0, 1.3)
    ax.set_ylim(0, 1.3)
    ax.set_zlim(0, 1.3)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=20, azim=25)
    ax.set_axis_off()
    ax.set_title(f"{name}\n{note}", fontsize=11)
fig.subplots_adjust(left=0, right=1, top=0.86, bottom=0, wspace=0)
