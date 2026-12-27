"""Why covariate balance matters: simulated variety trial with soil nitrate as covariate."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
slope, gap = 0.1, 1.2
n = 8


def panel(ax, xa, xb, title):
    ya = 2.6 + slope * xa + rng.normal(0, 0.15, n)
    yb = 2.6 + gap + slope * xb + rng.normal(0, 0.15, n)
    x = np.r_[xa, xb]
    y = np.r_[ya, yb]
    g = np.r_[np.zeros(n), np.ones(n)]
    X = np.column_stack([np.ones(2 * n), x, g])
    b = np.linalg.lstsq(X, y, rcond=None)[0]
    grid = np.linspace(3, 21, 20)
    ax.scatter(xa, ya, color="C0", label="variety A")
    ax.scatter(xb, yb, color="C1", label="variety B")
    ax.plot(grid, b[0] + b[1] * grid, color="C0")
    ax.plot(grid, b[0] + b[2] + b[1] * grid, color="C1")
    unadj = yb.mean() - ya.mean()
    ax.set_title(f"{title}\nunadjusted diff {unadj:.1f}, adjusted diff {b[2]:.1f}")
    ax.set_xlabel("soil nitrate-N before planting (mg/kg)")
    ax.set_ylabel("grain yield (t/ha)")
    ax.grid(alpha=0.3)


fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
xs = np.linspace(5, 19, n)
panel(axes[0], xs + rng.normal(0, 0.3, n), xs + rng.normal(0, 0.3, n), "Balanced covariate")
panel(axes[1], np.linspace(4, 13, n), np.linspace(11, 20, n), "Imbalanced covariate")
axes[0].legend(loc="upper left")
fig.tight_layout()
