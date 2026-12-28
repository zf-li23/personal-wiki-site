"""Schematic ligand-field MO diagrams of an octahedral ML6 complex:
sigma only, with pi-donor ligands, and with pi-acceptor ligands."""

import matplotlib.pyplot as plt


def lv(ax, x, y, n, w=0.32, gap=0.07, color="black"):
    xs = [x + (k - (n - 1) / 2) * (w + gap) for k in range(n)]
    for xc in xs:
        ax.plot([xc - w / 2, xc + w / 2], [y, y], color=color, lw=1.8)
    return xs[0] - w / 2, xs[-1] + w / 2


def dash(ax, p, q):
    ax.plot([p[0], q[0]], [p[1], q[1]], color="0.6", lw=0.7, ls="--")


fig, axes = plt.subplots(1, 3, figsize=(13, 6), gridspec_kw=dict(width_ratios=[1.6, 1, 1]))

# sigma-only diagram
ax = axes[0]
xM, xC, xL = 0.0, 2.6, 5.2
metal = {"4p": (6.0, 3, r"$n$p ($t_{1\mathrm{u}}$)"), "4s": (3.5, 1, r"$n$s ($a_{1\mathrm{g}}$)"),
         "3d": (0.0, 5, r"$(n-1)$d ($e_{\mathrm{g}}+t_{2\mathrm{g}}$)")}
mend = {}
for k, (y, n, lab) in metal.items():
    l, r = lv(ax, xM, y, n, w=0.22, gap=0.05)
    mend[k] = (r, y)
    ax.text(l - 0.1, y, lab, ha="right", va="center", fontsize=9)
yL = -5.0
l, r = lv(ax, xL, yL, 6, w=0.18, gap=0.05)
lend = (l, yL)
ax.text(xL, yL - 0.9, r"6 L $\sigma$ ($a_{1\mathrm{g}}+e_{\mathrm{g}}+t_{1\mathrm{u}}$)", ha="center", fontsize=9)
mos = [
    (r"$t_{1\mathrm{u}}^*$", 9.0, 3, "4p"), (r"$a_{1\mathrm{g}}^*$", 7.5, 1, "4s"),
    (r"$e_{\mathrm{g}}^*$", 3.0, 2, "3d"), (r"$t_{2\mathrm{g}}$", 0.0, 3, "3d"),
    (r"$e_{\mathrm{g}}$", -6.8, 2, "3d"), (r"$t_{1\mathrm{u}}$", -7.8, 3, "4p"), (r"$a_{1\mathrm{g}}$", -8.8, 1, "4s"),
]
for lab, y, n, src in mos:
    l, r = lv(ax, xC, y, n, w=0.22, gap=0.05)
    dash(ax, mend[src], (l, y))
    if lab != r"$t_{2\mathrm{g}}$":
        dash(ax, (r, y), lend)
    ax.text(r + 0.08, y + 0.35, lab, fontsize=9)
ax.annotate("", xy=(xC - 0.75, 3.0), xytext=(xC - 0.75, 0.0), arrowprops=dict(arrowstyle="<->", color="C0"))
ax.text(xC - 0.85, 1.5, r"$\Delta_{\mathrm{o}}$", ha="right", va="center", color="C0")
ax.text(xC, -10.6, r"ML$_6$ ($\sigma$ only)", ha="center", fontsize=10)
ax.text(xM, -10.6, "M", ha="center", fontsize=10)
ax.text(xL, -10.6, "6 L", ha="center", fontsize=10)
ax.set_xlim(-3.2, 6.6)
ax.set_ylim(-11.2, 10.2)
ax.set_ylabel("energy (schematic)")


def pi_panel(ax, title, ypi, donor):
    xM, xC, xL = 0.0, 1.6, 3.2
    lv(ax, xM, 3.0, 2, w=0.22, gap=0.05)
    l0, r0 = lv(ax, xM, 0.0, 3, w=0.22, gap=0.05)
    ax.text(xM, 3.6, r"$e_{\mathrm{g}}^*$", ha="center", fontsize=9)
    ax.text(xM, -0.9, r"$t_{2\mathrm{g}}$ ($\sigma$ only)", ha="center", fontsize=9)
    lp, rp = lv(ax, xL, ypi, 3, w=0.22, gap=0.05, color="C2")
    ax.text(xL, ypi + (0.6 if ypi > 0 else -1.0), r"L $\pi$ ($t_{2\mathrm{g}}$)" + ("\nfilled" if donor else "\nempty"),
            ha="center", fontsize=9, color="C2")
    shift = 1.4 if donor else -1.4
    yb, ya = (ypi - 0.8, shift) if donor else (shift, ypi + 0.8)
    for y in (yb, ya):
        l, r = lv(ax, xC, y, 3, w=0.22, gap=0.05)
        dash(ax, (r0, 0.0), (l, y))
        dash(ax, (r, y), (lp, ypi))
    l, r = lv(ax, xC, 3.0, 2, w=0.22, gap=0.05)
    dash(ax, (r0 - 0.0, 3.0), (l, 3.0))
    ax.annotate("", xy=(xC + 0.75, 3.0), xytext=(xC + 0.75, shift), arrowprops=dict(arrowstyle="<->", color="C0"))
    ax.text(xC + 0.85, (3.0 + shift) / 2, r"$\Delta_{\mathrm{o}}$" + (" smaller" if donor else " larger"),
            va="center", color="C0", fontsize=9)
    ax.set_title(title, fontsize=10)
    ax.set_xlim(-0.8, 4.2)
    ax.set_ylim(-11.2, 10.2)


pi_panel(axes[1], r"$\pi$-donor ligands (e.g. Cl$^-$)", -5.0, True)
pi_panel(axes[2], r"$\pi$-acceptor ligands (e.g. CO)", 6.5, False)
for a in axes:
    a.set_xticks([])
    a.set_yticks([])
    for side in ("top", "right", "bottom"):
        a.spines[side].set_visible(False)
for a in axes[1:]:
    a.spines["left"].set_visible(False)
fig.tight_layout()
