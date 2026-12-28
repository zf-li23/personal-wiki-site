"""Hydrogen atom in atomic units: kinetic, potential and total expectation energy versus the mean radius."""

import numpy as np
import matplotlib.pyplot as plt

R = np.linspace(0.25, 5.0, 600)  # mean radius R = <1/r>^(-1), in bohr
T = 1 / (2 * R**2)
V = -1 / R
E = T + V

fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.plot(R, T, color="C0", lw=1.6, label=r"kinetic $\langle T\rangle = 1/(2\bar{R}^2)$")
ax.plot(R, V, color="C1", lw=1.6, label=r"potential $\langle V\rangle = -1/\bar{R}$")
ax.plot(R, E, color="C2", lw=2.2, label=r"total $\langle E\rangle$")
ax.axhline(0, color="0.5", lw=0.7)
ax.plot([1], [-0.5], "o", color="C2")
ax.annotate(r"minimum: $\bar{R} = a_0$, $E = -E_{\mathrm{h}}/2$", xy=(1, -0.5), xytext=(1.7, -1.3),
            arrowprops=dict(arrowstyle="->", color="0.4"), fontsize=9)
ax.set_xlim(0, 5)
ax.set_ylim(-2.5, 2.5)
ax.set_xlabel(r"$\bar{R}\,/\,a_0$")
ax.set_ylabel(r"$E\,/\,E_{\mathrm{h}}$")
ax.legend(fontsize=9, loc="upper right")
fig.tight_layout()
