import matplotlib.pyplot as plt

# Left: synchronous read with wait states. Right: asynchronous fully interlocked read handshake.
H = 0.7
SLOPE = 0.12


def digital(ax, y, edges, start, color, x_end):
    """edges: list of times where the signal toggles; start: initial level 0/1."""
    xs, ys = [0.0], [y + H * start]
    level = start
    for t in edges:
        xs += [t - SLOPE / 2, t + SLOPE / 2]
        ys += [y + H * level, y + H * (1 - level)]
        level = 1 - level
    xs.append(x_end)
    ys.append(y + H * level)
    ax.plot(xs, ys, color=color, lw=1.8)


def bus(ax, y, segments, color, x_end):
    """segments: list of (t0, t1, label); gaps between them are drawn as undefined (hatched)."""
    t = 0.0
    for t0, t1, label in segments:
        if t0 > t:
            ax.fill_between([t, t0], y, y + H, color=color, alpha=0.15, lw=0, hatch="///")
        ax.plot([t0, t0 + SLOPE, t1 - SLOPE, t1], [y + H / 2, y + H, y + H, y + H / 2], color=color, lw=1.6)
        ax.plot([t0, t0 + SLOPE, t1 - SLOPE, t1], [y + H / 2, y, y, y + H / 2], color=color, lw=1.6)
        ax.text((t0 + t1) / 2, y + H / 2, label, ha="center", va="center", fontsize=8)
        t = t1
    if t < x_end:
        ax.fill_between([t, x_end], y, y + H, color=color, alpha=0.15, lw=0, hatch="///")


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.4), gridspec_kw={"width_ratios": [1.05, 1]})

# synchronous: address in cycle 1, slave asserts Wait for 2 cycles, then data in cycles 4 and 5
T = 8.0
clk_edges = [i * 0.5 for i in range(1, 16)]
rows = ["CLK", "R/W", "Address", "Wait", "Data"]
ys = {name: -1.2 * k for k, name in enumerate(rows)}
digital(ax1, ys["CLK"], clk_edges, 0, "C0", T)
digital(ax1, ys["R/W"], [0.95, 5.95], 0, "C1", T)
bus(ax1, ys["Address"], [(0.95, 1.95, "Cmd+Addr")], "C2", T)
digital(ax1, ys["Wait"], [1.95, 3.95], 0, "C3", T)
bus(ax1, ys["Data"], [(3.95, 4.95, "Data1"), (4.95, 5.95, "Data2")], "C4", T)
for k, name in enumerate(rows):
    ax1.text(-0.2, ys[name] + H / 2, name, ha="right", va="center", fontsize=10)
for t in [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]:
    ax1.axvline(t, color="0.75", lw=0.6, ls=":", zorder=0)
ax1.text(3.0, ys["Wait"] + H + 0.18, "wait states", ha="center", fontsize=8, color="0.4")
ax1.set_title("Synchronous read with wait states", fontsize=11)
ax1.set_xlim(-1.6, T)
ax1.set_ylim(-6.0, 1.3)
ax1.axis("off")

# asynchronous: ReadReq, Data, Ack, DataRdy with numbered handshake steps
T2 = 10.0
rows2 = ["ReadReq", "Data", "Ack", "DataRdy"]
ys2 = {name: -1.4 * k for k, name in enumerate(rows2)}
t_req_up, t_ack_up, t_req_dn, t_ack_dn = 0.8, 2.0, 3.0, 4.0
t_rdy_up, t_ack2_up, t_rdy_dn, t_ack2_dn = 5.6, 6.8, 7.8, 8.8
digital(ax2, ys2["ReadReq"], [t_req_up, t_req_dn], 0, "C0", T2)
bus(ax2, ys2["Data"], [(t_req_up, t_req_dn, "address"), (t_rdy_up, t_rdy_dn, "data")], "C2", T2)
digital(ax2, ys2["Ack"], [t_ack_up, t_ack_dn, t_ack2_up, t_ack2_dn], 0, "C1", T2)
digital(ax2, ys2["DataRdy"], [t_rdy_up, t_rdy_dn], 0, "C3", T2)
for name in rows2:
    ax2.text(-0.2, ys2[name] + H / 2, name, ha="right", va="center", fontsize=10)


def cause(x0, y0, x1, y1, num):
    ax2.annotate("", xy=(x1, y1), xytext=(x0, y0),
                 arrowprops=dict(arrowstyle="->", lw=0.9, color="0.45", connectionstyle="arc3,rad=-0.25"))
    ax2.text((x0 + x1) / 2 + 0.12, (y0 + y1) / 2, str(num), fontsize=9, weight="bold", color="C5")


ya, yk, yd = ys2["ReadReq"] + H / 2, ys2["Ack"] + H / 2, ys2["DataRdy"] + H / 2
cause(t_req_up, ya, t_ack_up, yk, 1)
cause(t_ack_up, yk, t_req_dn, ya, 2)
cause(t_req_dn, ya, t_ack_dn, yk, 3)
cause(t_ack_dn - 0.1, yk - 0.2, t_rdy_up, yd, 4)
cause(t_rdy_up, yd, t_ack2_up, yk, 5)
cause(t_ack2_up, yk, t_rdy_dn, yd, 6)
cause(t_rdy_dn, yd, t_ack2_dn, yk, 7)
ax2.set_title("Asynchronous read: fully interlocked handshake", fontsize=11)
ax2.set_xlim(-1.8, T2)
ax2.set_ylim(-5.0, 1.3)
ax2.axis("off")

fig.tight_layout()
