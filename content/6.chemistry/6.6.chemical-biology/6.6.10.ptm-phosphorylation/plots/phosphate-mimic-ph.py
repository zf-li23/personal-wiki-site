"""Why the difluoromethylene phosphonate F2Pmp mimics phosphotyrosine and the plain methylene
phosphonate Pmp does not: the second acid dissociation constant of the phosphorus oxoacid group.
Fraction of the dianion from the Henderson-Hasselbalch equation with approximate pKa2 values
(phosphotyrosine about 5.7, Pmp about 7.1, F2Pmp about 5.7; the first pKa is below 2 for all three
and is ignored)."""

import numpy as np
import matplotlib.pyplot as plt

pH = np.linspace(3, 10, 400)
species = [
    ("pTyr (aryl phosphate)", 5.7, "-"),
    ("F2Pmp (CF$_2$ phosphonate)", 5.7, "--"),
    ("Pmp (CH$_2$ phosphonate)", 7.1, "-"),
]

fig, ax = plt.subplots(figsize=(6.2, 3.6))
for label, pka2, ls in species:
    frac = 1.0 / (1.0 + 10.0 ** (pka2 - pH))
    ax.plot(pH, frac, ls, lw=2.0, label=f"{label}, p$K_{{a2}}$ = {pka2}")
ax.axvline(7.4, color="gray", lw=1.0, ls=":")
ax.text(7.5, 0.04, "pH 7.4", fontsize=9, color="gray")
ax.set_xlabel("pH")
ax.set_ylabel("Fraction as dianion $\\mathrm{RPO_3^{2-}}$")
ax.set_ylim(-0.02, 1.02)
ax.legend(loc="center left", fontsize=9, frameon=False)
fig.tight_layout()
