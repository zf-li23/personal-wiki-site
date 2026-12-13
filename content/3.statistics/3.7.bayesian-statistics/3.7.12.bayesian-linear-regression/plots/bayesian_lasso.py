"""Bayesian lasso (Park and Casella's Gibbs sampler) for the Longley data with standardized
predictors and centered response: posterior medians of the six coefficients against lambda,
with the least squares estimates at the left."""

import numpy as np
import matplotlib.pyplot as plt

data = np.array([
    [83.0, 234.289, 235.6, 159.0, 107.608, 1947, 60.323],
    [88.5, 259.426, 232.5, 145.6, 108.632, 1948, 61.122],
    [88.2, 258.054, 368.2, 161.6, 109.773, 1949, 60.171],
    [89.5, 284.599, 335.1, 165.0, 110.929, 1950, 61.187],
    [96.2, 328.975, 209.9, 309.9, 112.075, 1951, 63.221],
    [98.1, 346.999, 193.2, 359.4, 113.270, 1952, 63.639],
    [99.0, 365.385, 187.0, 354.7, 115.094, 1953, 64.989],
    [100.0, 363.112, 357.8, 335.0, 116.219, 1954, 63.761],
    [101.2, 397.469, 290.4, 304.8, 117.388, 1955, 66.019],
    [104.6, 419.180, 282.2, 285.7, 118.734, 1956, 67.857],
    [108.4, 442.769, 293.6, 279.8, 120.445, 1957, 68.169],
    [110.8, 444.546, 468.1, 263.7, 121.950, 1958, 66.513],
    [112.6, 482.704, 381.3, 255.2, 123.366, 1959, 68.655],
    [114.2, 502.601, 393.1, 251.4, 125.368, 1960, 69.564],
    [115.7, 518.173, 480.6, 257.2, 127.852, 1961, 69.331],
    [116.9, 554.894, 400.7, 282.7, 130.081, 1962, 70.551],
])
names = ["GNP", "Unemployed", "Armed.Forces", "Population", "Year", "Employed"]
y = data[:, 0] - data[:, 0].mean()
Z = data[:, 1:]
X = (Z - Z.mean(axis=0)) / Z.std(axis=0, ddof=1)
n, p = X.shape
XtX, Xty = X.T @ X, X.T @ y
rng = np.random.default_rng(0)


def blasso(lam, iters=4000, burn=1000):
    beta = np.linalg.solve(XtX, Xty)
    sig2 = 1.0
    inv_tau2 = np.ones(p)
    draws = np.empty((iters - burn, p))
    for it in range(iters):
        A = XtX + np.diag(inv_tau2)
        Lc = np.linalg.cholesky(A)
        mean = np.linalg.solve(A, Xty)
        beta = mean + np.sqrt(sig2) * np.linalg.solve(Lc.T, rng.standard_normal(p))
        resid = y - X @ beta
        shape = (n - 1 + p) / 2
        rate = (resid @ resid + beta @ (inv_tau2 * beta)) / 2
        sig2 = rate / rng.gamma(shape)
        mu_ig = np.sqrt(lam ** 2 * sig2 / beta ** 2)
        inv_tau2 = rng.wald(mu_ig, lam ** 2)
        if it >= burn:
            draws[it - burn] = beta
    return draws


lams = np.exp(np.linspace(np.log(0.01), np.log(20), 14))
med = np.array([np.median(blasso(lam), axis=0) for lam in lams])
ols = np.linalg.solve(XtX, Xty)

fig, ax = plt.subplots(figsize=(7.5, 4.2))
for j, name in enumerate(names):
    line, = ax.semilogx(lams, med[:, j], "o-", ms=3, lw=1.4, label=name)
    ax.plot([0.006], [ols[j]], "s", color=line.get_color(), ms=5)
ax.axhline(0, color="black", lw=0.6)
ax.set_xlabel("λ (log scale); squares: least squares")
ax.set_ylabel("posterior median of coefficient")
ax.set_title("Longley data: Bayesian lasso")
ax.legend(fontsize=8, ncol=2)
fig.tight_layout()
