"""The AB and AB^2 components of a 3 x 3 interaction as two orthogonal Latin squares, and the 3^(3-1) fraction L_ABC = 0."""

import matplotlib.pyplot as plt
import numpy as np

colors = ["C0", "C1", "C2"]
fig = plt.figure(figsize=(11, 3.8))
for n, (mult, title) in enumerate([(1, r"$L_{AB} = x_1 + x_2 \ (\mathrm{mod}\ 3)$"),
                                   (2, r"$L_{AB^2} = x_1 + 2x_2 \ (\mathrm{mod}\ 3)$")]):
    ax = fig.add_subplot(1, 3, n + 1)
    for x1 in range(3):
        for x2 in range(3):
            v = (x1 + mult * x2) % 3
            x, y = x2, 2 - x1
            ax.add_patch(plt.Rectangle((x, y), 1, 1, color=colors[v], alpha=0.35, lw=0))
            ax.add_patch(plt.Rectangle((x, y), 1, 1, fill=False, ec="black", lw=1))
            ax.text(x + 0.5, y + 0.5, str(v), ha="center", va="center", fontsize=14)
    ax.set_xlim(0, 3)
    ax.set_ylim(0, 3)
    ax.set_aspect("equal")
    ax.set_xticks([0.5, 1.5, 2.5])
    ax.set_xticklabels(["0", "1", "2"])
    ax.set_yticks([2.5, 1.5, 0.5])
    ax.set_yticklabels(["0", "1", "2"])
    ax.set_xlabel("level of B ($x_2$)")
    ax.set_ylabel("level of A ($x_1$)")
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_title(title, fontsize=10)

ax = fig.add_subplot(1, 3, 3, projection="3d")
grid = np.array([(a, b, c) for a in range(3) for b in range(3) for c in range(3)])
frac = grid[grid.sum(axis=1) % 3 == 0]
rest = grid[grid.sum(axis=1) % 3 != 0]
ax.scatter(rest[:, 0], rest[:, 1], rest[:, 2], s=12, color="gray", alpha=0.4, depthshade=False)
ax.scatter(frac[:, 0], frac[:, 1], frac[:, 2], s=60, color="C3", depthshade=False)
ax.set_xticks([0, 1, 2])
ax.set_yticks([0, 1, 2])
ax.set_zticks([0, 1, 2])
ax.set_xlabel("A")
ax.set_ylabel("B")
ax.set_zlabel("C")
ax.set_title(r"$3^{3-1}$ fraction $L_{ABC} = 0$", fontsize=10)
fig.tight_layout()
