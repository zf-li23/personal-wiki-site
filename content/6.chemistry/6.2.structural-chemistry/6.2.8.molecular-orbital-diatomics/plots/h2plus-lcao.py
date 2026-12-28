"""H2+ potential energy curves: minimal LCAO (two hydrogen 1s orbitals, analytic integrals) compared with the exact solution."""

import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial import laguerre, legendre
from scipy.linalg import eigh
from scipy.special import eval_legendre


def h2plus_exact(R, nmu=22, nnu=10, vectors=False):
    """Exact (Born-Oppenheimer) H2+ electronic states in prolate spheroidal coordinates.

    psi(mu, nu) is expanded in Laguerre functions of mu - 1 times normalized Legendre
    polynomials of nu; multiplying H psi = E psi by (mu^2 - nu^2) removes the Coulomb
    singularities and leaves a generalized symmetric eigenproblem. Atomic units.
    Returns the lowest sigma_g and sigma_u electronic energies (and coefficients).
    """
    c = max(0.6, 0.9 * R)
    t, w = laguerre.laggauss(120)
    mu = 1 + t / (2 * c)
    eye = np.eye(nmu)
    lag = np.array([laguerre.lagval(t, eye[n]) for n in range(nmu)])
    dlag = np.array([laguerre.lagval(t, laguerre.lagder(eye[n])) for n in range(nmu)])
    phi = lag * np.exp(-t / 2)
    dphi = (2 * c * dlag - c * lag) * np.exp(-t / 2)
    wt = w * np.exp(t) / (2 * c)
    M = (phi * wt) @ phi.T
    X = (phi * wt * mu) @ phi.T
    X2 = (phi * wt * mu**2) @ phi.T
    T = (dphi * wt * (mu**2 - 1)) @ dphi.T
    s, ws = legendre.leggauss(40)
    P = np.array([eval_legendre(l, s) * np.sqrt((2 * l + 1) / 2) for l in range(nnu)])
    Tn = np.diag([l * (l + 1.0) for l in range(nnu)])
    Y = (P * ws * s**2) @ P.T
    In = np.eye(nnu)
    A = (2 / R**2) * (np.kron(T, In) + np.kron(M, Tn)) - (4 / R) * np.kron(X, In)
    B = np.kron(X2, In) - np.kron(M, Y)
    out = {}
    for name, ls in (("g", range(0, nnu, 2)), ("u", range(1, nnu, 2))):
        idx = [i * nnu + l for i in range(nmu) for l in ls]
        e, v = eigh(A[np.ix_(idx, idx)], B[np.ix_(idx, idx)], subset_by_index=[0, 0])
        out[name] = (e[0], v[:, 0], list(ls), c) if vectors else e[0]
    return out


EH = 27.211386
R = np.linspace(0.8, 8, 60)
S = np.exp(-R) * (1 + R + R**2 / 3)
jp = 1 / R - np.exp(-2 * R) * (1 + 1 / R)   # <A|1/r_B|A>
kp = np.exp(-R) * (1 + R)                    # <A|1/r_A|B>
E_plus = -jp - (kp - jp * S) / (1 + S) + 1 / R    # relative to E_1s = -1/2
E_minus = -jp + (kp - jp * S) / (1 - S) + 1 / R
ex = [h2plus_exact(r) for r in R]
Eg = np.array([e["g"] for e in ex]) + 1 / R + 0.5
Eu = np.array([e["u"] for e in ex]) + 1 / R + 0.5

fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.plot(R, Eg * EH, color="C0", lw=2, label=r"exact $1\sigma_{\mathrm{g}}$")
ax.plot(R, Eu * EH, color="C3", lw=2, label=r"exact $1\sigma_{\mathrm{u}}$")
ax.plot(R, E_plus * EH, color="C0", lw=1.6, ls="--", label=r"LCAO $\psi_+$")
ax.plot(R, E_minus * EH, color="C3", lw=1.6, ls="--", label=r"LCAO $\psi_-$")
ax.axhline(0, color="0.5", lw=0.8, ls=":")
ax.set_xlim(0.8, 8)
ax.set_ylim(-3.5, 6)
ax.set_xlabel(r"$R/a_0$")
ax.set_ylabel(r"$E/\mathrm{eV}$ (zero: H(1s) + H$^+$)")
ax.legend(frameon=False, ncol=2)
fig.tight_layout()
