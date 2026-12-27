"""Normal probability plots of the effect estimates of two unreplicated fractional factorials."""

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def signs(n, k):
    """Columns of the 2^k full factorial in standard order (first factor changes fastest)."""
    return np.array([[1 if (i >> j) & 1 else -1 for j in range(k)] for i in range(n)])


def effects(cols, y, names):
    n = len(y)
    return {nm: float(c @ y) / (n / 2) for nm, c in zip(names, cols)}


# Filtration rate, principal half fraction of the 2^4 with I = ABCD (D = ABC)
X = signs(8, 3)
A, B, C = X.T
D = A * B * C
y1 = np.array([45, 100, 45, 65, 75, 60, 80, 96], dtype=float)
e1 = effects([A, B, C, D, A * B, A * C, A * D], y1,
             ["A=BCD", "B=ACD", "C=ABD", "D=ABC", "AB=CD", "AC=BD", "AD=BC"])

# Injection molding, 2^(6-2) with E = ABC, F = BCD
X = signs(16, 4)
A, B, C, D = X.T
y2 = np.array([6, 10, 32, 60, 4, 15, 26, 60, 8, 12, 34, 60, 16, 5, 37, 52], dtype=float)
cols = {"A": A, "B": B, "C": C, "D": D, "E": A * B * C, "F": B * C * D,
        "AB": A * B, "AC": A * C, "AD": A * D, "AE": A * A * B * C, "AF": A * B * C * D,
        "BD": B * D, "BF": C * D, "ABD": A * B * D, "ACD": A * C * D}
e2 = effects(list(cols.values()), y2, list(cols.keys()))

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
panels = [(e1, "Filtration rate: $2^{4-1}_{\mathrm{IV}}$, 7 effects", ["A=BCD", "C=ABD", "D=ABC", "AC=BD", "AD=BC"]),
          (e2, "Injection molding: $2^{6-2}_{\mathrm{IV}}$, 15 effects", ["A", "B", "AB", "AD", "ACD"])]
for ax, (eff, title, active) in zip(axes, panels):
    names = sorted(eff, key=eff.get)
    vals = np.array([eff[n] for n in names])
    m = len(vals)
    q = stats.norm.ppf((np.arange(1, m + 1) - 0.5) / m)
    inert = np.array([n not in active for n in names])
    ax.scatter(vals[inert], q[inert], color="C0", zorder=3)
    ax.scatter(vals[~inert], q[~inert], color="C3", zorder=3)
    # reference line through the inert effects (median absolute deviation scale)
    s = 1.5 * np.median(np.abs(vals[inert])) if inert.sum() > 1 else 1.0
    s = max(s, 1.0)
    xs = np.linspace(vals.min() - 2, vals.max() + 2, 10)
    ax.plot(xs, xs / s, color="gray", lw=1, ls="--")
    for v, qq, n, act in zip(vals, q, names, ~inert):
        if act:
            ax.annotate(n, (v, qq), textcoords="offset points", xytext=(6, -4), fontsize=9)
    ax.set_xlabel("effect estimate")
    ax.set_ylabel("normal quantile")
    ax.set_title(title, fontsize=10)
    ax.set_ylim(q.min() - 0.4, q.max() + 0.4)
fig.tight_layout()
