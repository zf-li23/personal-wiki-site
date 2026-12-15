# A toy model of nanopore signal. Each position of a strand is read through a pore whose current depends on
# the k = 3 nucleotides inside it; every one of the 4^3 = 64 k-mers has a fixed mean level (drawn once from a
# seeded generator, so the numbers are illustrative, not those of any real pore). The motor enzyme advances
# the strand in steps whose dwell times are exponentially distributed; measurement noise is Gaussian.
# A: raw current for the sequence (many dwell samples per k-mer). B: the same sequence with one adenine
# replaced by a modified base that shifts the level of the three k-mers covering it; the shift is visible
# only if it is larger than the noise and the neighboring levels do not mask it. C: a homopolymer run gives
# a long plateau without steps, so its length must be estimated from the dwell time alone.
import itertools

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(0)
k = 3
kmers = ["".join(p) for p in itertools.product("ACGT", repeat=k)]
level = {m: rng.normal(70, 12) for m in kmers}  # mean current in pA (toy values)
noise = 2.5


def dwells(seq):
    return 1 + rng.geometric(0.08, len(seq) - k + 1)  # dwell samples of each k-mer


def signal(seq, dwell, shift=None):
    out = []
    for i in range(len(seq) - k + 1):
        mu = level[seq[i:i + k]] + (shift.get(i, 0.0) if shift else 0.0)
        out.append(rng.normal(mu, noise, dwell[i]))
    return np.concatenate(out)


seq = "GATTACAGCTAGGCATCGA"
mod_pos = seq.index("A", 6)
dw = dwells(seq)  # the same dwell times in A and B, so that only the level differs
sig = signal(seq, dw)
shift = {i: 9.0 for i in range(len(seq) - k + 1) if i <= mod_pos < i + k}
sig_mod = signal(seq, dw, shift)
hp = "CGTAAAAAAAAGTC"
sig_hp = signal(hp, dwells(hp))

fig, axs = plt.subplots(3, 1, figsize=(7.2, 6.4))
for ax, y, title in zip(axs, (sig, sig_mod, sig_hp),
                        ("A  unmodified strand " + seq, "B  one A replaced by a modified base (shift +9 pA in 3 k-mers)",
                         "C  homopolymer run CGTAAAAAAAAGTC")):
    ax.plot(y, lw=0.8)
    ax.set_title(title, fontsize=9, loc="left")
    ax.set_ylabel("current / pA")
axs[2].set_xlabel("sample index (time)")
fig.tight_layout()
