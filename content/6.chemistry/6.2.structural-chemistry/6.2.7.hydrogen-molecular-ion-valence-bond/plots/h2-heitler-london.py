"""Heitler-London potential energy curves of H2 (hydrogen 1s basis): singlet ground state, triplet, and the quasi-classical state."""

import matplotlib.pyplot as plt
import numpy as np
from scipy.special import expi

def integrals(R):
    """Integrals over hydrogen 1s orbitals (exponent 1) a distance R apart, atomic units.

    S overlap; jp = <A|1/r_B|A>; kp = <A|1/r_A|B>; two-electron integrals (chemists' notation)
    m = (AA|AA), j = (AA|BB), l = (AA|AB), k = (AB|AB) (Sugiura's formula for k).
    """
    S = np.exp(-R) * (1 + R + R**2 / 3)
    Sp = np.exp(R) * (1 - R + R**2 / 3)
    jp = 1 / R - np.exp(-2 * R) * (1 + 1 / R)
    kp = np.exp(-R) * (1 + R)
    m = 5 / 8
    j = 1 / R - np.exp(-2 * R) * (1 / R + 11 / 8 + 3 * R / 4 + R**2 / 6)
    l = np.exp(-R) * (R + 1 / 8 + 5 / (16 * R)) - np.exp(-3 * R) * (1 / 8 + 5 / (16 * R))
    k = (-np.exp(-2 * R) * (-25 / 8 + 23 * R / 4 + 3 * R**2 + R**3 / 3)
         + (6 / R) * (S**2 * (np.euler_gamma + np.log(R)) + Sp**2 * expi(-4 * R) - 2 * S * Sp * expi(-2 * R))) / 5
    return S, jp, kp, m, j, l, k

EH = 27.211386
R = np.linspace(0.7, 6, 300)
S, jp, kp, m, j, l, k = integrals(R)
hAA = -0.5 - jp          # <A|h|A>, h = -nabla^2/2 - 1/r_A - 1/r_B
hAB = -0.5 * S - kp      # <A|h|B>
Q = 2 * hAA + j          # <A Bbar|H|A Bbar>
K = k + 2 * S * hAB      # <A Bbar|H|B Abar>
curves = {
    "singlet": (Q + K) / (1 + S**2) + 1 / R,
    "triplet": (Q - K) / (1 - S**2) + 1 / R,
    "qc": Q + 1 / R,
}

fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.plot(R, (curves["singlet"] + 1) * EH, color="C0", lw=2, label=r"$\Psi_{\mathrm{HL}}$, singlet $^1\Sigma_{\mathrm{g}}^+$")
ax.plot(R, (curves["triplet"] + 1) * EH, color="C3", lw=2, label=r"$\Psi_{\mathrm{T}}$, triplet $^3\Sigma_{\mathrm{u}}^+$")
ax.plot(R, (curves["qc"] + 1) * EH, color="C2", lw=1.6, ls="--", label=r"quasi-classical $\Psi_{\mathrm{QC}}$")
ax.plot([1.401], [-4.747], "o", color="black", ms=5, label=r"accurate minimum ($R_{\mathrm{e}} = 1.40\,a_0$, $D_{\mathrm{e}} = 4.75$ eV)")
ax.axhline(0, color="0.5", lw=0.8, ls=":")
ax.text(5.9, 0.2, "2 H(1s)", ha="right", va="bottom", fontsize=9)
ax.set_xlim(0.7, 6)
ax.set_ylim(-5.5, 6)
ax.set_xlabel(r"$R/a_0$")
ax.set_ylabel(r"$E/\mathrm{eV}$")
ax.legend(frameon=False, fontsize=8.5, loc="upper right")
fig.tight_layout()
