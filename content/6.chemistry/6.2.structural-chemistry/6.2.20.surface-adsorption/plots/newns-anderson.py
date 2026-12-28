"""Newns-Anderson model with a semi-elliptic d band plus a wide sp band (constant broadening).

(a) CO-like 5sigma and 2pi* levels on a d band; (b) an O-2p-like level for three d-band centres;
(c) d-band contribution to the chemisorption energy versus the d-band centre (hybridisation term only).
Energies in eV relative to the Fermi level.
"""

import numpy as np
import matplotlib.pyplot as plt


def chemisorption_functions(E, ed, w, V, dsp):
    """Return Delta(E), Lambda(E) and the d-band DOS for a semi-elliptic band of half-width w."""
    x = E - ed
    inside = np.abs(x) <= w
    root = np.sqrt(np.clip(x**2 - w**2, 0.0, None))
    g_re = np.where(inside, x, x - np.sign(x) * root) * 2.0 / w**2
    rho_d = np.where(inside, 2.0 / (np.pi * w**2) * np.sqrt(np.clip(w**2 - x**2, 0.0, None)), 0.0)
    delta = dsp + np.pi * V**2 * rho_d
    lam = V**2 * g_re
    return delta, lam, rho_d


def adsorbate_dos(E, ea, ed, w, V, dsp):
    delta, lam, rho_d = chemisorption_functions(E, ed, w, V, dsp)
    return delta / np.pi / ((E - ea - lam) ** 2 + delta**2), rho_d


def d_band_energy(ea, ed, w, V, dsp):
    """Change of the one-electron energy (two spins, fixed Fermi level) caused by the d band."""
    E = np.linspace(-80.0, 0.0, 200001)
    delta, lam, _ = chemisorption_functions(E, ed, w, V, dsp)
    phase = np.arctan2(delta, ea + lam - E)
    phase_sp = np.arctan2(dsp * np.ones_like(E), ea - E)
    return -(2.0 / np.pi) * np.trapezoid(phase - phase_sp, E)


E = np.linspace(-10.0, 5.0, 3001)
fig, axes = plt.subplots(1, 3, figsize=(11, 4.2))

# (a) CO-like levels on a Ni-like d band
ax = axes[0]
ed, w = -1.5, 2.0
for ea, V, color, name in ((-7.0, 2.2, "C0", r"$5\sigma$"), (2.5, 2.0, "C3", r"$2\pi^*$")):
    rho, rho_d = adsorbate_dos(E, ea, ed, w, V, 0.5)
    ax.plot(rho, E, color=color, lw=1.4, label=name)
    ax.fill_betweenx(E, 0, rho, where=E <= 0, color=color, alpha=0.3)
ax.fill_betweenx(E, 0, -rho_d, color="0.6", alpha=0.6, label="metal d (mirrored)")
ax.axhline(0, color="black", lw=0.8, ls=":")
ax.text(0.8, 0.15, r"$\varepsilon_{\mathrm{F}}$", fontsize=10)
ax.set_xlim(-0.6, 1.0)
ax.set_xlabel("projected DOS (1/eV)")
ax.set_ylabel(r"$E - \varepsilon_{\mathrm{F}}$ (eV)")
ax.set_title("(a) CO-like levels on a d band", fontsize=10)
ax.legend(fontsize=8, loc="center right")

# (b) one adsorbate level, three d-band centres
ax = axes[1]
ea, V, dsp, w = -5.0, 2.0, 0.5, 1.5
for k, ed in enumerate((-3.5, -2.0, -0.5)):
    rho, rho_d = adsorbate_dos(E, ea, ed, w, V, dsp)
    shift = 0.8 * k
    ax.plot(rho + shift, E, color=f"C{k}", lw=1.4, label=rf"$\varepsilon_{{\mathrm{{d}}}} = {ed}$ eV")
    ax.fill_betweenx(E, shift, rho + shift, where=E <= 0, color=f"C{k}", alpha=0.3)
    ax.plot(shift - 0.5 * rho_d, E, color=f"C{k}", lw=0.8, ls="--")
ax.axhline(0, color="black", lw=0.8, ls=":")
ax.axhline(ea, color="0.5", lw=0.8, ls="-.")
ax.text(2.0, ea + 0.15, r"$\varepsilon_a$", fontsize=9, color="0.4")
ax.set_xlim(-0.4, 2.3)
ax.set_xticks([])
ax.set_xlabel("adsorbate DOS (solid), d DOS (dashed)")
ax.set_title("(b) antibonding state crosses the Fermi level", fontsize=10)
ax.legend(fontsize=8, loc="upper left")

# (c) d contribution to the chemisorption energy
ax = axes[2]
eds = np.linspace(-4.0, 0.0, 41)
for V, color in ((1.5, "C0"), (2.0, "C1"), (2.5, "C2")):
    dE = [d_band_energy(ea, x, w, V, dsp) for x in eds]
    ax.plot(eds, dE, color=color, lw=1.6, label=rf"$V_{{a\mathrm{{d}}}} = {V}$ eV")
ax.set_xlabel(r"d-band centre $\varepsilon_{\mathrm{d}} - \varepsilon_{\mathrm{F}}$ (eV)")
ax.set_ylabel(r"$\Delta E_{\mathrm{d}}$ (eV)")
ax.set_title("(c) higher d-band centre, stronger bond", fontsize=10)
ax.legend(fontsize=8)
fig.tight_layout()
