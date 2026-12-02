import numpy as np
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.0))

# Left: probability that at least one disk of an N-disk array fails within one year,
# assuming independent exponential lifetimes: 1 - exp(-N * 8760 / MTTF).
hours_per_year = 8760
N = np.arange(1, 201)
for k, mttf in enumerate([1.0e6, 2.5e6]):
    p = 1 - np.exp(-N * hours_per_year / mttf)
    ax1.plot(N, p, color=f"C{k}", lw=2, label=f"MTTF = {mttf / 1e6:.1f} million h")
ax1.set_xlabel("number of disks N")
ax1.set_ylabel("P(at least one failure in a year)")
ax1.set_ylim(0, 1)
ax1.grid(alpha=0.3)
ax1.legend(frameon=False)
ax1.set_title("Arrays fail more often than disks")

# Right: probability that rebuilding a RAID 5 array of 8 disks reads all
# 7 surviving disks without an unrecoverable read error (Poisson model).
cap_tb = np.linspace(1, 30, 300)
bits_read = 7 * cap_tb * 1e12 * 8
for k, ure in enumerate([1e-14, 1e-15]):
    ax2.plot(cap_tb, np.exp(-bits_read * ure), color=f"C{k + 2}", lw=2, label=f"URE rate {ure:.0e} per bit")
ax2.set_xlabel("capacity per disk / TB")
ax2.set_ylabel("P(rebuild without URE)")
ax2.set_ylim(0, 1)
ax2.grid(alpha=0.3)
ax2.legend(frameon=False)
ax2.set_title("RAID 5 rebuild, 8 disks")

fig.tight_layout()
