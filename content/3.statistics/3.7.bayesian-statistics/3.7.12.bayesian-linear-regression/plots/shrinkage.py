"""Shrinkage priors and shrinkage rules. Left and middle: densities of the normal and Laplace
priors with variance 1, the standard Cauchy and the horseshoe prior with tau = 1, near zero and
in the tails (log-log scale). Right: estimate of beta from one observation y ~ N(beta, 1) under least
squares, ridge (lambda = 1) and lasso (lambda = 2) penalties."""

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

def horseshoe_density(beta, tau=1.0):
    # p(beta) = int N(beta | 0, lam^2 tau^2) * 2 / (pi (1 + lam^2)) dlam, on a log grid of lam
    u = np.linspace(-12, 12, 6001)
    lam = np.exp(u)
    w = 2 / (np.pi * (1 + lam ** 2)) * lam          # density of log(lam)
    sd = lam * tau
    dens = stats.norm.pdf(np.asarray(beta)[:, None], scale=sd[None, :]) * w[None, :]
    return np.trapezoid(dens, u, axis=1)

b1 = np.linspace(-3, 3, 601)
b1 = b1[np.abs(b1) > 1e-3]
b2 = np.exp(np.linspace(0, np.log(100), 300))
priors = [
    ("normal", lambda b: stats.norm.pdf(b), "-"),
    ("Laplace", lambda b: stats.laplace.pdf(b, scale=1 / np.sqrt(2)), "--"),
    ("Cauchy", lambda b: stats.cauchy.pdf(b), ":"),
    ("horseshoe", lambda b: horseshoe_density(b), "-."),
]

fig, axes = plt.subplots(1, 3, figsize=(13, 3.8))
for name, f, ls in priors:
    axes[0].plot(b1, f(b1), ls, lw=1.6, label=name)
    axes[1].loglog(b2, f(b2), ls, lw=1.6, label=name)
axes[0].set_ylim(0, 1.0)
axes[0].set_xlabel("β")
axes[0].set_ylabel("prior density")
axes[0].set_title("Near zero")
axes[0].legend(fontsize=8)
axes[1].set_xlabel("β")
axes[1].set_ylim(1e-7, 1)
axes[1].set_title("Tails (log-log scale)")

y = np.linspace(-4, 4, 401)
lam_r, lam_l = 1.0, 2.0
axes[2].plot(y, y, color="gray", lw=1, label="least squares")
axes[2].plot(y, y / (1 + lam_r), lw=1.6, label="ridge, λ = 1")
axes[2].plot(y, np.sign(y) * np.maximum(np.abs(y) - lam_l / 2, 0), "--", lw=1.6, label="lasso, λ = 2")
axes[2].set_xlabel("observation y")
axes[2].set_ylabel("estimate of β")
axes[2].set_title("Shrinkage of one observation")
axes[2].legend(fontsize=8)
fig.tight_layout()
