"""Triplet states of a d2 ion in an octahedral field (Tanabe-Sugano form).

Energies in units of B relative to the 3T1g(F) ground state, Dq = Delta_o/10.
The two 3T1g states come from a 2x2 ligand-field matrix (weak-field basis
3F, 3P); 3T2g and 3A2g are single states."""

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 40, 401)          # Delta_o / B
B = 1.0
Dq = x / 10.0
t1 = np.empty((2, x.size))
for k, d in enumerate(Dq):
    m = np.array([[-8 * B - 6 * d, 4 * d], [4 * d, 7 * B]])
    t1[:, k] = np.linalg.eigvalsh(m)
t2 = -8 * B + 2 * Dq
a2 = -8 * B + 12 * Dq
ground = t1[0]

fig, ax = plt.subplots(figsize=(6.6, 5.4))
curves = [
    (t1[0] - ground, r"$^3T_{1\mathrm{g}}$(F)", "C0"),
    (t2 - ground, r"$^3T_{2\mathrm{g}}$", "C1"),
    (t1[1] - ground, r"$^3T_{1\mathrm{g}}$(P)", "C2"),
    (a2 - ground, r"$^3A_{2\mathrm{g}}$", "C3"),
]
for y, lab, col in curves:
    ax.plot(x, y, color=col, lw=2)
    ax.text(x[-1] + 0.6, y[-1], lab, color=col, va="center", fontsize=10)
ax.text(0.5, 15 + 1.2, r"$^3$P", fontsize=10)
ax.text(0.5, 1.2, r"$^3$F", fontsize=10)
ax.text(30, 4, r"$t_{2\mathrm{g}}^2$", fontsize=10, color="C0")
ax.text(25, 28, r"$t_{2\mathrm{g}}^1e_{\mathrm{g}}^1$", fontsize=10, color="0.3")
ax.text(22, 55, r"$e_{\mathrm{g}}^2$", fontsize=10, color="C3")
ax.set_xlim(0, 47)
ax.set_ylim(-2, 88)
ax.set_xlabel(r"$\Delta_{\mathrm{o}}/B$")
ax.set_ylabel(r"$E/B$ (relative to ground state)")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
