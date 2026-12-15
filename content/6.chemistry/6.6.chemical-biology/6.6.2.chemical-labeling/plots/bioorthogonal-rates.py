"""Bioorthogonal reaction rates and what they mean in practice. Top: half-life of the target
t = ln2 / (k2 [B]) for a reagent in excess at three concentrations. Bottom: approximate ranges of
second-order rate constants for the main bioorthogonal and related reactions (compiled from reviews
and textbooks; each value depends on the substituents, solvent and temperature)."""

import numpy as np
import matplotlib.pyplot as plt

k2 = np.logspace(-3.5, 6.5, 300)
ranges = [
    ("Staudinger ligation", 1e-3, 1e-2),
    ("Oxime/hydrazone ligation (aniline catalysis)", 1e-3, 1e1),
    ("SPAAC (cyclooctynes)", 1e-3, 1e0),
    ("Tetrazine + norbornene / cyclopropene", 1e0, 1e1),
    ("CuAAC (with accelerating ligand)", 1e1, 1e3),
    ("Tetrazine + trans-cyclooctene", 1e3, 1e6),
]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.0, 6.0), sharex=True,
                               gridspec_kw={"height_ratios": [1.15, 1]})

for B, col in [(1e-6, "C0"), (1e-5, "C2"), (1e-4, "C1")]:
    t_half = np.log(2) / (k2 * B)                       # s
    ax1.loglog(k2, t_half, color=col, lw=1.8, label=rf"$[\mathrm{{B}}]$ = {B * 1e6:g} $\mu$mol L$^{{-1}}$")
for t, name in [(60, "1 min"), (3600, "1 h"), (86400, "1 day")]:
    ax1.axhline(t, color="0.6", lw=0.7, ls=":")
    ax1.text(10 ** 6.4, t * 1.15, name, ha="right", va="bottom", fontsize=8, color="0.4")
ax1.set_ylim(1e-1, 1e8)
ax1.set_ylabel(r"half-life of the target $t_{1/2}$ / s")
ax1.legend(frameon=False, fontsize=8, loc="lower left")

for i, (name, lo, hi) in enumerate(ranges):
    y = len(ranges) - 1 - i
    ax2.barh(y, hi - lo, left=lo, height=0.55, color="C0", alpha=0.75)
    if lo >= 1e1:
        ax2.text(lo / 1.4, y, name, va="center", ha="right", fontsize=8)
    else:
        ax2.text(hi * 1.4, y, name, va="center", fontsize=8)
ax2.set_yticks([])
ax2.set_xscale("log")
ax2.set_xlim(10 ** -3.5, 10 ** 6.5)
ax2.set_ylim(-0.7, len(ranges) - 0.3)
ax2.set_xlabel(r"second-order rate constant $k_2$ / L mol$^{-1}$ s$^{-1}$")
for side in ("top", "right", "left"):
    ax2.spines[side].set_visible(False)
fig.tight_layout()
