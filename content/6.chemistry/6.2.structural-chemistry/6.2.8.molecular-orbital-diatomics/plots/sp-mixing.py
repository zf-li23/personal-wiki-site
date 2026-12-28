"""Model of s-p mixing in homonuclear diatomics: the 2sigma_g level rises above 1pi_u when the atomic 2s-2p gap is small.

Hueckel-type model (overlap neglected, fixed couplings in eV): each atom has 2s at -gap and 2p at 0;
sigma_g block couples (2s_A + 2s_B) with (2p_A + 2p_B), the p orbitals pointing at each other.
"""

import matplotlib.pyplot as plt
import numpy as np

b_ss, b_sp, b_sig, b_pi = -2.0, -3.6, -3.4, -2.4
gap = np.linspace(1.5, 24, 300)
s1g, s2g, s1u, s2u = [], [], [], []
for d in gap:
    g = np.linalg.eigvalsh([[-d + b_ss, b_sp], [b_sp, b_sig]])
    u = np.linalg.eigvalsh([[-d - b_ss, -b_sp], [-b_sp, -b_sig]])
    s1g.append(g[0]); s2g.append(g[1]); s1u.append(u[0]); s2u.append(u[1])
s2g, s1u = np.array(s2g), np.array(s1u)
cross = gap[np.argmin(np.abs(s2g - b_pi))]

fig, ax = plt.subplots(figsize=(6.6, 4.4))
ax.plot(gap, s2g, color="C0", lw=2, label=r"$2\sigma_{\mathrm{g}}$ (mainly 2p, with s-p mixing)")
ax.plot(gap, np.full_like(gap, b_sig), color="C0", lw=1, ls="--", label=r"$2\sigma_{\mathrm{g}}$ without s-p mixing")
ax.plot(gap, np.full_like(gap, b_pi), color="C2", lw=2, label=r"$1\pi_{\mathrm{u}}$")
ax.plot(gap, s1u, color="C3", lw=1.4, label=r"$1\sigma_{\mathrm{u}}$ (mainly 2s antibonding)")
ax.axvline(cross, color="0.5", lw=0.8, ls=":")
ax.text(cross - 0.4, 1.2, r"$E(2\sigma_{\mathrm{g}}) > E(1\pi_{\mathrm{u}})$" "\n(Li$_2$ to N$_2$)", ha="right", fontsize=9)
ax.text(cross + 0.4, 1.2, r"$E(2\sigma_{\mathrm{g}}) < E(1\pi_{\mathrm{u}})$" "\n(O$_2$, F$_2$)", ha="left", fontsize=9)
ax.set_xlim(1.5, 24)
ax.set_ylim(-9, 3)
ax.set_xlabel(r"atomic 2s-2p energy gap / eV (model)")
ax.set_ylabel(r"MO energy relative to 2p / eV")
ax.legend(frameon=False, fontsize=8.5, loc="lower right")
fig.tight_layout()
