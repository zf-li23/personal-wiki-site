"""Fine structure of the hydrogen n = 2 level: Bohr level, Dirac levels and the Lamb shift (cm^-1)."""

import matplotlib.pyplot as plt

alpha = 7.2973525643e-3
E2 = 109678.77 / 4  # |E_2| in cm^-1 (hydrogen, reduced mass)


def dirac_shift(n, j):
    """Fine-structure shift relative to the Bohr level, in cm^-1 (negative = lower)."""
    return -E2 * alpha**2 / n**2 * (n / (j + 0.5) - 0.75)


s12 = dirac_shift(2, 0.5)
p32 = dirac_shift(2, 1.5)
lamb = 0.03528  # 2S1/2 - 2P1/2 Lamb shift, cm^-1

fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.hlines(0, 0, 1, color="0.4", lw=2)
ax.text(0.5, 0.015, r"$n = 2$", ha="center", va="bottom", fontsize=9)
ax.hlines([p32, s12], 2, 3, color="C0", lw=2)
ax.text(3.05, p32, r"$2\,{}^2\mathrm{P}_{3/2}$", va="center", fontsize=9)
ax.text(3.05, s12, r"$2\,{}^2\mathrm{S}_{1/2},\ 2\,{}^2\mathrm{P}_{1/2}$", va="center", fontsize=9)
ax.hlines(p32, 4.4, 5.4, color="C3", lw=2)
ax.hlines(s12 + lamb, 4.4, 5.4, color="C3", lw=2)
ax.hlines(s12, 4.4, 5.4, color="C3", lw=2)
ax.text(5.45, p32, r"${}^2\mathrm{P}_{3/2}$", va="center", fontsize=9)
ax.text(5.45, s12 + lamb + 0.012, r"${}^2\mathrm{S}_{1/2}$", va="center", fontsize=9)
ax.text(5.45, s12 - 0.012, r"${}^2\mathrm{P}_{1/2}$", va="center", fontsize=9)
for y0, y1 in ((0, p32), (0, s12)):
    ax.plot([1, 2], [y0, y1], color="0.6", lw=0.8, ls=":")
for y in (p32, s12):
    ax.plot([3, 4.4], [y, y], color="0.6", lw=0.8, ls=":")
ax.annotate("", xy=(2.5, p32), xytext=(2.5, s12), arrowprops=dict(arrowstyle="<->", color="0.4"))
ax.text(2.55, (p32 + s12) / 2, f"{p32 - s12:.3f} cm$^{{-1}}$", va="center", fontsize=8)
ax.text(4.9, s12 - 0.08, f"Lamb shift {lamb:.3f} cm$^{{-1}}$", ha="center", fontsize=8)
ax.text(0.5, 0.13, "nonrelativistic", ha="center", fontsize=9)
ax.text(2.5, 0.13, "Dirac (spin-orbit + relativistic)", ha="center", fontsize=9)
ax.text(4.9, 0.13, "QED", ha="center", fontsize=9)
ax.set_xlim(-0.2, 6.8)
ax.set_ylim(-0.56, 0.2)
ax.set_xticks([])
ax.set_ylabel(r"$(E - E_2^{\mathrm{Bohr}})\,/\,hc\;(\mathrm{cm^{-1}})$")
fig.tight_layout()
