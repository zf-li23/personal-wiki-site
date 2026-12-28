"""s and p-sigma bands of a 1D chain with and without s-p mixing (2x2 secular problem at each k)."""

import numpy as np
import matplotlib.pyplot as plt

ka = np.linspace(0, np.pi, 300)


def bands(a_s, a_p, b_ss, b_pp, b_sp):
    Es = a_s + 2 * b_ss * np.cos(ka)
    Ep = a_p + 2 * b_pp * np.cos(ka)
    off = 2 * b_sp * np.sin(ka)
    mean, half = (Es + Ep) / 2, np.sqrt(((Es - Ep) / 2) ** 2 + off**2)
    lo, hi = mean - half, mean + half
    # s weight of the lower band: |c_s|^2 from the 2x2 eigenvector
    theta = 0.5 * np.arctan2(2 * off, Ep - Es)
    s_lo = np.cos(theta) ** 2
    return Es, Ep, lo, hi, s_lo


fig, axes = plt.subplots(1, 2, figsize=(10, 4.3), sharey=True)
cases = [("(a) separated s and p$\\sigma$ bands", (-4.0, 4.0, -1.0, 1.2, 0.8)),
         ("(b) crossing s and p$\\sigma$ bands", (-1.0, 1.0, -1.0, 1.2, 0.8))]
for ax, (title, par) in zip(axes, cases):
    Es, Ep, lo, hi, s_lo = bands(*par)
    ax.plot(ka, Es, color="0.55", ls="--", lw=1.2, label="unmixed s")
    ax.plot(ka, Ep, color="0.55", ls=":", lw=1.4, label=r"unmixed p$\sigma$")
    sc = ax.scatter(ka, lo, c=s_lo, cmap="coolwarm_r", vmin=0, vmax=1, s=6)
    ax.scatter(ka, hi, c=1 - s_lo, cmap="coolwarm_r", vmin=0, vmax=1, s=6)
    ax.set_xticks([0, np.pi / 2, np.pi], ["$0$", r"$\pi/2a$", r"$\pi/a$"])
    ax.set_xlabel("wave vector $k$")
    ax.set_title(title, fontsize=11)
    ax.legend(fontsize=8, loc="upper center")
axes[0].set_ylabel(r"$E/|\beta_{\mathrm{ss}}|$")
cb = fig.colorbar(sc, ax=axes, shrink=0.85, pad=0.02)
cb.set_label("s character")
