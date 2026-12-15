# Thermal proteome profiling in a two-state model. Native protein N unfolds to U with K_u = exp(-dG/RT),
# dG = dH (1 - T/Tm) (heat capacity change neglected); unfolded protein aggregates and drops out of the
# soluble fraction. A ligand that binds only the native state (dissociation constant Kd) multiplies the native
# population by (1 + [L]/Kd), so the soluble fraction is (1 + L/Kd) / (1 + L/Kd + K_u). A: melting curves of a
# protein with Tm = 52 C and dH = 400 kJ/mol without ligand and with [L]/Kd = 10 and 100. B: the melting shift
# against [L]/Kd for three unfolding enthalpies; to first order dTm = RT ln(1 + [L]/Kd) / dS_u with dS_u = dH/Tm.
# Kd is assumed independent of temperature, which overestimates the shift at the melting temperature.
import matplotlib.pyplot as plt
import numpy as np

R = 8.314e-3  # kJ mol-1 K-1


def soluble(T, Tm, dH, ratio):
    Ku = np.exp(-dH * (1 - T / Tm) / (R * T))
    return (1 + ratio) / (1 + ratio + Ku)


def tm(Tm, dH, ratio):
    T = np.linspace(Tm - 15, Tm + 40, 20000)
    f = soluble(T, Tm, dH, ratio)
    return T[np.argmin(abs(f - 0.5))]


fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6))
T = np.linspace(37, 67, 300) + 273.15
Tm0 = 52 + 273.15
for ratio, lab in ((0, "no ligand"), (10, "[L]/Kd = 10"), (100, "[L]/Kd = 100")):
    a.plot(T - 273.15, soluble(T, Tm0, 400, ratio), label=lab)
a.axhline(0.5, color="0.7", lw=0.8)
a.set_xlabel("temperature / C"); a.set_ylabel("soluble fraction"); a.legend(frameon=False, fontsize=8)
a.set_title("A", loc="left")
r = np.logspace(-1, 3, 40)
for dH in (200, 400, 600):
    b.semilogx(r, [tm(Tm0, dH, x) - Tm0 for x in r], label=f"dH = {dH} kJ/mol")
b.set_xlabel("[L] / Kd"); b.set_ylabel("melting shift / K"); b.legend(frameon=False, fontsize=8)
b.set_title("B", loc="left")
fig.tight_layout()
