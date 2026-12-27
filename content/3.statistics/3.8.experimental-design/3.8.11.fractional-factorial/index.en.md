---
title: Two-Level Fractional Factorial Designs
description: Balance, orthogonality and strength; why a fraction of a 2^k design is enough; the 2^(k-1) design with generators, defining relation, defining words and alias structure; clear effects and design resolution; estimation, confirmation runs and sequential experiments in the filtration rate example; the 2^(k-2) design with the defining contrast subgroup and the wordlength pattern in the injection molding example; projection, maximum resolution and minimum aberration; general 2^(k-p) designs, blocking a fraction, and de-aliasing by full and single-factor fold-over.
---

A $2^k$ **full factorial design** with $k$ factors needs $2^k$ runs per replicate: $64$ runs for six factors, $128$ for seven, $1024$ for ten. Most of these runs are spent on estimating interactions of three or more factors, which in practice are usually negligible. A **fractional factorial design** runs only a carefully chosen subset of the $2^k$ treatment combinations, a $2^{-p}$ fraction, and uses the redundancy of the full design to buy information about the main effects and the low-order interactions. The price is that every estimate is the sum of several effects, which are said to be aliased; the art of fractional factorial design is to choose the fraction so that the effects of interest are aliased only with effects that can be assumed negligible.

This chapter builds on the **two-level factorial design** of [3.8.9](/3.8.9) (**factorial effects**, their contrasts and estimation, and the fundamental principles) and on the **unreplicated factorial design** of [3.8.10](/3.8.10) (normal probability plots of effects, **confounding with blocks**, the filtration rate experiment). Aliasing in a fraction is the same algebra as confounding with blocks: one of the blocks of a $2^4$ design blocked by the **defining contrast** $ABCD$ is itself a half fraction. Section 11.1 states the properties that make a factorial design good, balance, orthogonality and their generalization, strength. Section 11.2 explains why a fraction is enough. Sections 11.3 and 11.4 develop the half fraction $2^{k-1}$ and the quarter fraction $2^{k-2}$ with two worked examples, and introduce the criteria for comparing designs: resolution and minimum aberration. Section 11.5 treats the general $2^{k-p}$ design, blocking, and fold-over designs that resolve aliases after the first experiment. The extension to three-level designs follows in [3.8.12](/3.8.12).

## 11.1. Key Properties

### 11.1.1. Balance and Orthogonality

Write a two-level design with $N$ runs and $k$ factors as an $N\times k$ matrix whose entries are $-1$ (low level) and $+1$ (high level). Two properties of the $2^k$ design carry over to every good fraction.

**Definition 11.1.1 (Balance and Orthogonality)** A design is **balanced** (marginally balanced) if each level of each factor appears in the same number of runs; in a two-level design, each column contains $N/2$ entries $-1$ and $N/2$ entries $+1$. A design is **orthogonal** if, for any two factors, every combination of their levels appears equally often; in a two-level design, each of the pairs $(-,-),(-,+),(+,-),(+,+)$ appears $N/4$ times in any two columns.

For two-level columns $\boldsymbol{x}_i,\boldsymbol{x}_j\in\{-1,1\}^N$ of a balanced design, orthogonality in this combinatorial sense is equivalent to $\boldsymbol{x}_i^{\mathsf T}\boldsymbol{x}_j=0$: if $n_{ab}$ counts the pairs $(a,b)$, balance gives $n_{++}+n_{+-}=n_{-+}+n_{--}=n_{++}+n_{-+}=N/2$, and $\boldsymbol{x}_i^{\mathsf T}\boldsymbol{x}_j=n_{++}+n_{--}-n_{+-}-n_{-+}=0$ then forces all four counts to equal $N/4$. Orthogonal columns make the least squares estimates of the main effects uncorrelated, so each main effect is estimated as if the other factors were not there.

### 11.1.2. Strength

Balance concerns one column at a time, orthogonality two columns at a time. The natural generalization looks at $t$ columns at a time.

**Definition 11.1.2 (Strength)** A design has **strength** $t$ if, for any $t$ of its factors, every combination of their levels appears equally often. Such a design matrix is called an orthogonal array of strength $t$ (formally defined in [3.8.12](/3.8.12)).

Strength $1$ is balance and strength $2$ is orthogonality. The $2^k$ full factorial has strength $k$: all $2^k$ level combinations of all $k$ factors occur once. A design of strength $t$ has strength $t'$ for every $t'<t$. For example, the four-run array

| Run | $A$ | $B$ | $C$ |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 1 |
| 3 | 1 | 2 | 2 |
| 4 | 2 | 1 | 2 |

has each level twice in each column (strength $1$), each of the four combinations once in any two columns (strength $2$), but only four of the eight combinations of $(A,B,C)$ (not strength $3$). So it has strength $2$, and the main effects of $A$, $B$, $C$ can be estimated independently.

For two-level designs, strength translates into orthogonality between effect columns (products of factor columns). Two effect columns that together involve at most $t$ factors are orthogonal: their inner product is the sum of the product column of the factors that appear in exactly one of them, and under a uniform joint distribution of at most $t$ factors such a product column takes the values $\pm1$ equally often. Hence:

| Strength | Orthogonality guaranteed |
|---|---|
| $2$ | main effects mutually orthogonal |
| $3$ | in addition, main effects orthogonal to two-factor interactions |
| $4$ | in addition, two-factor interactions mutually orthogonal |
| $k$ | all $2^k-1$ effect columns of the complete model mutually orthogonal |

The higher the strength, the larger the set of effects whose columns are guaranteed to be orthogonal. Fractional factorial designs are constructed so that they have strength at least $2$, and as high as the run size allows.

## 11.2. The Idea of a Fractional Factorial Design

### 11.2.1. Motivation

In the early stage of an investigation there are often many candidate factors, precisely because not much is known about the system. With $r$ replicates a $2^k$ design needs $r2^k$ runs, and once $k$ is large enough to be interesting the design is too large even with $r=1$: time, money or material run out. At this stage the goal is factor screening, and the design is a **screening design**: to identify efficiently the few factors with large effects.

Most of the degrees of freedom of a large full factorial go to effects that are rarely of interest. With $k=7$ factors there are $2^7-1=127$ degrees of freedom: $7$ for main effects, $\binom72=21$ for two-factor interactions, and $127-7-21=99$ for interactions of order three or more. A fraction is justified by three empirical regularities discussed in [3.8.9](/3.8.9):

- the **effect sparsity principle**: there may be many factors, but only a few of them are important;
- the **effect hierarchy principle**: the system is dominated by main effects and low-order interactions;
- projection: a well-chosen fraction contains a full factorial in any small subset of the factors (Section 11.4.2), so if only a few factors turn out to matter, the fraction behaves like a full factorial in them.

The questions are then which subset of the level combinations to run, and how to keep balance and orthogonality in the subset.

### 11.2.2. The Price: Aliasing

There is no free lunch. In a smaller design some effects can no longer be distinguished from others: the price of a fraction is the aliasing (confounding) of effects. Two features soften the price. First, by sparsity and hierarchy most aliased partners are negligible. Second, fractional designs are well suited to *sequential experimentation*: runs can be added to a fraction to resolve ambiguities in its interpretation (Sections 11.3.4 and 11.5.3). Fractional factorials are almost always run unreplicated, often with a few center points added to estimate the pure error and to check for curvature.

## 11.3. The $2^{k-1}$ Design

### 11.3.1. Aliases, Defining Relation and Defining Words

Recall the filtration rate experiment of [3.8.10](/3.8.10): four factors $A$ (temperature), $B$ (pressure), $C$ (formaldehyde concentration) and $D$ (stirring rate), each at two levels, with the filtration rate as the response. The $2^4$ full factorial has $16$ runs. Suppose the resources allow only $8$. Then we must choose half of the $16$ level combinations, a $2^{4-1}$ fractional factorial design, with $k=4$ factors, fraction index $p=1$ and $N=2^4/2^1=8$ runs. Which half?

The construction aliases the extra factor with an interaction that we are willing to lose:

1. Choose $k-1=3$ factors, say $A$, $B$, $C$, and write down the $2^3$ full factorial in them: the *basic design*.
2. Set the levels of the fourth factor equal to the product of the columns of a high-order interaction of the basic factors, here $D=ABC$.

| Run | $A$ | $B$ | $C$ | $D=ABC$ | Treatment | Filtration rate |
|---|---|---|---|---|---|---|
| 1 | $-$ | $-$ | $-$ | $-$ | $(1)$ | 45 |
| 2 | $+$ | $-$ | $-$ | $+$ | $ad$ | 100 |
| 3 | $-$ | $+$ | $-$ | $+$ | $bd$ | 45 |
| 4 | $+$ | $+$ | $-$ | $-$ | $ab$ | 65 |
| 5 | $-$ | $-$ | $+$ | $+$ | $cd$ | 75 |
| 6 | $+$ | $-$ | $+$ | $-$ | $ac$ | 60 |
| 7 | $-$ | $+$ | $+$ | $-$ | $bc$ | 80 |
| 8 | $+$ | $+$ | $+$ | $+$ | $abcd$ | 96 |

The eight treatment combinations are distinct, so they form half of the $2^4$ design. The design is balanced and orthogonal (each pair of columns contains each sign pair twice). Moreover, the elementwise product of the columns $A$, $B$, $C$ and $D$ is the column of $+1$'s, written $I$:

$$
I=ABCD,
$$
because $D\cdot D=I$ for a column of $\pm1$ entries. This identity characterizes the fraction: the chosen half consists exactly of the treatment combinations with $x_Ax_Bx_Cx_D=+1$.

**Definition 11.3.1 (Generator, Defining Relation, Defining Word)** In a $2^{k-p}$ design, a relation such as $D=ABC$ that sets the levels of an added factor from the basic design is a **design generator**. The equivalent relation $I=ABCD$, stating that the product of the columns of a set of factors is the column of ones, is a **defining relation**, and the set of factors in it, $ABCD$, is a **defining word** (also called a defining contrast). The number of letters in a word is its **wordlength**.

Effect columns multiply by the rule that the columns of effects are elementwise products of factor columns, with $X^2=I$ for every factor $X$. Consider the $2^4-1=15$ factorial effects $A,B,C,D,AB,\dots,ABCD$, whose contrast columns are obtained from the factor columns by multiplication. In the half fraction, the contrast of $A$ and the contrast of $BCD$ are the same column:

$$
A=\bar y_{A+}-\bar y_{A-}=\tfrac14(-y_1+y_2-y_3+y_4-y_5+y_6-y_7+y_8)=\bar y_{BCD+}-\bar y_{BCD-}=BCD,
$$
since $BCD=A\cdot ABCD=A\cdot I=A$. The data cannot distinguish the two effects: the single contrast estimates $A+BCD$.

**Definition 11.3.2 (Aliases, Alias Structure)** Two factorial effects are **aliases** (aliased with each other) if their contrast columns in the design coincide up to sign, so that only a linear combination of them can be estimated. The aliases of an effect $X$ are obtained by multiplying $X$ by each defining word. The partition of all factorial effects into groups of mutually aliased effects is the **alias structure** of the design.

For this design, called $d_1$, multiplying each effect by $ABCD$ gives

$$
\begin{aligned}
I&=ABCD, & A&=BCD, & B&=ACD, & C&=ABD,\\
D&=ABC, & AB&=CD, & AC&=BD, & AD&=BC.
\end{aligned}
$$
All $16$ factorial effects (including the grand mean $I$) are partitioned into $8$ groups of $2$ aliased effects; the $8$ runs can estimate one linear combination per group.

### 11.3.2. Clear Effects and Resolution

Not all aliasing is equally harmful. If a main effect is aliased only with three-factor interactions, which are usually negligible, its estimate can be attributed to the main effect.

**Definition 11.3.3 (Clear Effects)** A main effect or two-factor interaction is **clear** if it is not aliased with any other main effect or two-factor interaction, and **strongly clear** if it is not aliased with any other main effect, two-factor interaction or three-factor interaction.

A clear effect is estimable under the assumption that interactions of order three and higher are negligible; a strongly clear effect is estimable under the weaker assumption that interactions of order four and higher are negligible. In $d_1$ the four main effects are clear (their aliases are three-factor interactions), but none is strongly clear; the six two-factor interactions are aliased in pairs and none is clear.

The same four factors can be put into a different half fraction. The generator $D=AB$ gives the defining relation $I=ABD$ and a design $d_2$ with alias structure

$$
\begin{aligned}
I&=ABD, & A&=BD, & B&=AD, & C&=ABCD,\\
D&=AB, & CD&=ABC, & AC&=BCD, & BC&=ACD.
\end{aligned}
$$
Which design is better? In $d_2$ the main effects $A$, $B$, $D$ are aliased with two-factor interactions; only $C$ is clear (and even strongly clear), but $A$, $B$, $D$ are not. In $d_1$ all main effects are clear. The difference is the length of the defining word.

**Definition 11.3.4 (Resolution)** The **design resolution** of a fractional factorial design is the smallest wordlength among its defining words. It is written as a Roman numeral subscript: $d_1$ ($I=ABCD$) is a $2^{4-1}_{\mathrm{IV}}$ design and $d_2$ ($I=ABD$) a $2^{4-1}_{\mathrm{III}}$ design.

**Proposition 11.3.1** In a design of resolution $R$, no $i$-factor effect is aliased with any other effect involving fewer than $R-i$ factors.

**Proof** If an $i$-factor effect $X$ is aliased with a $j$-factor effect $Y\ne X$, then $XY=W$ for a defining word $W$ (up to sign), since $X=YW$ is equivalent to $XY=W$ when $W^2=I$. The letters of $XY$ are those that appear in exactly one of $X$ and $Y$, so the wordlength of $W$ is at most $i+j$. By the definition of resolution it is at least $R$, hence $i+j\ge R$, that is $j\ge R-i$. $\square$

The common resolutions mean the following.

| Resolution | Main effects | Two-factor interactions |
|---|---|---|
| III | not aliased with each other, but aliased with two-factor interactions | aliased with main effects |
| IV | not aliased with each other or with two-factor interactions (clear) | aliased with each other |
| V | not aliased with each other or with two- or three-factor interactions | not aliased with each other, but aliased with three-factor interactions |

In $d_1$ (resolution IV) the main effects are not aliased with other main effects or with two-factor interactions; in $d_2$ (resolution III) the main effects are only not aliased with other main effects. Higher resolution means that the effects of interest are aliased with effects of higher order, which by the hierarchy principle are less likely to be important. This gives the first criterion for choosing a fraction, the *maximum resolution criterion*: among fractional factorial designs with the same $k$ and $p$, prefer a design with the maximum resolution.

For $k=4$, $p=1$, the defining word can have length $2$, $3$ or $4$, so $d_1$ has the maximum resolution and is optimal among all $2^{4-1}$ designs.

### 11.3.3. Estimation of Effects

In the half fraction of the filtration rate experiment let $L_X$ denote the estimate obtained from the contrast of the effect $X$ (the contrast divided by $N/2=4$). Because of the aliasing,

$$
\begin{aligned}
L_I&\to I+ABCD, & L_A&\to A+BCD, & L_B&\to B+ACD, & L_C&\to C+ABD,\\
L_D&\to D+ABC, & L_{AB}&\to AB+CD, & L_{AC}&\to AC+BD, & L_{AD}&\to AD+BC,
\end{aligned}
$$
where the arrow means "estimates". Only one effect from each alias group can be put into a regression model; the others are linearly dependent on it. Fitting the main effects and the representatives $AB$, $AC$, $AD$ uses all $7$ degrees of freedom:

```r
model <- lm(rate ~ A + B + C + D + I(A*B) + I(A*C) + I(A*D), plant1)
summary(model)
anova(model)
```

```text
            Estimate Std. Error t value Pr(>|t|)
(Intercept)    70.75         NA      NA       NA
A               9.50         NA      NA       NA
B               0.75         NA      NA       NA
C               7.00         NA      NA       NA
D               8.25         NA      NA       NA
I(A * B)       -0.50         NA      NA       NA
I(A * C)       -9.25         NA      NA       NA
I(A * D)        9.50         NA      NA       NA

Residual standard error: NaN on 0 degrees of freedom
Multiple R-squared:      1,	Adjusted R-squared:    NaN

          Df Sum Sq Mean Sq F value Pr(>F)
A          1  722.0   722.0
B          1    4.5     4.5
C          1  392.0   392.0
D          1  544.5   544.5
I(A * B)   1    2.0     2.0
I(A * C)   1  684.5   684.5
I(A * D)   1  722.0   722.0
Residuals  0    0.0
```

All eight residuals are zero: the model is a **saturated model**, with as many parameters as runs ($k=N-1$ effect columns), and no degrees of freedom are left for the error. As in the unreplicated $2^k$ designs of [3.8.10](/3.8.10), the effects (twice the coefficients) are judged on a **normal probability plot**: $L_A=19.0$, $L_C=14.0$, $L_D=16.5$, $L_{AC}=-18.5$ and $L_{AD}=19.0$ fall off the line through the small effects $L_B=1.5$ and $L_{AB}=-1.0$ (left panel of the figure below; the right panel belongs to Section 11.4.1).

![Normal probability plots of the effect estimates. Left, the 2^(4-1) half fraction of the filtration rate experiment, with the large effects A, C, D, AC and AD labeled by their alias pairs; right, the 2^(6-2) injection molding experiment, where A, B, AB and the suspicious AD and ACD stand out](./plots/effects-normal-plot.py)

The potentially important effects are therefore $A$, $C$, $D$, $AC$ and $AD$. Since $A$, $C$, $D$ are large and $B$ is negligible, the hierarchy principle and the **effect heredity principle** attribute $L_{AC}$ to $AC$ rather than $BD$ and $L_{AD}$ to $AD$ rather than $BC$. Can we now simplify the model to `rate ~ A + C + D + I(A*C) + I(A*D)`? Yes, but not on the basis of a **general linear test** against the saturated model: the **full model** has $0$ residual degrees of freedom, so the $F$ statistic is undefined (R reports the reduced model's residual sum of squares $6.5$ on $2$ df and nothing else). The simplification rests on effect sparsity and the normal plot; the two dropped effects, $B$ and $AB$, then provide $2$ degrees of freedom for the error.

```text
            Estimate Std. Error t value Pr(>|t|)
(Intercept)  70.7500     0.6374  111.00 8.11e-05 ***
A             9.5000     0.6374   14.90  0.00447 **
C             7.0000     0.6374   10.98  0.00819 **
D             8.2500     0.6374   12.94  0.00592 **
I(A * C)     -9.2500     0.6374  -14.51  0.00471 **
I(A * D)      9.5000     0.6374   14.90  0.00447 **

Residual standard error: 1.803 on 2 degrees of freedom
Multiple R-squared:  0.9979,	Adjusted R-squared:  0.9926
F-statistic: 188.6 on 5 and 2 DF,  p-value: 0.005282
```

With $x_1,x_3,x_4$ the coded levels of $A$, $C$, $D$, the fitted model is

$$
\hat y=70.75+9.50x_1+7.00x_3+8.25x_4-9.25x_1x_3+9.50x_1x_4 .
$$
The estimates did not change when $B$ and $AB$ were dropped, because the columns are orthogonal.

A model fitted to a fraction should be checked by a *confirmation experiment*: predict the response at a level combination that was not in the design, then run it. For the combination $(A,B,C,D)=(+,+,-,+)$ the model predicts $\hat y=70.75+9.50-7.00+8.25+9.25+9.50=100.25$; the observed response is $104$, in good agreement given $\hat\sigma=1.8$ to $4.4$.

Compare this with the full design. Fitting the same terms to all $16$ runs of the $2^4$ design gives $\hat y=70.06+10.81x_1+4.94x_3+7.31x_4-9.06x_1x_3+8.31x_1x_4$ with standard errors $1.104$ and $\hat\sigma=4.417$ on $10$ df. The half fraction leads to the same model and similar coefficients with half the runs. The precision is not the same, however: in a two-level design every coefficient has variance $\sigma^2/N$ (every effect $4\sigma^2/N$), so halving $N$ doubles the variance of the effect estimates. The smaller standard errors in the fraction ($0.6374=1.803/\sqrt8$ against $1.104=4.417/\sqrt{16}$) come from the small and unreliable error estimate on $2$ df, not from a gain in precision.

### 11.3.4. Resolving the Ambiguities: Sequential Experiments

The estimates of a fraction are estimates of sums of aliased effects:

| Estimate | $L_I$ | $L_A$ | $L_B$ | $L_C$ | $L_D$ | $L_{AB}$ | $L_{AC}$ | $L_{AD}$ |
|---|---|---|---|---|---|---|---|---|
| Value | 141.5 | 19.0 | 1.5 | 14.0 | 16.5 | $-1.0$ | $-18.5$ | 19.0 |
| Estimates | $I+ABCD$ | $A+BCD$ | $B+ACD$ | $C+ABD$ | $D+ABC$ | $AB+CD$ | $AC+BD$ | $AD+BC$ |

($L_I=2\bar y$ is the contrast of the column $I$ divided by $N/2$.) In R, `alias()` finds the linearly dependent terms of a model formula in the given design:

```r
alias(rate ~ A * B * C * D, plant1)
```

```text
Complete :
        (Intercept) A B C D A:B A:C B:C
A:D     0           0 0 0 0 0   0   1
B:D     0           0 0 0 0 0   1   0
C:D     0           0 0 0 0 1   0   0
A:B:C   0           0 0 0 1 0   0   0
A:B:D   0           0 0 1 0 0   0   0
A:C:D   0           0 1 0 0 0   0   0
B:C:D   0           1 0 0 0 0   0   0
A:B:C:D 1           0 0 0 0 0   0   0
```

Each row expresses a term that cannot be fitted as a combination of the terms that can; for example, the row `A:D` says that the column of $AD$ equals the column of $BC$.

Ambiguities in aliased effects are resolved by

- the fundamental principles (hierarchy, sparsity, heredity) and subject-matter knowledge, as above;
- a follow-up experiment: adding orthogonal runs, choosing the added runs by an optimal design criterion (B. Jones and C. J. Nachtsheim, "Efficient designs with minimal aliasing", *Technometrics* 53 (2011), 62–71), or a fold-over design (Section 11.5.3).

The simplest follow-up for a half fraction is to run the other half. The $8$ runs used so far satisfy $I=ABCD$; the remaining $8$ runs of the $2^4$ design satisfy

$$
I=-ABCD,\qquad\text{equivalently}\qquad D=-ABC,
$$
so in them $A=-BCD$, $B=-ACD$, $\dots$, $AB=-CD$, $\dots$. The two halves $I=\pm ABCD$ belong to the same family of fractions.

**Definition 11.3.5 (Principal and Alternate Fraction)** The half fraction with $I=+ABCD$ (all defining words with a plus sign) is the **principal fraction**; the half fraction with $I=-ABCD$ is the **alternate** or **complementary fraction**.

Suppose that after the principal fraction the alternate fraction is also run. Its estimates $\tilde L$ have the alias structure with minus signs:

| Estimate | $\tilde L_I$ | $\tilde L_A$ | $\tilde L_B$ | $\tilde L_C$ | $\tilde L_D$ | $\tilde L_{AB}$ | $\tilde L_{AC}$ | $\tilde L_{AD}$ |
|---|---|---|---|---|---|---|---|---|
| Value | 138.75 | 24.25 | 4.75 | 5.75 | 12.75 | 1.25 | $-17.75$ | 14.25 |
| Estimates | $I-ABCD$ | $A-BCD$ | $B-ACD$ | $C-ABD$ | $D-ABC$ | $AB-CD$ | $AC-BD$ | $AD-BC$ |

Together the two fractions form the full $2^4$ design, and the estimates from the two experiments combine into the estimates from the full experiment: from $L_A\to A+BCD$ and $\tilde L_A\to A-BCD$,

$$
\hat A=\tfrac12(L_A+\tilde L_A)=21.625,\qquad \widehat{BCD}=\tfrac12(L_A-\tilde L_A)=-2.625 .
$$
All de-aliased effects:

| $\tfrac12(L+\tilde L)$ | $A$ 21.625 | $B$ 3.125 | $C$ 9.875 | $D$ 14.625 | $AB$ 0.125 | $AC$ $-18.125$ | $AD$ 16.625 |
|---|---|---|---|---|---|---|---|
| $\tfrac12(L-\tilde L)$ | $BCD$ $-2.625$ | $ACD$ $-1.625$ | $ABD$ 4.125 | $ABC$ 1.875 | $CD$ $-1.125$ | $BD$ $-0.375$ | $BC$ 2.375 |

and $\tfrac12(L_I-\tilde L_I)=1.375$ for $ABCD$. These are exactly the effects of the $2^4$ analysis in [3.8.10](/3.8.10), and they confirm the conclusions drawn from the half fraction: the aliases $BCD$, $ABD$, $ABC$, $BD$, $BC$ are small.

The combined experiment is not a completely randomized design: its two halves were run at different times, and any shift between the two periods (new batch of material, recalibration, different operators) adds to the contrast that separates them, which is $ABCD$. The combined design is therefore a $2^4$ design in two blocks with $ABCD$ confounded with the blocks ([3.8.10](/3.8.10)), and it should be analyzed as such: $ABCD$ cannot be estimated separately from the period effect, which is harmless as long as the four-factor interaction is negligible.

### 11.3.5. The General $2^{k-1}$ Design

- $k$ factors $A,B,\dots,K$, of which only half of all combinations, $2^{k-1}$, can be afforded.
- Basic design: a $2^{k-1}$ full factorial in the first $k-1$ factors $A,B,\dots,J$.
- The $k$-th factor is set by the generator $K=AB\cdots J$, giving the defining relation $I=AB\cdots JK$. This design has resolution $k$, the maximum possible.
- The $2^k$ factorial effects are partitioned into $2^{k-1}$ groups of two aliased effects. Only one effect from each group (the representative) is included in the ANOVA or regression model.
- Use the fundamental principles, domain knowledge and follow-up experiments to de-alias.

## 11.4. The $2^{k-2}$ Design

### 11.4.1. Defining Contrast Subgroup and Wordlength Pattern

**Example 11.4.1** A quality improvement team studies an injection molding process to reduce excessive shrinkage. Six factors are investigated: $A$ mold temperature, $B$ screw speed, $C$ holding time, $D$ cycle time, $E$ gate size and $F$ holding pressure, each at two levels, with the objective of learning about the main effects and interactions. The team decides on a $16$-run design. The full factorial has $2^6=64$ runs, so this is a quarter fraction, a $2^{6-2}$ design.

Take the $2^4$ design in $A,B,C,D$ as the basic design and generate $E$ and $F$ by two generators, $E=ABC$ and $F=BCD$; call this design $d_1$. The two defining relations are $I=ABCE$ and $I=BCDF$. Their product is also a defining relation, because the product of two columns of ones is a column of ones:

$$
I=ABCE\cdot BCDF=AB^2C^2DEF=ADEF .
$$
So the complete defining relation is

$$
I=ABCE=BCDF=ADEF .
$$

**Definition 11.4.1 (Complete Defining Relation, Defining Contrast Subgroup)** For a $2^{k-p}$ design with $p$ independent generators, the $p$ defining words and all their products form, together with $I$, a group under the multiplication of words ($X^2=I$), called the **defining contrast subgroup**; it has $2^p$ elements, $2^p-1$ of them defining words. The statement that $I$ equals each of the $2^p-1$ words is the **complete defining relation**.

Here "independent" means that no generator word is a product of the others. For $d_1$ the defining contrast subgroup is $\{I, ABCE, BCDF, ADEF\}$. Multiplying each effect by the three words gives the alias structure in groups of four:

| | | |
|---|---|---|
| $A=BCE=DEF=ABCDF$ | $AB=CE=ACDF=BDEF$ | $ABD=CDE=ACF=BEF$ |
| $B=ACE=CDF=ABDEF$ | $AC=BE=ABDF=CDEF$ | $ACD=BDE=ABF=CEF$ |
| $C=ABE=BDF=ACDEF$ | $AD={E}F=BCDE=ABCF$ | |
| $D=BCF=AEF=ABCDE$ | $AE=BC=DF=ABCDEF$ | |
| $E=ABC=ADF=BCDEF$ | $AF=DE=BCEF=ABCD$ | |
| $F=BCD=ADE=ABCEF$ | $BD=CF=ACDE=ABEF$ | |
| | $BF=CD=ACEF=ABDE$ | |

The $64$ effects (with $I$) fall into $16$ groups of $4$. Every defining word has length $4$, so $d_1$ is a $2^{6-2}_{\mathrm{IV}}$ design: all six main effects are clear, but none is strongly clear, and no two-factor interaction is clear.

The $16$ runs and the observed shrinkage are

| Run | $A$ | $B$ | $C$ | $D$ | $E=ABC$ | $F=BCD$ | Shrinkage |
|---|---|---|---|---|---|---|---|
| 1 | $-$ | $-$ | $-$ | $-$ | $-$ | $-$ | 6 |
| 2 | $+$ | $-$ | $-$ | $-$ | $+$ | $-$ | 10 |
| 3 | $-$ | $+$ | $-$ | $-$ | $+$ | $+$ | 32 |
| 4 | $+$ | $+$ | $-$ | $-$ | $-$ | $+$ | 60 |
| 5 | $-$ | $-$ | $+$ | $-$ | $+$ | $+$ | 4 |
| 6 | $+$ | $-$ | $+$ | $-$ | $-$ | $+$ | 15 |
| 7 | $-$ | $+$ | $+$ | $-$ | $-$ | $-$ | 26 |
| 8 | $+$ | $+$ | $+$ | $-$ | $+$ | $-$ | 60 |
| 9 | $-$ | $-$ | $-$ | $+$ | $-$ | $+$ | 8 |
| 10 | $+$ | $-$ | $-$ | $+$ | $+$ | $+$ | 12 |
| 11 | $-$ | $+$ | $-$ | $+$ | $+$ | $-$ | 34 |
| 12 | $+$ | $+$ | $-$ | $+$ | $-$ | $-$ | 60 |
| 13 | $-$ | $-$ | $+$ | $+$ | $+$ | $-$ | 16 |
| 14 | $+$ | $-$ | $+$ | $+$ | $-$ | $-$ | 5 |
| 15 | $-$ | $+$ | $+$ | $+$ | $-$ | $+$ | 37 |
| 16 | $+$ | $+$ | $+$ | $+$ | $+$ | $+$ | 52 |

Fitting the saturated model `lm(shrinkage ~ A*B*C*D*E*F, mold1)` estimates one representative per alias group (R reports `NA` for the others, and `alias()` lists them). Twice the coefficients give the $15$ effect estimates:

| Effect | $A$ | $B$ | $C$ | $D$ | $E$ | $F$ | $AB$ | $AC$ |
|---|---|---|---|---|---|---|---|---|
| Estimate | 13.875 | 35.625 | $-0.875$ | 1.375 | 0.375 | 0.375 | 11.875 | $-1.625$ |

| Effect | $AD$ | $AE=BC$ | $AF$ | $BD$ | $BF=CD$ | $ABD$ | $ACD$ |
|---|---|---|---|---|---|---|---|
| Estimate | $-5.375$ | $-1.875$ | 0.625 | $-0.125$ | $-0.125$ | 0.125 | $-4.875$ |

On the normal probability plot (right panel of the figure in Section 11.3.3) the effects $B$, $A$ and $AB$ are clearly large, and $AD$ and $ACD$ lie somewhat off the line: they are suspicious. A general linear test of the model with $A$, $B$, $AB$ against the model that adds $AD$ and $ACD$ uses the $10$ residual degrees of freedom of the larger model:

```r
m1 <- lm(shrinkage ~ A + B + I(A*B) + I(A*D) + I(A*C*D), mold1)
m2 <- lm(shrinkage ~ A + B + I(A*B), mold1)
anova(m2, m1)
```

```text
Model 1: shrinkage ~ A + B + I(A * B)
Model 2: shrinkage ~ A + B + I(A * B) + I(A * D) + I(A * C * D)
  Res.Df     RSS Df Sum of Sq      F    Pr(>F)
1     12 248.750
2     10  38.125  2    210.62 27.623 8.457e-05 ***
```

The joint test says that at least one of the two suspicious effects is real, not which. The next step is to examine each of them separately, adjusted for the other: dropping $AD$ from `m1` gives $F_{1,10}=30.3$ ($p=0.0003$) and dropping $ACD$ gives $F_{1,10}=24.9$ ($p=0.0005$), so both contrasts are needed. What they mean is a question of aliasing: the $AD$ contrast estimates $AD+{E}F+BCDE+ABCF$ and the $ACD$ contrast estimates $ACD+BDE+ABF+CEF$. The hierarchy principle favors $AD$ or ${E}F$ for the first, but the second consists of three-factor interactions only, and neither $D$, $E$ nor $F$ has a noticeable main effect. With $16$ runs these alternatives cannot be separated; a follow-up experiment (Section 11.5.3) is needed before the interpretation is settled. The large effects $A$, $B$ and $AB$, on the other hand, are clear and well supported: high screw speed increases shrinkage, much more so at high mold temperature.

The aliasing of a $2^{k-p}$ design is summarized by counting its words by length.

**Definition 11.4.2 (Wordlength Pattern)** Let $A_i$ be the number of defining words of length $i$ in the defining contrast subgroup of a $2^{k-p}$ design. The vector $W=(A_3,A_4,\dots,A_k)$ is the **wordlength pattern** of the design. The resolution is the smallest $i$ with $A_i>0$.

For $d_1$, $W=(0,3,0,0)$. Words of length $1$ or $2$ are excluded ($A_1=A_2=0$): a word of length $1$ would make a factor constant, and a word $I=AB$ would alias two main effects, so that their effects could not be separated at all; such designs are of no use. The notation varies between books. Some list the length of each word instead, so that $d_1$ has $W=(4,4,4)$; others include $A_0=1$ (the word $I$) and $A_1$, $A_2$, so that $d_1$ has $W=(1,0,0,0,3,0,0)$. They carry the same information.

### 11.4.2. Projection

A fractional factorial in $k$ factors restricted to a subset of the factors is again a design, the projection of the fraction onto these factors.

**Proposition 11.4.1 (Projection Property)** Let $d$ be a $2^{k-p}$ design of resolution $R$ with $N=2^{k-p}$ runs. Then:

1. the projection of $d$ onto any $R-1$ factors is a full factorial in these factors, replicated $N/2^{R-1}$ times;
2. more generally, the projection onto a set $S$ of factors is a full factorial in $S$ (replicated $N/2^{\lvert S\rvert}$ times) if and only if no defining word consists only of factors in $S$; if $S$ itself is a defining word of length $\lvert S\rvert=R$, the projection is a replicated half fraction of the $2^{\lvert S\rvert}$ design.

**Proof** Let $x_{uj}\in\{-1,1\}$ be the level of factor $j$ in run $u$. For a level combination $\boldsymbol{c}=(c_j)_{j\in S}$, the number of runs that project onto $\boldsymbol{c}$ is

$$
n(\boldsymbol{c})=\sum_{u=1}^N\prod_{j\in S}\frac{1+c_jx_{uj}}{2}=\frac{1}{2^{\lvert S\rvert}}\sum_{T\subseteq S}\Bigl(\prod_{j\in T}c_j\Bigr)\sum_{u=1}^N\prod_{j\in T}x_{uj}.
$$
The inner sum is $N$ for $T=\varnothing$. For $T\ne\varnothing$, the product column of the factors in $T$ is, by construction of the fraction, either $\pm$ the column $I$ (if $T$ is a defining word) or $\pm$ a column of the basic $2^{k-p}$ full factorial other than $I$, which sums to $0$. If no defining word lies inside $S$, all terms with $T\ne\varnothing$ vanish and $n(\boldsymbol{c})=N/2^{\lvert S\rvert}$ for every $\boldsymbol{c}$, a replicated full factorial. If $\lvert S\rvert\le R-1$, no word (all of length $\ge R$) can lie inside $S$, which is part 1. If $S=W$ is a word with sign $s$ and no shorter word lies inside it, the only nonzero term besides $T=\varnothing$ is $T=S$, giving $n(\boldsymbol{c})=\frac{N}{2^{\lvert S\rvert}}\bigl(1+s\prod_jc_j\bigr)$, which is $2N/2^{\lvert S\rvert}$ on the half fraction $\prod_jc_j=s$ and $0$ elsewhere. Conversely, if some word $W\subseteq S$, the term $T=W$ is nonzero and the counts are not all equal. $\square$

For $d_1$ ($I=ABCE=BCDF=ADEF$, resolution IV), any three factors give a replicated $2^3$. Among four-factor subsets, $ABCD$ is not a word, so the projection onto $A,B,C,D$ is the full $2^4$ (it is the basic design); $ABCE$ is a word, so the projection onto $A,B,C,E$ consists of two replicates of the half fraction $2^{4-1}$ with $I=ABCE$.

A second example: the $2^{6-2}$ design $d_2$ with basic design $A,B,C,D$ and generators $E=AB$, $F=BCD$ has the complete defining relation $I=ABE=BCDF=ACDEF$. Its projection onto $A,B,E$ is four replicates of the $2^{3-1}$ design with $I=ABE$.

![The 2^(3-1) resolution III design with I = ABC, four corners of the cube, and its projections onto the pairs of factors, each a full 2^2 design](./plots/projection.py)

For the analysis, Proposition 11.4.1 says that a resolution $R$ design can be used as a full factorial in any $R-1$ factors, under the assumption that the other factors are inert (not active). This suggests a two-step strategy:

1. analyze the main effects;
2. if only $R-1$ (or fewer) of them are significant, project the design onto these factors and estimate all their interactions as in a full factorial.

For example, if in a $2^{3-1}_{\mathrm{III}}$ design only two factors are active, the four runs form a full $2^2$ in them (figure above), and their interaction is estimable.

### 11.4.3. Maximum Resolution and Minimum Aberration

Consider a third $2^{6-2}$ design $d_3$ with basic design $A,B,C,D$ and generators $E=ABCD$, $F=ABC$. The defining relations $I=ABCDE$ and $I=ABCF$ give the product $I=DEF$, so the complete defining relation is $I=ABCDE=ABCF=DEF$ and $W(d_3)=(1,1,1,0)$; ignoring interactions of order three or higher, $D={E}F$, $E=DF$, $F=DE$. Of the three designs, $d_1$ with $W=(0,3,0,0)$ has resolution IV and is the best; $d_2$ ($I=ABE=BCDF=ACDEF$) and $d_3$ both have $W=(1,1,1,0)$ and resolution III.

Resolution alone does not always decide. Two $2^{7-2}$ designs, both with basic design $A,B,C,D,E$:

- $d_1$: $F=ABC$, $G=ABDE$; complete defining relation $I=ABCF=ABDEG=CDEFG$; $W=(0,1,2,0,0)$; resolution IV.
- $d_2$: $F=ABC$, $G=ADE$; complete defining relation $I=ABCF=ADEG=BCDEFG$; $W=(0,2,0,1,0)$; resolution IV.

Both have the maximum resolution IV, but $d_1$ has one word of length $4$ and $d_2$ has two. Each word of length $4$ aliases three pairs of two-factor interactions, so $d_1$ has $3$ aliased pairs of two-factor interactions and $d_2$ has $6$. By the hierarchy principle, $d_1$ should be preferred. This leads to the refinement of maximum resolution.

**Definition 11.4.3 (Minimum Aberration)** Let $d_1$ and $d_2$ be two $2^{k-p}$ designs and let $r$ be the smallest integer such that $A_r(d_1)\ne A_r(d_2)$. If $A_r(d_1)<A_r(d_2)$, then $d_1$ has **less aberration** than $d_2$. If no other $2^{k-p}$ design has less aberration than $d_1$, then $d_1$ has **minimum aberration**.

For the two $2^{7-2}$ designs, $r=4$ and $A_4(d_1)=1<A_4(d_2)=2$, so $d_1$ has less aberration than $d_2$. A minimum aberration design always has the maximum resolution (the first nonzero $A_i$ is as late as possible). Minimizing the aberration in a design of resolution $R$ ensures that the design has

- the minimum number of main effects aliased with interactions of order $R-1$,
- the minimum number of two-factor interactions aliased with interactions of order $R-2$,

and so forth. For given $k$ and $p$ a minimum aberration design always exists, since there are finitely many designs. Small minimum aberration designs are used a lot in practice and are tabulated in most design books. With the factors numbered $1,2,\dots$ (the basic factors $1,2,3,4$; $t_0,t_1,\dots$ for factors $10,11,\dots$), the $16$-run designs are:

| $k$ | Design | Generators | Clear effects |
|---|---|---|---|
| 5 | $2^{5-1}_{\mathrm{V}}$ | $5=1234$ | all five main effects, all ten two-factor interactions |
| 6 | $2^{6-2}_{\mathrm{IV}}$ | $5=123$, $6=124$ | all six main effects |
| 6 | $2^{6-2}_{\mathrm{III}}$ | $5=12$, $6=134$ | $3,4,6,23,24,26,35,45,56$ |
| 7 | $2^{7-3}_{\mathrm{IV}}$ | $5=123$, $6=124$, $7=134$ | all seven main effects |
| 8 | $2^{8-4}_{\mathrm{IV}}$ | $5=123$, $6=124$, $7=134$, $8=234$ | all eight main effects |
| 9 | $2^{9-5}_{\mathrm{III}}$ | as for $k=8$, and $9=1234$ | none |
| 10–15 | $2^{k-(k-4)}_{\mathrm{III}}$ | as for $k=9$, and successively $t_0=34$, $t_1=24$, $t_2=14$, $t_3=23$, $t_4=13$, $t_5=12$ | none |

The second design for $k=6$ is not of minimum aberration; it is listed because, although its resolution is only III, it has clear two-factor interactions, which the minimum aberration design does not. Minimum aberration is a good default, but the best design depends on which effects matter. Similar tables exist for $32$-run designs ($k-p=5$, $6\le k\le 11$) and larger.

## 11.5. The General $2^{k-p}$ Design

### 11.5.1. Construction and Analysis

- $k$ factors, $2^k$ level combinations, of which a $2^{-p}$ fraction is run.
- Select $k-p$ factors to form a full factorial design (the basic design).
- Alias each of the remaining $p$ factors with a high-order interaction of the basic factors (the $p$ generators). The $p$ defining relations induce $2^p-p-1$ further ones (their products), $2^p-1$ words in all, forming with $I$ the defining contrast subgroup $G$.
- The complete defining relation is $I=W_1=W_2=\cdots=W_{2^p-1}$; the wordlength pattern counts its words by length.
- Alias structure: the $2^k$ factorial effects are partitioned into $2^{k-p}$ groups (the cosets of $G$), each containing $2^p$ effects, which are mutually aliased.
- Choose the design by maximum resolution and minimum aberration, adjusted to the effects that matter.
- In the analysis, include only one effect from each alias group in the full model; choose the important effects for the final model by a normal probability plot and the fundamental principles, and pool the unimportant ones into the error.

The fraction itself must also be chosen. A $2^{k-p}$ design with given generators comes in $2^p$ versions, one for each choice of signs. For example, the $2^{6-3}$ design with generators $D=\pm AB$, $E=\pm AC$, $F=\pm BC$ has $8$ versions, all with the same alias structure up to signs. In general, use randomization to choose one of them. If specific level combinations are undesirable or even disastrous (for example high pressure, high temperature and high concentration together), choose a version that does not contain them.

### 11.5.2. Blocking a Fractional Factorial

A fraction can be run in blocks in the same way as a full factorial ([3.8.10](/3.8.10)). To run a $2^{k-p}$ design in $2^q$ blocks, choose $q$ independent effects as block generators. The block variable is then aliased with each block generator, with all their products, and with all the aliases of these effects in the fraction. The block generators are chosen so that none of these aliases is a main effect or an effect of interest.

For example, the $2^{6-2}_{\mathrm{IV}}$ design $d_1$ of Example 11.4.1 can be run in two blocks of $8$ with the block generator $ABD$: the block effect is aliased with $ABD=CDE=ACF=BEF$, an alias group consisting only of three-factor interactions, so all main effects remain clear and the alias groups of two-factor interactions are unchanged. Of the $15$ degrees of freedom, $1$ now belongs to blocks. Minimum aberration blocking schemes for small fractions are tabulated alongside the designs.

### 11.5.3. De-aliasing by Fold-Over

The easiest way to "de-alias" is to ignore all interactions and fit a main effects model. A saturated $2^{7-4}_{\mathrm{III}}$ design, for instance, studies $7$ factors in $8$ runs; with all interactions assumed absent, each main effect is estimated from its own column. When this assumption is doubtful, runs must be added.

Number the factors $1,\dots,7$ and let

$$
d_1:\ 4=12,\quad 5=13,\quad 6=23,\quad 7=123,
$$
a $2^{7-4}_{\mathrm{III}}$ design with defining words $124$, $135$, $236$, $1237$ (and their products). Each main effect is aliased with three two-factor interactions, so no main effect is clear. In R:

```r
library(FrF2)
des <- FrF2(nruns = 8, nfactors = 7,
            generators = c("AB", "AC", "BC", "ABC"),
            randomize = FALSE)
summary(des)
```

```text
$generators
[1] D=AB  E=AC  F=BC  G=ABC

Alias structure:
$main
[1] A=BD=CE=FG B=AD=CF=EG C=AE=BF=DG D=AB=CG=EF
[5] E=AC=BG=DF F=AG=BC=DE G=AF=BE=CD

The design itself:
   A  B  C  D  E  F  G
1 -1 -1 -1  1  1  1 -1
2  1 -1 -1 -1 -1  1  1
3 -1  1 -1 -1  1 -1  1
4  1  1 -1  1 -1 -1 -1
5 -1 -1  1  1 -1 -1  1
6  1 -1  1 -1  1 -1 -1
7 -1  1  1 -1 -1  1 -1
8  1  1  1  1  1  1  1
```

**Definition 11.5.1 (Fold-Over)** A **fold-over** of a two-level design is the design obtained by reversing the signs of some of its columns. In a **full fold-over** (reflection) the signs of all columns are reversed; in a **single-factor fold-over** (semi-fold-over) the signs of one column are reversed. The original and the folded runs are combined into one design of twice the size.

Consider first the full fold-over. Reversing the signs of all seven columns of $d_1$ gives the $8$ runs

$$
d_2:\ 4=-12,\quad 5=-13,\quad 6=-23,\quad 7=123,
$$
since a word of odd length changes sign when all its letters do, and a word of even length does not. To find the defining relation of the combined design $d_1+d_2$, keep the words that have the same sign in both fractions:

1. Write the defining relations of both fractions as $I=\pm W$: $d_1$ has $I=124=135=236=1237$, $d_2$ has $I=-124=-135=-236=1237$.
2. Relations with the same sign in both fractions are kept; those with opposite signs are not ($1237$ is kept, $124$, $135$, $236$ are not).
3. Products of words cancel repeated factors ($i^2=I$) and multiply the signs; keep the products whose signs agree in both fractions: $124\cdot135=2345$, $124\cdot236=1346$, $135\cdot236=1256$ (sign $+$ in both), but not $124\cdot135\cdot236=456$ (sign $-$ in $d_2$).
4. Find a minimal set of generators of the words kept: here $I=1237=2345=1346$, that is, basic design $1,2,3,4$ and generators $5=234$, $6=134$, $7=123$.

The defining contrast subgroup of the combined design is

$$
I=1237=2345=1346=1457=2467=1256=3567,
$$
all words of length $4$. So $d_1+d_2$ is a $2^{7-3}_{\mathrm{IV}}$ design and all main effects are clear. In general:

**Proposition 11.5.1** The full fold-over of a $2^{k-p}$ design changes the sign of every defining word of odd length and keeps every word of even length. The combined design has as its defining contrast subgroup the words of even length of the original design; in particular, the full fold-over of a resolution III design gives a design of resolution at least IV.

**Proof** Reversing all $k$ columns multiplies the product column of a word $W$ by $(-1)^{\lvert W\rvert}$. A level combination belongs to the combined design if it satisfies all relations of one of the two fractions; the relations that hold for every run of the combined design are exactly those with the same sign in both, that is, the words of even length. These form a subgroup of index $2$ (if there is an odd word) with $2^{p-1}$ elements, consistent with a design of $2^{k-p+1}$ runs. It contains no word of length $3$, so the resolution is at least $4$. $\square$

Now consider a single-factor fold-over. Suppose one factor, say $5$, is believed to be very important, and we want to de-alias $5$ and all two-factor interactions involving $5$. Reverse only the sign of column $5$:

$$
d_3:\ 4=12,\quad 5=-13,\quad 6=23,\quad 7=123 .
$$
The combined design $d_1+d_3$ keeps the words without the factor $5$; it is a $2^{7-3}_{\mathrm{III}}$ design with generators

$$
d':\ 4=12,\quad 6=23,\quad 7=123,
$$
and defining contrast subgroup $I=124=236=1237=1346=347=167=2467$. Factor $5$ appears in no word, so the main effect $5$ is strongly clear and every two-factor interaction $5j$ is aliased only with interactions of order three or more: all are clear. The cost is that doubling the run size de-aliases only a specific set of effects; the other main effects remain aliased with two-factor interactions. The choice between $d_2$ and $d_3$ depends on the priority given to the effects.

In R the fold-over is generated by `fold.design`, which appends the mirrored runs with a `fold` column:

```r
fold.design(des, columns = "full")   # full fold-over (reflection)
fold.design(des, columns = 5)        # single-factor fold-over of the fifth factor (E)
```

```text
    A  B  C     fold  D  E  F  G
1  -1 -1 -1 original  1  1  1 -1
...
8   1  1  1 original  1  1  1  1
9   1  1  1   mirror -1 -1 -1  1
10 -1  1  1   mirror  1  1 -1 -1
...
16 -1 -1 -1   mirror -1 -1 -1 -1
```

The resolution of the original design matters. For a resolution IV design whose words all have even length, such as $d_1$ of Example 11.4.1, the full fold-over does not help at all: by Proposition 11.5.1 every word keeps its sign, so the mirrored runs are the same fraction, and the combined design merely replicates the original runs. The single-factor fold-over still works: it removes from the defining relation the words that contain the folded factor and so de-aliases the two-factor interactions involving it. More generally, follow-up runs can be chosen as any orthogonal design that separates the aliases of interest.

After an initial fractional factorial experiment, the follow-up may take several forms, often combined:

1. perform one or more confirmation runs to verify the conclusions (Section 11.3.3);
2. add runs to resolve aliasing (alternate fraction, fold-over, optimal augmentation);
3. change the scale of one or more factors;
4. replicate some runs to improve the precision of estimation or to verify that runs were made correctly;
5. drop factors that turned out to be inert, or add new ones;
6. add runs to allow modeling of additional terms, such as quadratic effects needed because of curvature ([3.8.12](/3.8.12), [3.8.13](/3.8.13));
7. move to a new experimental region that is more likely to contain desirable response values.

## Summary

- Good two-level designs are balanced and orthogonal (Definition 11.1.1); strength $t$ means uniform level combinations in any $t$ columns (Definition 11.1.2): strength $2$ makes main effects orthogonal, strength $3$ also makes them orthogonal to two-factor interactions, and $2^k$ has strength $k$.
- A fraction is justified by effect sparsity, hierarchy and projection; its price is aliasing, its strength sequential experimentation.

| Concept | $2^{4-1}$, $D=ABC$ | $2^{6-2}$, $E=ABC$, $F=BCD$ |
|---|---|---|
| Generators (Definition 11.3.1) | $D=ABC$ | $E=ABC$, $F=BCD$ |
| Complete defining relation (Definition 11.4.1) | $I=ABCD$ | $I=ABCE=BCDF=ADEF$ |
| Alias groups (Definition 11.3.2) | $8$ groups of $2$ | $16$ groups of $4$ |
| Wordlength pattern (Definition 11.4.2) | $(0,1)$ | $(0,3,0,0)$ |
| Resolution (Definition 11.3.4) | IV | IV |
| Clear effects (Definition 11.3.3) | main effects | main effects |

- In a resolution $R$ design no $i$-factor effect is aliased with an effect of fewer than $R-i$ factors (Proposition 11.3.1). Resolution III: main effects aliased with two-factor interactions; IV: main effects clear, two-factor interactions aliased with each other; V: two-factor interactions clear.
- Choose designs by maximum resolution, then minimum aberration (Definition 11.4.3), keeping in mind which effects must be clear.
- A resolution $R$ design projects onto any $R-1$ factors as a replicated full factorial (Proposition 11.4.1).
- Analysis: one representative per alias group; the saturated model has no error df, so select effects by a normal plot and the principles, not by a general linear test; confirm the model at a new design point. Halving the runs doubles the variance of each effect estimate.
- De-aliasing: run the alternate fraction ($\frac12(L\pm\tilde L)$ separates each alias pair; the two run periods form blocks confounded with the defining word); full fold-over of a resolution III design gives resolution at least IV (Proposition 11.5.1); a single-factor fold-over clears one factor and all its two-factor interactions. Full fold-over is useless for resolution IV designs with only even words.

## Questions

1. Seven two-level factors are of interest. How many degrees of freedom are needed to estimate the main effects, the two-factor interactions, and the interactions of order three or higher?

   **Answer** $7$ main effects, $\binom72=21$ two-factor interactions, and $2^7-1-7-21=99$ for the rest. A $2^7$ design spends $99$ of its $127$ degrees of freedom on effects that are usually negligible, which is why fractions such as the $16$-run $2^{7-3}_{\mathrm{IV}}$ are used for screening.

2. A central composite design used in a regression example has the following settings of charge rate and temperature (each at $3$ levels): $(0.6,10)$, $(1.0,10)$, $(1.4,10)$, $(0.6,20)$, $(1.0,20)$ three times, $(1.4,20)$, $(0.6,30)$, $(1.0,30)$, $(1.4,30)$. Is it balanced? Is it orthogonal?

   **Answer** It is not balanced: the middle level of each factor appears $5$ times, the outer levels $3$ times each. In the combinatorial sense of Definition 11.1.1 it is not orthogonal either, since the center combination appears three times and the others once. Its coded columns ($-1,0,1$) are, however, orthogonal as vectors: $\sum x_{1u}x_{2u}=1-1-1+1=0$, and both columns sum to zero. So the least squares estimates of the two linear effects are uncorrelated, although the design is unbalanced: orthogonality of columns does not require balance once the levels are not just two.

3. In the $2^{4-1}$ design defined by $I=ABCD$, which effects are clear and which are strongly clear? Answer the same question for the $2^{6-2}$ design with $I=ABCE=BCDF=ADEF$.

   **Answer** For $I=ABCD$: the main effects are aliased only with three-factor interactions ($A=BCD$, $\dots$), so they are clear but not strongly clear; the two-factor interactions are aliased in pairs ($AB=CD$, $AC=BD$, $AD=BC$), so none is clear. For the $2^{6-2}$ design: each main effect is aliased with two three-factor interactions and a five-factor interaction, so all six are clear but not strongly clear; the fifteen two-factor interactions fall into the seven groups $AB=CE$, $AC=BE$, $AD={E}F$, $AE=BC=DF$, $AF=DE$, $BD=CF$, $BF=CD$, so none is clear.

4. Show that the defining word of a $2^{k-1}$ design must have length at least $3$ to be useful, and find the maximum resolution of a $2^{k-1}$ design.

   **Answer** A word of length $1$, $I=A$, would make $A$ constant; a word of length $2$, $I=AB$, would make the columns of $A$ and $B$ equal (up to sign), so the two main effects could not be separated. The only defining word of a $2^{k-1}$ design can contain all $k$ factors, $I=AB\cdots K$, which gives resolution $k$; this is the maximum, achieved by the generator $K=AB\cdots J$.

5. After running the principal half fraction of the filtration rate experiment, the alternate fraction is run on a later day and the two are analyzed together as a $2^4$ design. Is the combined experiment a completely randomized design? What risk must be considered?

   **Answer** No. The $16$ runs were not randomized over the whole experiment; they were run in two groups of $8$ at different times, and the groups are exactly the two halves $I=+ABCD$ and $I=-ABCD$. Any systematic difference between the two days (material, equipment, operators, environment) adds to the contrast that separates the halves, which is the $ABCD$ contrast. The combined design is therefore a $2^4$ in two blocks with $ABCD$ confounded with blocks, and it must be analyzed with a block term (losing the estimate of $ABCD$). The other effects are unaffected, since their contrasts are balanced across the two halves. One should also check that the process did not drift within or between the days in a way that interacts with the factors.

6. Find the complete defining relation, the wordlength pattern and the resolution of the $2^{7-3}$ design with generators $E=ABC$, $F=BCD$, $G=ACD$. Which effects are clear?

   **Answer** The generator words are $ABCE$, $BCDF$, $ACDG$. Their products: $ABCE\cdot BCDF=ADEF$, $ABCE\cdot ACDG=BDEG$, $BCDF\cdot ACDG=ABFG$, and $ABCE\cdot BCDF\cdot ACDG=CEFG$. So $I=ABCE=BCDF=ACDG=ADEF=BDEG=ABFG=CEFG$, $W=(0,7,0,0,0)$, resolution IV. All seven main effects are clear (aliased only with three-factor and higher interactions); each two-factor interaction is aliased with two others (for example $AB=CE=FG$), so none is clear. In the numbering of the table in Section 11.4.3 it is $5=123$, $6=234$, $7=134$, which has the same wordlength pattern as the tabulated design $5=123$, $6=124$, $7=134$ and is equivalent to it after relabeling the factors.

7. For the $2^{7-4}_{\mathrm{III}}$ design $d_1$: $4=12$, $5=13$, $6=23$, $7=123$, suppose factor $1$ is the one of greatest interest. Which fold-over de-aliases $1$ and all two-factor interactions with $1$? Give the generators of the combined design.

   **Answer** Fold over factor $1$ alone: reverse the signs of column $1$ in a second set of $8$ runs. The words of $d_1$ containing $1$ are $124$, $135$, $1237$ and products such as $1346$, $1256$, $1457$; they change sign and drop out. The words without $1$ keep their sign: $236$, and the products $124\cdot135=2345$, $124\cdot1237=347$, $135\cdot1237=257$, together with $236\cdot2345=456$, $236\cdot347=2467$, $236\cdot257=3567$. So the combined $16$-run design has $I=236=2345=347=257=456=2467=3567$, generated for example by $6=23$, $5=234$, $7=34$ with basic design $1,2,3,4$. Factor $1$ appears in no word: it is strongly clear and all two-factor interactions $1j$ are clear. The design has resolution III ($236$, $347$, $257$, $456$), so the other main effects are still aliased with two-factor interactions.

8. In the injection molding experiment, the contrasts labeled $AD$ and $ACD$ are significant. Propose a $16$-run follow-up that separates $AD$ from ${E}F$.

   **Answer** $AD$ and ${E}F$ are aliased through the word $ADEF$. A single-factor fold-over on $D$ (reverse the sign of column $D$ in $16$ new runs, i.e. the fraction with $F=-BCD$, keeping $E=ABC$) changes the signs of the words containing $D$, namely $BCDF$ and $ADEF$, while $ABCE$ keeps its sign. The combined $32$-run design has the single defining word $I=ABCE$, a $2^{6-1}_{\mathrm{IV}}$ design in which $AD$ is no longer aliased with ${E}F$, and $ACD$ is separated from $ABF$ and $CEF$ (it remains aliased only with $BDE$). Folding over $E$ or $F$ alone would also separate $AD$ from ${E}F$; the choice should keep aliased the effects that are least plausible. A block term for the two periods should be included in the analysis.
