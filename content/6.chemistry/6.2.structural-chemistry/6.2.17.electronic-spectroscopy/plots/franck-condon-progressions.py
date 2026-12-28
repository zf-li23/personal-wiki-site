"""Franck-Condon factors |S(v', 0)|^2 for three displacements of a Morse upper state, including its continuum."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import eigh_tridiagonal

x = np.linspace(-5, 30, 2000)
dx = x[1] - x[0]


def spectrum(V, n):
    main = 1.0 / dx**2 + V
    off = -0.5 / dx**2 * np.ones(len(x) - 1)
    E, U = eigh_tridiagonal(main, off, select="i", select_range=(0, n - 1))
    return E, U / np.sqrt(dx)


V0 = 0.5 * x**2
E0, U0 = spectrum(V0, 1)
De, a = 14.0, 0.18
cases = [(0.2, "(a) small displacement"), (2.7, "(b) moderate displacement"),
         (4.3, "(c) large displacement")]
fig, axes = plt.subplots(1, 3, figsize=(12, 3.8))
for ax, (R1, title) in zip(axes, cases):
    V1 = De * (1 - np.exp(-a * (x - R1))) ** 2
    E1, U1 = spectrum(V1, 220)
    F = (U1.T @ U0[:, 0] * dx) ** 2
    bound = E1 < De
    ax.vlines(E1[bound], 0, F[bound], color="C3", lw=1.6)
    cont = ~bound & (E1 < 40)
    if cont.any():
        # continuum: discretized box states shown as a density per unit energy (hbar omega'')
        Ec = E1[cont]
        ax.fill_between(Ec, 0, F[cont] / np.gradient(Ec), color="C3", alpha=0.35, lw=0,
                        label="continuum (per unit energy)")
        ax.legend(fontsize=7, loc="upper right")
    ax.axvline(De, color="0.5", lw=0.8, ls="--")
    top = max(F[bound].max(), 0.2)
    ax.set_ylim(0, 1.15 * top)
    ax.text(De + 0.3, 0.75 * top, "dissociation\nlimit", fontsize=8, color="0.4", va="top")
    ax.set_title(title, fontsize=10)
    ax.set_xlabel(r"upper-state energy $E'$ (units of $\hbar\omega''$)")
    ax.set_xlim(-0.5, 32)
    ax.set_ylabel(r"$|S(v', 0)|^2$")
fig.tight_layout()
