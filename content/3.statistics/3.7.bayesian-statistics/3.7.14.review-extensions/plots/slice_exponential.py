"""Slice sampler for the Exp(1) target: the slice {theta: u < exp(-theta)} = (0, -log u),
one update drawn as a vertical then a horizontal uniform move, and the histogram of 5000 draws."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)

n = 5000
theta = np.empty(n)
th = 1.0
for t in range(n):
    u = rng.uniform(0, np.exp(-th))
    th = rng.uniform(0, -np.log(u))
    theta[t] = th

grid = np.linspace(0, 5, 400)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 3.8))

ax1.plot(grid, np.exp(-grid), color="C0", label="p(θ | y) = exp(-θ)")
th0 = 0.8
u0 = 0.25
ax1.plot([th0, th0], [0, np.exp(-th0)], color="gray", ls=":")
ax1.plot(th0, u0, "o", color="C1")
ax1.annotate("1. u ~ U(0, p(θ(t-1) | y))", (th0, u0), xytext=(1.4, 0.55),
             arrowprops=dict(arrowstyle="->", color="gray"))
ax1.plot([0, -np.log(u0)], [u0, u0], color="C1", lw=3, label="slice (0, -log u)")
ax1.plot(2.3, u0, "s", color="C2")
ax1.annotate("2. θ(t) ~ U(slice)", (2.3, u0), xytext=(2.6, 0.4),
             arrowprops=dict(arrowstyle="->", color="gray"))
ax1.set_xlabel("θ")
ax1.set_ylabel("density / u")
ax1.set_title("One slice-sampling update")
ax1.legend(loc="upper right")

ax2.hist(theta, bins=60, density=True, alpha=0.5, color="C0", label="5000 slice draws")
ax2.plot(grid, np.exp(-grid), color="C3", label="Exp(1) density")
ax2.set_xlim(0, 6)
ax2.set_xlabel("θ")
ax2.set_title("Draws versus target")
ax2.legend()
fig.tight_layout()
