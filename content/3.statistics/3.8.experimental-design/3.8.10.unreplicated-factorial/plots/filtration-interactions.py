"""Filtration rate 2^4 experiment: AC and AD interaction plots."""

import numpy as np
import matplotlib.pyplot as plt

y = np.array([45, 71, 48, 65, 68, 60, 80, 65, 43, 100, 45, 104, 75, 86, 70, 96], float)
X = np.array([[1 if (i >> j) & 1 else -1 for j in range(4)] for i in range(16)])
A = X[:, 0]

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
for ax, col, name in [(axes[0], 2, "C (formaldehyde)"), (axes[1], 3, "D (stirring rate)")]:
    F = X[:, col]
    for lev, ls, mk in [(-1, "--", "o"), (1, "-", "s")]:
        means = [y[(A == a) & (F == lev)].mean() for a in (-1, 1)]
        ax.plot([-1, 1], means, ls=ls, marker=mk, lw=1.8,
                label=f"{name.split()[0]} {'low' if lev < 0 else 'high'}")
    ax.set_xticks([-1, 1])
    ax.set_xticklabels(["low", "high"])
    ax.set_xlabel("A (temperature)")
    ax.set_title(f"A x {name}")
    ax.legend()
    ax.grid(alpha=0.3)
axes[0].set_ylabel("mean filtration rate (gal/h)")
fig.tight_layout()
