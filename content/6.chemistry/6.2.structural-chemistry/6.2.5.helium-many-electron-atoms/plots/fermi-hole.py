"""Two particles in a 1D box occupying orbitals a (n=1) and b (n=2): |Psi_+|^2 vs |Psi_-|^2."""

import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 1, 401)
X1, X2 = np.meshgrid(x, x, indexing="ij")


def a(q):
    return np.sqrt(2) * np.sin(np.pi * q)


def b(q):
    return np.sqrt(2) * np.sin(2 * np.pi * q)


def psi(x1, x2, sign):
    return (a(x1) * b(x2) + sign * b(x1) * a(x2)) / np.sqrt(2)


fig, axes = plt.subplots(1, 3, figsize=(12, 3.9), layout="constrained",
                         gridspec_kw=dict(width_ratios=[1, 1, 1.25]))
vmax = 4.5
for ax, sign, title in ((axes[0], 1, r"$|\Psi_+|^2$ (symmetric)"),
                        (axes[1], -1, r"$|\Psi_-|^2$ (antisymmetric)")):
    im = ax.imshow(psi(X1, X2, sign).T ** 2, origin="lower", extent=(0, 1, 0, 1),
                   cmap="viridis", vmin=0, vmax=vmax)
    ax.plot([0, 1], [0, 1], color="w", lw=0.8, ls="--")
    ax.set_xlabel(r"$x_1\,/\,L$")
    ax.set_ylabel(r"$x_2\,/\,L$")
    ax.set_title(title)
fig.colorbar(im, ax=axes[:2], shrink=0.85)

# probability density of the interparticle distance d = |x1 - x2|
ax = axes[2]
d = np.linspace(0, 1, 201)
t = np.linspace(0, 1, 2001)
for sign, name, c in ((1, r"$\Psi_+$", "C1"), (-1, r"$\Psi_-$", "C0")):
    f = []
    for di in d:
        s = t[t <= 1 - di]
        f.append(2 * np.trapezoid(psi(s, s + di, sign) ** 2, s) if s.size > 1 else 0.0)
    ax.plot(d, f, color=c, lw=1.8, label=name)
ax.set_xlabel(r"$|x_1 - x_2|\,/\,L$")
ax.set_ylabel("probability density")
ax.set_xlim(0, 1)
ax.set_ylim(bottom=0)
ax.legend()
ax.set_title("interparticle distance")
