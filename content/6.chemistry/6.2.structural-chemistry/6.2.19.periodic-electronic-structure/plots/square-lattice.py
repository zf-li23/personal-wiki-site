"""Square lattice of H 1s orbitals: E(k) = alpha + 2 beta (cos kx a + cos ky a) over the Brillouin zone
with the half-filling Fermi surface, the band along Gamma-X-M-Gamma, and the density of states."""

import numpy as np
import matplotlib.pyplot as plt

beta = -1.0
fig, axes = plt.subplots(1, 3, figsize=(13, 4.3), gridspec_kw=dict(width_ratios=[1.1, 1.2, 0.8]))

ax = axes[0]
k = np.linspace(-np.pi, np.pi, 301)
KX, KY = np.meshgrid(k, k)
E = 2 * beta * (np.cos(KX) + np.cos(KY))
cs = ax.contourf(KX, KY, E, levels=17, cmap="RdBu_r")
ax.contour(KX, KY, E, levels=[0], colors="C4", linewidths=2.5)
cb = fig.colorbar(cs, ax=ax, shrink=0.85)
cb.set_label(r"$(E-\alpha)/|\beta|$")
path = np.array([[0, 0], [np.pi, 0], [np.pi, np.pi], [0, 0]])
ax.plot(path[:, 0], path[:, 1], color="C2", lw=2)
for (x, y), lab, off in [((0, 0), r"$\Gamma$", (-0.45, -0.45)), ((np.pi, 0), "X", (-0.45, 0.2)), ((np.pi, np.pi), "M", (-0.5, -0.45))]:
    ax.plot(x, y, "o", color="C2")
    ax.text(x + off[0], y + off[1], lab, fontsize=12, color="#1f2937")
ax.set_xticks([-np.pi, 0, np.pi], [r"$-\pi/a$", "$0$", r"$\pi/a$"])
ax.set_yticks([-np.pi, 0, np.pi], [r"$-\pi/a$", "$0$", r"$\pi/a$"])
ax.set_xlabel("$k_x$")
ax.set_ylabel("$k_y$")
ax.set_aspect("equal")
ax.set_title("(a) $E(\\mathbf{k})$ and Fermi surface (purple)", fontsize=11)

ax = axes[1]
t = np.linspace(0, 1, 100)
seg = [np.column_stack([np.pi * t, 0 * t]), np.column_stack([np.pi + 0 * t, np.pi * t]), np.column_stack([np.pi * (1 - t), np.pi * (1 - t)])]
lens = [np.pi, np.pi, np.pi * np.sqrt(2)]
x0 = 0
ticks = [0]
for s, L in zip(seg, lens):
    x = x0 + L * t
    ax.plot(x, 2 * beta * (np.cos(s[:, 0]) + np.cos(s[:, 1])), color="C0", lw=2)
    x0 += L
    ticks.append(x0)
for xv in ticks:
    ax.axvline(xv, color="0.6", lw=0.7)
ax.axhline(0, color="C3", ls="--", lw=1.2)
ax.text(ticks[-1] - 0.1, 0.15, r"$E_{\mathrm{F}}$ (half filled)", color="C3", ha="right", fontsize=9)
ax.set_xticks(ticks, [r"$\Gamma$", "X", "M", r"$\Gamma$"])
ax.set_xlim(0, ticks[-1])
ax.set_ylabel(r"$(E-\alpha)/|\beta|$")
ax.set_title("(b) band along the symmetry path", fontsize=11)

ax = axes[2]
kk = np.random.uniform(-np.pi, np.pi, (400000, 2))
Es = 2 * beta * (np.cos(kk[:, 0]) + np.cos(kk[:, 1]))
hist, edges = np.histogram(Es, bins=160, range=(-4, 4), density=True)
mid = (edges[:-1] + edges[1:]) / 2
ax.plot(hist, mid, color="C0", lw=1.5)
ax.fill_betweenx(mid[mid <= 0], 0, hist[mid <= 0], color="C0", alpha=0.3)
ax.axhline(0, color="C3", ls="--", lw=1.2)
ax.set_ylim(-4.3, 4.3)
ax.set_xlim(0, hist.max() * 1.1)
ax.set_xlabel(r"DOS $\rho(E)$")
ax.set_title("(c) DOS (width $8|\\beta|$)", fontsize=11)
fig.tight_layout()
