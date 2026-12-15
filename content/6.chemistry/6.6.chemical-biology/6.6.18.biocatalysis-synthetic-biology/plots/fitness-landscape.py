"""Directed evolution on a model fitness landscape. A sequence is reduced to two abstract coordinates
(x, y) and the fitness is a sum of Gaussian peaks of different heights (a rugged landscape with one
global and three local optima). Each round, a library of N mutants is made from the parents by random
steps in (x, y) (Gaussian, standard deviation 0.45), the best 3 % are kept as the parents of the next round
(a screen with a fixed number of survivors). (a) Three independent runs from the same
start (N = 100): the walk ends on whichever peak the first rounds happen to climb, and most runs stop on a
local optimum. (b) Fraction of 100 runs per library size that end on the global peak after 10 rounds
(fitness above 0.9): a larger library offers more large steps per round, and the screen keeps the best of them."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
peaks = [(2.2, 2.0, 1.00, 0.8), (-1.8, -1.5, 0.60, 0.9), (-1.6, 2.2, 0.70, 0.8), (2.0, -1.9, 0.55, 0.8)]


def fitness(p):
    p = np.atleast_2d(p)
    f = np.zeros(len(p))
    for cx, cy, h, w in peaks:
        f += h * np.exp(-((p[:, 0] - cx) ** 2 + (p[:, 1] - cy) ** 2) / (2 * w**2))
    return f


def evolve(start, n_lib, rounds=10, sigma=0.45, keep=0.03):
    parents = np.tile(np.asarray(start, float), (max(2, int(n_lib * keep)), 1))
    path, best = [parents[0].copy()], [fitness(parents[:1])[0]]
    for _ in range(rounds):
        idx = rng.integers(0, len(parents), n_lib)
        lib = parents[idx] + rng.normal(0, sigma, (n_lib, 2))
        f = fitness(lib)
        order = np.argsort(f)[::-1][: max(2, int(n_lib * keep))]
        parents = lib[order]
        path.append(parents[0].copy())
        best.append(f[order[0]])
    return np.array(path), np.array(best)


fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.8), gridspec_kw={"width_ratios": [1.1, 1]})
gx, gy = np.meshgrid(np.linspace(-3.5, 3.5, 200), np.linspace(-3.5, 3.5, 200))
gf = fitness(np.c_[gx.ravel(), gy.ravel()]).reshape(gx.shape)
START = (0.2, 0.2)
ax = axes[0]
cs = ax.contourf(gx, gy, gf, levels=12, cmap="Greys", alpha=0.55)
for c in ["C0", "C1", "C2"]:
    path, _ = evolve(START, 100, rounds=10)
    ax.plot(path[:, 0], path[:, 1], "o-", color=c, ms=3, lw=1.4)
ax.plot(*START, "ks", ms=6)
ax.set_xlabel("Sequence coordinate 1")
ax.set_ylabel("Sequence coordinate 2")
ax.set_title("(a) Three runs from one start", fontsize=10)
fig.colorbar(cs, ax=ax, label="Fitness", fraction=0.046, pad=0.03)

ax = axes[1]
sizes = [10, 30, 100, 300, 1000, 3000]
frac = []
for n_lib in sizes:
    ends = [evolve(START, n_lib, rounds=10)[1][-1] for _ in range(100)]
    frac.append(np.mean(np.array(ends) > 0.9))
ax.semilogx(sizes, frac, "o-", color="C0")
ax.set_xlabel("Library size per round, N")
ax.set_ylabel("Runs reaching the global peak")
ax.set_ylim(0, 1)
ax.set_title("(b) Library size", fontsize=10)
fig.tight_layout()
