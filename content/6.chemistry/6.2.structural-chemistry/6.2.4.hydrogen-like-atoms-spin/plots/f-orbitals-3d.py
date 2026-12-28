"""3D angular surfaces |Y| of the seven real f orbitals (general set), colored by the sign of Y."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

th, ph = np.meshgrid(np.linspace(0, np.pi, 121), np.linspace(0, 2 * np.pi, 241), indexing="ij")
x, y, z = np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)
ORBITALS = [
    ("f$_{z^3}$", np.sqrt(7 / (16 * np.pi)) * z * (5 * z**2 - 3)),
    ("f$_{xz^2}$", np.sqrt(21 / (32 * np.pi)) * x * (5 * z**2 - 1)),
    ("f$_{yz^2}$", np.sqrt(21 / (32 * np.pi)) * y * (5 * z**2 - 1)),
    ("f$_{xyz}$", np.sqrt(105 / (4 * np.pi)) * x * y * z),
    ("f$_{z(x^2-y^2)}$", np.sqrt(105 / (16 * np.pi)) * z * (x**2 - y**2)),
    ("f$_{x(x^2-3y^2)}$", np.sqrt(35 / (32 * np.pi)) * x * (x**2 - 3 * y**2)),
    ("f$_{y(3x^2-y^2)}$", np.sqrt(35 / (32 * np.pi)) * y * (3 * x**2 - y**2)),
]
red, blue = to_rgba("C3", 0.9), to_rgba("C0", 0.9)

fig = plt.figure(figsize=(11, 6))
for k, (name, Y) in enumerate(ORBITALS):
    ax = fig.add_subplot(2, 4, k + 1, projection="3d")
    rr = np.abs(Y)
    colors = np.where((Y >= 0)[..., None], red, blue)
    ax.plot_surface(rr * x, rr * y, rr * z, facecolors=colors, rstride=2, cstride=2,
                    linewidth=0, antialiased=True, shade=True)
    m = 0.62
    for v in ([m, 0, 0], [0, m, 0], [0, 0, m]):
        ax.plot([-v[0], v[0]], [-v[1], v[1]], [-v[2], v[2]], color="0.55", lw=0.7)
    ax.text(m * 1.08, 0, 0, "x", fontsize=8)
    ax.text(0, m * 1.08, 0, "y", fontsize=8)
    ax.text(0, 0, m * 1.08, "z", fontsize=8)
    ax.set_xlim(-m, m); ax.set_ylim(-m, m); ax.set_zlim(-m, m)
    ax.set_box_aspect((1, 1, 1))
    ax.view_init(elev=70 if k >= 5 else 25, azim=35)
    ax.set_axis_off()
    ax.set_title(name, fontsize=11, pad=-6)
fig.subplots_adjust(left=0, right=1, bottom=0, top=0.95, wspace=0, hspace=0.05)
