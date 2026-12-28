"""Variational energy of helium with the trial function exp(-zeta (r1 + r2)) (atomic units)."""

import numpy as np
import matplotlib.pyplot as plt

zeta = np.linspace(1.2, 2.3, 400)
E = zeta**2 - 27 * zeta / 8
z_opt = 27 / 16
E_opt = -(z_opt**2)
E_pert = 2**2 - 27 * 2 / 8
E_exact = -2.90372

fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.plot(zeta, E, color="C0", lw=1.8, label=r"$E(\zeta) = \zeta^2 - \frac{27}{8}\zeta$")
ax.axhline(E_exact, color="C3", lw=1.0, ls="--", label=f"exact (nonrelativistic) {E_exact:.4f}")
ax.plot([z_opt], [E_opt], "o", color="C0")
ax.annotate(rf"$\zeta = 27/16$, $E = {E_opt:.4f}$", (z_opt, E_opt), xytext=(1.22, -2.70),
            arrowprops=dict(arrowstyle="->", color="0.5"), fontsize=9)
ax.plot([2], [E_pert], "s", color="C2")
ax.annotate(rf"$\zeta = Z = 2$ (first-order perturbation), $E = {E_pert:.2f}$", (2, E_pert),
            xytext=(1.30, -2.50), arrowprops=dict(arrowstyle="->", color="0.5"), fontsize=9)
ax.set_xlabel(r"$\zeta$")
ax.set_ylabel(r"$E\,/\,E_{\mathrm{h}}$")
ax.set_ylim(-2.95, -2.45)
ax.legend(loc="lower right", fontsize=9)
fig.tight_layout()
