"""Number of occupied tables K_n in the Chinese restaurant process against its expectation
sum_i alpha / (alpha + i - 1), for alpha = 1, 5, 20."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)


def crp_counts(alpha, n):
    counts = []
    K = np.empty(n, dtype=int)
    for i in range(n):
        p = np.array(counts + [alpha], dtype=float)
        k = rng.choice(len(p), p=p / p.sum())
        if k == len(counts):
            counts.append(1)
        else:
            counts[k] += 1
        K[i] = len(counts)
    return K


fig, ax = plt.subplots(figsize=(6.5, 3.8))
n = 1000
ns = np.arange(1, n + 1)
for j, alpha in enumerate([1, 5, 20]):
    for rep in range(5):
        ax.plot(ns, crp_counts(alpha, n), color=f"C{j}", lw=0.6, alpha=0.6)
    ax.plot(ns, np.cumsum(alpha / (alpha + ns - 1)), color=f"C{j}", lw=2, ls="--",
            label=f"α = {alpha}: expectation")
ax.set_xscale("log")
ax.set_xlabel("number of customers n")
ax.set_ylabel("number of tables K_n")
ax.set_title("Chinese restaurant process: K_n grows like α log(1 + n/α)")
ax.legend()
fig.tight_layout()
