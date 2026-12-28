"""Particle in a box with a central step of height eps and width L/10: perturbation theory versus exact diagonalization."""

import numpy as np
import matplotlib.pyplot as plt

# Units: hbar^2 / 2m = 1, L = 1, so E_n^(0) = (n pi)^2 and E_1 = pi^2.
a = 0.1
lo, hi = 0.5 - a / 2, 0.5 + a / 2
N = 160
n = np.arange(1, N + 1)
E0 = (n * np.pi) ** 2


def antideriv(m, k, x):
    # integral of 2 sin(m pi x) sin(k pi x)
    if m == k:
        return x - np.sin(2 * m * np.pi * x) / (2 * m * np.pi)
    return (np.sin((m - k) * np.pi * x) / ((m - k) * np.pi)
            - np.sin((m + k) * np.pi * x) / ((m + k) * np.pi))


V = np.array([[antideriv(m, k, hi) - antideriv(m, k, lo) for k in n] for m in n])

eps_over_E1 = np.linspace(0.01, 20, 80)
fig, ax = plt.subplots(figsize=(6.8, 4.4))
for level, color in [(1, "C0"), (2, "C1")]:
    i = level - 1
    first = V[i, i]
    others = np.arange(N) != i
    second = np.sum(V[i, others] ** 2 / (E0[i] - E0[others]))
    exact = []
    for r in eps_over_E1:
        eps = r * np.pi**2
        w = np.linalg.eigvalsh(np.diag(E0) + eps * V)
        exact.append((w[i] - E0[i]) / eps)
    ax.plot(eps_over_E1, exact, color=color, lw=2, label=f"n = {level}: exact")
    ax.plot(eps_over_E1, np.full_like(eps_over_E1, first), color=color, ls="--", lw=1.2,
            label=f"n = {level}: first order ({first:.4f})")
    ax.plot(eps_over_E1, first + eps_over_E1 * np.pi**2 * second, color=color, ls=":", lw=1.2,
            label=f"n = {level}: up to second order")
ax.set_xlabel(r"step height $\varepsilon\,/\,E_1$")
ax.set_ylabel(r"energy shift $\Delta E_n\,/\,\varepsilon$")
ax.set_xlim(0, 20)
ax.set_ylim(-0.01, 0.22)
ax.legend(fontsize=7.5, ncol=1, loc="lower left", bbox_to_anchor=(0.01, 0.08))
ax.set_title(r"Central step of width $a = L/10$")
fig.tight_layout()
