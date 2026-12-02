import matplotlib.pyplot as plt

H = 0.7          # waveform height
GAP = 1.25       # vertical spacing between signals


def level(ax, y, pts, color):
    """Single-bit waveform: pts is a list of (t, value) with value 0 or 1 (step changes)."""
    xs, ys = [], []
    for k, (t, v) in enumerate(pts):
        if k > 0:
            xs.append(t)
            ys.append(ys[-1])
        xs.append(t)
        ys.append(y + v * H)
    ax.plot(xs, ys, color=color, lw=1.6)


def bus(ax, y, segs, color, slope=0.25):
    """Bus waveform: segs is a list of (t0, t1, label); label None means invalid, 'Z' means high-Z."""
    for t0, t1, lab in segs:
        if lab == "Z":
            ax.plot([t0, t1], [y + H / 2, y + H / 2], color=color, lw=1.4)
            continue
        a, b = t0 + slope / 2, t1 - slope / 2
        ax.plot([t0, a, b, t1], [y + H / 2, y + H, y + H, y + H / 2], color=color, lw=1.6)
        ax.plot([t0, a, b, t1], [y + H / 2, y, y, y + H / 2], color=color, lw=1.6)
        if lab is None:
            ax.fill_between([a, b], y, y + H, color=color, alpha=0.18, hatch="///", lw=0)
        else:
            ax.text((t0 + t1) / 2, y + H / 2, lab, ha="center", va="center", fontsize=9)


def dim(ax, t0, t1, y, label):
    ax.annotate("", xy=(t0, y), xytext=(t1, y), arrowprops=dict(arrowstyle="<->", lw=1.0, color="0.35"))
    ax.text((t0 + t1) / 2, y + 0.08, label, ha="center", va="bottom", fontsize=9.5)


fig, (axr, axw) = plt.subplots(1, 2, figsize=(11, 4.6))

# Read cycle: CE# and OE# low, WE# high; data valid t_AA after the address.
names = ["Address", "CE#", "OE#", "WE#", "Data"]
ys = [GAP * (len(names) - 1 - i) for i in range(len(names))]
for ax in (axr, axw):
    for nm, y in zip(names, ys):
        ax.text(-0.3, y + H / 2, nm, ha="right", va="center", fontsize=10)

bus(axr, ys[0], [(0, 1, None), (1, 6, "read address"), (6, 9, "next address")], "C0")
level(axr, ys[1], [(0, 1), (0.8, 0), (9, 0)], "C1")
level(axr, ys[2], [(0, 1), (0.8, 0), (9, 0)], "C1")
level(axr, ys[3], [(0, 1), (9, 1)], "C1")
bus(axr, ys[4], [(0, 1.6, "Z"), (1.6, 3.5, None), (3.5, 6.4, "data out"), (6.4, 7.6, None), (7.6, 9, "next")], "C2")
dim(axr, 1, 6, ys[0] + H + 0.25, r"$t_{\mathrm{RC}}$")
dim(axr, 1, 3.5, ys[4] - 0.35, r"$t_{\mathrm{AA}}$")
dim(axr, 6, 6.4, ys[4] + H + 0.2, r"$t_{\mathrm{OHA}}$")
axr.set_title("Read cycle (OE# low, WE# high)", fontsize=11)

# Write cycle, WE# controlled: data must be stable t_SD before and t_HD after the rising edge of WE#.
bus(axw, ys[0], [(0, 1, None), (1, 7, "write address"), (7, 9, None)], "C0")
level(axw, ys[1], [(0, 1), (0.8, 0), (7.4, 1), (9, 1)], "C1")
level(axw, ys[2], [(0, 1), (9, 1)], "C1")
level(axw, ys[3], [(0, 1), (2, 0), (5.6, 1), (9, 1)], "C1")
bus(axw, ys[4], [(0, 3.4, "Z"), (3.4, 6.2, "data in"), (6.2, 9, "Z")], "C2")
dim(axw, 1, 7, ys[0] + H + 0.25, r"$t_{\mathrm{WC}}$")
dim(axw, 1, 2, ys[3] + H + 0.2, r"$t_{\mathrm{SA}}$")
dim(axw, 2, 5.6, ys[3] + H + 0.2, r"$t_{\mathrm{PWE}}$")
dim(axw, 3.4, 5.6, ys[4] + H + 0.2, r"$t_{\mathrm{SD}}$")
dim(axw, 5.6, 6.2, ys[4] - 0.35, r"$t_{\mathrm{HD}}$")
axw.set_title("Write cycle (WE# controlled, OE# high)", fontsize=11)

for ax in (axr, axw):
    ax.set_xlim(-2.0, 9.2)
    ax.set_ylim(-0.8, ys[0] + H + 0.9)
    ax.axis("off")
fig.tight_layout()
