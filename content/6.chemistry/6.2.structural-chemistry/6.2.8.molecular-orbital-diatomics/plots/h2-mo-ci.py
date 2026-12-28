"""H2 potential energy curves in a minimal basis of hydrogen 1s orbitals: single-determinant MO, Heitler-London VB, and two-configuration CI."""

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


def energies(R):
    S, jp, kp, m, j, l, k = integrals(R)
    hAA, hAB = -0.5 - jp, -0.5 * S - kp
    h = np.array([[hAA, hAB], [hAB, hAA]])
    G = np.empty((2, 2, 2, 2))  # (ab|cd) over A = 0, B = 1
    for a, b, c, d in np.ndindex(2, 2, 2, 2):
        if a == b and c == d:
            G[a, b, c, d] = m if a == c else j
        elif a != b and c != d:
            G[a, b, c, d] = k
        else:
            G[a, b, c, d] = l
    C = np.array([[1, 1], [1, -1]]) / np.sqrt([2 + 2 * S, 2 - 2 * S])   # columns: psi_+, psi_-
    hm = C.T @ h @ C
    Gm = np.einsum("ap,bq,cr,ds,abcd->pqrs", C, C, C, C, G)
    e_mo = 2 * hm[0, 0] + Gm[0, 0, 0, 0]
    H = np.array([[e_mo, Gm[0, 1, 0, 1]], [Gm[0, 1, 0, 1], 2 * hm[1, 1] + Gm[1, 1, 1, 1]]])
    e_ci = np.linalg.eigvalsh(H)[0]
    e_hl = (2 * hAA + j + k + 2 * S * hAB) / (1 + S**2)
    return e_mo + 1 / R, e_hl + 1 / R, e_ci + 1 / R


EH = 27.211386
R = np.linspace(0.7, 8, 200)
mo, hl, ci = np.array([energies(r) for r in R]).T
fig, ax = plt.subplots(figsize=(6.6, 4.4))
ax.plot(R, (mo + 1) * EH, color="C3", lw=2, label=r"MO: $\Psi_1 = |\psi_+\bar\psi_+|$")
ax.plot(R, (hl + 1) * EH, color="C2", lw=1.6, ls="--", label=r"VB: $\Psi_{\mathrm{HL}}$")
ax.plot(R, (ci + 1) * EH, color="C0", lw=2, label=r"CI: $c_1\Psi_1 + c_4\Psi_4$ (= VB + ionic)")
ax.plot([1.401], [-4.747], "o", color="black", ms=5, label="accurate minimum")
ax.axhline(0, color="0.5", lw=0.8, ls=":")
ax.axhline(0.3125 * EH, color="C3", lw=0.8, ls=":")
ax.text(7.9, 0.3125 * EH + 0.2, "MO limit: half covalent, half ionic", ha="right", va="bottom", fontsize=8.5, color="C3")
ax.text(7.9, 0.2, "2 H(1s)", ha="right", va="bottom", fontsize=8.5)
ax.set_xlim(0.7, 8)
ax.set_ylim(-5.5, 10)
ax.set_xlabel(r"$R/a_0$")
ax.set_ylabel(r"$E/\mathrm{eV}$")
ax.legend(frameon=False, fontsize=8.5, loc="center right")
fig.tight_layout()
