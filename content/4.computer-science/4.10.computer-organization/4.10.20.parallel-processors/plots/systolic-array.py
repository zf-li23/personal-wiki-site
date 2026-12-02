"""Weight-stationary systolic array computing Y = X W for a 3x3 example: skewed inputs enter from
the left, partial sums flow down, and each cell does one multiply-accumulate per cycle."""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

fig, ax = plt.subplots(figsize=(7.6, 5.0))
N = 3
for i in range(N):          # row i holds W[i][*]
    for j in range(N):
        x, y = 2 + 1.4 * j, 4 - 1.2 * i
        ax.add_patch(Rectangle((x, y), 1.0, 0.8, facecolor="C0", alpha=0.18, edgecolor="C0", lw=1.2))
        ax.text(x + 0.5, y + 0.5, f"w{i + 1}{j + 1}", ha="center", va="center", fontsize=9)
        ax.text(x + 0.5, y + 0.18, "MAC", ha="center", va="center", fontsize=6, color="0.4")
        if j < N - 1:
            ax.add_patch(FancyArrowPatch((x + 1.0, y + 0.4), (x + 1.4, y + 0.4), arrowstyle="-|>", mutation_scale=8, color="C1"))
        if i < N - 1:
            ax.add_patch(FancyArrowPatch((x + 0.5, y), (x + 0.5, y - 0.4), arrowstyle="-|>", mutation_scale=8, color="C2"))
    # skewed input stream for row i: x_{t,i} enters at cycle t + i
    y = 4 - 1.2 * i + 0.4
    for t in range(N):
        ax.text(1.55 - 0.55 * (t + i), y, f"x{t + 1}{i + 1}", ha="center", va="center", fontsize=8, color="C1")
    ax.add_patch(FancyArrowPatch((1.75, y), (2.0, y), arrowstyle="-|>", mutation_scale=8, color="C1"))
for j in range(N):
    x = 2 + 1.4 * j + 0.5
    ax.add_patch(FancyArrowPatch((x, 4 - 1.2 * (N - 1)), (x, 4 - 1.2 * (N - 1) - 0.45), arrowstyle="-|>", mutation_scale=8, color="C2"))
    ax.text(x, 4 - 1.2 * (N - 1) - 0.7, f"Y col {j + 1}", ha="center", va="center", fontsize=9, color="C2")
ax.text(4.1, 5.15, "weights stay in place (loaded once)", ha="center", fontsize=9)
ax.text(-1.2, 1.0, "activations x flow right,\nskewed by one cycle per row", fontsize=8, color="C1")
ax.text(6.4, 2.3, "partial sums\nflow down", fontsize=8, color="C2")
ax.set_xlim(-1.4, 7.4)
ax.set_ylim(0.3, 5.5)
ax.axis("off")
