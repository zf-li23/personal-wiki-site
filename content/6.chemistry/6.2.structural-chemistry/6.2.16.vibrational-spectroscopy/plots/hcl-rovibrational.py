"""Fundamental rovibrational band of HCl at 300 K: P and R branches with the H35Cl/H37Cl isotope doublets."""

import numpy as np
import matplotlib.pyplot as plt

c2 = 1.438777   # hc/k_B in cm K
T = 300.0
iso = [
    # band origin, B0, B1, natural abundance
    ("H$^{35}$Cl", 2885.98, 10.4398, 10.1326, 0.758, "C0"),
    ("H$^{37}$Cl", 2883.88, 10.4243, 10.1178, 0.242, "C1"),
]
J = np.arange(0, 20)
scale = None
fig, ax = plt.subplots(figsize=(10, 4.2))
for name, nu0, B0, B1, ab, col in iso:
    pop = (2 * J + 1) * np.exp(-c2 * B0 * J * (J + 1) / T)
    pop /= pop.sum()
    nuR = nu0 + B1 * (J + 1) * (J + 2) - B0 * J * (J + 1)          # R(J): J+1 <- J
    IR = ab * pop * (J + 1) / (2 * J + 1) * nuR
    Jp = J[1:]
    nuP = nu0 + B1 * (Jp - 1) * Jp - B0 * Jp * (Jp + 1)            # P(J): J-1 <- J
    IP = ab * pop[1:] * Jp / (2 * Jp + 1) * nuP
    if scale is None:
        scale = max(IR.max(), IP.max())
    ax.vlines(nuR, 0, IR / scale, color=col, lw=1.4, label=name)
    ax.vlines(nuP, 0, IP / scale, color=col, lw=1.4)
    if col == "C0":
        for j in (0, 3, 7):
            ax.text(nuR[j], IR[j] / scale + 0.04, f"R({j})", ha="center", fontsize=8)
        for j in (1, 4, 8):
            ax.text(nuP[j - 1], IP[j - 1] / scale + 0.04, f"P({j})", ha="center", fontsize=8)
ax.axvline(2885.98, color="0.6", lw=0.8, ls=":")
ax.text(2885.98, 1.18, "band origin\n(no Q branch)", ha="center", fontsize=8, color="0.4")
ax.set_xlim(2620, 3130)
ax.set_ylim(0, 1.4)
ax.set_xlabel(r"$\tilde\nu\,/\,\mathrm{cm^{-1}}$")
ax.set_ylabel("relative intensity")
ax.set_title("HCl fundamental band (v = 1 ← 0), 300 K")
ax.legend(loc="upper right", fontsize=9)
fig.tight_layout()
