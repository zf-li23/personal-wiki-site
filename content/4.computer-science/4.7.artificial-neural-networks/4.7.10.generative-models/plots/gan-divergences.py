"""Left: the optimal discriminator D*(x) = p_data / (p_data + p_g) for a bimodal
data density and a unimodal generator density. Right: for p_data = N(0, s^2)
and p_g = N(theta, s^2) with small s, the Jensen-Shannon divergence saturates
at log 2 once the two densities barely overlap, so its gradient in theta
vanishes, while the Wasserstein-1 distance |theta| keeps a constant slope."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm

x = np.linspace(-4, 4, 2000)
p_data = 0.5 * norm.pdf(x, -1.5, 0.4) + 0.5 * norm.pdf(x, 1.5, 0.4)
p_g = norm.pdf(x, 0.5, 1.0)
d_star = p_data / (p_data + p_g)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 3.8))
ax1.fill_between(x, p_data, color="C0", alpha=0.25)
ax1.plot(x, p_data, color="C0", lw=1.8, label=r"$p_{\mathrm{data}}$")
ax1.fill_between(x, p_g, color="C1", alpha=0.25)
ax1.plot(x, p_g, color="C1", lw=1.8, label=r"$p_g$")
ax1.plot(x, d_star, color="C3", lw=2, label=r"$D^*(x)$")
ax1.axhline(0.5, color="C7", ls=":", lw=1)
ax1.set_xlabel("$x$")
ax1.set_ylim(0, 1.05)
ax1.set_title("optimal discriminator for a fixed generator", fontsize=10)
ax1.legend(fontsize=8, loc="upper left")


def js(theta, s):
    grid = np.linspace(-6 * s + min(0, theta), 6 * s + max(0, theta), 20001)
    p = norm.pdf(grid, 0, s)
    q = norm.pdf(grid, theta, s)
    m = 0.5 * (p + q)
    with np.errstate(divide="ignore", invalid="ignore"):
        kl_pm = np.where(p > 0, p * np.log(p / m), 0.0)
        kl_qm = np.where(q > 0, q * np.log(q / m), 0.0)
    return 0.5 * np.trapezoid(kl_pm + kl_qm, grid)


thetas = np.linspace(-2, 2, 201)
for s, c in [(0.1, "C3"), (0.5, "C2")]:
    ax2.plot(thetas, [js(t, s) for t in thetas], color=c, lw=2, label=f"JS, s = {s}")
ax2b = ax2.twinx()
ax2b.plot(thetas, np.abs(thetas), color="C0", lw=2, ls="--", label=r"$W_1 = |\theta|$ (right axis)")
ax2b.set_ylabel("Wasserstein-1 distance")
ax2b.set_ylim(0, 2.4)
ax2.axhline(np.log(2), color="C7", ls=":", lw=1)
ax2.text(-1.95, np.log(2) + 0.02, r"$\log 2$", fontsize=9)
ax2.set_xlabel(r"generator shift $\theta$")
ax2.set_ylabel("divergence")
ax2.set_ylim(0, 0.85)
ax2.set_title(r"$p_{\mathrm{data}} = \mathcal{N}(0, s^2)$ vs. $p_g = \mathcal{N}(\theta, s^2)$", fontsize=10)
h1, l1 = ax2.get_legend_handles_labels()
h2, l2 = ax2b.get_legend_handles_labels()
ax2.legend(h1 + h2, l1 + l2, fontsize=8, loc="lower right")
fig.tight_layout()
