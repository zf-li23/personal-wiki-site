"""Hamiltonian Monte Carlo versus random walk Metropolis for a bivariate normal target with
correlation 0.95: leapfrog trajectories, the first iterations of both chains, and autocorrelations."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
rho = 0.95
S = np.array([[1.0, rho], [rho, 1.0]])
P = np.linalg.inv(S)


def logp(x):
    return -0.5 * x @ P @ x


def grad(x):
    return -P @ x


def hmc(n, eps, L, x0):
    x = x0.copy()
    out = np.empty((n, 2))
    paths = []
    acc = 0
    for t in range(n):
        phi = rng.normal(size=2)
        xs, ps = x.copy(), phi.copy()
        path = [xs.copy()]
        for _ in range(L):
            ps = ps + 0.5 * eps * grad(xs)
            xs = xs + eps * ps
            ps = ps + 0.5 * eps * grad(xs)
            path.append(xs.copy())
        logr = logp(xs) - 0.5 * ps @ ps - logp(x) + 0.5 * phi @ phi
        if np.log(rng.uniform()) < logr:
            x = xs
            acc += 1
        out[t] = x
        paths.append(np.array(path))
    return out, paths, acc / n


def rwm(n, scale, x0):
    x = x0.copy()
    out = np.empty((n, 2))
    acc = 0
    for t in range(n):
        c = x + scale * rng.normal(size=2)
        if np.log(rng.uniform()) < logp(c) - logp(x):
            x = c
            acc += 1
        out[t] = x
    return out, acc / n


def acf(x, lags):
    x = x - x.mean()
    v = x @ x
    return np.array([1.0] + [x[:-k] @ x[k:] / v for k in range(1, lags + 1)])


n = 5000
x0 = np.array([-2.0, -2.0])
h, paths, acc_h = hmc(n, 0.15, 12, x0)
r, acc_r = rwm(n, 0.35, x0)

fig, axes = plt.subplots(1, 3, figsize=(13, 4))
g = np.linspace(-3, 3, 200)
X, Y = np.meshgrid(g, g)
Z = np.exp(-0.5 * (P[0, 0] * X ** 2 + 2 * P[0, 1] * X * Y + P[1, 1] * Y ** 2))
for ax in axes[:2]:
    ax.contour(X, Y, Z, levels=5, colors="gray", linewidths=0.6)
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect("equal")
    ax.set_xlabel("θ1")
    ax.set_ylabel("θ2")
for p in paths[:15]:
    axes[0].plot(p[:, 0], p[:, 1], color="C0", lw=0.8, alpha=0.6)
axes[0].plot(np.r_[x0[0], h[:15, 0]], np.r_[x0[1], h[:15, 1]], "o", color="C1", ms=4)
axes[0].set_title(f"HMC: 15 iterations (accept {acc_h:.2f})")
axes[1].plot(np.r_[x0[0], r[:150, 0]], np.r_[x0[1], r[:150, 1]], "-o", color="C2", ms=2, lw=0.6)
axes[1].set_title(f"Random walk Metropolis: 150 iterations (accept {acc_r:.2f})")
lags = 40
axes[2].plot(acf(h[500:, 0], lags), "o-", ms=3, label="HMC (L = 12)")
axes[2].plot(acf(r[500:, 0], lags), "s-", ms=3, label="random walk Metropolis")
axes[2].axhline(0, color="gray", lw=0.6)
axes[2].set_xlabel("lag (iterations)")
axes[2].set_ylabel("autocorrelation of θ1")
axes[2].set_title("Autocorrelation")
axes[2].legend()
fig.tight_layout()
