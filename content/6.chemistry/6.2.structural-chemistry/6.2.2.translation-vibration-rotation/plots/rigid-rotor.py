"""Rigid rotor: energy ladder with degeneracies, and polar surfaces of |Y_J^M|^2 for J = 0, 1, 2."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.special import sph_harm_y

# Figure 1: energy ladder
fig1, ax = plt.subplots(figsize=(5.6, 4.8))
for J in range(6):
    E = J * (J + 1)
    g = 2 * J + 1
    ax.plot([0, 1], [E, E], color="C0", lw=2)
    ax.text(1.08, E, f"J = {J},  g = {g}", va="center", fontsize=9)
    if J > 0:
        Ep = (J - 1) * J
        ax.annotate("", xy=(0.25 + 0.08 * J, E), xytext=(0.25 + 0.08 * J, Ep),
                    arrowprops=dict(arrowstyle="<->", color="0.5", lw=0.8))
        ax.text(0.27 + 0.08 * J, (E + Ep) / 2, f"{2 * J}", fontsize=8, color="0.4", va="center")
ax.set_xlim(-0.1, 1.9)
ax.set_ylim(-1.5, 32)
ax.set_xticks([])
ax.set_ylabel(r"$E_J\,/\,(\hbar^2/2I) = J(J+1)$")
ax.set_title(r"Rigid rotor levels (arrows: spacing $2J$ in $\hbar^2/2I$)")
fig1.tight_layout()

# Figure 2: |Y_J^M|^2 as polar surfaces
theta = np.linspace(0, np.pi, 70)
phi = np.linspace(0, 2 * np.pi, 90)
TH, PH = np.meshgrid(theta, phi)
cases = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)]
fig2 = plt.figure(figsize=(10.5, 6.6))
for k, (J, M) in enumerate(cases):
    ax = fig2.add_subplot(2, 3, k + 1, projection="3d")
    r = np.abs(sph_harm_y(J, M, TH, PH)) ** 2
    X = r * np.sin(TH) * np.cos(PH)
    Y = r * np.sin(TH) * np.sin(PH)
    Z = r * np.cos(TH)
    ax.plot_surface(X, Y, Z, color=f"C{J}", rstride=2, cstride=2, linewidth=0, alpha=0.85, shade=True)
    lim = 0.42
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_zlim(-lim, lim)
    ax.set_box_aspect((1, 1, 1))
    ax.plot([0, 0], [0, 0], [-lim, lim], color="0.4", lw=0.8)
    ax.set_axis_off()
    ax.set_title(rf"$|Y_{J}^{{{M}}}|^2$", fontsize=11)
fig2.tight_layout()
