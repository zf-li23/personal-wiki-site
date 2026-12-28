"""Two-orbital interaction (overlap neglected): MO energies and the weight of the lower atomic orbital as the energy gap grows."""

import matplotlib.pyplot as plt
import numpy as np

beta = -1.0
gap = np.linspace(0, 8, 400)          # alpha_B - alpha_A in units of |beta|
root = np.sqrt(gap**2 / 4 + beta**2)
e_low, e_high = -root, root           # energies measured from (alpha_A + alpha_B)/2

fig, axes = plt.subplots(1, 2, figsize=(11, 4.0))
ax = axes[0]
ax.plot(gap, e_low + gap / 2, color="C0", lw=2, label=r"$E_+ - \alpha_{\mathrm{A}}$ (exact)")
ax.plot(gap, e_high - gap / 2, color="C3", lw=2, label=r"$E_- - \alpha_{\mathrm{B}}$ (exact)")
g = gap[gap > 1.2]
ax.plot(g, -beta**2 / g, color="C0", lw=1.2, ls="--", label=r"$-\beta^2/(\alpha_{\mathrm{B}} - \alpha_{\mathrm{A}})$")
ax.plot(g, beta**2 / g, color="C3", lw=1.2, ls="--", label=r"$+\beta^2/(\alpha_{\mathrm{B}} - \alpha_{\mathrm{A}})$")
ax.axhline(0, color="0.5", lw=0.8, ls=":")
ax.set_xlabel(r"$(\alpha_{\mathrm{B}} - \alpha_{\mathrm{A}})/|\beta|$")
ax.set_ylabel(r"shift from the parent AO $/|\beta|$")
ax.set_title("(a) stabilization and destabilization", fontsize=10)
ax.set_ylim(-1.15, 1.15)
ax.legend(frameon=False, fontsize=8.5)

ax = axes[1]
# lower MO: c_A^2 = (1 + d/sqrt(d^2 + 4 beta^2)) / 2 with d = alpha_B - alpha_A
cA2 = 0.5 * (1 + gap / np.sqrt(gap**2 + 4 * beta**2))
ax.plot(gap, cA2, color="C0", lw=2, label=r"bonding MO: weight of $\chi_{\mathrm{A}}$")
ax.plot(gap, 1 - cA2, color="C3", lw=2, label=r"antibonding MO: weight of $\chi_{\mathrm{A}}$")
ax.set_xlabel(r"$(\alpha_{\mathrm{B}} - \alpha_{\mathrm{A}})/|\beta|$")
ax.set_ylabel(r"$c_{\mathrm{A}}^2$")
ax.set_title(r"(b) polarization ($\alpha_{\mathrm{A}} < \alpha_{\mathrm{B}}$)", fontsize=10)
ax.set_ylim(0, 1.02)
ax.legend(frameon=False, fontsize=8.5, loc="center right")
fig.tight_layout()
