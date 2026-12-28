"""Variational energy of the hydrogen atom (atomic units) with a Slater-type and a Gaussian trial function."""

import numpy as np
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))

zeta = np.linspace(0.2, 2.5, 400)
E_sto = zeta**2 / 2 - zeta
ax1.plot(zeta, E_sto, color="C0", lw=2)
ax1.axhline(-0.5, color="0.4", ls="--", lw=1)
ax1.plot([1], [-0.5], "o", color="C0")
ax1.text(1.45, -0.47, r"exact $E_0 = -0.5\,E_{\mathrm{h}}$", fontsize=9)
ax1.set_xlabel(r"$\zeta$")
ax1.set_ylabel(r"$E(\zeta)\,/\,E_{\mathrm{h}}$")
ax1.set_title(r"Trial $\mathrm{e}^{-\zeta r}$: $E = \zeta^2/2 - \zeta$")
ax1.set_ylim(-0.6, 0.7)

alpha = np.linspace(0.02, 1.5, 400)
E_gto = 1.5 * alpha - 2 * np.sqrt(2 * alpha / np.pi)
a_opt = 8 / (9 * np.pi)
E_opt = -4 / (3 * np.pi)
ax2.plot(alpha, E_gto, color="C1", lw=2)
ax2.axhline(-0.5, color="0.4", ls="--", lw=1)
ax2.plot([a_opt], [E_opt], "o", color="C1")
ax2.annotate(rf"$\alpha = 8/9\pi$, $E = -4/3\pi = {E_opt:.4f}$", xy=(a_opt, E_opt), xytext=(0.45, -0.2),
             arrowprops=dict(arrowstyle="->", color="0.4"), fontsize=9)
ax2.set_xlabel(r"$\alpha$")
ax2.set_ylabel(r"$E(\alpha)\,/\,E_{\mathrm{h}}$")
ax2.set_title(r"Trial $\mathrm{e}^{-\alpha r^2}$: $E = 3\alpha/2 - 2\sqrt{2\alpha/\pi}$")
ax2.set_ylim(-0.6, 0.7)
fig.tight_layout()
