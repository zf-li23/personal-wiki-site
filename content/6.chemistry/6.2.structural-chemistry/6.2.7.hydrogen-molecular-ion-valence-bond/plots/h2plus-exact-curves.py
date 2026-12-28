"""Exact Born-Oppenheimer potential energy curves of H2+: the bonding 1sigma_g and the repulsive 1sigma_u state."""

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


EH = 27.211386  # eV per hartree
R = np.linspace(0.8, 10, 70)
Eg, Eu = [], []
for r in R:
    e = h2plus_exact(r)
    Eg.append(e["g"] + 1 / r + 0.5)  # zero of energy: H(1s) + H+
    Eu.append(e["u"] + 1 / r + 0.5)
Eg, Eu = np.array(Eg) * EH, np.array(Eu) * EH

fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.plot(R, Eg, color="C0", lw=2, label=r"$1\sigma_{\mathrm{g}}$ (bonding)")
ax.plot(R, Eu, color="C3", lw=2, label=r"$1\sigma_{\mathrm{u}}$ (antibonding)")
ax.axhline(0, color="0.5", lw=0.8, ls=":")
i = np.argmin(Eg)
ax.annotate(r"$R_{\mathrm{e}} = 2.00\,a_0$ (106 pm)" "\n" r"$D_{\mathrm{e}} = 2.79$ eV",
            xy=(R[i], Eg[i]), xytext=(3.6, -2.6), arrowprops=dict(arrowstyle="->", color="0.4"))
ax.text(9.8, 0.25, r"H(1s) + H$^+$", ha="right", va="bottom", fontsize=9)
ax.set_xlim(0.8, 10)
ax.set_ylim(-3.5, 5)
ax.set_xlabel(r"$R/a_0$")
ax.set_ylabel(r"$E/\mathrm{eV}$")
ax.legend(frameon=False)
fig.tight_layout()
