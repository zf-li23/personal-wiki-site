import numpy as np
import matplotlib.pyplot as plt

H_COL = "#a3a3a3"
N_COL = "#2563eb"
MIRROR = "#3b82f6"
P_COL = ["#16a34a", "#ea580c", "#dc2626"]


def rot(deg):
    t = np.radians(deg)
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])


def refl(phi_deg):
    # reflection in the vertical plane at angle phi to the x axis
    t = np.radians(2 * phi_deg)
    return np.array([[np.cos(t), np.sin(t)], [np.sin(t), -np.cos(t)]])


H = {"A": 0, "B": 120, "C": 240}
MIRRORS = {r"$\sigma_{\mathrm{v}}$": 0, r"$\sigma_{\mathrm{v}}'$": 120, r"$\sigma_{\mathrm{v}}''$": 240}


def base(ax, title, highlight=None):
    for label, phi in MIRRORS.items():
        d = np.array([np.cos(np.radians(phi)), np.sin(np.radians(phi))])
        lw, alpha = (2.6, 1.0) if label == highlight else (1.2, 0.55)
        ax.plot([-1.25 * d[0], 1.25 * d[0]], [-1.25 * d[1], 1.25 * d[1]], color=MIRROR, lw=lw, ls="--", alpha=alpha)
        ax.text(*(1.42 * d), label, color=MIRROR, ha="center", va="center", fontsize=12)
    for name, phi in H.items():
        p = 0.9 * np.array([np.cos(np.radians(phi)), np.sin(np.radians(phi))])
        ax.plot([0, p[0]], [0, p[1]], color="#94a3b8", lw=3, zorder=1)
        ax.scatter(*p, s=260, color=H_COL, zorder=3, edgecolors="none")
        ax.text(*p, name, ha="center", va="center", fontsize=10, zorder=4)
    ax.scatter(0, 0, s=380, color=N_COL, zorder=3, edgecolors="none")
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.6, 1.6)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=12)


def track(ax, first, second, names):
    p0 = np.array([0.55, 0.25])
    p1 = first @ p0
    p2 = second @ p1
    pts = [p0, p1, p2]
    for k, (p, n) in enumerate(zip(pts, names)):
        ax.scatter(*p, s=70, color=P_COL[k], zorder=5)
        ax.text(p[0] + 0.08, p[1] + 0.1, n, color=P_COL[k], fontsize=11, zorder=5)
    for a, b, col in [(p0, p1, P_COL[1]), (p1, p2, P_COL[2])]:
        ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="->", color=col, lw=1.6, connectionstyle="arc3,rad=0.25"), zorder=4)


fig, axes = plt.subplots(1, 3, figsize=(12, 4.3))
base(axes[0], "NH$_3$ viewed down $C_3$ ($z$ axis)")
axes[0].annotate("", xy=(0.35, 0.0), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color="#7c3aed", lw=1.5))
axes[0].text(0.38, -0.16, "$x$", color="#7c3aed", fontsize=11)
base(axes[1], r"$C_3^+\sigma_{\mathrm{v}} = \sigma_{\mathrm{v}}''$", highlight=r"$\sigma_{\mathrm{v}}''$")
track(axes[1], refl(0), rot(120), ["$P$", r"$\sigma_{\mathrm{v}}P$", r"$C_3^+\sigma_{\mathrm{v}}P$"])
base(axes[2], r"$\sigma_{\mathrm{v}}C_3^+ = \sigma_{\mathrm{v}}'$", highlight=r"$\sigma_{\mathrm{v}}'$")
track(axes[2], rot(120), refl(0), ["$P$", r"$C_3^+P$", r"$\sigma_{\mathrm{v}}C_3^+P$"])
fig.subplots_adjust(left=0.01, right=0.99, top=0.9, bottom=0.02, wspace=0.05)
