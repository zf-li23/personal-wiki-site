---
title: Hierarchical Linear Models
description: Regression with grouped data. Fixed and random effects; the random effect model, the random intercept model and the linear mixed model y = Xβ + Zu + e as hierarchical linear models, with Stan fits of the beach richness and maize seedling data, posterior probabilities and predictions; the random intercept and slope model, priors for covariance matrices (inverse-Wishart and its problems, the separation strategy, the LKJ prior) and varying residual variances; marginal equicorrelation, Gibbs strategies and the non-centered parametrization; Gaussian-process regression with its two computational routes and its equivalence with Bayesian linear regression; ANOVA as a hierarchical linear model.
---

Data are often collected in groups: sites within beaches, seedlings within trays, students within schools, repeated measurements within subjects. Two chapters have prepared the tools for such data. [3.7.6](/3.7.6) introduced the **hierarchical model**, in which group parameters are drawn from a population distribution with unknown hyperparameters and are estimated by **partial pooling**; [3.7.12](/3.7.12) treated the normal linear model $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$ from the Bayesian point of view. This chapter combines them: a regression model whose coefficients, or some of them, vary by group and are given a hierarchical prior. Such models are known as hierarchical linear models, multilevel models, or, in the classical tradition of experimental design, mixed-effects models; the classical **random-effects model** and its **variance components** are treated in [3.8.5](/3.8.5), the mixed model of a blocked experiment in [3.8.7](/3.8.7).

We start from the distinction between fixed and random effects (§13.1). The random effect model (§13.2) and the random intercept model (§13.3) are the simplest cases; the latter leads to the general **linear mixed model** $\boldsymbol{y}=X\boldsymbol{\beta}+Z\boldsymbol{u}+\boldsymbol{\varepsilon}$ and its Bayesian form. Letting intercepts and slopes vary jointly (§13.4) requires a prior for a covariance matrix. §13.5 explains why the hierarchical formulation also helps computation. §13.6 goes beyond linearity: a Gaussian-process prior on the regression function gives a nonparametric regression that is, in a precise sense, Bayesian linear regression with infinitely many features. §13.7 shows that ANOVA models are hierarchical linear models with batches of exchangeable effects. All models are fitted with Stan from R; the Markov chains are assessed with the diagnostics of [3.7.11](/3.7.11).

## 13.1. Fixed and Random Effects

### 13.1.1. Two Kinds of Categorical Variables

Consider two studies of the carbon density of forests. In the first, the research interest is the average carbon density of three particular forests and whether they differ: this is a one-way ANOVA ([3.8.3](/3.8.3)) with the forest as a factor whose three levels are the only ones of interest. In the second, the forests in the sample are a selection from all forests of a country, and the interest is the average carbon density over the country and the variation among forests: the forest effects are now draws from a population, and the model is a variance component (random-effect) model.

Similarly, in a regression of $y$ on $x$ with data from several sites, a single regression line (complete pooling) may lead to wrong conclusions by ignoring the spatial structure: observations from the same site are correlated, and the relation between $x$ and $y$ within sites can differ from the relation across sites. A mixed-effect model treats $x$ as a fixed effect and the site as a random effect.

Eisenhart (1947) recognized that there are two fundamentally different sorts of categorical explanatory variables.

**Definition 13.1.1 (Fixed and Random Effects)** A factor has **fixed effects** if its levels are informative: the levels in the study are the only ones we are interested in, and each level has its own parameter. A factor has **random effects** if its levels are uninformative: they are chosen at random from a large or infinite set of levels, the level effects are modeled as draws from a population distribution, and the interest is in the parameters of that distribution (above all its variance).

In Bayesian terms the distinction is not between "random" and "fixed" parameters, since all parameters are random: it is the distinction between effects given independent (usually flat or weakly informative) priors and effects given an exchangeable hierarchical prior with unknown variance. The second choice is justified when the levels are **exchangeable** ([3.7.6](/3.7.6), Definition 6.3.1).

### 13.1.2. When Random Effects Occur

- *Observational studies with hierarchical structure*: groups of samples from different places or times, from different families or schools.
- *Designed experiments with different spatial or temporal scales*: repeated measurements on the same unit (temporal **pseudoreplication**), and nested or split-plot designs (spatial pseudoreplication). Treating such repeated or nested observations as independent replicates understates the uncertainty; a random effect for the unit restores the correct correlation structure.

## 13.2. The Random Effect Model

**Example 13.2.1 (Beach Richness)** The RIKZ data (Zuur et al., *Mixed Effects Models and Extensions in Ecology with R*, 2009) record the species richness $y$ of the intertidal fauna on beaches along the Dutch coast. Nine beaches were sampled, with five sites on each beach ($n=45$). Besides richness, each site has the height of the sampling station relative to mean sea level, NAP (Normaal Amsterdams Peil), which will serve as the explanatory variable in §13.3.

The data have two levels, sites within beaches. If the interest is the average richness over beaches and the variation among them, the model is

$$
y_{ij}=\beta_0+u_j+\varepsilon_{ij},\qquad u_j\sim\mathcal{N}(0,\sigma_u^2),\qquad \varepsilon_{ij}\sim\mathcal{N}(0,\sigma_\mathrm{e}^2),
$$
for site $i$ on beach $j$, all terms independent. The model has a *fixed part* $\beta_0$, a coefficient to estimate, and a *random part* $u_j+\varepsilon_{ij}$, whose parameters to estimate are the variances $\sigma_u^2$ and $\sigma_\mathrm{e}^2$. The random part is random in the same way as the error term of a single-level regression: the $u_j$ and $\varepsilon_{ij}$ are allowed to vary, and some unmeasured processes generate them. This is the one-way random-effects model of [3.8.5](/3.8.5) ([Definition 5.3.3](/3.8.5#def-5.3.3)).

*Classical fit.* The REML estimates (`lmer(Richness ~ 1 + (1 | Beach))`) are $\hat\beta_0=5.69$, $\hat\sigma_u=3.24$ and $\hat\sigma_\mathrm{e}=3.94$. Note that $\hat\sigma_u^2$ estimates the variance among beaches in the population, not among the nine beaches of the sample.

*Bayesian fit.* With half-Cauchy priors on the two standard deviations and a flat prior on $\beta_0$, the model in Stan is:

```r
library(rstan)
stan_model0 <- "
data {
  int<lower=1> n;            // sample size
  int<lower=1> n_beach;      // number of beaches
  real y[n];
  int beach[n];
}
parameters {
  real<lower=0> sigma_e;     // lower bound: prior restricted to positive reals
  real beta0;                // no prior statement: flat prior
  real<lower=0> sigma_tau;
  real tau[n_beach];
}
model {
  sigma_e ~ cauchy(0, 1);    // half-Cauchy, because of the lower bound
  sigma_tau ~ cauchy(0, 1);
  tau ~ normal(0, sigma_tau);
  for (i in 1:n) y[i] ~ normal(beta0 + tau[beach[i]], sigma_e);
}
"
m0 <- stan_model(model_code = stan_model0)
r0 <- sampling(m0, data = list(n = nrow(d), n_beach = max(d$Beach),
                               y = d$Richness, beach = d$Beach),
               pars = c("sigma_e", "beta0", "sigma_tau", "tau"))
```

Four chains of 2000 iterations (1000 warmup) give, for the main parameters,

| | mean | sd | 2.5% | median | 97.5% | $n_{\mathrm{eff}}$ | $\hat R$ |
|---|---|---|---|---|---|---|---|
| $\sigma_\mathrm{e}$ | 4.06 | 0.52 | 3.21 | 4.00 | 5.20 | 2054 | 1.00 |
| $\beta_0$ | 5.67 | 1.24 | 3.14 | 5.70 | 8.11 | 1515 | 1.00 |
| $\sigma_u$ (`sigma_tau`) | 3.04 | 1.15 | 1.13 | 2.89 | 5.72 | 1348 | 1.00 |

and posterior medians of the beach effects $u_1,\dots,u_9$ of $3.58,\ 4.48,\ -1.51,\ -2.22,\ 1.16,\ -1.09,\ -2.28,\ -1.14,\ -0.69$. The posterior medians agree with the REML estimates; in addition the posterior shows how uncertain $\sigma_u$ is with only nine beaches, its $95\%$ interval running from $1.1$ to $5.7$.

*Rethinking the example.* Domain knowledge says that NAP matters: sites lower on the beach are flooded longer and host more species. Two extreme ways to use it are to pool all data into one regression of richness on NAP, which ignores the beaches, and to fit nine independent regressions, one per beach, which with five points per beach gives very noisy intercepts and slopes (beaches 2 and 5 have steep, poorly determined slopes). The hierarchical models of §13.3 and §13.4 lie between these extremes, as partial pooling did in [3.7.6](/3.7.6).

## 13.3. The Random Intercept Model and Mixed-Effect Models

### 13.3.1. The Random Intercept Model

**Definition 13.3.1 (Random Intercept Model)** With observations $i$ in groups $j$ and an explanatory variable $x_{ij}$, the **random intercept model** is

$$
y_{ij}=\beta_0+\beta_1x_{ij}+\tau_j+\varepsilon_{ij},\qquad\tau_j\sim\mathcal{N}(0,\sigma_\tau^2),\qquad \varepsilon_{ij}\sim\mathcal{N}(0,\sigma_\mathrm{e}^2),
$$
all terms independent. Its fixed part has the coefficients $\beta_0,\beta_1$, its random part the variances $\sigma_\tau^2,\sigma_\mathrm{e}^2$.

It combines the simple regression model $y_i=\beta_0+\beta_1x_i+\varepsilon_i$ with the random effect model of §13.2: every group has the same slope $\beta_1$, and its own intercept $\beta_0+\tau_j$ drawn from a normal population. For the beach data the REML estimates are $\hat\beta_0=6.58$, $\hat\beta_1=-2.57$, $\hat\sigma_\tau=2.94$, $\hat\sigma_\mathrm{e}=3.06$: nine parallel lines, and a residual standard deviation much smaller than in §13.2 because NAP explains part of the within-beach variation.

### 13.3.2. The Linear Mixed Model in Matrix Form

All models of this chapter are special cases of the **linear mixed model**

$$
\boldsymbol{y}=X\boldsymbol{\beta}+Z\boldsymbol{u}+\boldsymbol{\varepsilon},
$$
where $\boldsymbol{y}$ is the $n$-vector of observed responses; $X$ ($n\times p$) and $Z$ ($n\times q$) are the known **design matrices** of the fixed and the random effects; $\boldsymbol{\beta}$ is the unknown vector of fixed effects; $\boldsymbol{u}$ is the unknown vector of random effects; and $\boldsymbol{\varepsilon}$ is the vector of random errors. For the random intercept model of the beach data, $\boldsymbol{\beta}=(\beta_0,\beta_1)^{\mathsf T}$, $X$ has a column of ones and the column of NAP values, $\boldsymbol{u}=(\tau_1,\dots,\tau_9)^{\mathsf T}$, and column $j$ of $Z$ is the indicator of beach $j$.

The usual assumptions are
- $\mathbb{E}\boldsymbol{u}=\boldsymbol{0}$ and $\mathbb{E}\boldsymbol{\varepsilon}=\boldsymbol{0}$;
- $\operatorname{Cov}(\boldsymbol{u})=G$, $\operatorname{Cov}(\boldsymbol{\varepsilon})=R$, and $\operatorname{Cov}(\boldsymbol{u},\boldsymbol{\varepsilon})=O$.

They imply

$$
\mathbb{E}(\boldsymbol{y}\mid\boldsymbol{\beta},G,R)=X\boldsymbol{\beta},\qquad\operatorname{Cov}(\boldsymbol{y}\mid\boldsymbol{\beta},G,R)=ZGZ^{\mathsf T}+R=\Sigma_y.
$$
Common additional assumptions are $R=\sigma_\mathrm{e}^2I_n$; $G=\operatorname{diag}(\sigma_{\tau_1}^2,\dots,\sigma_{\tau_q}^2)$, or $G=\sigma_\tau^2I_q$ when there is a single source of random variation; and normality of $\boldsymbol{u}$ and $\boldsymbol{\varepsilon}$. Integrating out $\boldsymbol{u}$ thus gives a linear regression with the structured error covariance $\Sigma_y$, a case of [3.7.12](/3.7.12) §12.10.2.

*Alternative formulation.* Concatenating the fixed and random effects into one vector,

$$
\boldsymbol{y}=\tilde X\tilde{\boldsymbol{\beta}}+\boldsymbol{\varepsilon},\qquad\tilde X=\begin{bmatrix}X&Z\end{bmatrix}\ (n\times(p+q)),\qquad\tilde{\boldsymbol{\beta}}=\begin{bmatrix}\boldsymbol{\beta}\\\boldsymbol{u}\end{bmatrix},
$$
the model is an ordinary linear regression in $\tilde{\boldsymbol{\beta}}$; what distinguishes the random effects is only their prior.

### 13.3.3. The Bayesian Formulation

Assume $\boldsymbol{y}\mid\tilde{\boldsymbol{\beta}},R\sim\mathcal{N}_n(\tilde X\tilde{\boldsymbol{\beta}},R)$. A Bayesian analysis assigns prior distributions to $\tilde{\boldsymbol{\beta}}$ and $R$, treating the components $\boldsymbol{\beta}$ and $\boldsymbol{u}$ separately:

$$
\boldsymbol{\beta}\sim\mathcal{N}_p(\boldsymbol{b},B)\quad\text{and}\quad\boldsymbol{u}\sim\mathcal{N}_q(\boldsymbol{0},G),\qquad\text{independently}.
$$
For the fixed effects we usually fix $\boldsymbol{b}$ and $B$, or use a non-informative prior; for the random effects we put a prior on $G$, a **hyperprior** in the sense of [3.7.6](/3.7.6).

**Definition 13.3.2 (Hierarchical Linear Model)** A linear regression $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta}+Z\boldsymbol{u},R)$ in which the coefficients $\boldsymbol{u}$ have a prior $\mathcal{N}_q(\boldsymbol{0},G)$ whose covariance matrix $G$ is itself unknown and given a prior is a **hierarchical linear model**. It is also called a mixed-effect model or a multilevel model.

The roles of the hyperparameters differ: those of the prior for the fixed effects ($\boldsymbol{b},B$) are usually not of interest, whereas those of the random effects ($G$) usually are, since they describe the population of groups. There are no closed-form posteriors, and inference is by simulation (§13.5).

**Example 13.3.1 (Beach Richness, Random Intercept)** In Stan the random intercept model reads:

```r
stan_model1 <- "
data {
  int<lower=1> n;
  int<lower=1> n_beach;
  real y[n];                 // richness
  real X[n];                 // NAP
  int beach[n];
}
parameters {
  real<lower=0> sigma_e;
  real beta0;
  real beta1;
  real<lower=0> sigma_tau;
  real tau[n_beach];
}
model {
  sigma_e ~ cauchy(0, 1);
  sigma_tau ~ cauchy(0, 1);
  tau ~ normal(0, sigma_tau);
  for (i in 1:n) y[i] ~ normal(beta0 + X[i] * beta1 + tau[beach[i]], sigma_e);
}
"
```

The posterior medians are $\sigma_\mathrm{e}=3.00$ ($95\%$ interval $[2.52,3.95]$), $\beta_0=6.46$ ($[3.97,8.79]$), $\beta_1=-2.41$ ($[-3.54,-1.53]$) and $\sigma_\tau=2.98$ ($[1.54,5.55]$), close to the REML estimates; NAP has a clearly negative effect on richness. These numbers come from a run of a variant that also gave the scalars $\beta_0$ and $\beta_1$ "hierarchical" priors $\mathcal{N}(\mu_{\beta_0},\sigma_{\beta_0}^2)$ and $\mathcal{N}(\mu_{\beta_1},\sigma_{\beta_1}^2)$ with unknown means and half-Cauchy scales. That variant is a mistake worth recognizing: a population distribution informed by a single draw cannot be estimated, its hyperparameters are not identified by the data, and the sampler showed it ($\hat R$ up to $1.12$, effective sample sizes below $100$ for some parameters). A population distribution needs several exchangeable members; scalar fixed effects get a flat or weakly informative prior, as in the code above.

:::

### 13.3.4. Example: Maize Seedlings

**Example 13.3.2 (Seedling Weight)** Researchers compared the dry weight of maize seedlings of two genotypes, A and B (data of D. Nettleton). For each genotype, nine seeds were planted in each of four trays; the eight trays were randomly positioned in a growth chamber. Three weeks after the emergence of the first seedling, the emerged seedlings were harvested from each tray and weighed after drying. Not all seeds emerged: there are $29$ seedlings of genotype A (trays 1–4 with $5,9,6,9$ seedlings) and $27$ of genotype B (trays 5–8 with $6,7,6,8$), with weights from $6$ to $24$ (mean $13.9$). The weights cluster visibly by tray.

Let $y_{gts}$ be the weight of seedling $s=1,\dots,n_{gt}$ in tray $t=1,\dots,4$ of genotype $g=1,2$. The tray is the experimental unit to which the genotype is applied, the seedling a subsample, so tray effects must be in the model:

$$
y_{gts}=\gamma_g+\tau_{gt}+\varepsilon_{gts},\qquad\tau_{gt}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\tau^2),\qquad \varepsilon_{gts}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\mathrm{e}^2)\ \text{independently}.
$$
The quantity of interest is the difference in mean seedling weight, $\gamma_2-\gamma_1$. In matrix form $\boldsymbol{y}=X\boldsymbol{\beta}+Z\boldsymbol{u}+\boldsymbol{\varepsilon}$, where $X$ has two columns, all ones (coefficient $\gamma_1$) and the indicator of genotype B (coefficient $\gamma_2-\gamma_1$), and $Z$ has eight columns, the indicators of the trays (coefficients $\tau_{11},\tau_{12},\dots,\tau_{24}$), with $\boldsymbol{u}\sim\mathcal{N}_8(\boldsymbol{0},\sigma_\tau^2I)$ and independently $\boldsymbol{\varepsilon}\sim\mathcal{N}_n(\boldsymbol{0},\sigma_\mathrm{e}^2I)$.

Assume that the missing-data mechanism (non-emergence) is ignorable. For programming it is convenient to index seedlings $s=1,\dots,n$, with genotype $g[s]\in\{1,2\}$ and a unique tray id $t[s]\in\{1,\dots,8\}$:

$$
y_s=\gamma_{g[s]}+\tau_{t[s]}+\varepsilon_s,\qquad \varepsilon_s\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\mathrm{e}^2),\qquad\tau_t\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\tau^2),
$$
with the prior

$$
p(\gamma_1,\gamma_2,\sigma_\mathrm{e},\sigma_\tau)\propto\frac{1}{1+\sigma_\mathrm{e}^2}\boldsymbol{1}\{\sigma_\mathrm{e}>0\}\,\frac{1}{1+\sigma_\tau^2}\boldsymbol{1}\{\sigma_\tau>0\},
$$
flat on the genotype means and independent half-Cauchy on the standard deviations. The difference $\delta=\gamma_2-\gamma_1$ is computed in a `generated quantities` block, so that a draw of $\delta$ comes with each posterior draw:

```r
stan_model2 <- "
data {
  int<lower=1> n;
  int<lower=1> n_genotypes;
  int<lower=1> n_trays;
  real y[n];
  int genotype[n];
  int tray[n];
}
parameters {
  real gamma[n_genotypes];   // flat prior
  real tau[n_trays];
  real<lower=0> sigma_e;
  real<lower=0> sigma_tau;
}
model {
  sigma_e ~ cauchy(0, 1);
  sigma_tau ~ cauchy(0, 1);
  tau ~ normal(0, sigma_tau);
  for (i in 1:n) y[i] ~ normal(gamma[genotype[i]] + tau[tray[i]], sigma_e);
}
generated quantities {
  real delta;
  delta = gamma[2] - gamma[1];
}
"
```

| | mean | sd | 2.5% | median | 97.5% |
|---|---|---|---|---|---|
| $\gamma_1$ | 15.24 | 1.89 | 11.49 | 15.25 | 19.06 |
| $\gamma_2$ | 11.64 | 1.92 | 7.80 | 11.67 | 15.41 |
| $\sigma_\mathrm{e}$ | 1.90 | 0.19 | 1.57 | 1.88 | 2.32 |
| $\sigma_\tau$ | 3.56 | 1.20 | 2.00 | 3.32 | 6.59 |
| $\delta$ | $-3.60$ | 2.75 | $-9.32$ | $-3.59$ | 1.74 |

(all $\hat R=1.00$, effective sample sizes above $1300$). The tray-to-tray standard deviation is larger than the seedling-to-seedling one, so a comparison that ignored the trays and treated the $56$ seedlings as independent replicates would be badly overconfident.

*Posterior probability of a difference.* The posterior probability that genotype B has the greater mean weight is

$$
\mathbb{P}(\gamma_2>\gamma_1\mid\boldsymbol{y})=\mathbb{P}(\delta>0\mid\boldsymbol{y})=\mathbb{E}\big[\boldsymbol{1}\{\delta>0\}\bigm|\boldsymbol{y}\big].
$$
If $\delta^{(1)},\dots,\delta^{(M)}$ are MCMC draws from $p(\delta\mid\boldsymbol{y})$, then by the ergodic theorem

$$
\frac1M\sum_{m=1}^M\boldsymbol{1}\{\delta^{(m)}>0\}\xrightarrow{\text{a.s.}}\mathbb{P}(\gamma_2>\gamma_1\mid\boldsymbol{y}),
$$
and, under the conditions of the Markov chain central limit theorem, the estimate is approximately normal with mean $\mathbb{P}(\gamma_2>\gamma_1\mid\boldsymbol{y})=:q$ and variance $q(1-q)/M_{\mathrm{eff}}$, where $M_{\mathrm{eff}}$ is the **effective sample size** of the indicator chain; for independent draws $M_{\mathrm{eff}}=M$. The histogram of the $4000$ draws of $\delta$ has most of its mass below $0$, and about $10\%$ above it: the data favor a heavier genotype A, but with eight trays they do not establish it.

*Prediction.* Does this generalize to other seedlings of the two genotypes? Let $\tilde y_A$ and $\tilde y_B$ be future seedling weights of genotypes A and B grown on the same tray, and $\tilde\delta=\tilde y_B-\tilde y_A$. On a common tray the tray effect cancels, and if $\tilde y_A,\tilde y_B$ are independent given $\gamma_1,\gamma_2,\sigma_\mathrm{e}$,

$$
\tilde\delta\mid\gamma_1,\gamma_2,\sigma_\mathrm{e}\sim\mathcal{N}(\gamma_2-\gamma_1,2\sigma_\mathrm{e}^2),\qquad p(\tilde\delta\mid\boldsymbol{y})=\int\mathcal{N}(\tilde\delta\mid\gamma_2-\gamma_1,2\sigma_\mathrm{e}^2)\,p(\gamma_1,\gamma_2,\sigma_\mathrm{e}\mid\boldsymbol{y})\,\mathrm{d}\gamma_1\,\mathrm{d}\gamma_2\,\mathrm{d}\sigma_\mathrm{e}.
$$
By sampling: for each posterior draw $m$, draw $\tilde\delta^{(m)}\sim\mathcal{N}(\delta^{(m)},2\sigma_\mathrm{e}^{(m)2})$, and estimate $\mathbb{P}(\tilde y_B>\tilde y_A\mid\boldsymbol{y})$ by the fraction of positive $\tilde\delta^{(m)}$. If instead the two seedlings grow on two new trays, each gets a new tray effect from the population, and $\tilde\delta^{(m)}\sim\mathcal{N}\big(\delta^{(m)},2\sigma_\mathrm{e}^{(m)2}+2\sigma_\tau^{(m)2}\big)$: the distinction between existing and new groups of [3.7.6](/3.7.6) §6.6.6.

## 13.4. The Random Intercept and Slope Model

### 13.4.1. The Model

For the beach data it is reasonable to treat the beaches as exchangeable in both intercept and slope and to put a joint distribution on the pair.

**Definition 13.4.1 (Random Intercept and Slope Model)** The **random intercept and slope model** for observation $s$ in group $b$ is

$$
y_{bs}\overset{\text{ind}}{\sim}\mathcal{N}(\beta_{b,0}+x_{bs}\beta_{b,1},\sigma^2),\qquad\boldsymbol{\beta}_b=(\beta_{b,0},\beta_{b,1})^{\mathsf T}\overset{\text{iid}}{\sim}\mathcal{N}_2(\boldsymbol{\mu}_\beta,\Sigma_\beta),
$$
with parameters $\sigma^2$, $\boldsymbol{\mu}_\beta$ and $\Sigma_\beta$ to be estimated.

For the beach data, $y_{bs}$ is the richness and $x_{bs}$ the NAP at site $s$ of beach $b$. The residual variance $\sigma^2$ is common to all beaches (relaxed in §13.4.5). Writing $\Sigma_\beta$ with standard deviations $\sigma_{\beta_0},\sigma_{\beta_1}$ and correlation $\rho_{01}$, the REML estimates are $\hat{\boldsymbol{\mu}}_\beta=(6.59,-2.83)$, $\hat\sigma_{\beta_0}=3.55$, $\hat\sigma_{\beta_1}=1.71$, $\hat\sigma_\mathrm{e}=2.70$ and $\hat\rho_{01}=-0.99$. A correlation estimate at the boundary $-1$ is a warning sign: with nine groups the data barely inform a correlation, and REML puts the estimate where the likelihood happens to peak.

The correlation determines what the family of lines looks like. With $\rho>0$, groups with high intercepts also have steep slopes and the lines fan out; with $\rho<0$, high intercepts go with small slopes and the lines converge; with $\rho=0$ the slopes vary independently of the intercepts.

![Regression lines for 15 simulated groups (top) and their intercepts against their slopes (bottom), the population line and its coefficients in black: simple regression, random intercept model, and random intercept and slope model with positive, negative and zero correlation between intercepts and slopes.](./plots/model_overview.py)

The full Bayesian model adds a prior

$$
p(\sigma,\boldsymbol{\mu}_\beta,\Sigma_\beta)=p(\sigma)\,p(\boldsymbol{\mu}_\beta)\,p(\Sigma_\beta),\qquad\text{for example}\quad p(\sigma)\propto\frac{1}{1+\sigma^2}\boldsymbol{1}\{\sigma>0\},\quad p(\boldsymbol{\mu}_\beta)\propto1,
$$
and the question is the prior for the covariance matrix $\Sigma_\beta$.

### 13.4.2. The Inverse-Wishart Prior and Its Problems

The natural conjugate prior for a $d\times d$ covariance matrix is the **inverse-Wishart distribution** $\mathrm{Inv}\text{-}W_d(\nu,S)$ of [3.7.3](/3.7.3) (Definition 3.6.1, scale-matrix convention), with density

$$
p(\Sigma)\propto(\det\Sigma)^{-(\nu+d+1)/2}\exp\Big(-\frac12\operatorname{tr}(S\Sigma^{-1})\Big),\qquad\nu>d-1,
$$
$S$ positive definite, and mean $\mathbb{E}\Sigma=S/(\nu-d-1)$ for $\nu>d+1$. Gelman et al. write the same distribution as $\mathrm{Inv}\text{-}\mathrm{Wishart}_\nu(S^{-1})$. Two special cases are popular:

- if $\nu=d+1$ and $S$ is diagonal, each correlation in $\Sigma$ has a uniform marginal prior on $(-1,1)$;
- the Jeffreys prior $p(\Sigma)\propto(\det\Sigma)^{-(d+1)/2}$ is the limit $\nu\to0$, $S\to O$.

**Proposition 13.4.1** If $\Sigma\sim\mathrm{Inv}\text{-}W_d(\nu,S)$, then each diagonal element has the inverse-gamma distribution

$$
\Sigma_{ii}\sim\mathrm{Inv}\text{-}\Gamma\Big(\frac{\nu-d+1}{2},\frac{S_{ii}}{2}\Big).
$$
In particular, for $\nu=d+1$ and $S=I_d$ (marginally uniform correlations), $\Sigma_{ii}\sim\mathrm{Inv}\text{-}\Gamma(1,\frac12)$.

**Proof** A principal submatrix of an inverse-Wishart matrix is inverse-Wishart: if $\Sigma\sim\mathrm{Inv}\text{-}W_d(\nu,S)$ and $\Sigma_{11}$ is a $k\times k$ principal block, then $\Sigma_{11}\sim\mathrm{Inv}\text{-}W_k(\nu-d+k,S_{11})$ (this follows from the Bartlett decomposition, or from the fact that $(\Sigma_{11})^{-1}$ is a Schur complement of $\Sigma^{-1}\sim W_d(\nu,S^{-1})$, which is $W_k(\nu-d+k,S_{11}^{-1})$). For $k=1$ and the relation $\mathrm{Inv}\text{-}W_1(\nu',\psi)=\mathrm{Inv}\text{-}\Gamma(\nu'/2,\psi/2)$ of [3.7.3](/3.7.3) this gives the claim. $\square$

This exposes the problems of the inverse-Wishart prior:

- although the correlations are marginally uniform, they are not independent of the variances (the diagonal elements of $\Sigma$) a priori: large absolute correlations go with large variances;
- the inverse-gamma distribution has a region near zero of extremely low density, which causes a strong bias toward larger values when the true variances are small;
- through the dependence, this in turn shrinks the correlations toward zero.

A single degrees-of-freedom parameter $\nu$ controls the uncertainty of all variances and correlations at once, so the prior cannot be noninformative on the correlations and at the same time allow a wide range of uncertainty on the variances.

### 13.4.3. Separating Standard Deviations and Correlations

The remedy (Barnard, McCulloch and Meng 2000) is to decompose

$$
\Sigma=\operatorname{diag}(\boldsymbol{\sigma})\,\Omega\,\operatorname{diag}(\boldsymbol{\sigma}),
$$
where $\boldsymbol{\sigma}$ is the vector of standard deviations and $\Omega$ is a correlation matrix, and to give $\boldsymbol{\sigma}$ and $\Omega$ independent priors. The standard deviations can then get any prior appropriate for scale parameters, for example $\sigma_i\overset{\text{iid}}{\sim}\mathrm{Cauchy}^+(0,1)$, and the correlation matrix a prior of its own. The standard choice for $\Omega$ is the **LKJ distribution** (Lewandowski, Kurowicka and Joe 2009) of [3.7.4](/3.7.4) (Definition 4.2.4),

$$
p(\Omega)\propto(\det\Omega)^{\eta-1},\qquad\eta>0,
$$
on $d\times d$ correlation matrices:

- for $\eta=1$ the density is uniform over correlation matrices;
- for $\eta>1$ the identity matrix is the mode, with a sharper peak for larger $\eta$;
- for $\eta<1$ the density has a trough at the identity matrix.

Each off-diagonal element $\omega$ has the marginal distribution $\frac{1+\omega}{2}\sim\mathrm{Beta}\big(\eta-1+\frac d2,\eta-1+\frac d2\big)$. For $d=2$ and $\eta=1$ this is the uniform distribution on $(-1,1)$; for larger $d$, even $\eta=1$ concentrates the individual correlations toward $0$, since a matrix with many large correlations is unlikely to be positive definite.

![Marginal prior density of one correlation under the LKJ(η) prior for 2 × 2 (left) and 5 × 5 (right) correlation matrices, for several values of the shape parameter η.](./plots/lkj_marginal.py)

### 13.4.4. Example: Beach Richness with Random Intercepts and Slopes

**Example 13.4.1** With half-Cauchy priors on $\sigma$ and on the two standard deviations in $\boldsymbol{\sigma}_\beta$, a flat prior on $\boldsymbol{\mu}_\beta$ and $\Omega\sim\mathrm{LKJ}(1)$:

```r
stan_model3 <- "
data {
  int<lower=1> n;
  int<lower=1> n_beach;
  real y[n];                 // richness
  matrix[n, 2] X;            // intercept and NAP
  int beach[n];
}
parameters {
  real<lower=0> sigma_e;
  vector[2] beta[n_beach];
  vector[2] mu_beta;
  vector<lower=0>[2] sigma_beta;
  corr_matrix[2] Omega;
}
model {
  sigma_e ~ cauchy(0, 1);
  sigma_beta ~ cauchy(0, 1);
  Omega ~ lkj_corr(1.0);
  beta ~ multi_normal(mu_beta, diag_matrix(sigma_beta) * Omega * diag_matrix(sigma_beta));
  for (i in 1:n) y[i] ~ normal(X[i] * beta[beach[i]], sigma_e);
}
"
r3 <- sampling(stan_model(model_code = stan_model3),
               data = list(n = nrow(d), n_beach = max(d$Beach), y = d$Richness,
                           X = cbind(1, d$NAP), beach = d$Beach))
```

| | median | 2.5% | 97.5% |
|---|---|---|---|
| $\sigma_\mathrm{e}$ | 2.72 | 2.09 | 3.61 |
| $\mu_{\beta_0}$ | 6.69 | 4.14 | 9.10 |
| $\mu_{\beta_1}$ | $-2.72$ | $-4.18$ | $-1.43$ |
| $\sigma_{\beta_0}$ | 3.18 | 1.81 | 5.75 |
| $\sigma_{\beta_1}$ | 1.30 | 0.28 | 3.05 |
| $\rho_{01}$ | $-0.68$ | $-0.98$ | 0.31 |

The population line agrees with the REML fit, but the correlation, which REML put at $-0.99$, has a posterior median of $-0.68$ and a $95\%$ interval reaching into positive values: the posterior states honestly that nine beaches say little about it. The beach-specific slopes are shrunk toward $-2.7$; the steepest belong to beaches 5 (median $-4.90$) and 2 ($-4.01$), the beaches with the largest intercepts ($10.4$ and $12.2$), which produces the negative correlation. In the fitted lines, the beaches with high richness at low NAP lose species fastest as NAP increases.

:::

### 13.4.5. Varying Variances

The residuals of beaches 2 and 5 are much larger than those of the others. A natural extension lets each group have its own residual standard deviation, again with a hierarchical prior:

$$
y_{bs}\overset{\text{ind}}{\sim}\mathcal{N}(\beta_{b,0}+x_{bs}\beta_{b,1},\sigma_b^2),\qquad\boldsymbol{\beta}_b\overset{\text{iid}}{\sim}\mathcal{N}_2(\boldsymbol{\mu}_\beta,\Sigma_\beta),\qquad\sigma_b\overset{\text{iid}}{\sim}\mathrm{LN}(\mu_\sigma,\tau_\sigma^2),
$$
with the prior $p(\mu_\sigma,\tau_\sigma,\boldsymbol{\mu}_\beta,\Sigma_\beta)=p(\mu_\sigma)p(\tau_\sigma)p(\boldsymbol{\mu}_\beta)p(\Sigma_\beta)$, where $p(\mu_\sigma)\propto1$, $p(\tau_\sigma)\propto\frac{1}{1+\tau_\sigma^2}\boldsymbol{1}\{\tau_\sigma>0\}$, $p(\boldsymbol{\mu}_\beta)\propto1$, and $\Sigma_\beta$ as before. Here $\mu_\sigma$ and $\tau_\sigma$ are the mean and standard deviation of $\log\sigma_b$.

**Example 13.4.2** For the beach data the posterior medians of the nine residual standard deviations are $1.84,\ 4.67,\ 1.02,\ 0.58,\ 6.24,\ 0.85,\ 0.84,\ 1.17,\ 3.27$, with $\tau_\sigma=0.95$ ($[0.54,1.82]$): the residual variability really differs between beaches, by a factor of about ten between beaches 5 and 4. The other parameters change markedly:

| | common $\sigma$ | varying $\sigma_b$ |
|---|---|---|
| $\mu_{\beta_0}$ | 6.69 $[4.14,9.10]$ | 5.72 $[3.53,8.29]$ |
| $\mu_{\beta_1}$ | $-2.72$ $[-4.18,-1.43]$ | $-1.60$ $[-2.45,-1.07]$ |
| $\sigma_{\beta_0}$ | 3.18 $[1.81,5.75]$ | 2.74 $[0.69,5.27]$ |
| $\sigma_{\beta_1}$ | 1.30 $[0.28,3.05]$ | 0.29 $[0.05,1.11]$ |
| $\rho_{01}$ | $-0.68$ $[-0.98,0.31]$ | $-0.29$ $[-0.98,0.90]$ |

With a common residual variance, the noisy beaches 2 and 5 are fitted as well as the quiet ones, and their steep slopes create the apparent slope variation and the negative correlation. With their own large $\sigma_b$, their observations get less weight; the slope standard deviation drops to $0.29$, all nine slope medians lie between $-1.70$ and $-1.41$, and the correlation is essentially undetermined. The conclusions about the variation among beaches depend on the model for the residual variance, which should therefore be checked ([3.7.7](/3.7.7)) and compared ([3.7.8](/3.7.8)).

:::

## 13.5. Notes on Simulation

### 13.5.1. Why Hierarchical?

Recall the normal hierarchical model of [3.7.6](/3.7.6),

$$
y_{ij}\mid\theta,\sigma^2\sim\mathcal{N}(\theta_j,\sigma^2),\qquad\theta_j\mid\mu,\tau^2\sim\mathcal{N}(\mu,\tau^2).
$$
Integrating out the $\theta_j$ gives the equivalent model $\boldsymbol{y}\mid\mu,\Sigma_y\sim\mathcal{N}(\mu\boldsymbol{1},\Sigma_y)$ with

$$
\operatorname{Var}(y_i)=\sigma^2+\tau^2,\qquad\operatorname{Cov}(y_{i_1},y_{i_2})=\begin{cases}\rho(\sigma^2+\tau^2),&i_1,i_2\text{ in the same group},\\0,&\text{otherwise},\end{cases}\qquad\rho=\frac{\tau^2}{\sigma^2+\tau^2}.
$$
In this framework $\rho$ is the **intraclass correlation coefficient** ([3.8.5, Definition 5.3.4](/3.8.5#def-5.3.4)). Within a group of four, $\Sigma_y$ is the equal-correlation (compound symmetry) structure

$$
(\sigma^2+\tau^2)\begin{bmatrix}1&\rho&\rho&\rho\\\rho&1&\rho&\rho\\\rho&\rho&1&\rho\\\rho&\rho&\rho&1\end{bmatrix}
$$
of [3.7.12](/3.7.12) §12.10.2. The same model can thus be written as a regression with a parametric error covariance or as a hierarchical model. The hierarchical form is usually preferred: it is easier to formulate, understand and extend (to more levels, varying slopes, non-normal data), and it often simplifies simulation, since all conditional distributions are simple. Introducing the group effects as extra unknowns is an instance of the auxiliary-variable idea also behind data augmentation.

### 13.5.2. Fitting Hierarchical Linear Models

Exact distributional results for these models do not exist, and Monte Carlo methods are required. The usual approach is some form of **Gibbs sampler**, cycling between the regression parameters $\tilde{\boldsymbol{\beta}}=(\boldsymbol{\beta}^{\mathsf T},\boldsymbol{u}^{\mathsf T})^{\mathsf T}$ and the variance parameters ([3.7.10](/3.7.10)). Given the variances, $\tilde{\boldsymbol{\beta}}$ has a normal conditional posterior (Theorem 12.3.1 of [3.7.12](/3.7.12), with the prior covariance $\operatorname{diag}(B,G)$), and there are several ways to draw it.

| Strategy | What is drawn | Pros and cons |
|---|---|---|
| All-at-once Gibbs | all of $\tilde{\boldsymbol{\beta}}$ jointly given $\boldsymbol{y}$ and the variances | simple in theory; for large problems the dimension $p+q$ is huge and each draw expensive |
| Scalar Gibbs | each coefficient separately | each draw is cheap, but the chain mixes slowly when coefficients are correlated a posteriori |
| Blocking Gibbs | blocks of coefficients (for example $\boldsymbol{\beta}$, then the random effects of each group) | a **blocked Gibbs sampler**: avoids the dimensionality problem and mixes faster than scalar Gibbs |

The variance parameters need equal care. In the model

$$
y_j\sim\mathcal{N}(\theta_j,\sigma_j^2),\qquad\theta_j\sim\mathcal{N}(\mu,\tau^2),\qquad j=1,\dots,J,
$$
the Gibbs sampler can get stuck when $\tau$ is near zero: given $\tau$ small, the $\theta_j$ are drawn close to $\mu$; given $\theta_j$ close together, $\tau$ is drawn small. The chain leaves this region only slowly.

**Definition 13.5.1 (Non-centered Parametrization)** The **non-centered parametrization** of the normal hierarchical model writes the group parameters as $\theta_j=\mu+\tau\eta_j$:

$$
y_j\sim\mathcal{N}(\mu+\tau\eta_j,\sigma_j^2),\qquad\eta_j\overset{\text{iid}}{\sim}\mathcal{N}(0,1),\qquad j=1,\dots,J.
$$

The model is the same, but the $\eta_j$ are independent of $\tau$ a priori, so the conditional distribution of $\tau$ no longer collapses when the $\theta_j$ are close; the sampler moves freely through small values of $\tau$. The non-centered form works better when the data are weakly informative about each group (large $\sigma_j$ relative to $\tau$), the centered form when they are strongly informative; Hamiltonian Monte Carlo in Stan benefits in the same way, since the centered posterior of $(\theta,\log\tau)$ has a funnel shape that is hard to explore. A related but different device is *parameter expansion* (Liu, Rubin and Wu 1998): one adds a redundant multiplicative parameter, $\theta_j=\mu+\alpha\xi_j$ with $\xi_j\sim\mathcal{N}(0,\tau_\xi^2)$, so that $\tau=\lvert\alpha\rvert\tau_\xi$ is identified while $\alpha$ and $\tau_\xi$ separately are not; the Gibbs sampler in the expanded model, which updates $\alpha$ for all groups at once, mixes much faster, and the redundant parametrization also suggests the half-$t$ family of priors for $\tau$.

## 13.6. Nonparametric Regression via Gaussian Processes

### 13.6.1. Gaussian Processes

In many applications we want to explore relations beyond linearity between the response and a vector of continuous features,

$$
y=f(\boldsymbol{x})+\varepsilon,\qquad\varepsilon\sim\mathcal{N}(0,\sigma^2),
$$
which is **nonparametric regression** ([3.6.14](/3.6.14)). From the Bayesian point of view we need a prior distribution on the space of all "reasonable" functions $f$. A particularly attractive one is the Gaussian process prior.

**Definition 13.6.1 (Gaussian Process)** A random function $f(\boldsymbol{x})$ on $\mathbb{R}^p$ is a **Gaussian process** with mean $0$ and covariance kernel $K$, written $f\sim\mathrm{GP}(0,K)$, if for any finite set of points $\boldsymbol{x}_1,\dots,\boldsymbol{x}_n\in\mathbb{R}^p$

$$
\big(f(\boldsymbol{x}_1),\dots,f(\boldsymbol{x}_n)\big)^{\mathsf T}\sim\mathcal{N}_n(\boldsymbol{0},K_n),\qquad(K_n)_{ij}=K(\boldsymbol{x}_i,\boldsymbol{x}_j).
$$

For this to define a distribution, every $K_n$ must be positive semidefinite, that is, $K$ must be a **positive definite kernel** ([3.4.6, Definition 6.3.1](/3.4.6#def-6.3.1)), symmetric with $K(\boldsymbol{x},\boldsymbol{x}')=\langle\phi(\boldsymbol{x}),\phi(\boldsymbol{x}')\rangle$ for some feature map $\phi$. The kernel quantifies the similarity of two inputs: points with a large $K(\boldsymbol{x},\boldsymbol{x}')$ have strongly correlated function values. For example, $\phi(x_1,x_2)=(x_1^2,x_2^2,\sqrt2x_1x_2)^{\mathsf T}$ gives $K(\boldsymbol{x},\boldsymbol{x}')=(\boldsymbol{x}^{\mathsf T}\boldsymbol{x}')^2$. Common kernels, with $\gamma>0$:

| Kernel | $K(\boldsymbol{x},\boldsymbol{x}')$ |
|---|---|
| polynomial | $(1+\boldsymbol{x}^{\mathsf T}\boldsymbol{x}')^d$ |
| Gaussian | $\exp(-\gamma\|\boldsymbol{x}-\boldsymbol{x}'\|^2)$ |
| Ornstein–Uhlenbeck | $\exp(-\gamma\|\boldsymbol{x}-\boldsymbol{x}'\|)$ |
| rational quadratic | $(1+\gamma\|\boldsymbol{x}-\boldsymbol{x}'\|^2)^{-\alpha}$, $\alpha>0$ |

The last three have $K(\boldsymbol{x},\boldsymbol{x})=1$, so that $K_n$ is a correlation matrix. The parameter $\gamma$ sets the length scale: a large $\gamma$ makes nearby function values nearly independent and the sample paths rough, a small $\gamma$ makes them smooth. The Gaussian kernel gives infinitely differentiable paths, the Ornstein–Uhlenbeck kernel continuous but nowhere differentiable ones (in one dimension, the stationary Ornstein–Uhlenbeck process).

### 13.6.2. The Kernel Regression Model

Assume $K(\boldsymbol{x},\boldsymbol{x})=1$ and

$$
y=\beta_1f(\boldsymbol{x})+\varepsilon,\qquad f\sim\mathrm{GP}(0,K),\qquad\varepsilon\sim\mathcal{N}(0,\sigma^2),
$$
so that $\beta_1$ is the amplitude of the signal and $\sigma$ the noise level. With $\boldsymbol{f}=(f(\boldsymbol{x}_1),\dots,f(\boldsymbol{x}_n))^{\mathsf T}$,

$$
\boldsymbol{f}\sim\mathcal{N}_n(\boldsymbol{0},K_n),\qquad\boldsymbol{y}\mid\boldsymbol{f},\beta_1,\sigma^2\sim\mathcal{N}_n(\beta_1\boldsymbol{f},\sigma^2I_n),
$$
and $(\beta_1,\sigma^2)$ gets the normal-inverse-$\chi^2$ prior with mean $0$, that is, $\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_0,s_0^2)$ and $\beta_1\mid\sigma^2\sim\mathcal{N}(0,\sigma^2/\kappa_0)$. Given $\beta_1$ and $\sigma^2$, the vector $(\boldsymbol{f},\boldsymbol{y})$ is jointly normal,

$$
\begin{bmatrix}\boldsymbol{f}\\\boldsymbol{y}\end{bmatrix}\Bigm|\beta_1,\sigma^2\sim\mathcal{N}_{2n}\left(\boldsymbol{0},\begin{bmatrix}K_n&\beta_1K_n\\\beta_1K_n&\sigma^2I_n+\beta_1^2K_n\end{bmatrix}\right),
$$
which gives the simple marginal distribution

$$
\boldsymbol{y}\mid\beta_1,\sigma^2\sim\mathcal{N}_n(\boldsymbol{0},\sigma^2I_n+\beta_1^2K_n).
$$
This is a hierarchical linear model in the sense of §13.3: $\boldsymbol{f}$ plays the role of the random effects, with one "group" per observation and the correlation between groups given by the kernel.

### 13.6.3. Inference

*Method 1.* We work with the marginal likelihood. From the marginal distribution,

$$
\log p(\boldsymbol{y}\mid\beta_1,\sigma^2)=-\frac12\boldsymbol{y}^{\mathsf T}(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y}-\frac12\log\det(\sigma^2I_n+\beta_1^2K_n)-\frac n2\log(2\pi).
$$
Decompose $K_n=UDU^{\mathsf T}$ with $U$ orthogonal and $D=\operatorname{diag}(d_1,\dots,d_n)$, and let $\tilde{\boldsymbol{y}}=U^{\mathsf T}\boldsymbol{y}$. Since $\sigma^2I_n+\beta_1^2K_n=U(\sigma^2I_n+\beta_1^2D)U^{\mathsf T}$,

$$
\log p(\boldsymbol{y}\mid\beta_1,\sigma^2)=-\frac12\sum_{i=1}^n\frac{\tilde y_i^2}{\sigma^2+\beta_1^2d_i}-\frac12\sum_{i=1}^n\log(\sigma^2+\beta_1^2d_i)-\frac n2\log(2\pi).
$$
After one eigendecomposition, costing $O(n^3)$, each evaluation costs only $O(n)$, so the two-dimensional posterior $p(\beta_1,\sigma^2\mid\boldsymbol{y})\propto p(\beta_1,\sigma^2)p(\boldsymbol{y}\mid\beta_1,\sigma^2)$ can be computed on a grid or sampled by Metropolis–Hastings; a kernel parameter such as $\gamma$ can be added as a third dimension, with a new decomposition for each value.

*Method 2.* Gibbs sampling with $\boldsymbol{f}$. Keep $\boldsymbol{f}$ as an unknown and alternate between two conditionals. Given $\boldsymbol{f}$, the model for $\boldsymbol{y}$ is a regression through the origin on the single covariate $\boldsymbol{f}$, and

$$
p(\beta_1,\sigma^2\mid\boldsymbol{y},\boldsymbol{f})\propto(\sigma^2)^{-(n+1+\nu_0)/2-1}\exp\Big(-\frac{\beta_1^2(\|\boldsymbol{f}\|^2+\kappa_0)-2\beta_1\boldsymbol{y}^{\mathsf T}\boldsymbol{f}+\|\boldsymbol{y}\|^2+\nu_0s_0^2}{2\sigma^2}\Big),
$$
so that, completing the square in $\beta_1$ (Theorem 12.3.1 of [3.7.12](/3.7.12) with $k=1$),

$$
\sigma^2\mid\boldsymbol{y},\boldsymbol{f}\sim\mathrm{Inv}\text{-}\chi^2(\nu_n,s_n^2),\quad\nu_n=\nu_0+n,\quad\nu_ns_n^2=\nu_0s_0^2+\|\boldsymbol{y}\|^2-\frac{(\boldsymbol{y}^{\mathsf T}\boldsymbol{f})^2}{\|\boldsymbol{f}\|^2+\kappa_0};\qquad\beta_1\mid\sigma^2,\boldsymbol{y},\boldsymbol{f}\sim\mathcal{N}\Big(\frac{\boldsymbol{y}^{\mathsf T}\boldsymbol{f}}{\|\boldsymbol{f}\|^2+\kappa_0},\frac{\sigma^2}{\|\boldsymbol{f}\|^2+\kappa_0}\Big).
$$
Given $(\beta_1,\sigma^2)$, conditioning the joint normal distribution of $(\boldsymbol{f},\boldsymbol{y})$ ([3.4.2](/3.4.2)) gives

$$
\boldsymbol{f}\mid\boldsymbol{y},\beta_1,\sigma^2\sim\mathcal{N}_n(\hat{\boldsymbol{f}},V_n),\qquad\hat{\boldsymbol{f}}=\beta_1K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y},\qquad V_n=K_n-\beta_1^2K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}K_n.
$$
This is a two-block Gibbs sampler; method 1 is its collapsed version, with $\boldsymbol{f}$ integrated out.

### 13.6.4. Prediction

For a new feature vector $\boldsymbol{x}_{\mathrm{new}}$ we want $f_{\mathrm{new}}=f(\boldsymbol{x}_{\mathrm{new}})$. Write $\boldsymbol{k}=K(\boldsymbol{x}_{\mathrm{new}},X)=\big(K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_1),\dots,K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_n)\big)^{\mathsf T}$. By the Gaussian process assumption, $(\boldsymbol{f},f_{\mathrm{new}})$ is normal with mean $\boldsymbol{0}$ and covariance $\begin{bmatrix}K_n&\boldsymbol{k}\\\boldsymbol{k}^{\mathsf T}&K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})\end{bmatrix}$, and similarly

$$
\begin{bmatrix}\boldsymbol{y}\\f_{\mathrm{new}}\end{bmatrix}\Bigm|\beta_1,\sigma^2\sim\mathcal{N}_{n+1}\left(\boldsymbol{0},\begin{bmatrix}\sigma^2I_n+\beta_1^2K_n&\beta_1\boldsymbol{k}\\\beta_1\boldsymbol{k}^{\mathsf T}&K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})\end{bmatrix}\right).
$$
The optimal prediction under squared error loss is the conditional mean,

$$
\hat f_{\mathrm{new}}(\beta_1,\sigma^2)=\mathbb{E}(f_{\mathrm{new}}\mid\boldsymbol{y},\beta_1,\sigma^2)=\mathbb{E}\big[\mathbb{E}(f_{\mathrm{new}}\mid\boldsymbol{f})\bigm|\boldsymbol{y},\beta_1,\sigma^2\big]=\beta_1\boldsymbol{k}^{\mathsf T}(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y},
$$
with conditional variance $K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})-\beta_1^2\boldsymbol{k}^{\mathsf T}(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{k}$. The predicted mean response is $\beta_1\hat f_{\mathrm{new}}$, a weighted sum of the observations with weights determined by the similarity of $\boldsymbol{x}_{\mathrm{new}}$ to the observed inputs. Averaging over the posterior of $(\beta_1,\sigma^2)$ (by method 1 or 2) gives the fully Bayesian prediction.

![Gaussian-process regression with the Gaussian kernel. Left: draws from the prior for three length scales γ. Middle: 30 simulated observations, the posterior mean of β₁f and a 95% pointwise band, with (β₁, σ) maximizing the marginal likelihood of method 1 at γ = 2. Right: posterior means for a much rougher (γ = 50) and a much smoother (γ = 0.05) kernel.](./plots/gp_regression.py)

### 13.6.5. Understanding

The kernel measures similarity (or closeness) of two points $\boldsymbol{x}$ and $\boldsymbol{x}'$, and the prediction averages the observations with weights that are large for similar inputs. Kernel-based regression can thus be seen as a generalization of the nearest-neighbor approach and of **kernel regression** ([3.6.14](/3.6.14)), with the weights derived from a probability model instead of chosen ad hoc. Conversely, Bayesian linear regression is a Gaussian process with a particular kernel.

**Proposition 13.6.1 (Weight Space and Function Space)** Compare

- model A: $\boldsymbol{y}=X\boldsymbol{\beta}+\boldsymbol{\varepsilon}$, $\boldsymbol{\varepsilon}\sim\mathcal{N}_n(\boldsymbol{0},\sigma^2I_n)$, $\boldsymbol{\beta}\sim\mathcal{N}_p(\boldsymbol{0},\Sigma)$;
- model B: $y=f(\boldsymbol{x})+\varepsilon$, $\boldsymbol{\varepsilon}\sim\mathcal{N}_n(\boldsymbol{0},\sigma^2I_n)$, $f\sim\mathrm{GP}(0,K)$ with $K(\boldsymbol{x},\boldsymbol{x}')=\boldsymbol{x}^{\mathsf T}\Sigma\boldsymbol{x}'$.

Given $\sigma^2$, the two models are equivalent:
1. Prior: at the inputs $\boldsymbol{x}_1,\dots,\boldsymbol{x}_n$, the prior of $X\boldsymbol{\beta}$ in model A equals the prior of $\boldsymbol{f}$ in model B;
2. Marginal likelihood: $\boldsymbol{y}$ has the same marginal distribution in both models;
3. Prediction: for a new input $\boldsymbol{x}_{\mathrm{new}}$, the conditional posterior distribution of $\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\boldsymbol{\beta}$ given $\boldsymbol{y},X,\sigma^2$ in model A equals that of $f(\boldsymbol{x}_{\mathrm{new}})$ in model B.

**Proof** 1. $X\boldsymbol{\beta}\sim\mathcal{N}_n(\boldsymbol{0},X\Sigma X^{\mathsf T})$ and $(X\Sigma X^{\mathsf T})_{ij}=\boldsymbol{x}_i^{\mathsf T}\Sigma\boldsymbol{x}_j=K(\boldsymbol{x}_i,\boldsymbol{x}_j)$, so $X\Sigma X^{\mathsf T}=K_n$. 2. In both models $\boldsymbol{y}\sim\mathcal{N}_n(\boldsymbol{0},K_n+\sigma^2I_n)$. 3. More generally the joint distribution of $(X\boldsymbol{\beta},\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\boldsymbol{\beta},\boldsymbol{y})$ in model A equals that of $(\boldsymbol{f},f(\boldsymbol{x}_{\mathrm{new}}),\boldsymbol{y})$ in model B, since both are normal with mean zero and the covariances agree: $\operatorname{Cov}(\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\boldsymbol{\beta},\boldsymbol{y})=\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\Sigma X^{\mathsf T}=\boldsymbol{k}^{\mathsf T}$ and $\operatorname{Var}(\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\boldsymbol{\beta})=K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})$. Conditional distributions given $\boldsymbol{y}$ then agree as well, both being $\mathcal{N}\big(\boldsymbol{k}^{\mathsf T}(K_n+\sigma^2I_n)^{-1}\boldsymbol{y},\,K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})-\boldsymbol{k}^{\mathsf T}(K_n+\sigma^2I_n)^{-1}\boldsymbol{k}\big)$. $\square$

In model A one thinks in the space of weights $\boldsymbol{\beta}$, in model B in the space of functions. The function-space view needs only the kernel, never the features: replacing $\boldsymbol{x}^{\mathsf T}\Sigma\boldsymbol{x}'$ by the Gaussian kernel amounts to a Bayesian linear regression on infinitely many features, at the cost of an $n\times n$ instead of a $p\times p$ matrix computation (the **kernel trick**, [3.4.6](/3.4.6)).

## 13.7. ANOVA as a Hierarchical Linear Model

### 13.7.1. One-Way ANOVA

Many hierarchical linear models are ANOVA models. This is not surprising, since any ANOVA model can be written as a regression model whose predictors are all indicator variables ([3.3.13](/3.3.13)). The coefficients then fall into batches, corresponding to the factors of the study. The one-way design

$$
y_{ij}\overset{\text{ind}}{\sim}\mathcal{N}(\beta_0+u_j,\sigma^2)
$$
has one batch only, the main effects $u_j$. Giving them the prior $u_j\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_u^2)$ yields the random effect model of §13.2, with two levels of variance: between classes ($\sigma_u$) and within classes ($\sigma$). Its Bayesian fit for the beach data is Example 13.2.1.

### 13.7.2. Two-Way ANOVA

Consider a two-way design with interaction,

$$
y_{ijk}\overset{\text{ind}}{\sim}\mathcal{N}\big(\mu+\phi_i+\theta_j+(\phi\theta)_{ij},\sigma^2\big),
$$
as in [3.3.14](/3.3.14) and [3.8.6](/3.8.6). Now there are three batches: the main effects $\phi_i$, the main effects $\theta_j$, and the interactions $(\phi\theta)_{ij}$. A common approach puts a separate exchangeable prior on each batch,

$$
\phi_i\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\phi^2),\qquad\theta_j\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\theta^2),\qquad(\phi\theta)_{ij}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_{\phi\theta}^2),
$$
and for the variance parameters either the conjugate hyperpriors

$$
\sigma_\phi^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_\phi,\sigma_{0\phi}^2),\qquad\sigma_\theta^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_\theta,\sigma_{0\theta}^2),\qquad\sigma_{\phi\theta}^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_{\phi\theta},\sigma_{0\phi\theta}^2),
$$
or non-informative (or weakly informative, for example half-Cauchy) priors on the standard deviations. The standard deviation of each batch summarizes the importance of the corresponding source of variation, the Bayesian counterpart of a row of the **ANOVA table**; the batch with few levels has a poorly determined standard deviation, which partial pooling takes into account.

**Example 13.7.1 (Beach Richness, Two-Way)** To illustrate a two-way analysis, one beach was removed from the RIKZ data and the remaining eight beaches were relabeled artificially into four "beach" levels (beaches that might enjoy a similar environment), crossed with the two levels of exposure; each of the eight cells holds the five sites of one beach ($n=40$). The data suggest effects of both beach and exposure, and we ask whether there is an interaction. The classical analysis:

```r
summary(aov(Richness ~ Exposure * Beach, data = d2))
```

```text
               Df Sum Sq Mean Sq F value  Pr(>F)
Exposure        1  140.6  140.62  10.144 0.00322 **
Beach           3   83.5   27.82   2.007 0.13270
Exposure:Beach  3   80.7   26.89   1.940 0.14299
Residuals      32  443.6   13.86
```

The hierarchical model in Stan, with separate standard deviations for the three batches, gives the posterior summaries

| | mean | median | 2.5% | 97.5% |
|---|---|---|---|---|
| $\sigma$ | 3.86 | 3.81 | 3.01 | 4.91 |
| $\sigma_\phi$ (exposure) | 2.27 | 1.72 | 0.15 | 7.99 |
| $\sigma_\theta$ (beach) | 0.97 | 0.72 | 0.07 | 3.42 |
| $\sigma_{\phi\theta}$ (interaction) | 1.29 | 1.06 | 0.13 | 3.78 |

with exposure effects $\phi_1=1.18$, $\phi_2=-1.14$ (posterior means), beach effects between $-0.40$ and $0.58$, and interactions between $-0.52$ and $1.55$. The residual standard deviation agrees with $\sqrt{13.86}=3.72$. The ordering of the batch standard deviations, exposure ahead of interaction and beach, matches that of the mean squares, but the intervals are wide: exposure has only two levels, so its superpopulation standard deviation is almost undetermined (from $0.15$ to $8$), even though the difference between the two exposure levels is clearly nonzero in the classical test. The effects themselves are shrunk toward zero, the beach effects and interactions strongly, as partial pooling of batches with small estimated variance should do.

:::

## Summary

- Fixed and random effects (Definition 13.1.1): informative levels with their own parameters versus exchangeable levels drawn from a population; random effects arise with hierarchical observational data and with repeated, nested or split-plot designs (pseudoreplication).
- Models for grouped data, from simple to rich:

| Model | Equation | Group-level prior |
|---|---|---|
| random effect (§13.2) | $y_{ij}=\beta_0+u_j+\varepsilon_{ij}$ | $u_j\sim\mathcal{N}(0,\sigma_u^2)$ |
| random intercept (Definition 13.3.1) | $y_{ij}=\beta_0+\beta_1x_{ij}+\tau_j+\varepsilon_{ij}$ | $\tau_j\sim\mathcal{N}(0,\sigma_\tau^2)$ |
| random intercept and slope (Definition 13.4.1) | $y_{bs}\sim\mathcal{N}(\beta_{b,0}+x_{bs}\beta_{b,1},\sigma^2)$ | $\boldsymbol{\beta}_b\sim\mathcal{N}_2(\boldsymbol{\mu}_\beta,\Sigma_\beta)$ |
| varying variances (§13.4.5) | as above with $\sigma_b^2$ | also $\sigma_b\sim\mathrm{LN}(\mu_\sigma,\tau_\sigma^2)$ |
| general (Definition 13.3.2) | $\boldsymbol{y}=X\boldsymbol{\beta}+Z\boldsymbol{u}+\boldsymbol{\varepsilon}$ | $\boldsymbol{u}\sim\mathcal{N}_q(\boldsymbol{0},G)$, prior on $G$ |

- Marginally $\operatorname{Cov}(\boldsymbol{y})=ZGZ^{\mathsf T}+R$; for one random factor, equicorrelation within groups with the intraclass correlation $\rho=\tau^2/(\sigma^2+\tau^2)$ (§13.5.1).
- Inference by simulation: posterior probabilities such as $\mathbb{P}(\gamma_2>\gamma_1\mid\boldsymbol{y})$ are averages of indicators with Monte Carlo variance $q(1-q)/M_{\mathrm{eff}}$; predictions for existing groups reuse their effects, predictions for new groups draw new effects (Example 13.3.2).
- Covariance priors: the inverse-Wishart has marginally inverse-gamma variances (Proposition 13.4.1) tied to the correlations; separate $\Sigma=\operatorname{diag}(\boldsymbol{\sigma})\Omega\operatorname{diag}(\boldsymbol{\sigma})$ with half-Cauchy $\sigma_i$ and $\Omega\sim\mathrm{LKJ}(\eta)$.
- Computation: blocked Gibbs for the regression coefficients; the non-centered parametrization $\theta_j=\mu+\tau\eta_j$ (Definition 13.5.1) and parameter expansion against the sticking at $\tau\approx0$.
- Gaussian-process regression (Definition 13.6.1): $\boldsymbol{y}\mid\beta_1,\sigma^2\sim\mathcal{N}_n(\boldsymbol{0},\sigma^2I_n+\beta_1^2K_n)$; marginal likelihood via $K_n=UDU^{\mathsf T}$, or Gibbs with $\boldsymbol{f}$; prediction $\beta_1\boldsymbol{k}^{\mathsf T}(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y}$; Bayesian linear regression is the GP with kernel $\boldsymbol{x}^{\mathsf T}\Sigma\boldsymbol{x}'$ (Proposition 13.6.1).
- ANOVA models are hierarchical linear models with one exchangeable prior per batch of effects; batch standard deviations replace the rows of the ANOVA table (§13.7).

## Questions

1. Show that in the random intercept model two observations from the same group have correlation $\sigma_\tau^2/(\sigma_\tau^2+\sigma_\mathrm{e}^2)$ given $x$, and observations from different groups are uncorrelated. Compute it for the REML estimates of the beach data.

   **Answer** $\operatorname{Cov}(y_{ij},y_{i'j})=\operatorname{Cov}(\tau_j+\varepsilon_{ij},\tau_j+\varepsilon_{i'j})=\sigma_\tau^2$ for $i\ne i'$ and $\operatorname{Var}(y_{ij})=\sigma_\tau^2+\sigma_\mathrm{e}^2$; for different groups all terms are independent. With $\hat\sigma_\tau=2.94$, $\hat\sigma_\mathrm{e}=3.06$: $\rho=8.64/(8.64+9.36)=0.48$, so about half of the residual variance in richness, after NAP, is between beaches.
2. In the seedling example, why would a regression of weight on genotype that ignores the trays be misleading? Which quantity plays the role of the sample size for the genotype comparison?

   **Answer** Genotypes were assigned to trays, so the experimental units are the eight trays and the seedlings are subsamples (pseudoreplication). Ignoring the trays treats $56$ correlated seedlings as independent: the residual variance is then about $\sigma_\mathrm{e}^2+\sigma_\tau^2\approx1.9^2+3.3^2\approx14.5$, divided by about $28$ seedlings per genotype, which gives a standard error of $\delta$ of roughly $\sqrt{14.5\,(1/29+1/27)}\approx1.0$. In the correct model the tray variance enters the variance of each genotype mean as $\sigma_\tau^2/4$ (four trays), not $\sigma_\tau^2/28$, so $\operatorname{Var}(\hat\delta)\approx2(3.3^2/4+1.9^2/28)\approx5.7$, a standard deviation of about $2.4$, and the posterior sd $2.75$ adds the uncertainty about $\sigma_\tau$. The effective sample size for the comparison is about four trays per genotype, not $28$ seedlings.
3. With $M=4000$ effectively independent draws and an estimated $\mathbb{P}(\delta>0\mid\boldsymbol{y})=0.10$, what is the Monte Carlo standard error? What changes for correlated MCMC draws?

   **Answer** $\sqrt{0.1\times0.9/4000}=0.0047$. For a Markov chain, the variance of the average of $\boldsymbol{1}\{\delta^{(m)}>0\}$ is $q(1-q)/M_{\mathrm{eff}}$, with $M_{\mathrm{eff}}=M/(1+2\sum_{t\ge1}\rho_t)$ the effective sample size of the indicator chain ([3.7.11](/3.7.11)); positive autocorrelation inflates the standard error.
4. Predict $\mathbb{P}(\tilde y_B>\tilde y_A\mid\boldsymbol{y})$ approximately for two seedlings on the same tray, using the posterior medians $\delta=-3.6$ and $\sigma_\mathrm{e}=1.9$ and ignoring parameter uncertainty; then explain qualitatively how the uncertainty in $\delta$ changes the answer, and what happens for seedlings on two new trays.

   **Answer** $\tilde\delta\sim\mathcal{N}(-3.6,2\times1.9^2)$, sd $2.69$, so $\mathbb{P}(\tilde\delta>0)\approx\Phi(-3.6/2.69)=\Phi(-1.34)=0.09$. Averaging over the posterior of $\delta$ (sd $2.75$) widens the predictive distribution to sd about $\sqrt{2.69^2+2.75^2}\approx3.8$, giving roughly $\Phi(-0.94)\approx0.17$. On two new trays the variance increases further by $2\sigma_\tau^2\approx2\times3.3^2$, the predictive sd is about $6.0$, and the probability rises to about $\Phi(-0.6)\approx0.27$: individual seedlings of B often outweigh those of A even though the mean favors A.
5. Show that the inverse-Wishart prior with $\nu=d+1$, $S=I_d$ puts very little mass on small variances: compute $\mathbb{P}(\Sigma_{11}<0.1)$.

   **Answer** By Proposition 13.4.1, $\Sigma_{11}\sim\mathrm{Inv}\text{-}\Gamma(1,\frac12)$, so $1/\Sigma_{11}\sim\Gamma(1,\frac12)=\mathrm{Exp}(\frac12)$ (rate $\frac12$). Then $\mathbb{P}(\Sigma_{11}<0.1)=\mathbb{P}(1/\Sigma_{11}>10)=\mathrm{e}^{-5}=0.0067$. A true standard deviation below $0.32$ is thus nearly excluded a priori, which biases small variances upward.
6. Verify that under $\mathrm{LKJ}(\eta)$ for $d=2$ the correlation $\omega$ has density proportional to $(1-\omega^2)^{\eta-1}$, consistent with the Beta marginal of §13.4.3.

   **Answer** For $d=2$, $\Omega=\begin{bmatrix}1&\omega\\\omega&1\end{bmatrix}$ and $\det\Omega=1-\omega^2$, so $p(\omega)\propto(1-\omega^2)^{\eta-1}$ on $(-1,1)$. With $u=(1+\omega)/2$, $1-\omega^2=4u(1-u)$, so $p(u)\propto u^{\eta-1}(1-u)^{\eta-1}$, the $\mathrm{Beta}(\eta,\eta)$ density, which is $\mathrm{Beta}(\eta-1+\frac d2,\eta-1+\frac d2)$ at $d=2$.
7. Explain why the Gibbs sampler for $(\theta,\mu,\tau)$ in the centered model can get stuck near $\tau=0$, and why the non-centered version does not.

   **Answer** In the centered model the full conditional of $\tau^2$ given $\theta$ depends on $\sum_j(\theta_j-\mu)^2$, and that of $\theta_j$ given $\tau$ shrinks $\theta_j$ toward $\mu$ by the factor $\sigma_j^2/(\sigma_j^2+\tau^2)$. A small $\tau$ produces nearly equal $\theta_j$, which produce a small $\tau$: the two blocks are strongly dependent and each step moves little. In the non-centered model $\eta_j\sim\mathcal{N}(0,1)$ a priori regardless of $\tau$; when the data are weak, the conditional of $\eta_j$ is close to its prior, and $\tau$ is updated given $\eta$ as a regression coefficient of $y_j-\mu$ on $\eta_j$, which is not forced toward zero. (When the data are strong the situation reverses, and the centered form mixes better.)
8. Derive the posterior mean of $\boldsymbol{f}$ in method 2, $\hat{\boldsymbol{f}}=\beta_1K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y}$, and show that it equals $\beta_1(\beta_1^2I_n+\sigma^2K_n^{-1})^{-1}\boldsymbol{y}$ when $K_n$ is invertible. What happens as $\sigma^2\to0$?

   **Answer** For a jointly normal vector, $\mathbb{E}(\boldsymbol{f}\mid\boldsymbol{y})=\operatorname{Cov}(\boldsymbol{f},\boldsymbol{y})\operatorname{Cov}(\boldsymbol{y})^{-1}\boldsymbol{y}=\beta_1K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y}$. Since $K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}=\big((\sigma^2I_n+\beta_1^2K_n)K_n^{-1}\big)^{-1}=(\sigma^2K_n^{-1}+\beta_1^2I_n)^{-1}$, the second form follows: a ridge-type smoother with penalty matrix $\sigma^2K_n^{-1}$. As $\sigma^2\to0$, $\hat{\boldsymbol{f}}\to\boldsymbol{y}/\beta_1$: $\beta_1\hat{\boldsymbol{f}}$ interpolates the data, the noise-free GP interpolation (kriging).
9. In Proposition 13.6.1 take $p=1$, $x_i\in\mathbb{R}$, $\Sigma=s^2$. Write the GP kernel and the predictive mean, and check that it is the posterior mean of $\beta x_{\mathrm{new}}$ in the Bayesian regression through the origin.

   **Answer** $K(x,x')=s^2xx'$, $K_n=s^2\boldsymbol{x}\boldsymbol{x}^{\mathsf T}$, $\boldsymbol{k}=s^2x_{\mathrm{new}}\boldsymbol{x}$. By the Sherman–Morrison formula $(\sigma^2I+s^2\boldsymbol{x}\boldsymbol{x}^{\mathsf T})^{-1}\boldsymbol{x}=\boldsymbol{x}/(\sigma^2+s^2\|\boldsymbol{x}\|^2)$, so the GP mean is $s^2x_{\mathrm{new}}\boldsymbol{x}^{\mathsf T}\boldsymbol{y}/(\sigma^2+s^2\|\boldsymbol{x}\|^2)=x_{\mathrm{new}}\frac{\boldsymbol{x}^{\mathsf T}\boldsymbol{y}}{\|\boldsymbol{x}\|^2+\sigma^2/s^2}$. In the regression, $\beta\mid\boldsymbol{y}\sim\mathcal{N}\big(\frac{\boldsymbol{x}^{\mathsf T}\boldsymbol{y}}{\|\boldsymbol{x}\|^2+\sigma^2/s^2},\frac{\sigma^2}{\|\boldsymbol{x}\|^2+\sigma^2/s^2}\big)$ (Theorem 12.3.1 of [3.7.12](/3.7.12) with $C_0=s^2/\sigma^2$), and the posterior mean of $\beta x_{\mathrm{new}}$ is the same.
10. (Open) In the two-way example, the exposure effect is significant in the classical $F$-test, yet $\sigma_\phi$ has a $95\%$ interval from $0.15$ to $8$. Are these conclusions in conflict?

    **Answer** No. The $F$-test concerns the two particular exposure levels, a finite-population question: is $\phi_1\ne\phi_2$? The data answer it well, and the posterior of $\phi_1-\phi_2$ (about $2.3$ on average) also lies mostly away from zero. The superpopulation standard deviation $\sigma_\phi$ describes the distribution from which exposure levels are drawn, and two levels are almost no information about a variance: even with $\phi_1-\phi_2$ known exactly, a sample of size two determines a standard deviation only within a wide range. For a factor with few levels of genuine interest, the finite-population standard deviation of the realized effects, or the contrasts themselves, are the quantities to report.
