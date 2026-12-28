"""Volcano curves for the model reaction A2 + 2B -> 2AB on a surface.

Step 1: A2(g) + 2* -> 2A* (dissociative adsorption, BEP: Ea1 = 0.9 dE1 + 2.0 eV);
step 2: A* + B(g) -> AB(g) + * (Ea2 = 0.9 dE2 + 1.2 eV, dE2 = (dE - dE1)/2).
(a) step 1 rate-determining, step 2 in equilibrium, three temperatures;
(b) Sabatier analysis at 600 K: v = min(v1_max, v2_max) compared with the model of (a).
Illustrative parameters; energies in eV, pressures in bar.
"""

import numpy as np
import matplotlib.pyplot as plt

KB = 8.617333e-5      # eV/K
H = 4.135668e-15      # eV s
S_A2 = 2.0e-3         # gas-phase entropy of A2, eV/K (about 190 J/(mol K))
DE = -1.5             # overall reaction energy, eV
P_A2, P_B, P_AB = 1.0, 1.0, 0.01


def bep(dE, slope, offset):
    """BEP barrier, never below zero or below the reaction energy."""
    return np.maximum.reduce([slope * dE + offset, np.zeros_like(dE), dE])


def model(dE1, T):
    kT = KB * T
    K1 = np.exp(-dE1 / kT) * np.exp(-S_A2 / KB)
    k1 = kT / H * np.exp(-bep(dE1, 0.9, 2.0) / kT) * np.exp(-S_A2 / KB)
    K = np.exp(-(DE + T * S_A2) / kT)
    K2 = np.sqrt(K / K1)
    gamma = P_AB**2 / (P_A2 * P_B**2 * K)
    theta_free = 1.0 / (1.0 + P_AB / (P_B * K2))
    r_rds = k1 * P_A2 * theta_free**2 * (1.0 - gamma)
    dE2 = (DE - dE1) / 2.0
    k2 = kT / H * np.exp(-bep(dE2, 0.9, 1.2) / kT)
    r1_max = k1 * P_A2 * (1.0 - gamma)
    r2_max = k2 * P_B * (1.0 - gamma)
    return r_rds, r1_max, r2_max


dE1 = np.linspace(-3.5, 0.5, 401)
fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))

ax = axes[0]
for T, color in ((500, "C0"), (600, "C1"), (700, "C3")):
    r, _, _ = model(dE1, T)
    ax.plot(dE1, np.log10(r), color=color, lw=1.6, label=f"T = {T} K")
    i = np.argmax(r)
    ax.plot(dE1[i], np.log10(r[i]), "o", color=color, ms=4)
ax.set_xlabel(r"adsorption energy $\Delta E_1$ (eV)")
ax.set_ylabel(r"$\log_{10}(\mathrm{TOF}/\mathrm{s^{-1}})$")
ax.set_ylim(-14, 4)
ax.set_title("(a) microkinetic model, step 1 rate-determining", fontsize=10)
ax.text(-3.4, -12.5, "A* blocks the sites", fontsize=8)
ax.text(-0.9, -12.5, "A2 hard to\ndissociate", fontsize=8)
ax.legend(fontsize=8, loc="upper left")

ax = axes[1]
T = 600
r, r1, r2 = model(dE1, T)
ax.plot(dE1, np.log10(r1), color="C0", lw=1.0, ls="--", label=r"$v_1^{\max} = k_1 p_{\mathrm{A_2}}(1-\Gamma)$")
ax.plot(dE1, np.log10(r2), color="C2", lw=1.0, ls="--", label=r"$v_2^{\max} = k_2 p_{\mathrm{B}}(1-\Gamma)$")
ax.plot(dE1, np.log10(np.minimum(r1, r2)), color="black", lw=2.0, label="Sabatier analysis (min)")
ax.plot(dE1, np.log10(r), color="C1", lw=1.4, label="model of (a), 600 K")
ax.set_xlabel(r"adsorption energy $\Delta E_1$ (eV)")
ax.set_ylim(-14, 10)
ax.set_title("(b) Sabatier analysis: two straight lines", fontsize=10)
ax.legend(fontsize=8, loc="lower center")
fig.tight_layout()
