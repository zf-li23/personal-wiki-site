"""Marginal prior density of one correlation under the LKJ(eta) distribution on d x d correlation
matrices: (omega + 1) / 2 ~ Beta(eta - 1 + d/2, eta - 1 + d/2). Left: d = 2; right: d = 5."""

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

r = np.linspace(-0.999, 0.999, 801)
etas = [0.5, 1, 2, 5, 10, 50]
styles = ["-", "--", "-.", ":", "-", "--"]

fig, axes = plt.subplots(1, 2, figsize=(11, 3.8), sharey=True)
for ax, d in zip(axes, [2, 5]):
    for eta, ls in zip(etas, styles):
        a = eta - 1 + d / 2
        dens = stats.beta.pdf((r + 1) / 2, a, a) / 2
        ax.plot(r, dens, ls, lw=1.6, label=f"eta = {eta}")
    ax.set_title(f"d = {d}")
    ax.set_xlabel("correlation")
    ax.set_xlim(-1, 1)
    ax.set_ylim(0, 4.2)
axes[0].set_ylabel("marginal prior density")
axes[1].legend(frameon=False, fontsize=9)
fig.tight_layout()
