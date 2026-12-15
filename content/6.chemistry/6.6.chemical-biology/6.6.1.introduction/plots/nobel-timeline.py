"""Nobel Prizes in Chemistry 2001-2025, sorted into two rows: prizes for understanding
(discovery) and prizes for inventing methods. Colour marks whether the subject is
living matter or non-living matter. The classification follows the course framework
and is a judgement, not an official category."""

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# (year, label, row, living); row 1 = method invention, row 0 = understanding
prizes = [
    (2001, "asymmetric catalysis", 1, False),
    (2002, "NMR and soft-ionization MS", 1, True),
    (2003, "water and ion channels", 0, True),
    (2004, "ubiquitin-mediated degradation", 0, True),
    (2005, "olefin metathesis", 1, False),
    (2006, "eukaryotic transcription", 0, True),
    (2007, "surface chemistry", 0, False),
    (2008, "GFP", 0, True),
    (2008, "GFP", 1, True),
    (2009, "the ribosome", 0, True),
    (2010, "Pd cross-coupling", 1, False),
    (2011, "quasicrystals", 0, False),
    (2012, "GPCRs", 0, True),
    (2013, "multiscale models", 1, True),
    (2014, "super-resolution microscopy", 1, True),
    (2015, "DNA repair", 0, True),
    (2016, "molecular machines", 1, False),
    (2017, "cryo-EM", 1, True),
    (2018, "directed evolution, phage display", 1, True),
    (2019, "Li-ion batteries", 1, False),
    (2020, "genome editing", 1, True),
    (2021, "organocatalysis", 1, False),
    (2022, "click and bioorthogonal chemistry", 1, True),
    (2023, "quantum dots", 0, False),
    (2024, "protein design and prediction", 1, True),
    (2025, "metal-organic frameworks", 0, False),
]

fig, ax = plt.subplots(figsize=(7.4, 5.0))
for year, label, row, living in prizes:
    color = "C0" if living else "0.55"
    ax.plot([year], [row], "o", color=color, ms=6, zorder=3)
    if row == 1:
        ax.text(year, row + 0.1, label, rotation=90, ha="center", va="bottom", fontsize=7)
    else:
        ax.text(year, row - 0.1, label, rotation=90, ha="center", va="top", fontsize=7)

ax.axhline(0, color="0.7", lw=0.8, zorder=1)
ax.axhline(1, color="0.7", lw=0.8, zorder=1)
ax.set_xlim(2000.3, 2025.7)
ax.set_ylim(-1.95, 2.75)
ax.set_xticks(range(2001, 2026, 2))
ax.set_yticks([0, 1])
ax.set_yticklabels(["understanding\n(discovery)", "method\n(invention)"], fontsize=8)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.tick_params(axis="y", length=0)
ax.legend(
    handles=[
        Line2D([], [], marker="o", ls="", color="C0", label="living matter"),
        Line2D([], [], marker="o", ls="", color="0.55", label="non-living matter"),
    ],
    loc="center", bbox_to_anchor=(0.5, 0.52), frameon=False, fontsize=8, ncol=2,
)
fig.tight_layout()
