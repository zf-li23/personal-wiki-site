"""Simulated miss rates on synthetic traces: effect of block size, capacity and associativity.

Trace A mixes a cyclic sequential scan (spatial locality) with Zipf-distributed accesses to
scattered hot words (temporal locality, little spatial locality). Trace B touches small
objects at random addresses, each read word by word, chosen with power-law popularity.
Numbers come from this simulation only; they show the shape of the trade-offs, not data
of a real processor.
"""
from collections import OrderedDict

import matplotlib.pyplot as plt
import numpy as np


class Cache:
    def __init__(self, size, block, ways=None):
        self.block = block
        lines = size // block
        self.ways = lines if ways is None else ways     # None: fully associative
        self.nsets = lines // self.ways
        self.sets = [OrderedDict() for _ in range(self.nsets)]
        self.misses = 0

    def run(self, trace):
        for addr in trace:
            blk = addr // self.block
            s = self.sets[blk % self.nsets]
            tag = blk // self.nsets
            if tag in s:
                s.move_to_end(tag)
                continue
            self.misses += 1
            if len(s) >= self.ways:
                s.popitem(last=False)
            s[tag] = True
        return self.misses / len(trace)


rng = np.random.default_rng(0)
N = 200_000
scan = (np.arange(N) * 4) % (64 * 1024)
hot = rng.integers(0, 2**18, size=4096) * 4 + 2**20
rank = np.minimum(rng.zipf(1.3, size=N), 4096) - 1
trace = np.where(rng.random(N) < 0.5, scan, hot[rank]).tolist()

M = 1000
start = rng.integers(0, 2**20, size=M) * 4
length = rng.choice([4, 8, 8, 16, 32, 64, 128], size=M)
popularity = np.arange(1, M + 1) ** -1.0
objects = rng.choice(M, size=60_000, p=popularity / popularity.sum())
trace_b = [a for o in objects for a in range(int(start[o]), int(start[o] + length[o]), 4)]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.3))

# Panel 1: miss rate against block size, direct-mapped
blocks = [16, 32, 64, 128, 256]
for size in (1024, 4096, 16384, 65536):
    rates = [Cache(size, b, 1).run(trace) for b in blocks]
    ax1.plot(blocks, rates, "o-", ms=4, label=f"{size // 1024} KiB")
ax1.set_xscale("log", base=2)
ax1.set_xticks(blocks, [str(b) for b in blocks])
ax1.set_xlabel("block size (bytes)")
ax1.set_ylabel("miss rate")
ax1.set_title("Trace A, direct-mapped: miss rate vs. block size", fontsize=10)
ax1.legend(title="capacity", fontsize=8, title_fontsize=8)
ax1.grid(alpha=0.3)

# Panel 2: 3C decomposition (direct-mapped, 32-byte blocks) and the effect of associativity
sizes = [1024, 2048, 4096, 8192, 16384, 32768, 65536]
compulsory = len({a // 32 for a in trace_b}) / len(trace_b)
comp, cap, conf, two, four = [], [], [], [], []
for size in sizes:
    full = Cache(size, 32).run(trace_b)
    direct = Cache(size, 32, 1).run(trace_b)
    comp.append(compulsory)
    cap.append(full - compulsory)
    conf.append(direct - full)
    two.append(Cache(size, 32, 2).run(trace_b))
    four.append(Cache(size, 32, 4).run(trace_b))
x = np.arange(len(sizes))
ax2.bar(x, comp, color="C0", label="compulsory")
ax2.bar(x, cap, bottom=comp, color="C1", label="capacity")
ax2.bar(x, conf, bottom=np.add(comp, cap), color="C2", label="conflict (direct-mapped)")
ax2.plot(x, two, "k_", ms=18, mew=2, label="total, 2-way")
ax2.plot(x, four, "_", color="C3", ms=18, mew=2, label="total, 4-way")
ax2.set_xticks(x, [f"{s // 1024}" for s in sizes])
ax2.set_xlabel("capacity (KiB), 32-byte blocks")
ax2.set_ylabel("miss rate")
ax2.set_title("Trace B: 3C decomposition and associativity", fontsize=10)
ax2.legend(fontsize=8)
ax2.grid(alpha=0.3, axis="y")

fig.tight_layout()
