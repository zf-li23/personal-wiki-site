import numpy as np
import matplotlib.pyplot as plt

# Valence force field for H2O: two O-H stretches and one bend, no interaction terms.
AMU = 1.66053907e-27
masses = np.array([15.995, 1.008, 1.008]) * AMU
r0 = 0.9578e-10
theta0 = np.radians(104.48)
X0 = np.array(
    [
        [0.0, 0.0, 0.0],
        [r0 * np.sin(theta0 / 2), 0.0, -r0 * np.cos(theta0 / 2)],
        [-r0 * np.sin(theta0 / 2), 0.0, -r0 * np.cos(theta0 / 2)],
    ]
)


def internal(x):
    x = x.reshape(3, 3)
    a, b = x[1] - x[0], x[2] - x[0]
    cos_t = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
    return np.array([np.linalg.norm(a), np.linalg.norm(b), np.arccos(cos_t)])


x0 = X0.ravel()
step = 1e-14
B = np.zeros((3, 9))
for k in range(9):
    e = np.zeros(9)
    e[k] = step
    B[:, k] = (internal(x0 + e) - internal(x0 - e)) / (2 * step)

F = np.diag([845.0, 845.0, 0.76e-18])  # N/m, N/m, J/rad^2
K = B.T @ F @ B
m3 = np.repeat(masses, 3)
Kw = K / np.sqrt(np.outer(m3, m3))
w2, vecs = np.linalg.eigh(Kw)
order = np.argsort(w2)[-3:]
modes = []
for idx in order:
    disp = (vecs[:, idx] / np.sqrt(m3)).reshape(3, 3)
    disp /= np.abs(disp).max()
    modes.append(disp)

# sort into symmetric stretch, bend, antisymmetric stretch by symmetry and frequency
def is_symmetric(d):
    return np.isclose(d[1, 0], -d[2, 0], atol=1e-6) and np.isclose(d[1, 2], d[2, 2], atol=1e-6)

sym = [d for d in modes if is_symmetric(d)]
asym = [d for d in modes if not is_symmetric(d)][0]
bend, stretch = sym[0], sym[1]  # eigenvalues are ascending
panels = [
    (stretch, r"$\nu_1$ symmetric stretch ($a_1$)" + "\n" + r"3657 cm$^{-1}$"),
    (bend, r"$\nu_2$ bend ($a_1$)" + "\n" + r"1595 cm$^{-1}$"),
    (asym, r"$\nu_3$ antisymmetric stretch ($b_1$)" + "\n" + r"3756 cm$^{-1}$"),
]

fig, axes = plt.subplots(1, 3, figsize=(12, 3.9))
pos = X0[:, [0, 2]] * 1e10
for ax, (d, title) in zip(axes, panels):
    if d[1, 2] > 0 and d is not asym:
        d = -d
    ax.plot(*pos[[1, 0, 2]].T, color="#94a3b8", lw=4, zorder=1)
    ax.scatter(*pos[0], s=900, color="#dc2626", zorder=2, edgecolors="none")
    ax.scatter(*pos[1:].T, s=380, color="#a3a3a3", zorder=2, edgecolors="none")
    for p, v in zip(pos, d[:, [0, 2]]):
        if np.linalg.norm(v) > 0.03:
            ax.annotate("", xy=p + 0.55 * v, xytext=p, arrowprops=dict(arrowstyle="-|>", color="#2563eb", lw=2.2, mutation_scale=16), zorder=3)
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.35, 0.55)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title, fontsize=11)
fig.subplots_adjust(left=0.01, right=0.99, top=0.82, bottom=0.02, wspace=0.05)
