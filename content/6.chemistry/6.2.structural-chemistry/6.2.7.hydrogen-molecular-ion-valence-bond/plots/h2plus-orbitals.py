"""Exact 1sigma_g and 1sigma_u orbitals of H2+ at R = 2 a0: contour maps and the density along the bond axis."""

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


R = 2.0
res = h2plus_exact(R, vectors=True)


def orbital(name, x, z):
    """Evaluate the orbital at points (x, z) of the xz plane (nuclei at z = -R/2 and z = +R/2)."""
    e, v, ls, c = res[name]
    ra = np.hypot(x, z + R / 2)
    rb = np.hypot(x, z - R / 2)
    mu = (ra + rb) / R
    nu = (ra - rb) / R
    tt = 2 * c * (mu - 1)
    nmu = len(v) // len(ls)
    psi = np.zeros_like(x)
    for i in range(nmu):
        fm = laguerre.lagval(tt, np.eye(nmu)[i]) * np.exp(-tt / 2)
        for k, l in enumerate(ls):
            psi = psi + v[i * len(ls) + k] * fm * eval_legendre(l, nu) * np.sqrt((2 * l + 1) / 2)
    return psi


# normalize on a grid (cylindrical symmetry: dV = 2 pi x dx dz); fix the sign at nucleus A
xs = np.linspace(1e-3, 7, 300)
zs = np.linspace(-8, 8, 500)
Xg, Zg = np.meshgrid(xs, zs)
dx, dz = xs[1] - xs[0], zs[1] - zs[0]
scale = {}
for name in ("g", "u"):
    p = orbital(name, Xg, Zg)
    sign = np.sign(orbital(name, np.array([0.05]), np.array([-R / 2]))[0])
    scale[name] = sign / np.sqrt(np.sum(p**2 * 2 * np.pi * Xg) * dx * dz)

fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.9), gridspec_kw=dict(width_ratios=[1, 1, 1.15]))
x = np.linspace(-3, 3, 241)
z = np.linspace(-3.5, 3.5, 281)
Xp, Zp = np.meshgrid(x, z)
levels = np.array([0.02, 0.05, 0.1, 0.2, 0.3, 0.45])
for ax, name, title in ((axes[0], "g", r"$1\sigma_{\mathrm{g}}$"), (axes[1], "u", r"$1\sigma_{\mathrm{u}}$")):
    p = orbital(name, np.abs(Xp), Zp) * scale[name]
    ax.contour(Zp, Xp, p, levels=levels, colors="C0", linewidths=1)
    ax.contour(Zp, Xp, p, levels=-levels[::-1], colors="C3", linewidths=1, linestyles="solid")
    if name == "u":
        ax.axvline(0, color="0.5", lw=0.8, ls="--")
    ax.plot([-R / 2, R / 2], [0, 0], "o", color="black", ms=4)
    ax.set_aspect("equal")
    ax.set_title(title + r" at $R = 2\,a_0$ (blue +, red $-$)", fontsize=10)
    ax.set_xlabel(r"$z/a_0$")
    ax.set_ylabel(r"$x/a_0$")

# density along the bond axis compared with the superposition of two atomic 1s densities
zz = np.linspace(-3.5, 3.5, 701)
xx = np.full_like(zz, 1e-4)
rho_at = (np.exp(-2 * np.abs(zz + R / 2)) + np.exp(-2 * np.abs(zz - R / 2))) / (2 * np.pi)
ax = axes[2]
for name, col, lab in (("g", "C0", r"$1\sigma_{\mathrm{g}}$"), ("u", "C3", r"$1\sigma_{\mathrm{u}}$")):
    ax.plot(zz, (orbital(name, xx, zz) * scale[name]) ** 2, color=col, lw=1.8, label=lab)
ax.plot(zz, rho_at, color="0.45", lw=1.4, ls="--", label=r"$(\rho_{\mathrm{A}} + \rho_{\mathrm{B}})/2$ (atoms)")
ax.set_xlabel(r"$z/a_0$ (on the bond axis)")
ax.set_ylabel(r"electron density $/a_0^{-3}$")
ax.set_ylim(0, 0.55)
ax.legend(frameon=False)
fig.tight_layout()
