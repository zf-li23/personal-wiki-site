# Half-lives of common positron emitters (log scale; values rounded from standard nuclear data) and the
# fraction of the activity left after the time needed to make, purify and inject a tracer. A: half-lives.
# B: surviving fraction 2^(-t / t_half) for a synthesis-to-injection time of 60 and 120 min; a nuclide
# decaying within minutes (15O, 13N) can only be used with reactions that take seconds to minutes, while
# 89Zr (3.3 d) leaves hours for conjugation chemistry and matches the circulation time of antibodies.
import matplotlib.pyplot as plt
import numpy as np

nuc = ["15O", "13N", "11C", "68Ga", "18F", "64Cu", "89Zr", "124I"]
t_half_min = np.array([2.04, 9.97, 20.4, 67.7, 109.8, 12.7 * 60, 78.4 * 60, 4.18 * 1440])
fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6))
a.barh(nuc, t_half_min)
a.set_xscale("log")
a.set_xlabel("half-life / min")
a.invert_yaxis()
a.set_title("A", loc="left")
for t, ls in ((60, "-"), (120, "--")):
    b.semilogy(nuc, 2.0 ** (-t / t_half_min), ls, marker="o", label=f"{t} min to injection")
b.set_ylabel("fraction of activity remaining")
b.set_ylim(1e-6, 2)
b.legend(frameon=False, fontsize=8)
b.tick_params(axis="x", labelsize=8)
b.set_title("B", loc="left")
fig.tight_layout()
