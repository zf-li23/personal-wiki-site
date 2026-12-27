"""Projection of the 2^(3-1) design with I = ABC onto each pair of factors: three full 2^2 designs."""

import matplotlib.pyplot as plt
import numpy as np

runs = np.array([[-1, -1, 1], [1, -1, -1], [-1, 1, -1], [1, 1, 1]])  # C = AB

fig = plt.figure(figsize=(11, 3.4))
ax = fig.add_subplot(1, 4, 1, projection="3d")
corners = [(a, b, c) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
for p in corners:
    for q in corners:
        if sum(abs(np.subtract(p, q))) == 2:
            ax.plot(*zip(p, q), color="gray", lw=0.8)
ax.scatter(runs[:, 0], runs[:, 1], runs[:, 2], s=60, color="C3", depthshade=False)
ax.set_xlabel("A")
ax.set_ylabel("B")
ax.set_zlabel("C")
ax.set_xticks([-1, 1])
ax.set_yticks([-1, 1])
ax.set_zticks([-1, 1])
ax.set_title("$2^{3-1}_{\mathrm{III}}$, $I = ABC$", fontsize=10)

pairs = [(0, 1, "A", "B"), (0, 2, "A", "C"), (1, 2, "B", "C")]
for n, (i, j, li, lj) in enumerate(pairs):
    ax = fig.add_subplot(1, 4, n + 2)
    ax.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color="gray", lw=0.8)
    ax.scatter(runs[:, i], runs[:, j], s=60, color="C3", zorder=3)
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.5, 1.5)
    ax.set_aspect("equal")
    ax.set_xticks([-1, 1])
    ax.set_yticks([-1, 1])
    ax.set_xlabel(li)
    ax.set_ylabel(lj)
    ax.set_title(f"projection on {li}, {lj}: full $2^2$", fontsize=10)
fig.tight_layout()
