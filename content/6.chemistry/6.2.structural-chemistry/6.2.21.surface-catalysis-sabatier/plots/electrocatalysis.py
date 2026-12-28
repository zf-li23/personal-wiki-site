"""Sabatier analysis in electrocatalysis with the computational hydrogen electrode.

(a) HER: exchange current from a one-intermediate kinetic model, j0 proportional to 1/(1 + exp(|dG_H|/kT));
(b) free-energy diagram of the associative 4e ORR on a model catalyst at U = 0, U_L and U0 = 1.23 V;
(c) ORR limiting potential versus dG_OH with the scaling relations dG_OOH = dG_OH + 3.2 eV, dG_O = 2 dG_OH.
Illustrative numbers, not data for real metals.
"""

import numpy as np
import matplotlib.pyplot as plt

KT = 8.617333e-5 * 298.15
U0 = 1.23

fig, axes = plt.subplots(1, 3, figsize=(12, 4.0))

# (a) HER volcano
ax = axes[0]
dGH = np.linspace(-1.0, 1.0, 401)
j0 = 1.0 / (1.0 + np.exp(np.abs(dGH) / KT))
ax.plot(dGH, np.log10(j0), color="C0", lw=1.8)
ax.axvline(0, color="0.6", lw=0.8, ls=":")
ax.text(-0.95, -14.5, "H* too strong:\nH2 release limits", fontsize=8)
ax.text(0.25, -14.5, "H* too weak:\nVolmer step limits", fontsize=8)
ax.set_xlabel(r"$\Delta G_{\mathrm{H^*}}$ (eV)")
ax.set_ylabel(r"$\log_{10} j_0$ (relative)")
ax.set_ylim(-17.5, 0.5)
ax.set_title("(a) HER volcano", fontsize=10)

# (b) ORR free-energy diagram, associative mechanism
ax = axes[1]
g_oh = 0.80
levels0 = np.array([4.92, g_oh + 3.2, 2 * g_oh, g_oh, 0.0])     # at U = 0, per 4 (H+ + e-) left
names = [r"O$_2$", "OOH*", "O*", "OH*", r"H$_2$O"]
steps = -np.diff(levels0)
U_L = steps.min()
n_left = np.array([4, 3, 2, 1, 0])
for U, color, label in ((0.0, "C0", "U = 0 V"), (U_L, "C2", rf"$U_{{\mathrm{{L}}}}$ = {U_L:.2f} V"),
                        (U0, "C3", rf"$U^\circ$ = {U0} V")):
    G = levels0 - n_left * U
    for k, g in enumerate(G):
        ax.plot([k - 0.3, k + 0.3], [g, g], color=color, lw=2.0, label=label if k == 0 else None)
        if k < len(G) - 1:
            ax.plot([k + 0.3, k + 0.7], [g, G[k + 1]], color=color, lw=0.8, ls="--")
ax.set_xticks(range(5))
ax.set_xticklabels(names, fontsize=8)
ax.set_ylabel(r"$\Delta G$ (eV)")
ax.set_title("(b) ORR free-energy diagram", fontsize=10)
ax.legend(fontsize=8, loc="upper right")

# (c) ORR volcano from scaling relations
ax = axes[2]
x = np.linspace(0.0, 1.8, 361)
lines = {
    r"O$_2$ $\to$ OOH*": 4.92 - (x + 3.2),
    r"OOH* $\to$ O*": (x + 3.2) - 2 * x,
    r"O* $\to$ OH*": 2 * x - x,
    r"OH* $\to$ H$_2$O": x,
}
for (name, y), ls in zip(lines.items(), ("-", "--", "-.", ":")):
    ax.plot(x, y, color="0.5", lw=0.9, ls=ls, label=name)
U_lim = np.min(np.vstack(list(lines.values())), axis=0)
ax.plot(x, U_lim, color="C3", lw=2.2, label=r"$U_{\mathrm{L}}$")
ax.axhline(U0, color="C0", lw=0.8, ls=":")
ax.text(0.05, U0 + 0.05, r"$U^\circ = 1.23$ V", fontsize=8, color="C0")
ax.set_xlim(0, 1.8)
ax.set_ylim(0, 2.0)
ax.set_xlabel(r"$\Delta G_{\mathrm{OH^*}}$ (eV)")
ax.set_ylabel(r"limiting potential $U_{\mathrm{L}}$ (V)")
ax.set_title("(c) ORR volcano from scaling", fontsize=10)
ax.legend(fontsize=7, loc="upper center")
fig.tight_layout()
