"""Effective radial potential of hydrogen for l = 0, 1, 2 with the levels E_n (atomic units)."""

import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(0.05, 40, 4000)
fig, ax = plt.subplots(figsize=(6.8, 4.2))
for l, ls in zip((0, 1, 2), ("-", "--", "-.")):
    V = -1 / r + l * (l + 1) / (2 * r**2)
    ax.plot(r, V, color=f"C{l}", lw=1.7, ls=ls, label=rf"$l = {l}$")
for n in (1, 2, 3, 4):
    E = -0.5 / n**2
    ax.axhline(E, color="0.55", lw=0.8)
    if n < 4:
        ax.text(38.5, E + 0.006, rf"$n = {n}$", ha="right", fontsize=8)
ax.set_xlim(0, 40)
ax.set_ylim(-0.55, 0.15)
ax.set_xlabel(r"$r\,/\,a_0$")
ax.set_ylabel(r"$V_{\mathrm{eff}}(r)\,/\,E_{\mathrm{h}}$")
ax.legend(loc="lower right", fontsize=9, bbox_to_anchor=(1.0, 0.18))
fig.tight_layout()
