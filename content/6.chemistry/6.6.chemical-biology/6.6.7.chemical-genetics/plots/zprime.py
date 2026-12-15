"""Z'-factor of a screening plate from 96 positive and 96 negative control wells.
Controls are simulated for three assay windows (the separation of the control means relative to
their standard deviations); the Z' value of each simulated plate is printed in the panel title.
Z' = 1 - 3(sigma_p + sigma_n) / |mu_p - mu_n|, evaluated on the sample means and standard deviations."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
SIGMA_N, SIGMA_P = 60.0, 80.0
MU_N = 2000.0
TARGETS = [0.78, 0.50, 0.0]


def zprime(neg, pos):
    return 1 - 3 * (pos.std(ddof=1) + neg.std(ddof=1)) / abs(pos.mean() - neg.mean())


fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.3), sharey=True)
bins = np.linspace(-250, 2300, 60)
for ax, z in zip(axes, TARGETS):
    delta = 3 * (SIGMA_N + SIGMA_P) / (1 - z)  # separation giving the nominal Z'
    neg = rng.normal(MU_N, SIGMA_N, 96)
    pos = rng.normal(MU_N - delta, SIGMA_P, 96)
    ax.hist(neg, bins=bins, color="#2563eb", alpha=0.75, label="negative control")
    ax.hist(pos, bins=bins, color="#dc2626", alpha=0.75, label="positive control")
    ax.set_title(f"Z' = {zprime(neg, pos):.2f}", fontsize=11)
    ax.set_xlabel("Assay signal (a.u.)")
axes[0].set_ylabel("Number of wells")
axes[0].legend(fontsize=8, loc="upper center")
fig.tight_layout()
