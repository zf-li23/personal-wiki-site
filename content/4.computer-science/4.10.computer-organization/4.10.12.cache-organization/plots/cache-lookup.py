"""Lookup hardware of a direct-mapped cache and a 2-way set-associative cache."""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch

BOX = "C0"
WIRE = "0.45"
HIT = "C3"


def field(ax, x0, y0, widths, labels, h=0.6):
    """Draw an address split into fields from left (high bits) to right."""
    x = x0
    for w, lab in zip(widths, labels):
        ax.add_patch(Rectangle((x, y0), w, h, fill=False, ec=BOX, lw=1.5))
        ax.text(x + w / 2, y0 + h / 2, lab, ha="center", va="center", fontsize=9)
        x += w
    return x


def array(ax, x0, y0, rows, title, wd=2.6):
    """Draw a tag/data array with columns V, Tag, Data; returns column centres."""
    cols = [(0.5, "V"), (1.3, "Tag"), (wd, "Data (block)")]
    h = 0.42
    x = x0
    centres = []
    for w, lab in cols:
        ax.text(x + w / 2, y0 + 0.15, lab, ha="center", va="bottom", fontsize=8)
        for r in range(rows):
            hl = r == 2
            ax.add_patch(Rectangle((x, y0 - (r + 1) * h), w, h, fill=hl, fc=(0.85, 0.45, 0.1, 0.25),
                                   ec=BOX, lw=1.0))
        centres.append(x + w / 2)
        x += w
    ax.text((x0 + x) / 2, y0 + 0.55, title, ha="center", va="bottom", fontsize=9, style="italic")
    return centres, y0 - 3 * h + h / 2   # y of the highlighted row


def wire(ax, pts, arrow=True, color=WIRE):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=1.2)
    if arrow:
        ax.annotate("", xy=pts[-1], xytext=pts[-2],
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.2, shrinkA=0, shrinkB=0))


def unit(ax, x, y, label, w=0.7, h=0.5):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02",
                                fill=False, ec=BOX, lw=1.5))
    ax.text(x, y, label, ha="center", va="center", fontsize=9, weight="bold")


fig, axes = plt.subplots(1, 2, figsize=(11, 5.6))
for ax in axes:
    ax.set_xlim(0, 10)
    ax.set_ylim(-1.2, 8.2)
    ax.set_aspect("equal")
    ax.axis("off")

# Panel 1: direct-mapped
ax = axes[0]
ax.set_title("Direct-mapped cache", fontsize=11)
end = field(ax, 1.0, 7.3, [3.2, 2.2, 1.6], ["Tag (t bits)", "Index (s bits)", "Offset (b)"])
(cv, ct, cd), yrow = array(ax, 1.6, 6.0, 8, "one line per index")
# index selects a row
wire(ax, [(5.3, 7.3), (5.3, 6.6), (0.9, 6.6), (0.9, yrow), (1.6, yrow)])
ax.text(0.85, 4.8, "decode", ha="right", va="center", fontsize=8, rotation=90)
# tag compare
unit(ax, 3.0, 1.6, "=")
wire(ax, [(ct, yrow - 0.21), (ct, 2.2), (3.1, 2.2), (3.1, 1.85)])
wire(ax, [(2.6, 7.3), (2.6, 7.0), (0.5, 7.0), (0.5, 1.6), (2.65, 1.6)])
unit(ax, 2.0, 0.4, "AND")
wire(ax, [(cv, yrow - 0.21), (cv, 0.9), (1.85, 0.9), (1.85, 0.65)])
wire(ax, [(3.0, 1.35), (3.0, 0.9), (2.15, 0.9), (2.15, 0.65)])
wire(ax, [(2.0, 0.15), (2.0, -0.6)], color=HIT)
ax.text(2.0, -0.75, "Hit", ha="center", va="top", fontsize=10, color=HIT, weight="bold")
# offset selects the word
unit(ax, 6.0, 1.0, "MUX", w=1.0)
wire(ax, [(cd, yrow - 0.21), (cd, 1.7), (5.8, 1.7), (5.8, 1.25)])
wire(ax, [(7.8, 7.3), (7.8, 1.0), (6.5, 1.0)])
wire(ax, [(6.0, 0.75), (6.0, -0.6)])
ax.text(6.0, -0.75, "Data word", ha="center", va="top", fontsize=10)

# Panel 2: 2-way set-associative
ax = axes[1]
ax.set_title("2-way set-associative cache", fontsize=11)
field(ax, 1.4, 7.3, [3.6, 1.8, 1.6], ["Tag (t + 1 bits)", "Set (s - 1)", "Offset (b)"])
h = 0.42
yidx = 6.0 - 2.5 * h
cs = []
for k, x0 in enumerate((0.3, 5.5)):
    (cv, ct, cd), yrow = array(ax, x0, 6.0, 4, f"way {k}", wd=2.2)
    cs.append((cv, ct, cd))
    unit(ax, ct, 2.8, "=", w=0.7, h=0.6)
    wire(ax, [(ct, yrow - 0.21), (ct, 3.1)])
    wire(ax, [(cv, yrow - 0.21), (cv, 2.65), (ct - 0.35, 2.65)])
(cv0, ct0, cd0), (cv1, ct1, cd1) = cs
# set index selects one row in each way
wire(ax, [(6.3, 7.3), (6.3, 6.75), (0.12, 6.75), (0.12, yidx), (0.3, yidx)])
wire(ax, [(5.32, 6.75), (5.32, yidx), (5.5, yidx)])
# tag bus to both comparators
wire(ax, [(3.2, 7.3), (3.2, 7.05), (4.75, 7.05), (4.75, 2.95)], arrow=False)
wire(ax, [(4.75, 2.95), (ct0 + 0.35, 2.95)])
wire(ax, [(4.75, 2.95), (ct1 - 0.35, 2.95)])
# hit = OR of the two way hits
unit(ax, 1.45, 0.4, "OR")
wire(ax, [(ct0, 2.5), (ct0, 0.65)])
wire(ax, [(ct1, 2.5), (ct1, 2.05), (1.65, 2.05), (1.65, 0.65)])
wire(ax, [(1.45, 0.15), (1.45, -0.6)], color=HIT)
ax.text(1.45, -0.75, "Hit", ha="center", va="top", fontsize=10, color=HIT, weight="bold")
# data of the hitting way
unit(ax, 7.6, 0.4, "2:1 MUX", w=1.4)
wire(ax, [(cd0, yrow - 0.21), (cd0, 1.4), (7.3, 1.4), (7.3, 0.65)])
wire(ax, [(cd1, yrow - 0.21), (cd1, 1.0), (7.9, 1.0), (7.9, 0.65)])
ax.plot([ct1 + 0.35, 9.0, 9.0, 8.3], [2.8, 2.8, 0.4, 0.4], color=WIRE, lw=1.0, ls="--")
ax.text(9.1, 1.6, "way select", ha="left", va="center", fontsize=7, color=WIRE, rotation=90)
wire(ax, [(7.6, 0.15), (7.6, -0.6)])
ax.text(7.6, -0.75, "Data word", ha="center", va="top", fontsize=10)

fig.tight_layout()
