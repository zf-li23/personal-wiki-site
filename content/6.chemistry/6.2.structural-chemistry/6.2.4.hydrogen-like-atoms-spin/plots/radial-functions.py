"""Hydrogen radial functions R_nl and radial distribution functions r^2 R_nl^2 (Z = 1, a0 units)."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import genlaguerre, factorial

r = np.linspace(0, 30, 3000)


def R(n, l, Z=1.0):
    rho = 2 * Z * r / n
    norm = np.sqrt((2 * Z / n) ** 3 * factorial(n - l - 1) / (2 * n * factorial(n + l)))
    return norm * rho**l * np.exp(-rho / 2) * genlaguerre(n - l - 1, 2 * l + 1)(rho)


labels = "spd"
xmax = [6, 16, 28]
fig, axes = plt.subplots(2, 3, figsize=(11.5, 6.2), sharex="col")
for n in (1, 2, 3):
    top, bot = axes[0, n - 1], axes[1, n - 1]
    for l in range(n):
        f = R(n, l)
        top.plot(r, f, color=f"C{l}", lw=1.6, label=f"{n}{labels[l]}")
        bot.plot(r, r**2 * f**2, color=f"C{l}", lw=1.6, label=f"{n}{labels[l]}")
        mean_r = (3 * n**2 - l * (l + 1)) / 2  # <r> in a0
        bot.axvline(mean_r, color=f"C{l}", lw=0.8, ls=":")
    top.axhline(0, color="0.6", lw=0.6)
    top.set_title(f"n = {n}")
    top.legend(fontsize=9)
    bot.set_xlim(0, xmax[n - 1])
    bot.set_ylim(bottom=0)
    bot.set_xlabel(r"$r\,/\,a_0$")
axes[0, 0].set_ylabel(r"$R_{nl}(r)\,a_0^{3/2}$")
axes[1, 0].set_ylabel(r"$P(r)\,a_0 = r^2R_{nl}^2\,a_0$")
axes[0, 0].set_ylim(-0.1, 2.05)
axes[0, 1].set_ylim(-0.15, 0.75)
axes[0, 2].set_ylim(-0.1, 0.42)
fig.tight_layout()
