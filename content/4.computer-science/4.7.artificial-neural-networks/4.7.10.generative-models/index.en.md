---
title: Autoencoders and Generative Models
description: Autoencoders (undercomplete, sparse, denoising; the link to PCA and to masked language modeling); variational autoencoders (latent variable models, the evidence lower bound, the reparameterization trick, class-conditioned and conditional VAEs); generative adversarial networks (the minimax game, the optimal discriminator and the Jensen–Shannon divergence, DCGAN and transposed convolutions); unstable training, mode collapse, the non-saturating loss, Lipschitz constraints, Wasserstein GANs and gradient penalties; conditional, text-to-image and image-to-image GANs; diffusion models (DDPM, the noise-prediction objective, score matching, classifier-free guidance, latent diffusion) and flow matching, compared with VAEs and GANs.
---

All the networks of the previous chapters were trained to predict something: a label, the next **token**, a masked word. This chapter turns to networks that learn the structure of the data itself, first in order to compress it and then in order to create new examples. An autoencoder learns a code from which the input can be reconstructed; with suitable constraints the code captures the factors of variation of the data, and the same idea, with corrupted inputs, underlies the masked pre-training of **BERT** ([4.7.7](/4.7.7)). An autoencoder cannot generate new data, because nothing tells us which codes are valid. The variational autoencoder repairs this by making the code a **latent variable** with a known prior and training the model by maximizing the **evidence lower bound**, the objective of variational inference from [3.5.6](/3.5.6). Generative adversarial networks abandon likelihoods altogether: a generator learns to fool a discriminator that learns to tell real from generated samples, which yields sharp images but a delicate two-player optimization. Most of the chapter follows these two families and their conditional versions. Its last section introduces diffusion models and flow matching, which since about 2021 have replaced GANs as the standard method for generating images, audio and video; they are the image and video generators behind the multimodal models of the next chapter, [4.7.11](/4.7.11). The probabilistic tools used here, **maximum likelihood estimation**, the **KL divergence** and the **EM algorithm**, come from 3.2–3.5, and the convolutional building blocks from [4.7.3](/4.7.3).

## 10.1. Autoencoders

### 10.1.1. Learning Without Labels

A supervised network compares its prediction with a target, and the error defines the loss. Without targets, what should the loss be? An autoencoder uses the input itself as the target: an *encoder* maps the input to a code, a *decoder* maps the code back to the input space, and the loss measures the reconstruction error. The code, a learned representation, is the actual product; the decoder is often discarded after training. Autoencoders are used for **representation learning**, dimension reduction, denoising, as components of generative models and, historically, for layer-wise pre-training of deep networks.

**Definition 10.1.1 (Autoencoder)** An **autoencoder** consists of an encoder $c\colon \mathbb{R}^n \to \mathbb{R}^k$ and a decoder $f\colon \mathbb{R}^k \to \mathbb{R}^n$, both parameterized networks, trained to minimize the average reconstruction loss

$$
\mathcal{L} = \frac{1}{m}\sum_{i=1}^m \ell\Bigl(\boldsymbol{v}^{(i)}, f\bigl(c(\boldsymbol{v}^{(i)})\bigr)\Bigr)
$$
over training inputs $\boldsymbol{v}^{(1)}, \dots, \boldsymbol{v}^{(m)}$. The vector $c(\boldsymbol{v})$ is the *code* (latent representation) of $\boldsymbol{v}$.

### 10.1.2. Encoder, Decoder and Loss

In the simplest case both maps are single layers with a nonlinearity, $c(\boldsymbol{v}) = \operatorname{sigmoid}(W_1\boldsymbol{v} + \boldsymbol{\theta})$ and $f(\boldsymbol{c}) = \operatorname{sigmoid}(W_2\boldsymbol{c} + \boldsymbol{\eta})$, where $\operatorname{sigmoid}(t) = 1/(1 + \mathrm{e}^{-t})$ is applied elementwise (written $\sigma$ in [4.7.2](/4.7.2); we reserve $\sigma$ for standard deviations in this chapter). The weights may be *tied*, $W_2 = W_1^{\mathsf T}$, which halves the number of parameters and acts as a **regularization**; deep autoencoders stack several layers on each side, convolutional ones use convolutions in the encoder and **transposed convolutions** in the decoder.

The loss is a negative log-likelihood of the input under a distribution whose parameters the decoder outputs, exactly as for supervised outputs in [4.7.1](/4.7.1#sec-1.5.2):

- real inputs with a Gaussian model $\boldsymbol{v} \sim \mathcal{N}(f(c(\boldsymbol{v})), \sigma^2 I)$ give, up to constants, the squared error $\ell = \lVert\boldsymbol{v} - f(c(\boldsymbol{v}))\rVert^2$;
- binary inputs (or intensities in $[0, 1]$) with independent Bernoulli outputs give the binary **cross-entropy** $\ell = -\sum_j \bigl(v_j\log f_j + (1 - v_j)\log(1 - f_j)\bigr)$.

### 10.1.3. Undercomplete Autoencoders

An autoencoder approximates the identity map, and the identity is easy to learn if nothing prevents it.

**Example 10.1.1 (A trivial solution)** Let the units be binary threshold units, $c(\boldsymbol{v}) = \boldsymbol{1}[W_1\boldsymbol{v} + \boldsymbol{\theta} > 0]$ elementwise, and let the code have as many units as the input. Then $W_1 = W_2 = I$ and $\boldsymbol{\theta} = \boldsymbol{\eta} = -0.5\cdot\boldsymbol{1}$ reconstruct every binary input exactly: an input bit $0$ gives pre-activation $-0.5$ and code $0$, an input bit $1$ gives $0.5$ and code $1$, and the decoder repeats the same step. The loss is zero and nothing has been learned.

Useful autoencoders therefore restrict the code. The classical restriction is a bottleneck, $k < n$: an *undercomplete* autoencoder must discover correlated input features to squeeze the input through fewer units. In the linear case it rediscovers **principal component analysis** ([3.4.5](/3.4.5)).

**Proposition 10.1.1 (Linear autoencoders and PCA)** Let the columns of $X \in \mathbb{R}^{n \times m}$ be centered training inputs and consider a linear autoencoder $\hat X = W_2W_1X$ with $W_1 \in \mathbb{R}^{k \times n}$, $W_2 \in \mathbb{R}^{n \times k}$, $k < n$, trained with squared error $\lVert X - W_2W_1X\rVert_{\mathrm{F}}^2$. If $U_k$ holds the $k$ leading left singular vectors of $X$ (the leading principal directions), then $W_1 = U_k^{\mathsf T}$, $W_2 = U_k$ is a global minimizer, and at every global minimizer $W_2W_1X = U_kU_k^{\mathsf T}X$ when the $k$-th and $(k+1)$-th singular values differ.

**Proof** The reconstruction $W_2W_1X$ has rank at most $k$. By the Eckart–Young theorem the closest matrix of rank at most $k$ to $X$ in Frobenius norm is the truncated singular value decomposition $U_kU_k^{\mathsf T}X$, unique when $s_k > s_{k+1}$. The choice $W_1 = U_k^{\mathsf T}$, $W_2 = U_k$ attains it. $\square$

The linear autoencoder thus learns the principal subspace, though not necessarily an orthonormal basis of it: any $W_1 = AU_k^{\mathsf T}$, $W_2 = U_kA^{-1}$ with invertible $A$ is equally good. Baldi and Hornik (1989) showed moreover that its loss has no local minima other than the global ones. Nonlinear encoders and decoders can learn curved low-dimensional manifolds, which is what makes deep autoencoders more powerful than PCA.

### 10.1.4. Sparse Autoencoders

A bottleneck is not the only restriction. A code may have many units, even more than the input (*overcomplete*), if each input activates only a few of them: different inputs then use different small sets of features.

**Definition 10.1.2 (Sparse Autoencoder)** A **sparse autoencoder** adds to the reconstruction loss a penalty that drives most code units to be inactive for each input. Common penalties are the $\ell_1$ norm $\lambda\sum_j \lvert c_j(\boldsymbol{v})\rvert$ of the code, which, as in the lasso, yields exact zeros, and, for sigmoid units, the KL sparsity penalty

$$
\Omega = \sum_{j=1}^k D_{\mathrm{KL}}(\rho \,\Vert\, \hat\rho_j) = \sum_{j=1}^k \Bigl(\rho\log\frac{\rho}{\hat\rho_j} + (1 - \rho)\log\frac{1 - \rho}{1 - \hat\rho_j}\Bigr),
$$
where $\hat\rho_j$ is the average activation of unit $j$ over the training set and the target $\rho$ is small (such as $0.05$). The $\ell_2$ penalty $\lambda\sum_j c_j^2$ shrinks the code but rarely makes it sparse.

$\Omega$ is the KL divergence between Bernoulli distributions with means $\rho$ and $\hat\rho_j$; it is zero when $\hat\rho_j = \rho$ and grows without bound as $\hat\rho_j \to 0$ or $1$. A sparse autoencoder with one hidden layer trained on $10 \times 10$ patches of natural images learns units that respond to edges at different positions and orientations: the input that maximally activates a unit (under a norm constraint on the input) looks like a localized oriented edge, much like the receptive fields of simple cells in V1 and the filters of the first layer of a **CNN** ([4.7.3](/4.7.3#sec-3.7.3)). This is the same result as **sparse coding** (Olshausen and Field 1996).

Sparse autoencoders have returned as a tool of interpretability. Applied to the activations of the **residual stream** of a **language model**, an overcomplete sparse autoencoder with millions of units decomposes each activation vector into a few active features, many of which correspond to recognizable concepts (a city, a programming language, a kind of bug); since 2024 they have been trained on frontier models, with variants such as top-$k$ sparse autoencoders that keep exactly the $k$ largest code units.

### 10.1.5. Denoising Autoencoders

**Definition 10.1.3 (Denoising Autoencoder)** A **denoising autoencoder** (Vincent et al. 2008) corrupts each input $\boldsymbol{v}$ into $\tilde{\boldsymbol{v}}$ by a random process, such as setting a random subset of entries to zero or adding Gaussian noise, and is trained to reconstruct the clean input from the corrupted one, minimizing $\mathbb{E}\,\ell\bigl(\boldsymbol{v}, f(c(\tilde{\boldsymbol{v}}))\bigr)$.

The identity map is now useless, because the input is not the target. To undo the corruption the network must learn how the entries of the data depend on one another, which yields more robust features. With small Gaussian corruption the optimal reconstruction moves $\tilde{\boldsymbol{v}}$ toward regions of higher data density, along the gradient of the log-density (Vincent 2011); this observation returns in §10.6.3 as the basis of diffusion models.

**Masked language modeling** ([4.7.7](/4.7.7#sec-7.3.2)) is a denoising autoencoder on text: BERT selects 15% of the tokens and corrupts them, replacing 80% of the selected tokens by `[MASK]` (12% of all tokens), 10% by a random token (1.5%) and leaving 10% unchanged (1.5%); the Transformer encoder must recover the original tokens from their context ("I like deep [MASK] very much" → "learning"). Masked autoencoders for images (He et al. 2022) remove 75% of the patches of an image and reconstruct them with a **vision Transformer**. Corrupt-and-reconstruct has become one of the two main forms of **self-supervised learning**, next to **contrastive learning**.

### 10.1.6. From Autoencoders to Generative Models

Could we generate new data by feeding a random code to a trained decoder? For an ordinary autoencoder the answer is no. The encoder places the codes of the training data on some unknown, irregular set in $\mathbb{R}^k$, and a code drawn at random, or even halfway between two valid codes, usually decodes to garbage. To sample we need to know the distribution of the codes.

**Definition 10.1.4 (Generative Model)** A **generative model** is a probability distribution $p_{\boldsymbol{\theta}}$ fitted to samples from the **data-generating distribution** $p_{\mathrm{data}}$, from which new samples can be drawn. It is *explicit* if its density can be evaluated, exactly or through a bound, and *implicit* if it is given only by a sampling procedure, such as $\boldsymbol{x} = G(\boldsymbol{z})$ with random $\boldsymbol{z}$.

Autoregressive **language models** ([4.7.7](/4.7.7#sec-7.4.1)) are explicit generative models with an exact likelihood. The rest of the chapter covers models of continuous data such as images: variational autoencoders (explicit, with a lower bound on the likelihood), generative adversarial networks (implicit) and diffusion models (explicit, with a bound, and sampled by an iterative process).

## 10.2. Variational Autoencoders

### 10.2.1. A Latent Variable Model

A variational autoencoder (VAE; Kingma and Welling 2014, Rezende, Mohamed and Wierstra 2014) is trained with an encoder and a decoder, like an autoencoder, but its foundation is a probabilistic graphical model. We want to draw a latent vector $\boldsymbol{z}$ from a simple distribution $p(\boldsymbol{z})$ and map it by a decoder network $f(\boldsymbol{z}; \boldsymbol{\theta})$ to something that, with high probability, looks like the training data. A latent vector for handwritten digits might encode which digit, the slant, the stroke width and other aspects of style, but we do not want to decide by hand what it encodes.

Formally the model is the marginal density

$$
p_{\boldsymbol{\theta}}(\boldsymbol{x}) = \int p(\boldsymbol{z})\,p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})\,\mathrm{d}\boldsymbol{z},
\tag{10.1}
$$
where the decoder supplies the parameters of $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})$, for example $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}) = \mathcal{N}\bigl(\boldsymbol{x}; f(\boldsymbol{z}; \boldsymbol{\theta}), \sigma^2 I\bigr)$, and $\boldsymbol{\theta}$ is fitted by maximum likelihood. Two questions arise.

1. How to choose $p(\boldsymbol{z})$? The VAE takes the standard normal $p(\boldsymbol{z}) = \mathcal{N}(\boldsymbol{0}, I)$. This is no restriction: any distribution on $\mathbb{R}^k$ is the image of a standard normal under a sufficiently complicated map, and the first layers of the decoder can learn that map, turning independent Gaussian coordinates into the latent factors the data need.
2. How to deal with the integral? The **Monte Carlo method** $p_{\boldsymbol{\theta}}(\boldsymbol{x}) \approx \frac1N\sum_{i=1}^N p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}_i)$ with $\boldsymbol{z}_i \sim p(\boldsymbol{z})$ is hopeless: for almost all $\boldsymbol{z}$ the decoded image has nothing to do with a given $\boldsymbol{x}$ and $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})$ is nearly zero, so an astronomical $N$ would be needed.

The key idea is to sample only the $\boldsymbol{z}$ that are likely to have produced $\boldsymbol{x}$. A second network, the encoder, outputs a distribution $q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x})$ over such codes, in the spirit of **importance sampling** ([3.5.9](/3.5.9)).

### 10.2.2. The Evidence Lower Bound

The true posterior $p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x}) = p(\boldsymbol{z})\,p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})/p_{\boldsymbol{\theta}}(\boldsymbol{x})$ is exactly the distribution of the codes likely to produce $\boldsymbol{x}$, but its denominator is the intractable integral (10.1). The encoder approximates it, and the quality of the approximation enters the following identity.

**Proposition 10.2.1** For every distribution $q(\boldsymbol{z} \mid \boldsymbol{x})$,

$$
\log p_{\boldsymbol{\theta}}(\boldsymbol{x}) = D_{\mathrm{KL}}\bigl(q(\boldsymbol{z} \mid \boldsymbol{x}) \,\Vert\, p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x})\bigr) + \underbrace{\mathbb{E}_{q(\boldsymbol{z} \mid \boldsymbol{x})}\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})\bigr] - D_{\mathrm{KL}}\bigl(q(\boldsymbol{z} \mid \boldsymbol{x}) \,\Vert\, p(\boldsymbol{z})\bigr)}_{\mathrm{ELBO}(\boldsymbol{\theta}, q; \boldsymbol{x})}.
$$
Since the first term is nonnegative, the ELBO is a lower bound on the log-likelihood (the evidence), with equality if and only if $q(\boldsymbol{z} \mid \boldsymbol{x}) = p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x})$.

**Proof** Write $\log p_{\boldsymbol{\theta}}(\boldsymbol{x}) = \log\frac{p(\boldsymbol{z})\,p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})}{p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x})}$, valid for every $\boldsymbol{z}$, multiply numerator and denominator by $q(\boldsymbol{z} \mid \boldsymbol{x})$ and take the expectation over $q$:

$$
\log p_{\boldsymbol{\theta}}(\boldsymbol{x}) = \mathbb{E}_q\Bigl[\log\frac{q(\boldsymbol{z} \mid \boldsymbol{x})}{p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x})}\Bigr] + \mathbb{E}_q\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})\bigr] - \mathbb{E}_q\Bigl[\log\frac{q(\boldsymbol{z} \mid \boldsymbol{x})}{p(\boldsymbol{z})}\Bigr].
$$
The first and last expectations are the two KL divergences, and the KL divergence is nonnegative with equality only for equal distributions ([3.5.6](/3.5.6#sec-6.1.3)). $\square$

This is the evidence lower bound of the EM algorithm, written with the decomposition $\log p(\boldsymbol{x}, \boldsymbol{z}) = \log p(\boldsymbol{z}) + \log p(\boldsymbol{x} \mid \boldsymbol{z})$. EM sets $q$ to the exact posterior in its E-step; the VAE cannot, so it maximizes the ELBO jointly over the decoder and a parameterized $q$. Maximizing over $q$ minimizes the gap $D_{\mathrm{KL}}(q \Vert p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x}))$, so the encoder becomes a good approximation of the posterior; maximizing over $\boldsymbol{\theta}$ raises the likelihood.

**Definition 10.2.1 (Variational Autoencoder)** A **variational autoencoder** is the latent variable model (10.1) with prior $p(\boldsymbol{z}) = \mathcal{N}(\boldsymbol{0}, I)$ and a decoder network giving $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})$, together with an encoder network (inference network) giving the variational posterior $q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}) = \mathcal{N}\bigl(\boldsymbol{\mu}_{\boldsymbol{\phi}}(\boldsymbol{x}), \operatorname{diag}(\boldsymbol{\sigma}_{\boldsymbol{\phi}}^2(\boldsymbol{x}))\bigr)$. Both are trained by maximizing $\sum_i \mathrm{ELBO}(\boldsymbol{\theta}, q_{\boldsymbol{\phi}}; \boldsymbol{x}^{(i)})$ over $\boldsymbol{\theta}$ and $\boldsymbol{\phi}$ by stochastic gradient ascent.

The two terms of the ELBO have the familiar meaning of an autoencoder loss. $\mathbb{E}_q[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})]$ is a (negative) reconstruction loss: encode $\boldsymbol{x}$, draw a code, decode and compare. $D_{\mathrm{KL}}(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}) \Vert p(\boldsymbol{z}))$ is a regularizer that keeps every encoding distribution close to the prior, so that the codes of the training data fill the region where the prior puts its mass and random draws from the prior decode to plausible data. One network computes the posterior approximation for every $\boldsymbol{x}$ at once (*amortized* inference), instead of a separate optimization per data point as in classical variational inference.

### 10.2.3. The Reparameterization Trick

The reconstruction term is an expectation over a distribution that depends on $\boldsymbol{\phi}$, and sampling is not differentiable. The VAE moves the randomness into a fixed input.

**Proposition 10.2.2 (Reparameterization)** If $\boldsymbol{z} = \boldsymbol{\mu}_{\boldsymbol{\phi}}(\boldsymbol{x}) + \boldsymbol{\sigma}_{\boldsymbol{\phi}}(\boldsymbol{x}) \odot \boldsymbol{\varepsilon}$ with $\boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I)$, then $\boldsymbol{z} \sim q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x})$, and for differentiable $g$

$$
\nabla_{\boldsymbol{\phi}}\,\mathbb{E}_{q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x})}\bigl[g(\boldsymbol{z})\bigr] = \mathbb{E}_{\boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I)}\Bigl[\nabla_{\boldsymbol{\phi}}\, g\bigl(\boldsymbol{\mu}_{\boldsymbol{\phi}}(\boldsymbol{x}) + \boldsymbol{\sigma}_{\boldsymbol{\phi}}(\boldsymbol{x}) \odot \boldsymbol{\varepsilon}\bigr)\Bigr].
$$

**Proof** An affine image of a standard normal vector is normal with mean $\boldsymbol{\mu}$ and covariance $\operatorname{diag}(\boldsymbol{\sigma}^2)$. The distribution of $\boldsymbol{\varepsilon}$ does not depend on $\boldsymbol{\phi}$, so the gradient may be taken inside the expectation (under the usual integrability conditions). $\square$

One sample of $\boldsymbol{\varepsilon}$ per data point gives an unbiased estimate of the gradient, and backpropagation flows through $\boldsymbol{\mu}$ and $\boldsymbol{\sigma}$ into the encoder. The alternative, the score-function (**REINFORCE**) estimator $\mathbb{E}_q[g(\boldsymbol{z})\nabla_{\boldsymbol{\phi}}\log q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x})]$, also works for discrete $\boldsymbol{z}$ but has a much larger variance. The KL term needs no sampling at all.

**Proposition 10.2.3** For $q = \mathcal{N}(\boldsymbol{\mu}, \operatorname{diag}(\boldsymbol{\sigma}^2))$ on $\mathbb{R}^k$,

$$
D_{\mathrm{KL}}\bigl(q \,\Vert\, \mathcal{N}(\boldsymbol{0}, I)\bigr) = \frac12\sum_{j=1}^k\bigl(\mu_j^2 + \sigma_j^2 - \log\sigma_j^2 - 1\bigr).
$$

**Proof** Both distributions factorize over coordinates, so the divergence is a sum over $j$. In one dimension, $\log\frac{q(z)}{p(z)} = -\log\sigma_j - \frac{(z - \mu_j)^2}{2\sigma_j^2} + \frac{z^2}{2}$; its expectation under $q$ is $-\log\sigma_j - \frac12 + \frac12(\sigma_j^2 + \mu_j^2)$. $\square$

```mermaid
flowchart LR
    X["input x"] --> E["encoder q_φ(z | x)"]
    E --> M["mean μ"]
    E --> S["std σ"]
    N["noise ε ~ N(0, I)"] --> Z["z = μ + σ ⊙ ε"]
    M --> Z
    S --> Z
    Z --> D["decoder p_θ(x | z)"]
    D --> R["reconstruction loss"]
    M --> K["KL loss to N(0, I)"]
    S --> K
```

Putting the pieces together, the training loss is the negative ELBO, a reconstruction loss plus the KL term. In PyTorch, for binarized $28 \times 28$ images with a Bernoulli decoder:

```python
import torch
import torch.nn as nn
import torch.nn.functional as F


class VAE(nn.Module):
    def __init__(self, d_in=784, d_hidden=400, d_latent=20):
        super().__init__()
        self.enc = nn.Sequential(nn.Linear(d_in, d_hidden), nn.ReLU())
        self.mu = nn.Linear(d_hidden, d_latent)
        self.logvar = nn.Linear(d_hidden, d_latent)  # predict log sigma^2 for stability
        self.dec = nn.Sequential(nn.Linear(d_latent, d_hidden), nn.ReLU(),
                                 nn.Linear(d_hidden, d_in))  # Bernoulli logits

    def forward(self, x):
        h = self.enc(x)
        mu, logvar = self.mu(h), self.logvar(h)
        eps = torch.randn_like(mu)
        z = mu + torch.exp(0.5 * logvar) * eps  # reparameterization
        return self.dec(z), mu, logvar


def negative_elbo(x, logits, mu, logvar):
    rec = F.binary_cross_entropy_with_logits(logits, x, reduction="sum")
    kl = 0.5 * torch.sum(mu.pow(2) + logvar.exp() - logvar - 1)
    return (rec + kl) / x.shape[0]  # average over the batch


# generation: decode draws from the prior
# x_new = torch.sigmoid(model.dec(torch.randn(64, 20)))
```

### 10.2.4. Generation, Latent Spaces and Limitations

To generate, draw $\boldsymbol{z} \sim \mathcal{N}(\boldsymbol{0}, I)$ and decode; the encoder is needed only for training. Because the KL term packs the codes of the training data into one smooth blob, the latent space of a VAE is regular: walking along a straight line between the codes of two inputs decodes to a gradual morph, and neighboring codes decode to similar outputs. This smoothness makes VAEs useful for representation learning and for latent spaces that other models operate in.

VAEs have three well-known weaknesses.

- *Blurry samples.* A Gaussian decoder with fixed variance makes the reconstruction loss a pixelwise squared error. When a code is compatible with several sharp images (slightly shifted edges, different textures), the error is minimized by their average, which is blurred. A pixelwise loss does not measure whether an image looks real, which motivates the adversarial loss of §10.3.
- *Posterior collapse*. With a powerful decoder, such as an autoregressive one, the model can explain the data without the latent variable: the encoder output equals the prior, the KL term is zero and $\boldsymbol{z}$ carries no information. Remedies include annealing the weight of the KL term from 0 to 1 and allowing a minimum amount of KL per latent dimension ("free bits").
- *A loose bound.* The ELBO is below the log-likelihood by the posterior approximation error, which a diagonal Gaussian $q$ cannot remove.

Weighting the KL term by $\beta > 1$, the **β-VAE**, trades reconstruction for more independent latent coordinates and is studied as a route to *disentangled representations*, in which each latent coordinate controls a single factor of variation. The VQ-VAE (van den Oord et al. 2017) replaces the continuous Gaussian code by a grid of discrete codes, each the nearest entry of a learned codebook, and is trained with a straight-through gradient; with a perceptual and an adversarial loss added (VQGAN, Esser et al. 2021) it became the standard image tokenizer for autoregressive image generation, and its continuous relatives provide the latent spaces of latent diffusion models (§10.6.5).

### 10.2.5. Class-Conditioned and Conditional VAEs

A VAE samples the whole data distribution. To control what is generated, a condition is added to the model.

A *class-conditioned VAE* (the M2 model of Kingma et al. 2014) has two latent variables: a categorical label $y \sim \mathrm{Cat}(\boldsymbol{\pi})$, $\mathbb{P}(y = i) = \pi_i$, which controls the content (which of 10 digits), and a continuous $\boldsymbol{z} \sim \mathcal{N}(\boldsymbol{0}, I)$ for everything else (the style). The decoder is $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, y)$, and there are two encoders, $q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y)$ and a classifier $q_{\boldsymbol{\psi}}(y \mid \boldsymbol{x})$. With a label the loss is

$$
-\mathbb{E}_{q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y)}\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, y)\bigr] + D_{\mathrm{KL}}\bigl(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y) \,\Vert\, p(\boldsymbol{z})\bigr) - \alpha\log q_{\boldsymbol{\psi}}(y \mid \boldsymbol{x}),
$$
the negative ELBO plus a classification loss; without a label, $y$ is a latent variable too, and the negative ELBO becomes

$$
-\mathbb{E}_{q_{\boldsymbol{\psi}}(y \mid \boldsymbol{x})}\Bigl[\mathbb{E}_{q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y)}\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, y)\bigr] - D_{\mathrm{KL}}\bigl(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y) \,\Vert\, p(\boldsymbol{z})\bigr)\Bigr] + D_{\mathrm{KL}}\bigl(q_{\boldsymbol{\psi}}(y \mid \boldsymbol{x}) \,\Vert\, p(y)\bigr).
$$
Training on a few labeled and many unlabeled examples gives a semi-supervised classifier. Since content and style are separated, the model can perform style transfer: encode an image of one digit to get its $\boldsymbol{z}$, then decode with every label $y$ to draw all ten digits in the same handwriting.

**Definition 10.2.2 (Conditional Variational Autoencoder)** A **conditional variational autoencoder** (CVAE; Sohn, Lee and Yan 2015) models $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid C)$ for an observed condition $C$ with three networks: a *prior network* $p_{\boldsymbol{\psi}}(\boldsymbol{z} \mid C) = \mathcal{N}(\boldsymbol{\mu}', \operatorname{diag}(\boldsymbol{\sigma}'^2))$, a *recognition network* $q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, C) = \mathcal{N}(\boldsymbol{\mu}, \operatorname{diag}(\boldsymbol{\sigma}^2))$ and a decoder $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, C)$, trained by maximizing the conditional ELBO

$$
\mathbb{E}_{q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, C)}\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, C)\bigr] - D_{\mathrm{KL}}\bigl(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, C) \,\Vert\, p_{\boldsymbol{\psi}}(\boldsymbol{z} \mid C)\bigr) \le \log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid C).
$$
At inference, $\boldsymbol{z}$ is drawn from the prior network and decoded together with $C$.

The KL divergence between the two diagonal Gaussians has a closed form generalizing Proposition 10.2.3. The condition may be anything that can be encoded: visual attributes (age, expression, hair color) for face images (Attribute2Image, Yan et al. 2016), or a dialogue context and a desired sentence function (question, imperative, statement) for generating responses in conversation (Ke et al. 2018). Because the prior depends on $C$, different draws of $\boldsymbol{z}$ give diverse outputs for the same condition, which a deterministic conditional network cannot do.

## 10.3. Generative Adversarial Networks

### 10.3.1. A Learned Loss

A VAE decoder is trained to make its output close to a target pixel by pixel, which does not try to make the output look real: an image that differs from its target by one misplaced pixel is penalized as much as a blurred one, although one is realistic and the other is not. What is needed is a loss that measures realism. Generative adversarial networks (GANs; Goodfellow et al. 2014) learn this loss: a second network, the discriminator, is trained to tell real from generated images, and the generator is trained to fool it.

### 10.3.2. Generator and Discriminator

**Definition 10.3.1 (Generative Adversarial Network)** A **generative adversarial network** consists of a *generator* $G\colon \mathbb{R}^k \to \mathbb{R}^n$, which maps noise $\boldsymbol{z} \sim p(\boldsymbol{z})$ (usually $\mathcal{N}(\boldsymbol{0}, I)$) to a sample $\tilde{\boldsymbol{x}} = G(\boldsymbol{z})$ whose distribution we denote $p_g$, and a *discriminator* $D\colon \mathbb{R}^n \to (0, 1)$, whose output $D(\boldsymbol{x})$ is the estimated probability that $\boldsymbol{x}$ is real. Both are trained on the value function

$$
V(G, D) = \mathbb{E}_{\boldsymbol{x} \sim p_{\mathrm{data}}}\bigl[\log D(\boldsymbol{x})\bigr] + \mathbb{E}_{\boldsymbol{z} \sim p(\boldsymbol{z})}\Bigl[\log\bigl(1 - D(G(\boldsymbol{z}))\bigr)\Bigr]
\tag{10.2}
$$
as the two-player zero-sum game $\min_G \max_D V(G, D)$.

The discriminator solves a binary classification problem with real data labeled 1 and generated data labeled 0: maximizing $V$ over $D$ is minimizing its binary cross-entropy loss $\mathcal{L}_D = -V$. The training data of this classifier come from the dataset (positives) and from the current generator (negatives). The generator minimizes $V$, of which only the second term depends on $G$: it is rewarded when the discriminator assigns its samples a high probability of being real. The generator never sees the data directly; all information about $p_{\mathrm{data}}$ reaches it through the gradients of $D$. The two improve in turn: a better discriminator forces a better generator, which forces a better discriminator.

**Algorithm 10.3.1 (GAN training)** Initialize the discriminator parameters $\boldsymbol{\phi}$ and the generator parameters $\boldsymbol{\theta}$. In each training iteration:

1. repeat $k$ times (often $k = 1$): sample $m$ examples $\boldsymbol{x}^{(1)}, \dots, \boldsymbol{x}^{(m)}$ from the data and $m$ noise vectors $\boldsymbol{z}^{(1)}, \dots, \boldsymbol{z}^{(m)}$ from the prior, set $\tilde{\boldsymbol{x}}^{(i)} = G_{\boldsymbol{\theta}}(\boldsymbol{z}^{(i)})$, and ascend
   $$
   \tilde V = \frac1m\sum_{i=1}^m \log D_{\boldsymbol{\phi}}\bigl(\boldsymbol{x}^{(i)}\bigr) + \frac1m\sum_{i=1}^m \log\bigl(1 - D_{\boldsymbol{\phi}}(\tilde{\boldsymbol{x}}^{(i)})\bigr), \qquad \boldsymbol{\phi} \leftarrow \boldsymbol{\phi} + \eta\nabla_{\boldsymbol{\phi}}\tilde V;
   $$
2. once: sample $m$ new noise vectors and descend
   $$
   \tilde V_G = \frac1m\sum_{i=1}^m \log\Bigl(1 - D_{\boldsymbol{\phi}}\bigl(G_{\boldsymbol{\theta}}(\boldsymbol{z}^{(i)})\bigr)\Bigr), \qquad \boldsymbol{\theta} \leftarrow \boldsymbol{\theta} - \eta\nabla_{\boldsymbol{\theta}}\tilde V_G.
   $$

In practice plain gradient steps are replaced by **Adam**, and step 2 uses the non-saturating loss of §10.4.2.

### 10.3.3. The Minimax Game and Its Equilibrium

Does the game have a solution, and what is the generator at the solution? A pair $(G^*, D^*)$ at which neither player can gain by changing its strategy while the other keeps its own is a **Nash equilibrium**; in a zero-sum game it is a saddle point of $V$. Following Goodfellow et al., we analyze the game in the space of distributions, as if $G$ could produce any $p_g$ and $D$ could be any function.

**Proposition 10.3.1 (Optimal discriminator)** For a fixed generator, $V(G, D)$ is maximized by

$$
D^*_G(\boldsymbol{x}) = \frac{p_{\mathrm{data}}(\boldsymbol{x})}{p_{\mathrm{data}}(\boldsymbol{x}) + p_g(\boldsymbol{x})}.
$$

**Proof** Writing both expectations as integrals over $\boldsymbol{x}$ (the second one after the change of variables $\boldsymbol{x} = G(\boldsymbol{z})$),

$$
V(G, D) = \int \Bigl(p_{\mathrm{data}}(\boldsymbol{x})\log D(\boldsymbol{x}) + p_g(\boldsymbol{x})\log\bigl(1 - D(\boldsymbol{x})\bigr)\Bigr)\,\mathrm{d}\boldsymbol{x},
$$
and we may maximize the integrand at each $\boldsymbol{x}$ separately. For $a, b > 0$ the function $h(D) = a\log D + b\log(1 - D)$ on $(0, 1)$ has $h'(D) = a/D - b/(1 - D)$, which vanishes only at $D = a/(a + b)$, and $h$ is concave, so this is the maximum. Outside the union of the supports the value of $D$ does not matter. $\square$

The optimal discriminator is the posterior probability that $\boldsymbol{x}$ is real when real and fake samples are equally frequent. It is close to 1 where the data dominate, close to 0 where the generator puts too much mass, and equal to $\frac12$ where the two densities agree (the left panel of the figure below).

**Definition 10.3.2 (Jensen–Shannon Divergence)** The **Jensen–Shannon divergence** of distributions $p$ and $q$ is

$$
\operatorname{JS}(p \,\Vert\, q) = \frac12 D_{\mathrm{KL}}\Bigl(p \,\Big\Vert\, \frac{p + q}{2}\Bigr) + \frac12 D_{\mathrm{KL}}\Bigl(q \,\Big\Vert\, \frac{p + q}{2}\Bigr).
$$
It is symmetric, satisfies $0 \le \operatorname{JS}(p \Vert q) \le \log 2$, vanishes exactly when $p = q$, and its square root is a metric.

Unlike the KL divergence it is finite for all pairs of distributions: each of $p$ and $q$ is compared with their mixture, which contains it. The maximum $\log 2$ is reached when the supports are disjoint.

**Theorem 10.3.1 (Global optimum of the GAN game)** With the optimal discriminator,

$$
C(G) = \max_D V(G, D) = -\log 4 + 2\operatorname{JS}(p_{\mathrm{data}} \,\Vert\, p_g).
$$
Hence the global minimum of $C(G)$ is $-\log 4$, attained if and only if $p_g = p_{\mathrm{data}}$, where $D^* \equiv \frac12$.

**Proof** Substituting $D^*_G$ into $V$,

$$
C(G) = \mathbb{E}_{p_{\mathrm{data}}}\Bigl[\log\frac{p_{\mathrm{data}}}{p_{\mathrm{data}} + p_g}\Bigr] + \mathbb{E}_{p_g}\Bigl[\log\frac{p_g}{p_{\mathrm{data}} + p_g}\Bigr].
$$
Writing $p_{\mathrm{data}} + p_g = 2 \cdot \frac{p_{\mathrm{data}} + p_g}{2}$ in both denominators extracts $-\log 2$ from each term and leaves $D_{\mathrm{KL}}(p_{\mathrm{data}} \Vert \frac{p_{\mathrm{data}} + p_g}{2}) + D_{\mathrm{KL}}(p_g \Vert \frac{p_{\mathrm{data}} + p_g}{2}) = 2\operatorname{JS}(p_{\mathrm{data}} \Vert p_g)$. The divergence is nonnegative and zero only for $p_g = p_{\mathrm{data}}$. $\square$

So a Nash equilibrium of the idealized game exists, and at it the generator reproduces the data distribution and the discriminator can do no better than guessing. Goodfellow et al. showed further that if $D$ is allowed to reach its optimum after each sufficiently small update of $p_g$, the generator descends the convex functional $C$, and $p_g$ converges to $p_{\mathrm{data}}$: under these assumptions GAN training minimizes the Jensen–Shannon divergence. The assumptions are far from practice. $G$ and $D$ are networks with finitely many parameters, $V$ is not convex–concave in those parameters, and the discriminator is updated by a few gradient steps rather than to optimality; the training problems of §10.4 all stem from this gap.

![The optimal discriminator (left) is near 1 where the data density exceeds the generator's, near 0 where the generator puts too much mass and 1/2 where they agree. Right: for two narrow normal densities shifted by theta, the Jensen-Shannon divergence is flat at log 2 as soon as they barely overlap, so it gives no gradient in theta, while the Wasserstein-1 distance grows linearly](./plots/gan-divergences.py)

### 10.3.4. Deep Convolutional GANs

The first GANs used fully connected networks on small images. Deep convolutional GANs (DCGAN; Radford, Metz and Chintala 2016) made GANs work for natural images by using convolutional networks on both sides. The discriminator is an ordinary **CNN** classifier ending in a sigmoid. The generator reverses this structure: a 100-dimensional $\boldsymbol{z}$ is projected and reshaped to a $4 \times 4 \times 1024$ tensor, and four layers of transposed convolutions with stride 2 double the spatial size and halve the channels until a $64 \times 64 \times 3$ image is produced. The map from $\boldsymbol{z}$ to the image is deterministic; all randomness is in $\boldsymbol{z}$.

A transposed convolution ([4.7.3](/4.7.3#sec-3.3.4)) upsamples while keeping the locality and weight sharing of convolution. It is the linear map whose matrix is the transpose of that of a strided convolution, and it can be computed by inserting $s - 1$ zeros between the input entries, padding, and convolving with stride 1. Along one dimension an input of size $n$, kernel size $k$, stride $s$ and padding $p$ give output size

$$
n_{\mathrm{out}} = (n - 1)s - 2p + k,
$$
for example $3 \to 5$ for $k = 3$, $s = 2$, $p = 1$, the inverse of the size map of the corresponding strided convolution. When $k$ is not divisible by $s$ the kernels overlap unevenly and can leave checkerboard artifacts, which is why many later generators upsample by nearest-neighbor resizing followed by an ordinary convolution.

Radford et al. gave architecture guidelines that made training stable:

| component | guideline |
|---|---|
| down- and upsampling | strided convolutions in the discriminator and fractionally strided (transposed) convolutions in the generator, no pooling |
| normalization | **batch normalization** in both networks (except the generator output and the discriminator input) |
| fully connected layers | removed, except for the projection of $\boldsymbol{z}$ and the final classification |
| activations | **ReLU** in the generator, $\tanh$ at its output; LeakyReLU in the discriminator |

DCGAN samples were much sharper than those of VAEs of the time. The latent space is also smooth: decoding $\boldsymbol{z} = (1 - \lambda)\boldsymbol{z}_1 + \lambda\boldsymbol{z}_2$ for $\lambda$ from 0 to 1 gives a gradual transition between two generated images (a room gaining a window, a face turning), and averaged latent vectors support arithmetic in the manner of **word vectors**: "smiling woman" $-$ "neutral woman" $+$ "neutral man" decodes to a smiling man. Such directions in latent space are the basis of image editing with GANs.

## 10.4. Training Difficulties and Remedies

### 10.4.1. Unstable Training and Mode Collapse

GAN training is notoriously fragile. The loss may oscillate without settling, or the generator may suddenly degrade and never recover after many steps of apparent progress. The reason is that gradient descent on a two-player game is not minimization: each player's update changes the other's objective, and the simultaneous gradient field can rotate around an equilibrium instead of pointing toward it.

**Example 10.4.1 (Bilinear game)** For $\min_x\max_y V(x, y) = xy$ the unique equilibrium is $(0, 0)$. Simultaneous gradient steps $x \leftarrow x - \eta y$, $y \leftarrow y + \eta x$ multiply the distance to the origin by $\sqrt{1 + \eta^2} > 1$ at every step, so the iterates spiral outward for every learning rate. Alternating steps, in which $y$ responds to the new $x$, stay on a closed orbit but never converge (right panel of the figure in §10.4.2).

The second failure is *mode collapse*: the generator produces only a few kinds of samples, or a single one, ignoring most modes of the data. On a mixture of eight Gaussians arranged on a circle, an ideal generator would cover all eight; in practice it often produces samples near one mode, the discriminator learns to reject that mode, and the generator jumps to another, cycling through the modes without ever covering them together. The generator's objective rewards samples that look real, not samples that are diverse, and nothing in a single sample tells the discriminator that the generator is missing modes.

Many remedies are heuristics: minibatch discrimination, which lets the discriminator compare samples within a batch; unrolled GANs (Metz et al. 2017), which update the generator against several look-ahead steps of the discriminator; different learning rates for the two networks (the two time-scale update rule); and averaging the generator's weights by an **exponential moving average**. The DCGAN guidelines above are tricks of the same kind. They do not scale reliably to deeper networks and larger images, and some are hard to explain, so it is worth locating the underlying problems in the gradients.

### 10.4.2. Vanishing Gradients and the Non-saturating Loss

Write the discriminator as $D(\boldsymbol{x}) = \operatorname{sigmoid}(v(\boldsymbol{x}))$ with logit $v$. Early in training the generator is poor, the discriminator rejects its samples with confidence, $D(G(\boldsymbol{z})) \to 0$ and $v \to -\infty$. The generator loss $\log(1 - D) = \log(1 - \operatorname{sigmoid}(v))$ has

$$
\frac{\mathrm{d}}{\mathrm{d}v}\log\bigl(1 - \operatorname{sigmoid}(v)\bigr) = -\operatorname{sigmoid}(v) \to 0 \qquad (v \to -\infty),
$$
so by the chain rule $\frac{\partial\mathcal{L}_G}{\partial\boldsymbol{x}} = \frac{\partial\mathcal{L}_G}{\partial v}\frac{\partial v}{\partial\boldsymbol{x}}$ the gradient reaching the generator vanishes. The better the discriminator, the less the generator learns: the loss *saturates*. Goodfellow et al. already proposed to let the generator maximize $\log D(G(\boldsymbol{z}))$ instead.

**Definition 10.4.1 (Non-saturating Generator Loss)** The non-saturating generator loss ("log-$D$ trick") is

$$
\mathcal{L}_G = \mathbb{E}_{\boldsymbol{z} \sim p(\boldsymbol{z})}\bigl[-\log D(G(\boldsymbol{z}))\bigr] = \mathbb{E}_{\boldsymbol{z}}\bigl[-\log\operatorname{sigmoid}(v(G(\boldsymbol{z})))\bigr],
$$
whose derivative with respect to the logit, $-(1 - \operatorname{sigmoid}(v))$, tends to $-1$ as $v \to -\infty$.

Now a confidently rejected sample receives the largest gradient. The fixed point is the same, since both losses push $D(G(\boldsymbol{z}))$ up, and the change makes training much faster at the start; it is the default in practice. The price is that the generator no longer minimizes the Jensen–Shannon divergence. With the optimal discriminator, the expected gradient of the non-saturating loss is the gradient of $D_{\mathrm{KL}}(p_g \Vert p_{\mathrm{data}}) - 2\operatorname{JS}(p_{\mathrm{data}} \Vert p_g)$ (Arjovsky and Bottou 2017). The reverse KL term penalizes generating implausible samples heavily but missing modes of the data only lightly, which is one source of mode collapse.

![Left: the saturating generator loss log(1 - D) is flat where the discriminator confidently rejects a generated sample, while the non-saturating loss -log D is steep there. Middle: the magnitudes of their derivatives with respect to the logit, D and 1 - D. Right: gradient play on the bilinear game V(x, y) = xy from (1, 0): simultaneous updates spiral away from the equilibrium, alternating updates circle it](./plots/gan-dynamics.py)

### 10.4.3. Lipschitz Constraints and Wasserstein GANs

The non-saturating loss treats the symptom. The deeper problem is that real data, such as natural images, concentrate near low-dimensional manifolds in pixel space, and so do the samples of a generator with a low-dimensional input. Two such sets generically do not overlap, a perfect discriminator exists, and the Jensen–Shannon divergence equals $\log 2$ regardless of how close the generator is: it provides no gradient that points toward the data. An overfitted discriminator also becomes spiky, nearly constant except for steep transitions around individual samples or outliers, and its gradients point in uninformative directions. What is needed is a smooth critic whose gradients vary gradually between the generated and the real samples, and a distance between distributions that decreases continuously as they approach each other.

A smooth function is one whose slope is bounded. A function $f$ satisfies a **Lipschitz condition** with constant $k$ (is $k$-Lipschitz) if $\lvert f(\boldsymbol{x}_1) - f(\boldsymbol{x}_2)\rvert \le k\lVert\boldsymbol{x}_1 - \boldsymbol{x}_2\rVert$ for all $\boldsymbol{x}_1, \boldsymbol{x}_2$; for differentiable $f$ this holds if and only if $\lVert\nabla f(\boldsymbol{x})\rVert \le k$ everywhere. Smaller $k$ means a smoother function.

**Definition 10.4.2 (Wasserstein Distance)** The **Wasserstein distance** (Wasserstein-1 or earth mover's distance) between distributions $p$ and $q$ with finite first moments is

$$
W_1(p, q) = \inf_{\gamma \in \Pi(p, q)} \mathbb{E}_{(\boldsymbol{x}, \boldsymbol{y}) \sim \gamma}\lVert\boldsymbol{x} - \boldsymbol{y}\rVert,
$$
where $\Pi(p, q)$ is the set of joint distributions (couplings) with marginals $p$ and $q$: the least average distance over which mass must be moved to transform $p$ into $q$, the cost of **optimal transport** with cost $\lVert\boldsymbol{x} - \boldsymbol{y}\rVert$.

**Example 10.4.2** For point masses $p = \delta_0$ and $q = \delta_\theta$ on $\mathbb{R}$, $W_1(p, q) = \lvert\theta\rvert$, while $\operatorname{JS}(p \Vert q) = \log 2$ and $D_{\mathrm{KL}}(p \Vert q) = \infty$ for every $\theta \ne 0$. Only the Wasserstein distance tells a generator at $\theta$ which way to move; the right panel of the figure in §10.3.3 shows the same for narrow Gaussians.

**Theorem 10.4.1 (Kantorovich–Rubinstein duality)** $W_1(p, q) = \sup_{\lVert f\rVert_{\mathrm{L}} \le 1} \bigl(\mathbb{E}_{\boldsymbol{x} \sim p}[f(\boldsymbol{x})] - \mathbb{E}_{\boldsymbol{x} \sim q}[f(\boldsymbol{x})]\bigr)$, the supremum over all 1-Lipschitz functions $f$.

The proof belongs to optimal transport theory and is omitted. The dual form turns the distance into a game that a network can play.

**Definition 10.4.3 (Wasserstein GAN)** A **Wasserstein GAN** (WGAN; Arjovsky, Chintala and Bottou 2017) replaces the discriminator by a *critic* $f_{\boldsymbol{\phi}}\colon \mathbb{R}^n \to \mathbb{R}$, without a sigmoid, constrained to be (approximately) 1-Lipschitz, and solves

$$
\min_G \max_{\lVert f\rVert_{\mathrm{L}} \le 1} \mathbb{E}_{\boldsymbol{x} \sim p_{\mathrm{data}}}\bigl[f(\boldsymbol{x})\bigr] - \mathbb{E}_{\boldsymbol{z} \sim p(\boldsymbol{z})}\bigl[f(G(\boldsymbol{z}))\bigr],
$$
so that the generator minimizes an estimate of $W_1(p_{\mathrm{data}}, p_g)$.

The critic's value is a meaningful training curve: it decreases as sample quality improves, unlike the GAN losses, and the critic can be trained to near-optimality without killing the generator's gradients. The original WGAN enforced the constraint crudely, by clipping every weight to $[-0.01, 0.01]$ after each update, which limits the critic's capacity and makes training sensitive to the clipping range. Better ways of controlling the slope followed.

- *Gradient penalty.* Checking $\lVert\nabla f\rVert \le 1$ for all $\boldsymbol{x}$ is impossible, so it is checked where it matters. WGAN-GP (Gulrajani et al. 2017) adds to the critic loss
  $$
  \lambda\,\mathbb{E}_{\hat{\boldsymbol{x}}}\Bigl[\bigl(\lVert\nabla_{\hat{\boldsymbol{x}}} f(\hat{\boldsymbol{x}})\rVert - 1\bigr)^2\Bigr], \qquad \hat{\boldsymbol{x}} = u\boldsymbol{x} + (1 - u)\tilde{\boldsymbol{x}}, \quad u \sim \mathrm{U}(0, 1),
  $$
  with $\lambda = 10$, at random points on straight lines between real samples $\boldsymbol{x}$ and generated samples $\tilde{\boldsymbol{x}}$: the optimal critic has gradient norm 1 along the lines that the optimal transport plan moves mass on, and, in the authors' words, enforcing the constraint only along such lines "seems sufficient and experimentally results in good performance". The penalty is per sample, so the critic must not use batch normalization (layer normalization is used instead). Variants penalize only the excess $\max(0, \lVert\nabla f\rVert - 1)^2$, or the maximum of the gradient norm over the sampled points (Lipschitz GAN, Zhou et al. 2019), and they can be added to the logit $v$ of an ordinary sigmoid discriminator as well.
- *Spectral normalization* (Miyato et al. 2018) divides each weight matrix by an estimate of its largest singular value (one step of power iteration per update), which bounds the Lipschitz constant of every layer, and hence of the network with 1-Lipschitz activations, by 1. It is cheap and became a standard ingredient of GAN discriminators.
- *The $R_1$ penalty* (Mescheder et al. 2018), $\frac{\gamma}{2}\mathbb{E}_{\boldsymbol{x} \sim p_{\mathrm{data}}}\lVert\nabla_{\boldsymbol{x}} v(\boldsymbol{x})\rVert^2$ on real data only, makes the discriminator flat on the data manifold; with it, training converges locally on simple examples where unregularized GANs oscillate. StyleGAN uses it.

With these regularizers, and with progressive growing and style-based generators (ProGAN, StyleGAN; Karras et al. 2018–2021), GANs generated photorealistic faces at $1024 \times 1024$ resolution by 2019.

Comparing generative models requires a measure of sample quality. The standard one is the *Fréchet inception distance* (FID; Heusel et al. 2017): embed real and generated images with a pre-trained Inception-v3 network, fit a Gaussian to each set of 2048-dimensional features, and compute the squared Wasserstein-2 distance between the Gaussians,

$$
\operatorname{FID} = \lVert\boldsymbol{\mu}_r - \boldsymbol{\mu}_g\rVert^2 + \operatorname{tr}\bigl(\Sigma_r + \Sigma_g - 2(\Sigma_r\Sigma_g)^{1/2}\bigr).
$$
Lower is better; FID decreases both when samples become more realistic and when they become more diverse. It is biased for small sample sizes and depends on the features of one ImageNet classifier, so recent work also reports distances computed with self-supervised features, separate precision (quality) and recall (coverage) scores, and human preference studies.

## 10.5. Conditional Generation

### 10.5.1. Conditional GANs

A GAN, like a VAE, samples the whole data distribution. A conditional GAN (Mirza and Osindero 2014) learns $p(\boldsymbol{x} \mid \boldsymbol{c})$ from training pairs $(\boldsymbol{c}, \boldsymbol{x})$, where $\boldsymbol{c}$ may be a class label, a text or an image.

**Definition 10.5.1 (Conditional GAN)** In a **conditional GAN** both networks receive the condition: the generator produces $\tilde{\boldsymbol{x}} = G(\boldsymbol{z}, \boldsymbol{c})$, and the discriminator scores pairs, $D(\boldsymbol{c}, \boldsymbol{x})$, judging whether $\boldsymbol{x}$ is a real sample *and* matches $\boldsymbol{c}$. Real pairs $(\boldsymbol{c}, \boldsymbol{x})$ are positive examples; generated pairs $(\boldsymbol{c}, \tilde{\boldsymbol{x}})$ are negative, and so are mismatched real pairs $(\boldsymbol{c}', \boldsymbol{x})$, where $\boldsymbol{c}'$ is a condition that does not belong to $\boldsymbol{x}$.

Without the mismatched negatives the discriminator could judge realism alone, and the generator could ignore $\boldsymbol{c}$ and still win. In class-conditional models the condition enters the generator through class-dependent normalization parameters and the discriminator through a projection, an inner product between a class embedding and the image features. BigGAN (Brock, Donahue and Simonyan 2019) scaled this design to ImageNet at $512 \times 512$ with large batches and spectral normalization, and introduced the *truncation trick*: drawing $\boldsymbol{z}$ from a truncated normal at sampling time raises fidelity at the cost of variety.

### 10.5.2. Text-to-Image GANs

With $\boldsymbol{c}$ an embedding of a sentence, a conditional GAN generates images from text. Reed et al. (2016) trained the first such model with a matching-aware discriminator, using real images with wrong descriptions as an extra kind of negatives, and generated $64 \times 64$ images of birds and flowers from descriptions such as "this small bird has a pink breast and crown". StackGAN (Zhang et al. 2017; StackGAN++ 2019) generated in stages, a rough $64 \times 64$ image of shape and color from the text and noise, then a $256 \times 256$ image refined from it and the text again. GigaGAN (Kang et al. 2023) scaled text-to-image GANs to a billion parameters, but by then the field had moved to diffusion models (§10.6), which handle open-ended text prompts far better.

### 10.5.3. Image-to-Image Translation

When the condition is itself an image, a conditional GAN translates between image domains: edges to photographs, day to night, segmentation maps to street scenes. With paired training data, pix2pix (Isola et al. 2017) adds to the conditional GAN loss an $\ell_1$ distance to the target image, uses an encoder–decoder generator with skip connections between mirrored layers (a *U-Net*) and a discriminator that classifies each local patch as real or fake. Often no paired data exist: there are photographs of horses and of zebras, but not of the same horse in both forms.

**Definition 10.5.2 (CycleGAN)** **CycleGAN** (Zhu et al. 2017) translates between domains $X$ and $Y$ from unpaired samples with two generators $G\colon X \to Y$ and $F\colon Y \to X$ and two discriminators, $D_Y$ classifying whether an image belongs to $Y$ and $D_X$ whether it belongs to $X$. It optimizes the two adversarial objectives

$$
V(G, F, D_X, D_Y) = \mathbb{E}_{\boldsymbol{y} \sim p_Y}\bigl[\log D_Y(\boldsymbol{y})\bigr] + \mathbb{E}_{\boldsymbol{x} \sim p_X}\bigl[\log(1 - D_Y(G(\boldsymbol{x})))\bigr] + \mathbb{E}_{\boldsymbol{x} \sim p_X}\bigl[\log D_X(\boldsymbol{x})\bigr] + \mathbb{E}_{\boldsymbol{y} \sim p_Y}\bigl[\log(1 - D_X(F(\boldsymbol{y})))\bigr]
$$
together with the cycle-consistency loss

$$
\mathcal{L}_{\mathrm{cyc}}(G, F) = \mathbb{E}_{\boldsymbol{x} \sim p_X}\bigl\lVert F(G(\boldsymbol{x})) - \boldsymbol{x}\bigr\rVert_1 + \mathbb{E}_{\boldsymbol{y} \sim p_Y}\bigl\lVert G(F(\boldsymbol{y})) - \boldsymbol{y}\bigr\rVert_1,
$$
weighted by $\lambda$ (typically 10), minimized over $G, F$ and maximized over $D_X, D_Y$.

The adversarial losses alone only require $G(\boldsymbol{x})$ to look like some image of $Y$, not one related to $\boldsymbol{x}$; translating a horse to a zebra and back must return the original horse, which forces $G$ to preserve the content and change only the domain-specific appearance. (The published models replace the log-likelihood adversarial terms by a least-squares version for stability.)

### 10.5.4. GANs for Text

GANs are natural for continuous data and awkward for text. A text generator samples discrete tokens, and sampling is not differentiable, so the discriminator's gradient cannot flow back into the generator. SeqGAN (Yu et al. 2017) treated the generator as a policy and the discriminator's score as a reward and trained it with **REINFORCE**; others relaxed the discrete samples with the Gumbel-softmax. Neither matched maximum-likelihood **language models**: the reward is sparse and the gradient estimates are noisy. Text generation is done by autoregressive Transformers ([4.7.7](/4.7.7), [4.7.9](/4.7.9)), and the idea of improving a generator with a learned judge survives in a different form as reward models in reinforcement learning from human feedback.

### 10.5.5. Likelihood and Adversarial Training

The two families of this chapter represent two ways of training a generative model.

| | maximum likelihood (**cross-entropy**) | VAE | GAN |
|---|---|---|---|
| kind of training | explicit likelihood | explicit likelihood | adversarial |
| objective | exact log-probability | lower bound on it (ELBO) | no explicit probability |
| target | each training example | reconstruction of each input | none; the generator is trained to fool a discriminator |
| typical use | classification, language models | representation learning, smooth latent spaces | sharp images; adversarial losses in other models |

Adversarial training became a way of thinking beyond image generation: an adversarial loss is added to autoencoders (VQGAN and the autoencoders of latent diffusion models), to super-resolution and speech synthesis models, and to diffusion models to distill them into one-step or few-step generators.

## 10.6. Diffusion Models

### 10.6.1. The Forward Process

GANs give sharp samples but train unstably and drop modes; VAEs train stably and cover the data but give blurry samples. Diffusion models (Sohl-Dickstein et al. 2015; Ho, Jain and Abbeel 2020) obtain both sharpness and coverage by a different decomposition: destroying data is easy, so learn to undo the destruction one small step at a time. A fixed *forward process* adds Gaussian noise to a data sample over many steps until nothing but noise remains; a network learns the *reverse process*, which turns noise into data. Each reverse step is a small denoising problem, and denoising is the task that §10.1.5 showed to be well posed.

**Definition 10.6.1 (Diffusion Model)** A **diffusion model** (denoising diffusion probabilistic model, DDPM) on data $\boldsymbol{x}_0 \sim p_{\mathrm{data}}$ uses a variance schedule $0 < \beta_1 < \dots < \beta_T < 1$ and the forward **Markov chain**

$$
q(\boldsymbol{x}_t \mid \boldsymbol{x}_{t-1}) = \mathcal{N}\bigl(\boldsymbol{x}_t; \sqrt{1 - \beta_t}\,\boldsymbol{x}_{t-1}, \beta_tI\bigr), \qquad t = 1, \dots, T,
$$
and learns a reverse Markov chain starting from $p(\boldsymbol{x}_T) = \mathcal{N}(\boldsymbol{0}, I)$, with Gaussian transitions $p_{\boldsymbol{\theta}}(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t) = \mathcal{N}\bigl(\boldsymbol{x}_{t-1}; \boldsymbol{\mu}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t), \sigma_t^2I\bigr)$ whose mean is computed by a network.

Write $\alpha_t = 1 - \beta_t$ and $\bar\alpha_t = \prod_{s=1}^t \alpha_s$. The scaling by $\sqrt{1 - \beta_t}$ keeps the variance of the data from growing, so that the chain approaches a standard normal.

**Proposition 10.6.1** The forward process can be sampled at any step directly: $q(\boldsymbol{x}_t \mid \boldsymbol{x}_0) = \mathcal{N}\bigl(\boldsymbol{x}_t; \sqrt{\bar\alpha_t}\,\boldsymbol{x}_0, (1 - \bar\alpha_t)I\bigr)$, that is,

$$
\boldsymbol{x}_t = \sqrt{\bar\alpha_t}\,\boldsymbol{x}_0 + \sqrt{1 - \bar\alpha_t}\,\boldsymbol{\varepsilon}, \qquad \boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I).
\tag{10.3}
$$

**Proof** By induction on $t$; the case $t = 1$ is the definition. If $\boldsymbol{x}_{t-1} = \sqrt{\bar\alpha_{t-1}}\,\boldsymbol{x}_0 + \sqrt{1 - \bar\alpha_{t-1}}\,\bar{\boldsymbol{\varepsilon}}$, then $\boldsymbol{x}_t = \sqrt{\alpha_t}\,\boldsymbol{x}_{t-1} + \sqrt{1 - \alpha_t}\,\boldsymbol{\varepsilon}_t = \sqrt{\bar\alpha_t}\,\boldsymbol{x}_0 + \sqrt{\alpha_t(1 - \bar\alpha_{t-1})}\,\bar{\boldsymbol{\varepsilon}} + \sqrt{1 - \alpha_t}\,\boldsymbol{\varepsilon}_t$ with independent standard normal $\bar{\boldsymbol{\varepsilon}}, \boldsymbol{\varepsilon}_t$. The sum of the two noise terms is normal with covariance $\bigl(\alpha_t - \bar\alpha_t + 1 - \alpha_t\bigr)I = (1 - \bar\alpha_t)I$. $\square$

With the schedule of Ho et al., $\beta_t$ increasing linearly from $10^{-4}$ to $0.02$ over $T = 1000$ steps, the signal coefficient $\sqrt{\bar\alpha_t}$ is $0.95$ at $t = 100$, $0.28$ at $t = 500$ and $0.006$ at $t = 1000$, so $\boldsymbol{x}_T$ is essentially pure noise (top row of the figure below). Later work uses schedules that destroy information more evenly (the cosine schedule of Nichol and Dhariwal 2021) and describes them by the signal-to-noise ratio $\bar\alpha_t/(1 - \bar\alpha_t)$.

### 10.6.2. The Reverse Process and the Noise-Prediction Objective

A diffusion model is a latent variable model with latents $\boldsymbol{x}_1, \dots, \boldsymbol{x}_T$ of the same dimension as the data, a fixed encoder $q$ and a learned decoder $p_{\boldsymbol{\theta}}$, a hierarchical VAE whose encoder needs no training. It is trained by maximizing the ELBO, which for this chain decomposes into a sum over steps:

$$
-\log p_{\boldsymbol{\theta}}(\boldsymbol{x}_0) \le \mathbb{E}_q\Bigl[D_{\mathrm{KL}}\bigl(q(\boldsymbol{x}_T \mid \boldsymbol{x}_0) \,\Vert\, p(\boldsymbol{x}_T)\bigr) + \sum_{t=2}^T D_{\mathrm{KL}}\bigl(q(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t, \boldsymbol{x}_0) \,\Vert\, p_{\boldsymbol{\theta}}(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t)\bigr) - \log p_{\boldsymbol{\theta}}(\boldsymbol{x}_0 \mid \boldsymbol{x}_1)\Bigr].
$$
The first term has no parameters. Each term of the sum compares a learned reverse step with the reverse step of the forward process given the clean sample, which is a Gaussian.

**Proposition 10.6.2** $q(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t, \boldsymbol{x}_0) = \mathcal{N}\bigl(\boldsymbol{x}_{t-1}; \tilde{\boldsymbol{\mu}}_t(\boldsymbol{x}_t, \boldsymbol{x}_0), \tilde\beta_tI\bigr)$ with

$$
\tilde{\boldsymbol{\mu}}_t = \frac{\sqrt{\bar\alpha_{t-1}}\,\beta_t}{1 - \bar\alpha_t}\,\boldsymbol{x}_0 + \frac{\sqrt{\alpha_t}\,(1 - \bar\alpha_{t-1})}{1 - \bar\alpha_t}\,\boldsymbol{x}_t, \qquad \tilde\beta_t = \frac{1 - \bar\alpha_{t-1}}{1 - \bar\alpha_t}\,\beta_t.
$$
If $\boldsymbol{x}_t$ is given by (10.3), then $\tilde{\boldsymbol{\mu}}_t = \frac{1}{\sqrt{\alpha_t}}\bigl(\boldsymbol{x}_t - \frac{\beta_t}{\sqrt{1 - \bar\alpha_t}}\,\boldsymbol{\varepsilon}\bigr)$.

**Proof** By Bayes' rule and the Markov property, $q(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t, \boldsymbol{x}_0) \propto q(\boldsymbol{x}_t \mid \boldsymbol{x}_{t-1})\,q(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_0)$, a product of two Gaussian densities in $\boldsymbol{x}_{t-1}$, from $\mathcal{N}(\sqrt{\alpha_t}\boldsymbol{x}_{t-1}, \beta_tI)$ and $\mathcal{N}(\sqrt{\bar\alpha_{t-1}}\boldsymbol{x}_0, (1 - \bar\alpha_{t-1})I)$. Completing the square, the precision is $\frac{\alpha_t}{\beta_t} + \frac{1}{1 - \bar\alpha_{t-1}} = \frac{1 - \bar\alpha_t}{\beta_t(1 - \bar\alpha_{t-1})} = \tilde\beta_t^{-1}$, and the mean is $\tilde\beta_t\bigl(\frac{\sqrt{\alpha_t}}{\beta_t}\boldsymbol{x}_t + \frac{\sqrt{\bar\alpha_{t-1}}}{1 - \bar\alpha_{t-1}}\boldsymbol{x}_0\bigr)$, which is $\tilde{\boldsymbol{\mu}}_t$. Substituting $\boldsymbol{x}_0 = (\boldsymbol{x}_t - \sqrt{1 - \bar\alpha_t}\,\boldsymbol{\varepsilon})/\sqrt{\bar\alpha_t}$, the coefficient of $\boldsymbol{x}_t$ becomes $\frac{\beta_t + \alpha_t(1 - \bar\alpha_{t-1})}{\sqrt{\alpha_t}(1 - \bar\alpha_t)} = \frac{1}{\sqrt{\alpha_t}}$ and that of $\boldsymbol{\varepsilon}$ becomes $-\frac{\beta_t}{\sqrt{\alpha_t}\sqrt{1 - \bar\alpha_t}}$. $\square$

The proposition suggests parameterizing the reverse mean in the same form, with a network $\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)$ that predicts the noise contained in $\boldsymbol{x}_t$:

$$
\boldsymbol{\mu}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t) = \frac{1}{\sqrt{\alpha_t}}\Bigl(\boldsymbol{x}_t - \frac{\beta_t}{\sqrt{1 - \bar\alpha_t}}\,\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)\Bigr).
$$
Up to a constant independent of $\boldsymbol{\theta}$, the KL divergence from $\mathcal{N}(\tilde{\boldsymbol{\mu}}_t, \tilde\beta_tI)$ to $\mathcal{N}(\boldsymbol{\mu}_{\boldsymbol{\theta}}, \sigma_t^2I)$ is $\frac{1}{2\sigma_t^2}\lVert\tilde{\boldsymbol{\mu}}_t - \boldsymbol{\mu}_{\boldsymbol{\theta}}\rVert^2$, so each term of the ELBO becomes a weighted noise-prediction error, $\frac{\beta_t^2}{2\sigma_t^2\alpha_t(1 - \bar\alpha_t)}\,\mathbb{E}\lVert\boldsymbol{\varepsilon} - \boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)\rVert^2$. Ho et al. found that dropping the weights gives better samples.

**Definition 10.6.2 (Noise-Prediction Objective)** The simplified DDPM objective is

$$
\mathcal{L}_{\mathrm{simple}}(\boldsymbol{\theta}) = \mathbb{E}_{t \sim \mathrm{U}\{1, \dots, T\},\ \boldsymbol{x}_0 \sim p_{\mathrm{data}},\ \boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I)}\Bigl\lVert\boldsymbol{\varepsilon} - \boldsymbol{\varepsilon}_{\boldsymbol{\theta}}\bigl(\sqrt{\bar\alpha_t}\,\boldsymbol{x}_0 + \sqrt{1 - \bar\alpha_t}\,\boldsymbol{\varepsilon}, t\bigr)\Bigr\rVert^2.
$$

Training is a regression: pick a random image, a random step and random noise, noise the image by (10.3) and ask the network which noise was added. It is the ELBO with a different weighting of the noise levels, which emphasizes the harder, noisier steps; later analyses showed that all common diffusion objectives are such weighted ELBOs (Kingma and Gao 2023). The network, a U-Net with **residual connections**, **group normalization**, attention layers and an embedding of $t$, or a Transformer (§10.6.5), has the same input and output shape as the data. Sampling runs the learned chain backward:

**Algorithm 10.6.1 (DDPM sampling)** Draw $\boldsymbol{x}_T \sim \mathcal{N}(\boldsymbol{0}, I)$. For $t = T, \dots, 1$ draw $\boldsymbol{w} \sim \mathcal{N}(\boldsymbol{0}, I)$ if $t > 1$, else set $\boldsymbol{w} = \boldsymbol{0}$, and set

$$
\boldsymbol{x}_{t-1} = \frac{1}{\sqrt{\alpha_t}}\Bigl(\boldsymbol{x}_t - \frac{\beta_t}{\sqrt{1 - \bar\alpha_t}}\,\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)\Bigr) + \sigma_t\boldsymbol{w},
$$
with $\sigma_t^2 = \beta_t$ or $\tilde\beta_t$. Return $\boldsymbol{x}_0$.

```python
import torch
import torch.nn.functional as F

T = 1000
betas = torch.linspace(1e-4, 0.02, T)
alphas = 1 - betas
abar = torch.cumprod(alphas, dim=0)


def training_loss(model, x0):
    """model(x_t, t) predicts the noise; steps are 0-based here."""
    t = torch.randint(0, T, (x0.shape[0],))
    eps = torch.randn_like(x0)
    a = abar[t].view(-1, *([1] * (x0.dim() - 1)))  # broadcast over data dims
    xt = a.sqrt() * x0 + (1 - a).sqrt() * eps
    return F.mse_loss(model(xt, t), eps)


@torch.no_grad()
def sample(model, shape):
    x = torch.randn(shape)
    for t in reversed(range(T)):
        tt = torch.full((shape[0],), t, dtype=torch.long)
        eps = model(x, tt)
        x = (x - betas[t] / (1 - abar[t]).sqrt() * eps) / alphas[t].sqrt()
        if t > 0:
            x = x + betas[t].sqrt() * torch.randn_like(x)
    return x
```

The figure applies Algorithm 10.6.1 to a two-dimensional mixture of eight Gaussians, using in place of a trained network the exact noise predictor, which for a Gaussian mixture can be computed in closed form (Proposition 10.6.3 below).

![DDPM on a mixture of eight Gaussians with the linear schedule and T = 1000. Top: the forward process turns the data into standard normal noise; the clusters are blurred by t = 100 and gone by t = 250. Bottom: ancestral sampling from pure noise with the exact noise predictor; the ring forms late in the reverse process and the clusters only in the last hundred steps](./plots/diffusion-2d.py)

### 10.6.3. The Score-Matching View

What does the optimal noise predictor compute? The minimizer of a mean squared error is a **conditional expectation**, so the best $\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)$ is $\mathbb{E}[\boldsymbol{\varepsilon} \mid \boldsymbol{x}_t]$, and this is tied to the gradient of the log-density of the noisy data, $\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})$, called the *score* in this literature (not to be confused with the **score function** of statistics, which differentiates with respect to parameters).

**Proposition 10.6.3 (Tweedie's formula)** Let $q_t$ be the density of $\boldsymbol{x}_t = \sqrt{\bar\alpha_t}\,\boldsymbol{x}_0 + \sqrt{1 - \bar\alpha_t}\,\boldsymbol{\varepsilon}$. Then

$$
\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x}) = -\frac{\mathbb{E}[\boldsymbol{\varepsilon} \mid \boldsymbol{x}_t = \boldsymbol{x}]}{\sqrt{1 - \bar\alpha_t}}, \qquad \mathbb{E}[\boldsymbol{x}_0 \mid \boldsymbol{x}_t = \boldsymbol{x}] = \frac{\boldsymbol{x} + (1 - \bar\alpha_t)\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})}{\sqrt{\bar\alpha_t}}.
$$

**Proof** With $\varphi$ the density of $\mathcal{N}(\sqrt{\bar\alpha_t}\boldsymbol{x}_0, (1 - \bar\alpha_t)I)$ in $\boldsymbol{x}$, $q_t(\boldsymbol{x}) = \int p_{\mathrm{data}}(\boldsymbol{x}_0)\,\varphi(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}_0$ and $\nabla_{\boldsymbol{x}}\varphi = -\frac{\boldsymbol{x} - \sqrt{\bar\alpha_t}\boldsymbol{x}_0}{1 - \bar\alpha_t}\varphi$. Differentiating under the integral and dividing by $q_t(\boldsymbol{x})$,

$$
\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x}) = -\frac{1}{1 - \bar\alpha_t}\int \bigl(\boldsymbol{x} - \sqrt{\bar\alpha_t}\boldsymbol{x}_0\bigr)\frac{p_{\mathrm{data}}(\boldsymbol{x}_0)\,\varphi(\boldsymbol{x})}{q_t(\boldsymbol{x})}\,\mathrm{d}\boldsymbol{x}_0 = -\frac{\mathbb{E}\bigl[\boldsymbol{x}_t - \sqrt{\bar\alpha_t}\boldsymbol{x}_0 \mid \boldsymbol{x}_t = \boldsymbol{x}\bigr]}{1 - \bar\alpha_t},
$$
since the fraction is the posterior density of $\boldsymbol{x}_0$ given $\boldsymbol{x}_t = \boldsymbol{x}$. The numerator is $\sqrt{1 - \bar\alpha_t}\,\mathbb{E}[\boldsymbol{\varepsilon} \mid \boldsymbol{x}_t = \boldsymbol{x}]$. The second formula follows by taking conditional expectations in (10.3). $\square$

So a trained noise predictor is a scaled estimate of the score, $\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}, t) \approx -\sqrt{1 - \bar\alpha_t}\,\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})$, and training it is *denoising score matching* (Vincent 2011): fitting the score of a noise-perturbed distribution by learning to denoise, exactly the denoising autoencoder of §10.1.5 at many noise levels. Song and Ermon (2019) arrived at the same models from the score side, sampling with Langevin dynamics, gradient ascent on $\log q_t$ plus noise, at decreasing noise levels.

Song et al. (2021) unified the two views in continuous time. As the number of steps grows, the forward chain becomes a stochastic differential equation $\mathrm{d}\boldsymbol{x} = \boldsymbol{f}(\boldsymbol{x}, t)\,\mathrm{d}t + g(t)\,\mathrm{d}\boldsymbol{w}$ driven by **Brownian motion**, and the reverse-time process is again a diffusion, $\mathrm{d}\boldsymbol{x} = \bigl(\boldsymbol{f} - g^2\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})\bigr)\mathrm{d}t + g\,\mathrm{d}\bar{\boldsymbol{w}}$, which needs only the score. Moreover the deterministic *probability flow* **ordinary differential equation** $\frac{\mathrm{d}\boldsymbol{x}}{\mathrm{d}t} = \boldsymbol{f} - \frac12 g^2\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})$ has the same marginal densities $q_t$ at every time. Integrating it with a good ODE solver generates samples in 10–50 network evaluations instead of 1000 (DDIM, Song, Meng and Ermon 2021, is such a deterministic sampler; DPM-Solver is a higher-order one), maps each noise vector to a unique image and allows exact likelihood computation. Distillation, including consistency models and adversarial distillation, reduces sampling further to a few steps or one.

### 10.6.4. Guidance

Conditional diffusion models feed the condition $\boldsymbol{c}$ (a class, or a text embedding through **cross-attention**) to the network, $\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t, \boldsymbol{c})$. Trained this way, they follow the condition only loosely. Guidance strengthens it. By Bayes' rule, $\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x} \mid \boldsymbol{c}) = \nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x}) + \nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{c} \mid \boldsymbol{x})$, and *classifier guidance* (Dhariwal and Nichol 2021) scales up the second term using a classifier trained on noisy images. Training a separate classifier is avoided by the following trick.

**Definition 10.6.3 (Classifier-Free Guidance)** In **classifier-free guidance** (Ho and Salimans 2022) one network is trained both conditionally and unconditionally, replacing $\boldsymbol{c}$ by a null token $\varnothing$ in a random 10–20% of the training examples. At sampling time the noise prediction is

$$
\tilde{\boldsymbol{\varepsilon}}(\boldsymbol{x}_t, t, \boldsymbol{c}) = \boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t, \varnothing) + w\bigl(\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t, \boldsymbol{c}) - \boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t, \varnothing)\bigr)
$$
with a guidance scale $w \ge 0$.

In terms of scores the guided prediction is $\nabla\log q_t(\boldsymbol{x}) + w\,\nabla\log q_t(\boldsymbol{c} \mid \boldsymbol{x})$, the score of $q_t(\boldsymbol{x})\,q_t(\boldsymbol{c} \mid \boldsymbol{x})^w$: $w = 0$ ignores the condition, $w = 1$ is plain conditional sampling, and $w > 1$ concentrates samples where the condition is unambiguous, improving fidelity and adherence to the prompt at the cost of diversity. (The tilted noisy densities are not exactly the noised versions of one tilted data distribution, so this interpretation is approximate.) Text-to-image models typically use $w$ between 3 and 8. Classifier-free guidance doubles the cost per step but is used in almost every conditional diffusion model; the same extrapolation away from an unconditional or weaker prediction appears in other settings, for example with a negative prompt in place of $\varnothing$.

![Classifier-free guidance on the eight-Gaussian mixture, where the condition selects the three components on the right (green circles). Unconditional sampling (w = 0) covers all eight; w = 1 samples the conditional distribution; larger w pulls samples away from the components of the other class and concentrates them on the middle component, reducing diversity](./plots/guidance.py)

### 10.6.5. Latent Diffusion and Diffusion Transformers

Diffusion in pixel space is expensive: every one of the many sampling steps runs a large network at full resolution, and much of the capacity is spent on imperceptible detail. *Latent diffusion* (Rombach et al. 2022) separates the two concerns. An autoencoder, trained once with a reconstruction loss, a perceptual loss, an adversarial loss and a small KL or vector-quantization penalty, compresses an image by a factor of 8 per side (a $512 \times 512 \times 3$ image to a $64 \times 64 \times 4$ latent) while keeping it perceptually intact; the diffusion model is trained and sampled entirely in the latent space, and the decoder maps the final latent to pixels. The original latent diffusion models used a U-Net with cross-attention layers that attend to the token embeddings of a text encoder; Stable Diffusion (2022) is the best-known instance.

Diffusion Transformers (DiT; Peebles and Xie 2023) replace the U-Net by a **vision Transformer** on patches of the latent, with the time step and condition injected through adaptive layer normalization. Like language models, they improve predictably with scale. Text-to-image systems since 2024 (Stable Diffusion 3, FLUX and others) use Transformers in which text and image tokens attend to each other jointly, trained with the flow matching objective below; video generators apply the same recipe to spatio-temporal patches of a video latent produced by a 3-D autoencoder (Sora, 2024; open models such as Wan, 2025). These are the generators that the multimodal models of [4.7.11](/4.7.11) condition on text and images.

### 10.6.6. Flow Matching

Flow matching (Lipman et al. 2023; Liu, Gong and Liu 2023, "rectified flow"; Albergo and Vanden-Eijnden 2023) reaches the same kind of model by a more direct route. Instead of a noising chain and an ELBO, choose a path between data and noise and regress the velocity along it.

**Definition 10.6.4 (Flow Matching)** In (conditional) **flow matching** with linear paths, a data sample $\boldsymbol{x}_0$ and noise $\boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I)$ are joined by $\boldsymbol{x}_t = (1 - t)\boldsymbol{x}_0 + t\boldsymbol{\varepsilon}$, $t \in [0, 1]$, whose velocity is $\boldsymbol{\varepsilon} - \boldsymbol{x}_0$. A network $\boldsymbol{v}_{\boldsymbol{\theta}}(\boldsymbol{x}, t)$ is trained by

$$
\mathcal{L}_{\mathrm{FM}}(\boldsymbol{\theta}) = \mathbb{E}_{t \sim \mathrm{U}(0, 1),\ \boldsymbol{x}_0,\ \boldsymbol{\varepsilon}}\bigl\lVert\boldsymbol{v}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t) - (\boldsymbol{\varepsilon} - \boldsymbol{x}_0)\bigr\rVert^2,
$$
and samples are generated by integrating $\frac{\mathrm{d}\boldsymbol{x}}{\mathrm{d}t} = \boldsymbol{v}_{\boldsymbol{\theta}}(\boldsymbol{x}, t)$ from $t = 1$, $\boldsymbol{x}_1 \sim \mathcal{N}(\boldsymbol{0}, I)$, to $t = 0$.

Each regression target $\boldsymbol{\varepsilon} - \boldsymbol{x}_0$ belongs to one pair, and paths of different pairs cross, so no single vector field moves every sample along its own straight line. The minimizer is the average, $\boldsymbol{v}^*(\boldsymbol{x}, t) = \mathbb{E}[\boldsymbol{\varepsilon} - \boldsymbol{x}_0 \mid \boldsymbol{x}_t = \boldsymbol{x}]$, and the central result of flow matching is that this averaged field transports the marginal distributions correctly: the ODE with velocity $\boldsymbol{v}^*$ started from $\mathcal{N}(\boldsymbol{0}, I)$ at $t = 1$ has, at every $t$, the distribution of $\boldsymbol{x}_t$, and in particular $p_{\mathrm{data}}$ at $t = 0$. (The marginal densities and $\boldsymbol{v}^*$ satisfy the continuity equation because each conditional path does and the equation is linear.)

The connection with diffusion is close. The path $\boldsymbol{x}_t$ is a forward noising process with signal coefficient $1 - t$ and noise coefficient $t$ instead of $\sqrt{\bar\alpha_t}$ and $\sqrt{1 - \bar\alpha_t}$, and by the reasoning of Proposition 10.6.3 the optimal velocity is a linear combination of the noise prediction and the data prediction, $\boldsymbol{v}^* = \mathbb{E}[\boldsymbol{\varepsilon} \mid \boldsymbol{x}_t] - \mathbb{E}[\boldsymbol{x}_0 \mid \boldsymbol{x}_t]$; the ODE is a probability flow ODE. What changes is the parameterization, the weighting of noise levels and the paths. Straighter paths need fewer integration steps, and "reflow" (retraining on pairs of noise and the samples generated from it) straightens them further. The training code is a few lines:

```python
def flow_matching_loss(model, x0):
    t = torch.rand(x0.shape[0]).view(-1, *([1] * (x0.dim() - 1)))
    eps = torch.randn_like(x0)
    xt = (1 - t) * x0 + t * eps
    return F.mse_loss(model(xt, t.flatten()), eps - x0)
```

### 10.6.7. Comparison

| | VAE | GAN | diffusion and flow matching | autoregressive model |
|---|---|---|---|---|
| training objective | ELBO (reconstruction + KL) | adversarial minimax game | denoising or velocity regression (a weighted ELBO) | exact log-likelihood (cross-entropy) |
| likelihood | lower bound | none | lower bound, or exact via the ODE | exact |
| sample quality | blurry for images | sharp | sharp, state of the art | sharp with discrete tokens |
| coverage of modes | good | prone to mode collapse | good | good |
| sampling cost | one network pass | one network pass | 10–1000 passes (fewer with distillation) | one pass per token |
| training stability | stable | delicate | stable | stable |
| latent space | low-dimensional, smooth | low-dimensional, smooth | same dimension as the data (or an autoencoder latent) | none |
| main uses in 2026 | autoencoders for latent diffusion, representation learning | adversarial losses in autoencoders and distillation; fast specialized generators | images, video, audio, molecules and protein structures | text, code; images via discrete tokens |

No family has everything: high quality, mode coverage and fast sampling form a "trilemma" (Xiao et al. 2022), with GANs strong on quality and speed, VAEs on coverage and speed, and diffusion models on quality and coverage. Current systems combine them: a VAE-like autoencoder with an adversarial loss defines the latent space, a diffusion or flow model generates in it, and distillation, often with an adversarial loss, reduces the number of steps.

## Summary

- An autoencoder is trained to reconstruct its input through a code (Definition 10.1.1). A constraint is needed to avoid the identity (Example 10.1.1): a bottleneck (a linear autoencoder learns the principal subspace, Proposition 10.1.1), a sparsity penalty (Definition 10.1.2; edge detectors on image patches, interpretable features of language models), or a corrupted input (Definition 10.1.3; masked language modeling and masked autoencoders are denoising autoencoders).
- A generative model can be sampled (Definition 10.1.4). An ordinary autoencoder cannot, because the distribution of valid codes is unknown.
- The VAE is a latent variable model with prior $\mathcal{N}(\boldsymbol{0}, I)$ and an encoder approximating the posterior (Definition 10.2.1). It maximizes the ELBO, $\log p_{\boldsymbol{\theta}}(\boldsymbol{x})$ minus the KL divergence from $q$ to the true posterior (Proposition 10.2.1): a reconstruction term minus $D_{\mathrm{KL}}(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}) \Vert p(\boldsymbol{z}))$, with the reparameterization $\boldsymbol{z} = \boldsymbol{\mu} + \boldsymbol{\sigma} \odot \boldsymbol{\varepsilon}$ (Proposition 10.2.2) and the closed-form Gaussian KL (Proposition 10.2.3). Its latent space is smooth, its samples blurry. Class-conditioned VAEs separate content and style; the CVAE (Definition 10.2.2) adds a prior network $p(\boldsymbol{z} \mid C)$.
- A GAN trains a generator against a discriminator on $V(G, D)$ (Definition 10.3.1, Algorithm 10.3.1). The optimal discriminator is $p_{\mathrm{data}}/(p_{\mathrm{data}} + p_g)$ (Proposition 10.3.1); against it the generator minimizes $2\operatorname{JS}(p_{\mathrm{data}} \Vert p_g) - \log 4$, with equilibrium $p_g = p_{\mathrm{data}}$ (Theorem 10.3.1). DCGAN uses convolutions in the discriminator and transposed convolutions in the generator.
- GAN training is unstable (Example 10.4.1) and prone to mode collapse. The saturating loss gives vanishing gradients, the non-saturating loss $-\log D(G(\boldsymbol{z}))$ (Definition 10.4.1) fixes this but no longer minimizes JS. Disjoint supports make JS constant; the Wasserstein distance (Definition 10.4.2) with its dual over 1-Lipschitz critics (Theorem 10.4.1) gives the WGAN (Definition 10.4.3), with the Lipschitz constraint enforced by gradient penalties or spectral normalization. FID measures sample quality.
- Conditional GANs give both networks the condition and use mismatched pairs as negatives (Definition 10.5.1); they generate images from labels and text and translate images, with cycle consistency when data are unpaired (CycleGAN, Definition 10.5.2). Text, being discrete, is not generated with GANs.
- Diffusion models noise data by a fixed Gaussian Markov chain, with closed-form marginals (Definition 10.6.1, Proposition 10.6.1), and learn to reverse it by predicting the added noise (Definition 10.6.2, Algorithm 10.6.1), a reweighted ELBO. The noise predictor estimates the score (Tweedie's formula, Proposition 10.6.3), which connects diffusion with denoising score matching, SDEs and fast ODE samplers. Classifier-free guidance (Definition 10.6.3) trades diversity for fidelity; latent diffusion and diffusion Transformers make the models efficient and scalable; flow matching (Definition 10.6.4) regresses the velocity of straight paths between data and noise and is the objective of current image and video generators.

## Questions

1. Why can a VAE not shrink the variance of its encoder to zero and become an ordinary autoencoder, even though a deterministic code would make reconstruction easier?

   **Answer** The KL term of Proposition 10.2.3 contains $-\frac12\log\sigma_j^2$, which tends to $+\infty$ as $\sigma_j \to 0$, so a deterministic code has infinite cost. The encoder must keep enough noise in $\boldsymbol{z}$ to stay close to the prior; neighboring codes then have to decode to similar outputs, which is why the latent space is smooth and why the prior can be sampled. Conversely, dimensions that the decoder does not use are pushed exactly to the prior ($\mu_j = 0$, $\sigma_j = 1$), where their KL cost vanishes.

2. In the GAN game with the optimal discriminator, compute $C(G)$ when $p_g$ and $p_{\mathrm{data}}$ have disjoint supports, and explain what this means for training.

   **Answer** With disjoint supports $D^* = 1$ on the support of $p_{\mathrm{data}}$ and $D^* = 0$ on that of $p_g$, so both log terms of $V$ vanish and $C(G) = 0 = -\log 4 + 2\log 2$: the Jensen–Shannon divergence is at its maximum $\log 2$. This value does not change when the generator moves its samples closer to the data, as long as the supports stay disjoint, so $C(G)$ has zero gradient with respect to the generator. Since images and generated samples concentrate near low-dimensional manifolds, disjoint supports are typical; this motivates the Wasserstein distance, which decreases continuously as the distributions approach (Example 10.4.2).

3. For the linear schedule of Ho et al. ($\beta_t$ from $10^{-4}$ to $0.02$, $T = 1000$), estimate $\bar\alpha_T$ and the fraction of the signal amplitude left at $t = T$. What happens if the schedule ends with $\bar\alpha_T$ noticeably above zero?

   **Answer** $\log\bar\alpha_T = \sum_t\log(1 - \beta_t) \approx -\sum_t\beta_t - \frac12\sum_t\beta_t^2 \approx -10.05 - 0.07 = -10.12$, since $\sum_t\beta_t = 1000 \cdot \frac{10^{-4} + 0.02}{2} = 10.05$ and the mean of $\beta_t^2$ is about $0.02^2/3$. So $\bar\alpha_T \approx 4 \times 10^{-5}$ and the signal amplitude $\sqrt{\bar\alpha_T} \approx 0.006$. If $\bar\alpha_T$ were noticeably positive, the training inputs at $t = T$ would still contain information about the data (for example the mean brightness of an image), while sampling starts from pure noise; this mismatch makes the model unable to generate, for instance, very dark or very bright images, and several current models rescale their schedules to reach zero signal-to-noise ratio exactly at $t = T$.

4. Show that classifier-free guidance with scale $w$ corresponds, at the level of scores, to sampling from a density proportional to $q_t(\boldsymbol{x} \mid \boldsymbol{c})^w\,q_t(\boldsymbol{x})^{1 - w}$, and explain why large $w$ reduces diversity.

   **Answer** Since $\boldsymbol{\varepsilon} = -\sqrt{1 - \bar\alpha_t}\,\nabla\log q_t$, the guided prediction corresponds to the score $(1 - w)\nabla\log q_t(\boldsymbol{x}) + w\nabla\log q_t(\boldsymbol{x} \mid \boldsymbol{c}) = \nabla\log\bigl(q_t(\boldsymbol{x})^{1 - w}q_t(\boldsymbol{x} \mid \boldsymbol{c})^w\bigr)$, and by Bayes' rule $q_t(\boldsymbol{x})^{1 - w}q_t(\boldsymbol{x} \mid \boldsymbol{c})^w \propto q_t(\boldsymbol{x})\,q_t(\boldsymbol{c} \mid \boldsymbol{x})^w$. For $w > 1$ the factor $q_t(\boldsymbol{c} \mid \boldsymbol{x})^w$ sharpens the classifier probability: regions where $\boldsymbol{c}$ is only moderately likely are suppressed relative to the regions where it is nearly certain, so samples concentrate on the most typical examples of the condition (in the guidance figure, on the component farthest from the other class), and the variety of the conditional distribution is lost.
