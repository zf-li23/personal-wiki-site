"""Typical library sizes (number of different members that can be handled in one experiment) of selection and
display platforms, as ranges on a logarithmic axis. The ranges are representative orders of magnitude from the
literature, not limits of the methods in every laboratory. For comparison, the number of different peptides of
length 7 (20^7) and of length 10 (20^10) is shown by vertical lines."""

import matplotlib.pyplot as plt

rows = [
    ("OBOC bead libraries", 5, 6.5, "#9ca3af"),
    ("Yeast display", 7, 9.5, "#d97706"),
    ("Bacterial display", 7, 10, "#d97706"),
    ("Phage display", 9, 11, "#2563eb"),
    ("DNA-encoded libraries", 8, 11, "#9ca3af"),
    ("Ribosome display", 11, 13.5, "#16a34a"),
    ("mRNA display", 12, 14, "#16a34a"),
    ("SELEX (nucleic acid pools)", 13, 15, "#7c3aed"),
]
fig, ax = plt.subplots(figsize=(7.4, 3.8))
for i, (name, lo, hi, col) in enumerate(rows):
    ax.barh(i, hi - lo, left=lo, color=col, alpha=0.85, height=0.55)
ax.set_yticks(range(len(rows)))
ax.set_yticklabels([r[0] for r in rows], fontsize=9)
ax.invert_yaxis()
ax.set_xlabel("Library size ($\\log_{10}$ of the number of members)")
ax.axvline(7 * 1.30103, color="0.4", lw=0.9, ls="--")
ax.text(7 * 1.30103 + 0.1, 7.55, "$20^7$", fontsize=8, color="0.3")
ax.axvline(10 * 1.30103, color="0.4", lw=0.9, ls="--")
ax.text(10 * 1.30103 + 0.1, 7.55, "$20^{10}$", fontsize=8, color="0.3")
ax.set_xlim(4, 16)
fig.tight_layout()
