"""Dirichlet process mixture of normals with known sigma = 1, base measure H = N(0, 5^2), alpha = 1,
fitted by the collapsed Gibbs sampler (cluster means integrated out) to n = 200 points from a
three-component mixture. Left: data and posterior predictive density; right: number of clusters."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
n = 200
true_mu = np.array([-4.0, 0.0, 3.5])
lab = rng.choice(3, size=n, p=[0.3, 0.45, 0.25])
x = rng.normal(true_mu[lab], 1.0)

sigma2, tau2, alpha = 1.0, 25.0, 1.0


def npdf(v, m, s2):
    return np.exp(-(v - m) ** 2 / (2 * s2)) / np.sqrt(2 * np.pi * s2)


z = np.zeros(n, dtype=int)
counts = {0: n}
sums = {0: x.sum()}
sweeps = 300
K_trace = []
grid = np.linspace(-9, 8, 400)
dens = np.zeros_like(grid)
ndens = 0
for s in range(sweeps):
    for i in rng.permutation(n):
        k = z[i]
        counts[k] -= 1
        sums[k] -= x[i]
        if counts[k] == 0:
            del counts[k], sums[k]
        keys = list(counts)
        m = np.array([counts[j] for j in keys], dtype=float)
        sm = np.array([sums[j] for j in keys])
        prec = 1 / tau2 + m / sigma2
        pmean = sm / sigma2 / prec
        w = np.append(m * npdf(x[i], pmean, sigma2 + 1 / prec), alpha * npdf(x[i], 0.0, sigma2 + tau2))
        c = rng.choice(len(w), p=w / w.sum())
        if c == len(keys):
            new = max(counts, default=-1) + 1
            counts[new], sums[new] = 1, x[i]
            z[i] = new
        else:
            z[i] = keys[c]
            counts[keys[c]] += 1
            sums[keys[c]] += x[i]
    K_trace.append(len(counts))
    if s >= 50:
        keys = list(counts)
        m = np.array([counts[j] for j in keys], dtype=float)
        sm = np.array([sums[j] for j in keys])
        prec = 1 / tau2 + m / sigma2
        pmean = sm / sigma2 / prec
        f = (m[:, None] * npdf(grid[None, :], pmean[:, None], sigma2 + 1 / prec[:, None])).sum(0)
        f += alpha * npdf(grid, 0.0, sigma2 + tau2)
        dens += f / (n + alpha)
        ndens += 1

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 3.8))
ax1.hist(x, bins=40, density=True, alpha=0.4, color="C0", label="data (n = 200)")
ax1.plot(grid, dens / ndens, color="C3", label="posterior predictive density")
truth = sum(p * npdf(grid, mu, 1.0) for p, mu in zip([0.3, 0.45, 0.25], true_mu))
ax1.plot(grid, truth, color="gray", ls="--", label="true density")
ax1.set_xlabel("x")
ax1.set_title("DP mixture: collapsed Gibbs sampler")
ax1.legend(fontsize=8)
Ks = np.array(K_trace[50:])
vals, cnt = np.unique(Ks, return_counts=True)
ax2.bar(vals, cnt / cnt.sum(), color="C2", alpha=0.7)
ax2.set_xlabel("number of occupied clusters K")
ax2.set_ylabel("posterior probability")
ax2.set_title("Posterior of K (sweeps 51-300)")
fig.tight_layout()
