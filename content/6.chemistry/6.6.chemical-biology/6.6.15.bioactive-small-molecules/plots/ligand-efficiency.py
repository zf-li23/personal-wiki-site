"""Ligand efficiency, LE = 1.37 pK_d / N_heavy (kcal/mol per heavy atom, 298 K), as a map of affinity against
size. The dashed lines are LE = 0.3 and 0.4. An illustrative fragment-to-lead path (values chosen to be typical, not
taken from a particular project) is drawn: a fragment of 12 heavy atoms with K_d = 1 mM, grown to 22 heavy atoms
at 1 uM, optimized to 30 heavy atoms at 3 nM; a path that keeps LE near 0.4 is efficient, and one that adds
atoms without adding affinity is not."""

import numpy as np
import matplotlib.pyplot as plt

n = np.linspace(8, 45, 100)
fig, ax = plt.subplots(figsize=(6.2, 4.2))
for le, ls in [(0.3, "--"), (0.4, "-")]:
    ax.plot(n, le * n / 1.37, color="0.45", ls=ls, lw=1.2)
    x = 36 if le == 0.4 else 44.5
    ax.text(x, le * x / 1.37 + 0.15, f"LE = {le}", ha="right", fontsize=8, color="0.35")
good = [(12, 3.0), (22, 6.0), (30, 8.5)]
bad = [(12, 3.0), (26, 4.8), (38, 6.2)]
ax.plot(*zip(*good), "o-", color="#16a34a", lw=2, ms=6, label="efficient growth (LE 0.34 to 0.39)")
ax.plot(*zip(*bad), "s--", color="#dc2626", lw=1.8, ms=6, label="atoms added without affinity (LE falls)")
ax.annotate("fragment\n$K_\\mathrm{d} = 1$ mM", (12, 3.0), xytext=(8.5, 4.8), fontsize=8, arrowprops=dict(arrowstyle="-", color="0.5"))
ax.annotate("lead\n$K_\\mathrm{d} = 3$ nM", (30, 8.5), xytext=(30.5, 9.2), fontsize=8)
ax.set_xlabel("Heavy atoms")
ax.set_ylabel("$\\mathrm{p}K_\\mathrm{d}$")
ax.set_xlim(8, 46)
ax.set_ylim(2, 11)
ax.legend(fontsize=8, loc="lower right")
fig.tight_layout()
