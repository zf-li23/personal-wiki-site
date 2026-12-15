"""Left: the two generator losses as functions of the discriminator logit v of
a generated sample, with D = sigmoid(v). Middle: the magnitude of their
derivatives; the saturating loss log(1 - D) gives almost no gradient where the
discriminator confidently rejects the sample (v very negative). Right:
gradient play on the bilinear game min_x max_y xy, whose only equilibrium is
the origin: simultaneous updates spiral outward, alternating updates cycle."""

import numpy as np
import matplotlib.pyplot as plt

v = np.linspace(-8, 4, 400)
sig = 1 / (1 + np.exp(-v))

fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(13, 3.8))
ax1.plot(v, np.log(1 - sig), color="C3", lw=2, label=r"saturating: $\log(1 - D)$")
ax1.plot(v, -np.log(sig), color="C0", lw=2, label=r"non-saturating: $-\log D$")
ax1.axvspan(-8, -3, color="C7", alpha=0.12)
ax1.text(-7.8, 3.5, "fake sample\nconfidently rejected", fontsize=8)
ax1.set_xlabel("discriminator logit $v$ of a generated sample")
ax1.set_ylabel("generator loss (minimized)")
ax1.set_ylim(-5, 8.5)
ax1.legend(fontsize=8, loc="upper right")
ax1.set_title("generator losses", fontsize=10)

ax2.plot(v, sig, color="C3", lw=2, label=r"$|\mathrm{d}/\mathrm{d}v\ \log(1 - D)| = D$")
ax2.plot(v, 1 - sig, color="C0", lw=2, label=r"$|\mathrm{d}/\mathrm{d}v\ (-\log D)| = 1 - D$")
ax2.axvspan(-8, -3, color="C7", alpha=0.12)
ax2.set_xlabel("discriminator logit $v$ of a generated sample")
ax2.set_ylabel("gradient magnitude")
ax2.legend(fontsize=8, loc="center right")
ax2.set_title("gradient with respect to the logit", fontsize=10)

eta, steps = 0.15, 120
sim = [np.array([1.0, 0.0])]
alt = [np.array([1.0, 0.0])]
for _ in range(steps):
    x, y = sim[-1]
    sim.append(np.array([x - eta * y, y + eta * x]))     # both players use the old state
    x, y = alt[-1]
    x_new = x - eta * y
    alt.append(np.array([x_new, y + eta * x_new]))       # y responds to the new x
sim, alt = np.array(sim), np.array(alt)
ax3.plot(sim[:, 0], sim[:, 1], color="C3", lw=1.4, label="simultaneous updates")
ax3.plot(alt[:, 0], alt[:, 1], color="C0", lw=1.4, label="alternating updates")
ax3.plot(0, 0, "k*", ms=10, label="equilibrium")
ax3.plot(1, 0, "o", color="C7", ms=5)
ax3.set_xlabel("generator parameter $x$ (minimizes $xy$)")
ax3.set_ylabel("discriminator parameter $y$ (maximizes $xy$)")
ax3.set_aspect("equal")
ax3.legend(fontsize=8, loc="lower left")
ax3.set_title(r"gradient play on $V(x, y) = xy$", fontsize=10)
fig.tight_layout()
