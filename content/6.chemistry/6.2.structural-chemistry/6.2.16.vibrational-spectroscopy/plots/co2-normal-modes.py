"""Normal modes of CO2: stretching modes from the mass-weighted Hessian of a linear O-C-O chain, plus the bending pair."""

import numpy as np
import matplotlib.pyplot as plt

mO, mC = 15.995, 12.000
k = 1.0
# stretching along the axis: coordinates x1 (O), x2 (C), x3 (O)
F = k * np.array([[1, -1, 0], [-1, 2, -1], [0, -1, 1]], dtype=float)
m = np.array([mO, mC, mO])
K = F / np.sqrt(np.outer(m, m))          # mass-weighted Hessian
w2, L = np.linalg.eigh(K)
disp = L / np.sqrt(m)[:, None]            # Cartesian displacements
order = np.argsort(w2)
ws = np.sqrt(w2[order[1]])
wa = np.sqrt(w2[order[2]])
sym = disp[:, order[1]]
asym = disp[:, order[2]]
sym = sym / np.abs(sym).max()
asym = asym / np.abs(asym).max()
# bending: O atoms move together, C opposite, centre of mass fixed
bend = np.array([1.0, -2 * mO / mC, 1.0])
bend = bend / np.abs(bend).max()

pos = np.array([-1.16, 0.0, 1.16])
colors = ["C3", "0.45", "C3"]
sizes = [520, 420, 520]
fig, axes = plt.subplots(1, 4, figsize=(12, 2.9))
titles = [
    r"symmetric stretch $\nu_1$ ($\sigma_{\mathrm{g}}^+$)" + "\n1333 cm$^{-1}$, Raman",
    r"antisymmetric stretch $\nu_3$ ($\sigma_{\mathrm{u}}^+$)" + "\n2349 cm$^{-1}$, IR",
    r"bend $\nu_2$ in $xz$ ($\pi_{\mathrm{u}}$)" + "\n667 cm$^{-1}$, IR",
    r"bend $\nu_2$ in $yz$ ($\pi_{\mathrm{u}}$)" + "\n667 cm$^{-1}$, IR",
]
for ax, t in zip(axes, titles):
    ax.scatter(pos, np.zeros(3), s=sizes, c=colors, zorder=3, edgecolors="k")
    ax.plot(pos, np.zeros(3), color="k", lw=2, zorder=1)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-1.2, 1.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(t, fontsize=9)
    ax.text(pos[0], -0.45, "O", ha="center", fontsize=9)
    ax.text(pos[1], -0.45, "C", ha="center", fontsize=9)
    ax.text(pos[2], -0.45, "O", ha="center", fontsize=9)
for ax, vec in zip(axes[:2], (sym, asym)):
    for x0, d in zip(pos, vec):
        if abs(d) > 1e-6:
            ax.annotate("", xy=(x0 + 0.9 * d, 0.45), xytext=(x0, 0.45),
                        arrowprops=dict(arrowstyle="-|>", color="C0", lw=1.8))
for x0, d in zip(pos, bend):
    y0 = 0.28 * np.sign(d)
    axes[2].annotate("", xy=(x0, y0 + 0.7 * d), xytext=(x0, y0),
                     arrowprops=dict(arrowstyle="-|>", color="C0", lw=1.8))
# out-of-plane bend: dots (towards the viewer) and crosses (away)
for x0, d in zip(pos, bend):
    marker = "o" if d > 0 else "x"
    axes[3].scatter([x0], [0.55], marker=marker, s=60, color="C0", zorder=4,
                    facecolors="none" if marker == "o" else None)
axes[3].text(0, -0.95, "o: towards viewer, x: away", ha="center", fontsize=8)
axes[0].text(0, -0.95, r"model $\omega_3/\omega_1$ = " + f"{wa / ws:.3f}", ha="center", fontsize=8)
fig.tight_layout()
