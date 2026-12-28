"""Jablonski diagram: absorption, vibrational relaxation, internal conversion, fluorescence, intersystem crossing, phosphorescence and reverse ISC."""

import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8.5, 5.2))
states = {"S0": (0.0, 0.0), "S1": (0.0, 10.0), "T1": (5.6, 8.6)}
for name, (x0, E) in states.items():
    w = 2.6 if name != "T1" else 2.2
    ax.plot([x0, x0 + w], [E, E], color="k", lw=2.2)
    for k in range(1, 5):
        ax.plot([x0, x0 + w], [E + 0.55 * k, E + 0.55 * k], color="0.55", lw=0.7)
    lab = {"S0": r"S$_0$", "S1": r"S$_1$", "T1": r"T$_1$"}[name]
    ax.text(x0 - 0.15, E, lab, ha="right", va="center", fontsize=12)


def arrow(x0, y0, x1, y1, color, style="-|>", ls="-"):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle=style, color=color, lw=1.8, ls=ls))


# absorption into vibrationally excited S1 levels
arrow(0.3, 0.0, 0.3, 12.2, "C0")
ax.text(0.35, 5.5, "absorption", rotation=90, color="C0", fontsize=9, va="center")
# vibrational relaxation in S1
for k in (4, 3, 2, 1):
    ax.annotate("", xy=(0.75, 10 + 0.55 * (k - 1)), xytext=(0.75, 10 + 0.55 * k),
                arrowprops=dict(arrowstyle="->", color="C7", lw=1.0,
                                connectionstyle="arc3,rad=-0.5"))
ax.text(0.95, 12.7, "vibrational\nrelaxation", fontsize=8, color="0.35")
# fluorescence from v' = 0 of S1
arrow(1.4, 10.0, 1.4, 1.1, "C2")
ax.text(1.45, 5.0, "fluorescence", rotation=90, color="C2", fontsize=9, va="center")
# internal conversion (wavy-like dashed horizontal) S1 -> S0 high vibrational levels
arrow(2.1, 10.0, 2.1, 2.2, "C7", ls="--")
ax.text(2.15, 6.3, "internal conversion", rotation=90, color="0.35", fontsize=8, va="center")
# intersystem crossing S1 -> T1
arrow(2.6, 10.0, 5.6, 9.7, "C1", ls="--")
ax.text(3.5, 10.25, "ISC", color="C1", fontsize=9)
# reverse ISC T1 -> S1 (thermally activated)
arrow(5.6, 9.15, 2.6, 10.25, "C4", ls=":")
ax.text(3.3, 9.0, "RISC (TADF)", color="C4", fontsize=8)
# phosphorescence
arrow(6.6, 8.6, 6.6, 0.55, "C3")
ax.text(6.65, 4.5, "phosphorescence", rotation=90, color="C3", fontsize=9, va="center")
# ISC T1 -> S0 (non-radiative)
arrow(7.4, 8.6, 7.4, 1.65, "C7", ls="--")
ax.text(7.45, 5.0, "ISC", rotation=90, color="0.35", fontsize=8, va="center")
ax.set_xlim(-1.0, 8.6)
ax.set_ylim(-0.8, 13.6)
ax.axis("off")
ax.set_title("Decay of electronically excited states")
fig.tight_layout()
