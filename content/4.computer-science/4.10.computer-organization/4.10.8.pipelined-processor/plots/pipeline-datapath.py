import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

fig, ax = plt.subplots(figsize=(11, 6.8))
ax.set_xlim(-0.2, 16.4)
ax.set_ylim(-0.8, 10.4)
ax.set_aspect("equal")
ax.axis("off")

BOX = "C0"
WIRE = "0.45"
CTRL = "C1"
REG = "C2"


def box(x0, y0, x1, y1, label, fs=10, ec=BOX):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=ec, lw=1.6))
    ax.text((x0 + x1) / 2, (y0 + y1) / 2, label, ha="center", va="center", fontsize=fs, weight="bold")


def mux(xc, yc, h, labels):
    w = 0.5
    ax.add_patch(Polygon([(xc - w / 2, yc + h / 2), (xc + w / 2, yc + h / 2 - 0.2),
                          (xc + w / 2, yc - h / 2 + 0.2), (xc - w / 2, yc - h / 2)],
                         closed=True, fill=False, ec=BOX, lw=1.6))
    n = len(labels)
    ys = [yc + h / 2 - (i + 0.5) * h / n for i in range(n)]
    for y, lab in zip(ys, labels):
        ax.text(xc - 0.12, y, lab, ha="center", va="center", fontsize=8)
    return ys


def wire(points, arrow=True, color=WIRE, ls="-"):
    xs, ys = zip(*points)
    ax.plot(xs, ys, color=color, lw=1.2, ls=ls)
    if arrow:
        (x0, y0), (x1, y1) = points[-2], points[-1]
        d = max(abs(x1 - x0), abs(y1 - y0))
        f = min(1.0, 0.2 / d) if d > 0 else 1.0
        ax.annotate("", xy=(x1, y1), xytext=(x1 - f * (x1 - x0), y1 - f * (y1 - y0)),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.2, shrinkA=0, shrinkB=0))


def dot(x, y):
    ax.plot([x], [y], "o", color=WIRE, ms=3.5)


def pipereg(x, name, fields):
    """Pipeline register: a tall bar, with its control fields stacked on top."""
    ax.add_patch(Rectangle((x, 0.9), 0.35, 6.4, facecolor=REG, alpha=0.18, ec=REG, lw=1.4))
    ax.text(x + 0.175, 0.65, name, ha="center", va="top", fontsize=8, weight="bold")
    for j, f in enumerate(fields):
        y0 = 7.5 + 0.55 * j
        ax.add_patch(Rectangle((x, y0), 0.35, 0.5, fill=False, ec=CTRL, lw=1.2))
        ax.text(x + 0.175, y0 + 0.25, f, ha="center", va="center", fontsize=6, color=CTRL)


# stage labels
for x, lab in [(2.2, "IF"), (6.0, "ID"), (9.3, "EX"), (12.5, "MEM"), (15.0, "WB")]:
    ax.text(x, 10.1, lab, ha="center", va="center", fontsize=11, weight="bold")

# IF stage
pcm = mux(0.6, 5.0, 1.2, ["1", "0"])            # PCSel: 1 = target from EX, 0 = PC + 4
box(1.1, 4.6, 1.8, 5.4, "PC")
box(2.5, 6.4, 3.2, 7.0, "+4", fs=9)
box(2.3, 3.6, 3.7, 5.2, "IMEM", fs=9)
pipereg(4.3, "IF/ID", [])

# ID stage
box(5.3, 3.4, 6.9, 6.2, "")
ax.text(6.1, 5.9, "RegFile", ha="center", va="center", fontsize=9, weight="bold")
for y, lab in [(5.4, "AddrA"), (4.8, "AddrB"), (4.2, "AddrD"), (3.7, "DataD")]:
    ax.text(5.36, y, lab, ha="left", va="center", fontsize=6.5)
box(5.3, 1.7, 6.7, 2.5, "ImmGen", fs=9)
box(5.3, 7.6, 6.7, 8.4, "Control", fs=9, ec=CTRL)
pipereg(7.5, "ID/EX", ["EX", "M", "WB"])

# EX stage
am = mux(8.5, 5.4, 1.2, ["1", "0"])             # ASel: 1 = PC, 0 = rs1
bm = mux(8.5, 3.7, 1.2, ["1", "0"])             # BSel: 1 = imm, 0 = rs2
ax.add_patch(Polygon([(9.1, 6.0), (10.1, 5.0), (10.1, 4.1), (9.1, 3.1), (9.1, 4.3), (9.35, 4.55), (9.1, 4.8)],
                     closed=True, fill=False, ec=BOX, lw=1.6))
ax.text(9.65, 4.55, "ALU", ha="center", va="center", fontsize=9.5, weight="bold")
box(8.4, 1.6, 9.6, 2.4, "Branch\nComp", fs=7.5)
pipereg(10.8, "EX/MEM", ["M", "WB"])

# MEM stage
box(11.7, 3.0, 13.2, 5.0, "")
ax.text(12.45, 4.75, "DMEM", ha="center", va="center", fontsize=9, weight="bold")
ax.text(11.77, 4.3, "Addr", ha="left", va="center", fontsize=6.5)
ax.text(11.77, 3.4, "DataW", ha="left", va="center", fontsize=6.5)
ax.text(13.13, 4.3, "DataR", ha="right", va="center", fontsize=6.5)
pipereg(13.8, "MEM/WB", ["WB"])

# WB stage
wbm = mux(15.0, 4.0, 1.2, ["1", "0"])           # WBSel: 1 = ALU result, 0 = DMEM (PC + 4 not drawn)

# IF wiring
wire([(0.85, 5.0), (1.1, 5.0)])
wire([(1.8, 5.0), (2.0, 5.0), (2.0, 4.4), (2.3, 4.4)])
dot(2.0, 5.0)
wire([(2.0, 5.0), (2.0, 6.7), (2.5, 6.7)])
dot(2.0, 6.7)
wire([(2.0, 6.7), (2.0, 7.0), (4.3, 7.0)])
ax.text(3.4, 7.08, "PC", fontsize=7, color=WIRE, va="bottom")
wire([(3.2, 6.7), (3.5, 6.7), (3.5, 9.2), (0.15, 9.2), (0.15, pcm[1]), (0.35, pcm[1])])
ax.text(1.0, 9.28, "PC + 4", fontsize=7, color=WIRE, va="bottom")
wire([(3.7, 4.4), (4.3, 4.4)])

# ID wiring: instruction fields
ax.plot([4.65, 4.95], [4.4, 4.4], color=WIRE, lw=1.2)
ax.plot([4.95, 4.95], [1.4, 8.0], color=WIRE, lw=1.2)
wire([(4.95, 5.4), (5.3, 5.4)])
wire([(4.95, 4.8), (5.3, 4.8)])
wire([(4.95, 2.1), (5.3, 2.1)])
wire([(4.95, 8.0), (5.3, 8.0)])
wire([(4.95, 1.4), (7.5, 1.4)])
ax.text(5.4, 1.48, "rd", fontsize=7, color=WIRE, va="bottom")
wire([(4.65, 7.0), (7.5, 7.0)])
wire([(6.9, 5.1), (7.5, 5.1)])
wire([(6.9, 4.4), (7.5, 4.4)])
wire([(6.7, 2.1), (7.5, 2.1)])
for j in range(3):
    wire([(6.7, 8.0), (7.1, 8.0), (7.1, 7.75 + 0.55 * j), (7.5, 7.75 + 0.55 * j)], color=CTRL)

# EX wiring
wire([(7.85, 7.0), (8.0, 7.0), (8.0, am[0]), (8.25, am[0])])
wire([(7.85, 5.1), (8.25, am[1])])
dot(8.05, 5.1)
wire([(8.05, 5.1), (8.05, 2.2), (8.4, 2.2)])
dot(7.95, 4.4)
wire([(7.85, 4.4), (7.95, 4.4), (7.95, bm[1]), (8.25, bm[1])])
dot(7.95, 2.8)
wire([(7.95, bm[1]), (7.95, 1.9), (8.4, 1.9)])
wire([(7.95, 2.8), (10.5, 2.8), (10.5, 3.4), (10.8, 3.4)])
ax.text(10.0, 2.86, "rs2", fontsize=6.5, color=WIRE, va="bottom")
wire([(7.85, 2.1), (8.15, 2.1), (8.15, bm[0]), (8.25, bm[0])])
wire([(8.75, 5.4), (9.1, 5.4)])
wire([(8.75, 3.7), (9.1, 3.7)])
wire([(10.1, 4.55), (10.8, 4.55)])
dot(10.45, 4.55)
wire([(10.45, 4.55), (10.45, 9.6), (0.05, 9.6), (0.05, pcm[0]), (0.35, pcm[0])])
ax.text(5.6, 9.68, "branch / jump target (ALU result)", fontsize=7, color=WIRE, va="bottom")
wire([(7.85, 1.4), (10.8, 1.4)])
wire([(9.6, 2.0), (10.1, 2.0), (10.1, -0.3), (0.6, -0.3), (0.6, 4.4)], color=CTRL, ls="--")
ax.text(5.0, -0.22, "PCSel (from the branch outcome)", fontsize=7, color=CTRL, va="bottom")
for j in range(2):
    wire([(7.85, 8.3 + 0.55 * j), (10.8, 7.75 + 0.55 * j)], color=CTRL)

# MEM wiring
wire([(11.15, 4.3), (11.7, 4.3)])
dot(11.4, 4.3)
wire([(11.4, 4.3), (11.4, 5.6), (13.8, 5.6)])
wire([(11.15, 3.4), (11.7, 3.4)])
wire([(13.2, 4.3), (13.8, 4.3)])
wire([(11.15, 1.4), (13.8, 1.4)])
wire([(11.15, 8.3), (13.8, 7.75)], color=CTRL)
wire([(11.15, 7.75), (12.45, 7.75), (12.45, 5.0)], color=CTRL, ls="--")
ax.text(12.5, 6.4, "MemRW", fontsize=6.5, color=CTRL, rotation=90)

# WB wiring
wire([(14.15, 5.6), (14.5, 5.6), (14.5, wbm[0]), (14.75, wbm[0])])
wire([(14.15, 4.3), (14.4, 4.3), (14.4, wbm[1]), (14.75, wbm[1])])
wire([(15.25, 4.0), (15.9, 4.0), (15.9, 0.2), (5.1, 0.2), (5.1, 3.7), (5.3, 3.7)])
ax.text(12.0, 0.28, "write-back data", fontsize=7, color=WIRE, va="bottom")
wire([(14.15, 1.4), (14.6, 1.4), (14.6, 0.5), (5.2, 0.5), (5.2, 4.2), (5.3, 4.2)])
ax.text(12.0, 0.58, "rd", fontsize=7, color=WIRE, va="bottom")
wire([(14.15, 7.75), (15.0, 7.75), (15.0, 4.6)], color=CTRL, ls="--")
ax.text(15.05, 6.4, "WBSel", fontsize=6.5, color=CTRL, rotation=90)
wire([(15.0, 7.75), (15.6, 7.75), (15.6, 6.6), (6.6, 6.6), (6.6, 6.2)], color=CTRL, ls="--")
ax.text(9.0, 6.65, "RegWEn", fontsize=6.5, color=CTRL, va="bottom")

fig.tight_layout()
