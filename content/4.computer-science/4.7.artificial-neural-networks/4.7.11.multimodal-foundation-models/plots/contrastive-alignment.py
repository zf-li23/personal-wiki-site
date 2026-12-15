"""A miniature CLIP. Paired "images" and "captions" are generated from a shared
latent factor z by two different noisy maps (so the raw features of the two
modalities are not comparable). Two linear encoders with L2-normalized outputs are
trained by minibatch gradient descent on the symmetric InfoNCE loss with a fixed
temperature. Left: training loss and top-1 image-to-text retrieval accuracy on a
held-out batch. Middle and right: cosine similarities of 16 held-out pairs before
and after training; matched pairs lie on the diagonal."""

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
k, d_img, d_txt, d_emb = 6, 24, 16, 8
A = rng.normal(size=(k, d_img))
B = rng.normal(size=(k, d_txt))


def sample(n):
    z = rng.normal(size=(n, k))
    x_img = np.tanh(z @ A) + 0.3 * rng.normal(size=(n, d_img))
    x_txt = z @ B + 0.3 * rng.normal(size=(n, d_txt))
    return x_img, x_txt


def encode(X, W):
    a = X @ W
    r = np.linalg.norm(a, axis=1, keepdims=True)
    return a / r, a, r


def softmax(L, axis):
    L = L - L.max(axis=axis, keepdims=True)
    E = np.exp(L)
    return E / E.sum(axis=axis, keepdims=True)


def loss_and_grads(Xi, Xt, Wi, Wt, tau):
    n = len(Xi)
    U, _, ru = encode(Xi, Wi)
    V, _, rv = encode(Xt, Wt)
    L = U @ V.T / tau
    Pr, Pc = softmax(L, 1), softmax(L, 0)
    idx = np.arange(n)
    loss = -0.5 * (np.log(Pr[idx, idx]).mean() + np.log(Pc[idx, idx]).mean())
    G = 0.5 * ((Pr - np.eye(n)) + (Pc - np.eye(n))) / n / tau   # dloss/dL
    gU, gV = G @ V, G.T @ U
    # backpropagate through the normalization u = a/|a|
    gA = (gU - (gU * U).sum(1, keepdims=True) * U) / ru
    gB = (gV - (gV * V).sum(1, keepdims=True) * V) / rv
    return loss, Xi.T @ gA, Xt.T @ gB


Wi = 0.3 * rng.normal(size=(d_img, d_emb))
Wt = 0.3 * rng.normal(size=(d_txt, d_emb))
Xi_test, Xt_test = sample(64)
tau, lr, steps, batch = 0.1, 0.03, 400, 64


def similarity(Wi, Wt, n=16):
    return encode(Xi_test[:n], Wi)[0] @ encode(Xt_test[:n], Wt)[0].T


S_before = similarity(Wi, Wt)
losses, accs = [], []
for step in range(steps):
    Xi, Xt = sample(batch)
    loss, gWi, gWt = loss_and_grads(Xi, Xt, Wi, Wt, tau)
    Wi -= lr * gWi
    Wt -= lr * gWt
    losses.append(loss)
    S = encode(Xi_test, Wi)[0] @ encode(Xt_test, Wt)[0].T
    accs.append(np.mean(S.argmax(1) == np.arange(len(S))))
S_after = similarity(Wi, Wt)

fig, axes = plt.subplots(1, 3, figsize=(13, 4.0), layout="constrained")
ax = axes[0]
ax.plot(losses, color="C0", lw=1.2, label="symmetric InfoNCE loss")
ax.axhline(np.log(batch), color="C0", ls=":", lw=1, label=f"log {batch} (uniform scores)")
ax.set_xlabel("training step")
ax.set_ylabel("loss")
ax2 = ax.twinx()
ax2.plot(accs, color="C1", lw=1.2, label="held-out top-1 retrieval")
ax2.axhline(1 / 64, color="C1", ls=":", lw=1)
ax2.set_ylabel("accuracy (64 candidates)")
ax2.set_ylim(0, 1)
h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, fontsize=7, loc="center right")
ax.set_title("training", fontsize=10)

for ax, S, title in [(axes[1], S_before, "cosine similarity before training"),
                     (axes[2], S_after, "cosine similarity after training")]:
    im = ax.imshow(S, cmap="RdBu_r", vmin=-1, vmax=1)
    ax.set_xlabel("caption j")
    ax.set_ylabel("image i")
    ax.set_title(title, fontsize=10)
    ax.set_xticks([0, 5, 10, 15])
    ax.set_yticks([0, 5, 10, 15])
fig.colorbar(im, ax=axes[1:], shrink=0.9)
