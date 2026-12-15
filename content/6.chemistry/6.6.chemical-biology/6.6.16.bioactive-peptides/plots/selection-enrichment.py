"""Expected enrichment during rounds of in vitro selection. A pool of 10^6 sequences has dissociation constants
to the target that are log-normally distributed around 1 uM (sigma of ln K_d = 1.5), plus one sequence with
K_d = 1 nM that is present at the frequency 10^-6. In each round a sequence is retained with probability
p_i = T / (T + K_i) + b, where T = 10 nM is the free target concentration and b is the background retention
of non-binders (sticking to the support); retained sequences are amplified without bias. Expected
frequencies are propagated deterministically (no sampling noise, which matters for rare sequences in small
pools)."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
N = 1_000_000
K = np.exp(rng.normal(np.log(1e-6), 1.5, N))
K[0] = 1e-9
T = 10e-9
rounds = np.arange(0, 9)

fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.6))
for b, col in [(5e-2, "#dc2626"), (1e-2, "#d97706"), (1e-3, "#16a34a")]:
    f = np.full(N, 1.0 / N)
    win, med = [f[0]], [np.sum(f * -np.log10(K))]
    for _ in rounds[1:]:
        f = f * (T / (T + K) + b)
        f /= f.sum()
        win.append(f[0])
        med.append(np.sum(f * -np.log10(K)))
    axes[0].semilogy(rounds, win, "o-", color=col, ms=4, label=f"background $b = {b:g}$")
    axes[1].plot(rounds, med, "o-", color=col, ms=4)
axes[0].axhline(0.5, color="0.6", lw=0.7, ls=":")
axes[0].set_ylim(5e-7, 2)
axes[0].text(0.1, 0.6, "winner is 50 % of the pool", fontsize=8, color="0.35")
axes[0].set_xlabel("Selection round")
axes[0].set_ylabel("Frequency of the 1 nM sequence")
axes[0].legend(fontsize=8, loc="lower right")
axes[1].set_xlabel("Selection round")
axes[1].set_ylabel("Mean $\\mathrm{p}K_\\mathrm{d}$ of the pool")
fig.tight_layout()
