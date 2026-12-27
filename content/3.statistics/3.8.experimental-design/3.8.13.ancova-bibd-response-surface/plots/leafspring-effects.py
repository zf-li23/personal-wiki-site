"""Leaf spring 2^(5-1) experiment: half-normal plots of location and dispersion effects."""

import itertools
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

rows = """- + + - - 7.78 7.78 7.81
+ + + + - 8.15 8.18 7.88
- - + + - 7.50 7.56 7.50
+ - + - - 7.59 7.56 7.75
- + - + - 7.94 8.00 7.88
+ + - - - 7.69 8.09 8.06
- - - - - 7.56 7.62 7.44
+ - - + - 7.56 7.81 7.69
- + + - + 7.50 7.25 7.12
+ + + + + 7.88 7.88 7.44
- - + + + 7.50 7.56 7.50
+ - + - + 7.63 7.75 7.56
- + - + + 7.32 7.44 7.44
+ + - - + 7.56 7.69 7.62
- - - - + 7.18 7.18 7.25
+ - - + + 7.81 7.50 7.59"""
F, Y = [], []
for line in rows.splitlines():
    p = line.split()
    F.append([1 if c == "+" else -1 for c in p[:5]])
    Y.append([float(v) for v in p[5:]])
F, Y = np.array(F), np.array(Y)
ybar = Y.mean(axis=1)
lns2 = np.log(Y.var(axis=1, ddof=1))

# E = BCD, so the 15 effects are those of the full 2^4 in B, C, D, Q;
# BCD is reported under its alias E
base = {"B": 0, "C": 1, "D": 2, "Q": 4}
names, cols = [], []
for r in range(1, 5):
    for comb in itertools.combinations("BCDQ", r):
        nm = "".join(comb)
        names.append("E" if nm == "BCD" else nm)
        cols.append(np.prod(F[:, [base[c] for c in comb]], axis=1))
cols = np.array(cols)


def halfnormal(ax, resp, title, nlab):
    eff = cols @ resp / 8
    a = np.abs(eff)
    order = np.argsort(a)
    m = len(a)
    q = stats.norm.ppf(0.5 + 0.5 * (np.arange(1, m + 1) - 0.5) / m)
    ax.scatter(q, a[order], color="C0")
    for qi, ai, nm in list(zip(q, a[order], np.array(names)[order]))[-nlab:]:
        ax.annotate(nm, (qi, ai), textcoords="offset points", xytext=(-14, 4))
    slope = np.median(a) / 0.6745
    ax.plot([0, q[-1]], [0, slope * q[-1]], color="gray", ls="--")
    ax.set_xlabel("half-normal quantile")
    ax.set_ylabel("absolute effect")
    ax.set_title(title)
    ax.grid(alpha=0.3)


fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
halfnormal(axes[0], ybar, "Location effects (mean free height)", 6)
halfnormal(axes[1], lns2, "Dispersion effects (log sample variance)", 3)
fig.tight_layout()
