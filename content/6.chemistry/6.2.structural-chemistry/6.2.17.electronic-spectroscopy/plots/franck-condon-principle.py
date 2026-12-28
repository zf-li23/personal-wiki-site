"""Franck-Condon principle: vertical transition between two displaced potential curves, with vibrational wavefunctions."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh_tridiagonal

# dimensionless units: lengths in units of (hbar/mu omega)^(1/2), energies in hbar*omega
x = np.linspace(-4, 12, 4000)
dx = x[1] - x[0]


def eigen(V, n):
    """Lowest n eigenpairs of -1/2 d2/dx2 + V on the grid (finite differences)."""
    main = 1.0 / dx**2 + V
    off = -0.5 / dx**2 * np.ones(len(x) - 1)
    E, U = eigh_tridiagonal(main, off, select="i", select_range=(0, n - 1))
    return E, U / np.sqrt(dx)


V0 = 0.5 * x**2
De, a, R1, T1 = 18.0, 0.16, 2.6, 22.0
V1 = T1 + De * (1 - np.exp(-a * (x - R1))) ** 2
E0, U0 = eigen(V0, 1)
E1, U1 = eigen(V1, 16)
S = U1.T @ U0[:, 0] * dx
best = int(np.argmax(S**2))

fig, ax = plt.subplots(figsize=(7, 5.2))
ax.plot(x, V0, color="C0", lw=2)
ax.plot(x, V1, color="C3", lw=2)
psi0 = U0[:, 0] * np.sign(U0[np.argmax(np.abs(U0[:, 0])), 0])
ax.fill_between(x, E0[0], E0[0] + 1.6 * psi0, color="C0", alpha=0.35, lw=0)
ax.plot([-1.2, 1.2], [E0[0], E0[0]], color="C0", lw=0.8)
for v in range(12):
    left = x[np.argmax(V1 < E1[v])]
    right = x[len(x) - 1 - np.argmax((V1 < E1[v])[::-1])]
    ax.plot([left, right], [E1[v], E1[v]], color="C3", lw=0.6, alpha=0.7)
psi = U1[:, best]
psi = psi * np.sign(psi[np.argmin(np.abs(x))] if abs(psi[np.argmin(np.abs(x))]) > 1e-3 else 1)
ax.fill_between(x, E1[best], E1[best] + 1.6 * psi, color="C3", alpha=0.35, lw=0)
ax.annotate("", xy=(0, E1[best]), xytext=(0, E0[0]),
            arrowprops=dict(arrowstyle="-|>", color="k", lw=1.8))
ax.text(0.2, (E0[0] + E1[best]) / 2, "vertical\ntransition", fontsize=9)
ax.axvline(0, color="0.6", lw=0.6, ls=":")
ax.axvline(R1, color="0.6", lw=0.6, ls=":")
ax.text(0, -1.4, r"$R_{\mathrm{e}}''$", ha="center", fontsize=10)
ax.text(R1, -1.4, r"$R_{\mathrm{e}}'$", ha="center", fontsize=10)
ax.text(7.5, T1 + De + 0.6, "excited state", color="C3", fontsize=10)
ax.text(3.2, 7, "ground state", color="C0", fontsize=10)
ax.text(-3.8, E1[best] + 0.5, f"v' = {best}", color="C3", fontsize=9)
ax.text(-3.8, E0[0] + 0.5, "v'' = 0", color="C0", fontsize=9)
ax.set_xlim(-4, 11)
ax.set_ylim(-2, 43)
ax.set_xlabel(r"nuclear separation $R$")
ax.set_ylabel("energy")
ax.set_xticks([])
ax.set_yticks([])
ax.set_title("Franck-Condon principle")
fig.tight_layout()
