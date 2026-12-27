"""Five regression models for grouped data, illustrated with simulated group-level coefficients.
Top row: the regression lines of 15 groups (the population line in black). Bottom row: the
group intercepts against the group slopes. Simple regression has one line; the random intercept
model shifts it; the random intercept and slope model also varies the slope, with positive,
negative or zero correlation between intercepts and slopes."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
J = 15
mu = np.array([1.0, 1.0])          # population intercept and slope
sd = np.array([0.6, 0.35])

def draws(kind, rho=0.0):
    if kind == "simple":
        return np.tile(mu, (J, 1))
    if kind == "intercept":
        b0 = mu[0] + np.sort(rng.normal(0, sd[0], J))
        return np.column_stack([b0, np.full(J, mu[1])])
    cov = np.array([[sd[0] ** 2, rho * sd[0] * sd[1]], [rho * sd[0] * sd[1], sd[1] ** 2]])
    b = rng.multivariate_normal(mu, cov, J)
    return b[np.argsort(b[:, 0])]

panels = [
    ("Simple regression", draws("simple")),
    ("Random intercept", draws("intercept")),
    ("Random int. + slope, rho > 0", draws("slope", 0.85)),
    ("Random int. + slope, rho < 0", draws("slope", -0.85)),
    ("Random int. + slope, rho = 0", draws("slope", 0.0)),
]

x = np.linspace(0, 2, 2)
cmap = plt.get_cmap("viridis")
fig, axes = plt.subplots(2, 5, figsize=(14, 5.6), gridspec_kw={"height_ratios": [1.3, 1]})
for k, (title, b) in enumerate(panels):
    ax = axes[0, k]
    for j in range(J):
        ax.plot(x, b[j, 0] + b[j, 1] * x, color=cmap(j / (J - 1)), lw=1.2, alpha=0.85)
    ax.plot(x, mu[0] + mu[1] * x, color="black", lw=2.2)
    ax.set_title(title, fontsize=10)
    ax.set_xlim(0, 2)
    ax.set_ylim(-0.5, 5)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("x")
    if k == 0:
        ax.set_ylabel("y")
    ax2 = axes[1, k]
    ax2.scatter(b[:, 1], b[:, 0], c=[cmap(j / (J - 1)) for j in range(J)], s=22)
    ax2.scatter([mu[1]], [mu[0]], color="black", s=40, marker="D")
    ax2.set_xlim(0, 2)
    ax2.set_ylim(-0.5, 2.5)
    ax2.set_xticks([])
    ax2.set_yticks([])
    ax2.set_xlabel("slope")
    if k == 0:
        ax2.set_ylabel("intercept")
fig.tight_layout()
