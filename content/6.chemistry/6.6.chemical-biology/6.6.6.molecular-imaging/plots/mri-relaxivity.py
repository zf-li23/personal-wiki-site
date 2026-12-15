# Inner-sphere longitudinal relaxivity of a Gd(III) chelate with one inner-sphere water (q = 1) from the
# Solomon-Bloembergen equation, as a function of the rotational correlation time tau_R. Illustrative
# parameters: Gd-H distance 3.1 A, S = 7/2, water residence time 200 ns, electronic relaxation time held at
# 3 ns (in reality it depends on the field), outer-sphere contribution neglected (it adds about 1.5-2
# mM-1 s-1). 1/T1m = (2/15) (mu0/4pi)^2 gI^2 (g muB)^2 S(S+1) r^-6 [3 tc/(1 + wI^2 tc^2) + 7 tc/(1 + wS^2 tc^2)],
# 1/tc = 1/tau_R + 1/tau_m + 1/T1e, r1 = q / (55.5 (T1m + tau_m)) per mM. A small chelate tumbles in about
# 70 ps, far faster than the Larmor period, and is poorly relaxing; slowing its rotation by binding to
# a protein or a nanoparticle moves tau_c toward 1/omega_I and raises r1 several-fold at clinical fields.
import matplotlib.pyplot as plt
import numpy as np

mu0 = 4e-7 * np.pi
gI, g, muB, S, r = 2.675e8, 2.0, 9.274e-24, 3.5, 3.1e-10


def r1(tauR, B, tm=200e-9, T1e=3e-9, q=1):
    wI = gI * B
    wS = 658.2 * wI
    tc = 1 / (1 / tauR + 1 / tm + 1 / T1e)
    inv = (2 / 15) * (mu0 / 4 / np.pi) ** 2 * gI ** 2 * (g * muB) ** 2 * S * (S + 1) / r ** 6 * (
        3 * tc / (1 + wI ** 2 * tc ** 2) + 7 * tc / (1 + wS ** 2 * tc ** 2))
    return 1e-3 * q / 55.5 / (1 / inv + tm)


tau = np.logspace(-11, -7, 200)
fig, ax = plt.subplots(figsize=(6.2, 3.6))
for B in (0.5, 1.5, 3.0):
    ax.semilogx(tau * 1e9, r1(tau, B), label=f"{B} T")
ax.axvspan(0.05, 0.1, color="0.88")
ax.text(0.052, 22, "small\nchelate", fontsize=8)
ax.set_xlabel("rotational correlation time / ns")
ax.set_ylabel("inner-sphere relaxivity r1 / mM$^{-1}$ s$^{-1}$")
ax.legend(frameon=False, fontsize=8, title="field", title_fontsize=8)
fig.tight_layout()
