"""Proximity labeling, schematic. A bait protein generates a reactive species; the species
diffuses and is quenched, so its lifetime tau and diffusion constant D set a labeling radius of
order sqrt(D tau). Species with shorter lifetimes label a smaller neighbourhood. Radii are
drawn to illustrate the ordering only and are not to scale; prey proteins inside a circle are
labeled."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

rng = np.random.default_rng(0)
fig, axes = plt.subplots(1, 3, figsize=(7.6, 3.2))
panels = [
    ("BioID, TurboID\nbiotinoyl-AMP\nlifetime: minutes", 1.00),
    ("APEX\nphenoxyl radical\nlifetime: below 1 ms", 0.62),
    ("photocatalytic\ncarbene from diazirine\nlifetime: nanoseconds", 0.30),
]
pts = rng.uniform(-1.15, 1.15, size=(70, 2))
dist = np.hypot(pts[:, 0], pts[:, 1])
pts = pts[dist > 0.18]
dist = np.hypot(pts[:, 0], pts[:, 1])
for ax, (title, r) in zip(axes, panels):
    ax.add_patch(Circle((0, 0), r, fill=True, alpha=0.12, color="C0", lw=0))
    ax.add_patch(Circle((0, 0), r, fill=False, color="C0", lw=1.2, ls="--"))
    inside = dist < r
    ax.plot(pts[inside, 0], pts[inside, 1], "o", color="C3", ms=4)
    ax.plot(pts[~inside, 0], pts[~inside, 1], "o", color="0.6", ms=4)
    ax.add_patch(Circle((0, 0), 0.16, color="C0"))
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=8)
fig.text(0.5, 0.02, "blue: bait protein with the labeling enzyme or catalyst;  red: labeled neighbours;  grey: unlabeled",
         ha="center", fontsize=8)
fig.subplots_adjust(left=0.02, right=0.98, top=0.76, bottom=0.1, wspace=0.05)
