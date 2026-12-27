"""Plasma etch 2^3 experiment: AC interaction plot and contours of the reduced model."""

import numpy as np
import matplotlib.pyplot as plt

# replicates in standard order (1), a, b, ab, c, ac, bc, abc
y = np.array([[550, 604], [669, 650], [633, 601], [642, 635],
              [1037, 1052], [749, 868], [1075, 1063], [729, 860]], float)
A = np.array([-1, 1, -1, 1, -1, 1, -1, 1])
C = np.array([-1, -1, -1, -1, 1, 1, 1, 1])
means = y.mean(axis=1)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.4))
for c, ls, mk, lab in [(-1, "--", "o", "C low (275 W)"), (1, "-", "s", "C high (325 W)")]:
    m = [means[(A == a) & (C == c)].mean() for a in (-1, 1)]
    ax1.plot([0.80, 1.20], m, ls=ls, marker=mk, lw=1.8, label=lab)
    pts = y[(C == c)].ravel()
    gaps = np.repeat(np.where(A[C == c] == -1, 0.80, 1.20), 2)
    ax1.scatter(gaps + (0.01 if c > 0 else -0.01), pts, s=12, alpha=0.5)
ax1.set_xticks([0.80, 1.20])
ax1.set_xlabel("A: gap (cm)")
ax1.set_ylabel("etch rate")
ax1.set_title("AC interaction (averaged over B)")
ax1.legend()
ax1.grid(alpha=0.3)

gap = np.linspace(0.8, 1.2, 101)
power = np.linspace(275, 325, 101)
G, P = np.meshgrid(gap, power)
yhat = -5415.375 + 4354.6875 * G + 21.485 * P - 15.3625 * G * P
cs = ax2.contourf(G, P, yhat, levels=14, cmap="viridis", alpha=0.85)
cl = ax2.contour(G, P, yhat, levels=np.arange(600, 1100, 50), colors="k", linewidths=0.8)
ax2.clabel(cl, fmt="%d", fontsize=8)
fig.colorbar(cs, ax=ax2, label="predicted etch rate")
ax2.set_xlabel("gap (cm)")
ax2.set_ylabel("power (W)")
ax2.set_title("Reduced model y ~ A * C in natural units")
fig.tight_layout()
