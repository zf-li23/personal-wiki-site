"""Three-factor designs for a quadratic model: 3^3 factorial, Box-Behnken and central composite."""

import itertools
import numpy as np
import matplotlib.pyplot as plt


def cube(ax):
    for a, b in itertools.combinations(list(itertools.product([-1, 1], repeat=3)), 2):
        if sum(x != y for x, y in zip(a, b)) == 1:
            ax.plot(*zip(a, b), color="gray", lw=0.8)


def style(ax, title):
    ax.set_title(title)
    ax.set_xticks([-1, 0, 1])
    ax.set_yticks([-1, 0, 1])
    ax.set_zticks([-1, 0, 1])
    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.set_zlabel("x3")
    ax.view_init(elev=20, azim=-60)


fig = plt.figure(figsize=(11, 3.9))
full = np.array(list(itertools.product([-1, 0, 1], repeat=3)))
ax = fig.add_subplot(1, 3, 1, projection="3d")
cube(ax)
ax.scatter(*full.T, color="C0", s=25)
style(ax, "3^3 factorial (27 runs)")

edges = []
for i, j in itertools.combinations(range(3), 2):
    for a, b in itertools.product([-1, 1], repeat=2):
        p = [0, 0, 0]
        p[i], p[j] = a, b
        edges.append(p)
edges = np.array(edges)
ax = fig.add_subplot(1, 3, 2, projection="3d")
cube(ax)
ax.scatter(*edges.T, color="C1", s=30)
ax.scatter(0, 0, 0, color="C2", s=50)
style(ax, "Box-Behnken (12 + 3 center = 15)")

alpha = 8 ** 0.25
corners = np.array(list(itertools.product([-1, 1], repeat=3)))
axial = np.vstack([s * alpha * np.eye(3)[i] for i in range(3) for s in (-1, 1)])
ax = fig.add_subplot(1, 3, 3, projection="3d")
cube(ax)
ax.scatter(*corners.T, color="C0", s=30, label="factorial")
ax.scatter(*axial.T, color="C3", marker="*", s=90, label="axial")
ax.scatter(0, 0, 0, color="C2", s=50, label="center")
for i in range(3):
    seg = np.zeros((2, 3))
    seg[:, i] = [-alpha, alpha]
    ax.plot(*seg.T, color="C3", lw=0.8, ls=":")
style(ax, "Central composite (8 + 6 + 3 = 17)")
ax.legend(loc="upper left", fontsize=8)
fig.tight_layout()
