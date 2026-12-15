"""Schematic free-energy levels (illustrative values, kcal/mol) for three situations at fixed standard state.
Left: a competitive inhibitor of a protein-protein interaction. The inhibitor binds one partner (A) more
tightly than B does, so that the state A.I + B lies below the complex A.B and the interaction is
dissociated. Right: a stabilizer that binds the interface of the complex (A.B.S), so that the complex
lies lower than the free partners by more than before and the interaction becomes tighter."""

import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.8), sharey=True)


def level(ax, x, y, text, col="#1d4ed8"):
    ax.hlines(y, x - 0.35, x + 0.35, color=col, lw=3)
    ax.text(x, y - 0.8 if y > -15 else y + 0.4, text, ha="center", va="top" if y > -15 else "bottom", fontsize=8)


def link(ax, x0, y0, x1, y1, label):
    ax.annotate("", xy=(x1 - 0.35, y1), xytext=(x0 + 0.35, y0), arrowprops=dict(arrowstyle="-", color="0.6", lw=0.8, ls="--"))
    ax.text((x0 + x1) / 2, (y0 + y1) / 2 + 0.6, label, ha="center", fontsize=7, color="0.35")


ax = axes[0]
level(ax, 0, 0, "A + B + I")
level(ax, 1.6, -9, "A$\\cdot$B + I", "#dc2626")
level(ax, 3.2, -13, "A$\\cdot$I + B", "#16a34a")
link(ax, 0, 0, 1.6, -9, "")
link(ax, 0, 0, 3.2, -13, "")
ax.annotate("", xy=(2.25, -9), xytext=(2.25, -13), arrowprops=dict(arrowstyle="<->", color="0.3"))
ax.text(2.3, -11, "interaction\nlost", fontsize=7, va="center")
ax.set_title("Inhibition", fontsize=10)
ax.set_ylabel("Free energy (kcal/mol)")
ax.set_xticks([])

ax = axes[1]
level(ax, 0, 0, "A + B + S")
level(ax, 1.6, -9, "A$\\cdot$B + S", "#dc2626")
level(ax, 3.2, -14, "A$\\cdot$B$\\cdot$S", "#16a34a")
link(ax, 0, 0, 1.6, -9, "")
link(ax, 1.6, -9, 3.2, -14, "S binds at\nthe interface")
ax.set_title("Stabilization", fontsize=10)
ax.set_xticks([])
for a in axes:
    a.set_ylim(-17, 3)
    a.set_xlim(-0.8, 4.2)
    for s in ("top", "right", "bottom"):
        a.spines[s].set_visible(False)
fig.tight_layout()
