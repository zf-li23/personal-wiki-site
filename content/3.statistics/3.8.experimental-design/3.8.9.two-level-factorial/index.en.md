---
title: Two-Level Full Factorial Designs
description: The 2^k factorial design versus one-factor-at-a-time experimentation; Yates notation and the orthogonal design matrix; factor effects as contrasts, their means and variances; sums of squares from contrasts and their agreement with the two-way ANOVA; the regression model with coded variables, model refinement and response surfaces; sample size; a genomics example; the 2^3 plasma etch experiment; the general 2^k design and the principles of effect hierarchy, sparsity and heredity.
---

The full factorial experiments of [3.8.6](/3.8.6) allow any number of levels per factor. The most important special case has every factor at just two levels, "low" and "high". Such $2^k$ designs are the workhorse of industrial and laboratory experimentation: they need the smallest number of runs with which $k$ factors can be studied in a complete factorial, every effect has a single degree of freedom, and the whole analysis reduces to a set of orthogonal contrasts. Each effect is a contrast of the treatment means, its sum of squares is the contrast sum of squares of [3.8.4](/3.8.4), and the same numbers come out of the two-way ANOVA of [3.8.6](/3.8.6) and of a regression on variables coded $\pm1$ ([3.3](/3.3)). Seeing these three routes lead to the same answer is the main point of this chapter.

Section 9.1 recalls why factorial designs beat one-factor-at-a-time experimentation and introduces the $2^k$ design. Section 9.2 develops the $2^2$ design in detail: effects and contrasts, sums of squares, the regression model and the response surface. Section 9.3 extends the ideas to three factors with the plasma etch experiment, and Section 9.4 to $k$ factors, ending with three principles that guide the analysis of all factorial experiments. The next chapter, [3.8.10](/3.8.10), treats $2^k$ designs without replication and $2^k$ designs run in blocks; [3.8.11](/3.8.11) runs only a fraction of the $2^k$ combinations.

## 9.1. General Concepts of Factorial Experiments

### 9.1.1. One Factor at a Time versus Factorial Designs

The factorial principle was developed at the Rothamsted Experimental Station in England, where agricultural field trials had been run since Lawes and Gilbert founded it in 1843. R. A. Fisher, who worked there from 1919, argued in 1926 that "complex" experiments varying several factors together were more efficient than studying one factor at a time, and his colleagues Frank Yates, Winifred Mackenzie, John Wishart, Oscar Irwin, William Cochran and later John Nelder developed the design and analysis of factorial experiments.

The traditional alternative is still common in science and engineering. The **one-factor-at-a-time** (OFAT) approach (a) identifies the most important factor, (b) investigates this factor by itself, ignoring the other factors, (c) recommends a change (or no change) to it, and (d) moves on to the next most important factor and repeats (b) and (c), until a satisfactory solution is found. With two-level factors, a typical OFAT plan chooses a baseline (all factors low), changes each factor alone to its high level, and often adds a final check run with all factors high, to guard against conclusions that hold only at the baseline. For $k$ factors this needs $k+2$ runs per replicate: four runs for two factors, five for three.

In a **factorial design**, by contrast, each complete replicate of the experiment investigates all combinations of the levels of the factors: the factors are crossed. Compared with OFAT, factorial designs ([3.8.6](/3.8.6))

- allow the **interactions** between factors to be explored;
- give greater precision for estimating the overall effects of the factors, because every observation contributes to every effect;
- extend the range of validity of the conclusions, since each effect is estimated over all levels of the other factors, and additional factors can be inserted at little cost.

The OFAT check run with all factors high illustrates the difference. It can reveal that an interaction exists (the response at "all high" is not what the single-factor changes predict), but OFAT cannot correct for it: its main effect estimates still compare the single-factor runs with the baseline and ignore the information in the check run. A factorial design uses the same four combinations symmetrically, so that each main effect is the average of two comparisons, and replicating the runs, including the "all high" run, provides the estimate of $\sigma^2$ needed for inference.

### 9.1.2. The $2^k$ Factorial Design

**Definition 9.1.1 (Two-Level Factorial Design)** A **two-level factorial design**, or $2^k$ factorial design, is a full factorial design with $k$ factors, each at two levels, called low ($-$) and high ($+$). Each replicate consists of all $2^k$ **treatment combinations**, and each combination may be replicated $n$ times.

The two levels may be quantitative (two temperatures) or qualitative (two machines, presence or absence of a catalyst); the analysis is the same, but the interpretation of the fitted model differs (Section 9.2.6). Two-level factorials are the building blocks of many other designs. Because they show with few runs which of many factors have large effects and whether these factors interact, they are usually used as screening designs early in an investigation, before the important factors are studied in more detail.

**Definition 9.1.2 (Screening Design)** A **screening design** is an experiment whose purpose is to identify, among many candidate factors, the few that have large effects on the response.

The analysis of a factorial design follows a standard sequence: estimate the factor effects; test them statistically (ANOVA or regression); refine the model by removing unimportant terms; analyze the residuals graphically; and interpret the results.

## 9.2. The $2^2$ Design

### 9.2.1. Example: A Chemical Process

The simplest case is the $2^2$ design. A chemical engineer studies the effect of the concentration of the reactant ($A$; low $15\%$, high $25\%$) and the amount of catalyst ($B$; low $1$ pound, high $2$ pounds) on the conversion (yield) of a chemical process. Each of the four combinations is run $n=3$ times, in random order:

| $A$ | $B$ | Label | Replicate 1 | Replicate 2 | Replicate 3 | Total |
|---|---|---|---|---|---|---|
| $-$ | $-$ | $(1)$ | 28 | 25 | 27 | 80 |
| $+$ | $-$ | $a$ | 36 | 32 | 32 | 100 |
| $-$ | $+$ | $b$ | 18 | 19 | 23 | 60 |
| $+$ | $+$ | $ab$ | 31 | 30 | 29 | 90 |

**Definition 9.2.1 (Yates Notation)** In **Yates notation**, a treatment combination of a $2^k$ design is denoted by the lowercase letters of the factors at their high level, with $(1)$ for the combination with all factors low. The same symbol also denotes the total of the $n$ observations at that combination.

So $a$ is "$A$ high, $B$ low" and $a=100$ is its total. Geometrically, the four runs of the $2^2$ design are the corners of a square, and the eight runs of a $2^3$ design are the corners of a cube. The order $(1), a, b, ab$, in which the first factor alternates fastest, is the *standard order* (Yates order).

![The 2^2 chemical process design. Left: the four treatment combinations as the corners of a square in the coded variables, with the totals of three replicates. Right: contours of the fitted main-effects model in natural units, a plane, since the interaction is negligible](./plots/chemical-process.py)

Writing the coded levels as $\pm1$ and adding a column $I$ of ones and a column for $AB$, the product of the columns $A$ and $B$, gives the extended design matrix:

| Treatment | $I$ | $A$ | $B$ | $AB$ |
|---|---|---|---|---|
| $(1)$ | $+$ | $-$ | $-$ | $+$ |
| $a$ | $+$ | $+$ | $-$ | $-$ |
| $b$ | $+$ | $-$ | $+$ | $-$ |
| $ab$ | $+$ | $+$ | $+$ | $+$ |

Its columns are mutually orthogonal, a property that drives everything that follows.

### 9.2.2. Factor Effects and Contrasts

**Definition 9.2.2 (Factorial Effect)** In a $2^k$ design, the **main effect** of a factor is the change in the mean response when the factor is changed from its low to its high level, averaged over the levels of the other factors. The interaction $AB$ is half the difference between the effect of $A$ at the high level of $B$ and the effect of $A$ at the low level of $B$. Main effects and interactions are together called **factorial effects**.

With $\bar y_{A^+}$ the mean of all observations with $A$ high, and similarly for the other symbols, the estimated effects are

$$
\begin{aligned}
A&=\bar y_{A^+}-\bar y_{A^-}=\tfrac12(\bar y_{A^+B^-}+\bar y_{A^+B^+})-\tfrac12(\bar y_{A^-B^-}+\bar y_{A^-B^+})=\frac{1}{2n}\big[ab+a-b-(1)\big],\\
B&=\bar y_{B^+}-\bar y_{B^-}=\tfrac12(\bar y_{A^-B^+}+\bar y_{A^+B^+})-\tfrac12(\bar y_{A^-B^-}+\bar y_{A^+B^-})=\frac{1}{2n}\big[ab+b-a-(1)\big],\\
AB&=\tfrac12\big[(A\mid B^+)-(A\mid B^-)\big]=\tfrac12(\bar y_{A^+B^+}+\bar y_{A^-B^-}-\bar y_{A^+B^-}-\bar y_{A^-B^+})=\frac{1}{2n}\big[ab+(1)-a-b\big].
\end{aligned}
$$

Each bracket is a **contrast** of the four treatment totals: a linear combination whose coefficients sum to zero ([3.8.4](/3.8.4)).

**Definition 9.2.3 (Effect Contrast)** The contrasts of the $2^2$ design are

$$
\mathrm{Contrast}_A=ab+a-b-(1),\qquad \mathrm{Contrast}_B=ab+b-a-(1),\qquad \mathrm{Contrast}_{AB}=ab+(1)-a-b,
$$
and the effects are $A=\mathrm{Contrast}_A/(2n)$, $B=\mathrm{Contrast}_B/(2n)$, $AB=\mathrm{Contrast}_{AB}/(2n)$. In terms of the treatment means, $A=\frac12\sum_ic_i\bar y_i$ with the coefficients $c_i$ of the contrast.

The coefficients of each contrast are exactly the signs in the corresponding column of the design matrix, and every column other than $I$ has as many plus as minus signs. So there is a one-to-one correspondence between effects and contrasts, and the contrasts can be used directly to estimate the effects.

**Definition 9.2.4 (Orthogonal Contrasts)** Two contrasts $\sum_ic_i\mu_i$ and $\sum_id_i\mu_i$ of treatment means with equal sample sizes are **orthogonal contrasts** if $\sum_ic_id_i=0$.

The three contrasts $(-1,1,-1,1)$, $(-1,-1,1,1)$ and $(1,-1,-1,1)$ of the $2^2$ design (in standard order) are mutually orthogonal. For the chemical process, $\mathrm{Contrast}_A=90+100-60-80=50$, $\mathrm{Contrast}_B=-30$, $\mathrm{Contrast}_{AB}=10$, and with $2n=6$,

$$
A=8.33,\qquad B=-5.00,\qquad AB=1.67 .
$$
Practically, raising the reactant concentration from $15\%$ to $25\%$ increases the yield by about $8.3$ percentage points on average; raising the amount of catalyst from $1$ to $2$ pounds decreases it by $5$; and the interaction is small compared with the main effects.

How precise are these estimates? Let the true mean responses at the four combinations be $\mu_{ab},\mu_a,\mu_b,\mu_{(1)}$, with $n$ replicates each and variance $\sigma^2$.

**Proposition 9.2.1** In the $2^2$ design,

$$
\mathbb{E}[A]=\frac{\mu_{ab}+\mu_a-\mu_b-\mu_{(1)}}{2},\qquad \operatorname{Var}(A)=\frac{\sigma^2}{n},
$$
and the same variance holds for $B$ and $AB$.

**Proof** $A=\bar y_{A^+}-\bar y_{A^-}$, where $\bar y_{A^+}$ is the mean of the $2n$ observations at $a$ and $ab$, with expectation $(\mu_a+\mu_{ab})/2$, and similarly for $\bar y_{A^-}$. The two means are independent, each with variance $\sigma^2/(2n)$, so $\operatorname{Var}(A)=2\sigma^2/(2n)=\sigma^2/n$. $\square$

Why are contrasts fundamental? The magnitude and direction of the effects show which variables are likely to be important, and the analysis of variance (or $t$-tests) confirms this interpretation. The ANOVA rests on the partition of the total sum of squares, and contrasts are the tool that splits off one degree of freedom for each effect.

### 9.2.3. Sums of Squares and the ANOVA

For a general contrast $\sum_{i=1}^ac_i\mu_i$ of $a$ treatment means, each estimated from $n$ observations, the estimate $C=\sum_ic_i\bar y_{i\cdot}$ has $\operatorname{Var}(C)=\frac{\sigma^2}{n}\sum_ic_i^2$. When $\sum_ic_i\mu_i=0$, $C/\operatorname{se}(C)\sim t_{N-a}$ with $\hat\sigma^2=\mathrm{MS}_{\mathrm{E}}$, or equivalently

$$
F=\frac{C^2}{\operatorname{se}(C)^2}=\frac{\big(\sum_ic_i\bar y_{i\cdot}\big)^2\big/\big(\frac1n\sum_ic_i^2\big)}{\mathrm{MS}_{\mathrm{E}}}=\frac{\mathrm{SS}_C/1}{\mathrm{SS}_{\mathrm{E}}/(N-a)}\sim F_{1,N-a},
$$
so the amount of variation due to the contrast is the **contrast sum of squares**

$$
\mathrm{SS}_C=\frac{\big(\sum_{i=1}^ac_i\bar y_{i\cdot}\big)^2}{\frac1n\sum_{i=1}^ac_i^2}\qquad\Big(\text{in general }\ \mathrm{SS}_C=\frac{(\sum_ic_i\bar y_{i\cdot})^2}{\sum_ic_i^2/n_i}\Big).
$$
Rescaling the coefficients does not change $\mathrm{SS}_C$. Hence the sum of squares of an effect equals that of its contrast: the factor $\frac12$ in $A=\frac12\sum_ic_i\bar y_{i\cdot}$ cancels.

**Proposition 9.2.2** In the $2^2$ design with $n$ replicates, $N=4n$,

$$
\mathrm{SS}_A=\frac{[ab+a-b-(1)]^2}{4n},\qquad \mathrm{SS}_B=\frac{[ab+b-a-(1)]^2}{4n},\qquad \mathrm{SS}_{AB}=\frac{[ab+(1)-a-b]^2}{4n},
$$
with one degree of freedom each, $\mathrm{SS}_{\mathrm{T}}=\sum_{i,j,k}y_{ijk}^2-y_{\cdot\cdot\cdot}^2/N$ with $N-1$ degrees of freedom, and $\mathrm{SS}_{\mathrm{E}}=\mathrm{SS}_{\mathrm{T}}-\mathrm{SS}_A-\mathrm{SS}_B-\mathrm{SS}_{AB}$ with $4(n-1)$ degrees of freedom. Equivalently, $\mathrm{SS}_{\mathrm{Effect}}=n\cdot\mathrm{Effect}^2$.

**Proof** With $\sum_ic_i^2=4$ and $\sum_ic_i\bar y_{i\cdot}=\mathrm{Contrast}/n$, $\mathrm{SS}_C=(\mathrm{Contrast}/n)^2/(4/n)=\mathrm{Contrast}^2/(4n)$. $\square$

These are exactly the sums of squares of the two-way ANOVA of [3.8.6](/3.8.6) with $a=b=2$. There, $\mathrm{SS}_A=bn\sum_i(\bar y_{i\cdot\cdot}-\bar y_{\cdot\cdot\cdot})^2$. With two levels, $\bar y_{\cdot\cdot\cdot}$ is the midpoint of $\bar y_{A^+}=(ab+a)/(2n)$ and $\bar y_{A^-}=(b+(1))/(2n)$, so both deviations equal $\pm(\bar y_{A^+}-\bar y_{A^-})/2$, and

$$
\mathrm{SS}_A=2n\cdot2\Big(\frac{\bar y_{A^+}-\bar y_{A^-}}{2}\Big)^2=n\,A^2=\frac{[ab+a-b-(1)]^2}{4n}.
$$
The sum of squares is simply the average of the squared contrast. The interaction sum of squares agrees in the same way. Contrasts and the two-way ANOVA reach the same result by different routes.

For the chemical process, $\mathrm{SS}_A=50^2/12=208.33$, $\mathrm{SS}_B=(-30)^2/12=75.00$, $\mathrm{SS}_{AB}=10^2/12=8.33$, $\mathrm{SS}_{\mathrm{T}}=323.00$ and $\mathrm{SS}_{\mathrm{E}}=31.33$ on $8$ degrees of freedom.

### 9.2.4. Software Output

```r
summary(aov(yield ~ A * B, chemical))
summary(lm(yield ~ A * B, chemical))
```

```text
            Df Sum Sq Mean Sq F value   Pr(>F)    
A            1 208.33  208.33  53.191 8.44e-05 ***
B            1  75.00   75.00  19.149  0.00236 ** 
A:B          1   8.33    8.33   2.128  0.18278    
Residuals    8  31.33    3.92                     

Coefficients:
            Estimate Std. Error t value Pr(>|t|)    
(Intercept)   26.667      1.143  23.338 1.21e-08 ***
A+             6.667      1.616   4.126  0.00332 ** 
B+            -6.667      1.616  -4.126  0.00332 ** 
A+:B+          3.333      2.285   1.459  0.18278    

Residual standard error: 1.979 on 8 degrees of freedom
Multiple R-squared:  0.903,	Adjusted R-squared:  0.8666 
F-statistic: 24.82 on 3 and 8 DF,  p-value: 0.0002093
```

The ANOVA confirms the contrast calculations: both main effects are significant, the interaction is not. The `lm` coefficients, however, are not the effects. With `A` and `B` stored as factors, R uses treatment coding with baseline $A^-B^-$, and the coefficients are differences of cell means:

| Coefficient | Meaning | Value |
|---|---|---|
| `(Intercept)` | $\bar y_{A^-B^-}$ | $26.667$ |
| `A+` | $\bar y_{A^+B^-}-\bar y_{A^-B^-}=33.333-26.667$ | $6.667$ |
| `B+` | $\bar y_{A^-B^+}-\bar y_{A^-B^-}=20-26.667$ | $-6.667$ |
| `A+:B+` | $\bar y_{A^+B^+}-\bar y_{A^+B^-}-\bar y_{A^-B^+}+\bar y_{A^-B^-}=2\,AB$ | $3.333$ |

The effects themselves are differences of the marginal means: the row means are $23.33$ ($A^-$) and $31.67$ ($A^+$), so $A=8.33$, and the column means are $30$ ($B^-$) and $25$ ($B^+$), so $B=-5$. Is there an easier way to obtain the effects from a regression?

### 9.2.5. The Regression Model

Yes: code the levels of $A$ and $B$ as the numbers $x_1,x_2\in\{-1,+1\}$ (numeric, not factors) and fit

$$
y=\beta_0+\beta_1x_1+\beta_2x_2+\beta_{12}x_1x_2+\varepsilon .
$$

**Definition 9.2.5 (Coded Variable)** A **coded variable** expresses a factor level on the scale where the low and high levels are $-1$ and $+1$: for a quantitative factor with natural levels $\xi_-$ and $\xi_+$, $x=\dfrac{\xi-(\xi_++\xi_-)/2}{(\xi_+-\xi_-)/2}$.

**Proposition 9.2.3** In the $2^2$ design with coded variables, the least squares estimates are

$$
\hat\beta_0=\bar y_{\cdot\cdot},\qquad \hat\beta_1=\frac A2,\qquad \hat\beta_2=\frac B2,\qquad \hat\beta_{12}=\frac{AB}{2},\qquad \operatorname{Var}(\hat\beta_j)=\frac{\sigma^2}{4n},
$$
so the fitted model is $\hat y=\bar y_{\cdot\cdot}+\frac A2x_1+\frac B2x_2+\frac{AB}{2}x_1x_2$.

**Proof** The columns of the model matrix $X$ ($N=4n$ rows) are the columns $I,A,B,AB$ of the extended design matrix, each repeated $n$ times. They are orthogonal with squared length $4n$, so $X^{\mathsf T}X=4nI_4$ and $\hat{\boldsymbol{\beta}}=(X^{\mathsf T}X)^{-1}X^{\mathsf T}\boldsymbol{y}=\frac{1}{4n}X^{\mathsf T}\boldsymbol{y}$. The entry of $X^{\mathsf T}\boldsymbol{y}$ for $x_1$ is $\sum_ic_iy_i=\mathrm{Contrast}_A$, so $\hat\beta_1=\mathrm{Contrast}_A/(4n)=A/2$, and similarly for the others; the entry for the intercept gives $\hat\beta_0=y_{\cdot\cdot}/(4n)$. Finally $\operatorname{Cov}(\hat{\boldsymbol{\beta}})=\sigma^2(X^{\mathsf T}X)^{-1}=\frac{\sigma^2}{4n}I_4$, consistent with $\operatorname{Var}(A)=4\operatorname{Var}(\hat\beta_1)=\sigma^2/n$. $\square$

A coefficient is half an effect because the effect is the change from $x=-1$ to $x=+1$, two units on the coded scale. The orthogonality of the design matrix makes the estimates uncorrelated, all with the same standard error, and it makes them unchanged when other terms are added or dropped. That is the sense in which factorial designs are orthogonal designs.

### 9.2.6. Refining the Model and the Response Surface

The interaction is not significant, so we refine the model by removing it:

```r
summary(lm(yield ~ A + B, chemical))     # A, B numeric: -1, +1
anova(lm(yield ~ A + B, chemical), lm(yield ~ A * B, chemical))
```

```text
            Estimate Std. Error t value Pr(>|t|)    
(Intercept)   27.500      0.606  45.377 6.13e-12 ***
A              4.167      0.606   6.875 7.27e-05 ***
B             -2.500      0.606  -4.125  0.00258 ** 
Residual standard error: 2.099 on 9 degrees of freedom
Multiple R-squared: 0.8772,	Adjusted R-squared: 0.8499

Model 1: yield ~ A + B
Model 2: yield ~ A * B
  Res.Df    RSS Df Sum of Sq      F Pr(>F)
1      9 39.667                           
2      8 31.333  1    8.3333 2.1277 0.1828
```

The coefficients $27.5=\bar y_{\cdot\cdot}$, $4.167=A/2$ and $-2.5=B/2$ are exactly those of the full model (orthogonality); only the residual standard error and the degrees of freedom change, because $\mathrm{SS}_{AB}=8.33$ joins the error. The **general linear test** comparing the two models gives $F=2.128=1.459^2$, the square of the $t$ statistic of the interaction in the full model, with the same $p$-value $0.183$. The residuals of the refined model should then be checked as in [3.8.5](/3.8.5) (normal probability plot, residuals against fitted values and against run order); for these data they show no problems.

The regression model can be used to generate **response surface** plots: the fitted response as a function of the factors, drawn as a surface or as contours. To construct them in terms of the natural factor levels, substitute $x_1=(\text{concentration}-20)/5$ and $x_2=(\text{catalyst}-1.5)/0.5$:

$$
\hat y=27.5+4.167\,\frac{\text{conc}-20}{5}-2.5\,\frac{\text{cat}-1.5}{0.5}=18.333+0.833\,\text{conc}-5.000\,\text{cat}.
$$
Without the interaction the surface is a plane, with parallel straight contours. An interaction term $x_1x_2$ twists the plane, as noted in [3.8.6](/3.8.6): interaction is a form of curvature of the response surface. Response surfaces for quantitative factors are developed systematically in **response surface methodology** ([3.8.13](/3.8.13)). For a qualitative factor the coded variable is only a label, and the fitted model is interpreted at the two levels, not between them.

### 9.2.7. Choice of Sample Size

Suppose the experimenter is unsure about the required number of replicates, but wants a high probability (power) of detecting each effect if its size is one standard deviation, $\lvert\text{effect}\rvert=\sigma$. The R package `BDEsize` determines sample sizes for balanced designs:

```r
library(BDEsize)
Size.Full(factor.lev = c(2, 2), interaction = TRUE,
          delta = c(1, 1, 1), alpha = 0.05, beta = 0.2)
```

```text
$model
[1] "A+B+A*B"
$n
[1] 9
$Delta
        A         B       A*B 
0.6810028 0.6810028 0.9630834 
```

So $n=9$ replicates of each combination ($N=36$ runs) are needed for power $1-\beta=0.8$ at $\alpha=0.05$; `Delta` reports the effect sizes on the package's internal standardized scale. The result can be checked by hand: an effect of size $\sigma$ has $\mathrm{SS}=n\cdot\mathrm{Effect}^2$, so the $F$ statistic is noncentral with noncentrality $\lambda=n\sigma^2/\sigma^2=n$ and $(1,4n-4)$ degrees of freedom ([3.8.5](/3.8.5)). The power $\mathbb{P}(F_{1,32}(\lambda=9)>F_{1,32,0.05})$ is $0.83$, while $n=8$ gives $0.78$.

### 9.2.8. Example: A $2\times2$ Design in Genomics

**Example 9.2.1** Mackay et al. (*Science*, 2016) studied the transcription factors Hobit and Blimp1, which instruct a program of tissue residency in lymphocytes. One of their experiments was an RNA-seq study of natural killer T (NKT) cells from four kinds of mice on the C57BL/6 background: wild type (WT), *Hobit* knockout (KO), *Blimp1* knockout, and *Blimp1* $\times$ *Hobit* double knockout (DKO). Writing $H^\pm$ and $B^\pm$ for "gene present (wild type) / knocked out", the genotypes are a $2^2$ factorial:

| | *Blimp1* wt ($B^+$) | *Blimp1* KO ($B^-$) |
|---|---|---|
| *Hobit* wt ($H^+$) | WT | Blimp1 KO |
| *Hobit* KO ($H^-$) | Hobit KO | DKO |

All four combinations were present, with replicates: the design was right. The analysis, however, compared each mutant with the wild type only, through the three contrasts $\mu_{+-}-\mu_{++}$, $\mu_{-+}-\mu_{++}$ and $\mu_{--}-\mu_{++}$ (first sign for *Hobit*), and reported genes with a small false discovery rate and a fold change above $1.5$. There were relatively few significant genes for the two single knockouts and many for the double knockout. With four groups there are six pairwise comparisons, and only three were made; more importantly, the factorial structure was not used. The main effect of knocking out *Blimp1*, averaged over the two *Hobit* backgrounds,

$$
\tfrac12\big[(\mu_{--}-\mu_{-+})+(\mu_{+-}-\mu_{++})\big],
$$
uses all the data, as do the main effect of *Hobit* and the interaction $\frac12[(\mu_{--}-\mu_{-+})-(\mu_{+-}-\mu_{++})]$, which measures whether the two factors cooperate. Since the single knockouts changed little and the double knockout changed much, the interaction is precisely the quantity of biological interest ("Hobit and Blimp1 cooperate"). A reanalysis of the data with the main effects and the interaction found more than twice as many genes with *Hobit* or *Blimp1* effects as the comparisons with the wild type.

:::

## 9.3. The $2^3$ Design

### 9.3.1. Notation and the Design Matrix

With three factors, the eight treatment combinations are the corners of a cube. They are written in three equivalent notations: signs $\pm$, Yates labels, or $0/1$ digits.

| Run | $A$ | $B$ | $C$ | Label | $A$ | $B$ | $C$ |
|---|---|---|---|---|---|---|---|
| 1 | $-$ | $-$ | $-$ | $(1)$ | 0 | 0 | 0 |
| 2 | $+$ | $-$ | $-$ | $a$ | 1 | 0 | 0 |
| 3 | $-$ | $+$ | $-$ | $b$ | 0 | 1 | 0 |
| 4 | $+$ | $+$ | $-$ | $ab$ | 1 | 1 | 0 |
| 5 | $-$ | $-$ | $+$ | $c$ | 0 | 0 | 1 |
| 6 | $+$ | $-$ | $+$ | $ac$ | 1 | 0 | 1 |
| 7 | $-$ | $+$ | $+$ | $bc$ | 0 | 1 | 1 |
| 8 | $+$ | $+$ | $+$ | $abc$ | 1 | 1 | 1 |

The extended design matrix has the columns $I$, $A$, $B$, $C$, $AB$, $AC$, $BC$, $ABC$, the interaction columns being products of the main-effect columns:

| Treatment | $I$ | $A$ | $B$ | $AB$ | $C$ | $AC$ | $BC$ | $ABC$ |
|---|---|---|---|---|---|---|---|---|
| $(1)$ | $+$ | $-$ | $-$ | $+$ | $-$ | $+$ | $+$ | $-$ |
| $a$ | $+$ | $+$ | $-$ | $-$ | $-$ | $-$ | $+$ | $+$ |
| $b$ | $+$ | $-$ | $+$ | $-$ | $-$ | $+$ | $-$ | $+$ |
| $ab$ | $+$ | $+$ | $+$ | $+$ | $-$ | $-$ | $-$ | $-$ |
| $c$ | $+$ | $-$ | $-$ | $+$ | $+$ | $-$ | $-$ | $+$ |
| $ac$ | $+$ | $+$ | $-$ | $-$ | $+$ | $+$ | $-$ | $-$ |
| $bc$ | $+$ | $-$ | $+$ | $-$ | $+$ | $-$ | $+$ | $-$ |
| $abc$ | $+$ | $+$ | $+$ | $+$ | $+$ | $+$ | $+$ | $+$ |

**Proposition 9.3.1** The extended design matrix of a $2^k$ design has the following properties.

1. Except for column $I$, every column has an equal number of $+$ and $-$ signs.
2. The sum of the products of the signs in any two columns is zero: the columns are orthogonal.
3. Multiplying a column by $I$ leaves it unchanged, and the product of any two columns is a column of the table, with squares removed: for example $A\times B=AB$ and $AB\times BC=AB^2C=AC$.

**Proof** Each column other than $I$ is $\prod_{j\in S}x_j$ for a nonempty set $S$ of factors. Over the $2^k$ runs each $x_j$ is $+1$ in exactly half the runs, independently of the other factors, so the column sums to zero (property 1). Since $x_j^2=1$, the product of the columns for $S$ and $T$ is the column for the symmetric difference $S\triangle T$ (property 3), which is nonempty when $S\ne T$ and therefore sums to zero (property 2). $\square$

Orthogonality is an important property shared by all full factorial designs. Each effect is again the difference of two averages, $A=\bar y_{A^+}-\bar y_{A^-}$, $B=\bar y_{B^+}-\bar y_{B^-}$, $C=\bar y_{C^+}-\bar y_{C^-}$, comparing opposite faces of the cube; interactions compare the two sets of corners where the product of the signs is $+$ or $-$. Now each average contains $4n$ observations, so the effect is the contrast divided by $4n$, $A=\mathrm{Contrast}_A/(4n)$, that is, $A=\frac14\sum_ic_i\bar y_i$ in terms of the treatment means, and

$$
\operatorname{Var}(A)=\operatorname{Var}(\bar y_{A^+})+\operatorname{Var}(\bar y_{A^-})=2\cdot\frac{\sigma^2}{4n}=\frac{\sigma^2}{2n}.
$$
Adding a factor doubles the number of combinations and so halves the variance of every effect, with the same number of replicates per combination.

### 9.3.2. Example: The Plasma Etch Experiment

**Example 9.3.1** An engineer studies the settings of a single-wafer plasma etching process. The response is the etch rate (in Å/min, the unit customary in semiconductor processing; 1 Å $=0.1\,\mathrm{nm}$), and the factors are the gap between the electrodes ($A$; $0.80$ and $1.20\,\mathrm{cm}$), the flow of the etching gas $\ce{C2F6}$ ($B$; $125$ and $200$ SCCM, standard cubic centimeters per minute) and the power applied to the cathode ($C$; $275$ and $325\,\mathrm{W}$). Two replicates of the $2^3$ design were run:

| Run | $A$ | $B$ | $C$ | Replicate 1 | Replicate 2 | Total |
|---|---|---|---|---|---|---|
| 1 | $-1$ | $-1$ | $-1$ | 550 | 604 | $(1)=1154$ |
| 2 | $1$ | $-1$ | $-1$ | 669 | 650 | $a=1319$ |
| 3 | $-1$ | $1$ | $-1$ | 633 | 601 | $b=1234$ |
| 4 | $1$ | $1$ | $-1$ | 642 | 635 | $ab=1277$ |
| 5 | $-1$ | $-1$ | $1$ | 1037 | 1052 | $c=2089$ |
| 6 | $1$ | $-1$ | $1$ | 749 | 868 | $ac=1617$ |
| 7 | $-1$ | $1$ | $1$ | 1075 | 1063 | $bc=2138$ |
| 8 | $1$ | $1$ | $1$ | 729 | 860 | $abc=1589$ |

The grand total is $12417$, so $\bar y=776.06$. Applying the columns of the design matrix to the totals and dividing by $4n=8$:

| Effect | Contrast | Estimate | Sum of squares | $F_0$ | $p$ |
|---|---|---|---|---|---|
| $A$ (gap) | $-813$ | $-101.625$ | $41310.5625$ | $18.34$ | $0.0027$ |
| $B$ (gas flow) | $59$ | $7.375$ | $217.5625$ | $0.10$ | $0.7639$ |
| $C$ (power) | $2449$ | $306.125$ | $374850.0625$ | $166.41$ | $<0.0001$ |
| $AB$ | $-199$ | $-24.875$ | $2475.0625$ | $1.10$ | $0.3252$ |
| $AC$ | $-1229$ | $-153.625$ | $94402.5625$ | $41.91$ | $0.0002$ |
| $BC$ | $-17$ | $-2.125$ | $18.0625$ | $0.01$ | $0.9308$ |
| $ABC$ | $45$ | $5.625$ | $126.5625$ | $0.06$ | $0.8186$ |
| Error | | | $18020.5000$ (8 df) | | |
| Total | | | $531420.9375$ (15 df) | | |

Each sum of squares is $\mathrm{Contrast}^2/(8n)=\mathrm{Contrast}^2/16$, with one degree of freedom, and $\mathrm{MS}_{\mathrm{E}}=18020.5/8=2252.56$. The main effects of gap and power and their interaction are significant; gas flow and all interactions involving it are not.

:::

### 9.3.3. The Regression Model and Model Refinement

With coded variables $x_1,x_2,x_3$, the regression model with all interactions has orthogonal columns, and its fitted form is

$$
\hat y=\bar y+\frac A2x_1+\frac B2x_2+\frac C2x_3+\frac{AB}{2}x_1x_2+\frac{AC}{2}x_1x_3+\frac{BC}{2}x_2x_3+\frac{ABC}{2}x_1x_2x_3 .
$$

```r
summary(lm(rate ~ A * B * C, etch))     # full model, A, B, C coded -1, +1
```

```text
            Estimate Std. Error t value Pr(>|t|)    
(Intercept)  776.062     11.865  65.406 3.32e-12 ***
A            -50.812     11.865  -4.282 0.002679 ** 
B              3.688     11.865   0.311 0.763911    
C            153.062     11.865  12.900 1.23e-06 ***
A:B          -12.437     11.865  -1.048 0.325168    
A:C          -76.812     11.865  -6.474 0.000193 ***
B:C           -1.062     11.865  -0.090 0.930849    
A:B:C          2.813     11.865   0.237 0.818586    
Residual standard error: 47.46 on 8 degrees of freedom
Multiple R-squared: 0.9661,	Adjusted R-squared: 0.9364
F-statistic: 32.56 on 7 and 8 DF,  p-value: 2.896e-05
```

Every coefficient is half the effect in the table above, and all have the standard error $\sqrt{\mathrm{MS}_{\mathrm{E}}/(2^3n)}=\sqrt{2252.56/16}=11.865$: in the $2^3$ design, $\operatorname{Var}(\hat\beta)=\sigma^2/(2^3n)$, a quarter of $\operatorname{Var}(\text{Effect})=\sigma^2/(2n)$. The $t$ tests are equivalent to the $F$ tests of the ANOVA ($t^2=F$).

The reduced model keeps $A$, $C$ and $AC$:

```r
reduced <- lm(rate ~ A * C, etch)
summary(reduced)
anova(reduced, lm(rate ~ A * B * C, etch))
```

```text
            Estimate Std. Error t value Pr(>|t|)    
(Intercept)   776.06      10.42  74.458  < 2e-16 ***
A             -50.81      10.42  -4.875 0.000382 ***
C             153.06      10.42  14.685 4.95e-09 ***
A:C           -76.81      10.42  -7.370 8.62e-06 ***
Residual standard error: 41.69 on 12 degrees of freedom
Multiple R-squared: 0.9608,	Adjusted R-squared: 0.9509
F-statistic: 97.91 on 3 and 12 DF,  p-value: 1.054e-08

Model 1: rate ~ A * C
Model 2: rate ~ A * B * C
  Res.Df   RSS Df Sum of Sq      F Pr(>F)
1     12 20858                           
2      8 18020  4    2837.2 0.3149 0.8604
```

Again the estimates are unchanged. The residual sum of squares of the reduced model, $20857.75$ on $12$ degrees of freedom, splits into two parts. The four dropped effects $B$, $AB$, $BC$, $ABC$ contribute $217.56+2475.06+18.06+126.56=2837.25$ on $4$ degrees of freedom, the **lack-of-fit error** of the reduced model; the variation among replicates at the same treatment combination, $18020.50$ on $8$ degrees of freedom, is the **pure error sum of squares** ([3.8.2](/3.8.2)). The general linear test is the lack-of-fit test $F=(2837.25/4)/2252.56=0.31$, $p=0.86$: the reduced model fits.

### 9.3.4. The Response Surface

In natural units ($\text{gap}=1.0+0.2x_1$ in cm, $\text{power}=300+25x_3$ in W), the reduced model becomes

$$
\hat y=-5415.375+4354.687\,\text{gap}+21.485\,\text{power}-15.362\,\text{gap}\times\text{power}.
$$
Because of the interaction, the contours are curved (hyperbolas): the etch rate increases with power at every gap, but more steeply at the small gap, and increasing the gap lowers the etch rate at high power while it hardly matters at low power ($\partial\hat y/\partial\,\text{gap}=4354.7-15.36\,\text{power}$, which is $130$ at $275\,\mathrm{W}$ and $-638$ at $325\,\mathrm{W}$). The interaction plot shows the same fact as nonparallel lines.

![Plasma etch experiment. Left: interaction plot of gap and power, the mean etch rate at the four combinations of A and C averaged over B. Right: contours of the fitted reduced model in natural units, curved because of the AC interaction](./plots/etch-response-surface.py)

## 9.4. The General $2^k$ Design

### 9.4.1. Factorial Effects

Consider $k$ factors $A,B,\dots,K$, each with two levels, run in all $2^k$ treatment combinations, each with $n$ replicates. The factorial effects are classified by their order:

| Type of effect | Labels | Number |
|---|---|---|
| main effects (order 1) | $A,B,C,\dots,K$ | $\binom k1=k$ |
| two-factor interactions (order 2) | $AB,AC,\dots,JK$ | $\binom k2$ |
| three-factor interactions (order 3) | $ABC,ABD,\dots,IJK$ | $\binom k3$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $k$-factor interaction (order $k$) | $ABC\cdots K$ | $\binom kk=1$ |

In total there are $\sum_{r=1}^k\binom kr=2^k-1$ effects. Each effect has one degree of freedom, so the full model (all effects) has $2^k-1$ degrees of freedom, and the error has $2^kn-1-(2^k-1)=2^k(n-1)$, the replication within each of the $2^k$ cells.

The contrast of an effect is obtained from the design matrix. For a main effect, convert the level column of the factor into signs, $-1$ for "$-$" and $+1$ for "$+$". For an interaction, multiply the columns of the main effects of the factors involved, component by component.

### 9.4.2. Estimation, Testing and Regression

**Theorem 9.4.1** In a $2^k$ design with $n$ replicates, let an effect have contrast coefficients $(c_1,\dots,c_{2^k})$ over the treatments. Then:

1. the grand mean is estimated by $\sum_i\bar y_{i\cdot}/2^k$, and the effect by
$$
\widehat{\text{Effect}}=\frac{\sum_ic_i\bar y_{i\cdot}}{2^{k-1}}=\frac{\mathrm{Contrast}}{n2^{k-1}},\qquad \operatorname{Var}(\widehat{\text{Effect}})=\frac{\sigma^2}{n2^{k-2}};
$$
2. the sum of squares of the effect is
$$
\mathrm{SS}_{\text{Effect}}=\frac{\big(\sum_ic_i\bar y_{i\cdot}\big)^2}{\frac1n\sum_ic_i^2}=\frac{\mathrm{Contrast}^2}{n2^k}=n2^{k-2}\,\widehat{\text{Effect}}^2,
$$
with one degree of freedom, and $\mathrm{SS}_{\mathrm{T}}$ and $\mathrm{SS}_{\mathrm{E}}$ are computed as before;
3. in the regression model $y=\beta_0+\beta_1x_1+\cdots+\beta_kx_k+\beta_{12}x_1x_2+\cdots+\beta_{12\cdots k}x_1x_2\cdots x_k+\varepsilon$ with coded variables, each coefficient is half the effect it represents,
$$
\hat\beta=\frac{\widehat{\text{Effect}}}{2},\qquad \operatorname{Var}(\hat\beta)=\frac14\operatorname{Var}(\widehat{\text{Effect}})=\frac{\sigma^2}{n2^k}.
$$

**Proof** The effect is $\bar y_{+}-\bar y_{-}$, the difference of the means of the $n2^{k-1}$ observations with $c_i=+1$ and with $c_i=-1$. This equals $\sum_ic_i\bar y_{i\cdot}/2^{k-1}$, and its variance is $2\sigma^2/(n2^{k-1})=\sigma^2/(n2^{k-2})$. With $\sum_ic_i^2=2^k$, the contrast sum of squares of Section 9.2.3 becomes $(\sum_ic_i\bar y_{i\cdot})^2n/2^k=n2^{k-2}\widehat{\text{Effect}}^2$. In the regression, $X^{\mathsf T}X=n2^kI$ by Proposition 9.3.1, so $\hat\beta=\mathrm{Contrast}/(n2^k)=\widehat{\text{Effect}}/2$ and $\operatorname{Var}(\hat\beta)=\sigma^2/(n2^k)$. $\square$

An effect is tested by the $F$ test $F_0=\mathrm{SS}_{\text{Effect}}/\mathrm{MS}_{\mathrm{E}}\sim F_{1,2^k(n-1)}$, or equivalently by a $t$ test or the confidence interval

$$
\widehat{\text{Effect}}\pm t_{2^k(n-1),\,\alpha/2}\,\operatorname{SE}(\widehat{\text{Effect}}),\qquad \operatorname{SE}(\widehat{\text{Effect}})=\sqrt{\frac{\mathrm{MS}_{\mathrm{E}}}{n2^{k-2}}},
$$
rejecting $H_0\colon\text{Effect}=0$ when the interval excludes zero. The ANOVA table lists the $2^k-1$ effects, each with one degree of freedom, and the error with $2^k(n-1)$.

### 9.4.3. Fundamental Principles Regarding Factorial Effects

With $2^k-1$ effects and usually no prior knowledge of which matter, three empirical principles guide model building and the design of experiments.

**Definition 9.4.1 (Effect Hierarchy Principle)** The **effect hierarchy principle** (hierarchical ordering principle) states that lower-order effects are more likely to be important than higher-order effects, and that effects of the same order are equally likely to be important.

**Definition 9.4.2 (Effect Sparsity Principle)** The **effect sparsity principle** states that the number of relatively important effects in a factorial experiment is small.

Effect sparsity is a version of the Pareto principle ("the vital few and the trivial many"): a system is usually dominated by a few main effects and low-order interactions.

**Definition 9.4.3 (Effect Heredity Principle)** The **effect heredity principle** states that an interaction is unlikely to be important unless its parent factors are. *Strong heredity* requires that all lower-order components of an effect in the model also be in the model (for $AB$, both $A$ and $B$); *weak heredity* requires that at least one of its parent factors be significant.

Hierarchy and sparsity justify ignoring high-order interactions, which is what makes unreplicated and fractional designs ([3.8.10](/3.8.10), [3.8.11](/3.8.11)) possible. Heredity guides model refinement: the reduced model of the etch experiment keeps $A$ and $C$ together with $AC$, and strong heredity would keep a main effect even if it were not significant when its interaction is. Fitting a model that violates heredity also changes what the terms mean. In R, the formula `y ~ A + A:B` with factors $A$ and $B$ codes $A{:}B$ as the effect of $B$ within each level of $A$; for a $2\times2$ design this already uses all four cell means, so adding $B$ (`y ~ A + B + A:B`) gives the same fitted values and the same residual degrees of freedom.

## Summary {#summary}

For a $2^k$ design with $n$ replicates and contrast coefficients $c_i=\pm1$ (columns of the orthogonal design matrix, interaction columns as products):

| Quantity | Formula |
|---|---|
| Effect | $\bar y_+-\bar y_-=\sum_ic_i\bar y_{i\cdot}/2^{k-1}=\mathrm{Contrast}/(n2^{k-1})$ |
| Variance of effect | $\sigma^2/(n2^{k-2})$ ($\sigma^2/n$ for $2^2$, $\sigma^2/(2n)$ for $2^3$) |
| Sum of squares | $\mathrm{Contrast}^2/(n2^k)=n2^{k-2}\,\text{Effect}^2$, $1$ df |
| Regression coefficient (coded $\pm1$) | $\text{Effect}/2$, variance $\sigma^2/(n2^k)$ |
| Degrees of freedom | $2^k-1$ effects, error $2^k(n-1)$ |

- Factorial designs estimate interactions, use every observation for every effect, and give conclusions valid over all levels of the other factors; OFAT does none of these (Section 9.1.1).
- Each factorial effect corresponds to one contrast; the contrasts are orthogonal (Definition 9.2.4, Proposition 9.3.1), so the sums of squares add up, agree with the two-way ANOVA (Proposition 9.2.2), and estimates do not change when terms are dropped.
- With factors stored as R factors, `lm` reports treatment-coded differences of cell means; with numeric $\pm1$ coding it reports half-effects (Proposition 9.2.3, Theorem 9.4.1).
- Refine the model with the general linear test; with replication, the error of the reduced model splits into lack of fit and pure error. In natural units the fitted model gives the response surface, which an interaction twists.
- Chemical process ($2^2$, $n=3$): $A=8.33$, $B=-5.00$ significant, $AB=1.67$ not. Plasma etch ($2^3$, $n=2$): gap, power and their interaction matter, gas flow does not.
- Effect hierarchy, effect sparsity and effect heredity (Definitions 9.4.1–9.4.3) guide model building and justify the designs of the next two chapters.

## Questions

1. To estimate the main effects of $A$ and $B$ in a $2^2$ design, how many runs does a one-factor-at-a-time experiment need to achieve the same precision as a single replicate of the factorial design?

   **Answer** In a single replicate of the $2^2$ design, $A=\frac12[(a-(1))+(ab-b)]$ has variance $\frac14\cdot4\sigma^2=\sigma^2$, and so does $B$. OFAT with the runs $(1)$, $a$, $b$ estimates $A=a-(1)$ with variance $2\sigma^2$. To reduce this to $\sigma^2$, each of its three runs must be duplicated, so OFAT needs $6$ runs against $4$, a relative efficiency of $1.5$, and it still cannot estimate the interaction. If $\sigma^2$ must also be estimated, both designs need replication; the factorial keeps its advantage, since all its observations enter both effects.

2. In a $2^2$ design with $n$ replicates, let the true means be $\mu_{ab},\mu_a,\mu_b,\mu_{(1)}$. Which is correct: (a) $\mathbb{E}[A]=(\mu_{ab}+\mu_a-\mu_b-\mu_{(1)})/2$, $\operatorname{Var}(A)=\sigma^2/n$; (b) $\mathbb{E}[A]=\mu_{ab}+\mu_a-\mu_b-\mu_{(1)}$, $\operatorname{Var}(A)=\sigma^2$; (c) $\mathbb{E}[A]=(\mu_{ab}+\mu_a-\mu_b-\mu_{(1)})/2$, $\operatorname{Var}(A)=\sigma^2/(4n)$?

   **Answer** (a), by Proposition 9.2.1: $A$ is the difference of two independent means of $2n$ observations each. The value $\sigma^2/(4n)$ in (c) is the variance of the regression coefficient $\hat\beta_1=A/2$.

3. Since $A=\frac12\mathrm{Contrast}_A$ (in terms of the treatment means), is the sum of squares of the effect $A$ one quarter of the sum of squares of the contrast?

   **Answer** No, they are equal. The contrast sum of squares $(\sum c_i\bar y_{i\cdot})^2/(\sum c_i^2/n)$ is invariant under rescaling of the coefficients: multiplying all $c_i$ by $\frac12$ multiplies numerator and denominator by $\frac14$. The sum of squares measures the variation explained by a direction in the space of treatment means, not the length of the coefficient vector.

4. For a $2^3$ design with $n$ replicates, should the effect still be defined as $A=\frac12\mathrm{Contrast}_A$ in terms of the treatment means, and what is $\operatorname{Var}(A)$? What is $\operatorname{Var}(\hat\beta_1)$ in the coded regression?

   **Answer** No. $A=\bar y_{A^+}-\bar y_{A^-}$, and with four treatment means on each side, $A=\frac14\sum_ic_i\bar y_{i\cdot}=\frac{1}{2^{k-1}}\mathrm{Contrast}_A$. Each average has $4n$ observations, so $\operatorname{Var}(A)=2\sigma^2/(4n)=\sigma^2/(2n)=\sigma^2/(2^{k-2}n)$. The coefficient is still half the effect, $\hat\beta_1=A/2$, so $\operatorname{Var}(\hat\beta_1)=\sigma^2/(8n)=\sigma^2/(2^kn)$, as the common standard error $11.865=\sqrt{2252.56/16}$ in the etch example shows.

5. How many effects does a $2^k$ design have, and how many degrees of freedom are left for error with $n$ replicates? What happens when $n=1$?

   **Answer** $2^k-1$ effects (the number of nonempty subsets of the factors), each with one degree of freedom; error $2^kn-1-(2^k-1)=2^k(n-1)$. With $n=1$ the full model leaves no degrees of freedom for error, so $\sigma^2$ cannot be estimated from replication; this is the subject of [3.8.10](/3.8.10).

6. Verify $\mathrm{SS}_{AC}$ and the $F$ statistic of $AC$ in the plasma etch experiment from the totals, and compute a $95\%$ confidence interval for the $AC$ effect.

   **Answer** $\mathrm{Contrast}_{AC}=(1)-a+b-ab-c+ac-bc+abc=1154-1319+1234-1277-2089+1617-2138+1589=-1229$. $\mathrm{SS}_{AC}=1229^2/16=94402.56$, $F_0=94402.56/2252.56=41.91$. The effect is $-1229/8=-153.625$ with $\operatorname{SE}=\sqrt{2252.56/(2\cdot2)}=23.73$, and $t_{8,0.025}=2.306$, so the interval is $-153.6\pm54.7$, that is $(-208.4,-98.9)$, excluding zero.

7. In the chemical process experiment, explain why the coefficient `A+:B+` of the treatment-coded `lm` output is $3.333$ while the interaction effect is $1.667$.

   **Answer** With baseline $A^-B^-$, the interaction coefficient is $\bar y_{A^+B^+}-\bar y_{A^+B^-}-\bar y_{A^-B^+}+\bar y_{A^-B^-}=30-33.333-20+26.667=3.333$, the difference of the effect of $A$ at the two levels of $B$. The interaction effect is defined as half this difference (Definition 9.2.2), $1.667$; and the coded-regression coefficient is half the effect, $0.833$. All three describe the same contrast on different scales, and their $t$ statistics ($1.459$) are identical.
