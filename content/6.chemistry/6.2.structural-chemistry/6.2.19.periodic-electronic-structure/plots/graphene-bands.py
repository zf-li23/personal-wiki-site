"""pi bands of graphene and h-BN in the Hückel (tight-binding) model:
Brillouin zone, bands along Gamma-M-K-Gamma, and the Dirac cones of graphene."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import RegularPolygon

# lattice vectors at 120 degrees (|a| = 1) and reciprocal vectors b_i . a_j = 2 pi delta_ij
a1 = np.array([1.0, 0.0])
a2 = np.array([-0.5, np.sqrt(3) / 2])
A = np.array([a1, a2])
B = 2 * np.pi * np.linalg.inv(A).T
b1, b2 = B[0], B[1]


def amp2(k):
    """|f(k)|^2 = 3 + 2 cos(k.a1) + 2 cos(k.a2) + 2 cos(k.(a1 + a2))."""
    return 3 + 2 * np.cos(k @ a1) + 2 * np.cos(k @ a2) + 2 * np.cos(k @ (a1 + a2))


G = np.zeros(2)
M = 0.5 * b1
K = (b1 + b2) / 3
assert abs(amp2(K)) < 1e-12 and abs(amp2(M) - 1) < 1e-12 and abs(amp2(G) - 9) < 1e-12

fig = plt.figure(figsize=(13, 4.4))

ax = fig.add_subplot(1, 3, 1)
R = np.linalg.norm(K)
ang0 = np.degrees(np.arctan2(K[1], K[0]))
ax.add_patch(RegularPolygon((0, 0), 6, radius=R, orientation=np.radians(ang0 - 90),
                            fill=False, edgecolor="0.3", lw=1.5))
for p, lab in [(G, r"$\Gamma$"), (M, "M"), (K, "K")]:
    ax.plot(*p, "o", color="C3")
    ax.text(p[0] + 0.15, p[1] + 0.1, lab, fontsize=12)
ax.plot(*np.array([G, M, K, G]).T, color="C3", lw=1.5)
for v, lab in [(b1, r"$\mathbf{b}_1$"), (b2, r"$\mathbf{b}_2$")]:
    ax.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="C0"))
    ax.text(*(v * 1.05), lab, color="C0", fontsize=11)
lim = 1.15 * max(np.linalg.norm(b1), R)
ax.set_xlim(-lim, lim)
ax.set_ylim(-lim, lim)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("(a) Brillouin zone and symmetry path", fontsize=11)

ax = fig.add_subplot(1, 3, 2)
pts = [G, M, K, G]
xs, ys2 = [], []
x0, ticks = 0.0, [0.0]
for p, q in zip(pts[:-1], pts[1:]):
    t = np.linspace(0, 1, 200)
    ks = p + np.outer(t, q - p)
    L = np.linalg.norm(q - p)
    xs.append(x0 + L * t)
    ys2.append(np.array([amp2(k) for k in ks]))
    x0 += L
    ticks.append(x0)
x = np.concatenate(xs)
f = np.sqrt(np.clip(np.concatenate(ys2), 0, None))
dalpha = 1.1  # h-BN: (alpha_N - alpha_B)/2 in units of |beta|
ax.plot(x, f, color="C0", lw=2, label="graphene")
ax.plot(x, -f, color="C0", lw=2)
ax.plot(x, np.sqrt(dalpha**2 + f**2), color="C3", lw=1.5, ls="--", label="h-BN")
ax.plot(x, -np.sqrt(dalpha**2 + f**2), color="C3", lw=1.5, ls="--")
for xv in ticks:
    ax.axvline(xv, color="0.6", lw=0.7)
ax.axhline(0, color="0.4", lw=0.8, ls=":")
ax.set_xticks(ticks, [r"$\Gamma$", "M", "K", r"$\Gamma$"])
ax.set_xlim(0, ticks[-1])
ax.set_ylabel(r"$(E-\bar\alpha)/|\beta|$")
ax.legend(fontsize=9, loc="upper right")
ax.set_title(r"(b) $E = \bar\alpha \pm \sqrt{\delta\alpha^2 + \beta^2 |f(\mathbf{k})|^2}$", fontsize=11)

ax = fig.add_subplot(1, 3, 3, projection="3d")
g = np.linspace(-0.8, 0.8, 81)
KX, KY = np.meshgrid(g, g)
kk = np.stack([K[0] + KX, K[1] + KY], axis=-1)
F = np.sqrt(np.clip(3 + 2 * np.cos(kk @ a1) + 2 * np.cos(kk @ a2) + 2 * np.cos(kk @ (a1 + a2)), 0, None))
ax.plot_surface(KX, KY, F, cmap="Reds", alpha=0.85, linewidth=0, rstride=2, cstride=2)
ax.plot_surface(KX, KY, -F, cmap="Blues_r", alpha=0.85, linewidth=0, rstride=2, cstride=2)
ax.set_xlabel(r"$k_x - K_x$")
ax.set_ylabel(r"$k_y - K_y$")
ax.set_zlabel(r"$E/|\beta|$")
ax.view_init(elev=12, azim=-55)
ax.set_title("(c) Dirac cones at K (graphene)", fontsize=11)
fig.tight_layout()
