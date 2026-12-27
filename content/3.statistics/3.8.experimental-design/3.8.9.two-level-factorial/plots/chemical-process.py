"""Chemical process 2^2 design: the design square with totals and the fitted plane in natural units."""

import numpy as np
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.4))

# Left: the four runs as corners of a square in coded units
corners = {"(1)": (-1, -1, 80), "a": (1, -1, 100), "b": (-1, 1, 60), "ab": (1, 1, 90)}
ax1.plot([-1, 1, 1, -1, -1], [-1, -1, 1, 1, -1], color="C0", lw=1.5)
for lab, (x, y, tot) in corners.items():
    ax1.plot(x, y, "o", color="C0", ms=8)
    ax1.annotate(f"{lab} = {tot}", (x, y), textcoords="offset points",
                 xytext=(0, 10 if y > 0 else -18), ha="center")
ax1.set_xlim(-1.6, 1.6)
ax1.set_ylim(-1.6, 1.6)
ax1.set_xticks([-1, 1])
ax1.set_xticklabels(["- (15%)", "+ (25%)"])
ax1.set_yticks([-1, 1])
ax1.set_yticklabels(["- (1 lb)", "+ (2 lb)"])
ax1.set_xlabel("A: reactant concentration")
ax1.set_ylabel("B: amount of catalyst")
ax1.set_title("Design square with treatment totals (n = 3)")
ax1.set_aspect("equal")

# Right: fitted main-effects model in natural units
conc = np.linspace(15, 25, 101)
cat = np.linspace(1, 2, 101)
C, K = np.meshgrid(conc, cat)
yhat = 18.333 + 0.833 * C - 5.000 * K
cs = ax2.contourf(C, K, yhat, levels=12, cmap="viridis", alpha=0.85)
cl = ax2.contour(C, K, yhat, levels=[20, 22, 24, 26, 28, 30, 32, 34], colors="k", linewidths=0.8)
ax2.clabel(cl, fmt="%d", fontsize=8)
fig.colorbar(cs, ax=ax2, label="predicted yield")
ax2.set_xlabel("reactant concentration (%)")
ax2.set_ylabel("catalyst (pounds)")
ax2.set_title("Fitted yield = 18.33 + 0.833 conc - 5.00 cat")
fig.tight_layout()
