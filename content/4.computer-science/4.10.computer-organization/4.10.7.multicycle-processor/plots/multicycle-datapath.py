import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

fig, ax = plt.subplots(figsize=(10.5, 6.6))
ax.set_xlim(-0.2, 16.3)
ax.set_ylim(-0.9, 9.8)
ax.set_aspect("equal")
ax.axis("off")

BOX = "C0"
WIRE = "0.45"
CTRL = "C1"


def box(x0, y0, x1, y1, label, fs=10, top=False):
    ax.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False, ec=BOX, lw=1.6))
    y = y1 - 0.3 if top else (y0 + y1) / 2
    ax.text((x0 + x1) / 2, y, label, ha="center", va="center", fontsize=fs, weight="bold")


def mux(xc, yc, h, labels):
    """Vertical multiplexer; labels from top to bottom; returns input y positions."""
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


def port(x, y, text, ha):
    ax.text(x, y, text, ha=ha, va="center", fontsize=7.5)


# components
pcm = mux(0.6, 5.0, 1.2, ["1", "0"])            # PCSrc: 1 = ALUOut, 0 = ALU result
box(1.1, 4.6, 1.9, 5.4, "PC")
box(2.6, 6.9, 3.8, 7.5, "OldPC", fs=9)
iom = mux(2.9, 4.4, 1.2, ["1", "0"])            # IorD: 1 = ALUOut, 0 = PC
box(3.5, 3.0, 5.0, 5.8, "Memory", fs=9, top=True)
port(3.57, 4.4, "Addr", "left")
port(3.57, 3.4, "WD", "left")
port(4.93, 4.4, "RD", "right")
box(5.8, 4.8, 6.6, 5.8, "IR")
box(5.8, 2.9, 6.6, 3.7, "MDR", fs=9)
box(7.6, 3.6, 9.2, 6.6, "", fs=9.5)
ax.text(8.2, 6.3, "RegFile", ha="center", va="center", fontsize=9.5, weight="bold")
for y, lab in [(5.9, "A1"), (5.3, "A2"), (4.7, "A3")]:
    port(7.67, y, lab, "left")
port(8.9, 6.45, "WD", "center")
port(9.13, 5.7, "RD1", "right")
port(9.13, 4.2, "RD2", "right")
box(7.6, 1.8, 9.0, 2.6, "ImmGen", fs=9)
box(9.8, 5.4, 10.4, 6.0, "A")
box(9.8, 3.9, 10.4, 4.5, "B")
am = mux(11.1, 6.3, 1.8, ["0", "1", "2"])       # ALUSrcA: 0 = PC, 1 = OldPC, 2 = A
bm = mux(11.1, 3.6, 1.8, ["0", "1", "2"])       # ALUSrcB: 0 = B, 1 = 4, 2 = Imm
ax.add_patch(Polygon([(11.7, 6.6), (12.8, 5.4), (12.8, 3.9), (11.7, 2.7), (11.7, 4.3), (12.0, 4.65), (11.7, 5.0)],
                     closed=True, fill=False, ec=BOX, lw=1.6))
ax.text(12.3, 4.65, "ALU", ha="center", va="center", fontsize=10, weight="bold")
box(13.4, 4.3, 14.3, 5.0, "ALUOut", fs=8)
wbm = mux(15.2, 4.6, 1.8, ["0", "1", "2"])      # WBSel: 0 = ALUOut, 1 = MDR, 2 = PC

# PC, OldPC and memory address
wire([(0.85, 5.0), (1.1, 5.0)])
wire([(1.9, 5.0), (2.2, 5.0), (2.2, iom[1]), (2.65, iom[1])])
dot(2.2, 5.0)
wire([(2.2, 5.0), (2.2, 7.2), (2.6, 7.2)])
dot(2.2, 7.2)
wire([(2.2, 7.2), (2.2, 8.2), (10.5, 8.2), (10.5, am[0]), (10.85, am[0])])
dot(10.5, 8.2)
wire([(10.5, 8.2), (14.75, 8.2), (14.75, wbm[2]), (14.95, wbm[2])])
ax.text(5.0, 8.3, "PC", fontsize=8, color=WIRE, va="bottom")
wire([(3.8, 7.2), (10.7, 7.2), (10.7, am[1]), (10.85, am[1])])
ax.text(5.0, 7.3, "OldPC", fontsize=8, color=WIRE, va="bottom")
wire([(3.15, 4.4), (3.5, 4.4)])

# memory read data to IR and MDR
wire([(5.0, 4.4), (5.4, 4.4), (5.4, 5.3), (5.8, 5.3)])
dot(5.4, 4.4)
wire([(5.4, 4.4), (5.4, 3.3), (5.8, 3.3)])

# instruction fields
wire([(6.6, 5.3), (7.0, 5.3)], arrow=False)
ax.plot([7.0, 7.0], [2.2, 5.9], color=WIRE, lw=1.2)
for y, lab in [(5.9, "rs1"), (5.3, "rs2"), (4.7, "rd")]:
    wire([(7.0, y), (7.6, y)])
    ax.text(7.05, y + 0.08, lab, fontsize=6.5, va="bottom")
wire([(7.0, 2.2), (7.6, 2.2)])
ax.text(7.05, 2.28, "inst", fontsize=6.5, va="bottom")
wire([(7.0, 2.2), (7.0, 0.1)])
ax.text(7.05, 0.5, "opcode, funct", fontsize=6.5)

# MDR to write-back multiplexer
wire([(6.6, 3.1), (6.8, 3.1), (6.8, 1.3), (14.6, 1.3), (14.6, wbm[1]), (14.95, wbm[1])])
ax.text(12.6, 1.38, "MDR", fontsize=8, color=WIRE, va="bottom")

# register file outputs, A and B
wire([(9.2, 5.7), (9.8, 5.7)])
wire([(9.2, 4.2), (9.8, 4.2)])
wire([(10.4, 5.7), (10.85, am[2])])
wire([(10.4, 4.2), (10.85, bm[0])])
dot(10.55, 4.2)
wire([(10.55, 4.2), (10.55, 0.6), (3.35, 0.6), (3.35, 3.4), (3.5, 3.4)])
ax.text(5.0, 0.68, "B (store data)", fontsize=8, color=WIRE, va="bottom")
ax.text(10.55, bm[1], "4", ha="center", va="center", fontsize=9, weight="bold")
wire([(10.7, bm[1]), (10.85, bm[1])])
wire([(9.0, 2.2), (10.75, 2.2), (10.75, bm[2]), (10.85, bm[2])])

# ALU and ALUOut
wire([(11.35, 6.3), (11.7, 6.3)])
wire([(11.35, 3.6), (11.7, 3.6)])
wire([(12.8, 4.65), (13.4, 4.65)])
dot(13.1, 4.65)
wire([(13.1, 4.65), (13.1, 9.0), (0.1, 9.0), (0.1, pcm[1]), (0.35, pcm[1])])
ax.text(5.0, 9.08, "ALU result", fontsize=8, color=WIRE, va="bottom")
wire([(14.3, 4.65), (14.45, 4.65), (14.45, wbm[0]), (14.95, wbm[0])])
dot(14.45, 4.65)
wire([(14.45, 4.65), (14.45, 8.6), (0.3, 8.6), (0.3, pcm[0]), (0.35, pcm[0])])
dot(2.45, 8.6)
wire([(2.45, 8.6), (2.45, iom[0]), (2.65, iom[0])])
ax.text(5.0, 8.68, "ALUOut", fontsize=8, color=WIRE, va="bottom")

# write-back
wire([(15.45, 4.6), (15.9, 4.6), (15.9, 9.5), (8.9, 9.5), (8.9, 6.6)])
ax.text(11.0, 9.58, "write-back data", fontsize=8, color=WIRE, va="bottom")

# controller
box(0.4, -0.8, 16.1, 0.1, "Control unit (FSM)", fs=10)
signals = [(0.6, 4.4, "PCSrc", True), (1.5, 4.6, "PCEn", True), (2.9, 3.8, "IorD", True),
           (3.2, 6.9, "OldPCWrite", True), (4.25, 3.0, "MemWrite", True),
           (9.1, 3.6, "RegWrite", True), (11.1, 2.7, "ALUSrcB", True), (12.2, 3.25, "ALUOp", True),
           (12.6, 3.68, "taken", False), (15.2, 3.7, "WBSel", True)]
for x, y, lab, up in signals:
    if up:
        wire([(x, 0.1), (x, y)], color=CTRL, ls="--")
    else:
        wire([(x, y), (x, 0.1)], color=CTRL, ls="--")
    ax.text(x + 0.05, 0.2, lab, ha="left", va="bottom", fontsize=6.5, color=CTRL, rotation=90)
wire([(5.65, 0.1), (5.65, 4.95), (5.8, 4.95)], color=CTRL, ls="--")
ax.text(5.7, 0.2, "IRWrite", ha="left", va="bottom", fontsize=6.5, color=CTRL, rotation=90)
wire([(11.5, 0.1), (11.5, 5.15), (11.1, 5.15), (11.1, 5.4)], color=CTRL, ls="--")
ax.text(11.55, 0.2, "ALUSrcA", ha="left", va="bottom", fontsize=6.5, color=CTRL, rotation=90)

fig.tight_layout()
