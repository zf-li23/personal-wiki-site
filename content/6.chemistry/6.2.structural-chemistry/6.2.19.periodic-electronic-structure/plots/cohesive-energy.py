"""Cohesive energy in the rectangular-DOS (rigid band) model compared with experiment.
Experimental cohesive energies (eV per atom) from Kittel, Introduction to Solid State Physics, 8th ed., Table 3.1."""

import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))

ax = axes[0]
x = np.linspace(0, 2, 200)
ax.plot(x, x * (2 - x), color="C0", lw=2)
ax.axvline(1, color="0.6", ls=":", lw=1)
ax.set_xlabel("electrons per orbital  $N/M$")
ax.set_ylabel(r"$-E_{\mathrm{T}}\,/\,(WM/4)$")
ax.set_title(r"(a) model: $E_{\mathrm{T}} = -\frac{W}{4M}N(2M-N)$", fontsize=11)
ax.text(1.03, 0.08, "half filled", color="0.4", fontsize=9)

ax = axes[1]
period2 = dict(zip(["Li", "Be", "B", "C", "N", "O", "F"], [1.63, 3.32, 5.81, 7.37, 4.92, 2.60, 0.84]))
period3 = dict(zip(["Na", "Mg", "Al", "Si", "P", "S", "Cl"], [1.113, 1.51, 3.39, 4.63, 3.43, 2.85, 1.40]))
groups = [1, 2, 13, 14, 15, 16, 17]
xs = np.arange(1, 8)
for data, col, lab in [(period2, "C0", "Li to F"), (period3, "C3", "Na to Cl")]:
    ax.plot(xs, list(data.values()), "o-", color=col, label=lab)
    for xi, (el, v) in zip(xs, data.items()):
        ax.text(xi, v + 0.25, el, ha="center", fontsize=8, color=col)
ax.set_xticks(xs, [str(g) for g in groups])
ax.set_xlabel("group (number of valence electrons = 1 to 7)")
ax.set_ylabel("cohesive energy / eV per atom")
ax.set_ylim(0, 8.5)
ax.legend(fontsize=9)
ax.set_title("(b) main-group elements: maximum at group 14", fontsize=11)

ax = axes[2]
d3 = dict(zip(["Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"],
              [1.84, 3.90, 4.85, 5.31, 4.10, 2.92, 4.28, 4.39, 4.44, 3.49, 1.35]))
d4 = dict(zip(["Sr", "Y", "Zr", "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd"],
              [1.72, 4.37, 6.25, 7.57, 6.82, 6.85, 6.74, 5.75, 3.89, 2.95, 1.16]))
d5 = dict(zip(["Ba", "La", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg"],
              [1.90, 4.47, 6.44, 8.10, 8.90, 8.03, 8.17, 6.94, 5.84, 3.81, 0.67]))
g = np.arange(2, 13)
for data, col, lab in [(d3, "C2", "3d"), (d4, "C1", "4d"), (d5, "C4", "5d")]:
    ax.plot(g, list(data.values()), "o-", color=col, label=lab)
for el in ["Mn", "W", "Nb"]:
    for data, col in [(d3, "C2"), (d4, "C1"), (d5, "C4")]:
        if el in data:
            i = list(data).index(el)
            ax.text(g[i], data[el] + 0.3, el, ha="center", fontsize=8, color=col)
ax.set_xticks(g)
ax.set_xlabel("group")
ax.set_ylabel("cohesive energy / eV per atom")
ax.set_ylim(0, 10)
ax.legend(fontsize=9)
ax.set_title("(c) transition metals: maximum near groups 5 and 6", fontsize=11)
fig.tight_layout()
