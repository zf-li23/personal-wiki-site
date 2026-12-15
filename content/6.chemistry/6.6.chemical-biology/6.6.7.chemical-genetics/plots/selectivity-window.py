"""Fractional occupancy of an intended target (K_d = 50 nM) and an off-target (K_d = 2 uM or 50 uM)
as a function of the free compound concentration, from the hyperbolic binding isotherm
theta = c / (c + K). The shaded band is the concentration window in which the target is at least
90 % occupied while the off-target is at most 10 % occupied; it exists only if K_off / K_on > 81."""

import numpy as np
import matplotlib.pyplot as plt

K_ON = 50e-9
c = np.logspace(-9, -3, 500)  # mol/L


def theta(conc, k):
    return conc / (conc + k)


fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.5), sharey=True)
for ax, k_off, tag in zip(axes, [2e-6, 50e-6], ["40-fold selective", "1000-fold selective"]):
    ax.semilogx(c * 1e6, theta(c, K_ON), color="#2563eb", lw=2, label="target")
    ax.semilogx(c * 1e6, theta(c, k_off), color="#dc2626", lw=2, label="off-target")
    lo, hi = 9 * K_ON, k_off / 9
    if lo < hi:
        ax.axvspan(lo * 1e6, hi * 1e6, color="#16a34a", alpha=0.18, lw=0)
        ax.text(np.sqrt(lo * hi) * 1e6, 0.5, "usable\nwindow", ha="center", fontsize=9)
    else:
        ax.text(1e-1, 0.5, "no concentration gives\n90 % vs 10 %", ha="center", fontsize=9)
    ax.axhline(0.9, color="0.6", lw=0.7, ls=":")
    ax.axhline(0.1, color="0.6", lw=0.7, ls=":")
    ax.set_title(tag, fontsize=11)
    ax.set_xlabel(r"Compound concentration ($\mu$M)")
axes[0].set_ylabel("Fractional occupancy")
axes[0].legend(fontsize=8, loc="center left")
fig.tight_layout()
