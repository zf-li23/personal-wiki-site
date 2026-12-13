"""Four situations met when assessing convergence.
(a), (b): random walk Metropolis for a standard bivariate normal target, four chains from (+-3, +-3),
after 1000 and after 50 iterations.
(c): random walk Metropolis with small steps for an equal mixture of N(-2, 0.4^2) and N(1.2, 0.4^2):
each chain is stationary within its mode, but the chains do not mix.
(d): random walk Metropolis with tiny steps for N(0, 1), both chains started in the left tail:
the chains overlap but drift together, which only split-R-hat detects.
The titles give R-hat without splitting and split-R-hat (Gelman et al., 2013)."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)


def rw(logp, start, step, T):
    x = np.array(start, dtype=float)
    lp = logp(x)
    out = np.empty((T + 1, x.size))
    out[0] = x
    for t in range(1, T + 1):
        cand = x + step * rng.normal(size=x.size)
        lc = logp(cand)
        if np.log(rng.uniform()) < lc - lp:
            x, lp = cand, lc
        out[t] = x
    return out


def rhat(chains, split):
    c = np.asarray(chains)
    if split:
        h = c.shape[1] // 2
        c = np.vstack([c[:, :h], c[:, h:2 * h]])
    n = c.shape[1]
    B = n * c.mean(axis=1).var(ddof=1)
    W = c.var(axis=1, ddof=1).mean()
    return np.sqrt(((n - 1) / n * W + B / n) / W)


def norm2(x):
    return -0.5 * np.sum(x ** 2)


def mix(x):
    return np.logaddexp(-0.5 * ((x[0] + 2) / 0.4) ** 2, -0.5 * ((x[0] - 1.2) / 0.4) ** 2)


def norm1(x):
    return -0.5 * x[0] ** 2


corners = [(-3, 3), (3, 3), (-3, -3), (3, -3)]
paths = [rw(norm2, c, 0.5, 1000) for c in corners]
two_modes = [rw(mix, [s], 0.3, 1000)[1:, 0] for s in (1.2, -2.0)]
rng = np.random.default_rng(1)
drift = [rw(norm1, [s], 0.08, 1000)[1:, 0] for s in (-3.0, -2.6)]

fig, axes = plt.subplots(1, 4, figsize=(13, 3.6))
for ax, T, title in ((axes[0], 1000, "(a) 1000 iterations: mixed"), (axes[1], 50, "(b) 50 iterations: not yet mixed")):
    for p, c in zip(paths, corners):
        ax.plot(p[:T + 1, 0], p[:T + 1, 1], lw=0.5)
        ax.plot(*c, "ks", ms=4)
    ax.set_xlim(-4.5, 4.5)
    ax.set_ylim(-4.5, 4.5)
    ax.set_aspect("equal")
    ax.set_title(title, fontsize=10)
    ax.set_xlabel("θ₁")
axes[0].set_ylabel("θ₂")

for ax, ch, title in ((axes[2], two_modes, "(c) stationary, not mixed"), (axes[3], drift, "(d) overlapping, not stationary")):
    for k, x in enumerate(ch):
        ax.plot(np.arange(1, x.size + 1), x, lw=0.6, ls="-" if k == 0 else "--")
    ax.set_title(f"{title}\nR-hat {rhat(ch, False):.2f}, split-R-hat {rhat(ch, True):.2f}", fontsize=10)
    ax.set_xlabel("iteration")
axes[2].set_ylabel("θ")
fig.tight_layout()
