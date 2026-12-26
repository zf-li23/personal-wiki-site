"""Draws G ~ DP(alpha, N(0, 1)) by truncated stick-breaking for alpha = 1, 10, 100."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)


def stick_breaking(alpha, K):
    b = rng.beta(1, alpha, size=K)
    return b * np.concatenate([[1.0], np.cumprod(1 - b)[:-1]])


fig, axes = plt.subplots(1, 3, figsize=(13, 3.4), sharey=False)
g = np.linspace(-3.5, 3.5, 300)
for ax, alpha in zip(axes, [1, 10, 100]):
    w = stick_breaking(alpha, 3000)
    atoms = rng.normal(size=w.size)
    keep = w > 1e-4
    ax.vlines(atoms[keep], 0, w[keep], color="C0", lw=1)
    ax2 = ax.twinx()
    ax2.plot(g, np.exp(-g ** 2 / 2) / np.sqrt(2 * np.pi), color="gray", ls="--", lw=1)
    ax2.set_yticks([])
    ax2.set_ylim(0, 0.45)
    ax.set_xlim(-3.5, 3.5)
    ax.set_ylim(0, None)
    ax.set_xlabel("θ")
    ax.set_ylabel("weight π_k")
    ax.set_title(f"G ~ DP(α = {alpha}, H = N(0, 1))")
fig.tight_layout()
