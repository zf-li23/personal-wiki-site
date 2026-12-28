"""Particle in a one-dimensional box: eigenfunctions and probability densities for n = 1 to 4, drawn at their energies."""

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 800)  # x / L


def psi(n, x):
    return np.sqrt(2) * np.sin(n * np.pi * x)


fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), sharey=True)
for ax, square, title in [(axes[0], False, r"$\psi_n(x)$"), (axes[1], True, r"$|\psi_n(x)|^2$")]:
    for n in range(1, 5):
        E = n**2
        y = psi(n, x) ** 2 if square else psi(n, x)
        ax.axhline(E, color="0.6", lw=0.6, ls=":")
        ax.plot(x, E + 1.3 * y, color=f"C{n - 1}", lw=1.6)
        ax.text(1.04, E, f"n = {n}", va="center", fontsize=9)
        if not square:
            # mark the n - 1 interior nodes
            nodes = np.arange(1, n) / n
            ax.plot(nodes, np.full_like(nodes, E), "o", color=f"C{n - 1}", ms=3.5)
    for xw in (0, 1):
        ax.plot([xw, xw], [0, 19.5], color="0.3", lw=2.5)
    ax.plot([0, 1], [0, 0], color="0.3", lw=1)
    ax.set_xlim(-0.05, 1.18)
    ax.set_ylim(-0.5, 19.5)
    ax.set_xlabel("x / L")
    ax.set_title(title + r" drawn at $E_n = n^2 E_1$ (dots: nodes)" if not square else title)
axes[0].set_ylabel(r"$E\,/\,E_1$,  $E_1 = h^2/8mL^2$")
fig.tight_layout()
