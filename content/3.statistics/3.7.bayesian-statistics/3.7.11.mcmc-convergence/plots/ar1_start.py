"""AR(1) chain theta_t = 0.99 theta_{t-1} + eps_t, eps_t ~ N(0, 1 - 0.99^2), stationary distribution N(0, 1).
Left: started from a draw of the stationary distribution. Right: started at 100; the dashed curve is
E(theta_t | theta_0 = 100) = 100 * 0.99^t, and the vertical line marks t = 389, where it falls below 2."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
rho, T = 0.99, 1000
sd = np.sqrt(1 - rho ** 2)


def ar1(start):
    x = np.empty(T + 1)
    x[0] = start
    for t in range(1, T + 1):
        x[t] = rho * x[t - 1] + sd * rng.normal()
    return x


t = np.arange(T + 1)
good = ar1(rng.normal())
bad = ar1(100.0)
burn = int(np.ceil(np.log(0.02) / np.log(rho)))

fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
ax = axes[0]
ax.plot(t, good, lw=0.7)
for h in (-2, 2):
    ax.axhline(h, color="C3", lw=0.8)
ax.set_title("Start drawn from N(0, 1)")
ax.set_xlabel("iteration t")
ax.set_ylabel("θ")

ax = axes[1]
ax.plot(t, bad, lw=0.7)
ax.plot(t, 100 * rho ** t, "--", color="gray", lw=1, label="E(θ_t | θ_0 = 100)")
for h in (-2, 2):
    ax.axhline(h, color="C3", lw=0.8)
ax.axvline(burn, color="k", ls=":", lw=1)
ax.text(burn + 15, 80, f"t = {burn}", fontsize=9)
ax.set_title("Start at θ_0 = 100")
ax.set_xlabel("iteration t")
ax.legend(frameon=False, fontsize=9)
fig.tight_layout()
