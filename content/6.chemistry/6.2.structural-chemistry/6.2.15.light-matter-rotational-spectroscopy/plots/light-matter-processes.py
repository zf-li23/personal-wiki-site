"""Energy-level schematics of absorption, stimulated emission, spontaneous emission and light scattering."""

import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 6, figsize=(12, 3.6), sharey=True)
titles = [
    "stimulated\nabsorption",
    "stimulated\nemission",
    "spontaneous\nemission",
    "Rayleigh\nscattering",
    "Stokes\nRaman",
    "anti-Stokes\nRaman",
]

E_i, E_f, E_virt = 0.0, 1.0, 2.6


def levels(ax, virtual=False):
    for E, lab in [(E_i, "i"), (E_f, "f")]:
        ax.plot([0.15, 0.85], [E, E], color="k", lw=2)
        ax.text(0.9, E, lab, va="center", fontsize=11)
    if virtual:
        ax.plot([0.15, 0.85], [E_virt, E_virt], color="0.5", lw=1.2, ls="--")
        ax.text(0.9, E_virt, "virtual", va="center", fontsize=8, color="0.4")


def photon(ax, x, y0, y1, color, label=None):
    ax.annotate("", xy=(x, y1), xytext=(x, y0),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2))
    if label:
        ax.text(x + 0.03, (y0 + y1) / 2, label, fontsize=9, color=color, va="center")


for ax, t in zip(axes, titles):
    ax.set_title(t, fontsize=10)
    ax.set_xlim(0, 1.15)
    ax.set_ylim(-0.4, 3.0)
    ax.axis("off")

# absorption
levels(axes[0])
photon(axes[0], 0.5, E_i, E_f, "C0", r"$h\nu_{\mathrm{fi}}$")
axes[0].text(0.5, -0.3, r"$B\,u_\nu$", ha="center", fontsize=10)
# stimulated emission: incoming photon, two photons out
levels(axes[1])
photon(axes[1], 0.5, E_f, E_i, "C3")
axes[1].annotate("", xy=(0.42, 0.5), xytext=(0.05, 0.5),
                 arrowprops=dict(arrowstyle="-|>", color="C0", lw=1.5))
for y in (0.38, 0.62):
    axes[1].annotate("", xy=(1.0, y), xytext=(0.58, y),
                     arrowprops=dict(arrowstyle="-|>", color="C0", lw=1.5))
axes[1].text(0.5, -0.3, r"$B\,u_\nu$", ha="center", fontsize=10)
# spontaneous emission
levels(axes[2])
photon(axes[2], 0.5, E_f, E_i, "C2", r"$h\nu_{\mathrm{fi}}$")
axes[2].text(0.5, -0.3, r"$A$", ha="center", fontsize=10)
# Rayleigh
levels(axes[3], virtual=True)
photon(axes[3], 0.4, E_i, E_virt, "C0")
photon(axes[3], 0.6, E_virt, E_i, "C0")
axes[3].text(0.5, -0.3, r"$\nu_{\mathrm{s}} = \nu_0$", ha="center", fontsize=10)
# Stokes
levels(axes[4], virtual=True)
photon(axes[4], 0.4, E_i, E_virt, "C0")
photon(axes[4], 0.6, E_virt, E_f, "C3")
axes[4].text(0.5, -0.3, r"$\nu_0 - \nu_{\mathrm{fi}}$", ha="center", fontsize=10)
# anti-Stokes: start from f
levels(axes[5])
photon(axes[5], 0.4, E_f, E_virt + E_f - E_i, "C0")
photon(axes[5], 0.6, E_virt + E_f - E_i, E_i, "C4")
axes[5].plot([0.15, 0.85], [E_virt + 1, E_virt + 1], color="0.5", lw=1.2, ls="--")
axes[5].text(0.9, E_virt + 1, "virtual", va="center", fontsize=8, color="0.4")
axes[5].text(0.5, -0.3, r"$\nu_0 + \nu_{\mathrm{fi}}$", ha="center", fontsize=10)
for ax in axes:
    ax.set_ylim(-0.4, 3.7)

fig.tight_layout()
