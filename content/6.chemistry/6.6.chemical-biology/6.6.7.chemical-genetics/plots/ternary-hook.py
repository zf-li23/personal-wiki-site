"""Equilibrium amount of the ternary complex A-L-B formed by a bivalent inducer L that binds protein A
(K1 = 10 nM) and protein B (K2 = 10 nM), with total A = total B = 100 nM. Cooperativity alpha multiplies
the affinity of the second binding step: [ALB] = alpha [A][B][L] / (K1 K2). The curves rise, peak near the
stoichiometric inducer concentration, and fall again at high inducer
concentration because each protein is then saturated by its own molecule of L (the hook effect)."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

K1 = K2 = 10e-9
AT = BT = 100e-9


def ternary(lt, alpha):
    """Solve the mass balances for free L by bisection and return [ALB]."""

    def free_ab(lfree):
        # With L fixed, A and B are coupled only through ALB; iterate to a fixed point.
        a, b = AT, BT
        for _ in range(200):
            a_new = AT / (1 + lfree / K1 + alpha * lfree * b / (K1 * K2))
            b_new = BT / (1 + lfree / K2 + alpha * lfree * a_new / (K1 * K2))
            if abs(a_new - a) < 1e-15 and abs(b_new - b) < 1e-15:
                break
            a, b = 0.5 * (a + a_new), 0.5 * (b + b_new)
        return a, b

    def balance(lfree):
        a, b = free_ab(lfree)
        bound = lfree * a / K1 + lfree * b / K2 + alpha * lfree * a * b / (K1 * K2)
        return lfree + bound - lt

    lfree = brentq(balance, 0.0, lt)
    a, b = free_ab(lfree)
    return alpha * lfree * a * b / (K1 * K2)


conc = np.logspace(-10, -4, 160)
fig, ax = plt.subplots(figsize=(7, 4))
for alpha, col in [(0.1, "#6b7280"), (1, "#2563eb"), (10, "#16a34a"), (100, "#dc2626")]:
    y = [ternary(x, alpha) / AT for x in conc]
    ax.semilogx(conc * 1e9, y, color=col, lw=2, label=rf"$\alpha$ = {alpha:g}")
ax.set_xlabel("Total inducer concentration (nM)")
ax.set_ylabel("Fraction of A in ternary complex")
ax.legend(fontsize=9)
fig.tight_layout()
