import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

COLORS = ["C0", "C1", "C2"]
NAMES = ["lw", "sw", "add"]
STAGES = {"lw": ["IF", "ID", "EX", "MEM", "WB"],
          "sw": ["IF", "ID", "EX", "MEM"],
          "add": ["IF", "ID", "EX", "WB"]}

fig, ax = plt.subplots(figsize=(10, 4.6))


def block(x, w, y, color, text, fs=8):
    ax.add_patch(Rectangle((x, y - 0.35), w, 0.7, facecolor=color, alpha=0.25, edgecolor=color, lw=1.2))
    ax.text(x + w / 2, y, text, ha="center", va="center", fontsize=fs)


# single-cycle: one 740 ps cycle per instruction
y = 5.0
for i, name in enumerate(NAMES):
    block(i * 740, 740, y, COLORS[i], name, fs=9)

# multicycle: 270 ps cycles, a different number of steps per instruction
y = 3.8
t = 0
for i, name in enumerate(NAMES):
    ax.text(t + 135 * len(STAGES[name]), y + 0.45, name, ha="center", va="bottom", fontsize=8)
    for st in STAGES[name]:
        block(t, 270, y, COLORS[i], st)
        t += 270
ax.text(t + 40, y, NAMES[-1] + " ends at %d ps" % t, va="center", fontsize=8)

# five-stage pipeline: 250 ps cycles, one instruction started per cycle
for i, name in enumerate(NAMES):
    y = 2.4 - 0.8 * i
    for k, st in enumerate(["IF", "ID", "EX", "MEM", "WB"]):
        block((i + k) * 250, 250, y, COLORS[i], st)
    ax.text(-60, y, name, ha="right", va="center", fontsize=9)

ax.text(-60, 5.0, "single-cycle", ha="right", va="center", fontsize=9, weight="bold")
ax.text(-60, 3.8, "multicycle", ha="right", va="center", fontsize=9, weight="bold")
ax.text(-60, 3.05, "pipelined", ha="right", va="center", fontsize=9, weight="bold")
for x in (2220, 1750):
    ax.axvline(x, color="0.6", lw=0.8, ls=":")
ax.text(2220, 5.55, "2220 ps", ha="center", fontsize=8)
ax.text(1750, 2.85, "1750 ps", ha="center", fontsize=8)

ax.set_xlim(-900, 3700)
ax.set_ylim(0.4, 5.8)
ax.set_yticks([])
ax.set_xticks(range(0, 3501, 500))
ax.set_xlabel("time (ps)")
for side in ("left", "right", "top"):
    ax.spines[side].set_visible(False)
fig.tight_layout()
