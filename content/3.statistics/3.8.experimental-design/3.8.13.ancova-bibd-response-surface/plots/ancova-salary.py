"""ANCOVA toy example: salary against working years by gender, separate and common-slope fits."""

import numpy as np
import matplotlib.pyplot as plt

salary = np.array([80, 50, 30, 20, 60, 78, 43, 103, 48, 80], float)
years = np.array([5, 3, 2, 1, 4, 3, 1, 5, 2, 4], float)
male = np.array([0] * 5 + [1] * 5)

X = np.column_stack([np.ones(10), years, male])
b = np.linalg.lstsq(X, salary, rcond=None)[0]   # common slope model
xbar = years.mean()
grid = np.linspace(0.5, 5.5, 50)

fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.0))
ax = axes[0]
for g, col, lab in ((0, "C0", "F"), (1, "C1", "M")):
    m = male == g
    ax.boxplot(salary[m], positions=[g], widths=0.4)
    ax.scatter(np.full(m.sum(), g) + 0.25, salary[m], color=col, s=18)
ax.set_xticks([0, 1], ["F", "M"])
ax.set_ylabel("salary")
ax.set_title("Ignoring years: large within-group spread")

ax = axes[1]
for g, col, lab in ((0, "C0", "F"), (1, "C1", "M")):
    m = male == g
    ax.scatter(years[m], salary[m], color=col, label=lab)
    line = b[0] + b[2] * g + b[1] * grid
    ax.plot(grid, line, color=col)
    adj = b[0] + b[2] * g + b[1] * xbar
    ax.plot([xbar], [adj], marker="D", color=col, ms=8, mec="black")
ax.axvline(xbar, color="gray", ls="--", lw=1)
ax.text(xbar + 0.05, 15, "mean years = 3", color="gray")
ax.set_xlabel("working years")
ax.set_ylabel("salary")
ax.set_title("Common-slope fit; diamonds = adjusted means")
ax.legend(loc="upper left")
for a in axes:
    a.grid(alpha=0.3)
fig.tight_layout()
