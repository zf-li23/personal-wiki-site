"""Random walk Metropolis (proposal sd 1) for the equal mixture of N(-4, 1) and N(4, 1), four chains of 2000 iterations.
Left: all chains started near the left mode. Right: starting values dispersed over both modes.
The titles give split-R-hat and the estimated mean from the second halves (true mean 0)."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
T = 2000


def logp(x):
    return np.logaddexp(-0.5 * (x + 4) ** 2, -0.5 * (x - 4) ** 2)


def rw(x):
    out = np.empty(T)
    lp = logp(x)
    for t in range(T):
        cand = x + rng.normal()
        lc = logp(cand)
        if np.log(rng.uniform()) < lc - lp:
            x, lp = cand, lc
        out[t] = x
    return out


def split_rhat(chains):
    h = chains.shape[1] // 2
    c = np.vstack([chains[:, :h], chains[:, h:2 * h]])
    n = c.shape[1]
    B = n * c.mean(axis=1).var(ddof=1)
    W = c.var(axis=1, ddof=1).mean()
    return np.sqrt(((n - 1) / n * W + B / n) / W)


fig, axes = plt.subplots(1, 2, figsize=(11, 3.6), sharey=True)
for ax, starts, title in ((axes[0], (-5.0, -4.5, -3.5, -3.0), "Starts near one mode"),
                          (axes[1], (-8.0, -3.0, 3.0, 8.0), "Dispersed starts")):
    chains = np.array([rw(s) for s in starts])
    kept = chains[:, T // 2:]
    for k in range(len(starts)):
        ax.plot(np.arange(1, T + 1), chains[k], lw=0.4)
    ax.axvline(T // 2, color="gray", ls=":")
    ax.set_title(f"{title}: split-R-hat {split_rhat(kept):.2f}, mean {kept.mean():.2f}", fontsize=10)
    ax.set_xlabel("iteration")
axes[0].set_ylabel("θ")
fig.tight_layout()
