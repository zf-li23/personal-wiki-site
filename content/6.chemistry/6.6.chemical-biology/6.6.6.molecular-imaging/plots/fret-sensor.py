# A FRET biosensor reports a change of distance between donor and acceptor through the efficiency
# E = 1 / (1 + (r / R0)^6), with R0 the Foerster radius (here 5.0 nm, typical of a cyan-yellow fluorescent
# protein pair). A: E against distance; the curve is steepest near r = R0, so a sensor is most sensitive when its
# two conformations lie on either side of R0. B: the acceptor/donor emission ratio of a sensor that changes its
# donor-acceptor distance from 6.5 nm (open) to 4.0 nm (closed), for three values of the orientation factor
# (kappa^2 = 2/3 is the isotropic average; R0 scales as kappa^(1/3)); the ratio is computed from E assuming
# unquenched donor emission 1 and cross-talk neglected: ratio = E / (1 - E).
import matplotlib.pyplot as plt
import numpy as np

fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.6))
r = np.linspace(2, 10, 300)
R0 = 5.0
a.plot(r, 1 / (1 + (r / R0) ** 6))
a.axvline(R0, color="0.7", lw=0.8)
for rr, lab in ((6.5, "open"), (4.0, "closed")):
    e = 1 / (1 + (rr / R0) ** 6)
    a.plot([rr], [e], "o")
    a.annotate(f"{lab}: E = {e:.2f}", (rr, e), xytext=(rr + 0.3, e + 0.12), fontsize=8)
a.set_xlabel("donor-acceptor distance r / nm")
a.set_ylabel("FRET efficiency E")
a.set_title("A", loc="left")
kappa2 = np.array([0.33, 0.67, 1.33])
labels = [r"$\kappa^2 = 0.33$", r"$\kappa^2 = 2/3$", r"$\kappa^2 = 1.33$"]
width = 0.25
for j, (k2, lab) in enumerate(zip(kappa2, labels)):
    R0k = R0 * (k2 / (2 / 3)) ** (1 / 6)
    out = []
    for rr in (6.5, 4.0):
        e = 1 / (1 + (rr / R0k) ** 6)
        out.append(e / (1 - e))
    b.bar(np.arange(2) + (j - 1) * width, out, width, label=lab)
b.set_xticks([0, 1])
b.set_xticklabels(["open (6.5 nm)", "closed (4.0 nm)"])
b.set_ylabel("acceptor / donor emission ratio")
b.legend(frameon=False, fontsize=8)
b.set_title("B", loc="left")
fig.tight_layout()
