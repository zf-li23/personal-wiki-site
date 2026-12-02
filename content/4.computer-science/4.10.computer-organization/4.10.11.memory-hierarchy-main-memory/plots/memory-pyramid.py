import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# Levels from top (fastest) to bottom (largest); typical 2025 orders of magnitude.
levels = [
    ("Registers", "< 1 ns", "~1 KiB per core"),
    ("L1 cache (SRAM)", "~1 ns", "32-64 KiB per core"),
    ("L2 cache (SRAM)", "3-5 ns", "1-3 MiB per core"),
    ("L3 cache (SRAM)", "10-20 ns", "tens of MiB, shared"),
    ("Main memory (DRAM)", "60-120 ns", "16 GiB - 1 TiB"),
    ("SSD (NAND flash)", "10-100 us", "1-30 TB"),
    ("Hard disk", "5-10 ms", "10-30 TB"),
    ("Tape / archive", "seconds - minutes", "PB-scale libraries"),
]

fig, ax = plt.subplots(figsize=(9.6, 5.6))
n = len(levels)
top_y, bot_y = n, 0.0
apex_half, base_half = 0.35, 4.0
colors = ["C0", "C0", "C0", "C0", "C1", "C2", "C2", "C3"]

for i, (name, lat, cap) in enumerate(levels):
    y1 = n - i
    y0 = y1 - 1
    hw1 = apex_half + (base_half - apex_half) * (top_y - y1) / (top_y - bot_y)
    hw0 = apex_half + (base_half - apex_half) * (top_y - y0) / (top_y - bot_y)
    poly = Polygon([(-hw0, y0), (hw0, y0), (hw1, y1), (-hw1, y1)], closed=True,
                   fc=colors[i], alpha=0.30, ec=colors[i], lw=1.4)
    ax.add_patch(poly)
    ax.text(0, y0 + 0.5, name, ha="center", va="center", fontsize=10, weight="bold")
    ax.text(4.5, y0 + 0.5, lat, ha="left", va="center", fontsize=9.5)
    ax.text(6.9, y0 + 0.5, cap, ha="left", va="center", fontsize=9.5)

ax.text(4.5, n + 0.35, "Access latency", ha="left", fontsize=10, weight="bold")
ax.text(6.9, n + 0.35, "Typical capacity", ha="left", fontsize=10, weight="bold")

ax.annotate("", xy=(-4.8, n - 0.2), xytext=(-4.8, 0.2),
            arrowprops=dict(arrowstyle="->", lw=1.4, color="0.4"))
ax.text(-5.05, n / 2, "faster, smaller,\nhigher cost per bit", rotation=90,
        ha="center", va="center", fontsize=9.5)
ax.annotate("", xy=(-4.2, 0.2), xytext=(-4.2, n - 0.2),
            arrowprops=dict(arrowstyle="->", lw=1.4, color="0.4"))
ax.text(-4.45, n / 2, "slower, larger,\nlower cost per bit", rotation=90,
        ha="center", va="center", fontsize=9.5)

ax.plot([-4.0, 10.6], [3.0, 3.0], ls="--", lw=0.9, color="0.5")
ax.text(10.6, 3.08, "volatile", ha="right", va="bottom", fontsize=8.5, color="0.4")
ax.text(10.6, 2.92, "non-volatile", ha="right", va="top", fontsize=8.5, color="0.4")

ax.set_xlim(-5.6, 10.8)
ax.set_ylim(-0.2, n + 0.8)
ax.axis("off")
fig.tight_layout()
