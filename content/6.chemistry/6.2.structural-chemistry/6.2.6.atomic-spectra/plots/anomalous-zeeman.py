"""Anomalous Zeeman effect of the sodium D lines: 2P3/2, 2P1/2 and 2S1/2 sublevels and allowed transitions."""

import numpy as np
import matplotlib.pyplot as plt


def lande(L, S, J):
    return 1 + (J * (J + 1) + S * (S + 1) - L * (L + 1)) / (2 * J * (J + 1))


levels = {  # name: (L, S, J, zero-field position in the diagram)
    "P32": (1, 0.5, 1.5, 9.0),
    "P12": (1, 0.5, 0.5, 6.0),
    "S12": (0, 0.5, 0.5, 0.0),
}
labels = {"P32": r"${}^2\mathrm{P}_{3/2}$", "P12": r"${}^2\mathrm{P}_{1/2}$", "S12": r"${}^2\mathrm{S}_{1/2}$"}
scale = 0.55  # Zeeman energy unit mu_B B in diagram units

fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11, 4.8), gridspec_kw=dict(width_ratios=[1.5, 1]))
sub = {}
for key, (L, S, J, y0) in levels.items():
    g = lande(L, S, J)
    ax.hlines(y0, 0, 1, color="0.4", lw=2)
    ax.text(-0.1, y0, labels[key], ha="right", va="center", fontsize=10)
    for mJ in np.arange(-J, J + 1):
        y = y0 + scale * g * mJ
        ax.plot([1, 2], [y0, y], color="0.6", lw=0.7, ls=":")
        ax.hlines(y, 2, 3.2, color="C0", lw=1.6)
        sign = "+" if mJ > 0 else "-"
        ax.text(3.25, y, rf"$m_J = {sign}{abs(int(2 * mJ))}/2$", va="center", fontsize=7)
        sub[(key, mJ)] = y
    ax.text(0.5, y0 + 0.25, rf"$g_J = {g:.3g}$" if g != int(g) else rf"$g_J = {int(g)}$", ha="center", fontsize=8)

# transitions to 2S1/2, Delta m_J = 0, +-1
x = 4.3
lines = []
for upper, color in (("P12", "C2"), ("P32", "C3")):
    J_u = levels[upper][2]
    for mu in np.arange(-J_u, J_u + 1):
        for ml in (-0.5, 0.5):
            if abs(mu - ml) <= 1:
                ax.annotate("", xy=(x, sub[("S12", ml)]), xytext=(x, sub[(upper, mu)]),
                            arrowprops=dict(arrowstyle="->", color=color, lw=0.9))
                lines.append((upper, sub[(upper, mu)] - sub[("S12", ml)], color, mu - ml))
                x += 0.22
ax.set_xlim(-1.0, x + 0.2)
ax.set_ylim(-1.2, 10.6)
ax.axis("off")
ax.text(1.0, 10.4, r"$B = 0$", ha="center", fontsize=9)
ax.text(2.6, 10.4, r"$B > 0$", ha="center", fontsize=9)

# schematic spectrum: line positions relative to the zero-field lines
for upper, dE, color, dm in lines:
    base = levels[upper][3] - levels["S12"][3]
    pos = (dE - base) / scale
    offset = 0 if upper == "P12" else 6
    ax2.vlines(pos + offset, 0, 1.0 if dm == 0 else 0.6, color=color, lw=2)
ax2.text(0, 1.15, r"D$_1$: ${}^2\mathrm{P}_{1/2}\to{}^2\mathrm{S}_{1/2}$ (4 lines)", ha="center", fontsize=9, color="C2")
ax2.text(6, 1.15, r"D$_2$: ${}^2\mathrm{P}_{3/2}\to{}^2\mathrm{S}_{1/2}$ (6 lines)", ha="center", fontsize=9, color="C3")
ax2.set_xlim(-3, 9)
ax2.set_ylim(0, 1.35)
ax2.set_yticks([])
ax2.set_xlabel(r"shift from zero-field line / $\mu_{\mathrm{B}}B$ (D$_2$ offset for clarity)")
for side in ("left", "right", "top"):
    ax2.spines[side].set_visible(False)
fig.tight_layout()
