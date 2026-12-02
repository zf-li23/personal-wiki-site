"""Amdahl's law (fixed problem size) against Gustafson's law (problem grows with p)."""
import matplotlib.pyplot as plt
import numpy as np

p = np.unique(np.round(np.logspace(0, 10, 200, base=2)).astype(int))
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))

for f in (0.5, 0.9, 0.99, 0.999):
    s = 1 / ((1 - f) + f / p)
    ax1.plot(p, s, label=f"f = {f}")
    ax1.axhline(1 / (1 - f), color="0.6", lw=0.6, ls=":")
ax1.plot(p, p, "k--", lw=0.8, label="linear")
ax1.set_xscale("log", base=2)
ax1.set_yscale("log", base=2)
ax1.set_xlabel("processors p")
ax1.set_ylabel("speedup")
ax1.set_title("Amdahl: fixed problem size (strong scaling)", fontsize=10)
ax1.legend(fontsize=8, loc="upper left")

for s_frac in (0.01, 0.1, 0.5):
    scaled = s_frac + (1 - s_frac) * p
    ax2.plot(p, scaled, label=f"serial fraction s = {s_frac}")
ax2.plot(p, p, "k--", lw=0.8, label="linear")
ax2.set_xscale("log", base=2)
ax2.set_yscale("log", base=2)
ax2.set_xlabel("processors p")
ax2.set_ylabel("scaled speedup")
ax2.set_title("Gustafson: problem grows with p (weak scaling)", fontsize=10)
ax2.legend(fontsize=8, loc="upper left")

fig.tight_layout()
