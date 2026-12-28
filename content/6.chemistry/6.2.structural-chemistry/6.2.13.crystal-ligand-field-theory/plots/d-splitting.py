"""d-orbital splitting in Oh, Td and D4h (square planar) crystal fields.

Point-charge model with identical ligands and metal-ligand distance; energies
in units of Delta_o, zero = barycentre (spherical field)."""

import matplotlib.pyplot as plt

fields = [
    ("spherical", [(0.0, 5, r"$\mathrm{d}$")]),
    (r"octahedral $O_{\mathrm{h}}$", [(0.6, 2, r"$e_{\mathrm{g}}$"), (-0.4, 3, r"$t_{2\mathrm{g}}$")]),
    (r"tetrahedral $T_{\mathrm{d}}$", [(0.178, 3, r"$t_2$"), (-0.267, 2, r"$e$")]),
    (r"square planar $D_{4\mathrm{h}}$", [(1.228, 1, r"$b_{1\mathrm{g}}$ ($x^2-y^2$)"),
                                        (0.228, 1, r"$b_{2\mathrm{g}}$ ($xy$)"),
                                        (-0.428, 1, r"$a_{1\mathrm{g}}$ ($z^2$)"),
                                        (-0.514, 2, r"$e_{\mathrm{g}}$ ($xz, yz$)")]),
]

fig, ax = plt.subplots(figsize=(9.5, 5.2))
w, gap = 0.22, 0.06
for col, (name, levels) in enumerate(fields):
    x0 = 3.0 * col
    for y, n, lab in levels:
        xs = [x0 + (k - (n - 1) / 2) * (w + gap) for k in range(n)]
        for xc in xs:
            ax.plot([xc - w / 2, xc + w / 2], [y, y], color="black", lw=2)
        nudge = {-0.428: 0.04, -0.514: -0.05}.get(y, 0.0)
        ax.text(xs[-1] + w / 2 + 0.12, y + nudge, lab, va="center", fontsize=10)
    ax.text(x0, -0.85, name, ha="center", fontsize=10)

# splitting arrows
def span(x, y1, y2, lab):
    ax.annotate("", xy=(x, y2), xytext=(x, y1), arrowprops=dict(arrowstyle="<->", color="C0", lw=1.1))
    ax.text(x - 0.08, (y1 + y2) / 2, lab, ha="right", va="center", color="C0", fontsize=10)

span(3.0 - 0.55, -0.4, 0.6, r"$\Delta_{\mathrm{o}}$")
span(6.0 - 0.55, -0.267, 0.178, r"$\Delta_{\mathrm{t}}$")
span(9.0 - 0.55, -0.514, 1.228, r"$\Delta_{\mathrm{sp}}$")
ax.axhline(0, color="0.8", lw=0.6, zorder=0)
ax.set_xlim(-1.0, 11.6)
ax.set_ylim(-1.0, 1.45)
ax.set_ylabel(r"$E/\Delta_{\mathrm{o}}$")
ax.set_xticks([])
for side in ("top", "right", "bottom"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
