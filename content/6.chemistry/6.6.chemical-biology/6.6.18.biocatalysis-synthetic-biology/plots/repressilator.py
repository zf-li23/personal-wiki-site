"""The repressilator of Elowitz and Leibler (2000): three genes that repress one another in a ring
(LacI represses tetR, TetR represses cI, cI represses lacI). Dimensionless model of mRNA m_i and
protein p_i,
    dm_i/dt = -m_i + alpha / (1 + p_j^n) + alpha_0,    dp_i/dt = -beta (p_i - m_i),
with j the repressor of gene i, time in units of the mRNA lifetime, protein concentrations in units of
the repression threshold, alpha = 216, alpha_0 = 0.216, beta = 0.2 (the values of the original model).
(a) Protein concentrations for n = 2. (b) The amplitude of the oscillation (max minus min of p_1 after the
transient) against the Hill coefficient n: weaker cooperativity gives damped oscillations and no limit
cycle, the Hopf bifurcation of the ring."""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

ALPHA, ALPHA0, BETA = 216.0, 0.216, 0.2


def rhs(t, y, n):
    m, p = y[:3], y[3:]
    rep = np.roll(p, 1)  # gene i is repressed by the protein of gene i-1
    dm = -m + ALPHA / (1 + rep**n) + ALPHA0
    dp = -BETA * (p - m)
    return np.concatenate([dm, dp])


def run(n, t_end=300.0):
    y0 = [0.0, 20.0, 0.0, 5.0, 0.0, 15.0]
    return solve_ivp(rhs, (0, t_end), y0, args=(n,), dense_output=True, rtol=1e-8, atol=1e-10, method="LSODA")


fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.4))
sol = run(2.0)
t = np.linspace(0, 300, 2000)
y = sol.sol(t)
for k, (name, c) in enumerate([("LacI", "C0"), ("TetR", "C1"), ("cI", "C2")]):
    axes[0].plot(t, y[3 + k], color=c, lw=1.6, label=name)
axes[0].set_xlabel("Time (mRNA lifetimes)")
axes[0].set_ylabel("Protein level (threshold units)")
axes[0].set_title("(a) n = 2", fontsize=10)
axes[0].legend(frameon=False, fontsize=9, loc="upper left")

ns = np.linspace(1.0, 3.5, 26)
amp = []
for n in ns:
    s = run(n, t_end=600.0)
    tt = np.linspace(400, 600, 4000)
    p1 = s.sol(tt)[3]
    amp.append(p1.max() - p1.min())
axes[1].plot(ns, amp, "o-", ms=3, color="C3")
axes[1].set_xlabel("Hill coefficient n")
axes[1].set_ylabel("Amplitude after transient")
axes[1].set_title("(b) Onset of oscillation", fontsize=10)
fig.tight_layout()
