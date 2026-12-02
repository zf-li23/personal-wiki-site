import matplotlib.pyplot as plt

H = 0.7
GAP = 1.25


def level(ax, y, pts, color):
    xs, ys = [], []
    for k, (t, v) in enumerate(pts):
        if k > 0:
            xs.append(t)
            ys.append(ys[-1])
        xs.append(t)
        ys.append(y + v * H)
    ax.plot(xs, ys, color=color, lw=1.6)


def bus(ax, y, segs, color, slope=0.25):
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


# Asynchronous DRAM read in fast page mode: one row activation (RAS#), two column accesses (CAS#).
fig, ax = plt.subplots(figsize=(11, 5.0))
names = ["RAS#", "CAS#", "Address", "WE#", "OE#", "Data"]
ys = [GAP * (len(names) - 1 - i) for i in range(len(names))]
for nm, y in zip(names, ys):
    ax.text(-0.3, y + H / 2, nm, ha="right", va="center", fontsize=10)

level(ax, ys[0], [(0, 1), (1, 0), (11, 1), (14, 1)], "C0")
level(ax, ys[1], [(0, 1), (3, 0), (5.5, 1), (7, 0), (9.5, 1), (14, 1)], "C0")
bus(ax, ys[2], [(0, 0.6, None), (0.6, 2.2, "row"), (2.2, 2.6, None), (2.6, 4.4, "column 1"),
                (4.4, 6.6, None), (6.6, 8.4, "column 2"), (8.4, 14, None)], "C1")
level(ax, ys[3], [(0, 1), (14, 1)], "C1")
level(ax, ys[4], [(0, 1), (2.5, 0), (10, 1), (14, 1)], "C1")
bus(ax, ys[5], [(0, 4.0, "Z"), (4.0, 4.8, None), (4.8, 6.0, "data 1"), (6.0, 8.8, None),
                (8.8, 10.0, "data 2"), (10.0, 14, "Z")], "C2")

ax.axvline(1, color="0.6", ls=":", lw=0.9)
ax.axvline(3, color="0.6", ls=":", lw=0.9)
ax.axvline(11, color="0.6", ls=":", lw=0.9)
dim(ax, 1, 3, ys[0] + H + 0.25, r"$t_{\mathrm{RCD}}$")
dim(ax, 11, 13.2, ys[0] + H + 0.25, r"$t_{\mathrm{RP}}$")
dim(ax, 3, 7, ys[1] + H + 0.2, r"$t_{\mathrm{PC}}$")
dim(ax, 3, 4.8, ys[5] - 0.35, r"$t_{\mathrm{CAC}}$")
dim(ax, 1, 4.8, ys[5] - 0.95, r"$t_{\mathrm{RAC}}$")
ax.text(12.1, ys[0] + H / 2 + 0.05, "precharge", ha="center", va="center", fontsize=9, color="0.35")
ax.text(2.0, ys[1] + H / 2, "row opened", ha="center", va="center", fontsize=8.5, color="0.35")

ax.set_xlim(-1.4, 14.2)
ax.set_ylim(-1.6, ys[0] + H + 0.9)
ax.axis("off")
fig.tight_layout()
