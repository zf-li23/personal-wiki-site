"""Jahn-Teller splitting for a high-spin d4 octahedral complex: z-compression,
regular octahedron, z-elongation (schematic gaps, barycentre preserved)."""

import matplotlib.pyplot as plt


def draw(ax, x, levels):
    for y, n, lab, el in levels:
        w, gap = 0.3, 0.07
        xs = [x + (k - (n - 1) / 2) * (w + gap) for k in range(n)]
        for k, xc in enumerate(xs):
            ax.plot([xc - w / 2, xc + w / 2], [y, y], color="black", lw=1.8)
            if k < el:
                ax.annotate("", xy=(xc, y + 0.17), xytext=(xc, y - 0.17),
                            arrowprops=dict(arrowstyle="-|>", color="C3", lw=1.1, mutation_scale=8))
        ax.text(xs[-1] + w / 2 + 0.1, y, lab, va="center", fontsize=9)


d1, d2 = 0.5, 0.2
eg, t2g = 0.6, -0.4
fig, ax = plt.subplots(figsize=(9.5, 5))
draw(ax, 0.0, [
    (eg + d1 / 2, 1, r"$\mathrm{d}_{z^2}$", 0), (eg - d1 / 2, 1, r"$\mathrm{d}_{x^2-y^2}$", 1),
    (t2g + d2 / 3, 2, r"$\mathrm{d}_{xz}, \mathrm{d}_{yz}$", 2), (t2g - 2 * d2 / 3, 1, r"$\mathrm{d}_{xy}$", 1),
])
draw(ax, 3.0, [(eg, 2, r"$e_{\mathrm{g}}$", 1), (t2g, 3, r"$t_{2\mathrm{g}}$", 3)])
draw(ax, 6.0, [
    (eg + d1 / 2, 1, r"$\mathrm{d}_{x^2-y^2}$", 0), (eg - d1 / 2, 1, r"$\mathrm{d}_{z^2}$", 1),
    (t2g + 2 * d2 / 3, 1, r"$\mathrm{d}_{xy}$", 1), (t2g - d2 / 3, 2, r"$\mathrm{d}_{xz}, \mathrm{d}_{yz}$", 2),
])
for x, name in ((0.0, r"compressed along $z$" + "\n" + r"($D_{4\mathrm{h}}$)"),
                (3.0, "regular octahedron\n" + r"($O_{\mathrm{h}}$)"),
                (6.0, r"elongated along $z$" + "\n" + r"($D_{4\mathrm{h}}$)")):
    ax.text(x, -1.05, name, ha="center", va="top", fontsize=10)
ax.annotate("", xy=(5.45, eg + d1 / 2), xytext=(5.45, eg - d1 / 2), arrowprops=dict(arrowstyle="<->", color="C0"))
ax.text(5.35, eg, r"$\delta_1$", ha="right", va="center", color="C0")
ax.annotate("", xy=(5.45, t2g + 2 * d2 / 3), xytext=(5.45, t2g - d2 / 3), arrowprops=dict(arrowstyle="<->", color="C0"))
ax.text(5.35, t2g + d2 / 6, r"$\delta_2$", ha="right", va="center", color="C0")
ax.set_xlim(-1.0, 7.8)
ax.set_ylim(-1.5, 1.1)
ax.axis("off")
fig.tight_layout()
