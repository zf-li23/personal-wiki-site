"""Schematic valence MO diagrams of H2O (C2v, molecule in xz plane) and CH4 (Td).

Occupied MO energies follow the photoelectron ionization energies; AO and
virtual levels are placed qualitatively.
"""

import matplotlib.pyplot as plt


def level(ax, x, y, electrons, w=0.55, gap=0.12):
    """Draw degenerate levels centred at x; electrons lists 0, 1 or 2 per level."""
    n = len(electrons)
    xs = [x + (k - (n - 1) / 2) * (w + gap) for k in range(n)]
    for xc, e in zip(xs, electrons):
        ax.plot([xc - w / 2, xc + w / 2], [y, y], color="black", lw=1.6)
        if e >= 1:
            ax.annotate("", xy=(xc - 0.08, y + 1.3), xytext=(xc - 0.08, y - 0.5),
                        arrowprops=dict(arrowstyle="-|>", color="C3", lw=1.1, mutation_scale=7))
        if e == 2:
            ax.annotate("", xy=(xc + 0.08, y - 0.5), xytext=(xc + 0.08, y + 1.3),
                        arrowprops=dict(arrowstyle="-|>", color="C3", lw=1.1, mutation_scale=7))
    return xs[0] - w / 2, xs[-1] + w / 2


def link(ax, p, q):
    ax.plot([p[0], q[0]], [p[1], q[1]], color="0.55", lw=0.8, ls="--")


def diagram(ax, title, left, right, mos, left_name, right_name, mid_name):
    """left/right: list of (label, energy, electrons); mos: list of (label, energy, electrons, links)."""
    xl, xm, xr = 0.0, 3.4, 6.8
    ends = {}
    for lab, y, el in left:
        l, r = level(ax, xl, y, el)
        ends[lab] = (r, y)
        ax.text(l - 0.15, y, lab, ha="right", va="center", fontsize=9)
    for lab, y, el in right:
        l, r = level(ax, xr, y, el)
        ends[lab] = (l, y)
        ax.text(r + 0.15, y, lab, ha="left", va="center", fontsize=9)
    for lab, y, el, links in mos:
        l, r = level(ax, xm, y, el)
        ax.text(r + 0.12, y + 0.9, lab, ha="left", va="bottom", fontsize=9)
        for t in links:
            p = ends[t]
            link(ax, p, (l, y) if p[0] < xm else (r, y))
    for x, name in ((xl, left_name), (xm, mid_name), (xr, right_name)):
        ax.text(x, -41, name, ha="center", fontsize=10)
    ax.set_title(title, fontsize=11)
    ax.set_xlim(-2.2, 9.4)
    ax.set_ylim(-42.5, 9)
    ax.set_xticks([])
    ax.set_yticks([])
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)


fig, axes = plt.subplots(1, 2, figsize=(11, 5.6))

diagram(
    axes[0], r"H$_2$O ($C_{2\mathrm{v}}$)",
    left=[("O 2s", -28, [2]), ("O 2p", -15.5, [2, 1, 1])],
    right=[(r"$a_1+b_1$", -13.6, [1, 1])],
    mos=[
        (r"$2a_1$", -32.2, [2], ["O 2s", r"$a_1+b_1$"]),
        (r"$1b_1$", -18.5, [2], ["O 2p", r"$a_1+b_1$"]),
        (r"$3a_1$", -14.7, [2], ["O 2p", "O 2s", r"$a_1+b_1$"]),
        (r"$1b_2$ (nonbonding)", -12.0, [2], ["O 2p"]),
        (r"$4a_1$", 2.0, [0], ["O 2s", r"$a_1+b_1$"]),
        (r"$2b_1$", 5.0, [0], ["O 2p", r"$a_1+b_1$"]),
    ],
    left_name="O", right_name=r"2 H (SALCs)", mid_name=r"H$_2$O",
)

diagram(
    axes[1], r"CH$_4$ ($T_{\mathrm{d}}$)",
    left=[("C 2s", -19.4, [2]), ("C 2p", -10.7, [1, 1, 0])],
    right=[(r"$a_1+t_2$", -13.6, [1, 1, 1, 1])],
    mos=[
        (r"$2a_1$", -23.0, [2], ["C 2s", r"$a_1+t_2$"]),
        (r"$1t_2$", -14.4, [2, 2, 2], ["C 2p", r"$a_1+t_2$"]),
        (r"$3a_1$", 3.0, [0], ["C 2s", r"$a_1+t_2$"]),
        (r"$2t_2$", 6.0, [0, 0, 0], ["C 2p", r"$a_1+t_2$"]),
    ],
    left_name="C", right_name=r"4 H (SALCs)", mid_name=r"CH$_4$",
)
axes[0].set_ylabel("orbital energy (schematic)")
fig.tight_layout()
