"""Issue slots of a 4-wide core over 12 cycles under four ways of running threads A-D."""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

COL = {"A": "C0", "B": "C1", "C": "C2", "D": "C3"}
W, CYC = 4, 12

# slots used by each thread when it runs alone (cycle-by-cycle issue width, 0 = stalled)
alone = {
    "A": [3, 1, 0, 0, 0, 2, 4, 1, 0, 2, 3, 1],
    "B": [2, 2, 1, 0, 3, 1, 0, 0, 0, 0, 2, 2],
    "C": [1, 3, 2, 2, 0, 1, 1, 0, 3, 1, 0, 2],
    "D": [4, 0, 1, 2, 1, 0, 2, 3, 1, 0, 1, 1],
}


def superscalar():
    return [[("A", alone["A"][c])] for c in range(CYC)]


def coarse():
    # thread A runs until its long stall (cycles 2-4); switching costs one cycle
    order = ["A"] * 2 + [None] + ["B"] * 4 + [None] + ["C"] * 4
    out, k = [], {"A": 0, "B": 0, "C": 0}
    for t in order:
        if t is None:
            out.append([])
            continue
        seq = [x for x in alone[t] if x > 0]
        out.append([(t, seq[k[t]])])
        k[t] += 1
    return out


def fine():
    # a different ready thread every cycle, round robin
    out, k = [], {t: 0 for t in COL}
    for c in range(CYC):
        t = "ABCD"[c % 4]
        seq = [x for x in alone[t] if x > 0]
        out.append([(t, seq[k[t] % len(seq)])])
        k[t] += 1
    return out


def smt():
    # slots in one cycle are filled from several threads
    out = []
    for c in range(CYC):
        free, row = W, []
        # at most two threads issue in one cycle (instructions are fetched from two threads)
        for t in "ABCD"[c % 4:] + "ABCD"[:c % 4]:
            n = min(free, alone[t][c])
            if n and len(row) < 2:
                row.append((t, n))
                free -= n
        out.append(row)
    return out


panels = [("superscalar", superscalar()), ("coarse-grained MT", coarse()),
          ("fine-grained MT", fine()), ("SMT (2 threads per cycle)", smt())]
fig, axes = plt.subplots(1, 4, figsize=(10.5, 4.6), sharey=True)
for ax, (title, rows) in zip(axes, panels):
    for c, row in enumerate(rows):
        x = 0
        for t, n in row:
            for _ in range(n):
                ax.add_patch(Rectangle((x + 0.06, c + 0.06), 0.88, 0.88, facecolor=COL[t], alpha=0.75))
                ax.text(x + 0.5, c + 0.5, t, ha="center", va="center", fontsize=7, color="white")
                x += 1
        for e in range(x, W):
            ax.add_patch(Rectangle((e + 0.06, c + 0.06), 0.88, 0.88, fill=False, edgecolor="0.7", lw=0.6))
    ax.set_xlim(0, W)
    ax.set_ylim(CYC, 0)
    ax.set_xticks([])
    ax.set_title(title, fontsize=10)
    ax.set_aspect("equal")
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
axes[0].set_ylabel("cycle (time runs down)")
axes[0].set_yticks(range(0, CYC + 1, 2))
fig.text(0.5, 0.02, "issue slots (empty squares = wasted slots)", ha="center", fontsize=9)
fig.tight_layout(rect=(0, 0.04, 1, 1))
