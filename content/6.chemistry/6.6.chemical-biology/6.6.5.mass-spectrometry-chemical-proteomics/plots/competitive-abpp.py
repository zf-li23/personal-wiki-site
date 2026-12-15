# Competitive ABPP with a covalent inhibitor. A sample is pre-incubated with an inhibitor, then labeled with the
# probe; the remaining probe signal measures the fraction of active sites still free. For a reversible
# inhibitor at equilibrium, remaining = 1 / (1 + [I]/IC50). For an irreversible inhibitor the pre-incubation
# time matters: remaining = exp(-k_obs t) with k_obs = k_inact [I] / (K_I + [I]); here k_inact = 0.01 s^-1 and
# K_I = 1 uM (k_inact/K_I = 1e4 M^-1 s^-1). A: dose-response curves after 15 and 60 min pre-incubation, and the
# reversible case with IC50 = 1 uM. B: the apparent IC50 of the irreversible inhibitor falls as 1/t, while the
# reversible one stays constant, so potencies of covalent compounds are only comparable at equal incubation time.
import matplotlib.pyplot as plt
import numpy as np

kinact, KI = 0.01, 1e-6
I = np.logspace(-9, -4, 300)


def covalent(t):
    kobs = kinact * I / (KI + I)
    return np.exp(-kobs * t)


fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6))
for t, lab in ((900, "15 min"), (3600, "60 min")):
    a.semilogx(I * 1e6, covalent(t), label=f"covalent, {lab}")
a.semilogx(I * 1e6, 1 / (1 + I / 1e-6), "--", color="0.4", label="reversible, IC50 = 1 uM")
a.set_xlabel("inhibitor / uM"); a.set_ylabel("probe labeling remaining"); a.legend(frameon=False, fontsize=8)
a.set_title("A", loc="left")
t = np.linspace(300, 7200, 200)
ic50 = np.log(2) / (t * kinact / KI) * 1e6  # low-concentration limit of the covalent IC50, in uM
b.loglog(t / 60, ic50, label="covalent")
b.loglog(t / 60, np.full_like(t, 1.0), "--", color="0.4", label="reversible")
b.set_xlabel("pre-incubation time / min"); b.set_ylabel("apparent IC50 / uM"); b.legend(frameon=False, fontsize=8)
b.set_title("B", loc="left")
fig.tight_layout()
