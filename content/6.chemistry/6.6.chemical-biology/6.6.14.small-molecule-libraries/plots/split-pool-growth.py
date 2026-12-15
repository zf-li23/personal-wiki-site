"""Split-and-pool synthesis: library size n^k after k coupling steps with n building blocks per step
(left), and the number of coupling reactions that must be run, n*k for split-and-pool versus k*n^k for
making every compound separately (right)."""

import numpy as np
import matplotlib.pyplot as plt

k = np.arange(1, 9)
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.6))
cols = {5: "#2563eb", 10: "#16a34a", 20: "#dc2626"}
for n, c in cols.items():
    axes[0].semilogy(k, float(n) ** k, "o-", color=c, ms=4, label=f"$n = {n}$")
    axes[1].semilogy(k, n * k, "o-", color=c, ms=4)
    axes[1].semilogy(k, k * float(n) ** k, "o--", color=c, ms=4, alpha=0.6)
axes[0].axhline(1e6, color="0.6", lw=0.7, ls=":")
axes[0].text(1.1, 1.5e6, "$10^6$ compounds", fontsize=8)
axes[0].set_xlabel("Coupling steps $k$")
axes[0].set_ylabel("Compounds in the library, $n^k$")
axes[0].legend(fontsize=8)
axes[1].set_xlabel("Coupling steps $k$")
axes[1].set_ylabel("Coupling reactions to run")
axes[1].text(1.2, 3e5, "solid: split-and-pool, $nk$\ndashed: one at a time, $kn^k$", fontsize=8)
fig.tight_layout()
