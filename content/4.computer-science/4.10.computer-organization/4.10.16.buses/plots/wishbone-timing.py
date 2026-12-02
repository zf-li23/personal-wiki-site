import matplotlib.pyplot as plt

# Wishbone classic single reads and writes; the master drops CYC_O/STB_O after every request.
# Cycles a..j: a write 0x12 to 0x01; c-d read 0x02 with one wait cycle (data 0x34);
# f write 0x56 to 0x03; h read 0x01 (data 0x12); j write 0x9a to 0x02.
H = 0.6
S = 0.1
cycles = list("abcdefghij")
N = len(cycles)

# per-cycle values; None means "don't care / not driven"
cyc = [1, 0, 1, 1, 0, 1, 0, 1, 0, 1]
ack = [1, 0, 0, 1, 0, 1, 0, 1, 0, 1]
adr = ["0x01", None, "0x02", "0x02", None, "0x03", None, "0x01", None, "0x02"]
we = [1, None, 0, 0, None, 1, None, 0, None, 1]
dat_o = ["0x12", None, None, None, None, "0x56", None, None, None, "0x9a"]
sel = ["0x1", None, "0x1", "0x1", None, "0x1", None, "0x1", None, "0x1"]
dat_i = [None, None, None, "0x34", None, None, None, "0x12", None, None]


def merge(values):
    """Merge equal consecutive values into (start, end, value) runs."""
    runs, start = [], 0
    for i in range(1, N + 1):
        if i == N or values[i] != values[start]:
            runs.append((start, i, values[start]))
            start = i
    return runs


def digital(ax, y, values, color):
    xs, ys = [], []
    for i, v in enumerate(values):
        lvl = y + H * v
        xs += [i + S, i + 1 - S / 2]
        ys += [lvl, lvl]
    ax.plot(xs, ys, color=color, lw=1.8)
    for i in range(1, N):
        ax.plot([i - S / 2, i + S], [y + H * values[i - 1], y + H * values[i]], color=color, lw=1.8)


def bus(ax, y, values, color):
    for a, b, v in merge(values):
        if v is None:
            ax.fill_between([a, b], y, y + H, color=color, alpha=0.15, lw=0, hatch="///")
            continue
        ax.plot([a, a + S, b - S, b], [y + H / 2, y + H, y + H, y + H / 2], color=color, lw=1.5)
        ax.plot([a, a + S, b - S, b], [y + H / 2, y, y, y + H / 2], color=color, lw=1.5)
        ax.text((a + b) / 2, y + H / 2, v, ha="center", va="center", fontsize=8)


def weline(ax, y, values, color):
    for a, b, v in merge(values):
        if v is None:
            ax.fill_between([a, b], y, y + H, color=color, alpha=0.15, lw=0, hatch="///")
        else:
            ax.plot([a, b], [y + H * v, y + H * v], color=color, lw=1.8)


fig, ax = plt.subplots(figsize=(10.5, 5.6))
names = ["CLK_I", "CYC_O", "STB_O", "ACK_I", "ADR_O", "WE_O", "DAT_O", "SEL_O", "DAT_I"]
Y = {n: -0.95 * k for k, n in enumerate(names)}

# clock: rising edges at integer times (end of each cycle)
xs, ys = [], []
for i in range(N):
    xs += [i, i, i + 0.5, i + 0.5]
    ys += [Y["CLK_I"], Y["CLK_I"] + H, Y["CLK_I"] + H, Y["CLK_I"]]
xs += [N, N]
ys += [Y["CLK_I"], Y["CLK_I"] + H]
ax.plot(xs, ys, color="C0", lw=1.6)

digital(ax, Y["CYC_O"], cyc, "C1")
digital(ax, Y["STB_O"], cyc, "C1")
digital(ax, Y["ACK_I"], ack, "C3")
bus(ax, Y["ADR_O"], adr, "C2")
weline(ax, Y["WE_O"], we, "C2")
bus(ax, Y["DAT_O"], dat_o, "C2")
bus(ax, Y["SEL_O"], sel, "C2")
bus(ax, Y["DAT_I"], dat_i, "C4")

for n in names:
    ax.text(-0.25, Y[n] + H / 2, n, ha="right", va="center", fontsize=10)
for i, c in enumerate(cycles):
    ax.text(i + 0.5, Y["CLK_I"] + H + 0.25, c, ha="center", fontsize=10, weight="bold")
for i in range(1, N + 1):
    if cyc[i - 1] and ack[i - 1]:
        ax.axvline(i, color="C5", lw=0.9, ls="--", zorder=0)
ax.text(N + 0.1, Y["CYC_O"] + H / 2, "dashed: completion edges\n(CYC & STB & ACK)", fontsize=8, va="center", color="C5")
ax.set_xlim(-1.4, N + 2.2)
ax.set_ylim(Y["DAT_I"] - 0.3, Y["CLK_I"] + H + 0.6)
ax.axis("off")
fig.tight_layout()
