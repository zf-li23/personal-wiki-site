import matplotlib.pyplot as plt

# Asynchronous serial frame of the byte 0x12 in 8N1 format (LSB first),
# and 16x oversampling of the start bit and the first data bit.
byte = 0x12
data = [(byte >> k) & 1 for k in range(8)]          # LSB first
frame = [1, 1] + [0] + data + [1] + [1, 1]           # idle, start, D0..D7, stop, idle
labels = ["idle", "idle", "start"] + [f"D{k}" for k in range(8)] + ["stop", "idle", "idle"]

fig, (ax, bx) = plt.subplots(2, 1, figsize=(10, 4.8), gridspec_kw={"height_ratios": [1.3, 1]})

# top panel: the whole frame
xs, ys = [], []
for i, v in enumerate(frame):
    xs += [i, i + 1]
    ys += [v, v]
ax.plot(xs, ys, color="C0", lw=2)
for i, (v, lab) in enumerate(zip(frame, labels)):
    ax.axvline(i, color="0.6", lw=0.5, ls=":", zorder=0)
    ax.text(i + 0.5, 1.32, lab, ha="center", fontsize=8)
    if 3 <= i <= 10:
        ax.text(i + 0.5, -0.3, str(v), ha="center", fontsize=9, color="C1")
    if 2 <= i <= 11:
        ax.plot(i + 0.5, v, "v" if v else "^", color="C3", ms=5)
ax.annotate("", xy=(3, -0.62), xytext=(11, -0.62), arrowprops=dict(arrowstyle="<->", lw=1))
ax.text(7, -0.85, "8 data bits of 0x12, least significant bit first", ha="center", fontsize=8)
ax.annotate("", xy=(2, 1.62), xytext=(12, 1.62), arrowprops=dict(arrowstyle="<->", lw=1))
ax.text(7, 1.72, "one frame = 10 bit times (8N1)", ha="center", fontsize=8)
ax.set_xlim(-0.2, len(frame) + 0.2)
ax.set_ylim(-1.0, 1.95)
ax.set_yticks([0, 1])
ax.set_ylabel("TxD")
ax.set_xticks([])
ax.text(len(frame) + 0.1, 0.5, "markers:\nsampling at\nbit centers", fontsize=7, color="C3", va="center")
for s in ["top", "right", "bottom"]:
    ax.spines[s].set_visible(False)

# bottom panel: 16x oversampling of the start bit
N = 16
ticks = [k / N for k in range(-8, 3 * N + 1)]
line = []
for t in ticks:
    if t < 0:
        line.append(1)
    elif t < 1:
        line.append(0)        # start bit
    elif t < 2:
        line.append(data[0])  # D0
    else:
        line.append(data[1])  # D1
bx.step(ticks, line, where="post", color="C0", lw=2)
for k, t in enumerate(ticks):
    bx.plot([t, t], [-0.25, -0.12], color="0.5", lw=0.8)
bx.plot([0, 0], [-0.3, 1.2], color="C2", lw=1, ls="--")
bx.text(0.02, 1.22, "falling edge detected", fontsize=8, color="C2")
for c in [0.5, 1.5, 2.5]:
    bx.annotate("", xy=(c, 0.5), xytext=(c, 1.15), arrowprops=dict(arrowstyle="->", color="C3"))
bx.text(0.5, -0.5, "tick 8: check start bit", ha="center", fontsize=8, color="C3")
bx.text(1.5, -0.5, "tick 24: sample D0", ha="center", fontsize=8, color="C3")
bx.text(2.5, -0.5, "tick 40: sample D1", ha="center", fontsize=8, color="C3")
bx.text(-0.3, 0.5, "ticks: 16\nper bit", fontsize=7, ha="center", va="center", color="0.4")
bx.set_xlim(-0.6, 3.0)
bx.set_ylim(-0.7, 1.45)
bx.set_yticks([0, 1])
bx.set_ylabel("RxD")
bx.set_xlabel("time / bit times")
for s in ["top", "right"]:
    bx.spines[s].set_visible(False)

fig.tight_layout()
