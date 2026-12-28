"""Schematic band structure and DOS of a stack of square-planar Pt(CN)4^2- units,
built from the Pt-centered frontier MOs (tight-binding cosines with widths set by sigma/pi/delta overlap)."""

import numpy as np
import matplotlib.pyplot as plt

ka = np.linspace(0, np.pi, 300)
# (label, center, half-width, sign): sign = +1 rises from k = 0 to pi/a (bonding at k = 0)
BANDS = [
    ("$x^2-y^2$ ($b_{1g}$), $\\delta$", 4.2, 0.08, 1, "C7", 4.35),
    ("$p_z$ ($a_{2u}$), $\\sigma$", 2.6, 0.9, -1, "C3", 3.15),
    ("$z^2$ ($a_{1g}$), $\\sigma$", -0.6, 0.9, 1, "C0", -1.35),
    ("$xz, yz$ ($e_g$), $\\pi$", -1.6, 0.4, 1, "C2", -1.85),
    ("$xy$ ($b_{2g}$), $\\delta$", -2.1, 0.08, 1, "C1", -2.5),
]
EF = -0.6 + 0.9

fig, (ax, ax2) = plt.subplots(1, 2, figsize=(9.5, 4.6), sharey=True, gridspec_kw=dict(width_ratios=[1.3, 1]))
E = np.linspace(-3, 5, 1600)
dos = np.zeros_like(E)
kk = np.linspace(0, np.pi, 4000)
for label, c, w, s, col, ylab in BANDS:
    ax.plot(ka, c - s * w * np.cos(ka), color=col, lw=2)
    ax.text(0.04, ylab, label, color=col, fontsize=8.5)
    deg = 2 if "xz" in label else 1
    ek = c - s * w * np.cos(kk)
    dos += deg * np.exp(-((E[:, None] - ek[None, :]) / 0.05) ** 2).sum(axis=1) / len(kk)
for a in (ax, ax2):
    a.axhline(EF, color="0.3", ls="--", lw=1)
ax.text(1.4, EF + 0.12, "$E_{\\mathrm{F}}$ for Pt(CN)$_4^{2-}$ (d$^8$)", fontsize=9)
ax.set_xticks([0, np.pi], ["$0$", "$\\pi/a$"])
ax.set_xlabel("wave vector $k$ (chain axis $z$)")
ax.set_ylabel("energy (schematic)")
ax.set_yticks([])
ax.set_title("(a) bands of the Pt chain", fontsize=11)
ax2.plot(dos, E, color="0.25", lw=1.2)
occ = E <= EF
ax2.fill_betweenx(E[occ], 0, dos[occ], color="C0", alpha=0.3)
ax2.set_xlim(0, dos.max() * 0.55)
ax2.set_xticks([])
ax2.set_xlabel("DOS")
ax2.set_title("(b) DOS; occupied part shaded", fontsize=11)
fig.tight_layout()
