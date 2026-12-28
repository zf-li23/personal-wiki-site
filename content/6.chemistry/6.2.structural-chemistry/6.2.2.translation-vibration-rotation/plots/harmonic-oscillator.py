"""Harmonic oscillator: eigenfunctions in the potential with classically forbidden regions, and the forbidden-region probability versus v."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.special import eval_hermite, factorial

y = np.linspace(-5, 5, 1500)  # y = (mu omega / hbar)^(1/2) x


def psi(v, y):
    norm = 1 / np.sqrt(2.0**v * factorial(v) * np.sqrt(np.pi))
    return norm * eval_hermite(v, y) * np.exp(-y**2 / 2)


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6))
ax1.plot(y, y**2 / 2, color="0.4", lw=1.2)
for v in range(5):
    E = v + 0.5
    a = np.sqrt(2 * v + 1)  # classical turning point
    ax1.plot([-a, a], [E, E], color="0.6", lw=0.6, ls=":")
    w = psi(v, y)
    ax1.plot(y, E + 0.7 * w, color=f"C{v}", lw=1.5)
    out = np.abs(y) > a
    ax1.fill_between(y, E, E + 0.7 * w, where=out, color=f"C{v}", alpha=0.3, lw=0)
    ax1.text(4.1, E, f"v = {v}", va="center", fontsize=9)
ax1.set_xlim(-4.6, 5.0)
ax1.set_ylim(0, 5.6)
ax1.set_xlabel(r"$y = (\mu\omega/\hbar)^{1/2}\,x$")
ax1.set_ylabel(r"$E\,/\,\hbar\omega$")
ax1.set_title(r"$\psi_v$ at $E_v = (v + 1/2)\hbar\omega$ (shaded: $V > E$)")

vs = np.arange(0, 21)
p_out = []
for v in vs:
    a = np.sqrt(2 * v + 1)
    inside = quad(lambda t: psi(v, t) ** 2, -a, a, limit=200)[0]
    p_out.append(1 - inside)
ax2.plot(vs, p_out, "o-", color="C0", ms=4)
ax2.set_xlabel("v")
ax2.set_ylabel("probability outside the turning points")
ax2.set_xlim(-0.5, 20.5)
ax2.set_ylim(0, 0.17)
ax2.set_title("Tunneling into the classically forbidden region")
fig.tight_layout()
