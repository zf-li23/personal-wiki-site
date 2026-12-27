---
title: Unreplicated Factorials and Confounding
description: Analysis of single-replicate 2^k designs by pooling high-order interactions, normal and half-normal plots of the effects and Lenth's method; the effect of outliers; the filtration rate experiment with projection, regression, lack of fit, diagnostics and response optimization; dispersion effects from ranges and log sample variances; running a 2^k design in 2, 4 or 2^p blocks by confounding high-order interactions with blocks.
---

The $2^k$ designs of [3.8.9](/3.8.9) were replicated, so the variation among replicates estimated $\sigma^2$ and every effect could be tested. With many factors, even one replicate is expensive: a $2^5$ design already has $32$ runs, and the full model then uses all $2^k-1$ degrees of freedom, leaving none for error. This chapter answers three questions that arise in practice. How can the important effects be found when there is no error sum of squares? The **effect sparsity principle** of [3.8.9](/3.8.9) suggests that most effects are noise, so their estimates can serve as a reference distribution, examined in normal and half-normal plots or by Lenth's method. How can an experiment show whether factors affect the variability of the response, and not only its mean? Ranges or log sample variances of the replicates are analyzed like effects. And how can a $2^k$ design be run when the experimental conditions are homogeneous only within blocks smaller than one replicate? The block differences are deliberately confounded with high-order interactions, the mechanism on which the fractional factorial designs of [3.8.11](/3.8.11) are built.

## 10.1. Unreplicated $2^k$ Designs

### 10.1.1. Example: The Filtration Rate Experiment

A chemical product is produced in a pressure vessel. A factorial experiment is carried out in the pilot plant to study the factors thought to influence the filtration rate of this product: temperature ($A$), pressure ($B$), concentration of formaldehyde ($C$) and stirring rate ($D$), each at two levels. A single replicate of the $2^4$ design is run, $16$ runs in random order:

| Run | $A$ | $B$ | $C$ | $D$ | Label | Filtration rate (gal/h) |
|---|---|---|---|---|---|---|
| 1 | $-$ | $-$ | $-$ | $-$ | $(1)$ | 45 |
| 2 | $+$ | $-$ | $-$ | $-$ | $a$ | 71 |
| 3 | $-$ | $+$ | $-$ | $-$ | $b$ | 48 |
| 4 | $+$ | $+$ | $-$ | $-$ | $ab$ | 65 |
| 5 | $-$ | $-$ | $+$ | $-$ | $c$ | 68 |
| 6 | $+$ | $-$ | $+$ | $-$ | $ac$ | 60 |
| 7 | $-$ | $+$ | $+$ | $-$ | $bc$ | 80 |
| 8 | $+$ | $+$ | $+$ | $-$ | $abc$ | 65 |
| 9 | $-$ | $-$ | $-$ | $+$ | $d$ | 43 |
| 10 | $+$ | $-$ | $-$ | $+$ | $ad$ | 100 |
| 11 | $-$ | $+$ | $-$ | $+$ | $bd$ | 45 |
| 12 | $+$ | $+$ | $-$ | $+$ | $abd$ | 104 |
| 13 | $-$ | $-$ | $+$ | $+$ | $cd$ | 75 |
| 14 | $+$ | $-$ | $+$ | $+$ | $acd$ | 86 |
| 15 | $-$ | $+$ | $+$ | $+$ | $bcd$ | 70 |
| 16 | $+$ | $+$ | $+$ | $+$ | $abcd$ | 96 |

The extended design matrix has $16$ rows and $16$ orthogonal columns: $I$, four main effects, six two-factor, four three-factor and one four-factor interaction.

### 10.1.2. The Problem and Pooling

**Definition 10.1.1 (Unreplicated Factorial Design)** An **unreplicated factorial design** (single-replicate factorial) runs each treatment combination of a factorial design exactly once.

The formulas for the effect estimates and contrast sums of squares of [3.8.9](/3.8.9) apply with $n=1$: an effect is $\mathrm{Contrast}/2^{k-1}$ and its sum of squares $\mathrm{Contrast}^2/2^k$. But if the full model is fitted, it has $2^k$ parameters for $2^k$ observations, there is no degree of freedom left for error, $\sigma^2$ cannot be estimated, and neither the ANOVA nor the regression approach can test the effects. Testing an effect needs a $t$ or $F$ statistic, and both require an estimate of $\sigma^2$.

The traditional solution invokes the effect sparsity and effect hierarchy principles: most systems are dominated by some main effects and low-order interactions, and most high-order interactions are negligible. One therefore assumes that the interactions of order three or higher do not occur and pools their sums of squares as the error. The danger is that a real high-order interaction is pooled; the error mean square is then inflated and the tests lose power. This occasionally happens, so a method that lets the data indicate which effects are negligible is preferable.

### 10.1.3. The Normal Probability Plot of the Effects

The variance of an effect estimate is $\operatorname{Var}(\text{Effect})=\sigma^2/(n2^{k-2})$, which for $n=1$ is $\sigma^2/2^{k-2}$. The effect estimates are uncorrelated (orthogonal contrasts) and, under normal errors, independent. If an effect is zero, its estimate follows $\mathcal{N}(0,\sigma^2/2^{k-2})$. If most effects are negligible, their estimates behave like a random sample from this normal distribution, and a **normal probability plot** of all $2^k-1$ estimates ([3.8.5](/3.8.5)) shows them along a straight line through the origin; effects that deviate clearly from the line are likely to be real. This graphical method is due to Daniel (1959).

```r
model <- lm(rate ~ A * B * C * D, plant)   # A, ..., D coded -1, +1
effects <- (coef(model) * 2)[-1]           # effects = twice the coefficients
res <- qqnorm(effects)
text(res$x, res$y, labels = names(effects), pos = 3, offset = 0.5, cex = 0.5)
qqline(effects, col = 2)
```

The fit is saturated, so `summary(model)` reports the coefficients with `NA` standard errors. The effects and their sums of squares ($\mathrm{SS}=\mathrm{Contrast}^2/16=4\,\text{Effect}^2$) are:

| Effect | $A$ | $B$ | $C$ | $D$ | $AB$ | $AC$ | $AD$ | $BC$ |
|---|---|---|---|---|---|---|---|---|
| Estimate | $21.625$ | $3.125$ | $9.875$ | $14.625$ | $0.125$ | $-18.125$ | $16.625$ | $2.375$ |
| SS | $1870.6$ | $39.1$ | $390.1$ | $855.6$ | $0.1$ | $1314.1$ | $1105.6$ | $22.6$ |

| Effect | $BD$ | $CD$ | $ABC$ | $ABD$ | $ACD$ | $BCD$ | $ABCD$ |
|---|---|---|---|---|---|---|---|
| Estimate | $-0.375$ | $-1.125$ | $1.875$ | $4.125$ | $-1.625$ | $-2.625$ | $1.375$ |
| SS | $0.6$ | $5.1$ | $14.1$ | $68.1$ | $10.6$ | $27.6$ | $7.6$ |

The total sum of squares is $\mathrm{SS}_{\mathrm{T}}=5730.94$, the sum of the fifteen effect sums of squares. In the normal probability plot, ten effects lie close to a line, and $A$, $AC$, $AD$, $D$ and $C$ stand apart: these are the potentially significant effects. Ranking the sums of squares in the output of `summary(aov(model))` gives the same five effects, which together account for $96.6\%$ of $\mathrm{SS}_{\mathrm{T}}$; the plot adds a reference for judging where "large" begins.

![Filtration rate experiment: normal probability plot of the fifteen effects (left) and half-normal plot of their absolute values (right). The reference line of the half-normal plot passes through the origin with slope median|effect| / 0.6745; the dashed lines are Lenth's margin of error ME and simultaneous margin of error SME](./plots/filtration-effect-plots.py)

### 10.1.4. The Half-Normal Plot

To identify important effects regardless of sign, one can plot the absolute values of the effects.

**Definition 10.1.2 (Half-Normal Plot)** The **half-normal plot** of $m$ effect estimates plots the ordered absolute values $\lvert\hat E\rvert_{(1)}\le\cdots\le\lvert\hat E\rvert_{(m)}$ against the quantiles $q_i=\Phi^{-1}\big(0.5+0.5\,(i-0.5)/m\big)$ of the half-normal distribution, the distribution of $\lvert Z\rvert$ for $Z\sim\mathcal{N}(0,1)$.

If all effects are noise, $\hat E\sim\mathcal{N}(0,\tau^2)$ with $\tau^2=\sigma^2/2^{k-2}$, so $\lvert\hat E\rvert/\tau$ is half-normal and $\lvert\hat E\rvert_{(i)}\approx\tau q_i$. The reference line therefore

1. passes through the origin, since the theoretical absolute effect is zero when $q=0$;
2. passes through the point $(0.6745,\ \operatorname{median}\lvert\hat E\rvert)$, because $0.6745$ is the median of the half-normal distribution.

So the slope is $\hat\tau=\operatorname{median}\lvert\hat E\rvert/0.6745$: the line is not fitted through the middle of the points, nor required to pass through half of them; the sample median of the absolute effects only calibrates its slope. The line shows how the effects should line up if they were all random error. The advantage of the half-normal plot is that all large estimated effects appear in the upper right corner and fall above the line through the small ones, whatever their signs. For the filtration data $\operatorname{median}\lvert\hat E\rvert=2.625$, $\hat\tau=3.89$, and the same five effects lie far above the line.

### 10.1.5. Lenth's Method

Plots require judgment. Lenth (1989) turned the same idea into a numerical rule. The median of the absolute values of $\mathcal{N}(0,\tau^2)$ variables is $0.6745\tau$, so $1.5\operatorname{median}\lvert\hat E_j\rvert\approx1.01\tau$; the median is barely affected by a few large active effects.

**Definition 10.1.3 (Pseudo Standard Error)** For $m$ effect estimates $\hat E_1,\dots,\hat E_m$, let $s_0=1.5\operatorname{median}_j\lvert\hat E_j\rvert$. **Lenth's pseudo standard error** is

$$
\mathrm{PSE}=1.5\operatorname{median}\big\{\lvert\hat E_j\rvert:\lvert\hat E_j\rvert<2.5\,s_0\big\},
$$
the same estimate after trimming the effects that look active.

The PSE is used like a standard error with $d=m/3$ degrees of freedom: the **margin of error** $\mathrm{ME}=t_{d,0.025}\,\mathrm{PSE}$ gives individual $95\%$ intervals $\hat E_j\pm\mathrm{ME}$, and the simultaneous margin of error $\mathrm{SME}=t_{d,\gamma}\,\mathrm{PSE}$ with $\gamma=(1-0.95^{1/m})/2$ controls the error rate over all $m$ effects. Effects beyond SME are declared active; those between ME and SME are possibly active.

For the filtration data, $m=15$, $s_0=1.5\times2.625=3.94$; trimming the effects above $2.5s_0=9.84$ ($A$, $AC$, $AD$, $D$, $C$) leaves the median $1.75$, so $\mathrm{PSE}=2.625$. With $d=5$, $\mathrm{ME}=2.571\times2.625=6.75$ and $\mathrm{SME}=5.22\times2.625=13.70$. Thus $A$, $AC$, $AD$ and $D$ exceed SME, and $C=9.875$ lies between ME and SME. The conclusions agree with the plots; Lenth's method is implemented, for example, in the R package `unrepx`. Many other methods for unreplicated factorials have been proposed (Hamada and Balakrishnan 1998 give a review).

### 10.1.6. The Effect of Outliers

Suppose the observation at $(-1,-1,1,1)$, run $cd$, had been recorded as $375$ instead of $75$. In the contrast of every effect this observation has coefficient $c_r=\pm1$, so with $2^{k-1}=8$,

$$
\Delta\widehat{\text{Effect}}=\frac{300\,c_r}{2^{4-1}}=\begin{cases}+37.5, & c_r=+1,\\ -37.5, & c_r=-1.\end{cases}
$$
Every one of the fifteen estimates is shifted by $\pm37.5$. The normal probability plot then splits into two separated groups, one near $+37.5$ and one near $-37.5$, with no clear line through the origin. A single outlier distorts all effect estimates simultaneously; in a sparse-effects setting, the many negligible effects cluster around the outlier-induced shift in absolute value, so that even originally negligible effects look large. Such unusual patterns should be investigated before active effects are identified: the gap between the groups points to the outlying run, whose sign pattern matches the signs of the shifts.

![Effect of an outlier on the filtration data: the observation cd changed from 75 to 375. Normal probability plot of the effects without (left) and with (right) the outlier; every effect moves by plus or minus 37.5](./plots/filtration-outlier.py)

The two plots complement each other:

| | Half-normal plot | Normal probability plot |
|---|---|---|
| Shows | absolute effect magnitudes, regardless of direction | signed effects |
| Use | screening potentially active effects: large effects lie above the reference line | examining directions; reveals unusual patterns such as separated groups of effects |

Effect sparsity makes graphical screening possible, but outliers can distort the patterns on which screening relies.

## 10.2. Analysis of the Filtration Experiment

### 10.2.1. Projection into a Replicated Design

The procedure is to fit a model with all effects, identify the potentially significant ones, and then fit a submodel with those effects by ANOVA or regression. For the filtration experiment:

1. the potentially significant effects are $A$, $AC$, $AD$, $D$, $C$;
2. main effect and **interaction plots** show what they mean;
3. an ANOVA model with $A$, $C$, $D$ and all their interactions;
4. a regression model with only $A$, $C$, $D$, $AC$, $AD$;
5. diagnostics using residuals.

Since $B$ and all its interactions are negligible, $B$ can be dropped altogether. Each combination of $A$, $C$, $D$ then appears twice, once with $B$ low and once with $B$ high: the unreplicated $2^4$ design has been projected onto a $2^3$ design in $A$, $C$, $D$ with two replicates. In general, dropping $h$ negligible factors from a single-replicate $2^k$ design leaves a full $2^{k-h}$ factorial with $2^h$ replicates, and the error degrees of freedom come from the dropped factors.

```r
model2 <- lm(rate ~ A * C * D, plant)
summary(aov(model2))
```

```text
            Df Sum Sq Mean Sq F value   Pr(>F)    
A            1 1870.6  1870.6  83.368 1.67e-05 ***
C            1  390.1   390.1  17.384 0.003124 ** 
D            1  855.6   855.6  38.131 0.000267 ***
A:C          1 1314.1  1314.1  58.565 6.00e-05 ***
A:D          1 1105.6  1105.6  49.273 0.000110 ***
C:D          1    5.1     5.1   0.226 0.647483    
A:C:D        1   10.6    10.6   0.471 0.512032    
Residuals    8  179.5    22.4                     
```

The residual sum of squares $179.5$ is the sum of the eight sums of squares of $B$ and its interactions. The five effects found in the plots are confirmed; $CD$ and $ACD$ are not significant.

![Filtration rate experiment: interaction plots for AC (left) and AD (right), mean filtration rate at the four combinations averaged over the other factors](./plots/filtration-interactions.py)

The interaction plots show that the effect of temperature $A$ depends strongly on the other factors. At low temperature, a high formaldehyde concentration $C$ increases the filtration rate; at high temperature it decreases it slightly. Stirring rate $D$ has almost no effect at low temperature but a large positive effect at high temperature.

### 10.2.2. The Regression Model, Lack of Fit and Diagnostics

```r
summary(lm(rate ~ A + C + D + A:C + A:D, data = plant))
library(rsm)                                  # response-surface methods
model3 <- rsm(rate ~ FO(A, C, D) + TWI(A, C) + TWI(A, D), data = plant)
summary(model3)
```

```text
            Estimate Std. Error t value  Pr(>|t|)    
(Intercept)  70.0625     1.1043 63.4438 2.303e-14 ***
A            10.8125     1.1043  9.7911 1.928e-06 ***
C             4.9375     1.1043  4.4711  0.001195 ** 
D             7.3125     1.1043  6.6217 5.915e-05 ***
A:C          -9.0625     1.1043 -8.2064 9.414e-06 ***
A:D           8.3125     1.1043  7.5272 1.999e-05 ***
Multiple R-squared: 0.966,	Adjusted R-squared: 0.9489
F-statistic: 56.74 on 5 and 10 DF,  p-value: 5.14e-07

Analysis of Variance Table
            Df  Sum Sq Mean Sq F value    Pr(>F)
FO(A, C, D)  3 3116.19 1038.73 53.2340 1.876e-06
TWI(A, C)    1 1314.06 1314.06 67.3447 9.414e-06
TWI(A, D)    1 1105.56 1105.56 56.6592 1.999e-05
Residuals   10  195.12   19.51                  
Lack of fit  2   15.62    7.81  0.3482    0.7162
Pure error   8  179.50   22.44                  
```

`FO` denotes the first-order (main effect) terms and `TWI` two-way interactions. The residual sum of squares $195.12$ on $10$ degrees of freedom splits into pure error, the $179.50$ on $8$ degrees of freedom from the duplicated points of the projected $2^3$ design, and **lack-of-fit error**, $15.62$ on $2$ degrees of freedom, which consists of the sums of squares of $CD$ and $ACD$ ($5.06+10.56$), the terms of the $A*C*D$ model left out of the regression. The lack-of-fit test, $F=0.35$, $p=0.72$, supports the model.

For the diagnostics, `plot(model3, which = 1:6)` draws the residual plots. All **leverages** equal $h_{ii}=p/N=6/16=0.375$, because the model matrix has orthogonal $\pm1$ columns, so R omits the plot of residuals against leverage (plot 5). Plot 6 shows **Cook's distance** against $h_{ii}/(1-h_{ii})$. Since

$$
D_i=\frac{\sum_j(\hat Y_j-\hat Y_{j(-i)})^2}{p\,s^2}=\frac{e_i^2}{p\,s^2}\,\frac{h_{ii}}{(1-h_{ii})^2}=\frac{e_i^{*2}}{p}\,\frac{h_{ii}}{1-h_{ii}},\qquad e_i^*=\frac{e_i}{\sqrt{s^2(1-h_{ii})}},
$$
the contours of standardized residuals of equal magnitude in that plot are straight lines through the origin, with slope $e_i^{*2}/p$ ([3.3.11](/3.3.11)). Here all points share the same abscissa $0.6$.

### 10.2.3. Response Optimization

With $x_1,x_3,x_4$ for $A,C,D$, the fitted model is

$$
\hat y=70.06+10.81x_1+4.94x_3+7.31x_4-9.06x_1x_3+8.31x_1x_4 .
$$
We want to maximize the filtration rate. The `rsm` summary includes a canonical analysis of the surface: the quadratic part has matrix with off-diagonal entries $-9.06/2$ and $8.31/2$ and eigenvalues $6.15$, $0$, $-6.15$, so the stationary point $(x_1,x_3,x_4)=(-0.11,0.65,-0.59)$ is a saddle point, not a maximum. The maximum over the experimental region is therefore at a corner of the cube. Since $x_1$ appears in both interactions with opposite signs, take $x_1=+1$ (high temperature); then $\hat y=80.87-4.12x_3+15.62x_4$, maximized at $x_3=-1$, $x_4=+1$:

$$
\hat y(1,-1,1)=70.06+10.81-4.94+7.31+9.06+8.31=100.6,
$$
close to the observed $100$ ($ad$) and $104$ ($abd$). High temperature, low formaldehyde concentration and high stirring rate give the highest filtration rate, with pressure $B$ free to be set at the cheaper level.

```r
contour(model3, ~ A + C + D, image = TRUE)               # slices at the means
xs <- list(A = 1, C = -1, D = 1)
par(mfrow = c(1, 3))
contour(model3, ~ A + C + D, image = TRUE, at = xs)      # slices at the optimum
persp(model3, ~ A + C + D, col = rainbow(50), contours = "colors",
      at = xs, theta = 60, phi = 0)
```

When a regression model has more than two continuous predictors, some issues arise. Only two predictors can be shown at a time in an image, contour or surface plot; for two given predictors, the plot changes with the values at which the other predictors are held fixed (the default is their average, which can be changed with `at`); and since there are several plots, their scaling and coloring should be kept consistent. In `persp`, `theta` turns the viewing direction left and right and `phi` up and down.

### 10.2.4. The Analysis Procedure and Practical Remarks

The analysis of a $2^k$ design thus proceeds as follows:

1. estimate the factor effects;
2. form an initial model: if the design is replicated, fit the full model; if there is no replication, form the model using a normal (or half-normal) probability plot of the effects;
3. perform statistical tests;
4. refine the model;
5. analyze the residuals;
6. interpret the results, with further analysis such as response optimization.

Two practical remarks concern the precision of unreplicated experiments.

- *Duplicate measurements are not replicates.* If several measurements are taken on the same run, for example several wafers processed together, they receive the treatment simultaneously and vary much less than independent runs would; this is **repetition** ([3.8.1](/3.8.1)), not replication. For each treatment combination, compute the mean $\bar y$ (and the standard deviation $s$ of the duplicates if variability is of interest), and analyze $\bar y$ as an unreplicated experiment. Using the duplicates as replicates would underestimate $\sigma^2$ and declare too many effects significant.
- *Spread out the factor levels aggressively.* The risk of an unreplicated factorial is fitting a model to noise. Misleading conclusions are more likely when $y$ is highly variable; the other way to obtain reliable effect estimates is to increase the distance between the low and high levels of a factor. The noise in each observation stays the same while the true effect grows with the distance, so the signal-to-noise ratio of the effect estimate improves, as long as the response stays roughly linear over the wider range.

## 10.3. Dispersion Effects

### 10.3.1. Location and Dispersion Models

A good process is not only one that achieves the desired mean response; it must also produce consistent results. Write the observations at treatment combination $i$ as

$$
y_{ij}=\mu_i+\sigma_i\varepsilon_{ij},
$$
where the location model $\mu_i=f(\boldsymbol{x}_i)$ relates the mean response to the factors, and the dispersion model $\sigma_i=g(\boldsymbol{x}_i)$ describes how the variability of replicate responses changes with the factor settings.

**Definition 10.3.1 (Dispersion Effect)** A factor has a **dispersion effect** if the variance of the response changes with its level; effects on the mean are called *location effects*.

The question "do any of the factors affect the variability of the response from run to run?" is central to **robust parameter design** ([3.8.1](/3.8.1)). With replication, the variability at each combination can be measured by the range of its replicates or by the sample variance $s_i^2$.

### 10.3.2. Ranges

For the plasma etch experiment of [3.8.9](/3.8.9) with two replicates, the ranges $R_i$ of the eight combinations in standard order are

| | $(1)$ | $a$ | $b$ | $ab$ | $c$ | $ac$ | $bc$ | $abc$ |
|---|---|---|---|---|---|---|---|---|
| $R_i$ | 54 | 19 | 32 | 7 | 15 | 119 | 12 | 131 |
| $s_i^2$ | 1458.0 | 180.5 | 512.0 | 24.5 | 112.5 | 7080.5 | 72.0 | 8580.5 |
| $\ln s_i^2$ | 7.285 | 5.196 | 6.238 | 3.199 | 4.723 | 8.865 | 4.277 | 9.057 |

The two combinations with high gap and high power ($ac$ and $abc$) have much larger ranges than the others: this recipe may lead to more variability in etch rate and is better avoided. To relate the dispersion to the individual factors, apply the contrasts to the ranges, exactly as for effects: `t(X) %*% R / 4` with the $\pm1$ columns gives the "range effects" $A=40.75$, $B=-6.25$, $C=41.25$.

### 10.3.3. Log Sample Variances

**Proposition 10.3.1** If the $n_i$ replicates at combination $i$ are independent $\mathcal{N}(\mu_i,\sigma_i^2)$, then approximately

$$
\ln s_i^2\ \overset{\cdot}{\sim}\ \mathcal{N}\Big(\ln\sigma_i^2,\ \frac{2}{n_i-1}\Big).
$$

**Proof** $(n_i-1)s_i^2/\sigma_i^2\sim\chi^2_{n_i-1}$, which is not normal, so write $\ln s_i^2=\ln\sigma_i^2+\ln T$ with $T=\chi^2_{n_i-1}/(n_i-1)$. Since $\mathbb{E}\chi^2_{n_i-1}=n_i-1$ and $\operatorname{Var}\chi^2_{n_i-1}=2(n_i-1)$, we have $\mathbb{E}T=1$ and $\operatorname{Var}T=2/(n_i-1)$. By the **delta method**, $\mathbb{E}\ln T\approx\ln\mathbb{E}T=0$ and $\operatorname{Var}(\ln T)\approx\operatorname{Var}T/(\mathbb{E}T)^2=2/(n_i-1)$. $\square$

The logarithm stabilizes the variance (it no longer depends on $\sigma_i$) and turns multiplicative effects on $\sigma_i^2$ into additive ones, so the contrasts of $\ln s_i^2$ can be treated like factorial effects. For factor $i$ with contrast $(c_1,\dots,c_{2^k})$,

$$
F_i^*=\sum_{j=1}^{2^k}c_j\ln s_j^2\ \overset{\cdot}{\sim}\ \mathcal{N}\Big(\sum_jc_j\ln\sigma_j^2,\ \sum_j\frac{2c_j^2}{n_j-1}\Big),
$$
which, if all $\sigma_j^2$ are equal and all $n_j=n$, is $\mathcal{N}\big(0,2^{k+1}/(n-1)\big)$. To screen for potentially active dispersion effects, use the normal probability plot of the dispersion effect estimates $F_i^*/2^{k-1}$, the analog of $\widehat{\text{Effect}}=\sum_jc_j\bar y_j/2^{k-1}$.

With $n=2$ the approximation is rough: $\ln\chi^2_1$ has mean $-1.27$ and variance $\pi^2/2\approx4.93$ rather than $0$ and $2$. The bias is the same for every combination and cancels in the contrasts, and the variance is inflated equally for all dispersion effects, so the normal plot remains useful for ranking them, although nominal significance levels should not be taken literally.

```r
y <- c(-1, -1, -1,  550,  604,
        1, -1, -1,  669,  650,
       -1,  1, -1,  633,  601,
        1,  1, -1,  642,  635,
       -1, -1,  1, 1037, 1052,
        1, -1,  1,  749,  868,
       -1,  1,  1, 1075, 1063,
        1,  1,  1,  729,  860)
a <- matrix(y, byrow = TRUE, ncol = 5)
# R <- abs(a[, 5] - a[, 4])           # ranges
si2 <- apply(a[, 4:5], 1, var)
lnsi2 <- log(si2)
A <- a[, 1]; B <- a[, 2]; C <- a[, 3]
AB <- A * B; AC <- A * C; BC <- B * C; ABC <- A * B * C
Effect <- cbind(A, B, C, AB, AC, BC, ABC)
dispersion <- t(Effect) %*% lnsi2 / 4
res <- qqnorm(dispersion)
identify(res$x, res$y, plot = TRUE)
data.frame(ID = 1:length(dispersion), Dispersion = dispersion)
```

```text
    ID  Dispersion
A    1  0.94849657
B    2 -0.82442335
C    3  1.25110429
AB   4 -0.07803165
AC   5  3.51286739
BC   6  0.69735363
ABC  7  0.39724903
```

![Plasma etch experiment: normal probability plot of the seven dispersion effects computed from the log sample variances of the two replicates; the AC effect stands apart](./plots/etch-dispersion.py)

The $AC$ dispersion effect stands out. A positive $AC$ effect means higher dispersion when $A$ and $C$ are at the same level (both high or both low), averaged over $B$: the variances at $(1)$, $b$, $ac$, $abc$ are $1458$, $512$, $7080.5$, $8580.5$, against $180.5$, $24.5$, $112.5$, $72$ when the levels are opposite. To reduce the dispersion, choose opposite levels for $A$ and $C$, one high and the other low. Combined with the location analysis of [3.8.9](/3.8.9), where high power raises the etch rate, a small gap with high power ($A^-C^+$) gives both a high etch rate and low variability.

### 10.3.4. Range or Sample Variance?

| | Range | Sample variance |
|---|---|---|
| Advantages | simple and intuitive, especially with very few replicates; useful for quick preliminary comparisons | uses all replicate observations; a standard measure of overall variability |
| Focus | the extreme fluctuations, $\max-\min$ | all deviations from the mean |
| Suited for | exploratory screening | subsequent statistical modeling and inference (log transformation, Proposition 10.3.1) |

With only two replicates, $s_i^2=R_i^2/2$, so the two measures contain equivalent information (and $\ln s_i^2=2\ln R_i-\ln2$, so log-variance and log-range contrasts are proportional). With very few replicates both measures are subject to substantial sampling uncertainty. Dispersion effects can also be studied in unreplicated designs, using the residuals of a well-fitting location model, but such methods rely heavily on the location model being correct.

## 10.4. Confounding and Blocking in $2^k$ Designs

### 10.4.1. The Randomized Complete Block $2^k$ Design

If a $2^k$ design is replicated $n$ times and the replicates must be run under nonhomogeneous conditions (different days, batches or operators), each set of conditions defines a **block**, and each replicate, with all $2^k$ treatment combinations, is run in one block, with the run order randomized within each block. This is a **randomized complete block design** whose treatments are the factorial combinations, and the analysis follows the general block factorial model ([3.8.7](/3.8.7)): the block sum of squares, with $n-1$ degrees of freedom, is removed from the error.

When $k$ is large, it may be impossible to run all $2^k$ treatment combinations within one block. Another blocking strategy is then needed.

### 10.4.2. A $2^2$ Design in Two Blocks

Return to the filtration rate experiment and suppose there are two batches of raw material, each sufficient for only $8$ runs, and the two batches are known to be very different. **Blocking** should be used to eliminate this variability. How should the $8$ treatment combinations for each block be chosen?

Start with two factors $A$, $B$ and two blocks $b_1$, $b_2$ of two runs each. There are $\binom42=6$ ways to choose the runs of $b_1$, but since the blocks are interchangeable, only three blocking schemes:

| Scheme | Block $b_1$ | Block $b_2$ | Block contrast equals |
|---|---|---|---|
| 1 | $(1)$, $a$ | $b$, $ab$ | $B$ |
| 2 | $(1)$, $b$ | $a$, $ab$ | $A$ |
| 3 | $a$, $b$ | $(1)$, $ab$ | $AB$ |

In scheme 1 the block effect, estimated by $\bar y_{b_2}-\bar y_{b_1}=\frac12(y_{-+}+y_{++}-y_{--}-y_{+-})$, is the same linear combination as the main effect $B=\bar y_{B^+}-\bar y_{B^-}$: $B$ and the block effect cannot be distinguished. In scheme 2, $A$ and the block effect cannot be distinguished. In scheme 3 the block effect coincides with the interaction $AB$, while both main effects are still estimable, since each block contains one run at each level of $A$ and one at each level of $B$.

**Definition 10.4.1 (Confounding with Blocks)** An effect is **confounded with blocks** if its contrast coincides with a contrast between blocks, so that the effect and the block difference cannot be estimated separately.

Confounding makes the effect inestimable. It arises because the block arrangement matches the contrast of some factorial effect. Every arrangement of a $2^2$ design in two blocks of two confounds some effect; the question is which one causes the least damage. By the effect hierarchy principle, scheme 3, which sacrifices the interaction, is the best.

### 10.4.3. A $2^k$ Design in Two Blocks

**Definition 10.4.2 (Defining Contrast)** To run a $2^k$ design in two blocks, one effect is chosen to be confounded with blocks; its contrast is the **defining contrast** of the blocking scheme, written $b=\text{effect}$. Block 1 consists of all treatments whose coefficients in the defining contrast are $-1$, block 2 of those with coefficients $+1$; equivalently, the product $\prod_ic_i$ of the signs of the factors in the effect decides the block.

**Example 10.4.1** For a $2^3$ design with the defining contrast $b=ABC$:

| Block 1 ($ABC=-1$) | Block 2 ($ABC=+1$) |
|---|---|
| $(-,-,-)=(1)$, $(+,+,-)=ab$, $(+,-,+)=ac$, $(-,+,+)=bc$ | $(+,-,-)=a$, $(-,+,-)=b$, $(-,-,+)=c$, $(+,+,+)=abc$ |

Within each block every factor appears twice at each level, and so does every two-factor interaction, so $A$, $B$, $C$, $AB$, $AC$, $BC$ remain estimable and only $ABC$ is lost.

:::

For a $2^4$ design with factors $A$, $B$, $C$, $D$, the best defining contrast is $b=ABCD$, and in general the optimal scheme for a $2^k$ design in two blocks is $b=AB\cdots K$, the highest-order interaction.

### 10.4.4. Example: The Filtration Experiment in Two Blocks

**Example 10.4.2** Run the filtration experiment in two blocks with $b=ABCD$. Block 2 ($ABCD=+1$) contains $(1)$, $ab$, $ac$, $bc$, $ad$, $bd$, $cd$, $abcd$, and block 1 the other eight treatments. Assume that the second batch of material is poor and that the true block effect is $-20$: every observation in block 2 is $20$ lower than in the data of Section 10.1.1. Then the block totals are $406$ and $555$, and the estimated block effect is

$$
\bar y_{b_2}-\bar y_{b_1}=\frac{406}{8}-\frac{555}{8}=-18.625\ne-20 .
$$
The reason is confounding: the block contrast is the $ABCD$ contrast, so the estimate is the true block effect plus the $ABCD$ effect of the original data, $-18.625=-20+1.375$.

```r
model <- lm(rate ~ block + A * B * C * D, bplant)   # block coded -1, +1
summary(model)
```

```text
Coefficients: (1 not defined because of singularities)
            Estimate Std. Error t value Pr(>|t|)
(Intercept)  60.0625         NA      NA       NA
block        -9.3125         NA      NA       NA
A            10.8125         NA      NA       NA
B             1.5625         NA      NA       NA
C             4.9375         NA      NA       NA
D             7.3125         NA      NA       NA
A:B           0.0625         NA      NA       NA
A:C          -9.0625         NA      NA       NA
A:D           8.3125         NA      NA       NA
...
B:C:D        -1.3125         NA      NA       NA
A:B:C:D           NA         NA      NA       NA
Residual standard error: NaN on 0 degrees of freedom
```

All $16$ residuals are zero: the model is saturated. The block coefficient $-9.3125$ is half the block effect $-18.625$, the coefficient of $ABCD$ is not defined because its column is identical to the block column, and all other coefficients are exactly those of the unblocked analysis (only the intercept, the grand mean, has dropped by $160/16=10$). Blocking removes the batch difference from every effect except the one confounded with it.

```r
summary(aov(model))
```

```text
        Df Sum Sq Mean Sq
block    1 1387.6  1387.6
A        1 1870.6  1870.6
B        1   39.1    39.1
C        1  390.1   390.1
D        1  855.6   855.6
A:B      1    0.1     0.1
A:C      1 1314.1  1314.1
...
B:C:D    1   27.6    27.6
```

Significance is judged from the sums of squares, or from a normal plot of the fourteen unconfounded effects. The block sum of squares is $\mathrm{SS}=\sum_in(\bar y_{i\cdot}-\bar y_{\cdot\cdot})^2=\frac{406^2+555^2}{8}-\frac{961^2}{16}=1387.6$, a proportion $1387.6/7110.94=19.5\%$ of the total variation; proportions for the other effects are computed in the same way. Without blocking, this variation would have inflated the effects that happen to be correlated with the batches, or, under randomization, the noise against which all effects are judged.

:::

### 10.4.5. A $2^k$ Design in Four Blocks

Four blocks need two two-level blocking factors $b_1$ and $b_2$. Each is confounded with a high-order factorial effect. But four blocks have $3$ degrees of freedom, while the two chosen effects account for only $2$: the interaction $b_1b_2$ of the blocking factors, the contrast between blocks $\{b_1b_2=+1\}$ and $\{b_1b_2=-1\}$, is also a block contrast, and it is confounded with another factorial effect.

**Definition 10.4.3 (Generalized Interaction)** The **generalized interaction** of two factorial effects is the effect whose contrast is the componentwise product of their contrasts; its label is the product of their labels with squared letters removed (since $x_j^2=1$).

So if $b_1$ and $b_2$ are confounded with two effects, their generalized interaction is confounded with $b_1b_2$. The optimal blocking scheme has the least severe confounding. For the $2^4$ filtration design in four blocks of four runs:

- Scheme 1: $b_1=ABC$, $b_2=ACD$ induces $b_1b_2=ABC\cdot ACD=A^2BC^2D=BD$.
- Scheme 2: $b_1=ABCD$, $b_2=ABC$ induces $b_1b_2=ABCD\cdot ABC=D$.

Scheme 2 confounds the main effect $D$ with blocks and is unacceptable, although it starts from the higher-order interaction $ABCD$; scheme 1 loses only $ABC$, $ACD$ and the two-factor interaction $BD$, and is better. Its blocks, defined by the signs of $ABC$ and $ACD$ (with $BD$ determined by them), are:

| Block | $ABC$ | $ACD$ | $BD$ | Treatment combinations |
|---|---|---|---|---|
| 1 | $-$ | $-$ | $+$ | $(1)$, $ac$, $abd$, $bcd$ |
| 2 | $+$ | $-$ | $-$ | $b$, $abc$, $ad$, $cd$ |
| 3 | $-$ | $+$ | $-$ | $ab$, $bc$, $d$, $acd$ |
| 4 | $+$ | $+$ | $+$ | $a$, $c$, $bd$, $abcd$ |

### 10.4.6. A $2^k$ Design in $2^p$ Blocks

In general, with $k$ factors $A,B,\dots,K$ and $p$ blocking factors $b_1,\dots,b_p$ with levels $\pm1$ ($p$ usually much smaller than $k$):

1. Confound the blocking factors with $p$ chosen high-order factorial effects, $b_1=\text{effect}_1,\dots,b_p=\text{effect}_p$ (the $p$ defining contrasts). The chosen effects must be *independent*: none of them is the generalized interaction of the others.
2. These $p$ defining contrasts induce another $2^p-p-1$ confoundings, the generalized interactions of the chosen effects (all products of two or more of them). In total $2^p-1$ effects are confounded with blocks, matching the $2^p-1$ degrees of freedom between blocks.
3. Treatments with the same values of $b_1,\dots,b_p$ are allocated to the same block, so each block consists of $2^{k-p}$ treatment combinations.

Given $k$ and $p$, the optimal schemes, those that confound only effects of the highest possible orders, are tabulated in standard references on factorial design. Viewing the blocks as $p$ two-level factors whose levels are determined by factorial effects is exactly the idea behind the $2^{k-p}$ fractional factorial designs of [3.8.11](/3.8.11).

## Summary {#summary}

Analysis of a $2^k$ design: estimate the effects; form the model (full model if replicated; normal or half-normal plot if not); test; refine; check residuals; interpret and optimize.

| Unreplicated $2^k$ ($n=1$) | |
|---|---|
| Problem | $2^k-1$ effects use all degrees of freedom; no $\mathrm{SS}_{\mathrm{E}}$ |
| Pooling | assume interactions of order $\ge3$ are zero; risk of pooling a real effect |
| Normal plot | null effects $\sim\mathcal{N}(0,\sigma^2/2^{k-2})$ lie on a line; outliers from the line are active |
| Half-normal plot | $\lvert\hat E\rvert$ against half-normal quantiles; line through $0$ with slope $\operatorname{median}\lvert\hat E\rvert/0.6745$ (Definition 10.1.2) |
| Lenth | $\mathrm{PSE}=1.5\operatorname{median}\{\lvert\hat E_j\rvert<2.5s_0\}$, ME and SME with $m/3$ df (Definition 10.1.3) |
| Outlier | shifts every effect by $\pm\Delta/2^{k-1}$; normal plot splits into two groups |
| Projection | dropping $h$ inert factors leaves a $2^{k-h}$ design with $2^h$ replicates: pure error and lack of fit |

- Filtration experiment: $A$, $C$, $D$, $AC$, $AD$ are active; the fitted surface is a saddle, and the best setting in the region is $A^+C^-D^+$ with predicted rate $100.6$.
- Duplicate measurements are repetition, not replication: average them. Wide factor levels improve the signal-to-noise ratio.
- Dispersion effects: contrasts of ranges or of $\ln s_i^2\overset{\cdot}{\sim}\mathcal{N}(\ln\sigma_i^2,2/(n_i-1))$ (Proposition 10.3.1), screened in a normal plot; in the etch experiment, $AC$ increases dispersion, so $A$ and $C$ should be set at opposite levels.
- Blocking a $2^k$ design: with complete replicates, use an RCBD. With smaller blocks, confound high-order interactions with blocks (Definition 10.4.1): two blocks with $b=AB\cdots K$ (Definition 10.4.2); $2^p$ blocks with $p$ independent defining contrasts and their $2^p-p-1$ generalized interactions (Definition 10.4.3), $2^p-1$ confounded effects in all, blocks of $2^{k-p}$ runs. Choose schemes that confound only high-order effects (four blocks of a $2^4$: $ABC$, $ACD$, $BD$, not $ABCD$, $ABC$, $D$).
- An effect confounded with blocks is estimated together with the block difference ($-18.625=-20+1.375$); all other effect estimates are unaffected by the blocks.

## Questions

1. To test whether an effect of interest is significantly different from zero, which distribution does the usual test statistic follow, and what is the key requirement?

   **Answer** A $t$ distribution (or equivalently $F_{1,\nu}$ for its square), with the degrees of freedom of the estimate of $\sigma^2$. The key requirement is that $\sigma^2$ can be estimated, by replication, by pooling negligible effects, or by a pseudo standard error such as Lenth's. In an unreplicated design with the full model fitted, there is no such estimate.

2. In the filtration experiment, the regression model with $A$, $C$, $D$, $AC$, $AD$ has a lack-of-fit sum of squares with $2$ degrees of freedom. Which effects of the full $2^4$ model do these degrees of freedom correspond to?

   **Answer** $CD$ and $ACD$. The residual of the regression ($10$ df) consists of the $8$ effects involving $B$, which form the pure error of the projected replicated $2^3$ design in $A$, $C$, $D$, and the two effects of that $2^3$ design that are not in the regression model, $CD$ ($5.06$) and $ACD$ ($10.56$), whose sum $15.62$ is the lack of fit.

3. Using the filtration effects with $\mathrm{PSE}=2.625$, would pooling all three- and four-factor interactions as error give a similar conclusion? Compute the pooled error mean square and the $F$ statistic of $C$.

   **Answer** The five higher-order sums of squares are $14.06+68.06+10.56+27.56+7.56=127.8$ on $5$ df, $\mathrm{MS}_{\mathrm{E}}=25.6$. Then $F_C=390.1/25.6=15.3$ with $(1,5)$ df, $p\approx0.011$; $A$, $D$, $AC$, $AD$ have much larger $F$ values, and $B$, $AB$, $BC$, $BD$, $CD$ are not significant. The conclusions agree with the plots and with Lenth's method; the pooled $\sqrt{\mathrm{MS}_{\mathrm{E}}/4}=2.53$ is close to the PSE because $ABD$ ($4.125$) is the only moderately large pooled effect.

4. Why does a single outlier split the normal probability plot of the effects into two groups, and how can the outlying run be identified from the plot?

   **Answer** Each effect is $\sum_ic_iy_i/2^{k-1}$, and the outlying observation enters every contrast with coefficient $\pm1$, so every effect moves by $\pm\Delta/2^{k-1}$, the sign being the coefficient of that run in the contrast. When most true effects are near zero, the estimates cluster near $+\Delta/2^{k-1}$ and $-\Delta/2^{k-1}$. The run whose signs in the fifteen contrasts match the signs of the two groups is the outlier: in the example, the effects shifted upward are those whose contrast has $+1$ at $cd$.

5. For the plasma etch data, verify the $AC$ dispersion effect from the table of $\ln s_i^2$, and explain the recommendation.

   **Answer** The $AC$ column in standard order is $(+,-,+,-,-,+,-,+)$, so $F^*_{AC}=7.285-5.196+6.238-3.199-4.723+8.865-4.277+9.057=14.051$ and $F^*_{AC}/4=3.513$. It is positive and far from the other dispersion effects, so the variance is higher when $A$ and $C$ have the same sign. Setting them at opposite levels reduces variability; with $C$ high for a high etch rate, $A$ should be low (small gap).

6. Into how many blocking schemes can the four runs of a $2^2$ design be divided with two blocks of two runs, and which would you choose?

   **Answer** $\binom42/2=3$ schemes, since the two blocks are interchangeable. They confound $B$, $A$ and $AB$ with blocks, respectively. Choose the scheme $\{a,b\}$, $\{(1),ab\}$, which confounds the interaction $AB$ and leaves both main effects estimable, following the effect hierarchy principle.

7. Compare the regression output of the filtration experiment before and after adding the block variable (block effect $-20$ on the block $ABCD=+1$). What do you notice, and why?

   **Answer** All effect coefficients except $ABCD$ are identical; the intercept drops by $10$, the block coefficient is $-9.3125$, and the $ABCD$ coefficient is `NA`. Subtracting $20$ from the runs with $ABCD=+1$ changes the response by $-10-10x_{ABCD}$, a combination of the intercept column and the $ABCD$ column, which is orthogonal to all other columns, so no other estimate changes. The block column equals the $ABCD$ column, so the two are aliased and R drops $ABCD$; the block coefficient $-9.3125=(-20+1.375)/2$ estimates the block effect plus the $ABCD$ effect.

8. A $2^k$ design is to be run in $2^p$ blocks using $p$ independent defining contrasts. How many additional confounded effects are induced, and how many effects are confounded with blocks in total? What goes wrong with $b_1=ABC$, $b_2=CDE$, $b_3=ABDE$ for a $2^5$ design in $8$ blocks, and what does the scheme $b_1=ABE$, $b_2=BCE$, $b_3=CDE$ confound?

   **Answer** $2^p-p-1$ generalized interactions are induced, so $2^p-1$ effects are confounded in total, equal to the degrees of freedom among the $2^p$ blocks. In the first scheme $ABC\cdot CDE=ABDE$, so the three effects are not independent: they generate only $2^2-1=3$ distinct block contrasts, and the treatments fall into four blocks, not eight. The second scheme is independent; its generalized interactions are $ABE\cdot BCE=AC$, $ABE\cdot CDE=ABCD$, $BCE\cdot CDE=BD$ and $ABE\cdot BCE\cdot CDE=ADE$, so the seven confounded effects are $ABE$, $BCE$, $CDE$, $AC$, $BD$, $ABCD$, $ADE$. Two two-factor interactions are lost; with eight blocks of four runs in a $2^5$ design some two-factor interaction must be confounded (seven effects closed under multiplication cannot all have order three or more in five factors), and this commonly tabulated scheme confounds no main effect and only two two-factor interactions.
