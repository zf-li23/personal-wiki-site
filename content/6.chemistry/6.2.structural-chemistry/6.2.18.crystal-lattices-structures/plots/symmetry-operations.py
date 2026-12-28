"""Crystallographic restriction construction, a 3_1 screw axis and an axial glide plane."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Polygon

fig = plt.figure(figsize=(12.5, 4.4))

# (a) restriction: rotate the lattice points A and A' about O by +2pi/n and -2pi/n
ax = fig.add_subplot(1, 3, 1)
n = 5
phi = 2 * np.pi / n
O, A, Ap = np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([-1.0, 0.0])
B = np.array([np.cos(phi), np.sin(phi)])
Bp = np.array([-np.cos(phi), np.sin(phi)])
for p in (O, A, Ap):
    ax.plot(*p, "o", color="black", ms=7)
for p in (B, Bp):
    ax.plot(*p, "o", color="C0", ms=7)
ax.plot([Ap[0], A[0]], [0, 0], color="0.5", lw=1)
ax.plot([0, B[0]], [0, B[1]], color="0.5", lw=1, ls="--")
ax.plot([0, Bp[0]], [0, Bp[1]], color="0.5", lw=1, ls="--")
ax.plot([Bp[0], B[0]], [B[1], B[1]], color="C3", lw=2)
ax.add_patch(Arc(O, 0.55, 0.55, theta1=0, theta2=np.degrees(phi), color="C0"))
ax.add_patch(Arc(O, 0.7, 0.7, theta1=180 - np.degrees(phi), theta2=180, color="C0"))
ax.text(0.33, 0.12, r"$2\pi/n$", color="C0", fontsize=10)
ax.text(-0.62, 0.15, r"$-2\pi/n$", color="C0", fontsize=10)
for p, s, off in [(O, "O", (0, -0.14)), (A, "A", (0.05, -0.14)), (Ap, "A$'$", (-0.08, -0.14)),
                  (B, "B", (0.06, 0.06)), (Bp, "B$'$", (-0.14, 0.06))]:
    ax.text(p[0] + off[0], p[1] + off[1], s, fontsize=12)
ax.text(0, B[1] + 0.3, r"$|BB'| = 2a\cos(2\pi/n) = ma$", color="C3", ha="center", fontsize=10)
ax.text(0.5, -0.32, "$a$", ha="center")
ax.set_xlim(-1.35, 1.35)
ax.set_ylim(-0.5, 1.45)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("(a) why only $n$ = 1, 2, 3, 4, 6", fontsize=11)

# (b) 3_1 screw axis: rotate by 120 degrees, then translate c/3
ax = fig.add_subplot(1, 3, 2, projection="3d")
t = np.linspace(0, 2 * 2 * np.pi, 400)
ax.plot(0.8 * np.cos(t), 0.8 * np.sin(t), t / (2 * np.pi), color="0.6", lw=0.8)
ax.plot([0, 0], [0, 0], [-0.1, 2.1], color="black", lw=1.5)
k = np.arange(7)
ang = 2 * np.pi * k / 3
ax.scatter(0.8 * np.cos(ang), 0.8 * np.sin(ang), k / 3, s=60, color="C1", edgecolors="black", depthshade=False)
for i in k:
    ax.text(0.8 * np.cos(ang[i]) * 1.25, 0.8 * np.sin(ang[i]) * 1.25, i / 3, f"{i}", fontsize=9)
for z in (0, 1, 2):
    ax.text(-0.15, 0, z, ("z = 0", "z = c", "z = 2c")[z], fontsize=9, ha="right")
ax.set_box_aspect((1, 1, 1.6))
ax.view_init(elev=14, azim=-50)
ax.set_axis_off()
ax.set_title("(b) $3_1$ screw axis:\nrotate $120^\\circ$, then translate $c/3$", fontsize=11)

# (c) axial glide plane seen edge-on: reflect across the line, then translate a/2
ax = fig.add_subplot(1, 3, 3)
motif = np.array([[0, 0.35], [0.28, 0.35], [0, 0.85]])
ax.axhline(0, color="C2", lw=1.5, ls=(0, (6, 3)))
for j in range(-1, 4):
    upper = motif + np.array([j * 1.0, 0])
    lower = motif * np.array([1, -1]) + np.array([j * 1.0 + 0.5, 0])
    ax.add_patch(Polygon(upper, closed=True, color="C0", alpha=0.85))
    ax.add_patch(Polygon(lower, closed=True, color="C3", alpha=0.85))
ax.annotate("", xy=(1.5, -0.6), xytext=(1.0, 0.6),
            arrowprops=dict(arrowstyle="->", color="0.4", lw=1.2, connectionstyle="arc3,rad=-0.3"))
ax.annotate("", xy=(2.0, 1.05), xytext=(1.0, 1.05), arrowprops=dict(arrowstyle="<->", color="0.4"))
ax.text(1.5, 1.12, "$a$", ha="center")
ax.annotate("", xy=(2.0, -1.05), xytext=(1.5, -1.05), arrowprops=dict(arrowstyle="<->", color="0.4"))
ax.text(1.75, -1.25, "$a/2$", ha="center")
ax.text(3.9, 0.06, "glide plane", color="C2", ha="right", fontsize=10)
ax.set_xlim(-0.7, 4.0)
ax.set_ylim(-1.4, 1.35)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("(c) axial glide: reflect, then translate $a/2$", fontsize=11)
fig.subplots_adjust(left=0.01, right=0.99, top=0.84, bottom=0.03, wspace=0.08)
