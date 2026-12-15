# Isobaric labeling, simulated. Six samples are labeled with six tags of identical mass. A: in MS1 the same
# peptide from all six samples gives a single isotopic envelope at one m/z (here an [M+2H]2+ ion at m/z 650.8,
# envelope from a simple Poisson model of the 13C content). B: after fragmentation each tag releases a reporter
# ion at m/z 126-131 (nominal TMT6 values); the intensities report the relative abundance of the peptide in
# the samples (here 1 : 1 : 2 : 2 : 4 : 0.5). C: the 10-plex tags differ by the 13C/15N substitution pattern:
# the 127N and 127C reporters differ by 6.32 mDa and are resolved only at high resolving power R.
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import poisson

fig = plt.figure(figsize=(8.4, 6.2))
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1])
a = fig.add_subplot(gs[0, 0])
b = fig.add_subplot(gs[0, 1])
c = fig.add_subplot(gs[1, :])

# A: MS1 envelope of a 1300 Da peptide, charge 2+, ~ 59 carbons (lambda = 0.0108 * 59)
k = np.arange(6)
inten = poisson.pmf(k, 0.0108 * 59)
mz = 650.8 + k * 1.00335 / 2
a.vlines(mz, 0, inten / inten.max(), lw=3)
a.set_xlabel("m/z"); a.set_ylabel("relative intensity"); a.set_title("A  MS1: one peak for all six samples", fontsize=9, loc="left")
a.set_ylim(0, 1.15)

# B: reporter ions
rep = np.array([126.1277, 127.1248, 128.1344, 129.1315, 130.1411, 131.1382])
ratio = np.array([1, 1, 2, 2, 4, 0.5])
b.vlines(rep, 0, ratio, lw=3)
b.set_xlabel("m/z"); b.set_ylabel("relative intensity"); b.set_title("B  MS2: six reporter ions", fontsize=9, loc="left")
b.set_ylim(0, 4.6)

# C: 127N and 127C at three resolving powers
x = np.linspace(127.108, 127.148, 2000)
pos = np.array([127.124761, 127.131081])
for R, off in ((15000, 2.2), (30000, 1.1), (60000, 0.0)):
    sd = 127.128 / R / 2.355
    y = sum(np.exp(-0.5 * ((x - p) / sd) ** 2) for p in pos)
    c.plot(x, y + off, label=f"R = {R:,}")
c.ticklabel_format(useOffset=False); c.set_xlabel("m/z"); c.set_yticks([]); c.legend(frameon=False, fontsize=8, loc="upper right")
c.set_title("C  127N and 127C reporters (6.32 mDa apart) at three resolving powers", fontsize=9, loc="left")
fig.tight_layout()
