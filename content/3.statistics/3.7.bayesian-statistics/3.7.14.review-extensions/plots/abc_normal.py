"""ABC-MCMC (300000 iterations) for n = 10 observations from N(5, 3^2): summary statistics (mean, sd), tolerances 0.1 and
0.2, normal random-walk proposal with sd 0.7, flat prior on (mu, sigma > 0). Traces and marginal
densities compared with the exact posterior (the summaries are sufficient)."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
n = 10
x = rng.normal(5, 3, size=n)
eta_obs = np.array([x.mean(), x.std(ddof=1)])
tol = np.array([0.1, 0.2])

T = 300000
E = rng.normal(size=(T, n))
prop = rng.normal(scale=0.7, size=(T, 2))
th = eta_obs.copy()
chain = np.empty((T, 2))
acc = 0
for t in range(T):
    c = th + prop[t]
    if c[1] > 0:
        z = c[0] + c[1] * E[t]
        eta = np.array([z.mean(), z.std(ddof=1)])
        if np.all(np.abs(eta - eta_obs) <= tol):
            th = c
            acc += 1
    chain[t] = th

# exact posterior under p(mu, sigma) proportional to 1 on a grid
mu_g = np.linspace(0, 10, 400)
sg_g = np.linspace(0.5, 9, 400)
M, Sg = np.meshgrid(mu_g, sg_g, indexing="ij")
ss = ((x[None, None, :] - M[..., None]) ** 2).sum(-1)
logpost = -n * np.log(Sg) - ss / (2 * Sg ** 2)
post = np.exp(logpost - logpost.max())
post /= post.sum()
pm = post.sum(1) / (mu_g[1] - mu_g[0])
ps = post.sum(0) / (sg_g[1] - sg_g[0])

fig, axes = plt.subplots(2, 2, figsize=(11, 6))
it = np.arange(T)
axes[0, 0].plot(it[::60], chain[::60, 0], lw=0.4)
axes[0, 0].set_title(f"Trace of μ (acceptance rate {acc / T:.3f})")
axes[1, 0].plot(it[::60], chain[::60, 1], lw=0.4, color="C2")
axes[1, 0].set_title("Trace of σ")
for ax in axes[:, 0]:
    ax.set_xlabel("iteration")
axes[0, 1].hist(chain[10000:, 0], bins=80, density=True, alpha=0.5, label="ABC-MCMC")
axes[0, 1].plot(mu_g, pm, color="C3", label="exact posterior")
axes[0, 1].set_xlim(0, 10)
axes[0, 1].set_xlabel("μ")
axes[0, 1].legend()
axes[1, 1].hist(chain[10000:, 1], bins=80, density=True, alpha=0.5, color="C2", label="ABC-MCMC")
axes[1, 1].plot(sg_g, ps, color="C3", label="exact posterior")
axes[1, 1].set_xlim(0.5, 9)
axes[1, 1].set_xlabel("σ")
axes[1, 1].legend()
fig.tight_layout()
