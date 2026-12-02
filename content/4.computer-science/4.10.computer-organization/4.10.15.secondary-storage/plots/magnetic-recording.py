import matplotlib.pyplot as plt

# Write-current waveforms of six classic magnetic recording codes for the bit string 101110001.
bits = [1, 0, 1, 1, 1, 0, 0, 0, 1]
n = len(bits)


def halves_nrz():
    return [1 if b else -1 for b in bits for _ in range(2)]


def halves_nrz1(start=-1):
    out, level = [], start
    for b in bits:
        out.append(level)
        if b:
            level = -level  # flip in the middle of every 1
        out.append(level)
    return out


def halves_pm():
    # 1: high then low (falling edge at mid-bit); 0: low then high (rising edge at mid-bit)
    out = []
    for b in bits:
        out += [1, -1] if b else [-1, 1]
    return out


def halves_fm(start=-1):
    out, level = [], start
    for b in bits:
        level = -level  # flip at every bit boundary
        out.append(level)
        if b:
            level = -level  # extra flip in the middle of a 1
        out.append(level)
    return out


def halves_mfm(start=-1):
    out, level, prev = [], start, 1
    for b in bits:
        if b == 0 and prev == 0:
            level = -level  # flip at the boundary between two consecutive 0s
        out.append(level)
        if b:
            level = -level  # flip in the middle of a 1
        out.append(level)
        prev = b
    return out


def step_xy(halves):
    xs, ys = [], []
    for k, v in enumerate(halves):
        xs += [k * 0.5, (k + 1) * 0.5]
        ys += [v, v]
    return xs, ys


rows = [
    ("NRZ", halves_nrz()),
    ("NRZ1", halves_nrz1()),
    ("PM", halves_pm()),
    ("FM", halves_fm()),
    ("MFM", halves_mfm()),
]

fig, ax = plt.subplots(figsize=(9.0, 6.2))
gap = 3.0
amp = 0.8
for r, (name, halves) in enumerate(rows):
    base = -r * gap
    xs, ys = step_xy(halves)
    ax.plot(xs, [base + amp * y for y in ys], color=f"C{r}", lw=2.0)
    flips = sum(1 for a, b in zip(halves, halves[1:]) if a != b)
    ax.text(-0.25, base, name, ha="right", va="center", fontsize=12, weight="bold")
    ax.text(n + 0.15, base, f"{flips} flips", ha="left", va="center", fontsize=9, color="0.4")

# RZ: positive pulse for 1, negative pulse for 0, zero current in between
base = -len(rows) * gap
xs, ys = [0.0], [0.0]
for i, b in enumerate(bits):
    v = 1 if b else -1
    xs += [i + 0.2, i + 0.2, i + 0.7, i + 0.7, i + 1.0]
    ys += [0, v, v, 0, 0]
ax.plot(xs, [base + amp * y for y in ys], color="C5", lw=2.0)
ax.axhline(base, color="0.7", lw=0.6, ls=":")
ax.text(-0.25, base, "RZ", ha="right", va="center", fontsize=12, weight="bold")

for i in range(n + 1):
    ax.axvline(i, color="0.75", lw=0.7, ls="--", zorder=0)
for i, b in enumerate(bits):
    ax.text(i + 0.5, gap * 0.55, str(b), ha="center", va="center", fontsize=13, weight="bold")
ax.text(-0.25, gap * 0.55, "bit", ha="right", va="center", fontsize=12)
ax.annotate("", xy=(n - 1, gap * 0.85), xytext=(n, gap * 0.85),
            arrowprops=dict(arrowstyle="<->", lw=1.0, color="0.4"))
ax.text(n - 0.5, gap * 0.85 + 0.25, "bit cell", ha="center", va="bottom", fontsize=9)

ax.set_xlim(-1.4, n + 1.0)
ax.set_ylim(base - 1.3, gap * 1.15)
ax.axis("off")
fig.tight_layout()
