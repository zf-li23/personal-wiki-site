# Estimating RNA half-lives from a metabolic-labeling pulse. After a pulse of length t, the fraction of a
# transcript that is newly made is f = 1 - exp(-k t) with decay constant k = ln2 / t_half, if the
# transcript is at steady state. A: f as a function of half-life for 1 h and 4 h pulses. B: probability that
# a read from a new transcript carries at least one T>C conversion (needed to call it "new"): with n
# uridines per read, incorporation fraction p of 4sU and conversion efficiency c, the per-U conversion
# probability is e = p * c and P = 1 - (1 - e)^n, for e = 0.02 and 0.05.
import matplotlib.pyplot as plt
import numpy as np

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6))
th = np.logspace(-0.5, 2, 200)  # half-lives in hours
for t, ls in ((1, "-"), (4, "--")):
    a.semilogx(th, 1 - np.exp(-np.log(2) * t / th), ls, label=f"{t} h pulse")
a.set_xlabel("RNA half-life / h")
a.set_ylabel("fraction newly synthesized")
a.legend(frameon=False)
a.set_title("A", loc="left")
n = np.arange(0, 61)
for e in (0.02, 0.05):
    b.plot(n, 1 - (1 - e) ** n, label=f"per-U conversion {e:.2f}")
b.set_xlabel("uridines in the read, n")
b.set_ylabel("P(at least one T>C)")
b.legend(frameon=False)
b.set_title("B", loc="left")
fig.tight_layout()
