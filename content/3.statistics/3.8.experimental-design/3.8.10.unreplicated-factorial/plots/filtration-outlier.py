"""Filtration rate 2^4 experiment: normal plots of effects without and with an outlier at cd."""

import itertools
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

y = np.array([45, 71, 48, 65, 68, 60, 80, 65, 43, 100, 45, 104, 75, 86, 70, 96], float)
k = 4
X = np.array([[1 if (i >> j) & 1 else -1 for j in range(k)] for i in range(2 ** k)])
combs = [c for r in range(1, k + 1) for c in itertools.combinations(range(k), r)]


def effects(v):
    return np.array([X[:, c].prod(axis=1) @ v / 2 ** (k - 1) for c in combs])


y2 = y.copy()
y2[12] = 375  # run cd recorded as 375 instead of 75

fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
q = stats.norm.ppf((np.arange(1, 16) - 0.5) / 15)
for ax, v, title in [(axes[0], y, "Original data"), (axes[1], y2, "cd changed from 75 to 375")]:
    e = np.sort(effects(v))
    ax.scatter(q, e, color="C0")
    ax.axhline(0, color="gray", lw=0.8)
    ax.set_xlabel("normal quantile")
    ax.set_ylabel("effect estimate")
    ax.set_title(title)
    ax.grid(alpha=0.3)
for s in (37.5, -37.5):
    axes[1].axhline(s, ls="--", color="C3", lw=0.8)
fig.tight_layout()
