"""From Hückel rings to a 1D band: ring levels for growing n, s and p-sigma bands E(k),
and the density of states of a 1D band. Energies in units of |beta|, alpha = 0."""

import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(13, 4.4), gridspec_kw=dict(width_ratios=[1.3, 1, 1]))

# (a) Hückel levels of n-membered rings, E_j = 2 beta cos(2 pi j / n), beta = -1
ax = axes[0]
ns = [3, 4, 5, 6, 8, 12, 24]
for col, n in enumerate(ns):
    E = np.round(-2 * np.cos(2 * np.pi * np.arange(n) / n), 9)
    vals, counts = np.unique(E, return_counts=True)
    for e, c in zip(vals, counts):
        w = 0.32
        if c == 1:
            ax.plot([col - w, col + w], [e, e], color="C0", lw=1.6)
        else:
            ax.plot([col - w, col - 0.04], [e, e], color="C0", lw=1.6)
            ax.plot([col + 0.04, col + w], [e, e], color="C0", lw=1.6)
col = len(ns)
ax.fill_between([col - 0.32, col + 0.32], -2, 2, color="C0", alpha=0.35, lw=0)
ax.set_xticks(range(len(ns) + 1), [str(n) for n in ns] + [r"$\infty$"])
ax.set_xlabel("ring size $n$")
ax.set_ylabel(r"$(E-\alpha)/|\beta|$")
ax.axhline(0, color="0.6", lw=0.6, ls=":")
ax.set_ylim(-2.4, 2.4)
ax.set_title(r"(a) $E_j = \alpha + 2\beta\cos(2\pi j/n)$", fontsize=11)

# (b) band dispersion over the first Brillouin zone
ax = axes[1]
ka = np.linspace(-np.pi, np.pi, 400)
ax.plot(ka, -2 * np.cos(ka), color="C0", lw=2, label=r"s, p$\pi$, d$_{z^2}$ ($\beta<0$)")
S = 0.15
ax.plot(ka, -2 * np.cos(ka) / (1 + 2 * S * np.cos(ka)), color="C0", lw=1.2, ls="--", label=f"s with overlap S = {S}")
ax.plot(ka, 1.5 * np.cos(ka) + 4.5, color="C3", lw=2, label=r"p$\sigma$ (bonding at $k=\pi/a$)")
ax.set_xticks([-np.pi, 0, np.pi], [r"$-\pi/a$", r"$0$", r"$\pi/a$"])
ax.set_xlabel("wave vector $k$")
ax.set_ylabel(r"$(E-\alpha_{\mathrm{s}})/|\beta|$")
ax.set_ylim(-2.6, 9.5)
ax.legend(fontsize=8, loc="upper center")
ax.set_title("(b) band structure $E(k)$", fontsize=11)

# (c) density of states of the s band, rho(E) ~ 1 / |dE/dk|, half filled
ax = axes[2]
E = np.linspace(-1.999, 1.999, 800)
rho = 1 / (np.pi * np.sqrt(4 - E**2))
ax.plot(rho, E, color="C0", lw=2)
occ = E <= 0
ax.fill_betweenx(E[occ], 0, rho[occ], color="C0", alpha=0.3)
ax.axhline(0, color="C2", lw=1.2, ls="--")
ax.text(0.85, 0.08, r"$E_{\mathrm{F}}$ (half filled)", color="C2", fontsize=9, ha="right")
ax.set_xlim(0, 0.9)
ax.set_ylim(-2.4, 2.4)
ax.set_xlabel(r"DOS $\rho(E)$")
ax.set_ylabel(r"$(E-\alpha)/|\beta|$")
ax.set_title("(c) 1D DOS: peaks at both band edges", fontsize=11)
fig.tight_layout()
