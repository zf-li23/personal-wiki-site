"""Morse potential of HCl with its bound vibrational levels, compared with the harmonic approximation."""

import numpy as np
import matplotlib.pyplot as plt

h = 6.62607015e-34
c = 2.99792458e10          # cm/s
u = 1.66053906660e-27
mu = 1.00782503 * 34.96885268 / (1.00782503 + 34.96885268) * u
we = 2990.9                # harmonic wavenumber, cm^-1
De = 37230.0               # well depth, cm^-1
Re = 127.46                # pm
kf = mu * (2 * np.pi * c * we) ** 2          # N/m
a = np.sqrt(kf / (2 * h * c * De)) * 1e-12   # 1/pm
xe = we / (4 * De)
vmax = int(np.floor(1 / (2 * xe) - 0.5))

R = np.linspace(80, 450, 1500)
V = De * (1 - np.exp(-a * (R - Re))) ** 2
Vh = 0.5 * kf * ((R - Re) * 1e-12) ** 2 / (h * c)

fig, ax = plt.subplots(figsize=(7.5, 4.8))
ax.plot(R, V / 1e3, color="C0", lw=2, label="Morse")
ax.plot(R, Vh / 1e3, color="0.5", lw=1.2, ls="--", label="harmonic")
for v in range(vmax + 1):
    G = we * (v + 0.5) - we * xe * (v + 0.5) ** 2
    # classical turning points of the Morse potential
    s = np.sqrt(G / De)
    r1 = Re - np.log(1 + s) / a
    r2 = Re - np.log(1 - s) / a
    ax.plot([r1, r2], [G / 1e3, G / 1e3], color="C0", lw=0.8)
for v in range(0, 13):
    G = we * (v + 0.5)
    half = np.sqrt(2 * G * h * c / kf) * 1e12
    ax.plot([Re - half, Re + half], [G / 1e3, G / 1e3], color="0.5", lw=0.5, ls=":")
G0 = we * 0.5 - we * xe * 0.25
ax.axhline(De / 1e3, color="k", lw=0.6)
ax.annotate("", xy=(380, De / 1e3), xytext=(380, 0),
            arrowprops=dict(arrowstyle="<->", color="C3"))
ax.text(385, De / 2e3, r"$\tilde D_{\mathrm{e}}$", color="C3", fontsize=11)
ax.annotate("", xy=(330, De / 1e3), xytext=(330, G0 / 1e3),
            arrowprops=dict(arrowstyle="<->", color="C2"))
ax.text(300, De / 2e3, r"$\tilde D_0$", color="C2", fontsize=11)
ax.text(150, 1.0, "v = 0", fontsize=8)
ax.set_xlim(80, 450)
ax.set_ylim(0, 45)
ax.set_xlabel(r"$R\,/\,\mathrm{pm}$")
ax.set_ylabel(r"$V\,/\,10^3\,\mathrm{cm^{-1}}$")
ax.set_title(f"HCl: Morse potential with {vmax + 1} bound levels")
ax.legend(loc="lower right", fontsize=9)
fig.tight_layout()
