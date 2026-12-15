"""Classifier-free guidance on the eight-Gaussian mixture. The condition c
selects the three components on the right. With the exact noise predictors of
the unconditional and the conditional noised densities, samples are drawn
with eps = eps_u + w (eps_c - eps_u): w = 0 ignores the condition, w = 1
samples the conditional distribution, and w > 1 pushes samples toward regions
where p(c | x) is large, away from the other components, at the cost of
diversity."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
T = 1000
betas = np.linspace(1e-4, 0.02, T)
alphas = 1 - betas
abar = np.cumprod(alphas)
K, s = 8, 0.12
angles = 2 * np.pi * np.arange(K) / K
mu = 1.6 * np.column_stack([np.cos(angles), np.sin(angles)])
cond = np.array([7, 0, 1])                   # the three components with x > 0


def eps_star(x, t, comps):
    a = abar[t]
    m = np.sqrt(a) * mu[comps]
    var = a * s**2 + (1 - a)
    d2 = ((x[:, None, :] - m[None]) ** 2).sum(-1)
    logw = -d2 / (2 * var)
    r = np.exp(logw - logw.max(1, keepdims=True))
    r /= r.sum(1, keepdims=True)
    score = (r[:, :, None] * (m[None] - x[:, None, :])).sum(1) / var
    return -np.sqrt(1 - a) * score


def sample(w, n=2000):
    x = rng.standard_normal((n, 2))
    for t in range(T - 1, -1, -1):
        eu = eps_star(x, t, np.arange(K))
        ec = eps_star(x, t, cond)
        e = eu + w * (ec - eu)
        mean = (x - betas[t] / np.sqrt(1 - abar[t]) * e) / np.sqrt(alphas[t])
        x = mean + (np.sqrt(betas[t]) * rng.standard_normal((n, 2)) if t > 0 else 0)
    return x


fig, axes = plt.subplots(1, 4, figsize=(13, 3.6))
for ax, w in zip(axes, [0, 1, 3, 8]):
    xs = sample(w)
    ax.scatter(mu[:, 0], mu[:, 1], s=60, facecolors="none", edgecolors="C7", lw=1)
    ax.scatter(mu[cond, 0], mu[cond, 1], s=60, facecolors="none", edgecolors="C2", lw=1.5)
    ax.scatter(xs[:, 0], xs[:, 1], s=1.5, color="C3", alpha=0.5)
    label = {0: "w = 0 (unconditional)", 1: "w = 1 (conditional)"}.get(w, f"w = {w} (guided)")
    ax.set_title(label, fontsize=10)
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
fig.tight_layout()
