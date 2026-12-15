"""Photostationary Z fraction of an azobenzene photoswitch as a function of the irradiation wavelength,
x_Z = eps_E*Phi_EZ / (eps_E*Phi_EZ + eps_Z*Phi_ZE), neglecting thermal Z -> E relaxation.
Absorption bands are model Gaussians (illustrative, not measured spectra): in the parent chromophore the
n-pi* bands of the two isomers lie close together (E 440 nm, Z 430 nm); in an ortho-substituted
chromophore they are separated by about 45 nm (E 460 nm, Z 415 nm), so that visible light alone
can drive each direction. Quantum yields are taken as constants (0.2 and 0.5)."""

import numpy as np
import matplotlib.pyplot as plt

PHI_EZ, PHI_ZE = 0.2, 0.5
wl = np.linspace(300, 560, 500)


def band(x, centre, width, height):
    return height * np.exp(-0.5 * ((x - centre) / width) ** 2)


def pss(eps_e, eps_z):
    return eps_e * PHI_EZ / (eps_e * PHI_EZ + eps_z * PHI_ZE)


# parent: E pi-pi* 320 nm (22000), n-pi* 440 nm (450); Z pi-pi* 275 nm (8000), n-pi* 430 nm (1500)
e1 = band(wl, 320, 30, 22000) + band(wl, 440, 30, 450)
z1 = band(wl, 275, 25, 8000) + band(wl, 430, 35, 1500)
# ortho-substituted: E n-pi* 460 nm (800), Z n-pi* 415 nm (1000), same pi-pi* bands
e2 = band(wl, 330, 30, 22000) + band(wl, 460, 25, 800)
z2 = band(wl, 280, 25, 8000) + band(wl, 415, 20, 1000)

fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(wl, 100 * pss(e1, z1), color="#2563eb", lw=2, label="parent (close n-pi* bands)")
ax.plot(wl, 100 * pss(e2, z2), color="#dc2626", lw=2, label="ortho-substituted (separated n-pi* bands)")
ax.set_xlabel("Irradiation wavelength (nm)")
ax.set_ylabel("Z isomer at photostationary state (%)")
ax.set_ylim(0, 100)
ax.legend(fontsize=8, loc="lower left")
fig.tight_layout()
