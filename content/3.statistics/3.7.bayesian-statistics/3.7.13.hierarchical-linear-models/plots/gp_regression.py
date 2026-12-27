"""Gaussian-process regression y = beta1 f(x) + eps with the Gaussian kernel
K(x, x') = exp(-gamma (x - x')^2). Left: draws from the prior GP(0, K) for three values of gamma.
Middle: 30 simulated observations, the posterior mean of beta1 f with a 95% pointwise band, where
(beta1, sigma) maximize the marginal likelihood computed from the eigendecomposition of K_n
(gamma = 2). Right: posterior means for a too rough (gamma = 50) and a too smooth (gamma = 0.05)
kernel, with (beta1, sigma) re-estimated for each."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)

def kern(a, b, gamma):
    return np.exp(-gamma * (a[:, None] - b[None, :]) ** 2)

# prior draws
xs = np.linspace(0, 6, 300)
fig, axes = plt.subplots(1, 3, figsize=(14, 3.9))
ax = axes[0]
for gamma, ls in [(0.2, "-"), (2.0, "--"), (50.0, ":")]:
    C = kern(xs, xs, gamma) + 1e-8 * np.eye(len(xs))
    L = np.linalg.cholesky(C)
    for k in range(2):
        f = L @ rng.standard_normal(len(xs))
        ax.plot(xs, f, ls, lw=1.3, label=f"gamma = {gamma}" if k == 0 else None)
ax.set_title("Prior draws f ~ GP(0, K)")
ax.set_xlabel("x")
ax.set_ylabel("f(x)")
ax.legend(frameon=False, fontsize=8, loc="lower left")

# data
n = 30
x = np.sort(rng.uniform(0, 6, n))
truth = lambda t: 1.5 * np.sin(1.3 * t) + 0.5 * np.cos(3 * t)
y = truth(x) + rng.normal(0, 0.4, n)

def fit(gamma):
    Kn = kern(x, x, gamma)
    d, U = np.linalg.eigh(Kn)
    d = np.clip(d, 0, None)
    yt = U.T @ y
    best = (-np.inf, None, None)
    for b in np.linspace(0.1, 4, 80):
        for s in np.linspace(0.05, 2, 80):
            v = s ** 2 + b ** 2 * d
            ll = -0.5 * np.sum(yt ** 2 / v) - 0.5 * np.sum(np.log(v))
            if ll > best[0]:
                best = (ll, b, s)
    _, b, s = best
    A = s ** 2 * np.eye(n) + b ** 2 * Kn
    k = kern(xs, x, gamma)
    mean = b ** 2 * k @ np.linalg.solve(A, y)          # E(beta1 f(x) | y)
    var = b ** 2 * (1 - np.einsum("ij,ji->i", b ** 2 * k, np.linalg.solve(A, k.T)))
    return mean, np.sqrt(np.clip(var, 0, None)), b, s

mean, sd, b, s = fit(2.0)
ax = axes[1]
ax.fill_between(xs, mean - 1.96 * sd, mean + 1.96 * sd, alpha=0.3, label="95% band")
ax.plot(xs, mean, lw=1.8, label="posterior mean")
ax.plot(xs, truth(xs), "k:", lw=1.2, label="true function")
ax.scatter(x, y, s=14, color="black", zorder=3)
ax.set_title(f"gamma = 2: beta1 = {b:.2f}, sigma = {s:.2f}")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend(frameon=False, fontsize=8, loc="lower left")

ax = axes[2]
for gamma, ls in [(50.0, "-"), (0.05, "--")]:
    m, _, _, _ = fit(gamma)
    ax.plot(xs, m, ls, lw=1.6, label=f"gamma = {gamma}")
ax.plot(xs, truth(xs), "k:", lw=1.2, label="true function")
ax.scatter(x, y, s=14, color="black", zorder=3)
ax.set_title("Kernel width matters")
ax.set_xlabel("x")
ax.legend(frameon=False, fontsize=8, loc="lower left")
fig.tight_layout()
