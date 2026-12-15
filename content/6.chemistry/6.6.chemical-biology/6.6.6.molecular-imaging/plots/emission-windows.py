# Emission bands of representative fluorophore classes, drawn as Gaussians (peak positions and widths are
# typical values, not data for one compound; the width grows with the wavelength because the vibronic
# progression is broader for the more extended conjugated systems), and the optical windows of tissue.
# Tissue absorbs and scatters visible light strongly (hemoglobin below about 600 nm, water above 950 nm),
# so imaging deep in tissue uses the near-infrared windows, shaded here (NIR-I 650-950 nm, NIR-II 1000-1350 nm;
# approximate boundaries).
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(400, 1400, 2000)
dyes = [("coumarin", 450, 30), ("fluorescein", 520, 25), ("tetramethylrhodamine", 580, 28),
        ("silicon rhodamine", 670, 20), ("heptamethine cyanine", 790, 30), ("NIR-II polymethine", 1050, 60)]
fig, ax = plt.subplots(figsize=(8.6, 3.6))
for i, (name, mu, sd) in enumerate(dyes):
    y = np.exp(-0.5 * ((x - mu) / sd) ** 2)
    ax.fill_between(x, y, alpha=0.35, label=name)
    ax.plot(x, y, lw=1.0)
ax.axvspan(650, 950, color="0.85", zorder=0)
ax.axvspan(1000, 1350, color="0.92", zorder=0)
ax.text(800, 1.08, "NIR-I", ha="center", fontsize=9)
ax.text(1175, 1.08, "NIR-II", ha="center", fontsize=9)
ax.set_xlim(400, 1400)
ax.set_ylim(0, 1.2)
ax.set_xlabel("emission wavelength / nm")
ax.set_ylabel("normalized emission")
ax.legend(frameon=False, fontsize=8, loc="center left", bbox_to_anchor=(1.01, 0.5))
fig.tight_layout()
