import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

fig, ax = plt.subplots(figsize=(10.5, 6.6))
ax.set_xlim(-0.3, 14.4)
ax.set_ylim(-0.2, 9.4)
ax.set_aspect("equal")
ax.axis("off")

BOX = "C0"
WIRE = "0.45"
CTRL = "C1"
REG = "C2"
FWD = "C3"


def box(x0, y0, x1, y1, label, fs=9, ec=BOX):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=ec, lw=1.6))
    ax.text((x0 + x1) / 2, (y0 + y1) / 2, label, ha="center", va="center", fontsize=fs, weight="bold")


def mux(xc, yc, h, labels, ec=BOX):
    w = 0.5
    ax.add_patch(Polygon([(xc - w / 2, yc + h / 2), (xc + w / 2, yc + h / 2 - 0.2),
                          (xc + w / 2, yc - h / 2 + 0.2), (xc - w / 2, yc - h / 2)],
                         closed=True, fill=False, ec=ec, lw=1.6))
    n = len(labels)
    ys = [yc + h / 2 - (i + 0.5) * h / n for i in range(n)]
    for y, lab in zip(ys, labels):
        ax.text(xc - 0.1, y, lab, ha="center", va="center", fontsize=6.5)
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


def dot(x, y, color=WIRE):
    ax.plot([x], [y], "o", color=color, ms=3.5)


def pipereg(x, name):
    ax.add_patch(Rectangle((x, 1.6), 0.35, 5.8, facecolor=REG, alpha=0.18, ec=REG, lw=1.4))
    ax.text(x + 0.175, 7.55, name, ha="center", va="bottom", fontsize=8, weight="bold")


for x, lab in [(2.4, "ID"), (6.6, "EX"), (10.7, "MEM"), (13.0, "WB")]:
    ax.text(x, 9.15, lab, ha="center", va="center", fontsize=11, weight="bold")

# pipeline registers and units
pipereg(0.6, "IF/ID")
pipereg(4.0, "ID/EX")
pipereg(9.0, "EX/MEM")
pipereg(12.0, "MEM/WB")
box(1.6, 3.6, 3.2, 6.4, "RegFile")
box(1.4, 7.9, 3.4, 8.7, "Hazard detection", fs=8, ec=CTRL)
box(5.0, 0.45, 7.4, 1.3, "Forwarding unit", fs=8, ec=FWD)
fa = mux(5.4, 5.6, 1.5, ["00", "10", "01"], ec=FWD)   # ForwardA
fb = mux(5.4, 3.0, 1.5, ["00", "10", "01"], ec=FWD)   # ForwardB
bs = mux(6.6, 3.4, 1.0, ["0", "1"])                    # BSel: 0 = rs2, 1 = imm
ax.add_patch(Polygon([(7.3, 6.2), (8.3, 5.1), (8.3, 4.1), (7.3, 3.0), (7.3, 4.3), (7.55, 4.6), (7.3, 4.9)],
                     closed=True, fill=False, ec=BOX, lw=1.6))
ax.text(7.85, 4.6, "ALU", ha="center", va="center", fontsize=9.5, weight="bold")
box(10.0, 3.0, 11.4, 5.0, "DMEM")
wb = mux(13.1, 4.2, 1.0, ["1", "0"])                   # WBSel: 1 = ALU result, 0 = memory data

# ID stage
wire([(0.95, 5.4), (1.6, 5.4)])
wire([(0.95, 4.8), (1.6, 4.8)])
ax.text(1.0, 5.48, "rs1", fontsize=6.5, va="bottom")
ax.text(1.0, 4.88, "rs2", fontsize=6.5, va="bottom")
wire([(3.2, 6.1), (4.0, 6.1)])
wire([(3.2, 3.9), (4.0, 3.9)])
wire([(0.95, 1.9), (4.0, 1.9)])
ax.text(1.0, 1.98, "imm, rs1, rs2, rd", fontsize=6.5, va="bottom")
wire([(0.95, 7.0), (1.2, 7.0), (1.2, 8.1), (1.4, 8.1)], color=CTRL)
ax.text(1.25, 7.25, "IF/ID.rs1, rs2", fontsize=6, color=CTRL)
wire([(4.17, 7.4), (4.17, 8.1), (3.4, 8.1)], color=CTRL)
ax.text(2.3, 7.65, "ID/EX.rd, load", fontsize=6, color=CTRL)
wire([(1.4, 8.5), (0.0, 8.5)], color=CTRL, ls="--")
ax.text(0.0, 8.58, "stall PC, IF/ID", fontsize=6.5, color=CTRL, va="bottom")
wire([(3.4, 8.5), (4.6, 8.5), (4.6, 7.4)], color=CTRL, ls="--")
ax.text(4.7, 8.0, "bubble", fontsize=6.5, color=CTRL)

# EX stage: register values and immediate
wire([(4.35, 6.1), (5.15, fa[0])])
wire([(4.35, 3.9), (4.5, 3.9), (4.5, fb[0]), (5.15, fb[0])])
wire([(5.65, 5.6), (7.3, 5.6)])
dot(5.9, 3.0)
wire([(5.65, 3.0), (5.9, 3.0), (5.9, bs[0]), (6.35, bs[0])])
wire([(5.9, 3.0), (5.9, 2.2), (8.7, 2.2), (8.7, 3.4), (9.0, 3.4)])
ax.text(7.6, 2.28, "store data", fontsize=6.5, color=WIRE, va="bottom")
wire([(4.35, 1.9), (6.2, 1.9), (6.2, bs[1]), (6.35, bs[1])])
wire([(6.85, 3.4), (7.3, 3.4)])
wire([(8.3, 4.6), (9.0, 4.6)])

# MEM stage
wire([(9.35, 4.4), (10.0, 4.4)])
dot(9.6, 4.4, FWD)
wire([(9.6, 4.4), (9.6, 5.5), (12.0, 5.5)])
dot(9.6, 5.5, FWD)
wire([(9.35, 3.4), (10.0, 3.4)])
wire([(11.4, 4.4), (12.0, 4.4)])

# WB stage
wire([(12.35, 5.5), (12.6, 5.5), (12.6, wb[0]), (12.85, wb[0])])
wire([(12.35, 3.95), (12.85, wb[1])])
dot(13.7, 4.2, FWD)
wire([(13.35, 4.2), (13.7, 4.2), (13.7, 0.15), (1.3, 0.15), (1.3, 3.9), (1.6, 3.9)])
ax.text(9.5, 0.2, "write-back data", fontsize=6.5, color=WIRE, va="bottom")

# forwarding paths
wire([(9.6, 5.5), (9.6, 7.0), (4.9, 7.0), (4.9, fa[1]), (5.15, fa[1])], color=FWD)
dot(4.9, fa[1], FWD)
wire([(4.9, fa[1]), (4.9, fb[1]), (5.15, fb[1])], color=FWD)
ax.text(6.0, 7.08, "from EX/MEM (previous instruction)", fontsize=6.5, color=FWD, va="bottom")
dot(4.7, 0.15, FWD)
wire([(4.7, 0.15), (4.7, fb[2]), (5.15, fb[2])], color=FWD)
dot(4.7, fb[2], FWD)
wire([(4.7, fb[2]), (4.7, fa[2]), (5.15, fa[2])], color=FWD)
ax.text(2.0, 0.2, "from MEM/WB", fontsize=6.5, color=FWD, va="bottom")

# forwarding unit inputs and outputs
wire([(4.17, 1.6), (4.17, 0.9), (5.0, 0.9)], color=FWD)
ax.text(4.25, 0.98, "rs1, rs2", fontsize=6, color=FWD, va="bottom")
wire([(9.17, 1.6), (9.17, 1.05), (7.4, 1.05)], color=FWD)
ax.text(7.5, 1.12, "EX/MEM.rd", fontsize=6, color=FWD, va="bottom")
wire([(12.17, 1.6), (12.17, 0.7), (7.4, 0.7)], color=FWD)
ax.text(10.0, 0.77, "MEM/WB.rd", fontsize=6, color=FWD, va="bottom")
wire([(5.4, 1.3), (5.4, 2.25)], color=FWD, ls="--")
wire([(6.0, 1.3), (6.0, 4.55), (5.4, 4.55), (5.4, 4.85)], color=FWD, ls="--")
ax.text(5.45, 1.4, "ForwardB", fontsize=6, color=FWD, rotation=90)
ax.text(6.05, 3.9, "ForwardA", fontsize=6, color=FWD, rotation=90)

fig.tight_layout()
