"""Plasma etch 2^3 experiment: normal plot of dispersion effects from log sample variances."""

import itertools
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

y = np.array([[550, 604], [669, 650], [633, 601], [642, 635],
              [1037, 1052], [749, 868], [1075, 1063], [729, 860]], float)
lns2 = np.log(y.var(axis=1, ddof=1))
X = np.array([[1 if (i >> j) & 1 else -1 for j in range(3)] for i in range(8)])
names, disp = [], []
for r in (1, 2, 3):
    for comb in itertools.combinations(range(3), r):
        names.append("".join("ABC"[j] for j in comb))
        disp.append(X[:, comb].prod(axis=1) @ lns2 / 4)
disp = np.array(disp)
order = np.argsort(disp)
q = stats.norm.ppf((np.arange(1, 8) - 0.5) / 7)

fig, ax = plt.subplots(figsize=(6.5, 4.4))
ax.scatter(q, disp[order], color="C0")
for qi, d, n in zip(q, disp[order], np.array(names)[order]):
    ax.annotate(n, (qi, d), textcoords="offset points", xytext=(5, 2))
ax.set_xlabel("normal quantile")
ax.set_ylabel("dispersion effect (log variance)")
ax.set_title("Dispersion effects, plasma etch experiment")
ax.grid(alpha=0.3)
fig.tight_layout()
