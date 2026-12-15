"""Distribution of the drug-to-antibody ratio (DAR) for three conjugation strategies, from simple
statistical models with assumed parameters. (a) Random lysine acylation: each of n = 40 accessible lysines
reacts independently with probability p chosen to give a mean DAR of 3.5 (binomial). (b) Partial reduction of
the four interchain disulfide bonds, each reduced independently with probability 0.5 and all liberated
thiols conjugated, so that only even DAR values occur (binomial in the number of reduced bonds, DAR = 2k).
(c) Two engineered cysteines, each conjugated with probability 0.95. The potency and clearance of species
with different DAR differ, so a broad distribution is a mixture of different drugs."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binom

fig, axes = plt.subplots(1, 3, figsize=(9.4, 3.2), sharey=True)
dar = np.arange(0, 12)

# (a) random lysine acylation
n, mean = 40, 3.5
pk = binom.pmf(dar, n, mean / n)
axes[0].bar(dar, pk, width=0.8, color="C0")
axes[0].set_title("(a) Lysine, random", fontsize=10)

# (b) interchain cysteines
pc = np.zeros(12)
for k in range(5):
    pc[2 * k] = binom.pmf(k, 4, 0.5)
axes[1].bar(dar, pc, width=0.8, color="C1")
axes[1].set_title("(b) Interchain Cys", fontsize=10)

# (c) engineered cysteines
ps = np.zeros(12)
ps[:3] = binom.pmf([0, 1, 2], 2, 0.95)
axes[2].bar(dar, ps, width=0.8, color="C2")
axes[2].set_title("(c) Engineered Cys", fontsize=10)

for ax, p in zip(axes, (pk, pc, ps)):
    ax.set_xlabel("DAR")
    ax.set_xticks(dar)
    mean_dar = float((dar * p).sum())
    ax.text(0.97, 0.95, f"mean {mean_dar:.1f}\nSD {np.sqrt(((dar - mean_dar) ** 2 * p).sum()):.1f}",
            transform=ax.transAxes, ha="right", va="top", fontsize=9)
axes[0].set_ylabel("Fraction of molecules")
fig.tight_layout()
