# Approximate cost of sequencing one human genome, rounded from public estimates (order of magnitude only;
# the exact values depend on what is counted: reagents, coverage, amortized instruments). The dashed line is
# the cost if it had merely halved every two years from the 2001 value (a "Moore's-law" reference).
import matplotlib.pyplot as plt
import numpy as np

year = np.array([2001, 2004, 2007, 2008, 2010, 2012, 2015, 2019, 2023])
cost = np.array([1e8, 2e7, 1e7, 1e6, 3e4, 7e3, 4e3, 1e3, 2e2])

fig, ax = plt.subplots(figsize=(6.4, 3.8))
ax.semilogy(year, cost, "o-", lw=1.6, ms=5, label="approximate cost per genome")
t = np.linspace(2001, 2023, 100)
ax.semilogy(t, 1e8 * 2.0 ** (-(t - 2001) / 2), "--", lw=1.2, color="0.5", label="halving every 2 years")
ax.annotate("capillary (Sanger)\nsequencing", (2003.5, 3e7), xytext=(2001.2, 2e5), fontsize=9,
            arrowprops=dict(arrowstyle="->", lw=0.8))
ax.annotate("reversible-terminator\nSBS arrives", (2008, 1e6), xytext=(2011.2, 3e6), fontsize=9,
            arrowprops=dict(arrowstyle="->", lw=0.8))
ax.set_xlabel("year")
ax.set_ylabel("cost per genome / US$ (approximate)")
ax.set_ylim(1e2, 3e8)
ax.legend(frameon=False, fontsize=9, loc="upper right")
fig.tight_layout()
