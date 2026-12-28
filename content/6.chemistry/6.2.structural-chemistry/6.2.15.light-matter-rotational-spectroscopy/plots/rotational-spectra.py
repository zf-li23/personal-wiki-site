"""Pure rotational absorption spectrum of H35Cl and rotational Raman spectrum of 14N2 at 300 K."""

import numpy as np
import matplotlib.pyplot as plt

c2 = 1.438777  # second radiation constant hc/k_B in cm K
T = 300.0

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2))

# H35Cl: B0 and centrifugal distortion constant (cm^-1)
B, Dc = 10.4398, 5.32e-4
J = np.arange(0, 16)
F = B * J * (J + 1) - Dc * (J * (J + 1)) ** 2
nu = 2 * B * (J + 1) - 4 * Dc * (J + 1) ** 3          # J+1 <- J
pop = (2 * J + 1) * np.exp(-c2 * F / T)
pop /= pop.sum()
# integrated absorption ~ nu * (J+1)/(2J+1) * N_J * (1 - exp(-hc nu / kT))
inten = nu * (J + 1) / (2 * J + 1) * pop * (1 - np.exp(-c2 * nu / T))
inten /= inten.max()
ax1.vlines(nu, 0, inten, color="C0", lw=2)
for j in (0, 3, 6, 9, 12):
    ax1.text(nu[j], inten[j] + 0.03, f"{j + 1}←{j}", ha="center", fontsize=8)
ax1.set_xlabel(r"$\tilde\nu\,/\,\mathrm{cm^{-1}}$")
ax1.set_ylabel("relative intensity")
ax1.set_ylim(0, 1.15)
ax1.set_xlim(0, 360)
ax1.set_title(r"H$^{35}$Cl pure rotational absorption, 300 K")
ax1.text(200, 0.95, r"spacing $\approx 2\tilde B = 20.9\ \mathrm{cm^{-1}}$", fontsize=9)

# 14N2 rotational Raman: B0 = 1.990 cm^-1, nuclear spin I = 1 -> even:odd = 6:3
B2 = 1.98957
J = np.arange(0, 30)
F2 = B2 * J * (J + 1)
g_ns = np.where(J % 2 == 0, 6, 3)
N = g_ns * (2 * J + 1) * np.exp(-c2 * F2 / T)
N = N / N.sum()
pt = (J + 1) * (J + 2) / ((2 * J + 1) * (2 * J + 3))   # Placzek-Teller factor, J+2 <- J
shift_S = B2 * (4 * J + 6)                              # Stokes, J+2 <- J
I_S = N * pt
Jas = J[J >= 2]
pt_as = Jas * (Jas - 1) / ((2 * Jas + 1) * (2 * Jas - 1))  # J-2 <- J
I_aS = N[J >= 2] * pt_as
shift_aS = -B2 * (4 * Jas - 2)
scale = max(I_S.max(), I_aS.max())
ax2.vlines(-shift_S, 0, I_S / scale, color="C3", lw=1.5, label="Stokes (ΔJ = +2)")
ax2.vlines(-shift_aS, 0, I_aS / scale, color="C4", lw=1.5, label="anti-Stokes (ΔJ = −2)")
ax2.vlines(0, 0, 1.1, color="0.5", lw=2, ls=":")
ax2.text(0, 1.12, "Rayleigh", ha="center", fontsize=8, color="0.4")
ax2.set_xlabel(r"$\tilde\nu - \tilde\nu_0\,/\,\mathrm{cm^{-1}}$")
ax2.set_ylim(0, 1.25)
ax2.set_xlim(-150, 150)
ax2.set_title(r"$^{14}$N$_2$ rotational Raman, 300 K (even : odd J = 2 : 1)")
ax2.legend(fontsize=8, loc="upper left")
fig.tight_layout()
