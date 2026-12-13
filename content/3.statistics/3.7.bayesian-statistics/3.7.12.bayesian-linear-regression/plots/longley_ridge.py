"""Ridge trace for the Longley data (response GNP deflator, six standardized predictors):
ridge coefficients against the penalty lambda, with the GCV, HKB and L-W choices of lambda.
Predictors are centered and scaled by their root mean square, as in MASS::lm.ridge."""

import numpy as np
import matplotlib.pyplot as plt

# Longley (1967) data, 1947-1962: GNP deflator, GNP, unemployed, armed forces, population, year, employed
data = np.array([
    [83.0, 234.289, 235.6, 159.0, 107.608, 1947, 60.323],
    [88.5, 259.426, 232.5, 145.6, 108.632, 1948, 61.122],
    [88.2, 258.054, 368.2, 161.6, 109.773, 1949, 60.171],
    [89.5, 284.599, 335.1, 165.0, 110.929, 1950, 61.187],
    [96.2, 328.975, 209.9, 309.9, 112.075, 1951, 63.221],
    [98.1, 346.999, 193.2, 359.4, 113.270, 1952, 63.639],
    [99.0, 365.385, 187.0, 354.7, 115.094, 1953, 64.989],
    [100.0, 363.112, 357.8, 335.0, 116.219, 1954, 63.761],
    [101.2, 397.469, 290.4, 304.8, 117.388, 1955, 66.019],
    [104.6, 419.180, 282.2, 285.7, 118.734, 1956, 67.857],
    [108.4, 442.769, 293.6, 279.8, 120.445, 1957, 68.169],
    [110.8, 444.546, 468.1, 263.7, 121.950, 1958, 66.513],
    [112.6, 482.704, 381.3, 255.2, 123.366, 1959, 68.655],
    [114.2, 502.601, 393.1, 251.4, 125.368, 1960, 69.564],
    [115.7, 518.173, 480.6, 257.2, 127.852, 1961, 69.331],
    [116.9, 554.894, 400.7, 282.7, 130.081, 1962, 70.551],
])
names = ["GNP", "Unemployed", "Armed.Forces", "Population", "Year", "Employed"]
y = data[:, 0]
Z = data[:, 1:]
Zc = Z - Z.mean(axis=0)
Zs = Zc / np.sqrt(np.mean(Zc ** 2, axis=0))
yc = y - y.mean()

lams = np.linspace(0, 0.1, 401)
coefs = np.array([np.linalg.solve(Zs.T @ Zs + lam * np.eye(6), Zs.T @ yc) for lam in lams])

fig, ax = plt.subplots(figsize=(7.5, 4.2))
for j, name in enumerate(names):
    ax.plot(lams, coefs[:, j], lw=1.6, label=name)
for lam, lab, ls in [(0.0057, "GCV", ":"), (0.0068, "HKB", "--"), (0.0527, "L-W", "-.")]:
    ax.axvline(lam, color="gray", ls=ls, lw=1)
    ax.text(lam, 23, " " + lab, fontsize=8, color="gray")
ax.axhline(0, color="black", lw=0.6)
ax.set_xlabel("ridge penalty λ")
ax.set_ylabel("coefficient (standardized predictors)")
ax.set_title("Longley data: ridge trace")
ax.legend(fontsize=8, ncol=2)
fig.tight_layout()
