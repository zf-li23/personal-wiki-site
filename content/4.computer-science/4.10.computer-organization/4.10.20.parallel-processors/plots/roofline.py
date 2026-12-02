"""Rooflines of two machines (approximate vendor peak numbers) with three kernels."""
import matplotlib.pyplot as plt
import numpy as np

machines = [
    # name, peak GFLOP/s, memory bandwidth GB/s, colour
    ("server CPU, FP64 (10 TFLOP/s, 614 GB/s)", 10e3, 614, "C0"),
    ("H100 SXM, FP64 tensor (67 TFLOP/s, 3.35 TB/s)", 67e3, 3350, "C1"),
    ("H100 SXM, BF16 tensor (989 TFLOP/s, 3.35 TB/s)", 989e3, 3350, "C2"),
]
kernels = [("DAXPY", 1 / 12), ("SpMV (CSR)", 2 / 12), ("7-point stencil", 0.5), ("blocked GEMM", 64.0)]

I = np.logspace(-2, 3.5, 400)
fig, ax = plt.subplots(figsize=(8.4, 5.0))
for name, peak, bw, col in machines:
    ax.plot(I, np.minimum(peak, bw * I), color=col, label=name)
    ridge = peak / bw
    ax.plot([ridge], [peak], "o", color=col, ms=4)
    ax.annotate(f"ridge {ridge:.0f}", (ridge, peak), textcoords="offset points", xytext=(4, 5),
                fontsize=8, color=col)
for kname, k in kernels:
    ax.axvline(k, color="0.6", lw=0.7, ls=":")
    ax.text(k * 1.08, 12, kname, rotation=90, fontsize=8, va="bottom", color="0.35")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlim(1e-2, 10**3.5)
ax.set_ylim(10, 3e6)
ax.set_xlabel("arithmetic intensity (FLOP/byte of DRAM/HBM traffic)")
ax.set_ylabel("attainable performance (GFLOP/s)")
ax.legend(fontsize=8, loc="upper left")
ax.grid(True, which="major", lw=0.3, alpha=0.5)
fig.tight_layout()
