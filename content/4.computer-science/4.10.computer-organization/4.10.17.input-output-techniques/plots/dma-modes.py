import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# Who uses the memory bus in each memory cycle under the three DMA modes.
# The device produces one word every 4 memory cycles; 6 words are transferred.
n_cycles = 28
dev_period = 4
first_word = 2
words = [first_word + k * dev_period for k in range(6)]

fig, ax = plt.subplots(figsize=(10.5, 3.9))
rows = ["CPU stopped\n(burst)", "cycle stealing", "alternating\n(time-sliced)"]
H = 0.6
CPU, DMA, IDLE = "C0", "C1", "0.85"


def cell(x, y, w, color, label=None):
    ax.add_patch(Rectangle((x, y), w, H, facecolor=color, edgecolor="0.3", lw=0.5,
                           alpha=0.85 if color != IDLE else 0.5))
    if label:
        ax.text(x + w / 2, y + H / 2, label, ha="center", va="center", fontsize=7, color="white")


# Mode 1: DMA holds the bus from the first request until the last word, CPU is idle for memory.
y = 2.0
hold_start, hold_end = words[0], words[-1] + 1
for c in range(n_cycles):
    if hold_start <= c < hold_end:
        cell(c, y, 1, DMA if c in words else IDLE, "D" if c in words else None)
    else:
        cell(c, y, 1, CPU, "C")

# Mode 2: the device steals one memory cycle whenever it has a word ready.
y = 1.0
for c in range(n_cycles):
    cell(c, y, 1, DMA if c in words else CPU, "D" if c in words else "C")

# Mode 3: every memory cycle is split; first half for DMA, second half for the CPU.
y = 0.0
for c in range(n_cycles):
    cell(c, y, 0.5, DMA if c in words else IDLE, None)
    cell(c + 0.5, y, 0.5, CPU, None)

for k, name in enumerate(rows):
    ax.text(-0.4, 2.0 - k + H / 2, name, ha="right", va="center", fontsize=9)
for w in words:
    ax.annotate("", xy=(w + 0.5, 2.0 + H + 0.05), xytext=(w + 0.5, 2.0 + H + 0.45),
                arrowprops=dict(arrowstyle="->", lw=0.9, color="0.4"))
ax.text(n_cycles + 0.3, 2.0 + H + 0.3, "device has\na word ready", fontsize=8, va="center", color="0.4")

ax.add_patch(Rectangle((0, -0.9), 0.8, 0.35, facecolor=CPU, alpha=0.85))
ax.text(1.0, -0.72, "CPU memory access", va="center", fontsize=8)
ax.add_patch(Rectangle((7, -0.9), 0.8, 0.35, facecolor=DMA, alpha=0.85))
ax.text(8.0, -0.72, "DMA transfer", va="center", fontsize=8)
ax.add_patch(Rectangle((13, -0.9), 0.8, 0.35, facecolor=IDLE, alpha=0.5))
ax.text(14.0, -0.72, "bus held or slot unused", va="center", fontsize=8)
ax.text(n_cycles / 2, -1.35, "memory cycles", ha="center", fontsize=9)

ax.set_xlim(-4.2, n_cycles + 3.5)
ax.set_ylim(-1.6, 3.4)
ax.axis("off")
fig.tight_layout()
