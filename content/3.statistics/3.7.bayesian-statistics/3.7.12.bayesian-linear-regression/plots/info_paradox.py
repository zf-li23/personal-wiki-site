"""Bayes factor of a regression model M against the null model under Zellner's g-prior, as the
fit improves (R^2 -> 1), for n = 16 observations and k = 6 predictors: fixed g = n and g = 1000
(the information paradox), the empirical Bayes choice of g, and the Zellner-Siow prior
g ~ Inv-Gamma(1/2, n/2)."""

import numpy as np
import matplotlib.pyplot as plt
from scipy import special

n, k = 16, 6


def log_bf(R2, g):
    return (n - 1 - k) / 2 * np.log1p(g) - (n - 1) / 2 * np.log1p(g * (1 - R2))


def log_bf_eb(R2):
    F = (R2 / k) / ((1 - R2) / (n - 1 - k))
    return log_bf(R2, np.maximum(F - 1, 0))


u = np.linspace(-15, 40, 20001)                     # log g
g = np.exp(u)
log_prior = 0.5 * np.log(n / 2) - special.gammaln(0.5) - 1.5 * u - n / (2 * g) + u   # density of log g


def log_bf_zs(R2):
    vals = log_bf(R2, g) + log_prior
    m = vals.max()
    return m + np.log(np.trapezoid(np.exp(vals - m), u))


x = np.linspace(0.05, 6, 300)                       # x = -log10(1 - R^2)
R2 = 1 - 10 ** (-x)
fig, ax = plt.subplots(figsize=(7.5, 4.2))
ax.plot(x, log_bf(R2, n) / np.log(10), lw=1.6, label="fixed g = n")
ax.plot(x, log_bf(R2, 1000) / np.log(10), lw=1.6, label="fixed g = 1000")
ax.plot(x, log_bf_eb(R2) / np.log(10), "--", lw=1.6, label="empirical Bayes g")
ax.plot(x, [log_bf_zs(r) / np.log(10) for r in R2], "-.", lw=1.6, label="Zellner-Siow prior on g")
for gg in (n, 1000):
    ax.axhline((n - 1 - k) / 2 * np.log10(1 + gg), color="gray", lw=0.8, ls=":")
ax.set_xlabel("-log10(1 - R²)")
ax.set_ylabel("log10 BF(M : null)")
ax.set_title("Information paradox (n = 16, k = 6)")
ax.legend(fontsize=8)
fig.tight_layout()
