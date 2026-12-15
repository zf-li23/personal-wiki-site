"""Visual token budgets. Left: tokens per square image of side s for a ViT with
patch size 14 or 16 (N = s^2 / P^2), for patch size 14 followed by merging of 2x2
neighboring tokens (one token per 28 x 28 pixels, as in Qwen2-VL), and for
fixed-length interfaces (32 Q-Former queries, 256 resampler queries). Right:
tokens of a video against its duration, F x S, for three sampling choices,
compared with context windows of 128K and 1M tokens."""

import numpy as np
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.2))

s = np.linspace(224, 2048, 300)
ax1.plot(s, (s / 14) ** 2, color="C0", lw=2, label="ViT, patch 14")
ax1.plot(s, (s / 16) ** 2, color="C1", lw=2, label="ViT, patch 16")
ax1.plot(s, (s / 28) ** 2, color="C2", lw=2, label="patch 14 + 2x2 merge")
ax1.axhline(256, color="C4", ls="--", lw=1.4, label="resampler, 256 queries")
ax1.axhline(32, color="C3", ls="--", lw=1.4, label="Q-Former, 32 queries")
for side, P, c in [(224, 16, "C1"), (336, 14, "C0"), (1008, 28, "C2")]:
    n = (side / P) ** 2
    ax1.plot(side, n, "o", color=c, ms=5)
    ax1.annotate(f"{side}px: {n:.0f}", (side, n), textcoords="offset points",
                 xytext=(6, -12), fontsize=8)
ax1.set_yscale("log")
ax1.set_xlabel("image side s (pixels)")
ax1.set_ylabel("visual tokens per image")
ax1.set_title("tokens per image", fontsize=10)
ax1.legend(fontsize=7, loc="lower right")
ax1.grid(alpha=0.3)

minutes = np.logspace(-1, np.log10(180), 400)
for fps, per_frame, c in [(2, 256, "C0"), (1, 258, "C1"), (1, 64, "C2")]:
    ax2.plot(minutes, minutes * 60 * fps * per_frame, color=c, lw=2,
             label=f"{fps} frame/s x {per_frame} tokens")
for ctx, name in [(128_000, "128K context"), (1_000_000, "1M context")]:
    ax2.axhline(ctx, color="gray", ls=":", lw=1.2)
    ax2.annotate(name, (0.12, ctx), textcoords="offset points", xytext=(0, 4), fontsize=8)
ax2.set_yscale("log")
ax2.set_xscale("log")
ax2.set_xlabel("video duration (minutes)")
ax2.set_ylabel("visual tokens N = F x S")
ax2.set_title("tokens per video", fontsize=10)
ax2.legend(fontsize=7, loc="lower right")
ax2.grid(alpha=0.3)
fig.tight_layout()
