"""Kinetic and potential energy of exact H2+ (1sigma_g) relative to H(1s) + H+, obtained from E(R) with the molecular virial theorem."""

import matplotlib.pyplot as plt
import numpy as np
from numpy.polynomial import laguerre, legendre
from scipy.linalg import eigh
from scipy.interpolate import CubicSpline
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
R = np.linspace(1.0, 9.0, 81)
E = np.array([h2plus_exact(r)["g"] + 1 / r for r in R])
dE = CubicSpline(R, E)(R, 1)
T = -E - R * dE  # from 2<T> + <V> = -R dE/dR and <T> + <V> = E
V = 2 * E + R * dE
dEt, dT, dV = (E + 0.5) * EH, (T - 0.5) * EH, (V + 1.0) * EH

fig, ax = plt.subplots(figsize=(6.4, 4.2))
ax.plot(R, dEt, color="black", lw=2, label=r"$\Delta E$")
ax.plot(R, dT, color="C0", lw=1.8, label=r"$\Delta\langle \hat T\rangle$ (kinetic)")
ax.plot(R, dV, color="C3", lw=1.8, label=r"$\Delta\langle \hat V\rangle$ (potential, incl. $1/R$)")
ax.axhline(0, color="0.5", lw=0.8, ls=":")
ax.axvline(2.0, color="0.6", lw=0.8, ls="--")
ax.text(2.08, -9.3, r"$R_{\mathrm{e}}$", fontsize=9)
ax.set_xlim(1, 9)
ax.set_ylim(-10, 10)
ax.set_xlabel(r"$R/a_0$")
ax.set_ylabel("energy change / eV")
ax.legend(frameon=False, loc="upper right")
fig.tight_layout()
