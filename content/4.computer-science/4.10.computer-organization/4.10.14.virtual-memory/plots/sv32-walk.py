"""Sv32 two-level page-table walk: from satp and a virtual address to a physical address."""
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

BOX = "C0"
WIRE = "0.45"
HL = (0.85, 0.45, 0.1, 0.28)

fig, ax = plt.subplots(figsize=(10, 6.4))
ax.set_xlim(0, 15)
ax.set_ylim(0, 9.6)
ax.set_aspect("equal")
ax.axis("off")


def fields(x0, y0, widths, labels, h=0.6, sub=None):
    x = x0
    out = []
    for k, (w, lab) in enumerate(zip(widths, labels)):
        ax.add_patch(Rectangle((x, y0), w, h, fill=False, ec=BOX, lw=1.5))
        ax.text(x + w / 2, y0 + h / 2, lab, ha="center", va="center", fontsize=9)
        if sub:
            ax.text(x + w / 2, y0 + h + 0.08, sub[k], ha="center", va="bottom", fontsize=7, color=WIRE)
        out.append(x + w / 2)
        x += w
    return out


def table(x0, ytop, title, hl_row):
    """A 1024-entry page table drawn as 6 rows; one highlighted PTE."""
    w, h = 2.6, 0.45
    ax.text(x0 + w / 2, ytop + 0.12, title, ha="center", va="bottom", fontsize=9, style="italic")
    for r in range(6):
        ax.add_patch(Rectangle((x0, ytop - (r + 1) * h), w, h, fill=(r == hl_row), fc=HL, ec=BOX, lw=1.0))
    ax.text(x0 + w / 2, ytop - (hl_row + 0.5) * h, "PPN | flags", ha="center", va="center", fontsize=8)
    ax.text(x0 + w + 0.08, ytop - 0.5 * h, "entry 0", ha="left", va="center", fontsize=7, color=WIRE)
    return x0, ytop - 0.5 * h, ytop - (hl_row + 0.5) * h


def arrow(pts, color=WIRE, ls="-"):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=1.2, ls=ls)
    ax.annotate("", xy=pts[-1], xytext=pts[-2],
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.2, shrinkA=0, shrinkB=0))


# virtual address
ax.text(4.2, 9.25, "virtual address (32 bits)", ha="left", va="center", fontsize=9)
vpn1, vpn0, voff = fields(4.2, 8.2, [2.2, 2.2, 2.6], ["VPN[1]", "VPN[0]", "page offset"],
                          sub=["31-22", "21-12", "11-0"])
# satp
ax.text(0.3, 9.25, "satp", ha="left", va="center", fontsize=9)
fields(0.1, 8.2, [1.0, 1.0, 1.4], ["MODE", "ASID", "PPN"])

# level-1 (root) table
x1, base1, row1 = table(1.6, 6.6, "root table (level 1)", 2)
arrow([(2.8, 8.2), (2.8, 7.7), (0.9, 7.7), (0.9, base1), (1.6, base1)])
ax.text(0.85, 6.0, "x 4096", ha="right", va="center", fontsize=8, rotation=90)
arrow([(vpn1, 8.2), (vpn1, row1), (4.2, row1)])
ax.text(vpn1 + 0.1, 6.85, "x 4", ha="left", va="center", fontsize=8)
ax.text(5.4, row1 - 0.35, "pointer PTE: R = W = X = 0", ha="left", va="center", fontsize=7, color=WIRE)

# level-0 (leaf) table
x2, base2, row2 = table(8.8, 6.6, "second-level table (level 0)", 3)
arrow([(2.9, row1 - 0.22), (2.9, 2.6), (8.3, 2.6), (8.3, base2), (8.8, base2)])
ax.text(5.6, 2.75, "PTE.PPN x 4096", ha="center", va="bottom", fontsize=8)
arrow([(vpn0, 8.2), (vpn0, 7.4), (7.9, 7.4), (7.9, row2), (8.8, row2)])
ax.text(7.95, 7.0, "x 4", ha="left", va="center", fontsize=8)
ax.text(11.5, row2, "leaf PTE:\nR, W or X set", ha="left", va="center", fontsize=7, color=WIRE)

# physical address
ax.text(8.6, 1.55, "physical address (34 bits)", ha="left", va="center", fontsize=9)
pp, poff = fields(8.6, 0.3, [3.4, 2.6], ["PPN[1] | PPN[0]  (22 bits)", "page offset"])
arrow([(10.1, row2 - 0.22), (10.1, 0.9)])
arrow([(voff, 8.2), (voff, 7.75), (13.9, 7.75), (13.9, 0.9), (poff + 0.6, 0.9)], ls="--")
ax.text(14.0, 4.5, "copied unchanged", ha="left", va="center", fontsize=8, rotation=90, color=WIRE)
