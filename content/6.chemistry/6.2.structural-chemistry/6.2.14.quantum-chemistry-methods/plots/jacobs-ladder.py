"""Schematic of Perdew's Jacob's ladder of density functional approximations."""

import matplotlib.pyplot as plt

rungs = [
    ("LDA", r"$\rho$", "SVWN"),
    ("GGA", r"$\nabla\rho$", "PBE, BLYP"),
    ("meta-GGA", r"$\tau$ or $\nabla^2\rho$", "TPSS, SCAN"),
    ("hybrid", "occupied orbitals (HF exchange)", "B3LYP, PBE0, M06-2X"),
    ("double hybrid", "virtual orbitals (MP2, RPA)", "B2PLYP, XYG3"),
]

fig, ax = plt.subplots(figsize=(8.6, 6))
xl, xr = 0.0, 1.6
ax.plot([xl, xl], [0, 6.2], color="0.35", lw=3)
ax.plot([xr, xr], [0, 6.2], color="0.35", lw=3)
for k, (name, info, ex) in enumerate(rungs, start=1):
    ax.plot([xl, xr], [k, k], color="0.35", lw=3)
    ax.text(xr + 0.25, k + 0.08, f"rung {k}: {name}", fontsize=11, va="bottom", weight="bold")
    ax.text(xr + 0.25, k - 0.05, f"adds {info};  e.g. {ex}", fontsize=9, va="top")
ax.text((xl + xr) / 2, -0.35, "Hartree world (no exchange-correlation)", ha="center", fontsize=10)
ax.text((xl + xr) / 2, 6.55, "heaven of chemical accuracy", ha="center", fontsize=11, style="italic")
ax.annotate("", xy=(-0.45, 6.0), xytext=(-0.45, 0.6),
            arrowprops=dict(arrowstyle="-|>", color="C0", lw=1.5))
ax.text(-0.55, 3.3, "accuracy and cost\n(typically) increase", rotation=90, ha="right", va="center",
        color="C0", fontsize=10)
ax.set_xlim(-1.2, 6.3)
ax.set_ylim(-0.7, 7.0)
ax.axis("off")
fig.tight_layout()
