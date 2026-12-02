"""Simulated miss rate of row-major and column-major traversal of an n x n matrix of doubles.

Cache: 32 KiB, 64-byte blocks, 8-way set-associative, LRU replacement.
"""
from collections import OrderedDict

import matplotlib.pyplot as plt


class Cache:
    def __init__(self, size, block, ways):
        self.block, self.ways = block, ways
        self.nsets = size // (block * ways)
        self.sets = [OrderedDict() for _ in range(self.nsets)]
        self.misses = 0

    def access(self, addr):
        blk = addr // self.block
        s = self.sets[blk % self.nsets]
        tag = blk // self.nsets
        if tag in s:
            s.move_to_end(tag)      # mark as most recently used
            return
        self.misses += 1
        if len(s) >= self.ways:
            s.popitem(last=False)   # evict the least recently used block
        s[tag] = True


def miss_rate(n, order):
    c = Cache(32 * 1024, 64, 8)
    if order == "row":
        for i in range(n):
            for j in range(n):
                c.access((i * n + j) * 8)
    else:
        for j in range(n):
            for i in range(n):
                c.access((i * n + j) * 8)
    return c.misses / (n * n)


ns = list(range(16, 641))
row_ns = list(range(16, 641, 48))
row = [miss_rate(n, "row") for n in row_ns]
col = [miss_rate(n, "col") for n in ns]
bad = [n for n in ns if n % 64 == 0]

fig, ax = plt.subplots(figsize=(8, 4.2))
ax.plot(ns, col, "-", lw=0.8, label="column-major traversal (i inner)")
ax.plot(bad, [col[n - 16] for n in bad], "o", ms=4, color="C0")
ax.plot(row_ns, row, "s-", ms=4, lw=1.5, label="row-major traversal (j inner)")
ax.axvline(512, color="0.6", ls=":", lw=1)
ax.set_xlabel("matrix dimension n (8-byte elements, row-major storage)")
ax.set_ylabel("miss rate")
ax.set_ylim(0, 1.05)
ax.set_xlim(0, 650)
ax.set_title("32 KiB, 8-way, 64 B blocks, LRU; dots: n a multiple of 64", fontsize=10)
ax.legend(fontsize=8, loc="upper left")
ax.grid(alpha=0.3)
fig.tight_layout()
