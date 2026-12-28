"""Hydrogen 1s Slater orbital (zeta = 1) versus its STO-1G/2G/3G least-squares
Gaussian fits (standard Hehre-Stewart-Pople coefficients for normalized
s-type primitives)."""

import numpy as np
import matplotlib.pyplot as plt

fits = {
    "STO-1G": ([0.270950], [1.0]),
    "STO-2G": ([0.851819, 0.151623], [0.430129, 0.678914]),
    "STO-3G": ([2.227660, 0.405771, 0.109818], [0.154329, 0.535328, 0.444635]),
}

r = np.linspace(0, 5, 801)
sto = np.exp(-r) / np.sqrt(np.pi)


def gto(alphas, coefs):
    return sum(d * (2 * a / np.pi) ** 0.75 * np.exp(-a * r ** 2) for a, d in zip(alphas, coefs))


fig, axes = plt.subplots(1, 2, figsize=(11, 4.4))
ax1, ax2 = axes
norm = np.sqrt(4 * np.pi)          # R(r) = sqrt(4 pi) * psi for an s function
ax1.plot(r, norm * sto, color="black", lw=2.2, label="STO")
ax2.plot(r, 4 * np.pi * r ** 2 * sto ** 2, color="black", lw=2.2, label="STO")
for (name, (a, d)), col in zip(fits.items(), ["C3", "C1", "C0"]):
    g = gto(a, d)
    ax1.plot(r, norm * g, color=col, lw=1.6, ls="--", label=name)
    ax2.plot(r, 4 * np.pi * r ** 2 * g ** 2, color=col, lw=1.6, ls="--", label=name)

inset = ax1.inset_axes([0.5, 0.42, 0.45, 0.5])
mask = r < 0.6
inset.plot(r[mask], norm * sto[mask], color="black", lw=2)
for (name, (a, d)), col in zip(fits.items(), ["C3", "C1", "C0"]):
    inset.plot(r[mask], norm * gto(a, d)[mask], color=col, lw=1.4, ls="--")
inset.set_title("near the nucleus (cusp)", fontsize=8)
inset.tick_params(labelsize=7)

ax1.set_xlabel(r"$r/a_0$")
ax1.set_ylabel(r"$R(r)$")
ax1.set_title("radial function", fontsize=10)
ax1.legend(loc="lower left", fontsize=9, frameon=False)
ax2.set_xlabel(r"$r/a_0$")
ax2.set_ylabel(r"$r^2R(r)^2$")
ax2.set_title("radial distribution function", fontsize=10)
ax2.legend(fontsize=9, frameon=False)
for a in axes:
    for side in ("top", "right"):
        a.spines[side].set_visible(False)
fig.tight_layout()
