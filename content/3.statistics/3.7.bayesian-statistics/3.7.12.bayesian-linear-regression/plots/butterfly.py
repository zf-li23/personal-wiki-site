"""Women's Olympic 100 m butterfly winning times 1964-2016 against year - 1964, with the
non-informative prior p(beta, sigma^2) proportional to 1/sigma^2: posterior mean line,
95% credible band for the mean time and 95% posterior predictive band, both by simulation."""

import numpy as np
import matplotlib.pyplot as plt

year = np.arange(0, 53, 4).astype(float)
time = np.array([64.70, 65.50, 63.34, 60.13, 60.42, 59.26, 59.00,
                 58.62, 59.13, 56.61, 57.72, 56.73, 55.98, 55.48])
X = np.column_stack([np.ones_like(year), year])
n, k = X.shape
V = np.linalg.inv(X.T @ X)
bhat = V @ X.T @ time
s2 = np.sum((time - X @ bhat) ** 2) / (n - k)

# Simulation from the joint posterior: sigma^2 | y, then beta | sigma^2, y, then y_tilde
rng = np.random.default_rng(0)
S = 4000
sig2 = (n - k) * s2 / rng.chisquare(n - k, S)
L = np.linalg.cholesky(V)
beta = bhat + np.sqrt(sig2)[:, None] * (rng.standard_normal((S, k)) @ L.T)

grid = np.linspace(-2, 58, 121)
Xg = np.column_stack([np.ones_like(grid), grid])
mu = beta @ Xg.T                                        # S x grid: mean time
ytil = mu + np.sqrt(sig2)[:, None] * rng.standard_normal(mu.shape)
mu_lo, mu_hi = np.percentile(mu, [2.5, 97.5], axis=0)
y_lo, y_hi = np.percentile(ytil, [2.5, 97.5], axis=0)

fig, ax = plt.subplots(figsize=(7.5, 4.2))
ax.fill_between(grid, y_lo, y_hi, color="C0", alpha=0.15, label="95% predictive interval")
ax.fill_between(grid, mu_lo, mu_hi, color="C0", alpha=0.35, label="95% credible interval for the mean")
ax.plot(grid, Xg @ bhat, color="C0", lw=1.8, label="posterior mean of the line")
ax.plot(year, time, "o", color="C1", ms=5, label="winning time 1964-2016")
ax.plot([56], [55.59], "o", mfc="none", mec="C3", ms=7, mew=1.5, label="2020 (not used in the fit)")
ax.set_xlabel("year - 1964")
ax.set_ylabel("winning time / s")
ax.set_title("Women's 100 m butterfly: default Bayesian regression")
ax.legend(fontsize=8, loc="upper right")
fig.tight_layout()
