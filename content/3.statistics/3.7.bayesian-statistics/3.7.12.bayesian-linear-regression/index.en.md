---
title: Bayesian Linear Regression
description: The normal linear model from the Bayesian point of view. The non-informative prior and its exact correspondence with classical regression, the conjugate normal-inverse-chi-square prior, posterior simulation and the posterior predictive distribution; ridge regression, the Bayesian lasso, horseshoe and spike-and-slab priors as shrinkage and variable-selection priors; Zellner's g-prior, the choice of g, Bayes factors, the information paradox and its empirical and fully Bayesian remedies; error covariance structures beyond σ²I.
---

Linear regression is the workhorse of applied statistics, and the classical theory of [3.3](/3.3) answers most of its questions with least squares, $t$- and $F$-distributions. This chapter treats the same model, $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$, as a Bayesian model. It is a direct generalization of the normal model with unknown mean and variance of [3.7.3](/3.7.3): there the "design matrix" is a column of ones, here it has $k$ columns, and every result of [3.7.3](/3.7.3), from the non-informative prior to the normal-inverse-chi-square conjugate family, carries over with matrices in place of scalars. Three themes run through the chapter. First, with the standard non-informative prior the Bayesian answer coincides numerically with the classical one (§12.2), so classical software can be used for Bayesian computations, and simulation from the posterior extends them to any function of the parameters and to prediction (§12.4). Second, informative priors on $\boldsymbol{\beta}$ are the Bayesian form of regularization: **ridge regression** and the **lasso** of [3.3.12](/3.3.12) are posterior modes under normal and Laplace priors, and the prior view leads to further shrinkage and variable-selection priors (§12.5–§12.7). Third, Zellner's g-prior gives closed-form marginal likelihoods and hence a default way to compare regression models by **Bayes factors** ([3.7.8](/3.7.8)), together with a subtle paradox and its remedies (§12.8–§12.9). The last section relaxes the assumption of independent errors with equal variance (§12.10).

Notation. $X$ is the $n\times k$ design matrix, whose $k$ columns include the column of ones if the model has an intercept ([3.3.7](/3.3.7) writes $p$ for this number); vectors are bold, $\hat{\boldsymbol{\beta}}$ is the least squares estimate, and as in the earlier chapters $\mathrm{Inv}\text{-}\chi^2(\nu,s^2)$ is the **scaled inverse-chi-square distribution**, $\mathrm{Inv}\text{-}\Gamma(\alpha,\beta)$ the inverse-gamma distribution with scale $\beta$, and $t_\nu(\boldsymbol{\mu},\Sigma)$ the location–scale (multivariate) $t$-distribution of [3.7.3](/3.7.3). The Gibbs samplers of §12.6–§12.7 use the methods of [3.7.10](/3.7.10); their convergence is assessed as in [3.7.11](/3.7.11).

## 12.1. The Normal Linear Model

### 12.1.1. Setting

We want to understand how a response $y$ depends on explanatory variables $\boldsymbol{x}=(x_1,\dots,x_k)$, using data from units $i=1,\dots,n$. Assuming linearity, independence, normality and constant variance,

$$
y_i\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}(\beta_1x_{i1}+\cdots+\beta_kx_{ik},\ \sigma^2)\quad\text{independently};
$$
an intercept is included by setting $x_{i1}=1$. In matrix form, with $\boldsymbol{y}=(y_1,\dots,y_n)^{\mathsf T}$, $\boldsymbol{\beta}=(\beta_1,\dots,\beta_k)^{\mathsf T}$ and $X$ the $n\times k$ **design matrix** with rows $\boldsymbol{x}_i^{\mathsf T}$,

$$
\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n).
$$

### 12.1.2. Conditioning on the Explanatory Variables

In observational data the $\boldsymbol{x}_i$ are random too, so a full model would be a joint model for $(X,\boldsymbol{y})$. The following factorization shows when we may ignore the model for $X$.

**Proposition 12.1.1** Suppose $X\sim p(X\mid\psi)$ and $\boldsymbol{y}\mid X\sim p(\boldsymbol{y}\mid X,\theta)$, where $\psi$ and $\theta$ have no common components and are independent a priori, $p(\psi,\theta)=p(\psi)p(\theta)$. Then $\psi$ and $\theta$ are independent a posteriori and

$$
p(\theta\mid X,\boldsymbol{y})\propto p(\boldsymbol{y}\mid X,\theta)\,p(\theta).
$$

**Proof** By Bayes' rule,

$$
p(\psi,\theta\mid X,\boldsymbol{y})=\frac{p(X\mid\psi)p(\psi)\,p(\boldsymbol{y}\mid X,\theta)p(\theta)}{p(X)\,p(\boldsymbol{y}\mid X)}=p(\psi\mid X)\,p(\theta\mid X,\boldsymbol{y}),
$$
since the numerator factors into a function of $\psi$ and a function of $\theta$, normalized by $p(X)=\int p(X\mid\psi)p(\psi)\,\mathrm{d}\psi$ and $p(\boldsymbol{y}\mid X)=\int p(\boldsymbol{y}\mid X,\theta)p(\theta)\,\mathrm{d}\theta$ respectively. $\square$

So, to learn about $\theta=(\boldsymbol{\beta},\sigma^2)$, we only need the conditional model of $\boldsymbol{y}$ given $X$. The assumption fails when the explanatory variables are measured with error: if

$$
\boldsymbol{y}\mid X\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n),\qquad\boldsymbol{x}_i^{\mathrm{obs}}\mid\boldsymbol{x}_i\sim\mathcal{N}_k(\boldsymbol{x}_i,\Sigma),\qquad X\sim p(X\mid\psi),
$$
then only $X^{\mathrm{obs}}$ is observed, the true $X$ is a latent quantity linking both parts of the model, and the posterior of $(\boldsymbol{\beta},\sigma^2)$ depends on $\Sigma$ and on the model for $X$. From now on all models are conditional on $X$, and we omit $X$ from the conditioning sets: $p(\theta\mid\boldsymbol{y})\propto p(\boldsymbol{y}\mid\theta)p(\theta)$.

### 12.1.3. Results from Classical Regression

We recall the classical results of [3.3.7](/3.3.7) and [3.3.8](/3.3.8) in the notation of this chapter. If $\operatorname{rank}(X)=k<n$,

$$
\hat{\boldsymbol{\beta}}=(X^{\mathsf T}X)^{-1}X^{\mathsf T}\boldsymbol{y},\qquad V_\beta=(X^{\mathsf T}X)^{-1},\qquad s^2=\frac{1}{n-k}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})^{\mathsf T}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}}).
$$
$\hat{\boldsymbol{\beta}}$ is the least squares estimate and the **maximum likelihood estimator**, and $s^2$ is the unbiased estimate of $\sigma^2$. Under the model with true values $\boldsymbol{\beta}_0,\sigma_0^2$, $\hat{\boldsymbol{\beta}}\sim\mathcal{N}_k(\boldsymbol{\beta}_0,\sigma_0^2V_\beta)$ independently of $(n-k)s^2/\sigma_0^2\sim\chi^2_{n-k}$, so that

$$
\frac{1}{s^2}\sim\mathrm{Inv}\text{-}\chi^2(n-k,\sigma_0^{-2}),\qquad\frac{\hat\beta_j-\beta_{0j}}{s\sqrt{(V_\beta)_{jj}}}\sim t_{n-k},
$$
which gives the confidence intervals $\hat\beta_j\pm t_{n-k,\alpha/2}\,s\sqrt{(V_\beta)_{jj}}$. Informally one writes $\hat{\boldsymbol{\beta}}\sim t_{n-k}(\boldsymbol{\beta}_0,s^2V_\beta)$ for this pivotal statement.

## 12.2. The Non-informative Prior

### 12.2.1. The Posterior Distribution

The standard **non-informative prior** combines a flat prior on the location parameters $\boldsymbol{\beta}$ with the flat prior on $\log\sigma$, independently, as in [3.7.3](/3.7.3):

$$
p(\boldsymbol{\beta},\sigma^2)\propto\frac{1}{\sigma^2}.
$$
(The joint Jeffreys rule would give $(\sigma^2)^{-(k/2+1)}$ instead, which shifts the degrees of freedom below from $n-k$ to $n$, the same issue as for the normal model.) We call the resulting analysis the *default Bayesian regression*.

**Theorem 12.2.1** Let $\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$ with $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$, and let $\hat{\boldsymbol{\beta}}$, $V_\beta$, $s^2$ be as in §12.1.3. The posterior is proper if and only if $n>k$ and $\operatorname{rank}(X)=k$, and then $p(\boldsymbol{\beta},\sigma^2\mid\boldsymbol{y})=p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\,p(\sigma^2\mid\boldsymbol{y})$ with

$$
\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta),\qquad\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2),
$$
and the marginal posterior of the coefficients is the **multivariate t-distribution**

$$
\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{n-k}(\hat{\boldsymbol{\beta}},s^2V_\beta).
$$

**Proof** Since $X^{\mathsf T}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})=\boldsymbol{0}$, the residual sum of squares decomposes as

$$
(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})=(n-k)s^2+(\boldsymbol{\beta}-\hat{\boldsymbol{\beta}})^{\mathsf T}X^{\mathsf T}X(\boldsymbol{\beta}-\hat{\boldsymbol{\beta}}).
$$
Hence

$$
p(\boldsymbol{\beta},\sigma^2\mid\boldsymbol{y})\propto(\sigma^2)^{-n/2-1}\exp\Big(-\frac{(n-k)s^2}{2\sigma^2}\Big)\exp\Big(-\frac{1}{2\sigma^2}(\boldsymbol{\beta}-\hat{\boldsymbol{\beta}})^{\mathsf T}V_\beta^{-1}(\boldsymbol{\beta}-\hat{\boldsymbol{\beta}})\Big).
$$
For fixed $\sigma^2$ the last factor is the kernel of $\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta)$: completing the square in $\boldsymbol{\beta}^{\mathsf T}(X^{\mathsf T}X/\sigma^2)\boldsymbol{\beta}-2\boldsymbol{\beta}^{\mathsf T}X^{\mathsf T}\boldsymbol{y}/\sigma^2$ identifies the precision $X^{\mathsf T}X/\sigma^2$ and the mean $\hat{\boldsymbol{\beta}}$. Integrating it over $\boldsymbol{\beta}$ gives $(2\pi\sigma^2)^{k/2}\lvert V_\beta\rvert^{1/2}$, so

$$
p(\sigma^2\mid\boldsymbol{y})\propto(\sigma^2)^{-(n-k)/2-1}\exp\Big(-\frac{(n-k)s^2}{2\sigma^2}\Big),
$$
the kernel of $\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$; it is integrable if and only if $n-k>0$, and the integral over $\boldsymbol{\beta}$ is finite if and only if $X^{\mathsf T}X$ is nonsingular. Finally $\boldsymbol{\beta}=\hat{\boldsymbol{\beta}}+\sigma\boldsymbol{z}$ with $\boldsymbol{z}\sim\mathcal{N}_k(\boldsymbol{0},V_\beta)$ and $\sigma^2=(n-k)s^2/u$, $u\sim\chi^2_{n-k}$ independent, which is the representation of $t_{n-k}(\hat{\boldsymbol{\beta}},s^2V_\beta)$ in [3.7.3](/3.7.3) (Definition 3.6.2). $\square$

The structure is exactly that of the normal model in [3.7.3](/3.7.3): $\sigma^2$ given the data is scaled inverse-$\chi^2$ with the residual degrees of freedom, and the location parameters given $\sigma^2$ are normal around the least squares estimate. For $k=1$ and $X=\boldsymbol{1}_n$ we recover $\mu\mid\sigma^2,y\sim\mathcal{N}(\bar y,\sigma^2/n)$ and $\sigma^2\mid y\sim\mathrm{Inv}\text{-}\chi^2(n-1,s^2)$.

### 12.2.2. Comparison with Classical Regression

The two approaches produce the same distributions with the roles of data and parameters exchanged.

| | Classical regression | Default Bayesian regression |
|---|---|---|
| Parameters | fixed, unknown $\boldsymbol{\beta}_0$, $\sigma_0^2$ | random, with prior $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$ |
| Uncertainty is expressed by | sampling distributions of $s^2$ and $\hat{\boldsymbol{\beta}}$ | posterior distributions of $\sigma^2$ and $\boldsymbol{\beta}$ |
| Error variance | $1/s^2\sim\mathrm{Inv}\text{-}\chi^2(n-k,\sigma_0^{-2})$ | $\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ |
| Coefficients | $\hat{\boldsymbol{\beta}}\sim t_{n-k}(\boldsymbol{\beta}_0,s^2V_\beta)$ (pivotal) | $\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{n-k}(\hat{\boldsymbol{\beta}},s^2V_\beta)$ |
| Interval for $\beta_j$ | $95\%$ confidence interval $\hat\beta_j\pm t_{n-k,0.025}\,s\sqrt{(V_\beta)_{jj}}$ | the same numbers as a $95\%$ **credible interval** |

Thus classical regression output can be read as a Bayesian posterior summary under the non-informative prior, and computations can be simplified accordingly. The difference lies in the interpretation, and it becomes a difference in numbers as soon as the prior is informative or the quantity of interest is a nonlinear function of the parameters, for which the classical theory has no exact answer but the posterior does (§12.4).

### 12.2.3. Example: Olympic Butterfly

**Example 12.2.1** Consider the winning times $y_i$ (in seconds) of the women's $100\,\mathrm{m}$ butterfly at the Olympic Games 1964–2016, $n=14$, against $x_i=\text{year}-1964$, with the model

$$
y_i\mid\beta_0,\beta_1,\sigma^2\sim\mathcal{N}(\beta_0+\beta_1x_i,\sigma^2),
$$
so that $\beta_0$ is the expected winning time in 1964 and $-\beta_1$ the expected decrease of the winning time per year. (In this example the intercept is written $\beta_0$, so $k=2$.)

```r
raceyear <- seq(0, 52, by = 4)                  # year - 1964
racetime <- c(64.70, 65.50, 63.34, 60.13, 60.42, 59.26, 59.00,
              58.62, 59.13, 56.61, 57.72, 56.73, 55.98, 55.48)
summary(m1 <- lm(racetime ~ raceyear))
confint(m1)   # 95% confidence intervals, also 95% credible intervals
```

| | Estimate | Std. error | $t$ value | $95\%$ interval |
|---|---|---|---|---|
| $\beta_0$ (intercept) | $64.055$ | $0.565$ | $113.3$ | $[62.823,\ 65.287]$ |
| $\beta_1$ (raceyear) | $-0.1762$ | $0.0185$ | $-9.54$ | $[-0.2165,\ -0.1360]$ |

The residual standard error is $s=1.115$ on $12$ degrees of freedom, and $R^2=0.883$. In Bayesian terms: $\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{12}(\hat{\boldsymbol{\beta}},s^2V_\beta)$, so $\mathbb{P}(-0.2165<\beta_1<-0.1360\mid\boldsymbol{y})=0.95$, and $\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(12,1.115^2)$, which gives the $95\%$ posterior interval $[0.800,\ 1.841]$ for $\sigma$ (from $\sigma^2=12s^2/u$ with the $\chi^2_{12}$ quantiles of $u$).

## 12.3. The Conjugate Prior

As for the normal model, a prior with the structure of the posterior of §12.2, normal for $\boldsymbol{\beta}$ given $\sigma^2$ with covariance proportional to $\sigma^2$, and scaled inverse-$\chi^2$ for $\sigma^2$, is conjugate.

**Theorem 12.3.1 (Normal-Inverse-Chi-Square Prior)** Let $\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$ and

$$
\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k(\boldsymbol{m}_0,\sigma^2C_0),\qquad\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_0,s_0^2),
$$
with $C_0$ positive definite. Then

$$
\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k(\boldsymbol{m}_n,\sigma^2C_n),\qquad\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(\nu_n,s_n^2),\qquad\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{\nu_n}(\boldsymbol{m}_n,s_n^2C_n),
$$
where

$$
\begin{aligned}
C_n&=(C_0^{-1}+X^{\mathsf T}X)^{-1}=C_0-C_0X^{\mathsf T}(XC_0X^{\mathsf T}+I_n)^{-1}XC_0,\\
\boldsymbol{m}_n&=C_n(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}\boldsymbol{y})=\boldsymbol{m}_0+C_0X^{\mathsf T}(XC_0X^{\mathsf T}+I_n)^{-1}(\boldsymbol{y}-X\boldsymbol{m}_0),\\
\nu_n&=\nu_0+n,\\
\nu_ns_n^2&=\nu_0s_0^2+(\boldsymbol{y}-X\boldsymbol{m}_0)^{\mathsf T}(XC_0X^{\mathsf T}+I_n)^{-1}(\boldsymbol{y}-X\boldsymbol{m}_0).
\end{aligned}
$$

**Proof** Given $\sigma^2$, the exponent of $p(\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2)p(\boldsymbol{\beta}\mid\sigma^2)$ is $-\frac{1}{2\sigma^2}$ times

$$
(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})+(\boldsymbol{\beta}-\boldsymbol{m}_0)^{\mathsf T}C_0^{-1}(\boldsymbol{\beta}-\boldsymbol{m}_0)=(\boldsymbol{\beta}-\boldsymbol{m}_n)^{\mathsf T}C_n^{-1}(\boldsymbol{\beta}-\boldsymbol{m}_n)+R,
$$
with $C_n^{-1}=C_0^{-1}+X^{\mathsf T}X$, $\boldsymbol{m}_n=C_n(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}\boldsymbol{y})$ and a remainder $R$ free of $\boldsymbol{\beta}$, which gives the conditional posterior of $\boldsymbol{\beta}$. The second forms of $C_n$ and $\boldsymbol{m}_n$ follow from the Woodbury identity. For $\sigma^2$, integrate $\boldsymbol{\beta}$ out of the model: given $\sigma^2$, $\boldsymbol{y}=X\boldsymbol{\beta}+\boldsymbol{\varepsilon}$ with $X\boldsymbol{\beta}\sim\mathcal{N}_n(X\boldsymbol{m}_0,\sigma^2XC_0X^{\mathsf T})$ independent of $\boldsymbol{\varepsilon}$, so $\boldsymbol{y}\mid\sigma^2\sim\mathcal{N}_n\big(X\boldsymbol{m}_0,\sigma^2(XC_0X^{\mathsf T}+I_n)\big)$ and

$$
p(\sigma^2\mid\boldsymbol{y})\propto(\sigma^2)^{-(\nu_0/2+1)}\mathrm{e}^{-\nu_0s_0^2/(2\sigma^2)}\cdot(\sigma^2)^{-n/2}\exp\Big(-\frac{(\boldsymbol{y}-X\boldsymbol{m}_0)^{\mathsf T}(XC_0X^{\mathsf T}+I_n)^{-1}(\boldsymbol{y}-X\boldsymbol{m}_0)}{2\sigma^2}\Big),
$$
the kernel of $\mathrm{Inv}\text{-}\chi^2(\nu_n,s_n^2)$. Mixing the normal over this distribution gives the $t$ marginal as in Theorem 12.2.1. $\square$

Some consequences:

- If $X$ has full rank, $X^{\mathsf T}\boldsymbol{y}=X^{\mathsf T}X\hat{\boldsymbol{\beta}}$ and $\boldsymbol{m}_n=(C_0^{-1}+X^{\mathsf T}X)^{-1}(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}X\hat{\boldsymbol{\beta}})$: a matrix-weighted average of the prior mean and the least squares estimate, with weights the prior precision and the data precision (both in units of $\sigma^{-2}$), exactly as in the scalar case of [3.7.2](/3.7.2).
- The $\sigma^2$-free form of the update needs no inverse of $X^{\mathsf T}X$, so it works even when $X$ is rank deficient or $k>n$: a proper prior makes the posterior proper.
- The proof also gives the **marginal likelihood**: $\boldsymbol{y}\sim t_{\nu_0}\big(X\boldsymbol{m}_0,s_0^2(I_n+XC_0X^{\mathsf T})\big)$.
- The default analysis of §12.2 is the limit $C_0^{-1}\to O$, $\nu_0\to-k$, $\nu_0s_0^2\to0$: then $C_n=V_\beta$, $\boldsymbol{m}_n=\hat{\boldsymbol{\beta}}$, $\nu_n=n-k$ and $\nu_ns_n^2=(n-k)s^2$.
- As in [3.7.3](/3.7.3), the prior variance of $\boldsymbol{\beta}$ is proportional to $\sigma^2$, which is natural when the prior information comes from earlier data of the same kind; an independent prior $\boldsymbol{\beta}\sim\mathcal{N}_k(\boldsymbol{\beta}_0,\Sigma_\beta)$ is only semi-conjugate and is handled by Gibbs sampling (§12.10.2).

**Example 12.3.1 (Butterfly Data with a Normal Prior on the Slope)** The R function `bayesglm` (package arm) fits generalized linear models with independent normal, $t$ or Cauchy priors on the coefficients and reports the posterior mode with approximate standard errors.

```r
m2 <- bayesglm(racetime ~ raceyear,
               prior.mean = 0,      # E(beta_1)
               prior.scale = 1,     # SD(beta_1)
               prior.df = Inf)      # normal prior
summary(m2)
confint(m2)
```

Two remarks are needed to read its output correctly. First, the normal prior of `bayesglm` is not scaled by $\sigma^2$, so it is the semi-conjugate rather than the conjugate prior of Theorem 12.3.1, and a $\mathcal{N}(0,1)$ prior on a slope whose standard error is about $0.019$ is extremely weak (arm also rescales the prior by the spread of $x$ and $y$ by default): the estimates and standard errors agree with those of `lm` to three decimals. Second, `confint(m2)` does give narrower intervals than `confint(m1)`, but the ratio of the half-widths is $1.960/2.179=0.90$ for both coefficients, which is the ratio of the normal quantile $z_{0.025}$ to $t_{12,0.025}$: `confint` for this fit profiles the likelihood with normal quantiles and ignores the uncertainty in $\sigma^2$, whereas the exact posterior with $\sigma^2$ unknown has $t_{12}$ marginals. The narrowing is therefore an artifact of the approximation, not information contributed by the prior. A prior narrows the intervals noticeably only when its precision $C_0^{-1}$ is comparable to $X^{\mathsf T}X$, that is, when it carries as much information as a substantial part of the data.

## 12.4. Simulating from the Posterior

### 12.4.1. Composition Sampling

The factorization $p(\boldsymbol{\beta},\sigma^2\mid\boldsymbol{y})=p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\,p(\sigma^2\mid\boldsymbol{y})$ suggests the method of composition ([3.7.5](/3.7.5)).

**Algorithm 12.4.1 (Posterior Simulation in Linear Regression)** For $j=1,\dots,S$:

1. draw $\sigma^{2(j)}\sim p(\sigma^2\mid\boldsymbol{y})$;
2. draw $\boldsymbol{\beta}^{(j)}\sim p(\boldsymbol{\beta}\mid\sigma^{2(j)},\boldsymbol{y})$.

Under the non-informative prior, step 1 is $\sigma^{2(j)}=(n-k)s^2/u^{(j)}$ with $u^{(j)}\sim\chi^2_{n-k}$, and step 2 is $\boldsymbol{\beta}^{(j)}=\hat{\boldsymbol{\beta}}+\sigma^{(j)}L\boldsymbol{z}^{(j)}$ with $\boldsymbol{z}^{(j)}\sim\mathcal{N}_k(\boldsymbol{0},I_k)$ and $LL^{\mathsf T}=V_\beta$ (a **Cholesky decomposition**, or the factor from a QR decomposition of $X$, which avoids forming $X^{\mathsf T}X$). Under the conjugate prior, replace $(n-k,s^2,\hat{\boldsymbol{\beta}},V_\beta)$ by $(\nu_n,s_n^2,\boldsymbol{m}_n,C_n)$.

The draws are independent, so no convergence diagnostics are needed. In R, `sim()` from the package arm performs these two steps for models fitted with `lm()` (and approximately for `glm()`, `bayesglm()` and others):

```r
library(arm)
set.seed(1000)
bsim <- sim(m1, n.sims = 1000)
apply(coef(bsim), 2, quantile, prob = c(0.025, 0.975))   # parameters
quantile(sigma.hat(bsim), prob = c(0.025, 0.975))        # sigma
mean(coef(bsim)[, 2] < -0.17)                            # P(beta_1 < -0.17 | y)
```

For the butterfly data the simulated quantiles reproduce, up to Monte Carlo error, the exact intervals of Example 12.2.1, and the last line estimates $\mathbb{P}(\beta_1<-0.17\mid\boldsymbol{y})$, whose exact value is $F_{t_{12}}\big((-0.17-\hat\beta_1)/0.0185\big)=0.629$.

### 12.4.2. Functions of the Parameters

For a quantity $\gamma=f(\boldsymbol{\beta},\sigma^2)$,

$$
p(\gamma\mid\boldsymbol{y})=\iint p(\gamma\mid\boldsymbol{\beta},\sigma^2)\,p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\,p(\sigma^2\mid\boldsymbol{y})\,\mathrm{d}\boldsymbol{\beta}\,\mathrm{d}\sigma^2=\iint\boldsymbol{1}\{\gamma=f(\boldsymbol{\beta},\sigma^2)\}\,p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\,p(\sigma^2\mid\boldsymbol{y})\,\mathrm{d}\boldsymbol{\beta}\,\mathrm{d}\sigma^2,
$$
since $\gamma$ is determined by the parameters. Hence we add a third step to Algorithm 12.4.1:

3. compute $\gamma^{(j)}=f(\boldsymbol{\beta}^{(j)},\sigma^{2(j)})$;

the $\gamma^{(j)}$ are draws from $p(\gamma\mid\boldsymbol{y})$, summarized by their mean, median and quantiles. This handles ratios, products and other nonlinear functions, for which classical inference needs the delta method or the bootstrap. For instance, the year in which the expected winning time of Example 12.2.1 reaches $55\,\mathrm{s}$ is $\gamma=1964+(55-\beta_0)/\beta_1$; $10^5$ draws give the posterior median $2015.4$ and the $95\%$ interval $[2009.6,\ 2024.0]$.

### 12.4.3. The Posterior Predictive Distribution

A further advantage of the scheme is that predictive draws come for free: new observations are conditionally independent of $\boldsymbol{y}$ given the parameters, $p(\tilde{\boldsymbol{y}}\mid\boldsymbol{\beta},\sigma^2,\boldsymbol{y})=p(\tilde{\boldsymbol{y}}\mid\boldsymbol{\beta},\sigma^2)$. For new explanatory values collected in an $m\times k$ matrix $\tilde X$ we add

4. draw $\tilde{\boldsymbol{y}}^{(j)}\sim\mathcal{N}_m(\tilde X\boldsymbol{\beta}^{(j)},\sigma^{2(j)}I_m)$,

which gives draws from the **posterior predictive distribution**. With $\tilde X=X$ this produces the replicated data $\boldsymbol{y}^{\mathrm{rep}}$ used for posterior predictive checks ([3.7.7](/3.7.7)). In the normal linear model the predictive distribution is also available exactly.

**Theorem 12.4.1** Under the non-informative prior, $\tilde{\boldsymbol{y}}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_m\big(\tilde X\hat{\boldsymbol{\beta}},\sigma^2(I_m+\tilde XV_\beta\tilde X^{\mathsf T})\big)$ and

$$
\tilde{\boldsymbol{y}}\mid\boldsymbol{y}\sim t_{n-k}\big(\tilde X\hat{\boldsymbol{\beta}},\ s^2(I_m+\tilde XV_\beta\tilde X^{\mathsf T})\big),
$$
a multivariate $t$-distribution of dimension $m$.

**Proof** Given $\sigma^2$, $\tilde{\boldsymbol{y}}=\tilde X\boldsymbol{\beta}+\tilde{\boldsymbol{\varepsilon}}$ is a linear function of the jointly normal $(\boldsymbol{\beta},\tilde{\boldsymbol{\varepsilon}})$, so it is normal. By the **law of total expectation** and the **law of total variance**,

$$
\begin{aligned}
\mathbb{E}(\tilde{\boldsymbol{y}}\mid\sigma^2,\boldsymbol{y})&=\mathbb{E}\big[\mathbb{E}(\tilde{\boldsymbol{y}}\mid\boldsymbol{\beta},\sigma^2,\boldsymbol{y})\mid\sigma^2,\boldsymbol{y}\big]=\mathbb{E}(\tilde X\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})=\tilde X\hat{\boldsymbol{\beta}},\\
\operatorname{Cov}(\tilde{\boldsymbol{y}}\mid\sigma^2,\boldsymbol{y})&=\mathbb{E}\big[\sigma^2I_m\mid\sigma^2,\boldsymbol{y}\big]+\operatorname{Cov}(\tilde X\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})=\sigma^2(I_m+\tilde XV_\beta\tilde X^{\mathsf T}).
\end{aligned}
$$
Averaging the normal over $\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ gives the multivariate $t$, as in Theorem 12.2.1. $\square$

The predictive variance has two parts: $\sigma^2I_m$, the sampling variability of new observations, and $\sigma^2\tilde XV_\beta\tilde X^{\mathsf T}$, the posterior uncertainty about $\boldsymbol{\beta}$. For one new point $\tilde{\boldsymbol{x}}$ the central $95\%$ predictive interval is

$$
\tilde{\boldsymbol{x}}^{\mathsf T}\hat{\boldsymbol{\beta}}\pm t_{n-k,0.025}\cdot s\cdot\sqrt{1+\tilde{\boldsymbol{x}}^{\mathsf T}(X^{\mathsf T}X)^{-1}\tilde{\boldsymbol{x}}},
$$
which is exactly the classical **prediction interval** of standard normal linear regression ([3.3.8](/3.3.8)); dropping the $1$ gives the interval for the mean response $\tilde{\boldsymbol{x}}^{\mathsf T}\boldsymbol{\beta}$.

**Example 12.4.1** For the butterfly data, the figure shows the posterior mean of the regression line, the $95\%$ credible band for the mean winning time and the $95\%$ predictive band, both computed by simulation (steps 1–4). For 2020 ($\tilde x=56$) the predictive distribution is $t_{12}(54.19,\ 1.280^2)$ with $95\%$ interval $[51.40,\ 56.98]$; the actual winning time, $55.59\,\mathrm{s}$, lies inside it, at the predictive quantile $0.85$. The procedure is not limited to the non-informative prior: under any prior from which $(\boldsymbol{\beta},\sigma^2)$ can be simulated, steps 3 and 4 are the same. The linear trend cannot continue indefinitely (it would predict negative times), so predictions far outside the observed years are not credible whatever the posterior says: the model, not only the parameters, is uncertain.

![Women's Olympic 100 m butterfly winning times 1964–2016 against year − 1964, with the posterior mean of the regression line under the non-informative prior, the 95% credible band for the mean time (dark) and the 95% posterior predictive band (light); the 2020 winning time (open circle) was not used in the fit.](./plots/butterfly.py)

:::

To summarize §12.2–§12.4: with $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$,

| Prior | $\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}$ | $\sigma^2\mid\boldsymbol{y}$ |
|---|---|---|
| $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$ (default, = classical regression) | $\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta)$ | $\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ |
| $\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k(\boldsymbol{m}_0,\sigma^2C_0)$, $\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_0,s_0^2)$ (conjugate, subjective) | $\mathcal{N}_k(\boldsymbol{m}_n,\sigma^2C_n)$ | $\mathrm{Inv}\text{-}\chi^2(\nu_n,s_n^2)$ |

and functions of the parameters, with their uncertainty, are obtained by simulating the parameters from their joint posterior, computing the function, and taking posterior quantiles.

## 12.5. Ridge Regression as a Bayesian Model

### 12.5.1. Special Choices of the Prior for β

Keeping $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$, consider priors of the form

$$
\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k(\boldsymbol{b},\sigma^2B),\qquad p(\sigma^2)\propto\frac{1}{\sigma^2},
$$
where the factor $\sigma^2$ in the prior covariance is what makes the prior conjugate (it is the case $\nu_0=0$ of Theorem 12.3.1, and $\nu_n=n$). Common special cases are

- $\boldsymbol{b}=\boldsymbol{0}$: the prior shrinks the coefficients toward zero;
- $B$ diagonal: independent coefficients a priori;
- $B=gI_k$: exchangeable coefficients, which leads to ridge regression (§12.5.2);
- $B=g(X^{\mathsf T}X)^{-1}$: Zellner's g-prior (§12.8).

For the first three choices to be sensible, the explanatory variables should be on comparable scales, which is why they are usually standardized first.

### 12.5.2. Ridge Regression as a Posterior Mode

**Ridge regression** ([3.3.12](/3.3.12)) estimates $\boldsymbol{\beta}$, for $\boldsymbol{y}=X\boldsymbol{\beta}+\boldsymbol{\varepsilon}$ with $\mathbb{E}\boldsymbol{\varepsilon}=\boldsymbol{0}$, $\operatorname{Cov}(\boldsymbol{\varepsilon})=\sigma^2I_n$, by minimizing

$$
(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})+\lambda\boldsymbol{\beta}^{\mathsf T}\boldsymbol{\beta},\qquad\text{so}\qquad\hat{\boldsymbol{\beta}}^{R}=(X^{\mathsf T}X+\lambda I_k)^{-1}X^{\mathsf T}\boldsymbol{y},
$$
where $\lambda>0$ penalizes large $\boldsymbol{\beta}^{\mathsf T}\boldsymbol{\beta}$ (the predictors are standardized and the intercept is not penalized).

**Proposition 12.5.1** Let $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$, $\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k(\boldsymbol{0},c_0\sigma^2I_k)$ and $p(\sigma^2)\propto\sigma^{-2}$, and put $\lambda=1/c_0$. Then

$$
-2\sigma^2\log p(\boldsymbol{\beta},\sigma^2\mid\boldsymbol{y})=(n+k+2)\,\sigma^2\log\sigma^2+(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})+\lambda\boldsymbol{\beta}^{\mathsf T}\boldsymbol{\beta}-2\sigma^2C
$$
for a constant $C$, and

$$
\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k\big(\hat{\boldsymbol{\beta}}^{R},\ \sigma^2(X^{\mathsf T}X+\lambda I_k)^{-1}\big).
$$
Hence the ridge estimate is the posterior mode of $\boldsymbol{\beta}$ (jointly with $\sigma^2$, or given any $\sigma^2$), and also its conditional posterior mean.

**Proof** The log posterior is $C-\frac n2\log\sigma^2-\frac{1}{2\sigma^2}(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})-\frac k2\log\sigma^2-\frac{1}{2c_0\sigma^2}\boldsymbol{\beta}^{\mathsf T}\boldsymbol{\beta}-\log\sigma^2$; multiply by $-2\sigma^2$. For fixed $\sigma^2$ the $\boldsymbol{\beta}$-dependent part is the ridge criterion divided by $2\sigma^2$, so it is minimized at $\hat{\boldsymbol{\beta}}^{R}$ whatever $\sigma^2$ is; the conditional posterior is Theorem 12.3.1 with $\boldsymbol{m}_0=\boldsymbol{0}$, $C_0=\lambda^{-1}I_k$. $\square$

The penalty $\lambda$ is thus the prior precision of each standardized coefficient in units of $\sigma^{-2}$: a large penalty is a prior concentrated near zero, and $\lambda\to0$ recovers the flat prior. In statistics, mathematics and machine learning, **regularization** is "the process of adding information in order to solve an ill-posed problem or to prevent overfitting"; this is precisely imposing a prior opinion, without explicitly referring to a prior distribution. The Bayesian formulation adds two things: an uncertainty statement (the conditional posterior covariance $\sigma^2(X^{\mathsf T}X+\lambda I_k)^{-1}$, or the full posterior by Algorithm 12.4.1), and ways to choose $\lambda$ from the data (its marginal likelihood, or a **hyperprior** in a hierarchical model, [3.7.6](/3.7.6)).

### 12.5.3. Example: The Longley Data

**Example 12.5.1** The Longley data (16 years, 1947–1962) contain seven US macroeconomic series, famous for their extreme **multicollinearity**: the scatterplot matrix shows that GNP, population, year and employment are almost perfectly linearly related. We regress the GNP deflator on the other six variables (GNP, unemployed, armed forces, population, year, employed).

```r
summary(lm(GNP.deflator ~ ., longley))          # default Bayesian regression, unscaled
y <- longley$GNP.deflator
X <- scale(longley[, -1])
summary(lm(y ~ X))                              # scaled predictors
```

| Coefficient | Estimate (unscaled) | Std. error | Estimate (scaled) | Std. error | VIF |
|---|---|---|---|---|---|
| intercept | $2946.856$ | $5647.977$ | $101.681$ | $0.299$ | |
| GNP | $0.2635$ | $0.1082$ | $26.193$ | $10.750$ | $1214.6$ |
| Unemployed | $0.0365$ | $0.0302$ | $3.409$ | $2.826$ | $84.0$ |
| Armed.Forces | $0.0112$ | $0.0155$ | $0.777$ | $1.075$ | $12.2$ |
| Population | $-1.7370$ | $0.6738$ | $-12.083$ | $4.687$ | $230.9$ |
| Year | $-1.4188$ | $2.9446$ | $-6.755$ | $14.019$ | $2065.7$ |
| Employed | $0.2313$ | $1.3039$ | $0.812$ | $4.579$ | $220.4$ |

The residual standard error is $1.195$ on $9$ degrees of freedom and $R^2=0.9926$, yet only two coefficients have $\lvert t\rvert>2$, and population has a negative coefficient although the deflator rises with it. Scaling changes the coefficients and their standard errors by the factors $\operatorname{sd}(x_j)$ but not the $t$-values or the fit. Under the flat prior these are also the posterior means and standard deviations (up to the factor $\sqrt{9/7}$ of the $t_9$ variance): the posterior is extremely wide and strongly correlated in the directions in which the data carry almost no information, as the **variance inflation factors** of [3.3.11](/3.3.11) indicate.

Ridge regression on the standardized predictors:

```r
library(MASS)
gs <- seq(from = 0, to = 0.1, by = 0.0001)
m <- lm.ridge(GNP.deflator ~ ., longley, lambda = gs)
select(m)                                       # choose the ridge penalty
est <- data.frame(lambda = gs, t(m$coef))
est[round(est$lambda, 4) %in% c(.0068, .053, .0057), ]
```

`select` reports three data-based choices of $\lambda$: the modified Hoerl–Kennard–Baldwin estimator $0.00684$, the modified Lawless–Wang estimator $0.0527$, and the minimum of generalized **cross-validation** at $0.0057$. The coefficients (on the scale of predictors standardized by their root mean square, as `lm.ridge` does) are

| $\lambda$ | GNP | Unemployed | Armed.Forces | Population | Year | Employed |
|---|---|---|---|---|---|---|
| $0$ | $25.362$ | $3.301$ | $0.752$ | $-11.699$ | $-6.540$ | $0.787$ |
| $0.0057$ (GCV) | $17.220$ | $1.785$ | $0.445$ | $-9.047$ | $1.021$ | $-0.196$ |
| $0.0068$ (HKB) | $16.412$ | $1.676$ | $0.437$ | $-8.693$ | $1.549$ | $-0.195$ |
| $0.0530$ (L-W) | $7.173$ | $1.097$ | $0.719$ | $-2.912$ | $3.684$ | $1.424$ |

Penalties as small as $0.006$, compared with the diagonal entries $16$ of $X^{\mathsf T}X$, change the coefficients drastically, and the coefficient of year even changes sign. The reason is visible in the eigenvalues of $X^{\mathsf T}X$: the smallest is $0.0050$, so in the corresponding direction the ridge factor $d^2/(d^2+\lambda)$ is about $0.47$ at $\lambda=0.0057$, while the directions with large eigenvalues are hardly touched. In Bayesian terms, the likelihood is almost flat along the near-collinear directions, and there even a very weak prior (prior standard deviation $\sigma/\sqrt\lambda\approx13\sigma$ for each standardized coefficient) determines the posterior. The **ridge trace** shows the whole path.

![Ridge trace for the Longley data: coefficients of the six standardized predictors against the ridge penalty λ, with the λ chosen by generalized cross-validation, the HKB and the L-W estimators.](./plots/longley_ridge.py)

## 12.6. The Lasso and the Bayesian Lasso

### 12.6.1. The Lasso

The **lasso** (least absolute shrinkage and selection operator, Tibshirani 1996; [3.3.12](/3.3.12)) estimates $\boldsymbol{\beta}$ by $L_1$-penalized least squares:

$$
\hat{\boldsymbol{\beta}}^{L}=\operatorname*{arg\,min}_{\boldsymbol{\beta}}\Big\{(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})+\lambda\sum_{j=1}^k\lvert\beta_j\rvert\Big\}=\operatorname*{arg\,min}_{\boldsymbol{\beta}}\big\{\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2+\lambda\|\boldsymbol{\beta}\|_1\big\}.
$$
From the point of view of constrained optimization, minimizing $\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2$ subject to $\|\boldsymbol{\beta}\|_1\le t$ has, by the Lagrange multiplier method, the equivalent dual form of minimizing $\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2+\lambda(\|\boldsymbol{\beta}\|_1-t)$, with a one-to-one correspondence between $t$ and $\lambda\ge0$ on the relevant range.

### 12.6.2. Lasso and Ridge Compared

Both estimators are biased, and both shrink. Their difference is clearest with one observation $y\sim\mathcal{N}(\beta,1)$ (or an orthonormal design, where the problem separates into coordinates).

- Ridge: minimizing $(y-\beta)^2+\lambda\beta^2$ gives $\hat\beta^{R}=y/(1+\lambda)$, a proportional shrinkage that never reaches zero.
- Lasso: minimizing $(y-\beta)^2+\lambda\lvert\beta\rvert$ gives the soft-thresholding rule

$$
\hat\beta^{L}=\begin{cases}0,&\lvert y\rvert\le\lambda/2,\\ \operatorname{sgn}(y)\big(\lvert y\rvert-\lambda/2\big),&\text{otherwise}.\end{cases}
$$
Indeed, for $\beta\neq0$ the derivative $-2(y-\beta)+\lambda\operatorname{sgn}(\beta)$ vanishes at $\beta=y-\frac\lambda2\operatorname{sgn}(\beta)$, which has the sign of $\beta$ only if $\lvert y\rvert>\lambda/2$; otherwise the minimum is at the kink $\beta=0$.

| | Ridge | Lasso |
|---|---|---|
| Penalty / prior | $\lambda\sum\beta_j^2$ / normal | $\lambda\sum\lvert\beta_j\rvert$ / Laplace |
| Solution | analytic, $(X^{\mathsf T}X+\lambda I)^{-1}X^{\mathsf T}\boldsymbol{y}$ | no closed form in general (convex optimization, e.g. coordinate descent or LARS) |
| Shrinkage | by a factor: large coefficients lose more in absolute terms | by a constant $\lambda/2$: small coefficients are set exactly to zero, large ones keep their size up to $\lambda/2$ |
| Variable selection | no | yes |
| Geometry | circular constraint region | diamond with corners on the axes ([3.3.12](/3.3.12)) |

The Laplace prior is more peaked at zero and has heavier tails than the normal prior of the same variance (figure in §12.7.1), which is the prior counterpart of "more zeros, less shrinkage of large effects".

### 12.6.3. The Bayesian Lasso

**Definition 12.6.1 (Bayesian Lasso)** The **Bayesian lasso** (Park and Casella 2008) is the normal linear model $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$ with the conditional Laplace prior

$$
p(\boldsymbol{\beta}\mid\sigma^2)=\prod_{j=1}^k\frac{\lambda}{2\sqrt{\sigma^2}}\,\mathrm{e}^{-\lambda\lvert\beta_j\rvert/\sqrt{\sigma^2}},\qquad\text{that is,}\qquad\beta_j\mid\sigma^2\overset{\text{iid}}{\sim}\mathrm{Laplace}(0,\sigma/\lambda),
$$
and $p(\sigma^2)\propto\sigma^{-2}$ (or an inverse-gamma prior).

Here $\mathrm{Laplace}(0,\sigma/\lambda)$ is the **Laplace distribution** of [3.7.4](/3.7.4) with scale $\sigma/\lambda$, that is, rate $\lambda/\sigma$. Conditioning on $\sigma$ makes the posterior unimodal (Park and Casella show that an unconditional Laplace prior can give a multimodal posterior).

**Proposition 12.6.1** In the Bayesian lasso, for fixed $\sigma^2$ the posterior mode of $\boldsymbol{\beta}$ is the lasso estimate with penalty $2\sigma\lambda$.

**Proof** $-2\sigma^2\log p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})=\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2+2\sigma\lambda\sum_j\lvert\beta_j\rvert+\text{const}$. $\square$

Unlike ridge regression, the correspondence holds only for the mode: the prior is not conjugate, the posterior is not normal, and its mean differs from its mode. In particular the posterior mean and median are never exactly zero, so the Bayesian lasso shrinks but does not select variables by itself; in exchange it provides interval estimates and a principled choice of $\lambda$ (by marginal maximum likelihood or a hyperprior $\lambda^2\sim\Gamma(r,\delta)$, which is conditionally conjugate).

### 12.6.4. Gibbs Sampling for the Bayesian Lasso

*A direct approach.* The full conditional of one coefficient has the form

$$
p(\beta_j\mid\boldsymbol{\beta}_{-j},\sigma^2,\boldsymbol{y})\propto\exp\big(-a\beta_j^2+2b\beta_j-c\lvert\beta_j\rvert\big),\qquad a=\frac{\|\boldsymbol{x}_{\cdot j}\|^2}{2\sigma^2},\quad c=\frac{\lambda}{\sigma},
$$
with $b$ depending on the partial residuals. On $\beta_j\ge0$ and on $\beta_j<0$ this is a normal kernel, so the conditional is a two-component mixture of truncated normal distributions, which can be sampled exactly within a Gibbs (or Metropolis–Hastings) scheme. The procedure can be very inefficient when some of the $\beta_j$ are highly correlated in their posterior, because one-at-a-time updates then move in tiny steps ([3.7.10](/3.7.10)).

*Scale mixture of normals.* A more efficient sampler rests on an equivalent formulation of the Laplace prior.

**Proposition 12.6.2** For $a>0$ and $z\in\mathbb{R}$,

$$
\frac a2\,\mathrm{e}^{-a\lvert z\rvert}=\int_0^\infty\frac{1}{\sqrt{2\pi s}}\,\mathrm{e}^{-z^2/(2s)}\cdot\frac{a^2}{2}\,\mathrm{e}^{-a^2s/2}\,\mathrm{d}s:
$$
the Laplace distribution with rate $a$ is the normal $\mathcal{N}(0,s)$ mixed over $s\sim\mathrm{Exp}(a^2/2)$.

**Proof** Use the integral $\int_0^\infty s^{-1/2}\exp\big(-\frac{z^2}{2s}-\frac{a^2s}{2}\big)\,\mathrm{d}s=\frac{\sqrt{2\pi}}{a}\mathrm{e}^{-a\lvert z\rvert}$, which follows from the normalizing constant of the inverse Gaussian distribution below (or from the substitution $s=u^2$ and $\int_0^\infty\mathrm{e}^{-(pu^2+q/u^2)}\mathrm{d}u=\frac12\sqrt{\pi/p}\,\mathrm{e}^{-2\sqrt{pq}}$). $\square$

With $a=\lambda/\sigma$ and $s=\sigma^2\tau_j^2$, the Bayesian lasso becomes the hierarchical model

$$
\begin{aligned}
\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2&\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n),\\
\boldsymbol{\beta}\mid\sigma^2,\tau_1^2,\dots,\tau_k^2&\sim\mathcal{N}_k(\boldsymbol{0},\sigma^2D_\tau),\qquad D_\tau=\operatorname{diag}(\tau_1^2,\dots,\tau_k^2),\\
\tau_j^2&\overset{\text{iid}}{\sim}\mathrm{Exp}(\lambda^2/2),\qquad p(\sigma^2)\propto\sigma^{-2}:
\end{aligned}
$$
each coefficient gets its own normal prior variance, and integrating out $\tau_j^2$ gives back the Laplace prior. All full conditionals are now standard. One of them involves the following distribution.

**Definition 12.6.2 (Inverse Gaussian Distribution)** Let $\mu,\lambda'>0$. The **inverse Gaussian distribution** $\mathrm{InvGauss}(\mu,\lambda')$ has density

$$
p(w)=\sqrt{\frac{\lambda'}{2\pi w^3}}\exp\Big(-\frac{\lambda'(w-\mu)^2}{2\mu^2w}\Big),\qquad w>0,
$$
with mean $\mu$ and variance $\mu^3/\lambda'$. It is the distribution of the first passage time of a Brownian motion with positive drift (numpy: `rng.wald(mu, lambda')`).

**Algorithm 12.6.1 (Gibbs Sampler for the Bayesian Lasso)** Starting from $(\boldsymbol{\beta},\sigma^2,\boldsymbol{\tau})$, iterate:

1. $\boldsymbol{\beta}\mid\boldsymbol{y},\sigma^2,\boldsymbol{\tau}\sim\mathcal{N}_k\big(A_\tau^{-1}X^{\mathsf T}\boldsymbol{y},\ \sigma^2A_\tau^{-1}\big)$ with $A_\tau=X^{\mathsf T}X+D_\tau^{-1}$;
2. $\tau_j^{-2}\mid\boldsymbol{y},\boldsymbol{\beta},\sigma^2\sim\mathrm{InvGauss}\big(\lambda\sigma/\lvert\beta_j\rvert,\ \lambda^2\big)$ independently for $j=1,\dots,k$;
3. $\sigma^2\mid\boldsymbol{y},\boldsymbol{\beta},\boldsymbol{\tau}\sim\mathrm{Inv}\text{-}\Gamma\Big(\dfrac{n+k}{2},\ \dfrac{\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2+\boldsymbol{\beta}^{\mathsf T}D_\tau^{-1}\boldsymbol{\beta}}{2}\Big)$.

With centered $\boldsymbol{y}$ and a flat prior on an intercept that is integrated out, the shape in step 3 becomes $(n-1+k)/2$.

**Proof** Step 1 is Theorem 12.3.1 with $\boldsymbol{m}_0=\boldsymbol{0}$, $C_0=D_\tau$, given $\sigma^2$. For step 3 collect the powers of $\sigma^2$: $(\sigma^2)^{-n/2}$ from the likelihood, $(\sigma^2)^{-k/2}$ from the prior of $\boldsymbol{\beta}$ and $(\sigma^2)^{-1}$ from $p(\sigma^2)$, with the two quadratic forms in the exponent. For step 2, the factors involving $\tau_j^2$ are $(\tau_j^2)^{-1/2}\exp\big(-\frac{\beta_j^2}{2\sigma^2\tau_j^2}-\frac{\lambda^2\tau_j^2}{2}\big)$; with $w=\tau_j^{-2}$ and the Jacobian $w^{-2}$ the density of $w$ is proportional to $w^{-3/2}\exp\big(-\frac{\beta_j^2}{2\sigma^2}w-\frac{\lambda^2}{2w}\big)$, and the inverse Gaussian kernel $w^{-3/2}\exp\big(-\frac{\lambda'w}{2\mu^2}-\frac{\lambda'}{2w}\big)$ matches with $\lambda'=\lambda^2$, $\mu^2=\lambda^2\sigma^2/\beta_j^2$. $\square$

Step 1 updates the whole vector $\boldsymbol{\beta}$ at once (a blocked Gibbs step), which is what makes this sampler efficient under strong posterior correlation. R packages for Bayesian shrinkage regression include horseshoe, monomvn (`blasso`) and Nprior.

**Example 12.6.1** For the Longley data with standardized predictors, the figure shows the posterior medians of the six coefficients from Algorithm 12.6.1 as $\lambda$ increases. For small $\lambda$ they are close to least squares. As $\lambda$ grows, the coefficient of year, the most poorly determined one, changes first and even changes sign, as in the ridge trace; population and GNP shrink strongly as $\lambda$ approaches $1$; for large $\lambda$ all coefficients shrink toward zero together. The paths are smooth, without the exits to exactly zero of the lasso path. Even $\lambda=0.01$ (prior scale $100\sigma$) moves the coefficient of year from $-6.8$ to about $-5$, because the likelihood is so flat along the collinear directions.

![Bayesian lasso for the Longley data: posterior medians of the six standardized coefficients from the Park–Casella Gibbs sampler against λ (log scale); squares at the left mark the least squares estimates.](./plots/bayesian_lasso.py)

## 12.7. Other Shrinkage and Variable-Selection Priors

There are many possible ways to formulate a prior for $\boldsymbol{\beta}$ that reflects prior knowledge, in particular the belief that most coefficients are negligible and a few are large (sparsity). Two families are popular.

### 12.7.1. The Horseshoe Prior

**Definition 12.7.1 (Horseshoe Prior)** The **horseshoe prior** (Carvalho, Polson and Scott 2009) is the scale mixture

$$
\beta_j\mid\lambda_j,\tau\sim\mathcal{N}(0,\lambda_j^2\tau^2),\qquad\lambda_j\overset{\text{iid}}{\sim}\mathrm{Cauchy}^+(0,1),
$$
where $\mathrm{Cauchy}^+(0,1)$ is the half-Cauchy distribution (the absolute value of a standard Cauchy variable). The $\lambda_j$ are *local shrinkage parameters*, one per coefficient, and $\tau$ is the *global shrinkage parameter*, chosen by the user or given its own prior.

Like the Bayesian lasso it is a normal scale mixture, but with a much heavier-tailed mixing distribution. Two properties make it attractive.

- *Tails.* The horseshoe density has polynomial tails ($p(\beta)\asymp\beta^{-2}$, like a **Cauchy distribution**), whereas the Laplace prior has exponential tails. Strong signals are therefore left almost unshrunk.
- *Spike.* Near zero the horseshoe density is unbounded (it grows like $\log(1/\lvert\beta\rvert)$), so it shrinks the coefficients that are really zero more strongly than the Laplace prior.

The name comes from the implied prior of the shrinkage weight $\kappa_j=1/(1+\lambda_j^2)$ (for $\tau=\sigma=1$), the fraction by which the posterior mean pulls an observation toward zero: it is $\mathrm{Beta}(\frac12,\frac12)$, a horseshoe-shaped density that puts its mass near $\kappa_j=0$ (no shrinkage) and $\kappa_j=1$ (total shrinkage). With the half-Cauchy written as a scale mixture of inverse-gamma distributions, all full conditionals are standard and Gibbs sampling is straightforward.

![Priors for regression coefficients: normal and Laplace densities with variance 1, the standard Cauchy and the horseshoe (τ = 1), near zero (left) and in the tails on log–log axes (middle); right: estimate of β from one observation y ~ N(β, 1) under least squares, ridge (λ = 1) and lasso (λ = 2) penalties.](./plots/shrinkage.py)

### 12.7.2. Spike-and-Slab Priors

Shrinkage priors are continuous. For variable selection proper we can let each coefficient be exactly zero with positive probability.

**Definition 12.7.2 (Spike-and-Slab Prior)** Let $\gamma_j\in\{0,1\}$ indicate whether the $j$-th variable is in the model. The **spike-and-slab prior** is

$$
\beta_j\mid\gamma_j\sim(1-\gamma_j)\,\delta_0+\gamma_j\,f(\beta_j),\qquad\gamma_j\overset{\text{iid}}{\sim}\mathrm{Ber}(\alpha),
$$
a **mixture distribution** of a point mass $\delta_0$ at zero (the spike) and a continuous density $f$ (the slab), usually with $\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_0,s_0^2)$.

For instance $f=\mathcal{N}(0,\tau^2\sigma^2)$. Write $\lvert\boldsymbol{\gamma}\rvert=\sum_j\gamma_j$ for the number of included variables, $X_{\boldsymbol{\gamma}}$ for the columns of $X$ with $\gamma_j=1$ and $\boldsymbol{\beta}_{\boldsymbol{\gamma}}$ for the corresponding coefficients (the others are zero). The joint posterior is

$$
\begin{aligned}
p(\boldsymbol{\beta}_{\boldsymbol{\gamma}},\boldsymbol{\gamma},\sigma^2\mid\boldsymbol{y})\propto{}&\alpha^{\lvert\boldsymbol{\gamma}\rvert}(1-\alpha)^{k-\lvert\boldsymbol{\gamma}\rvert}(2\pi\tau^2)^{-\lvert\boldsymbol{\gamma}\rvert/2}(\sigma^2)^{-(n+\nu_0+\lvert\boldsymbol{\gamma}\rvert)/2-1}\\
&\times\exp\Big(-\frac{1}{2\sigma^2}\|\boldsymbol{y}-X_{\boldsymbol{\gamma}}\boldsymbol{\beta}_{\boldsymbol{\gamma}}\|^2-\frac{1}{2\sigma^2\tau^2}\|\boldsymbol{\beta}_{\boldsymbol{\gamma}}\|^2-\frac{\nu_0s_0^2}{2\sigma^2}\Big).
\end{aligned}
$$
A Gibbs sampler can alternate between $\beta_j$ and $\gamma_j$, but it is not very efficient: when $\beta_j$ is far from zero, $\gamma_j=0$ is almost impossible given $\beta_j$, and vice versa, so the indicators rarely change. A **collapsed Gibbs sampler** ([3.7.10](/3.7.10)) integrates $\boldsymbol{\beta}_{\boldsymbol{\gamma}}$ and $\sigma^2$ out analytically.

**Proposition 12.7.1** With the normal slab $f=\mathcal{N}(0,\tau^2\sigma^2)$ and $V_{\boldsymbol{\gamma}}=X_{\boldsymbol{\gamma}}^{\mathsf T}X_{\boldsymbol{\gamma}}+I/\tau^2$,

$$
p(\boldsymbol{\gamma}\mid\boldsymbol{y})\propto\Big(\frac{\alpha}{\tau(1-\alpha)}\Big)^{\lvert\boldsymbol{\gamma}\rvert}\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}\Big(\boldsymbol{y}^{\mathsf T}\big(I_n-X_{\boldsymbol{\gamma}}V_{\boldsymbol{\gamma}}^{-1}X_{\boldsymbol{\gamma}}^{\mathsf T}\big)\boldsymbol{y}+\nu_0s_0^2\Big)^{-(n+\nu_0)/2}.
$$

**Proof** Completing the square, $\|\boldsymbol{y}-X_{\boldsymbol{\gamma}}\boldsymbol{\beta}_{\boldsymbol{\gamma}}\|^2+\|\boldsymbol{\beta}_{\boldsymbol{\gamma}}\|^2/\tau^2=(\boldsymbol{\beta}_{\boldsymbol{\gamma}}-\boldsymbol{\mu})^{\mathsf T}V_{\boldsymbol{\gamma}}(\boldsymbol{\beta}_{\boldsymbol{\gamma}}-\boldsymbol{\mu})+\boldsymbol{y}^{\mathsf T}(I_n-X_{\boldsymbol{\gamma}}V_{\boldsymbol{\gamma}}^{-1}X_{\boldsymbol{\gamma}}^{\mathsf T})\boldsymbol{y}$ with $\boldsymbol{\mu}=V_{\boldsymbol{\gamma}}^{-1}X_{\boldsymbol{\gamma}}^{\mathsf T}\boldsymbol{y}$. Integrating over $\boldsymbol{\beta}_{\boldsymbol{\gamma}}$ gives $(2\pi\sigma^2)^{\lvert\boldsymbol{\gamma}\rvert/2}\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}$, which cancels the factor $(2\pi)^{-\lvert\boldsymbol{\gamma}\rvert/2}$ and the power $(\sigma^2)^{-\lvert\boldsymbol{\gamma}\rvert/2}$ and leaves $\tau^{-\lvert\boldsymbol{\gamma}\rvert}$. The remaining integral $\int_0^\infty(\sigma^2)^{-(n+\nu_0)/2-1}\exp(-Q/(2\sigma^2))\,\mathrm{d}\sigma^2$ is proportional to $Q^{-(n+\nu_0)/2}$. $\square$

The collapsed sampler updates each $\gamma_j$ from $p(\gamma_j\mid\boldsymbol{\gamma}_{-j},\boldsymbol{y})$, a two-point distribution computed from this formula, and afterwards draws $\sigma^2$ and $\boldsymbol{\beta}_{\boldsymbol{\gamma}}$ from their conditional posteriors given $\boldsymbol{\gamma}$ when needed. The output gives posterior model probabilities and the posterior inclusion probability $\mathbb{P}(\gamma_j=1\mid\boldsymbol{y})$ of each variable. Another choice is a Laplace slab, $f(\beta)=\frac\tau2\mathrm{e}^{-\tau\lvert\beta\rvert}$: Yuan and Lin (2005) showed that, with a suitable prior on $\boldsymbol{\gamma}$ and under conditions on the design, the model of highest posterior probability among the $2^k$ models is exactly the set of variables selected by the lasso.

## 12.8. Zellner's g-Prior

### 12.8.1. Definition and Posterior

**Definition 12.8.1 (Zellner's g-Prior)** For $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$ with $X$ of full rank $k$, **Zellner's g-prior** with prior mean $\boldsymbol{b}_0$ and $g>0$ is

$$
\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k\big(\boldsymbol{b}_0,\ g\sigma^2(X^{\mathsf T}X)^{-1}\big),
$$
usually combined with $p(\sigma^2)\propto\sigma^{-2}$.

**Theorem 12.8.1** Under the g-prior with $p(\sigma^2)\propto\sigma^{-2}$, with $\hat{\boldsymbol{\beta}}=(X^{\mathsf T}X)^{-1}X^{\mathsf T}\boldsymbol{y}$ and $s^2=\frac{1}{n-k}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})^{\mathsf T}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})$,

$$
\begin{aligned}
\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}&\sim\mathcal{N}_k\Big(\frac{g}{g+1}\Big(\frac{\boldsymbol{b}_0}{g}+\hat{\boldsymbol{\beta}}\Big),\ \frac{\sigma^2g}{g+1}(X^{\mathsf T}X)^{-1}\Big),\\
\sigma^2\mid\boldsymbol{y}&\sim\mathrm{Inv}\text{-}\chi^2\Big(n,\ \frac1n\Big[(n-k)s^2+\frac{1}{g+1}(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)\Big]\Big),\\
\boldsymbol{\beta}\mid\boldsymbol{y}&\sim t_n\Big(\frac{g}{g+1}\Big(\frac{\boldsymbol{b}_0}{g}+\hat{\boldsymbol{\beta}}\Big),\ \frac1n\frac{g}{g+1}\Big[(n-k)s^2+\frac{1}{g+1}(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)\Big](X^{\mathsf T}X)^{-1}\Big).
\end{aligned}
$$
Consequently

$$
\mathbb{E}(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})=\frac{1}{g+1}\boldsymbol{b}_0+\frac{g}{g+1}\hat{\boldsymbol{\beta}},\qquad\mathbb{E}(\sigma^2\mid\boldsymbol{y})=\frac{(n-k)s^2+\frac{1}{g+1}(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)}{n-2}.
$$

**Proof** Apply Theorem 12.3.1 with $\boldsymbol{m}_0=\boldsymbol{b}_0$, $C_0=g(X^{\mathsf T}X)^{-1}$ and $\nu_0=0$: $C_n=(\frac1gX^{\mathsf T}X+X^{\mathsf T}X)^{-1}=\frac{g}{g+1}(X^{\mathsf T}X)^{-1}$, $\boldsymbol{m}_n=C_n(\frac1gX^{\mathsf T}X\boldsymbol{b}_0+X^{\mathsf T}X\hat{\boldsymbol{\beta}})=\frac{g}{g+1}(\frac{\boldsymbol{b}_0}{g}+\hat{\boldsymbol{\beta}})$, $\nu_n=n$, and $\nu_ns_n^2$ equals the residual sum of squares plus the quadratic form $(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}(C_0+V_\beta)^{-1}(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)$ with $(C_0+V_\beta)^{-1}=\frac{1}{g+1}X^{\mathsf T}X$ (decompose $\boldsymbol{y}-X\boldsymbol{b}_0$ into the residual and $X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)$). The mean of $\mathrm{Inv}\text{-}\chi^2(\nu,s^2)$ is $\frac{\nu}{\nu-2}s^2$. $\square$

The posterior mean is a weighted average of the prior mean and the least squares estimate with the scalar weights $\frac{1}{g+1}$ and $\frac{g}{g+1}$, the same for every coefficient; $\frac{g}{g+1}$ is called the *shrinkage factor*. The degrees of freedom of $\sigma^2\mid\boldsymbol{y}$ and of the $t$ marginal are $n$, not $n-k$: the proper prior on all $k$ coefficients contributes $k$ "observations" of $\sigma^2$ through the term $(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)/(g+1)$. If, as is usual, the intercept gets a separate flat prior (§12.9.1), one degree of freedom is lost and they become $n-1$.

### 12.8.2. Why the g-Prior Is Attractive

- *It reflects the information in the design.* The prior covariance is $g$ times the sampling covariance $\sigma^2(X^{\mathsf T}X)^{-1}$ of $\hat{\boldsymbol{\beta}}$: the prior is the posterior from a hypothetical earlier experiment with the same design matrix and $1/g$ times the precision. In the **principal component analysis** of $X$, $X^{\mathsf T}X=U\operatorname{diag}(d_1^2,\dots,d_k^2)U^{\mathsf T}$, the prior variance of the component along $\boldsymbol{u}_j$ is $g\sigma^2/d_j^2$, large exactly in the directions that the data determine poorly, so the prior never dominates the likelihood in one direction while being negligible in another. The prior is also invariant under linear reparametrizations $X\mapsto XA$ of the explanatory variables.
- *Analytical results.* Its simplicity gives closed-form posteriors (Theorem 12.8.1) and closed-form marginal likelihoods (§12.8.3).
- *Model comparison.* There is only one free parameter, $g$, for all linear regression models, however many coefficients they have, which gives a default family of priors for comparing models (§12.9).

### 12.8.3. Choosing g

From Theorem 12.8.1:

- $g=1$ puts equal weight on the prior and the likelihood: the posterior mean is $(\boldsymbol{b}_0+\hat{\boldsymbol{\beta}})/2$;
- $g=n$ means that the prior has the weight of one observation (since $X^{\mathsf T}X$ is the information of $n$ observations), the *unit information prior*, which is closely related to BIC;
- $g\to\infty$ recovers a flat prior on $\boldsymbol{\beta}$: the conditional posterior tends to $\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta)$ (while $\sigma^2\mid\boldsymbol{y}$ keeps $n$ degrees of freedom, as under the prior $(\sigma^2)^{-(k/2+1)}$);
- cross-validation;
- the **empirical Bayes** estimate $\hat g^{\mathrm{EB}}=\arg\max_gp(\boldsymbol{y}\mid g)$, using the closed-form marginal likelihood below;
- a prior on $g$ and a fully Bayesian analysis (§12.9.5).

For the marginal likelihood we use the standard setup for model comparison: the model has an intercept with a flat prior, the other $k$ columns of $X$ are centered, $\boldsymbol{b}_0=\boldsymbol{0}$,

$$
\boldsymbol{y}\sim\mathcal{N}_n(\alpha\boldsymbol{1}_n+X\boldsymbol{\beta},\sigma^2I_n),\qquad\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k\big(\boldsymbol{0},g\sigma^2(X^{\mathsf T}X)^{-1}\big),\qquad p(\alpha,\sigma^2)\propto\sigma^{-2}.
$$

**Proposition 12.8.1** In this model, with $R^2=1-\dfrac{(\boldsymbol{y}-\hat{\boldsymbol{y}})^{\mathsf T}(\boldsymbol{y}-\hat{\boldsymbol{y}})}{(\boldsymbol{y}-\bar y\boldsymbol{1}_n)^{\mathsf T}(\boldsymbol{y}-\bar y\boldsymbol{1}_n)}$ the usual **coefficient of determination** of the least squares fit,

$$
p(\boldsymbol{y}\mid g)=\frac{\Gamma\big(\frac{n-1}{2}\big)}{\pi^{(n-1)/2}\,n^{1/2}}\,\|\boldsymbol{y}-\bar y\boldsymbol{1}_n\|^{-(n-1)}\,\frac{(1+g)^{(n-1-k)/2}}{\big(1+g(1-R^2)\big)^{(n-1)/2}}.
$$

**Proof** Write $S_{yy}=\|\boldsymbol{y}-\bar y\boldsymbol{1}_n\|^2$ and $P_X=X(X^{\mathsf T}X)^{-1}X^{\mathsf T}$. Since $X$ is centered, $\boldsymbol{1}_n^{\mathsf T}X=\boldsymbol{0}$; integrating the flat prior on $\alpha$ out of the likelihood gives the factor $(2\pi\sigma^2)^{1/2}n^{-1/2}$ and replaces $\boldsymbol{y}$ by the centered $\boldsymbol{y}_c$, which lives in the $(n-1)$-dimensional complement of $\boldsymbol{1}_n$. There, given $\sigma^2$, $X\boldsymbol{\beta}\sim\mathcal{N}(\boldsymbol{0},g\sigma^2P_X)$, so $\boldsymbol{y}_c$ has covariance $\sigma^2(I+gP_X)$, with determinant $(1+g)^k\sigma^{2(n-1)}$ and inverse $\sigma^{-2}(I-\frac{g}{1+g}P_X)$. Since $\boldsymbol{y}_c^{\mathsf T}P_X\boldsymbol{y}_c=R^2S_{yy}$,

$$
p(\boldsymbol{y}\mid\sigma^2,g)=(2\pi\sigma^2)^{-(n-1)/2}n^{-1/2}(1+g)^{-k/2}\exp\Big(-\frac{Q}{2\sigma^2}\Big),\qquad Q=S_{yy}\frac{1+g(1-R^2)}{1+g}.
$$
Finally $\int_0^\infty(\sigma^2)^{-(n-1)/2-1}\mathrm{e}^{-Q/(2\sigma^2)}\,\mathrm{d}\sigma^2=\Gamma\big(\frac{n-1}{2}\big)(Q/2)^{-(n-1)/2}$; collecting the factors gives the formula. $\square$

Only $R^2$, $k$ and $g$ depend on the model; the other factors are common to all models with the same $\boldsymbol{y}$ and cancel in Bayes factors.

**Example 12.8.1** For the Longley data the function `zlm` (package BMS) fits the normal-conjugate linear model with Zellner's g-prior and mean-zero coefficient priors, on the unscaled data.

```r
library(BMS)
m <- zlm(GNP.deflator ~ ., longley, g = "UIP")   # unit information prior, g = n
summary(m)
```

With $g=n=16$ the shrinkage factor is $16/17=0.941$, and the posterior means and standard deviations (from the $t_{15}$ marginal) are

| | GNP | Unemployed | Armed.Forces | Population | Year | Employed |
|---|---|---|---|---|---|---|
| Posterior mean | $0.2480$ | $0.03434$ | $0.01050$ | $-1.6349$ | $-1.3353$ | $0.2177$ |
| Posterior SD | $0.2610$ | $0.07300$ | $0.03730$ | $1.6264$ | $7.1075$ | $3.1474$ |

and the posterior mean of the intercept is $2779.49$. Every posterior mean is $0.941$ times the least squares estimate of Example 12.5.1. The posterior standard deviations are more than twice the least squares standard errors, because shrinking the large coefficients by $6\%$ leaves part of the regression sum of squares unexplained: $\mathbb{E}(\sigma^2\mid\boldsymbol{y})=\big(\mathrm{SSE}+\mathrm{SSR}/(g+1)\big)/(n-3)=(12.84+1734.02/17)/13=8.83$, against $s^2=1.43$. This shows a weakness of a fixed $g$ when $R^2$ is close to $1$, taken up in §12.9.4. (BMS reports the log marginal likelihood up to an additive constant common to all models.)

## 12.9. Bayesian Model Comparison

### 12.9.1. Bayes Factors under the g-Prior

Consider two models with design matrices $X_1$ and $X_2$ (not including the intercept, centered) of dimensions $n\times k_1$ and $n\times k_2$:

$$
M_1:\ \boldsymbol{y}\sim\mathcal{N}_n(\alpha\boldsymbol{1}_n+X_1\boldsymbol{\beta}_1,\sigma^2I_n),\quad\boldsymbol{\beta}_1\mid\sigma^2\sim\mathcal{N}_{k_1}\big(\boldsymbol{0},g_1\sigma^2(X_1^{\mathsf T}X_1)^{-1}\big),\quad p(\alpha,\sigma^2)\propto\sigma^{-2},
$$
and $M_2$ likewise with $X_2,\boldsymbol{\beta}_2,g_2$. The common parameters $\alpha$ and $\sigma^2$, which have the same meaning in both models, get the same improper prior; this is acceptable because their arbitrary constant cancels in the ratio, whereas the coefficients that differ between the models must have proper priors ([3.7.8, §8.8.5](/3.7.8#sec-8.8.5)). Most commonly we select among nested models, that is, we decide which explanatory variables are relevant. Let $\boldsymbol{\gamma}\in\{0,1\}^k$ be an indicator vector encoding which components of $\boldsymbol{\beta}$ are used, for example $\boldsymbol{\gamma}=(0,0,1,0,1,1,\dots,0)^{\mathsf T}$, and let $M_{\boldsymbol{\gamma}}:\boldsymbol{y}=\alpha\boldsymbol{1}_n+X_{\boldsymbol{\gamma}}\boldsymbol{\beta}_{\boldsymbol{\gamma}}+\boldsymbol{\varepsilon}$ have $k_{\boldsymbol{\gamma}}$ coefficients and coefficient of determination $R_{\boldsymbol{\gamma}}^2$. By Definition 8.8.1 and Proposition 12.8.1, for fixed $g$,

$$
\mathrm{BF}(M_{\boldsymbol{\gamma}};M_{\boldsymbol{\gamma}'})=\frac{p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}},g)}{p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}'},g)},\qquad p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}},g)\propto\frac{(1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}}{\big(1+g(1-R_{\boldsymbol{\gamma}}^2)\big)^{(n-1)/2}}.
$$
Zellner's g-prior thus provides a relatively simple way to construct default priors for model comparison: one constant $g$ specifies the prior in every model, and the Bayes factor depends on the data only through the $R^2$ values.

### 12.9.2. Why the Marginal Likelihood?

A more complex model always fits better: in nested models the maximized likelihood increases with the number of parameters, which is **overfitting**, and frequentist statistics has developed many ways of penalizing the likelihood for complexity (adjusted $R^2$, $C_p$, AIC, BIC; [3.3.11](/3.3.11)). In the Bayesian framework the marginal likelihood has a natural built-in penalty for more complex models (the Bayesian Occam's razor).

- *Intuition.* The marginal likelihood $p(\boldsymbol{y}\mid M)=\int p(\boldsymbol{y}\mid\theta,M)p(\theta\mid M)\,\mathrm{d}\theta$ is the likelihood averaged with respect to the prior. As the complexity of the model increases, the prior is spread more thinly over both the "good" and the "bad" parameter values. Spreading the prior over too many possibilities places too little prior mass on the good ones, and the marginal likelihood decreases: plotted against model complexity, the maximized likelihood keeps increasing while the marginal likelihood rises and then falls.
- *An identity.* From Bayes' rule, $p(\boldsymbol{y}\mid M)=p(\boldsymbol{y}\mid\theta,M)p(\theta\mid M)/p(\theta\mid\boldsymbol{y},M)$ for every $\theta$, so

$$
\log p(\boldsymbol{y}\mid M)=\underbrace{\log p(\boldsymbol{y}\mid\theta,M)}_{\text{increases with model complexity}}+\underbrace{\log p(\theta\mid M)-\log p(\theta\mid\boldsymbol{y},M)}_{\text{negative near the posterior mode}}.
$$
The second part is negative because the posterior is generally more concentrated than the prior: given the data, the posterior "sharpens" relative to the prior, and the more parameters, the more it sharpens. Evaluated at the posterior mode, the second part is the logarithm of the ratio of prior to posterior density, a penalty that grows with the number of parameters; the **Bayesian information criterion** ([3.7.8, §8.8.6](/3.7.8#sec-8.8.6)) is its large-sample form, a penalty of $\frac{k}{2}\log n$ for $k$ parameters.

### 12.9.3. Example: Longley Data

**Example 12.9.1** The function `BayesReg` (package bayess) fits the g-prior model with $g=n$ on scaled data (each predictor centered and divided by its standard deviation with divisor $n$) and, for each variable, reports $\log_{10}$ of the Bayes factor of the full model against the model without that variable, computed as the ratio of the two marginal likelihoods with $g_1=g_2$:

```r
library(bayess)
m <- BayesReg(longley$GNP.deflator, longley[, -1], g = nrow(longley))
```

| Variable | GNP | Unemployed | Armed.Forces | Population | Year | Employed |
|---|---|---|---|---|---|---|
| Posterior mean | $23.870$ | $3.107$ | $0.708$ | $-11.011$ | $-6.156$ | $0.740$ |
| $\log_{10}\mathrm{BF}(\text{full};\text{without }x_j)$ | $-0.397$ | $-0.560$ | $-0.595$ | $-0.371$ | $-0.606$ | $-0.614$ |

The posterior means are $\frac{16}{17}$ of the least squares estimates on this scale ($\lambda=0$ row of Example 12.5.1), and $\mathbb{E}(\sigma^2\mid\boldsymbol{y})=8.83$ as in Example 12.8.1. All six Bayes factors are below $1$: for every variable, the model without it is favored over the full model, by factors between $10^{0.37}=2.4$ and $10^{0.61}=4.1$, although the full model has $R^2=0.993$. This is multicollinearity in Bayesian terms: given the others, each variable adds almost nothing to the fit, so its prior spreads mass in vain. The full model is nevertheless overwhelmingly better than the null model ($\log_{10}\mathrm{BF}=5.17$). Comparing all $2^6=64$ models with the same $g=n$ and equal prior probabilities, the best single-variable models, GNP alone ($R^2=0.983$, posterior probability $0.15$) and year alone ($0.14$), lead, followed by many two-variable models; the posterior inclusion probabilities are $0.52$ for GNP and $0.51$ for year, and $0.23$–$0.29$ for the others. GNP and year, nearly collinear ($r=0.995$), are substitutes, and the data cannot say which one matters.

### 12.9.4. The Information Paradox

Let $M_N$ denote the null model (intercept only, $R^2=0$, $k=0$). With a fixed $g$,

$$
\mathrm{BF}(M_{\boldsymbol{\gamma}};M_N)=\frac{(1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}}{\big(1+g(1-R_{\boldsymbol{\gamma}}^2)\big)^{(n-1)/2}}\ \longrightarrow\ (1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}\qquad\text{as }R_{\boldsymbol{\gamma}}^2\to1.
$$
Letting $R^2\to1$ means considering data sets that fit the model better and better, and we would expect the evidence for $M_{\boldsymbol{\gamma}}$ against the null model to grow without bound. However, the Bayes factor converges to a constant.

**Definition 12.9.1 (Information Paradox)** The **information paradox** (Liang et al. 2008) is the property of Bayes factors under a g-prior with fixed $g$ that $\mathrm{BF}(M_{\boldsymbol{\gamma}};M_N)$ stays bounded as $R_{\boldsymbol{\gamma}}^2\to1$, even though the evidence against the null model becomes overwhelming.

The cause is the fixed prior scale: when the coefficients are huge relative to $\sigma$ (which is what $R^2\to1$ means), a prior with fixed $g$ is too concentrated to accommodate them. The opposite limit is also paradoxical: for fixed data, letting $g\to\infty$ (a vaguer and vaguer prior on $\boldsymbol{\beta}$) sends $\mathrm{BF}(M_{\boldsymbol{\gamma}};M_N)\to0$, so the null model is always chosen, an instance of Bartlett's paradox and **Lindley's paradox** ([3.7.8, §8.8.4](/3.7.8#sec-8.8.4)). Neither a small nor a large fixed $g$ is safe; $g$ should adapt to the data.

### 12.9.5. Empirical Bayes and Fully Bayesian Choices of g

*Empirical Bayes.* To avoid the information paradox we may use a different $g$ for each model, estimated by maximizing its marginal likelihood:

$$
\mathrm{BF}^{\mathrm{EB}}(M_{\boldsymbol{\gamma}};M_{\boldsymbol{\gamma}'})=\frac{p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}},\hat g_{\boldsymbol{\gamma}}^{\mathrm{EB}})}{p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}'},\hat g_{\boldsymbol{\gamma}'}^{\mathrm{EB}})}.
$$

**Proposition 12.9.1** The empirical Bayes estimate of $g$ in model $M_{\boldsymbol{\gamma}}$ is

$$
\hat g_{\boldsymbol{\gamma}}^{\mathrm{EB}}=\max(F_{\boldsymbol{\gamma}}-1,\ 0),\qquad F_{\boldsymbol{\gamma}}=\frac{R_{\boldsymbol{\gamma}}^2/k_{\boldsymbol{\gamma}}}{(1-R_{\boldsymbol{\gamma}}^2)/(n-1-k_{\boldsymbol{\gamma}})},
$$
the usual $F$ statistic of the model, and $\mathrm{BF}^{\mathrm{EB}}(M_{\boldsymbol{\gamma}};M_N)\to\infty$ as $R_{\boldsymbol{\gamma}}^2\to1$.

**Proof** The derivative of $\ell(g)=\frac{n-1-k}{2}\log(1+g)-\frac{n-1}{2}\log\big(1+g(1-R^2)\big)$ vanishes where $(n-1-k)\big(1+g(1-R^2)\big)=(n-1)(1-R^2)(1+g)$, that is, at $g=\frac{(n-1)R^2-k}{k(1-R^2)}=F-1$; $\ell'$ is positive before this point and negative after it, and if $F\le1$ the maximum over $g\ge0$ is at $0$. As $R^2\to1$, $\hat g\approx F\to\infty$ while $\hat g(1-R^2)\to\frac{n-1-k}{k}$ stays bounded, so the numerator $(1+\hat g)^{(n-1-k)/2}$ of the Bayes factor tends to infinity and the denominator stays bounded. (For the null model $\hat g_N$ is irrelevant, since $p(\boldsymbol{y}\mid M_N)$ does not depend on $g$.) $\square$

So this method does not suffer from the information paradox. For the Longley data the full model has $F=202.5$ and $\hat g^{\mathrm{EB}}=201.5$, much larger than the unit information choice $g=16$, and $\log_{10}\mathrm{BF}^{\mathrm{EB}}(\text{full};M_N)=7.42$ instead of $5.17$.

*Fully Bayesian.* Empirical Bayes is not fully Bayesian: the data are used twice, once to choose $g$ and once to compute the posterior, which leads to over-confidence in the posterior. The Bayesian alternative is a prior $p(g)$, with

$$
p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}})=\int_0^\infty p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}},g)\,p(g)\,\mathrm{d}g.
$$
By monotone convergence, the Bayes factor against the null model tends to $\int(1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}p(g)\,\mathrm{d}g$ as $R_{\boldsymbol{\gamma}}^2\to1$, so to avoid the information paradox we need, equivalently,

$$
\int_0^\infty(1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}\,p(g)\,\mathrm{d}g=\infty.
$$
One choice of $p(g)$ that satisfies this is the *Zellner–Siow prior*

$$
p(g)\propto g^{-3/2}\mathrm{e}^{-n/(2g)},\qquad\text{that is,}\qquad g\sim\mathrm{Inv}\text{-}\Gamma\Big(\frac12,\frac n2\Big),
$$
whose tail $g^{-3/2}$ makes the integral diverge whenever $n-1-k_{\boldsymbol{\gamma}}\ge1$. It also gives a good prior for $\boldsymbol{\beta}$: since $\boldsymbol{\beta}\mid g,\sigma^2$ is normal and $g=n/u$ with $u\sim\chi^2_1$, the marginal prior $p(\boldsymbol{\beta}\mid\sigma^2)=\int p(\boldsymbol{\beta}\mid g,\sigma^2)p(g)\,\mathrm{d}g$ is the multivariate Cauchy distribution $t_1\big(\boldsymbol{0},n\sigma^2(X^{\mathsf T}X)^{-1}\big)$, the heavy-tailed default prior that Jeffreys proposed for testing. The marginal likelihood is then a one-dimensional integral over $g$, easily computed numerically. The figure compares the four choices.

![Bayes factor of a model with k = 6 predictors against the null model (n = 16) as the fit improves, on the scale −log10(1 − R²): with fixed g = n and g = 1000 the Bayes factor levels off at (1 + g)^((n−1−k)/2) (dotted lines), the information paradox; with the empirical Bayes g and with the Zellner–Siow prior on g it grows without bound.](./plots/info_paradox.py)

## 12.10. Other Error Covariance Structures

The error structure of the observations does not have to be independent with equal variance. In general

$$
\boldsymbol{y}\mid\boldsymbol{\beta},\Sigma_y\sim\mathcal{N}_n(X\boldsymbol{\beta},\Sigma_y),
$$
where $\Sigma_y$ is a symmetric positive definite matrix. It can come from many different approaches, of increasing generality.

### 12.10.1. Covariance Known up to a Scalar Factor

Let $\Sigma_y=\sigma^2Q_y$, where $Q_y$ is a known fixed matrix and $\sigma^2$ is unknown. Inference reduces to what we have seen before. Let $Q_y^{1/2}$ be a matrix square root of $Q_y$, for example the Cholesky factor with $Q_y^{1/2}(Q_y^{1/2})^{\mathsf T}=Q_y$. Then

$$
Q_y^{-1/2}\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(Q_y^{-1/2}X\boldsymbol{\beta},\sigma^2I_n),
$$
an ordinary regression of $Q_y^{-1/2}\boldsymbol{y}$ on $Q_y^{-1/2}X$. For example, with the non-informative prior $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$, Theorem 12.2.1 applies with

$$
\hat{\boldsymbol{\beta}}=(X^{\mathsf T}Q_y^{-1}X)^{-1}X^{\mathsf T}Q_y^{-1}\boldsymbol{y},\qquad V_\beta=(X^{\mathsf T}Q_y^{-1}X)^{-1},\qquad s^2=\frac{1}{n-k}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})^{\mathsf T}Q_y^{-1}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}}),
$$
the **generalized least squares** estimate and its residual variance. The matrix inverses need not be computed directly: $Q_y^{-1/2}$ is usually obtained from the Cholesky decomposition or the **singular value decomposition** of $Q_y$, and the products are computed by solving triangular systems.

One example where this approach is reasonable is **weighted least squares** ([3.3.12](/3.3.12)), with

$$
Q_y=\operatorname{diag}\Big(\frac{1}{w_1},\dots,\frac{1}{w_n}\Big),
$$
where the $w_i$ are known weights; this occurs, for instance, if $y_i$ is the average of $w_i$ independent observations with common variance $\sigma^2$.

### 12.10.2. Parametric Covariance Models

Instead of being fixed, $Q_y$ can be a function of a parameter $\phi$. Examples are equal correlation and first-order autoregressive (AR(1)) correlation, here for $n=4$:

$$
Q_y=\begin{bmatrix}1&\rho&\rho&\rho\\ \rho&1&\rho&\rho\\ \rho&\rho&1&\rho\\ \rho&\rho&\rho&1\end{bmatrix},\qquad Q_y=\begin{bmatrix}1&\rho&\rho^2&\rho^3\\ \rho&1&\rho&\rho^2\\ \rho^2&\rho&1&\rho\\ \rho^3&\rho^2&\rho&1\end{bmatrix},
$$
with $\phi=\rho$. If the non-informative prior $p(\boldsymbol{\beta},\sigma^2\mid\phi)\propto\sigma^{-2}$ is used, the results of §12.10.1 give $p(\boldsymbol{\beta},\sigma^2\mid\phi,\boldsymbol{y})$, and the marginal posterior of $\phi$ follows from the identity $p(\phi\mid\boldsymbol{y})=p(\boldsymbol{\beta},\sigma^2,\phi\mid\boldsymbol{y})/p(\boldsymbol{\beta},\sigma^2\mid\phi,\boldsymbol{y})$, valid for every $(\boldsymbol{\beta},\sigma^2)$:

$$
p(\phi\mid\boldsymbol{y})\propto\frac{p(\phi)\,\sigma^{-2}\,\mathcal{N}(\boldsymbol{y}\mid X\boldsymbol{\beta},\sigma^2Q_y)}{\mathrm{Inv}\text{-}\chi^2(\sigma^2\mid n-k,s^2)\,\mathcal{N}(\boldsymbol{\beta}\mid\hat{\boldsymbol{\beta}},V_\beta\sigma^2)}\propto p(\phi)\,\lvert V_\beta\rvert^{1/2}\,\lvert Q_y\rvert^{-1/2}\,(s^2)^{-(n-k)/2}.
$$
(Inserting the densities, all powers of $\sigma^2$ and all terms in $\boldsymbol{\beta}$ cancel; the factor $\lvert Q_y\rvert^{-1/2}$ comes from the normal likelihood and depends on $\phi$.) Since $\hat{\boldsymbol{\beta}}$, $V_\beta$ and $s^2$ are functions of $\phi$, this density is non-standard, but $\phi$ is usually low-dimensional: sample $\phi$ on a grid ([3.7.9](/3.7.9)), then $\sigma^2$ and $\boldsymbol{\beta}$ given $\phi$ as in Algorithm 12.4.1.

If an informative prior is put on $\boldsymbol{\beta}$ and/or $\sigma^2$, sampling is done by MCMC. Gibbs sampling is often useful here, particularly with the independent priors $\boldsymbol{\beta}\sim\mathcal{N}_k(\boldsymbol{\beta}_0,\Sigma_\beta)$ and $\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(n_0,\sigma_0^2)$. Then the conditional posteriors are

$$
\begin{aligned}
\boldsymbol{\beta}\mid\sigma^2,\phi,\boldsymbol{y}&\sim\mathcal{N}_k(\boldsymbol{\mu},\Lambda),\qquad\Lambda=\Big(\Sigma_\beta^{-1}+\frac{1}{\sigma^2}X^{\mathsf T}Q_y^{-1}X\Big)^{-1},\quad\boldsymbol{\mu}=\Lambda\Big(\Sigma_\beta^{-1}\boldsymbol{\beta}_0+\frac{1}{\sigma^2}X^{\mathsf T}Q_y^{-1}\boldsymbol{y}\Big),\\
\sigma^2\mid\boldsymbol{\beta},\phi,\boldsymbol{y}&\sim\mathrm{Inv}\text{-}\chi^2\Big(n_0+n,\ \frac{n_0\sigma_0^2+ns^2}{n_0+n}\Big),\qquad s^2=\frac1n(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}Q_y^{-1}(\boldsymbol{y}-X\boldsymbol{\beta}),
\end{aligned}
$$
where again $Q_y$ and hence these conditionals depend on $\phi$. The conditional $p(\phi\mid\boldsymbol{\beta},\sigma^2,\boldsymbol{y})$ depends on the situation; a conjugate structure is rarely available, and it is handled by a Metropolis step (Metropolis-within-Gibbs, [3.7.10](/3.7.10)), by rejection sampling or on a grid.

### 12.10.3. Arbitrary Covariance Matrices

$\Sigma_y$ can also be an arbitrary symmetric positive definite matrix. Depending on the priors on $\boldsymbol{\beta}$ and $\Sigma_y$, the posterior $p(\boldsymbol{\beta},\Sigma_y\mid\boldsymbol{y})$ can be difficult to handle and requires MCMC, but some cases are easier.

1. With $p(\boldsymbol{\beta}\mid\Sigma_y)\propto1$,

   $$
   \boldsymbol{\beta}\mid\Sigma_y,\boldsymbol{y}\sim\mathcal{N}_k\Big((X^{\mathsf T}\Sigma_y^{-1}X)^{-1}X^{\mathsf T}\Sigma_y^{-1}\boldsymbol{y},\ (X^{\mathsf T}\Sigma_y^{-1}X)^{-1}\Big),
   $$

   $$
   p(\Sigma_y\mid\boldsymbol{y})\propto p(\Sigma_y)\,\lvert\Sigma_y\rvert^{-1/2}\,\lvert X^{\mathsf T}\Sigma_y^{-1}X\rvert^{-1/2}\exp\Big(-\frac12(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})^{\mathsf T}\Sigma_y^{-1}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})\Big),
   $$
   with $\hat{\boldsymbol{\beta}}=(X^{\mathsf T}\Sigma_y^{-1}X)^{-1}X^{\mathsf T}\Sigma_y^{-1}\boldsymbol{y}$. The marginal posterior of $\Sigma_y$ is usually difficult to handle. With an **inverse-Wishart distribution** prior $\Sigma_y\sim\mathrm{Inv}\text{-}W_n(\nu,\Psi)$ ([3.7.3](/3.7.3)) the conditional posterior is conjugate, $\Sigma_y\mid\boldsymbol{\beta},\boldsymbol{y}\sim\mathrm{Inv}\text{-}W_n\big(\nu+1,\Psi+(\boldsymbol{y}-X\boldsymbol{\beta})(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}\big)$, so a Gibbs sampler can alternate between $\boldsymbol{\beta}$ and $\Sigma_y$. With a single response vector, however, an unstructured $n\times n$ covariance matrix is informed by essentially one observation, so the prior dominates; in practice this case needs replicated response vectors or one of the structured forms above.
2. With $\boldsymbol{\beta}\mid\Sigma_y\sim\mathcal{N}_k(\boldsymbol{\beta}_0,\Sigma_\beta)$, the structure is as before: $\boldsymbol{\beta}\mid\Sigma_y,\boldsymbol{y}\sim\mathcal{N}_k(\boldsymbol{\mu},\Lambda)$ with

   $$
   \Lambda=(\Sigma_\beta^{-1}+X^{\mathsf T}\Sigma_y^{-1}X)^{-1},\qquad\boldsymbol{\mu}=\Lambda(\Sigma_\beta^{-1}\boldsymbol{\beta}_0+X^{\mathsf T}\Sigma_y^{-1}\boldsymbol{y}).
   $$

## Summary

- *Model and conditioning.* $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$, analyzed conditionally on $X$, which is justified when the parameters of the model for $X$ are independent a priori of $(\boldsymbol{\beta},\sigma^2)$ (Proposition 12.1.1); it fails with measurement error in $X$.
- **Non-informative prior** $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$ (Theorem 12.2.1): $\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta)$, $\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$, $\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{n-k}(\hat{\boldsymbol{\beta}},s^2V_\beta)$, proper iff $n>k$ and $\operatorname{rank}(X)=k$. Numerically identical to classical regression, with the interpretation reversed; the same structure as the normal model of [3.7.3](/3.7.3).
- **Conjugate prior** (Theorem 12.3.1): normal-inverse-$\chi^2$ with $C_n=(C_0^{-1}+X^{\mathsf T}X)^{-1}$, $\boldsymbol{m}_n=C_n(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}\boldsymbol{y})$, $\nu_n=\nu_0+n$; intervals narrow only if the prior precision is comparable to $X^{\mathsf T}X$.
- *Simulation* (Algorithm 12.4.1): $\sigma^2$, then $\boldsymbol{\beta}\mid\sigma^2$, then any $\gamma=f(\boldsymbol{\beta},\sigma^2)$ and predictive draws $\tilde{\boldsymbol{y}}$. The predictive distribution $t_{n-k}\big(\tilde X\hat{\boldsymbol{\beta}},s^2(I+\tilde XV_\beta\tilde X^{\mathsf T})\big)$ (Theorem 12.4.1) reproduces the classical prediction interval.
- *Priors on β as regularization.*

| Prior on $\boldsymbol{\beta}$ | Classical counterpart | Posterior | Selects variables? |
|---|---|---|---|
| $\mathcal{N}_k(\boldsymbol{0},\sigma^2\lambda^{-1}I)$ | ridge, mode = conditional mean (Proposition 12.5.1) | conjugate | no |
| conditional Laplace $\mathrm{Laplace}(0,\sigma/\lambda)$ | lasso with penalty $2\sigma\lambda$ = conditional mode (Proposition 12.6.1) | Gibbs via normal scale mixture (Algorithm 12.6.1) | no (mean, median $\ne0$) |
| horseshoe (Definition 12.7.1) | — | Gibbs via scale mixtures | no; strong shrinkage of noise, little of signals |
| spike-and-slab (Definition 12.7.2) | best subset selection | collapsed Gibbs on $\boldsymbol{\gamma}$ (Proposition 12.7.1) | yes, with inclusion probabilities |
| g-prior $\mathcal{N}_k\big(\boldsymbol{b}_0,g\sigma^2(X^{\mathsf T}X)^{-1}\big)$ | — | conjugate, shrinkage factor $\frac{g}{g+1}$ (Theorem 12.8.1) | via Bayes factors |

- *g-prior and model comparison.* Closed-form marginal likelihood $p(\boldsymbol{y}\mid g)\propto(1+g)^{(n-1-k)/2}\big(1+g(1-R^2)\big)^{-(n-1)/2}$ (Proposition 12.8.1); Bayes factors depend on the data only through $R^2$. Marginal likelihoods penalize complexity automatically. Fixed $g$ suffers from the information paradox (Definition 12.9.1) as $R^2\to1$ and from Lindley's paradox as $g\to\infty$; empirical Bayes $\hat g=\max(F-1,0)$ (Proposition 12.9.1) and the Zellner–Siow prior $g\sim\mathrm{Inv}\text{-}\Gamma(\frac12,\frac n2)$ avoid it.
- **Collinearity** (Longley data): the likelihood is flat along near-collinear directions, so weak priors move the estimates strongly, single-variable Bayes factors favor dropping each variable, and posterior inclusion probabilities are split among substitutes.
- *Error covariance.* $\Sigma_y=\sigma^2Q_y$ with known $Q_y$ reduces to ordinary regression after transforming by $Q_y^{-1/2}$ (generalized and weighted least squares); $Q_y(\phi)$ gives $p(\phi\mid\boldsymbol{y})\propto p(\phi)\lvert V_\beta\rvert^{1/2}\lvert Q_y\rvert^{-1/2}(s^2)^{-(n-k)/2}$ or a Gibbs sampler; arbitrary $\Sigma_y$ needs replication or structure.

## Questions

1. Under the non-informative prior, show directly that $\mathbb{E}(\boldsymbol{\beta}\mid\boldsymbol{y})=\hat{\boldsymbol{\beta}}$ and $\operatorname{Cov}(\boldsymbol{\beta}\mid\boldsymbol{y})=\frac{n-k}{n-k-2}s^2V_\beta$ for $n-k>2$, using Theorem 12.2.1 and the laws of total expectation and variance.

   **Answer** $\mathbb{E}(\boldsymbol{\beta}\mid\boldsymbol{y})=\mathbb{E}\big[\mathbb{E}(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\mid\boldsymbol{y}\big]=\hat{\boldsymbol{\beta}}$. $\operatorname{Cov}(\boldsymbol{\beta}\mid\boldsymbol{y})=\mathbb{E}(\sigma^2V_\beta\mid\boldsymbol{y})+\operatorname{Cov}(\hat{\boldsymbol{\beta}}\mid\boldsymbol{y})=\mathbb{E}(\sigma^2\mid\boldsymbol{y})V_\beta$, and the mean of $\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ is $\frac{n-k}{n-k-2}s^2$. This agrees with the covariance $\frac{\nu}{\nu-2}\Sigma$ of $t_\nu(\boldsymbol{\mu},\Sigma)$.

2. For the conjugate prior of Theorem 12.3.1 with $X$ of full rank, write $\boldsymbol{m}_n$ as a matrix-weighted average of $\boldsymbol{m}_0$ and $\hat{\boldsymbol{\beta}}$. What happens for $k=1$, $X=\boldsymbol{1}_n$, $C_0=1/\kappa_0$?

   **Answer** $\boldsymbol{m}_n=(C_0^{-1}+X^{\mathsf T}X)^{-1}(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}X\hat{\boldsymbol{\beta}})$, with weights $C_0^{-1}$ and $X^{\mathsf T}X$, the prior precision and the precision of $\hat{\boldsymbol{\beta}}$ (both in units of $\sigma^{-2}$). For $X=\boldsymbol{1}_n$: $X^{\mathsf T}X=n$, $\hat\beta=\bar y$ and $m_n=\frac{\kappa_0\mu_0+n\bar y}{\kappa_0+n}$, $C_n=\frac{1}{\kappa_0+n}$: the normal-inverse-$\chi^2$ update of [3.7.3](/3.7.3) with $\kappa_n=\kappa_0+n$.

3. Let $X^{\mathsf T}X=I_k$ (orthonormal design). Find the ridge and lasso estimates in terms of $\hat{\boldsymbol{\beta}}$, and the conditional posterior distribution of $\boldsymbol{\beta}$ under the ridge prior of Proposition 12.5.1.

   **Answer** Here $\hat{\boldsymbol{\beta}}=X^{\mathsf T}\boldsymbol{y}$ and $\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2=\|\boldsymbol{y}-X\hat{\boldsymbol{\beta}}\|^2+\|\boldsymbol{\beta}-\hat{\boldsymbol{\beta}}\|^2$, so both problems separate into coordinates. Ridge: $\hat\beta_j^{R}=\hat\beta_j/(1+\lambda)$. Lasso: $\hat\beta_j^{L}=\operatorname{sgn}(\hat\beta_j)(\lvert\hat\beta_j\rvert-\lambda/2)_+$, the soft-thresholding rule of §12.6.2. Under the ridge prior, $\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k\big(\hat{\boldsymbol{\beta}}/(1+\lambda),\ \sigma^2I_k/(1+\lambda)\big)$: the coefficients are independent a posteriori, each shrunk by the same factor.

4. Under the g-prior with $\boldsymbol{b}_0=\boldsymbol{0}$ and $g=n=16$, what is the posterior mean of the GNP coefficient for the Longley data, given its least squares estimate $0.26353$? How large would $g$ have to be for the posterior mean to be within $1\%$ of the least squares estimate?

   **Answer** $\frac{16}{17}\times0.26353=0.24803$, as reported by `zlm`. The posterior mean is $\frac{g}{g+1}\hat\beta$, within $1\%$ of $\hat\beta$ when $\frac{1}{g+1}\le0.01$, that is, $g\ge99$. The empirical Bayes value $\hat g=201.5$ satisfies this.

5. Derive the empirical Bayes estimate $\hat g=\max(F-1,0)$ of Proposition 12.9.1, and compute it for the full Longley model ($n=16$, $k=6$, $R^2=0.99265$).

   **Answer** See the proof of Proposition 12.9.1: setting the derivative of $\frac{n-1-k}{2}\log(1+g)-\frac{n-1}{2}\log(1+g(1-R^2))$ to zero gives $g=\frac{(n-1)R^2-k}{k(1-R^2)}$, and $F-1=\frac{R^2(n-1-k)-k(1-R^2)}{k(1-R^2)}$ is the same expression. Numerically $F=\frac{0.99265/6}{0.00735/9}=202.5$ and $\hat g=201.5$.

6. Show that for fixed data with $R_{\boldsymbol{\gamma}}^2<1$, $\mathrm{BF}(M_{\boldsymbol{\gamma}};M_N)\to0$ as $g\to\infty$. Why is this a problem, and how does it relate to the information paradox?

   **Answer** $\mathrm{BF}=(1+g)^{(n-1-k)/2}\big(1+g(1-R^2)\big)^{-(n-1)/2}\sim g^{-k/2}(1-R^2)^{-(n-1)/2}\to0$. A vague prior on the coefficients spreads the prior mass of $M_{\boldsymbol{\gamma}}$ over huge values of $\boldsymbol{\beta}$, which the data rule out, so the null model wins regardless of the data (Bartlett's or Lindley's paradox, [3.7.8](/3.7.8)). Fixed small $g$ fails in the opposite situation, $R^2\to1$ (information paradox). Both show that $g$ cannot be fixed in advance without regard to the data, which motivates estimating $g$ or putting a prior on it.

7. Verify that the full conditional of $w=1/\tau_j^2$ in the Bayesian lasso is $\mathrm{InvGauss}(\lambda\sigma/\lvert\beta_j\rvert,\lambda^2)$, and explain why updating $\boldsymbol{\beta}$ as a block is preferable to the truncated-normal updates of single coefficients.

   **Answer** The factors involving $\tau_j^2$ are $\mathcal{N}(\beta_j\mid0,\sigma^2\tau_j^2)\cdot\frac{\lambda^2}{2}\mathrm{e}^{-\lambda^2\tau_j^2/2}\propto(\tau_j^2)^{-1/2}\exp\big(-\frac{\beta_j^2}{2\sigma^2\tau_j^2}-\frac{\lambda^2\tau_j^2}{2}\big)$. Changing variables to $w$ (Jacobian $w^{-2}$) gives $w^{-3/2}\exp\big(-\frac{\beta_j^2w}{2\sigma^2}-\frac{\lambda^2}{2w}\big)$, which is the $\mathrm{InvGauss}(\mu,\lambda')$ kernel $w^{-3/2}\exp\big(-\frac{\lambda'w}{2\mu^2}-\frac{\lambda'}{2w}\big)$ with $\lambda'=\lambda^2$ and $\mu=\lambda\sigma/\lvert\beta_j\rvert$. When the predictors are correlated, so is the posterior of $\boldsymbol{\beta}$, and one-at-a-time updates move in small steps along the narrow ridge of the posterior (slow mixing, high autocorrelation); drawing $\boldsymbol{\beta}$ jointly from its multivariate normal conditional moves along the ridge in one step.

8. In the spike-and-slab model with a normal slab, explain why $p(\boldsymbol{\gamma}\mid\boldsymbol{y})$ in Proposition 12.7.1 contains the factor $\tau^{-\lvert\boldsymbol{\gamma}\rvert}\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}$, and interpret it as a complexity penalty when $X_{\boldsymbol{\gamma}}^{\mathsf T}X_{\boldsymbol{\gamma}}$ is large compared with $I/\tau^2$.

   **Answer** It is the ratio of the normalizing constants of the slab prior and of the conditional posterior of $\boldsymbol{\beta}_{\boldsymbol{\gamma}}$: $(2\pi\tau^2\sigma^2)^{-\lvert\boldsymbol{\gamma}\rvert/2}$ versus $(2\pi\sigma^2)^{\lvert\boldsymbol{\gamma}\rvert/2}\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}$, the "prior volume over posterior volume" of §12.9.2. If $X_{\boldsymbol{\gamma}}^{\mathsf T}X_{\boldsymbol{\gamma}}\approx n\Sigma_x$, then $\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}\tau^{-\lvert\boldsymbol{\gamma}\rvert}\approx(n\tau^2)^{-\lvert\boldsymbol{\gamma}\rvert/2}\lvert\Sigma_x\rvert^{-1/2}$: each additional variable costs a factor of order $(n\tau^2)^{-1/2}$, which must be compensated by a sufficient reduction of the residual sum of squares. This is the BIC-type penalty $-\frac12\log n$ per parameter, and it is larger the vaguer the slab (large $\tau$).

9. Suppose $y_i$ is the mean of $w_i$ independent measurements, each with variance $\sigma^2$, and $\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2Q_y)$. Give $Q_y$, the transformed regression, and the posterior of $\sigma^2$ under $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$.

   **Answer** $\operatorname{Var}(y_i)=\sigma^2/w_i$, so $Q_y=\operatorname{diag}(1/w_1,\dots,1/w_n)$ and $Q_y^{-1/2}=\operatorname{diag}(\sqrt{w_i})$: regress $\sqrt{w_i}\,y_i$ on $\sqrt{w_i}\,\boldsymbol{x}_i$ without further weights. Then $\hat{\boldsymbol{\beta}}=(X^{\mathsf T}WX)^{-1}X^{\mathsf T}W\boldsymbol{y}$ with $W=\operatorname{diag}(w_i)$, and $\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ with $s^2=\frac{1}{n-k}\sum_iw_i(y_i-\boldsymbol{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}})^2$, the weighted least squares residual variance.

10. For the butterfly data ($n=14$, $\hat\beta_0=64.055$, $\hat\beta_1=-0.17624$, $s=1.115$, years $x=0,4,\dots,52$), compute the $95\%$ posterior predictive interval for the winning time in 2020 ($\tilde x=56$). Is the observed $55.59\,\mathrm{s}$ surprising under the model?

    **Answer** With $\bar x=26$ and $S_{xx}=\sum(x_i-\bar x)^2=3640$, $\tilde{\boldsymbol{x}}^{\mathsf T}(X^{\mathsf T}X)^{-1}\tilde{\boldsymbol{x}}=\frac1n+\frac{(\tilde x-\bar x)^2}{S_{xx}}=\frac{1}{14}+\frac{900}{3640}=0.3187$. The predictive mean is $64.055-0.17624\times56=54.19$ and the scale $1.115\sqrt{1.3187}=1.280$, so the interval is $54.19\pm2.179\times1.280=[51.40,\ 56.98]$ (Theorem 12.4.1). The observed $55.59$ lies at the predictive quantile $F_{t_{12}}\big((55.59-54.19)/1.280\big)\approx0.85$, not surprising; it is above the predicted mean, consistent with the slowing improvement that a linear trend cannot capture.
