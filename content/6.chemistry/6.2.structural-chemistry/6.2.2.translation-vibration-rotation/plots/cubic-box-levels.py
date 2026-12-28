"""Particle in a cubic box: energy levels in units of h^2/8mL^2 with their degeneracies."""

import itertools
from collections import defaultdict

import matplotlib.pyplot as plt

levels = defaultdict(list)
for n in itertools.product(range(1, 6), repeat=3):
    s = sum(k * k for k in n)
    if s <= 27:
        levels[s].append(n)

fig, ax = plt.subplots(figsize=(6.6, 5.2))
for s, states in sorted(levels.items()):
    g = len(states)
    width = 0.22 * g
    for k in range(g):
        x0 = -width / 2 + k * 0.22
        ax.plot([x0 + 0.02, x0 + 0.20], [s, s], color="C0", lw=2)
    kinds = sorted({tuple(sorted(n, reverse=True)) for n in states}, reverse=True)
    label = ", ".join("(" + ",".join(map(str, k)) + ")" for k in kinds) + f"  g = {g}"
    ax.text(0.85, s, label, va="center", fontsize=8.5)
ax.set_xlim(-0.9, 2.2)
ax.set_ylim(0, 28.5)
ax.set_xticks([])
ax.set_ylabel(r"$E\,/\,(h^2/8mL^2) = n_x^2 + n_y^2 + n_z^2$")
ax.set_title("Cubic box: levels and degeneracies")
fig.tight_layout()
