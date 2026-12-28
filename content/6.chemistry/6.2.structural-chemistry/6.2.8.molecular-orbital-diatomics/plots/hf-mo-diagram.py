"""Schematic valence MO diagram of HF (not to scale): bonding 3sigma mainly F 2p_z, nonbonding 2sigma and 1pi on F."""

import matplotlib.pyplot as plt


def level(ax, x, y, electrons, w=0.6, gap=0.15):
    """Draw degenerate levels centred at x; electrons is a list with 0, 1 or 2 per level."""
    n = len(electrons)
    xs = [x + (k - (n - 1) / 2) * (w + gap) for k in range(n)]
    for xc, e in zip(xs, electrons):
        ax.plot([xc - w / 2, xc + w / 2], [y, y], color="black", lw=1.6)
        if e >= 1:
            ax.annotate("", xy=(xc - 0.09, y + 0.9), xytext=(xc - 0.09, y - 0.35),
                        arrowprops=dict(arrowstyle="-|>", color="C3", lw=1.2, mutation_scale=8))
        if e == 2:
            ax.annotate("", xy=(xc + 0.09, y - 0.35), xytext=(xc + 0.09, y + 0.9),
                        arrowprops=dict(arrowstyle="-|>", color="C3", lw=1.2, mutation_scale=8))
    return xs[0] - w / 2, xs[-1] + w / 2


def link(ax, p, q):
    ax.plot([p[0], q[0]], [p[1], q[1]], color="0.55", lw=0.8, ls="--")


fig, ax = plt.subplots(figsize=(6.4, 5.4))
xH, xM, xF = 0.0, 3.2, 6.6
yH, yF2s, yF2p = -13.6, -40, -18.7
y2s, y3s, y1p, y4s = -40.5, -21.5, -18.7, -8.0

l, r = level(ax, xH, yH, [1]); H_r = (r, yH)
l, r = level(ax, xF, yF2s, [2]); F2s_l = (l, yF2s)
l, r = level(ax, xF, yF2p, [2, 2, 1]); F2p_l = (l, yF2p)
l, r = level(ax, xM, y2s, [2]); link(ax, (r, y2s), F2s_l)
l3, r3 = level(ax, xM, y3s, [2]); link(ax, H_r, (l3, y3s)); link(ax, (r3, y3s), F2p_l)
l, r = level(ax, xM, y1p, [2, 2]); link(ax, (r, y1p), F2p_l)
l4, r4 = level(ax, xM, y4s, [0]); link(ax, H_r, (l4, y4s)); link(ax, (r4, y4s), F2p_l)

ax.text(xH - 0.45, yH, "H 1s", ha="right", va="center")
ax.text(xF + 0.55, yF2s, "F 2s", ha="left", va="center")
ax.text(xF + 1.25, yF2p, "F 2p", ha="left", va="center")
ax.text(xM + 0.6, y2s, r"$2\sigma$ (F 2s, nonbonding)", ha="left", va="center", fontsize=9)
ax.text(xM - 0.45, y3s - 1.5, r"$3\sigma \approx 0.24\chi_{\mathrm{H}} + 0.97\chi_{\mathrm{F}}$", ha="center", va="top", fontsize=9)
ax.text(xM, y1p + 1.6, r"$1\pi$ (F 2p$_x$, 2p$_y$, nonbonding)", ha="center", va="bottom", fontsize=9)
ax.text(xM + 0.45, y4s, r"$4\sigma \approx 0.97\chi_{\mathrm{H}} - 0.24\chi_{\mathrm{F}}$ (LUMO)", ha="left", va="center", fontsize=9)
for x, name in ((xH, "H"), (xM, "HF"), (xF, "F")):
    ax.text(x, -46, name, ha="center", fontsize=11)
ax.set_xlim(-2.0, 9.6)
ax.set_ylim(-47, -4)
ax.set_ylabel("orbital energy (schematic)")
ax.set_xticks([])
ax.set_yticks([])
for side in ("top", "right", "bottom"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
