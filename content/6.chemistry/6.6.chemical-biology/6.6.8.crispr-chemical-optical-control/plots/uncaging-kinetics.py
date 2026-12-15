"""First-order release of a photocaged compound in a thin, optically dilute sample.
The rate constant is k = 2.303 * eps * Phi * I0, with the molar absorption coefficient eps (in cm^2 per mol,
i.e. 1000 times the usual L mol^-1 cm^-1), the quantum yield Phi of release and the photon flux density I0
(einstein cm^-2 s^-1, converted from the irradiance at 365 nm). The product eps*Phi ('uncaging efficiency')
of 30, 300 and 3000 L mol^-1 cm^-1 stands for a poor, a moderate and an efficient photocage (illustrative values)."""

import numpy as np
import matplotlib.pyplot as plt

N_A, H, C = 6.022e23, 6.626e-34, 2.998e8
WAVELENGTH = 365e-9
EINSTEIN_J = N_A * H * C / WAVELENGTH  # energy of one mole of 365 nm photons, J


def flux(irradiance_mw_cm2):
    """Photon flux density in einstein cm^-2 s^-1."""
    return irradiance_mw_cm2 * 1e-3 / EINSTEIN_J


def rate(eps_phi, irradiance_mw_cm2):
    return 2.303 * eps_phi * 1e3 * flux(irradiance_mw_cm2)  # s^-1


EFF = [(30, "#6b7280"), (300, "#2563eb"), (3000, "#dc2626")]
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.6))

t = np.linspace(0, 600, 400)
for ep, col in EFF:
    axes[0].plot(t / 60, 1 - np.exp(-rate(ep, 5.0) * t), color=col, lw=2, label=rf"$\varepsilon\Phi$ = {ep}")
axes[0].set_xlabel("Irradiation time (min), 5 mW cm$^{-2}$")
axes[0].set_ylabel("Fraction released")
axes[0].legend(fontsize=8, title=r"L mol$^{-1}$ cm$^{-1}$", title_fontsize=8)

irr = np.logspace(-1, 2, 100)
for ep, col in EFF:
    axes[1].loglog(irr, np.log(10) / rate(ep, irr), color=col, lw=2)
axes[1].axhline(60, color="0.6", lw=0.7, ls=":")
axes[1].set_xlabel("Irradiance at 365 nm (mW cm$^{-2}$)")
axes[1].set_ylabel("Time to 90 % release (s)")
fig.tight_layout()
