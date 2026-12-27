---
title: Covariance Analysis, Incomplete Blocks and Response Surfaces
description: Analysis of covariance (the covariance model with a common slope, adjusted treatment means, the general linear test for treatments, why covariate balance still matters); balanced incomplete block designs (the two parameter equations, Fisher's inequality, construction, intrablock analysis and the tire wear example); robust parameter design for a nominal-the-best problem (location and dispersion modeling of the leaf spring experiment, the two-step procedure, minimizing the estimated mean squared error); central composite and Box–Behnken response surface designs.
---

This last chapter of the course takes up four topics that extend the designs met so far in different directions. The first two return to the problem of nuisance variability treated by blocking in [3.8.7](/3.8.7) and [3.8.8](/3.8.8). When the nuisance variable is continuous and can only be measured, not set, it cannot form blocks; instead it enters the model as a regression variable, and the analysis of variance becomes the analysis of covariance, a model that combines multiple regression with indicator variables ([3.3.10](/3.3.10)) with the ANOVA of [3.8.3](/3.8.3). When the blocks are too small to hold every treatment, the randomized complete block design gives way to the balanced incomplete block design, whose balance keeps the analysis almost as simple as that of a complete block. The last two topics build on the factorial designs of [3.8.9](/3.8.9)–[3.8.12](/3.8.12). Robust parameter design uses a fractional factorial experiment to bring a response onto a target value while making its variance small, and response surface designs fit a full quadratic model with far fewer runs than a $3^k$ factorial.

## 13.1. Analysis of Covariance

### 13.1.1. Covariates

In a machining operation an engineer studies the effect of cutting speed on the amount $y$ of metal removed. It is known that the hardness $x$ of the test specimen also affects $y$. Hardness cannot be set by the experimenter, but it can be measured on each specimen before cutting. A comparison of cutting speeds that ignores hardness mixes the effect of speed with the effect of the hardness of the specimens that happened to receive each speed, and the variation of hardness inflates the error.

**Definition 13.1.1 (Covariate)** In an experiment whose factors of interest are categorical, a quantitative nuisance variable that is observed on each experimental unit but not controlled is called a **covariate** or concomitant variable.

Covariates arise as supplemental, uncontrolled variables in a controlled experiment (hardness of a specimen, initial weight of an animal, a baseline measurement of a patient) and as measured variables in an observational study, whose values were not assigned at random. In modeling and analysis a covariate plays a role similar to a **block**: it is included to remove a known source of variability and to compare the treatments on an equal footing. Section 7.1.2 of [3.8.7](/3.8.7) listed the three ways of handling a nuisance variable: block it when it is controllable, adjust for it by covariance analysis when it is measurable but not controllable, and randomize against it when it is unknown.

### 13.1.2. The Covariance Model

**Definition 13.1.2 (Analysis of Covariance)** For a single-factor experiment with $a$ fixed treatments, $n$ units per treatment and a covariate $X$, the covariance model is

$$
Y_{ij}=\mu+\tau_i+\gamma(x_{ij}-\bar x_{\cdot\cdot})+\varepsilon_{ij},\qquad i=1,\dots,a,\quad j=1,\dots,n,\qquad \sum_{i=1}^a\tau_i=0,\quad \varepsilon_{ij}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma^2),
$$
where $\gamma$ is the coefficient of the linear relation between $Y$ and $X$ within a treatment. Fitting this model and comparing the treatments through it is the **analysis of covariance** (ANCOVA).

The model is the one-way ANOVA model of [3.8.3](/3.8.3) with one regression variable added, centered at $\bar x_{\cdot\cdot}$ so that $\mu$ remains the overall mean; equivalently, it is a multiple regression on the **dummy variables** of the treatments and one continuous predictor, a **general linear model**. Its assumptions, beyond those of the ANOVA model, are:

- the relation between $Y$ and $X$ is linear within each treatment;
- the slope $\gamma$ is the same for all treatments, so the treatment regression lines are parallel and the treatment effect $\tau_i-\tau_k$ is the vertical distance between two lines, the same at every value of $x$;
- the covariate is not affected by the treatments; this holds automatically when $x$ is measured before the treatments are applied.

If the treatments interact with the covariate, the lines are not parallel, the difference between two treatments depends on $x$, and a single treatment effect no longer exists; the covariance analysis is then not appropriate, and the separate-slopes model must be reported instead. The equal-slopes assumption is checked by testing the treatment-by-covariate **interaction** (Section 13.1.4).

Write the within-treatment sums of squares and products as

$$
E_{xx}=\sum_{i,j}(x_{ij}-\bar x_{i\cdot})^2,\qquad E_{xy}=\sum_{i,j}(x_{ij}-\bar x_{i\cdot})(y_{ij}-\bar y_{i\cdot}),\qquad E_{yy}=\sum_{i,j}(y_{ij}-\bar y_{i\cdot})^2,
$$
and the corresponding total quantities $S_{xx}$, $S_{xy}$, $S_{yy}$ with $\bar x_{\cdot\cdot}$, $\bar y_{\cdot\cdot}$ in place of the treatment means.

**Proposition 13.1.1** The least squares estimates in the covariance model are

$$
\hat\gamma=\frac{E_{xy}}{E_{xx}},\qquad \hat\mu=\bar y_{\cdot\cdot},\qquad \hat\tau_i=\bar y_{i\cdot}-\bar y_{\cdot\cdot}-\hat\gamma(\bar x_{i\cdot}-\bar x_{\cdot\cdot}),
$$
the error sum of squares is $\mathrm{SS}_{\mathrm{E}}=E_{yy}-E_{xy}^2/E_{xx}$ with $a(n-1)-1$ degrees of freedom, and $\operatorname{Var}(\hat\gamma)=\sigma^2/E_{xx}$.

**Proof** For fixed $\gamma$, the model is a one-way ANOVA model for $y_{ij}-\gamma(x_{ij}-\bar x_{\cdot\cdot})$, whose least squares fit is the treatment mean $\bar y_{i\cdot}-\gamma(\bar x_{i\cdot}-\bar x_{\cdot\cdot})$. The residuals are then $(y_{ij}-\bar y_{i\cdot})-\gamma(x_{ij}-\bar x_{i\cdot})$, and minimizing their sum of squares over $\gamma$ is a regression through the origin of the within-treatment deviations of $y$ on those of $x$: $\hat\gamma=E_{xy}/E_{xx}$, with minimum $E_{yy}-E_{xy}^2/E_{xx}$. The constraint $\sum\tau_i=0$ gives $\hat\mu$ and $\hat\tau_i$. The model has $a+1$ free parameters, so the error has $an-a-1$ degrees of freedom. Finally $\hat\gamma=\sum_{i,j}(x_{ij}-\bar x_{i\cdot})y_{ij}/E_{xx}$, whose variance is $\sigma^2E_{xx}/E_{xx}^2$. $\square$

The covariate removes from the error the part of the within-treatment variation of $y$ that is explained by $x$: $\mathrm{SS}_{\mathrm{E}}=E_{yy}(1-r_w^2)$, where $r_w$ is the within-treatment correlation of $x$ and $y$. In the ANOVA model the error sum of squares is $E_{yy}$, so a strongly correlated covariate can reduce the error variance dramatically, at the cost of one degree of freedom. This variance reduction is the main purpose of adding a covariate to a randomized experiment.

**Theorem 13.1.1 (Test for Treatment Effects)** To test $H_0\colon\tau_1=\cdots=\tau_a=0$ in the covariance model, compare it with the reduced model $Y_{ij}=\mu+\gamma(x_{ij}-\bar x_{\cdot\cdot})+\varepsilon_{ij}$, a simple linear regression with error sum of squares $S_{yy}-S_{xy}^2/S_{xx}$ on $an-2$ degrees of freedom. The adjusted treatment sum of squares and the test statistic are

$$
\mathrm{SS}_{\mathrm{Tr(adj)}}=\Big(S_{yy}-\frac{S_{xy}^2}{S_{xx}}\Big)-\Big(E_{yy}-\frac{E_{xy}^2}{E_{xx}}\Big),\qquad F_0=\frac{\mathrm{SS}_{\mathrm{Tr(adj)}}/(a-1)}{\mathrm{SS}_{\mathrm{E}}/[a(n-1)-1]}\ \overset{H_0}{\sim}\ F_{a-1,\,a(n-1)-1}.
$$

**Proof** This is the **general linear test** ([3.3.9](/3.3.9)) of the full model against the reduced model: $\mathrm{SS}_{\mathrm{Tr(adj)}}$ is the **extra sum of squares** of the treatment indicators given the covariate, with $(an-2)-(an-a-1)=a-1$ degrees of freedom. $\square$

The reduced model keeps the covariate; dropping it as well would give the null model $Y_{ij}=\mu+\varepsilon_{ij}$, and dropping only the covariate the one-way ANOVA model, neither of which tests $H_0$ about the treatments with the covariate held fixed. The covariate coefficient is tested in the same way ($H_0\colon\gamma=0$, comparing with the ANOVA model), and is usually not of direct interest. In R, the sequential table of `anova(lm(y ~ x + trt))` gives exactly $\mathrm{SS}_{\mathrm{Tr(adj)}}$ in the row of `trt`: the covariate must come first.

### 13.1.3. Adjusted Treatment Means

The unadjusted mean $\bar y_{i\cdot}$ of treatment $i$ estimates $\mu+\tau_i+\gamma(\bar x_{i\cdot}-\bar x_{\cdot\cdot})$, so the difference of two unadjusted means,

$$
\bar Y_{1\cdot}-\bar Y_{2\cdot}=\hat\tau_1-\hat\tau_2+\hat\gamma(\bar X_{1\cdot}-\bar X_{2\cdot}),
$$
reflects both the treatments and the difference in the covariate between the two groups; covariate differences can distort the treatment comparison.

**Definition 13.1.3 (Adjusted Treatment Mean)** The **adjusted treatment mean** of treatment $i$ is the fitted mean response at the common covariate value $\bar x_{\cdot\cdot}$,

$$
\hat\mu+\hat\tau_i=\bar y_{i\cdot}-\hat\gamma(\bar x_{i\cdot}-\bar x_{\cdot\cdot}).
$$

The adjusted means are the **least squares means** of the treatments ([3.3.14](/3.3.14)): predictions of the fitted model averaged over a common reference grid, here the single covariate value $\bar x_{\cdot\cdot}$. ANCOVA compares the treatments at a common covariate level, as if all specimens had the same hardness.

**Proposition 13.1.2** In the covariance model,

$$
\operatorname{Var}(\hat\mu+\hat\tau_i)=\sigma^2\Big[\frac1n+\frac{(\bar x_{i\cdot}-\bar x_{\cdot\cdot})^2}{E_{xx}}\Big],\qquad \operatorname{Var}(\hat\tau_i-\hat\tau_k)=\sigma^2\Big[\frac2n+\frac{(\bar x_{i\cdot}-\bar x_{k\cdot})^2}{E_{xx}}\Big].
$$

**Proof** $\operatorname{Cov}(\bar Y_{i\cdot},\hat\gamma)=\frac{\sigma^2}{nE_{xx}}\sum_j(x_{ij}-\bar x_{i\cdot})=0$, so the variance of $\bar Y_{i\cdot}-\hat\gamma c$ with a constant $c$ is $\sigma^2/n+c^2\sigma^2/E_{xx}$. Take $c=\bar x_{i\cdot}-\bar x_{\cdot\cdot}$, respectively $\hat\tau_i-\hat\tau_k=\bar Y_{i\cdot}-\bar Y_{k\cdot}-\hat\gamma(\bar x_{i\cdot}-\bar x_{k\cdot})$, using that the two treatment means are independent. $\square$

Standard errors replace $\sigma^2$ by $\mathrm{MS}_{\mathrm{E}}=\mathrm{SS}_{\mathrm{E}}/[a(n-1)-1]$, and $t$ statistics and confidence intervals for treatment differences follow, with $a(n-1)-1$ degrees of freedom; several comparisons are handled by the methods of [3.8.4](/3.8.4).

In the cutting speed experiment, three speeds (1000, 1200 and 1400 rpm) are compared. The mean hardness of the specimens is $134.2$, $136.6$ and $140.4$, with overall mean $\bar x_{\cdot\cdot}=137.07$, and the mean amounts removed are $84.2$, $86.0$ and $89.0$. Unadjusted, 1400 rpm removes $4.8$ units more than 1000 rpm; but its specimens were also $6.2$ units harder, and harder specimens lose more metal. The adjusted difference is $4.8-6.2\hat\gamma$: with a common slope of, say, $\hat\gamma=0.9$ it is $-0.8$, and the ranking of the two speeds is reversed once they are compared at the same hardness.

Since ANCOVA adjusts for covariate differences, why should the design still balance the covariate? Proposition 13.1.2 answers this: the variance of an adjusted difference grows with $(\bar x_{i\cdot}-\bar x_{k\cdot})^2$, so imbalance costs precision. It also makes the comparison depend on the model: with balanced groups the adjusted and unadjusted differences agree and the linear adjustment hardly matters, whereas with imbalanced groups the comparison is an extrapolation of each group's line into a range where it has few observations, and any curvature or slope difference biases it.

![Simulated variety trial with soil nitrate as covariate. With balanced nitrate levels the unadjusted and adjusted differences between the varieties agree; with imbalanced levels the unadjusted difference is inflated, and the adjusted one relies on extrapolating each fitted line](./plots/covariate-balance.py)

When a covariate can be measured before the units are assigned, the best design uses it in the assignment: for instance, block the plots by soil nitrate level and randomize the varieties within each block, and adjust for the remaining variation by covariance analysis.

### 13.1.4. Example: Salary Adjusted for Working Years

**Example 13.1.1** The salaries of ten employees are compared between genders, adjusting for years of work:

| Employee | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Salary | 80 | 50 | 30 | 20 | 60 | 78 | 43 | 103 | 48 | 80 |
| Years | 5 | 3 | 2 | 1 | 4 | 3 | 1 | 5 | 2 | 4 |
| Gender | F | F | F | F | F | M | M | M | M | M |

A one-way ANOVA ignoring years finds no significant difference:

```r
summary(aov(Salary ~ gender))
```

```text
          Df Sum Sq Mean Sq F value Pr(>F)
gender     1   1254  1254.4   2.115  0.184
Residuals  8   4745   593.2
```

The analysis of covariance proceeds in three steps.

*Step 1: is there a relation with the covariate in each group?* Separate regressions of salary on years give the slopes $15.0$ for women ($t=15.0$, $p=0.0006$, $R^2=0.987$) and $15.2$ for men ($t=6.69$, $p=0.007$, $R^2=0.937$):

```r
modf <- lm(Salary[1:5] ~ years[1:5]);  summary(modf)
modm <- lm(Salary[6:10] ~ years[6:10]); summary(modm)
```

*Step 2: are the slopes equal?* With the indicator $I=0$ for women and $1$ for men, fit $\mathrm{Salary}=\beta_0+\beta_1I+\beta_2\,\mathrm{years}+\beta_3I\cdot\mathrm{years}+\varepsilon$ and test $\beta_3=0$:

```r
mod <- lm(Salary ~ gender * years)
summary(mod)
```

```text
              Estimate Std. Error t value Pr(>|t|)
(Intercept)      3.000      5.821   0.515 0.624702
genderM         21.800      8.232   2.648 0.038114 *
years           15.000      1.755   8.547 0.000141 ***
genderM:years    0.200      2.482   0.081 0.938395
```

The interaction is far from significant ($p=0.94$): the lines are parallel and the covariance model applies.

*Step 3: fit the equal-slopes model.*

```r
fit <- lm(Salary ~ years + gender)
anova(fit)
library(emmeans)
emmeans(fit, ~ gender)
```

```text
          Df Sum Sq Mean Sq F value   Pr(>F)
years      1   4560    4560  172.55 3.46e-06 ***
gender     1   1254    1254   47.46 0.000234 ***
Residuals  7    185      26

 gender emmean  SE df lower.CL upper.CL
 F        48.0 2.3  7     42.6     53.4
 M        70.4 2.3  7     65.0     75.8
```

The fitted lines are $\widehat{\mathrm{Salary}}=2.7+15.1\,\mathrm{years}$ for women and $25.1+15.1\,\mathrm{years}$ for men ($\hat\gamma=E_{xy}/E_{xx}=302/20=15.1$). The gender difference of $22.4$ (standard error $3.25$) is now highly significant, $F_0=47.5$, $p=0.0002$.

![Salary example. Left: ignoring working years, the salaries vary so much within each gender that the difference is not significant. Right: the common-slope fit; the two parallel lines are 22.4 apart, and the diamonds are the adjusted means at the mean of 3 working years](./plots/ancova-salary.py)

In this example both groups have mean $3$ working years, so the covariate is perfectly balanced: the adjusted means $48.0$ and $70.4$ equal the raw means, and the adjusted difference equals the unadjusted one. ANCOVA changed the conclusion not by adjusting the means but by removing from the error the salary variation due to years: $\mathrm{MS}_{\mathrm{E}}$ fell from $593.2$ to $26.4$.

:::

### 13.1.5. Linear Models for a Continuous Response

The models of this course and of linear regression ([3.3.1](/3.3.1)) are all general linear models; they differ in the type of the explanatory variables:

| Explanatory variables | Model |
|---|---|
| one continuous variable | simple linear regression |
| two or more continuous variables | multiple linear regression |
| one factor with two levels | two-sample $t$-test |
| one factor with three or more levels, or several factors | analysis of variance |
| continuous and categorical | analysis of covariance |

## 13.2. Balanced Incomplete Block Designs

### 13.2.1. Incomplete Block Designs

The **randomized complete block design** ([3.8.7](/3.8.7)) requires every block to contain every treatment. Often a block is too small: a tire can be divided into only three sections when four rubber compounds are compared, a batch of raw material suffices for only a few runs, a taster can judge only a few samples before his palate tires. The block size is then smaller than the number of treatments.

In an incomplete block design write

- $t$ for the number of treatments,
- $b$ for the number of blocks,
- $k$ for the block size (number of units per block),
- $r_i$ for the number of replicates of treatment $i$,

and $n_{ij}\in\{0,1\}$ for the indicator that treatment $i$ occurs in block $j$ (each treatment occurs at most once in a block). The $t\times b$ matrix $N=(n_{ij})$ is the incidence matrix: its column sums are the block sizes $k$ and its row sums the replications $r_i$.

**Definition 13.2.1 (Incomplete Block Design)** A block design is an **incomplete block design** if the block size is less than the number of treatments, $k<t$.

To give equal emphasis to all treatments, equal replication $r_i=r$ is usually required. Counting the units by rows and by columns of $N$ gives

$$
N_{\text{runs}}=tr=bk.
$$

For example, four treatments in six blocks of size two can be arranged as follows (entries $n_{ij}$):

| Treatment | Block 1 | Block 2 | Block 3 | Block 4 | Block 5 | Block 6 | $r$ |
|---|---|---|---|---|---|---|---|
| A | 1 | 1 | 1 | 0 | 0 | 0 | 3 |
| B | 1 | 0 | 0 | 1 | 1 | 0 | 3 |
| C | 0 | 1 | 0 | 1 | 0 | 1 | 3 |
| D | 0 | 0 | 1 | 0 | 1 | 1 | 3 |
| $k$ | 2 | 2 | 2 | 2 | 2 | 2 | 12 |

Here $t=4$, $b=6$, $k=2$, $r=3$, and $tr=bk=12$.

### 13.2.2. Balance

Within a block, two treatments are compared free of block effects. A good incomplete block design should therefore let every pair of treatments meet in blocks equally often. Let $\lambda_{il}=\sum_jn_{ij}n_{lj}$ be the number of blocks containing both treatments $i$ and $l$.

**Definition 13.2.2 (Balanced Incomplete Block Design)** An incomplete block design with equal replication is a **balanced incomplete block design** (BIBD) if every pair of distinct treatments occurs together in the same number $\lambda$ of blocks: $\lambda_{il}=\lambda$ for all $i\ne l$.

**Proposition 13.2.1** The parameters of a BIBD satisfy

$$
tr=bk,\qquad \lambda(t-1)=r(k-1).
$$

**Proof** The first equation counts the units. For the second, fix treatment $i$ and count the pairs (unit in a block containing $i$, other than $i$ itself): $i$ occurs in $r$ blocks, each with $k-1$ other units, giving $r(k-1)$; on the other hand each of the $t-1$ other treatments meets $i$ in $\lambda$ blocks, giving $\lambda(t-1)$. $\square$

So $\lambda=r(k-1)/(t-1)$ must be an integer, a first check of whether a BIBD with given $t$, $b$, $k$ can exist. The design of Section 13.2.1 is a BIBD with $\lambda=3\cdot1/3=1$: every pair of treatments occurs in exactly one block. The two designs below both have $t=b=4$:

| Design 1 | Block 1 | Block 2 | Block 3 | Block 4 | | Design 2 | Block 1 | Block 2 | Block 3 | Block 4 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 0 | 1 | | 1 | 1 | 0 | 1 | 0 |
| 2 | 0 | 1 | 1 | 1 | | 2 | 0 | 1 | 0 | 1 |
| 3 | 1 | 1 | 1 | 0 | | 3 | 1 | 0 | 1 | 0 |
| 4 | 1 | 0 | 1 | 1 | | 4 | 0 | 1 | 0 | 1 |

Design 1 has $k=r=3$ and every pair occurs together in $\lambda=3\cdot2/3=2$ blocks: it is a BIBD. Design 2 has $k=r=2$, but treatments 1 and 2 never meet ($\lambda_{12}=0$) while 1 and 3 meet twice ($\lambda_{13}=2$); indeed $r(k-1)/(t-1)=2/3$ is not an integer. In design 2 treatments 1 and 2 cannot even be compared within blocks: the treatment groups $\{1,3\}$ and $\{2,4\}$ occupy disjoint blocks, and their difference is completely confounded with blocks.

**Theorem 13.2.1 (Fisher's Inequality)** In a BIBD, $b\ge t$.

**Proof** Balance means $NN^{\mathsf T}=(r-\lambda)I_t+\lambda J_t$, where $J_t$ is the $t\times t$ matrix of ones. Its eigenvalues are $r-\lambda+\lambda t=r+\lambda(t-1)=rk$ (eigenvector $\boldsymbol{1}$) and $r-\lambda$ (multiplicity $t-1$). Since $k<t$, Proposition 13.2.1 gives $\lambda=r(k-1)/(t-1)<r$, so all eigenvalues are positive and $NN^{\mathsf T}$ has rank $t$. Hence $t=\operatorname{rank}(NN^{\mathsf T})\le\operatorname{rank}(N)\le b$. $\square$

The conditions $tr=bk$, $\lambda(t-1)=r(k-1)$ with integer $\lambda$, and $b\ge t$ are necessary but not sufficient: for example $t=b=22$, $r=k=7$, $\lambda=2$ satisfies all of them, but no such design exists.

### 13.2.3. Constructing a BIBD

Sometimes construction is easy. Taking all $\binom{t}{k}$ subsets of size $k$ as blocks gives the unreduced BIBD, with $b=\binom tk$, $r=\binom{t-1}{k-1}$ and $\lambda=\binom{t-2}{k-2}$; for $t=4$, $k=2$ this is the design of Section 13.2.1 with $b=6$, $r=3$, $\lambda=1$. When the number of combinations is too large, a balanced subset of them must be found, which is not easy in general. **Latin squares** can help: deleting any one column of a $4\times4$ Latin square leaves rows of three distinct letters, each missing a different letter, so the rows are the four $3$-subsets of $\{A,B,C,D\}$, a BIBD with $t=b=4$, $k=r=3$, $\lambda=2$ (design 1 above). Not every set of columns of a Latin square forms a BIBD, however: two columns of a $4\times4$ square give four blocks of size two, which cannot be balanced since $r(k-1)/(t-1)=2/3$.

Tables of BIBDs (in the classical books of Fisher and Yates, and of Cochran and Cox) and software list designs for many parameter sets. The R package `agricolae` constructs and randomizes them; for $t=7$ treatments in blocks of size $3$ it returns the design with $b=7$, $r=3$, $\lambda=1$, the Fano plane of finite geometry:

```r
library(agricolae)
trt <- LETTERS[1:7]
k <- 3
design5 <- design.bib(trt, k, seed = 543)
book5 <- design5$book       # field book: plots, block, trt
print(design5$sketch)
```

```text
Parameters BIB
==============
Lambda     : 1
treatmeans : 7
Block size : 3
Blocks     : 7
Replication: 3

Efficiency factor 0.7777778

     [,1] [,2] [,3]
[1,] "C"  "G"  "A"
[2,] "E"  "F"  "C"
[3,] "A"  "D"  "F"
[4,] "D"  "G"  "E"
[5,] "B"  "A"  "E"
[6,] "C"  "B"  "D"
[7,] "G"  "F"  "B"
```

Each row of the sketch is a block; every pair of letters occurs together in exactly one row. The efficiency factor is explained at the end of Section 13.2.4.

### 13.2.4. Intrablock Analysis

The model of an incomplete block design is the additive model of the RCBD,

$$
y_{ij}=\mu+\tau_i+\beta_j+\varepsilon_{ij},\qquad \sum_{i=1}^t\tau_i=0,\quad \sum_{j=1}^b\beta_j=0,\quad \varepsilon_{ij}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma^2),
$$
observed only for the pairs $(i,j)$ with $n_{ij}=1$. Because the design is incomplete, the estimates of the RCBD (Proposition 7.2.1 in [3.8.7](/3.8.7)) are biased: the treatment mean $\bar y_{i\cdot}$ estimates $\mu+\tau_i+\frac1r\sum_jn_{ij}\beta_j$, which contains the effects of the particular blocks in which treatment $i$ appears. Treatment $i$ is favored if it happens to fall in good blocks. The remedy is to compare each observation with the mean of its own block.

Let $y_{i\cdot}$ be the total of treatment $i$ and $y_{\cdot j}$ the total of block $j$. The adjusted treatment total is

$$
Q_i=y_{i\cdot}-\frac1k\sum_{j=1}^bn_{ij}\,y_{\cdot j}=\sum_jn_{ij}\big(y_{ij}-\bar y_{\cdot j}\big),
$$
the sum of the deviations of the observations of treatment $i$ from their block means. The block effects cancel in each deviation.

**Theorem 13.2.2 (Intrablock Analysis of a BIBD)** In a BIBD:

1. $\mathbb{E}[Q_i]=\dfrac{\lambda t}{k}\tau_i$, and the least squares estimate of $\tau_i$ is
   $$
   \hat\tau_i=\frac{k\,Q_i}{\lambda t};
   $$
2. the adjusted treatment sum of squares is $\mathrm{SS}_{\mathrm{Tr(adj)}}=\sum_i\hat\tau_iQ_i=\dfrac{k\sum_iQ_i^2}{\lambda t}$, with $t-1$ degrees of freedom, and
   $$
   \mathrm{SS}_{\mathrm{T}}=\mathrm{SS}_{\mathrm{Tr(adj)}}+\mathrm{SS}_{\mathrm{Blocks}}+\mathrm{SS}_{\mathrm{E}},\qquad \mathrm{SS}_{\mathrm{Blocks}}=\frac1k\sum_jy_{\cdot j}^2-\frac{y_{\cdot\cdot}^2}{N},
   $$
   where the block sum of squares is unadjusted and the error has $N-t-b+1$ degrees of freedom;
3. under $H_0\colon\tau_1=\cdots=\tau_t=0$, $F_0=\dfrac{\mathrm{SS}_{\mathrm{Tr(adj)}}/(t-1)}{\mathrm{MS}_{\mathrm{E}}}\sim F_{t-1,\,N-t-b+1}$.

**Proof** The normal equations for $\tau_i$ and $\beta_j$ are

$$
r\mu+r\tau_i+\sum_jn_{ij}\beta_j=y_{i\cdot},\qquad k\mu+\sum_in_{ij}\tau_i+k\beta_j=y_{\cdot j}.
$$
Solving the second for $\beta_j$ and substituting into the first eliminates $\mu$ and the block effects:

$$
r\tau_i-\frac1k\sum_l\lambda_{il}\tau_l=Q_i,\qquad \lambda_{ii}=r.
$$
In a BIBD $\lambda_{il}=\lambda$ for $l\ne i$, and $\sum_{l\ne i}\tau_l=-\tau_i$, so the left side is $\frac1k[r(k-1)+\lambda]\tau_i=\frac{\lambda t}{k}\tau_i$ by Proposition 13.2.1. These reduced normal equations give $\hat\tau_i=kQ_i/(\lambda t)$; taking expectations of the same identity with $\tau$ in place of $\hat\tau$ gives $\mathbb{E}[Q_i]$, because $Q_i$ is a combination of within-block deviations from which $\mu$ and $\beta_j$ cancel. For part 2, fitting blocks first and then treatments, the extra sum of squares of the treatments given the blocks is $\sum_i\hat\tau_iQ_i$, the usual "estimates times right-hand sides" of the reduced normal equations; the blocks alone give the unadjusted $\mathrm{SS}_{\mathrm{Blocks}}$. The model has $1+(t-1)+(b-1)$ free parameters, so the error has $N-t-b+1$ degrees of freedom. Part 3 is the general linear test of the treatment effects. $\square$

**Proposition 13.2.2** The intrablock estimates satisfy

$$
\operatorname{Var}(\hat\tau_i)=\frac{k(t-1)}{\lambda t^2}\sigma^2,\qquad \operatorname{Cov}(\hat\tau_i,\hat\tau_l)=-\frac{k}{\lambda t^2}\sigma^2\ (i\ne l),\qquad \operatorname{Var}(\hat\tau_i-\hat\tau_l)=\frac{2k}{\lambda t}\sigma^2.
$$

**Proof** In a block containing $i$, $y_{ij}-\bar y_{\cdot j}$ is $(1-\frac1k)y_{ij}$ minus $\frac1k$ times the sum of the other $k-1$ observations of block $j$, so it has variance $\sigma^2[(k-1)^2+(k-1)]/k^2=\sigma^2(k-1)/k$; the $r$ blocks containing $i$ are independent, so $\operatorname{Var}(Q_i)=r(k-1)\sigma^2/k$. For $i\ne l$, only the $\lambda$ blocks containing both contribute to the covariance, each $\operatorname{Cov}(y_{ij}-\bar y_{\cdot j},\,y_{lj}-\bar y_{\cdot j})=\sigma^2[-\frac2k(1-\frac1k)+\frac{k-2}{k^2}]=-\sigma^2/k$, so $\operatorname{Cov}(Q_i,Q_l)=-\lambda\sigma^2/k$. Multiply by $(k/\lambda t)^2$ and use $r(k-1)=\lambda(t-1)$. The variance of the difference is $2\operatorname{Var}(\hat\tau_i)-2\operatorname{Cov}(\hat\tau_i,\hat\tau_l)=\frac{2k}{\lambda t^2}(t-1+1)\sigma^2$. $\square$

Balance makes the variance of every pairwise difference the same, so all pairwise comparisons have the same standard error, and **Tukey's method** ([3.8.4](/3.8.4)) applies with $\sqrt{2k\,\mathrm{MS}_{\mathrm{E}}/(\lambda t)}$ in place of $\sqrt{2\mathrm{MS}_{\mathrm{E}}/r}$. An RCBD with the same replication $r$ has $\operatorname{Var}(\hat\tau_i-\hat\tau_l)=2\sigma^2/r$; the ratio

$$
E=\frac{2\sigma^2/r}{2k\sigma^2/(\lambda t)}=\frac{\lambda t}{rk}=\frac{t(k-1)}{k(t-1)}<1
$$
is the efficiency factor of the BIBD. It measures the information lost because some comparisons must be made between blocks, assuming the same $\sigma^2$; since smaller blocks are usually more homogeneous, the incomplete design can still be the more precise one. For the Fano plane $E=7\cdot2/(3\cdot6)=0.778$, the value printed by `agricolae`.

The adjusted treatment means $\bar y_{\cdot\cdot}+\hat\tau_i$ are the least squares means of the treatments. They can be computed in practice by predicting all $tb$ cells of the complete table from the fitted additive model and averaging each row, or directly with `emmeans`. When the blocks are random, the block totals carry additional information about the treatments, which a recovery of interblock information combines with the intrablock estimates; with fixed blocks the intrablock analysis is the complete analysis.

### 13.2.5. Example: Tire Wear

**Example 13.2.1** Four rubber compounds A, B, C, D are compared in terms of wear. Because of manufacturing limitations, each of four tires can be divided into only three sections, each made of one compound; the three sections of a tire are subjected to the same road conditions. The response is the amount of wear, the treatment factor is the compound (four qualitative levels), the block factor is the tire (four levels), and the experimental unit is a third of a tire, twelve units in all. Thus $t=4$, $b=4$, $k=3$, $r=bk/t=3$ and $\lambda=r(k-1)/(t-1)=2$: design 1 of Section 13.2.2.

| Compound \ Tire | 1 | 2 | 3 | 4 | $y_{i\cdot}$ | $Q_i$ | $\bar y_{\cdot\cdot}+\hat\tau_i$ |
|---|---|---|---|---|---|---|---|
| A | 238 | 196 | 254 | | 688 | $-121.00$ | 252.29 |
| B | 238 | 213 | | 312 | 763 | $-109.33$ | 256.67 |
| C | 279 | | 334 | 421 | 1034 | $82.33$ | 328.54 |
| D | | 308 | 367 | 412 | 1087 | $148.00$ | 353.17 |
| $y_{\cdot j}$ | 755 | 717 | 955 | 1145 | 3572 | | |

For compound A, which appears in tires 1, 2, 3, $Q_A=688-(755+717+955)/3=-121$. Then $\hat\tau_A=3(-121)/(2\cdot4)=-45.375$, and with $\bar y_{\cdot\cdot}=297.67$ the adjusted mean is $252.29$. The unadjusted means $229.3$, $254.3$, $344.7$, $362.3$ differ markedly from the adjusted ones: A happens to be missing from tire 4, the tire with the most wear, and C and D both appear in it.

The adjusted treatment sum of squares is $\mathrm{SS}_{\mathrm{Tr(adj)}}=3\sum Q_i^2/8=20729$; with $\mathrm{SS}_{\mathrm{T}}=61602.7$ and $\mathrm{SS}_{\mathrm{Blocks}}=39122.7$ the error sum of squares is $1750.9$ on $12-4-4+1=5$ degrees of freedom. In R the table is the sequential ANOVA with the blocks fitted first:

```r
y <- c(238, 238, 279, NA, 196, 213, NA, 308, 254, NA, 334, 367, NA, 312, 421, 412)
comp <- as.factor(rep(LETTERS[1:4], 4))
tire <- as.factor(rep(1:4, each = 4))
fit <- lm(y ~ tire + comp)
anova(fit)
```

```text
Analysis of Variance Table

Response: y
          Df Sum Sq Mean Sq F value    Pr(>F)
tire       3  39123 13040.9  37.240 0.0007618 ***
comp       3  20729  6909.7  19.732 0.0033516 **
Residuals  5   1751   350.2
```

The order matters. With `comp` first, the row of `comp` would show the unadjusted treatment sum of squares $\frac13\sum y_{i\cdot}^2-y_{\cdot\cdot}^2/N=38814$, which contains block differences and does not test the compounds. The compounds differ significantly ($F_0=19.7$, $p=0.003$). The adjusted means and the pairwise comparisons by Tukey's method are

```r
library(emmeans)
emmeans(fit, ~ comp)
emmeans(fit, pairwise ~ comp, adjust = "tukey")
```

```text
 comp emmean   SE df lower.CL upper.CL
 A       252 11.3  5      223      281
 B       257 11.3  5      228      286
 C       329 11.3  5      299      358
 D       353 11.3  5      324      382

 contrast estimate   SE df t.ratio p.value
 A - B       -4.38 16.2  5  -0.270  0.9923
 A - C      -76.25 16.2  5  -4.705  0.0195
 A - D     -100.88 16.2  5  -6.225  0.0059
 B - C      -71.88 16.2  5  -4.435  0.0248
 B - D      -96.50 16.2  5  -5.955  0.0072
 C - D      -24.62 16.2  5  -1.519  0.4915

Results are averaged over the levels of: tire
P value adjustment: tukey method for comparing a family of 4 estimates
```

All six standard errors equal $\sqrt{2\cdot3\cdot350.2/(2\cdot4)}=16.2$, as Proposition 13.2.2 predicts. Compounds A and B wear less than C and D; A and B are not distinguished, nor are C and D. The same least squares means are obtained by predicting the four missing cells from the additive fit and averaging each row of the completed table ($252.29$, $256.67$, $328.54$, $353.17$): least squares means come from the fitted model, whatever the pattern of missing cells.

:::

## 13.3. Robust Parameter Designs

### 13.3.1. The Nominal-the-Best Problem

**Robust parameter design** ([3.8.1](/3.8.1)) seeks settings of the controllable factors of a product or process at which its performance is good and insensitive to variation that cannot be controlled. Here the method is shown on an experiment whose response must hit a target value.

**Definition 13.3.1 (Nominal-the-Best Problem)** A quality characteristic $y$ with a target value $T$ is a **nominal-the-best** problem if the goal is to bring $y$ as close to $T$ as possible; the quality loss is measured by the mean squared deviation $\mathbb{E}(y-T)^2=(\mathbb{E}y-T)^2+\operatorname{Var}(y)$. If instead the goal is to make $y$ as large (small) as possible, the problem is *larger-the-better* (*smaller-the-better*).

**Example 13.3.1 (Leaf Spring Experiment)** In the heat treatment of truck leaf springs, the response is the free height of the unloaded spring, with target $8.0$ inches. Five two-level factors are studied in a $16$-run design with three replicates of each run, $48$ observations in all:

| Factor | $-$ | $+$ |
|---|---|---|
| $B$: high heat temperature ($^\circ$F) | 1840 | 1880 |
| $C$: heating time (s) | 23 | 25 |
| $D$: transfer time (s) | 10 | 12 |
| $E$: hold down time (s) | 2 | 3 |
| $Q$: quench oil temperature ($^\circ$F) | 130–150 | 150–170 |

All factors are quantitative, but the quench oil temperature $Q$ cannot be held at a fixed value: only its range can be chosen, and within the range it varies from spring to spring. It is a hard-to-control factor and acts partly as a noise factor. (Temperatures in $^\circ$F are kept as recorded; $1840\,^\circ\mathrm{F}\approx1004\,^\circ\mathrm{C}$.)

:::

### 13.3.2. Choosing the Design

The $16$ runs form a $2^{5-1}$ **fractional factorial design** ([3.8.11](/3.8.11)). Two half fractions are natural candidates:

- $d_1$: $Q=BCDE$, defining relation $I=BCDEQ$, **resolution** V;
- $d_2$: $E=BCD$, defining relation $I=BCDE$, resolution IV.

By the maximum resolution criterion $d_1$ is better: it treats all factors equally, with every main effect aliased with a four-factor interaction and every two-factor interaction with a three-factor interaction. In robust parameter design, however, the importance of interactions is not symmetric. Robustness is achieved through interactions between control factors and noise factors: a control factor that interacts with $Q$ changes the effect of $Q$ on $y$, and by choosing its level one can make $y$ insensitive to $Q$. If prior knowledge suggests that the two-factor interactions involving $Q$ are the important ones, $d_2$ is preferred: $Q$ does not appear in the defining word $BCDE$, so $Q$ is aliased only with $BCDEQ$ and each interaction $XQ$ with a four-factor interaction, which makes every two-factor interaction involving $Q$ a **strongly clear effect**, while the price is paid among the control factors ($BC=DE$, $BD=CE$, $BE=CD$). Otherwise $d_1$ would be the more common choice. The leaf spring experiment used $d_2$.

### 13.3.3. Data and Location Effects

The design matrix with $E=BCD$, the three replicate free heights, and for each run the mean $\bar y_i$, sample variance $s_i^2$ and $\ln s_i^2$ are:

| $B$ | $C$ | $D$ | $E$ | $Q$ | Free height | | | $\bar y_i$ | $s_i^2$ | $\ln s_i^2$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $-$ | $+$ | $+$ | $-$ | $-$ | 7.78 | 7.78 | 7.81 | 7.7900 | 0.0003 | $-8.1117$ |
| $+$ | $+$ | $+$ | $+$ | $-$ | 8.15 | 8.18 | 7.88 | 8.0700 | 0.0273 | $-3.6009$ |
| $-$ | $-$ | $+$ | $+$ | $-$ | 7.50 | 7.56 | 7.50 | 7.5200 | 0.0012 | $-6.7254$ |
| $+$ | $-$ | $+$ | $-$ | $-$ | 7.59 | 7.56 | 7.75 | 7.6333 | 0.0104 | $-4.5627$ |
| $-$ | $+$ | $-$ | $+$ | $-$ | 7.94 | 8.00 | 7.88 | 7.9400 | 0.0036 | $-5.6268$ |
| $+$ | $+$ | $-$ | $-$ | $-$ | 7.69 | 8.09 | 8.06 | 7.9467 | 0.0496 | $-3.0031$ |
| $-$ | $-$ | $-$ | $-$ | $-$ | 7.56 | 7.62 | 7.44 | 7.5400 | 0.0084 | $-4.7795$ |
| $+$ | $-$ | $-$ | $+$ | $-$ | 7.56 | 7.81 | 7.69 | 7.6867 | 0.0156 | $-4.1583$ |
| $-$ | $+$ | $+$ | $-$ | $+$ | 7.50 | 7.25 | 7.12 | 7.2900 | 0.0373 | $-3.2888$ |
| $+$ | $+$ | $+$ | $+$ | $+$ | 7.88 | 7.88 | 7.44 | 7.7333 | 0.0645 | $-2.7406$ |
| $-$ | $-$ | $+$ | $+$ | $+$ | 7.50 | 7.56 | 7.50 | 7.5200 | 0.0012 | $-6.7254$ |
| $+$ | $-$ | $+$ | $-$ | $+$ | 7.63 | 7.75 | 7.56 | 7.6467 | 0.0092 | $-4.6849$ |
| $-$ | $+$ | $-$ | $+$ | $+$ | 7.32 | 7.44 | 7.44 | 7.4000 | 0.0048 | $-5.3391$ |
| $+$ | $+$ | $-$ | $-$ | $+$ | 7.56 | 7.69 | 7.62 | 7.6233 | 0.0042 | $-5.4648$ |
| $-$ | $-$ | $-$ | $-$ | $+$ | 7.18 | 7.18 | 7.25 | 7.2033 | 0.0016 | $-6.4171$ |
| $+$ | $-$ | $-$ | $+$ | $+$ | 7.81 | 7.50 | 7.59 | 7.6333 | 0.0254 | $-3.6717$ |

The analysis of location effects (effects on the mean) follows the strategy for full factorial experiments ([3.8.9](/3.8.9)), except that each estimate belongs to an alias set. With $I=BCDE$:

- $B=CDE$, $C=BDE$, $D=BCE$, $E=BCD$; $BC=DE$, $BD=CE$, $BE=CD$;
- $Q=BCDEQ$; $BQ=CDEQ$, $CQ=BDEQ$, $DQ=BCEQ$, $\mathbb{E}Q=BCDQ$; $BCQ=DEQ$, $BDQ=CEQ$, $CDQ=BEQ$.

Fitting the saturated model to all $48$ observations with **coded variables** gives $15$ estimable coefficients (half the **factorial effects**), each with standard error $0.0186$; the others are reported as not defined because they are aliases. The significant ones are

```text
            Estimate Std. Error t value Pr(>|t|)
(Intercept)  7.63604    0.01823 418.951  < 2e-16 ***
B            0.11062    0.01823   6.069 3.45e-07 ***
E            0.05187    0.01823   2.846  0.00688 **
C            0.08813    0.01823   4.835 1.90e-05 ***
Q           -0.12979    0.01823  -7.121 1.11e-08 ***
B:Q          0.04229    0.01823   2.320  0.02538 *
C:Q         -0.08271    0.01823  -4.538 4.89e-05 ***
```

(this refit of the six terms pools the other effects into the error), so the location model is

$$
\hat y=7.6360+0.1106x_B+0.0881x_C+0.0519x_E-0.1298x_Q+0.0423x_Bx_Q-0.0827x_Cx_Q.
$$

The individual $t$-tests ignore multiplicity. To test the $m$ effects simultaneously, recall that in a $2^k$-type design with $N$ observations each effect estimate $\hat\theta_i=2\hat\beta_i$ has variance $4\sigma^2/N$, and $\sigma^2$ is estimated by the pooled variance $s^2=\frac1{16}\sum s_i^2=0.0166$ on $\nu=32$ degrees of freedom. Hochberg's studentized maximum modulus test uses

$$
M=\max_{1\le i\le m}\frac{\lvert\hat\theta_i\rvert}{\operatorname{se}(\hat\theta_i)},
$$
whose null distribution is the studentized maximum modulus distribution with parameters $m$ and $\nu$, and declares $\theta_i$ significant if $\lvert\hat\theta_i\rvert\ge\operatorname{se}(\hat\theta_i)\,M_{m,\nu,0.05}$. Here $\operatorname{se}(\hat\theta_i)=\sqrt{4\cdot0.0166/48}=0.0372$ and $M_{15,32,0.05}\approx3.15$, so the critical value for an effect is $0.117$ ($0.114$ with $m=12$ if the three-factor interactions are ignored, $M_{12,32,0.05}\approx3.06$). The effects $B=0.221$, $C=0.176$, $Q=-0.260$ and $CQ=-0.165$ are significant; $E=0.104$ and $BQ=0.085$ are not. The **half-normal plot** of the effects ([3.8.10](/3.8.10)) tells the same story:

```r
library(daewr)
halfnorm(effects, labs = names(effects))
```

![Leaf spring experiment. Left: half-normal plot of the 15 location effects computed from the run means; Q, B, C and CQ stand out, with E and BQ borderline. Right: half-normal plot of the dispersion effects computed from the log sample variances; B, DQ and BCQ lie farthest above the reference line](./plots/leafspring-effects.py)

The model with the four clearly significant terms is $\hat y=7.6360+0.1106x_B+0.0881x_C-0.1298x_Q-0.0827x_Cx_Q$. The negative $CQ$ interaction is the kind of control-by-noise interaction robust design looks for: at $x_C=+1$ the effect of $Q$ on the mean is $-0.1298-0.0827$, at $x_C=-1$ it is $-0.1298+0.0827$, so a short heating time makes the free height less sensitive to the quench oil temperature.

### 13.3.4. Dispersion Effects

Factors that affect the variance are found by analyzing $z_i=\ln s_i^2$ as a response, as for the **dispersion effects** of [3.8.10](/3.8.10): the logarithm stabilizes the variance of $s_i^2$ and makes multiplicative effects additive.

```r
library(plyr)
h <- ddply(spring, ~ B * C * D * E * Q, summarise,
           ybar = mean(height), lns2 = log(var(height)))
dismod <- lm(lns2 ~ B * C * D * E * Q, h)
effects <- na.omit(coef(dismod)[-1])
halfnorm(effects, labs = names(effects), alpha = 0.3)
```

With only three replicates per run, $\ln s_i^2$ is very noisy, and the half-normal plot is read with a lenient level ($\alpha=0.3$). It picks out $B$, $DQ$ and $BCQ$ (the last aliased with $DEQ$), giving the dispersion model

$$
\hat z=\ln\hat\sigma^2=-4.9313+0.9455x_B+0.5556x_Dx_Q-0.5445x_Bx_Cx_Q.
$$

### 13.3.5. The Two-Step Procedure

A factor that affects the location but not the dispersion can move the mean without changing the variance.

**Definition 13.3.2 (Adjustment Factor)** In a robust parameter design, an **adjustment factor** is a factor that has a significant location effect but no significant dispersion effect.

**Algorithm 13.3.1 (Two-Step Procedure for Parameter Design Optimization)** Analyze $\bar y_i$ (location) and $\ln s_i^2$ (dispersion) and identify their significant effects.

1. Nominal-the-best problem: (i) choose the levels of the dispersion factors to minimize the dispersion; (ii) choose the level of an adjustment factor, not used in (i), to bring the location on target.
2. Larger-the-better or smaller-the-better problem: (i) choose the levels of the location factors to maximize (or minimize) the location; (ii) choose the levels of the dispersion factors that are not location factors to minimize the dispersion.

The order is reversed in the second case because it is usually harder to increase or decrease the response than to reduce its variance, so the harder step is done first.

In the leaf spring experiment, $x_B=-1$ minimizes the $0.9455x_B$ term. Then $\hat z=-5.8768+0.5556x_Dx_Q+0.5445x_Cx_Q$, which with $x_Q=-1$ (the lower quench oil temperature range) is minimized by $x_D=x_C=+1$: $\hat z=-6.978$, $\hat\sigma^2=0.00093$. Substituting $x_B=-1$, $x_C=+1$, $x_Q=-1$ into the location model leaves the adjustment factor $E$, which does not appear in the dispersion model:

$$
\hat y=7.6360-0.1106+0.0881+0.1298+0.0423+0.0827+0.0519x_E=7.8683+0.0519x_E.
$$
Setting $\hat y=8$ gives $x_E=2.54$, which in natural units (center $2.5$ s, half-range $0.5$ s) is a hold down time of $2.5+2.54\cdot0.5=3.77$ seconds.

This recommendation lies far outside the experimental region ($2$ to $3$ s), where the linear model has not been checked; any setting so far outside the region should be treated with caution and verified by a confirmation experiment. Also, $E$ was only borderline significant, and choosing $x_Q=-1$ assumes that the oil temperature range can be fixed in production; if $Q$ is a true noise factor, only the control-by-noise interactions ($CQ$, $BQ$, $DQ$) can be used, and the settings are chosen to be good on average over both levels of $Q$.

### 13.3.6. Minimizing the Estimated Mean Squared Error

A second technique works directly with the quality loss of Definition 13.3.1. Combining the two models gives the estimated **mean squared error**

$$
\widehat{\mathrm{MSE}}=(\hat y-8)^2+\hat\sigma^2=(\hat y-8)^2+\exp(\hat z),
$$
that is,

$$
\widehat{\mathrm{MSE}}=\big(-0.364+0.1106x_B+0.0519x_E+0.0881x_C-0.1298x_Q+0.0423x_Bx_Q-0.0827x_Cx_Q\big)^2+\exp\big(-4.9313+0.9455x_B+0.5556x_Dx_Q-0.5445x_Bx_Cx_Q\big).
$$
A complete search over the range of the factor levels, $[-1,1]^5$, finds the settings that minimize it. Here it gives $x_C=x_D=x_E=+1$, $x_Q=-1$ and $x_B\approx-0.3$, with $\hat y\approx7.97$, $\hat\sigma^2\approx0.0026$ and $\widehat{\mathrm{MSE}}\approx0.0037$. The two-step settings restricted to the region ($x_E=+1$) give $\hat y=7.92$, $\hat\sigma^2=0.0009$ and $\widehat{\mathrm{MSE}}=0.0073$: the MSE criterion trades a little more variance for a mean much closer to the target. Minimizing $\widehat{\mathrm{MSE}}$ is particularly attractive when no adjustment factor can be identified, so that the two-step procedure cannot be applied.

## 13.4. Response Surface Designs

### 13.4.1. Designs for a Quadratic Model

**Response surface methodology** ([3.8.1](/3.8.1)) models a **response surface** $y=f(x_1,\dots,x_k)$ of quantitative factors near the region of interest by a low-order polynomial, usually the second-order model

$$
y=\beta_0+\sum_{i=1}^k\beta_ix_i+\sum_{i<j}\beta_{ij}x_ix_j+\sum_{i=1}^k\beta_{ii}x_i^2+\varepsilon,
$$
which has $(k+1)(k+2)/2$ parameters ($10$ for $k=3$) and can describe a maximum, a minimum or a saddle. A two-level design cannot estimate the pure quadratic coefficients $\beta_{ii}$, and the $3^k$ designs of [3.8.12](/3.8.12) can, but they are wasteful: $27$ runs for three factors and $81$ for four, most of them spent on high-order interactions. The main reason for studying $3^k$ designs is to understand their confounding; for quantitative factors two more economical classes are generally used instead.

![Three designs for a three-factor quadratic model in coded units: the 3^3 factorial with 27 runs, the Box-Behnken design with the 12 edge midpoints and 3 center runs (15 runs), and the rotatable central composite design with 8 factorial, 6 axial and 3 center runs (17 runs)](./plots/rsm-designs.py)

### 13.4.2. Central Composite Designs

**Definition 13.4.1 (Central Composite Design)** The Box–Wilson **central composite design** (CCD) for $k$ factors in coded units consists of

- a $2^k$ factorial, or a fractional factorial of resolution V, with $n_F$ runs at $(\pm1,\dots,\pm1)$;
- $2k$ **axial points** (star points) at $(\pm\alpha,0,\dots,0),\dots,(0,\dots,0,\pm\alpha)$;
- $n_C$ **center points** at $(0,\dots,0)$,

for $N=n_F+2k+n_C$ runs in all.

The CCD is the most popular class of designs for fitting the second-order model. Each of the three elements has a job:

- the factorial (corner) points estimate the linear effects and the two-factor interactions;
- the center points estimate the pure error variance $\sigma^2$ without assuming a model, give a test of curvature (whether a linear model suffices) and of lack of fit, measure the stability of the process during the experiment, and increase the power of the design;
- the axial points estimate the pure quadratic effects $\beta_{ii}$, and represent new extreme values for each factor.

Why are the axial points needed? With corner and center points only, every column $x_i^2$ equals $1$ at the corners and $0$ at the center: the columns of $x_1^2,\dots,x_k^2$ are identical, so only the sum $\sum_i\beta_{ii}$ is estimable (the curvature test), not the individual coefficients. At the axial points $x_i^2=\alpha^2$ for one factor and $0$ for the others, which separates the $\beta_{ii}$.

The CCD is well suited to **sequential experimentation**: a two-level factorial with center points is run first; if the curvature test shows that a first-order model is inadequate, the axial points are added as a second block, and the two blocks together form the CCD.

The distance $\alpha$ of the axial points controls the variance of the predictions. A design is rotatable if the variance of the predicted response $\hat y(\boldsymbol{x})$ depends only on the distance of $\boldsymbol{x}$ from the center, so that the design provides the same precision in all directions. A CCD is rotatable when $\alpha=n_F^{1/4}$: $\alpha=\sqrt2=1.414$ for $k=2$ and $\alpha=8^{1/4}=1.682$ for $k=3$. The number of center points is usually three to five; besides estimating $\sigma^2$, they keep the prediction variance near the center from being much larger than elsewhere.

Three variants place the points differently relative to the cube of the original factor ranges $[-1,1]^k$:

![The three types of central composite design for two factors: circumscribed (CCC, axial points outside the factor ranges at alpha = 1.414), inscribed (CCI, the CCC scaled into the ranges, axial points at the limits) and face-centered (CCF, alpha = 1, axial points at the centers of the faces); the dotted circle shows that the CCC and CCI lie on a circle and are rotatable](./plots/ccd-types.py)

- circumscribed (CCC): the original CCD, with $\alpha>1$; five levels per factor, rotatable, high-quality predictions over the entire design space, but the axial points lie outside the original ranges, which may not be feasible;
- inscribed (CCI): the CCC scaled down so that the axial points are at the limits $\pm1$ and the factorial points at $\pm1/\alpha$; five levels, uses only points within the ranges, but does not give the same prediction quality over the entire space;
- face-centered (CCF): $\alpha=1$; three levels per factor, all points within the ranges, relatively high-quality predictions over the whole region, but poor precision for the pure quadratic coefficients, and not rotatable.

### 13.4.3. Box–Behnken Designs

**Definition 13.4.2 (Box–Behnken Design)** A **Box–Behnken design** places the treatment combinations at the midpoints of the edges of the cube $[-1,1]^k$ of the experimental region, together with center runs; it is built by combining two-level factorials in subsets of the factors with the remaining factors at their center level. For three factors it consists of the $12$ points with two coordinates $\pm1$ and one coordinate $0$, plus center points.

A Box–Behnken design requires at least three continuous factors and always uses three levels per factor (a CCC uses five). It never includes runs with all factors at their extreme settings, and its points lie on a sphere of radius $\sqrt2$, so it is rotatable or nearly so. It usually has fewer runs than a CCD: for $k=3$, $12+3=15$ runs against $8+6+3=17$. Because it contains no embedded factorial design, it is not suited to sequential experimentation; because it has no axial points, all design points fall within the safe operating zone. This makes it advantageous when the extreme combinations of factor levels are prohibitively expensive or physically impossible to run. Its weakness is the reverse side of the missing corners: prediction is poor near the corners of the cube, as for the CCI.

### 13.4.4. Comparison

| Design | Levels per factor | Points outside $[-1,1]^k$ | Runs for $k=3$ | Strengths | Weaknesses |
|---|---|---|---|---|---|
| $3^k$ factorial | 3 | no | 27 | all effects of the $3^k$ ANOVA | too many runs |
| CCC | 5 | yes (axial) | 14 + center | rotatable; high-quality prediction everywhere; sequential | needs settings outside the original ranges |
| CCI | 5 | no | 14 + center | rotatable; within ranges | poorer prediction near the boundary of the cube |
| CCF | 3 | no | 14 + center | within ranges; three levels | poor precision for $\beta_{ii}$; not rotatable |
| Box–Behnken | 3 | no | 12 + center | fewest runs for 3 or 4 factors; avoids extreme corners | poor prediction at the corners; not sequential |

## Summary

- **Analysis of covariance** adds a measured nuisance variable to the ANOVA model, $Y_{ij}=\mu+\tau_i+\gamma(x_{ij}-\bar x_{\cdot\cdot})+\varepsilon_{ij}$ (Definition 13.1.2), assuming linearity, parallel lines and a covariate unaffected by the treatments. It reduces the error variance ($\mathrm{SS}_{\mathrm{E}}=E_{yy}-E_{xy}^2/E_{xx}$, Proposition 13.1.1) and compares treatments at a common covariate value through the adjusted means $\bar y_{i\cdot}-\hat\gamma(\bar x_{i\cdot}-\bar x_{\cdot\cdot})$ (Definition 13.1.3), which are least squares means.
- The treatment test is a general linear test against the model with the covariate only (Theorem 13.1.1); in practice: check the slopes, test equal slopes by the treatment-by-covariate interaction, then fit the equal-slopes model with the covariate first. Covariate balance still matters, for precision and robustness to the model (Proposition 13.1.2).
- A balanced incomplete block design has blocks of size $k<t$ in which every pair of treatments meets $\lambda$ times; $tr=bk$ and $\lambda(t-1)=r(k-1)$ (Proposition 13.2.1), and $b\ge t$ (Theorem 13.2.1).
- Intrablock analysis: $Q_i=y_{i\cdot}-\frac1k\sum_jn_{ij}y_{\cdot j}$, $\hat\tau_i=kQ_i/(\lambda t)$, $\mathrm{SS}_{\mathrm{Tr(adj)}}=k\sum Q_i^2/(\lambda t)$ with blocks fitted first (Theorem 13.2.2); every pairwise difference has variance $2k\sigma^2/(\lambda t)$ (Proposition 13.2.2), and the efficiency factor is $\lambda t/(rk)$.
- **Robust parameter design** for a nominal-the-best problem (Definition 13.3.1) models the location $\bar y_i$ and the dispersion $\ln s_i^2$ of replicated runs. The two-step procedure (Algorithm 13.3.1) minimizes the dispersion and then moves the mean to target with an adjustment factor (Definition 13.3.2); alternatively, minimize $(\hat y-T)^2+\exp(\hat z)$. Control-by-noise interactions are the key to robustness, which affects the choice of the fraction.
- **Response surface** designs fit the second-order model economically: the central composite design (Definition 13.4.1: factorial, axial and center points; rotatable when $\alpha=n_F^{1/4}$; variants CCC, CCI, CCF) and the Box–Behnken design (Definition 13.4.2: edge midpoints, three levels, no extreme corners).

## Questions

1. In the covariance model $Y_{ij}=\mu+\tau_i+\gamma(x_{ij}-\bar x_{\cdot\cdot})+\varepsilon_{ij}$, which reduced model is used by the general linear test of the treatment effects: $Y_{ij}=\mu+\gamma(x_{ij}-\bar x_{\cdot\cdot})+\varepsilon_{ij}$, $Y_{ij}=\mu+\tau_i+\varepsilon_{ij}$ or $Y_{ij}=\mu+\varepsilon_{ij}$?

   **Answer** $Y_{ij}=\mu+\gamma(x_{ij}-\bar x_{\cdot\cdot})+\varepsilon_{ij}$. Under $H_0\colon\tau_i=0$ only the treatment terms disappear; the covariate stays in the model, so the test compares treatments with the covariate held fixed (Theorem 13.1.1). The second model drops the covariate instead, and the third drops both.

2. In the salary example the adjusted and unadjusted gender differences are both $22.4$. Why, and why is the conclusion of the analysis nevertheless different from that of the one-way ANOVA?

   **Answer** Both groups have mean $3$ working years, so $\bar x_{1\cdot}-\bar x_{2\cdot}=0$ and the adjustment term $\hat\gamma(\bar x_{1\cdot}-\bar x_{2\cdot})$ vanishes. The covariate explains most of the within-group salary variation ($r_w^2=E_{xy}^2/(E_{xx}E_{yy})\approx0.96$), so $\mathrm{MS}_{\mathrm{E}}$ drops from $593.2$ to $26.4$, the standard error of the difference from about $15.4$ to $3.25$, and the difference becomes highly significant.

3. We want $6$ blocks, $4$ treatments and block size $2$. Find $t$, $b$, $r$, $k$, $\lambda$, and construct the design.

   **Answer** $t=4$, $b=6$, $k=2$, $r=bk/t=3$, $\lambda=r(k-1)/(t-1)=1$. The design is the unreduced BIBD whose blocks are the six pairs $\{A,B\},\{A,C\},\{A,D\},\{B,C\},\{B,D\},\{C,D\}$ (the table in Section 13.2.1).

4. Does a BIBD with $t=6$ treatments in blocks of size $k=4$ and $r=4$ replicates exist? What is the smallest replication for which the parameter conditions hold?

   **Answer** $\lambda=r(k-1)/(t-1)=12/5$ is not an integer, so no. We need $5\mid 3r$, so $r$ must be a multiple of $5$; with $r=10$, $b=tr/k=15$ and $\lambda=6$, which is realized by the unreduced design of all $\binom64=15$ subsets of size $4$.

5. In the tire wear example, why would $\hat\tau_i=\bar y_{i\cdot}-\bar y_{\cdot\cdot}$ be a poor estimate? Compute $\hat\tau_D$ and compare.

   **Answer** $\bar y_{i\cdot}$ estimates $\mu+\tau_i+\frac1r\sum_jn_{ij}\beta_j$, which contains the effects of the tires that carry compound $i$. D appears in tires 2, 3, 4, which include the high-wear tire 4: $\bar y_{D\cdot}-\bar y_{\cdot\cdot}=362.33-297.67=64.67$, while $Q_D=1087-(717+955+1145)/3=148$ and $\hat\tau_D=3\cdot148/8=55.5$. Part of D's apparent excess wear is due to its tires.

6. Show that in a BIBD $\sum_iQ_i=0$, and explain why this is consistent with $\sum_i\hat\tau_i=0$.

   **Answer** $\sum_iQ_i=\sum_iy_{i\cdot}-\frac1k\sum_j y_{\cdot j}\sum_in_{ij}=y_{\cdot\cdot}-\frac1k\sum_jk\,y_{\cdot j}=y_{\cdot\cdot}-y_{\cdot\cdot}=0$, since every block has $k$ units. As $\hat\tau_i=kQ_i/(\lambda t)$ is proportional to $Q_i$, the estimates automatically satisfy the constraint $\sum_i\hat\tau_i=0$.

7. Five two-level factors are studied in $16$ runs. Write the design in the form $2^{x}$ and explain why, in the leaf spring experiment, $d_2\colon E=BCD$ was preferred to the resolution V design $d_1\colon Q=BCDE$.

   **Answer** It is a $2^{5-1}$ design. In robust parameter design the control-by-noise interactions $BQ,CQ,DQ,\mathbb{E}Q$ are what make robustness possible, so they should be estimable without doubt. In $d_2$ the noise factor $Q$ is not in the defining word, and each $XQ$ is aliased only with a four-factor interaction (strongly clear), whereas in $d_1$ each two-factor interaction is aliased with a three-factor interaction. The price of $d_2$ is that the interactions among the control factors are aliased in pairs.

8. Why does the two-step procedure for a nominal-the-best problem first minimize the dispersion and then adjust the location, while for a larger-the-better problem the order is reversed?

   **Answer** For a nominal-the-best problem the mean can usually be shifted to target by an adjustment factor that does not affect the variance, so reducing the variance first loses nothing. For a larger- or smaller-the-better problem, moving the mean in the desired direction is usually the harder goal; the location factors are set first to optimize the mean, and the remaining dispersion factors are then used to reduce the variance.

9. Why does a central composite design need axial points? How many runs does a rotatable CCD for $k=4$ factors with a full factorial and $4$ center points have, and what is $\alpha$?

   **Answer** At the factorial and center points every $x_i^2$ column is the same ($1$ at corners, $0$ at the center), so the individual pure quadratic coefficients $\beta_{ii}$ cannot be estimated, only their sum; the axial points vary one $x_i^2$ at a time. For $k=4$: $n_F=16$, $2k=8$ axial points, $n_C=4$, so $N=28$ runs, and $\alpha=16^{1/4}=2$. The second-order model has $15$ parameters.

10. When would you prefer a Box–Behnken design to a central composite design?

    **Answer** When extreme combinations of factor levels (all factors at their limits) are expensive, unsafe or impossible, and when the experiment is run in one stage rather than sequentially, with three or four factors where the Box–Behnken design needs fewer runs. A CCD is preferred when a factorial experiment has already been run (axial points can be added), when good prediction near the corners matters, or when settings outside the ranges are allowed (CCC).
