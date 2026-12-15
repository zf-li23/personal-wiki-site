"""Simulated surface plasmon resonance sensorgrams for 1:1 binding, R(t) = R_eq (1 - exp(-(k_on c + k_off) t))
during association and R(t) = R_0 exp(-k_off t) during dissociation, with R_eq = R_max c / (c + K_d).
Left: five concentrations of a compound with k_on = 1e5 /M/s and k_off = 1e-3 /s (K_d = 10 nM). Right: two
compounds with the same K_d = 10 nM and the same concentration (30 nM), one fast-on and fast-off, one
slow-on and slow-off; the dissociation phases differ by a factor of 100 in time."""

import numpy as np
import matplotlib.pyplot as plt


def sensorgram(t, c, kon, koff, t_end_assoc, rmax=100.0):
    kd = koff / kon
    req = rmax * c / (c + kd)
    r = np.where(
        t <= t_end_assoc,
        req * (1 - np.exp(-(kon * c + koff) * t)),
        0.0,
    )
    r0 = req * (1 - np.exp(-(kon * c + koff) * t_end_assoc))
    r = np.where(t > t_end_assoc, r0 * np.exp(-koff * (t - t_end_assoc)), r)
    return r


fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.6))
t = np.linspace(0, 1500, 3000)
for c, col in zip([2.5e-9, 10e-9, 40e-9, 160e-9, 640e-9], ["#93c5fd", "#60a5fa", "#3b82f6", "#2563eb", "#1e3a8a"]):
    axes[0].plot(t, sensorgram(t, c, 1e5, 1e-3, 600), color=col, lw=1.8, label=f"{c*1e9:g} nM")
axes[0].axvline(600, color="0.6", lw=0.7, ls=":")
axes[0].set_xlabel("Time (s)")
axes[0].set_ylabel("Response (RU)")
axes[0].set_title("$k_\\mathrm{on} = 10^5\\,\\mathrm{M^{-1}\\,s^{-1}}$, $k_\\mathrm{off} = 10^{-3}\\,\\mathrm{s^{-1}}$", fontsize=9)
axes[0].legend(fontsize=7, title="concentration", title_fontsize=7)

t2 = np.linspace(0, 3000, 3000)
c = 30e-9
axes[1].plot(t2, sensorgram(t2, c, 1e6, 1e-2, 300), color="#dc2626", lw=2, label="fast: $k_\\mathrm{off} = 10^{-2}\\,\\mathrm{s^{-1}}$ ($\\tau = 100$ s)")
axes[1].plot(t2, sensorgram(t2, c, 1e4, 1e-4, 300), color="#16a34a", lw=2, label="slow: $k_\\mathrm{off} = 10^{-4}\\,\\mathrm{s^{-1}}$ ($\\tau = 10^4$ s)")
axes[1].axvline(300, color="0.6", lw=0.7, ls=":")
axes[1].set_xlabel("Time (s)")
axes[1].set_title("Same $K_\\mathrm{d} = 10$ nM, different kinetics", fontsize=9)
axes[1].legend(fontsize=7, loc="upper right")
fig.tight_layout()
