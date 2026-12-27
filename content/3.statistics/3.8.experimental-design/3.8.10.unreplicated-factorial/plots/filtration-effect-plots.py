"""Filtration rate 2^4 experiment: normal and half-normal plots of the effects with Lenth's margins."""

import itertools
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

y = np.array([45, 71, 48, 65, 68, 60, 80, 65, 43, 100, 45, 104, 75, 86, 70, 96], float)
k = 4
X = np.array([[1 if (i >> j) & 1 else -1 for j in range(k)] for i in range(2 ** k)])
names, eff = [], []
for r in range(1, k + 1):
    for comb in itertools.combinations(range(k), r):
        c = X[:, comb].prod(axis=1)
        names.append("".join("ABCD"[j] for j in comb))
        eff.append(c @ y / 2 ** (k - 1))
eff = np.array(eff)
m = len(eff)

# Lenth's pseudo standard error and margins
a = np.abs(eff)
s0 = 1.5 * np.median(a)
pse = 1.5 * np.median(a[a < 2.5 * s0])
d = m / 3
me = stats.t.ppf(0.975, d) * pse
sme = stats.t.ppf(1 - (1 - 0.95 ** (1 / m)) / 2, d) * pse

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.6))

order = np.argsort(eff)
q = stats.norm.ppf((np.arange(1, m + 1) - 0.5) / m)
ax1.scatter(q, eff[order], color="C0")
for qi, e, n in zip(q, eff[order], np.array(names)[order]):
    ax1.annotate(n, (qi, e), textcoords="offset points", xytext=(4, 2), fontsize=8)
tau = np.median(a) / 0.6745
xx = np.array([-2, 2])
ax1.plot(xx, tau * xx, color="C3", lw=1)
ax1.set_xlabel("normal quantile")
ax1.set_ylabel("effect estimate")
ax1.set_title("Normal probability plot of effects")
ax1.grid(alpha=0.3)

order = np.argsort(a)
qh = stats.norm.ppf(0.5 + 0.5 * (np.arange(1, m + 1) - 0.5) / m)
ax2.scatter(qh, a[order], color="C0")
for qi, e, n in zip(qh, a[order], np.array(names)[order]):
    ax2.annotate(n, (qi, e), textcoords="offset points", xytext=(4, 2), fontsize=8)
xx = np.array([0, 2.3])
ax2.plot(xx, tau * xx, color="C3", lw=1, label="slope median|effect| / 0.6745")
ax2.axhline(me, ls="--", color="C2", lw=1, label=f"ME = {me:.2f}")
ax2.axhline(sme, ls="--", color="C1", lw=1, label=f"SME = {sme:.2f}")
ax2.set_xlabel("half-normal quantile")
ax2.set_ylabel("|effect|")
ax2.set_title("Half-normal plot of |effects|")
ax2.legend(fontsize=8, loc="upper left")
ax2.grid(alpha=0.3)
fig.tight_layout()
