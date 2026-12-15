"""Why 5-hydroxymethylcytosine read by subtraction needs depth. At one CpG site 60 % of the cytosines are
5-methyl (m = 0.60) and 5 % are 5-hydroxymethyl (h = 0.05). Bisulfite sequencing reads m + h as 'C' and
oxidative bisulfite sequencing reads m; the 5hmC level is the difference of the two measured fractions, each
estimated from N reads (binomial sampling, a non-conversion rate of 0.5 % of unmodified cytosines is included).
The histograms show the estimates of h from 20000 simulated sites at three read depths."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
M, H, NONCONV = 0.60, 0.05, 0.005
p_bs = M + H + (1 - M - H) * NONCONV  # probability that a read of this site is C in bisulfite sequencing
p_ox = M + (1 - M - H) * NONCONV  # probability of C in oxidative bisulfite sequencing

fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.2), sharey=True)
bins = np.linspace(-0.3, 0.4, 71)
for ax, depth in zip(axes, [30, 100, 1000]):
    h_est = rng.binomial(depth, p_bs, 20000) / depth - rng.binomial(depth, p_ox, 20000) / depth
    ax.hist(h_est, bins=bins, color="#2563eb", alpha=0.8)
    ax.axvline(H, color="#dc2626", lw=2)
    ax.axvline(0, color="0.5", lw=0.8)
    share = 100 * np.mean(h_est <= 0)
    ax.set_title(f"{depth} reads per method\nestimate $\\leq 0$ in {share:.0f} % of sites", fontsize=10)
    ax.set_xlabel("Estimated 5hmC fraction")
axes[0].set_ylabel("Number of simulated sites")
fig.tight_layout()
