"""Illustrative competition model for amine labeling with an NHS ester.

Aminolysis by a lysine epsilon-amino group needs the unprotonated amine, whose fraction is
alpha = 1 / (1 + 10**(pKa - pH)); hydrolysis runs through water (pH independent) and hydroxide.
The hydrolysis constants are fitted to the half-lives quoted for NHS esters (about 4-5 h at pH 7,
1 h at pH 8, 10 min at pH 8.6; temperatures differ between these literature values), the
aminolysis constant is an assumed order of magnitude. The curves show the shape, not exact yields.
Yield of conjugate = k_am * alpha * [amine] / (k_am * alpha * [amine] + k_hyd).
"""

import numpy as np
import matplotlib.pyplot as plt

pH = np.linspace(5.5, 10.5, 400)
pKa = 10.5            # lysine epsilon-amino group
k_am = 1.0e2          # L mol-1 s-1, neutral amine + NHS ester (assumed order of magnitude)
k_w = 2.0e-5          # s-1, hydrolysis by water
k_OH = 1.7e2          # L mol-1 s-1, hydrolysis by hydroxide
Kw = 1.0e-14

k_hyd = k_w + k_OH * Kw / 10.0 ** (-pH)
alpha = 1.0 / (1.0 + 10.0 ** (pKa - pH))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.5), gridspec_kw={"width_ratios": [1, 1.15]})

# (a) half-life of the ester against pH
ax1.semilogy(pH, np.log(2) / k_hyd / 3600.0, color="C3", lw=1.8)
ax1.set_xlabel("pH")
ax1.set_ylabel(r"hydrolysis half-life of the ester / h")
ax1.set_xlim(5.5, 10.5)
ax1.set_ylim(1e-3, 1e2)
ax1.set_title("(a) hydrolysis", fontsize=10)

# (b) fraction of ester that ends up as amide, for three amine concentrations
for conc, col in [(1e-4, "C0"), (1e-3, "C2"), (1e-2, "C1")]:
    rate_am = k_am * alpha * conc
    ax2.plot(pH, rate_am / (rate_am + k_hyd), color=col, lw=1.8,
             label=rf"total amine {conc * 1e3:g} mmol L$^{{-1}}$")
ax2.set_xlabel("pH")
ax2.set_ylabel("fraction of ester converted to amide")
ax2.set_xlim(5.5, 10.5)
ax2.set_ylim(0, 1.02)
ax2.legend(frameon=False, fontsize=8, loc="upper left")
ax2.set_title("(b) competition", fontsize=10)
fig.tight_layout()
