"""Geweke diagnostic for AR(1) chains theta_t = rho theta_{t-1} + eps_t, eps_t ~ N(0, 1), theta_0 = 0, 1000 iterations,
for rho = 0, 0.9, 0.99. As in coda::geweke.plot, the first k iterations are discarded for 20 values of k from 0 to
half the chain, and the Z-score compares the mean of the first 10% with the mean of the last 50% of the rest.
Spectral densities at frequency zero are estimated from an autoregressive fit with the order chosen by AIC."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
T = 1000


def ar1(rho):
    x = np.empty(T)
    prev = 0.0
    for t in range(T):
        prev = rho * prev + rng.normal()
        x[t] = prev
    return x


def spectrum0(x):
    # Yule-Walker AR fit (Levinson-Durbin), order by AIC; returns the spectral density at 0 times 2 pi
    n = x.size
    x = x - x.mean()
    acov = np.array([x[: n - k] @ x[k:] / n for k in range(int(10 * np.log10(n)) + 1)])
    best, best_aic = (acov[0], 0.0), np.inf
    phi, v = np.zeros(0), acov[0]
    for p in range(0, acov.size):
        if p > 0:
            k = (acov[p] - phi @ acov[1:p][::-1]) / v
            phi = np.concatenate([phi - k * phi[::-1], [k]])
            v *= 1 - k ** 2
        aic = n * np.log(v) + 2 * p
        if aic < best_aic:
            best_aic, best = aic, (v, phi.sum())
    v, s = best
    return v / (1 - s) ** 2


def geweke_z(x, frac1=0.1, frac2=0.5):
    n = x.size
    a, b = x[: int(frac1 * n)], x[n - int(frac2 * n):]
    return (a.mean() - b.mean()) / np.sqrt(spectrum0(a) / a.size + spectrum0(b) / b.size)


fig, axes = plt.subplots(1, 3, figsize=(12, 3.6))
for ax, rho in zip(axes, (0.0, 0.9, 0.99)):
    x = ar1(rho)
    starts = np.linspace(0, T // 2, 20).astype(int)
    z = [geweke_z(x[s:]) for s in starts]
    ax.plot(starts, z, "x", ms=6)
    for h in (-1.96, 1.96):
        ax.axhline(h, ls="--", color="gray", lw=0.8)
    ax.set_title(f"ρ = {rho:g}")
    ax.set_xlabel("first iteration in segment")
axes[0].set_ylabel("Z-score")
fig.tight_layout()
