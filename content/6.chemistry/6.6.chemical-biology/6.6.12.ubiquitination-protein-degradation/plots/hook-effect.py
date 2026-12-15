"""The hook effect of a heterobifunctional degrader, from the equilibrium of a three-body system:
target protein P, E3 ligase E and bifunctional ligand L form binary complexes PL and EL (dissociation
constants K_P and K_E) and the ternary complex PLE, in which E binds PL with dissociation constant
K_E / alpha (alpha is the cooperativity; alpha > 1 means the two proteins stabilize each other).
The mass balances for P, E and L are solved numerically for each total ligand concentration."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

P_T, E_T = 10.0, 10.0  # total concentrations / nM
K_P, K_E = 100.0, 100.0  # binary dissociation constants / nM


def ternary(l_total, alpha, guess):
    def residual(x):
        p, e, l = np.exp(x)
        pl = p * l / K_P
        el = e * l / K_E
        ple = alpha * p * l * e / (K_P * K_E)
        return [
            np.log((p + pl + ple) / P_T),
            np.log((e + el + ple) / E_T),
            np.log((l + pl + el + ple) / l_total),
        ]

    x = fsolve(residual, guess, xtol=1e-12)
    p, e, l = np.exp(x)
    return alpha * p * l * e / (K_P * K_E), x


l_grid = np.logspace(-1, 5.5, 160)  # nM
fig, ax = plt.subplots(figsize=(6.4, 3.8))
for alpha, ls in [(0.1, ":"), (1.0, "--"), (10.0, "-"), (100.0, "-.")]:
    guess = np.log([P_T, E_T, l_grid[0]])
    frac = []
    for lt in l_grid:
        ple, guess = ternary(lt, alpha, guess)
        frac.append(ple / P_T)
    ax.plot(l_grid, frac, ls, lw=2.0, label=rf"$\alpha$ = {alpha:g}")
ax.set_xscale("log")
ax.set_xlabel("Total degrader concentration / nM")
ax.set_ylabel("Ternary complex / total target")
ax.set_ylim(0, 1.0)
ax.legend(frameon=False, fontsize=9, loc="upper left")
ax.annotate("hook: binary complexes\ncompete with the ternary complex", xy=(3e4, 0.10), xytext=(2e3, 0.55),
            fontsize=9, arrowprops=dict(arrowstyle="->"))
fig.tight_layout()
