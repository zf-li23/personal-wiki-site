"""Band folding in a doubled cell and the Peierls gap of a dimerized chain (Hückel, beta = -1),
with the electronic energy gain versus the elastic cost as a function of dimerization delta."""

import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))

ax = axes[0]
ka = np.linspace(-np.pi, np.pi, 400)
E = -2 * np.cos(ka)
ax.plot(ka, E, color="0.6", lw=1.5, ls="--", label="primitive cell, $|k| \\leq \\pi/a$")
inner = np.abs(ka) <= np.pi / 2
ax.plot(ka[inner], E[inner], color="C0", lw=2.2, label="supercell, lower band")
# fold the outer parts back by the supercell reciprocal vector pi/a
outer_r = ka > np.pi / 2
outer_l = ka < -np.pi / 2
ax.plot(ka[outer_r] - np.pi, E[outer_r], color="C3", lw=2.2, label="supercell, upper band")
ax.plot(ka[outer_l] + np.pi, E[outer_l], color="C3", lw=2.2)
for xv in (-np.pi / 2, np.pi / 2):
    ax.axvline(xv, color="0.5", lw=0.8, ls=":")
ax.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi], [r"$-\pi/a$", r"$-\pi/a'$", "$0$", r"$\pi/a'$", r"$\pi/a$"])
ax.set_ylabel(r"$(E-\alpha)/|\beta|$")
ax.set_xlabel("$k$  ($a' = 2a$)")
ax.legend(fontsize=8, loc="upper center")
ax.set_ylim(-2.4, 3.6)
ax.set_title("(a) folding: same bands, half the zone", fontsize=11)

ax = axes[1]
kp = np.linspace(-np.pi, np.pi, 400)  # k' a'
for d, ls, col, lab in [(0.0, "--", "0.55", "uniform, $\\beta_1 = \\beta_2$"), (0.2, "-", "C0", "dimerized, $\\delta = 0.2$")]:
    b1, b2 = -(1 + d), -(1 - d)
    amp = np.sqrt(b1**2 + b2**2 + 2 * b1 * b2 * np.cos(kp))
    ax.plot(kp, -amp, color=col, ls=ls, lw=2, label=lab)
    ax.plot(kp, amp, color=col, ls=ls, lw=2)
ax.annotate("", xy=(np.pi * 0.97, 0.4), xytext=(np.pi * 0.97, -0.4), arrowprops=dict(arrowstyle="<->", color="C3"))
ax.text(np.pi * 0.9, 0, r"$2|\beta_1-\beta_2|$", color="C3", ha="right", va="center", fontsize=9)
ax.set_xticks([-np.pi, 0, np.pi], [r"$-\pi/a'$", "$0$", r"$\pi/a'$"])
ax.set_xlabel("$k$")
ax.set_ylabel(r"$(E-\alpha)/|\beta|$")
ax.legend(fontsize=8, loc="upper center")
ax.set_ylim(-2.4, 3.6)
ax.set_title("(b) Peierls gap at the zone boundary", fontsize=11)

ax = axes[2]
th = np.linspace(-np.pi, np.pi, 20001)[:-1]
deltas = np.linspace(0, 0.2, 81)


def e_el(d):
    b1, b2 = -(1 + d), -(1 - d)
    # two electrons per two-site cell fill the lower band; energy per site
    return -np.mean(np.sqrt(b1**2 + b2**2 + 2 * b1 * b2 * np.cos(th)))


dE = np.array([e_el(d) - e_el(0) for d in deltas])
ax.plot(deltas, dE, color="C0", lw=2, label="electronic")
for K, ls in [(1.5, "-"), (2.0, "--")]:
    tot = dE + K * deltas**2
    ax.plot(deltas, tot, color="C3", ls=ls, lw=1.6, label=f"total, elastic $K\\delta^2$, K = {K:g}")
    i = int(np.argmin(tot))
    ax.plot(deltas[i], tot[i], "o", color="C3", ms=5)
ax.axhline(0, color="0.6", lw=0.6)
ax.set_xlabel(r"dimerization $\delta$  ($\beta_{1,2} = \beta(1\pm\delta)$)")
ax.set_ylabel(r"$\Delta E$ per site $/|\beta|$")
ax.legend(fontsize=8, loc="lower left")
ax.set_ylim(-0.012, 0.01)
ax.set_title("(c) energy gain beats elastic cost", fontsize=11)
fig.tight_layout()
