"""DDPM on a two-dimensional mixture of eight Gaussians (linear beta schedule,
T = 1000). Top row: the forward process q(x_t | x_0) gradually turns data into
standard normal noise. Bottom row: ancestral sampling of the reverse process
from pure noise, using the exact noise predictor of the noised mixture
eps*(x, t) = -sqrt(1 - abar_t) * grad log q_t(x) in place of a trained network."""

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


def sample_data(n):
    k = rng.integers(K, size=n)
    return mu[k] + s * rng.standard_normal((n, 2))


def eps_star(x, t):
    """Exact E[eps | x_t = x] for the noised mixture at step t (0-based)."""
    a = abar[t]
    m = np.sqrt(a) * mu                      # component means of q_t
    var = a * s**2 + (1 - a)                 # common isotropic variance
    d2 = ((x[:, None, :] - m[None]) ** 2).sum(-1)
    logw = -d2 / (2 * var)
    r = np.exp(logw - logw.max(1, keepdims=True))
    r /= r.sum(1, keepdims=True)
    score = (r[:, :, None] * (m[None] - x[:, None, :])).sum(1) / var
    return -np.sqrt(1 - a) * score


n = 3000
x0 = sample_data(n)
show = [0, 100, 250, 500, 999]
fig, axes = plt.subplots(2, 5, figsize=(13, 5.6))
for j, t in enumerate(show):
    eps = rng.standard_normal((n, 2))
    xt = x0 if t == 0 else np.sqrt(abar[t]) * x0 + np.sqrt(1 - abar[t]) * eps
    axes[0, j].scatter(xt[:, 0], xt[:, 1], s=1.5, color="C0", alpha=0.5)
    axes[0, j].set_title("data $x_0$" if t == 0 else f"forward, t = {t + 1}", fontsize=10)

x = rng.standard_normal((n, 2))
snapshots = {}
for t in range(T - 1, -1, -1):
    if t + 1 in (1000, 500, 250, 100):
        snapshots[t + 1] = x.copy()
    mean = (x - betas[t] / np.sqrt(1 - abar[t]) * eps_star(x, t)) / np.sqrt(alphas[t])
    x = mean + (np.sqrt(betas[t]) * rng.standard_normal((n, 2)) if t > 0 else 0)
snapshots[0] = x
for j, t in enumerate([1000, 500, 250, 100, 0]):
    xs = snapshots[t]
    axes[1, j].scatter(xs[:, 0], xs[:, 1], s=1.5, color="C3", alpha=0.5)
    axes[1, j].set_title("generated sample" if t == 0 else f"reverse, t = {t}", fontsize=10)
for ax in axes.flat:
    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(-3.5, 3.5)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
fig.tight_layout()
