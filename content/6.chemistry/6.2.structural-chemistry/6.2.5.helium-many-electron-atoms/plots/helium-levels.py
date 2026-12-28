"""Lowest singlet and triplet levels of helium (experimental, eV above the ground state)."""

import matplotlib.pyplot as plt

levels = {  # (column, label, energy / eV)
    "1s2 1S": (0, r"$1\mathrm{s}^2\ {}^1\mathrm{S}$", 0.0),
    "1s2s 1S": (0, r"$1\mathrm{s}2\mathrm{s}\ {}^1\mathrm{S}$", 20.616),
    "1s2p 1P": (1, r"$1\mathrm{s}2\mathrm{p}\ {}^1\mathrm{P}$", 21.218),
    "1s2s 3S": (2, r"$1\mathrm{s}2\mathrm{s}\ {}^3\mathrm{S}$", 19.820),
    "1s2p 3P": (3, r"$1\mathrm{s}2\mathrm{p}\ {}^3\mathrm{P}$", 20.964),
}
xpos = [0, 1, 2.6, 3.6]
fig, (ax_top, ax_bot) = plt.subplots(2, 1, figsize=(7.2, 4.8), sharex=True,
                                      gridspec_kw=dict(height_ratios=[4, 1], hspace=0.08))
for key, (col, lab, E) in levels.items():
    ax = ax_bot if E < 1 else ax_top
    color = "C0" if "1S" in key or "1P" in key else "C3"
    ax.hlines(E, xpos[col] - 0.35, xpos[col] + 0.35, color=color, lw=2.2)
    ax.text(xpos[col], E + (0.06 if E > 1 else 0.2), lab, ha="center", va="bottom", fontsize=9)
ax_top.axhline(24.587, color="0.5", lw=0.8, ls=":")
ax_top.text(3.95, 24.45, "ionization limit 24.59 eV", ha="right", va="top", fontsize=8)
# allowed transitions within each manifold
ax_top.annotate("", xy=(xpos[0] + 0.3, 20.616), xytext=(xpos[1] - 0.3, 21.218),
                arrowprops=dict(arrowstyle="->", color="C0", lw=1.2))
ax_top.annotate("", xy=(xpos[2] + 0.3, 19.820), xytext=(xpos[3] - 0.3, 20.964),
                arrowprops=dict(arrowstyle="->", color="C3", lw=1.2))
ax_top.text(0.5, 25.2, "singlet (parahelium)", ha="center", color="C0", fontsize=10)
ax_top.text(3.1, 25.2, "triplet (orthohelium)", ha="center", color="C3", fontsize=10)
ax_top.set_ylim(19.4, 25.8)
ax_bot.set_ylim(-0.5, 1.0)
ax_bot.set_xlim(-0.6, 4.2)
ax_top.set_ylabel(r"$E\,/\,\mathrm{eV}$")
for ax in (ax_top, ax_bot):
    ax.set_xticks([])
ax_top.spines["bottom"].set_visible(False)
ax_bot.spines["top"].set_visible(False)
