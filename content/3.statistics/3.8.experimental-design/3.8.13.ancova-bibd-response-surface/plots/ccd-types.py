"""Circumscribed, inscribed and face-centered central composite designs for two factors."""

import numpy as np
import matplotlib.pyplot as plt

a = np.sqrt(2.0)
specs = [
    ("CCC: circumscribed", 1.0, a),
    ("CCI: inscribed", 1 / a, 1.0),
    ("CCF: face-centered", 1.0, 1.0),
]
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.7))
for ax, (title, f, s) in zip(axes, specs):
    ax.add_patch(plt.Rectangle((-1, -1), 2, 2, fill=False, ls="--", color="gray"))
    t = np.linspace(0, 2 * np.pi, 200)
    r = np.hypot(f, f) if f * np.sqrt(2) >= s - 1e-9 else s
    ax.plot(r * np.cos(t), r * np.sin(t), color="gray", lw=0.6, ls=":")
    fx = np.array([[-f, -f], [f, -f], [-f, f], [f, f]])
    ax.scatter(*fx.T, color="C0", s=40, label="factorial")
    st = np.array([[-s, 0], [s, 0], [0, -s], [0, s]])
    ax.scatter(*st.T, color="C3", marker="*", s=110, label="axial")
    ax.scatter(0, 0, color="C2", s=50, label="center")
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.6, 1.6)
    ax.set_aspect("equal")
    ax.set_title(title)
    ax.set_xlabel("x1")
    ax.set_ylabel("x2")
    ax.grid(alpha=0.3)
axes[0].legend(loc="lower left", fontsize=7)
fig.tight_layout()
