---
title: Three-Level and Mixed-Level Designs
description: The 3^k factorial design and its coding; linear and quadratic components and interaction contrasts of the 3^2 design; pseudo-factors and the AB and AB^2 interaction components in modulo-3 arithmetic; confounding a 3^2 design in blocks, complete versus partial confounding, split-plot designs as designs that confound a main effect with whole plots, the connection with Latin squares and with polynomial regression; the 3^3 design in blocks; 3^(k-p) fractional factorials and Graeco-Latin squares; factors with more levels; mixed-level designs and orthogonal arrays.
---

Two-level designs ([3.8.9](/3.8.9)–[3.8.11](/3.8.11)) serve as the standard **screening design**: with two levels per factor every effect has one degree of freedom, and aliasing and confounding are described by products of $\pm1$ columns. When the goal shifts from identifying the important factors to understanding the shape of the response function, two levels are not enough: a straight line through two points cannot reveal curvature. This chapter generalizes the factorial machinery to three levels and then to factors with any numbers of levels.

Two things change. First, a main effect now has $2$ degrees of freedom and an interaction of $r$ factors has $2^r$, so effects can no longer be confounded or aliased as single contrasts; they are broken into pieces of $2$ degrees of freedom by arithmetic modulo $3$, the pseudo-factors of Section 12.1.3. Second, the same arithmetic reveals familiar designs in a new light: the Latin and Graeco-Latin squares of [3.8.8](/3.8.8) are one-third and one-ninth fractions of $3^k$ designs, and the split-plot design deliberately confounds a main effect with the whole plots. Section 12.1 introduces the $3^k$ design and the interaction components, Section 12.2 confounds the $3^2$ design in blocks (completely and partially), Section 12.3 does the same for the $3^3$ design, and Section 12.4 builds $3^{k-p}$ fractions. Sections 12.5 and 12.6 treat more levels and mixed levels, ending with orthogonal arrays, which contain all the regular fractions of this and the previous chapter as special cases. Designs that fit quadratic surfaces efficiently, which are usually preferable to $3^k$ designs for that purpose, follow in [3.8.13](/3.8.13).

## 12.1. The $3^k$ Factorial Design

### 12.1.1. From $2^k$ to $3^k$

The $3^k$ design consists of all combinations of $k$ factors, each at three levels. Two-level fractional designs are, at least in engineering, by far the most popular fractional designs; $3^k$ designs are their natural generalization, but they serve a different goal. A $2^k$ design is fine for fitting linear relationships (with interactions). With three levels of each factor we can fit quadratic response functions, so the emphasis moves from screening factors to analyzing them, to understanding what the actual response function looks like. The factors are then usually assumed to be quantitative.

However, if curvature is the main concern, the $3^k$ design is not efficient: it needs $9$, $27$, $81$, $\dots$ runs per replicate, most of them spent on high-order interactions. Response surface designs ([3.8.13](/3.8.13)) are superior alternatives, and a $2^k$ design augmented with center points keeps the size and complexity of the design low while still detecting curvature.

For coding, the low, medium and high levels are denoted either $-1,0,+1$ or $0,1,2$.

- The coding $\{-1,0,+1\}$ is the orthogonal coding for quantitative factors: it centers the linear term and facilitates fitting a regression model.
- The coding $\{0,1,2\}$ generalizes the $\{0,1\}$ coding of $2^k$ designs and is used for constructing designs by arithmetic modulo $3$.

A run is then labeled by $k$ digits, its levels $x_1x_2\cdots x_k\in\{0,1,2\}^k$; for example $021$ is the run with $A$ low, $B$ high and $C$ at the middle level.

### 12.1.2. The $3^2$ Design

Two factors, each at three quantitative levels, give $3^2=9$ treatment combinations and $8$ degrees of freedom between them: the main effects of $A$ and $B$ have $2$ degrees of freedom each, and the $AB$ interaction has $2\times2=4$. With $n$ replicates there are $9n-1$ total degrees of freedom and $9(n-1)$ for error. For example, with $n=2$: $17$ total, $9$ for error.

With the **coded variables** $x_1$ for $A$ and $x_2$ for $B$ (coded $-1,0,1$), the second-order regression model is

$$
Y=\beta_0+\beta_1x_1+\beta_2x_2+\beta_{12}x_1x_2+\beta_{11}x_1^2+\beta_{22}x_2^2+\varepsilon .
$$
Each main effect is represented by a linear and a quadratic component, each with a single degree of freedom: for $A$, the **contrasts** $A_{\mathrm{L}}$ (coefficients $-1,0,1$ on the three level means) and $A_{\mathrm{Q}}$ (coefficients $1,-2,1$), which are orthogonal **polynomial regression** components. The interaction consists of four single-degree-of-freedom contrasts, $AB_{\mathrm{L}\times\mathrm{L}}$, $AB_{\mathrm{L}\times\mathrm{Q}}$, $AB_{\mathrm{Q}\times\mathrm{L}}$ and $AB_{\mathrm{Q}\times\mathrm{Q}}$, corresponding to the terms $x_1x_2$, $x_1x_2^2$, $x_1^2x_2$ and $x_1^2x_2^2$. The full model with all eight terms reproduces the nine cell means; the second-order model above keeps only $AB_{\mathrm{L}\times\mathrm{L}}$. So in a $3^k$ design the "higher-order effects" of a polynomial (quadratic terms, products of quadratics) are themselves parts of the factorial effects.

In a $2^k$ design each main effect or interaction is a single contrast with $1$ degree of freedom, and these contrasts are mutually orthogonal. In a $3^2$ design with $\tau(\boldsymbol{x})$ the true mean of the treatment $\boldsymbol{x}=(x_1,x_2)$, $x_i\in\{0,1,2\}$, the main effect $A$ is represented by two comparisons among the three level means $\bar\tau(0,\cdot)$, $\bar\tau(1,\cdot)$, $\bar\tau(2,\cdot)$. What are four contrasts spanning the interaction? An interaction measures how the effect of one factor changes across the levels of the other, a difference of differences. The nine cells form four local $2\times2$ squares, and each gives one interaction contrast:

$$
C_{ij}=\tau(i+1,j+1)-\tau(i,j+1)-\tau(i+1,j)+\tau(i,j),\qquad i,j\in\{0,1\}.
$$

**Proposition 12.1.1** There is no $AB$ interaction if and only if $C_{00}=C_{10}=C_{01}=C_{11}=0$.

**Proof** No interaction means $\tau(i,j)=\mu+\alpha_i+\beta_j$ for some constants, and then every $C_{ij}$ vanishes. Conversely, $C_{0j}=0$ for $j=0,1$ says that the effect of moving $A$ from $0$ to $1$, $\tau(1,j)-\tau(0,j)$, is the same at the three levels of $B$; $C_{1j}=0$ says the same for moving $A$ from $1$ to $2$. So the differences between the rows do not depend on the column, which is the additive form. The four contrasts are linearly independent: in a vanishing combination $\sum c_{ij}C_{ij}=0$, the cell $(2,2)$ occurs only in $C_{11}$, so $c_{11}=0$; then $(2,1)$ occurs only in $C_{10}$ and $(1,2)$ only in $C_{01}$, so $c_{10}=c_{01}=0$, and finally $c_{00}=0$. Hence they span the $4$-dimensional interaction space. $\square$

These contrasts are not orthogonal to each other; the polynomial components above are an orthogonal alternative. A third, and for design purposes the most useful, decomposition follows.

### 12.1.3. Pseudo-Factors and Interaction Components

Constructions by orthogonal confounding in $2^k$ designs require all factors to have the same number of levels, formally two. To index $8$ blocks we used three two-level blocking factors $B_1,B_2,B_3$ ([3.8.10](/3.8.10)), whose $8$ level combinations define the levels $0,\dots,7$ of the blocks:

| $B_1$ | $B_2$ | $B_3$ | Block |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 2 |
| 0 | 1 | 1 | 3 |
| 1 | 0 | 0 | 4 |
| 1 | 0 | 1 | 5 |
| 1 | 1 | 0 | 6 |
| 1 | 1 | 1 | 7 |

**Definition 12.1.1 (Pseudo-Factor, Derived Factor)** Factors such as $B_1,B_2,B_3$, which are used only to define the levels of another factor and have no physical meaning of their own, are **pseudo-factors**; the factor whose levels they define is the **derived factor**. In general, $k$ pseudo-factors with $q$ levels each give rise to a single derived factor with $q^k$ levels.

In a $3^2$ design the idea is used in reverse: the $4$-degree-of-freedom interaction $A\times B$ is split by defining two three-level pseudo-factors from the levels $x_1,x_2\in\{0,1,2\}$ of $A$ and $B$ (F. Yates, 1937):

$$
L_{AB}=x_1+x_2\pmod 3,\qquad L_{AB^2}=x_1+2x_2\pmod 3 .
$$

| $A$ ($x_1$) | $B$ ($x_2$) | $AB$ | $AB^2$ |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 2 | 0 | 2 | 2 |
| 0 | 1 | 1 | 2 |
| 1 | 1 | 2 | 0 |
| 2 | 1 | 0 | 1 |
| 0 | 2 | 2 | 1 |
| 1 | 2 | 0 | 2 |
| 2 | 2 | 1 | 0 |

The pseudo-factors have no physical meaning, but the partition is very useful for constructing designs. The four columns $A$, $B$, $AB$, $AB^2$ form an orthogonal design: each column contains each level three times, and any two columns contain each of the $9$ level pairs exactly once. (For $A$ and $AB$: given $x_1$ and the value $s$ of $x_1+x_2$, $x_2=s-x_1$ is determined; for $AB$ and $AB^2$: $x_1+x_2=s$, $x_1+2x_2=t$ give $x_2=t-s$, $x_1=2s-t$.)

In general, for exponents $a_1,\dots,a_k\in\{0,1,2\}$, the word $A^{a_1}B^{a_2}\cdots$ denotes the partition of the runs by the value of $a_1x_1+a_2x_2+\cdots\pmod 3$. The words $W$ and $W^2$ define the same partition (multiplying the linear form by $2$ only relabels the levels $1\leftrightarrow2$), for example $A$ and $A^2$:

| $A$ | $A^2$ |
|---|---|
| 0 | 0 |
| 1 | 2 |
| 2 | 1 |

The same partition gives the same effect space and the same sum of squares: with $\bar y_0,\bar y_1,\bar y_2$ the means of the three groups, each of $3n$ observations,

$$
\mathrm{SS}_A=3n\bigl[(\bar y_0-\bar y)^2+(\bar y_1-\bar y)^2+(\bar y_2-\bar y)^2\bigr]=\mathrm{SS}_{A^2},\qquad \bar y=\tfrac13(\bar y_0+\bar y_1+\bar y_2).
$$
The convention is to normalize the first nonzero exponent to $1$ (by squaring if necessary): $A^2B\sim(A^2B)^2=A^4B^2=AB^2$, and $A^2B^2\sim(A^2B^2)^2=A^4B^4=AB$, exponents being reduced modulo $3$.

**Definition 12.1.2 (Interaction Component)** In a $3^k$ design, a normalized word $W=A^{a_1}B^{a_2}\cdots$ with $r$ nonzero exponents is an **interaction component** of the $r$-factor interaction (a main effect if $r=1$). Its levels are $L_W=\sum_ia_ix_i\pmod 3$, and its sum of squares, from the totals $T_0,T_1,T_2$ of the runs at the three levels of $L_W$, is

$$
\mathrm{SS}_W=\frac{T_0^2+T_1^2+T_2^2}{N/3}-\frac{T^2}{N},
$$
with $2$ degrees of freedom, where $T$ is the grand total of the $N$ observations.

**Proposition 12.1.2** An $r$-factor interaction in a $3^k$ design has $2^r$ degrees of freedom and exactly $2^{r-1}$ interaction components, each with $2$ degrees of freedom. In a balanced design the effect spaces of different components are mutually orthogonal, so the interaction sum of squares is the sum of the component sums of squares; for two factors, $\mathrm{SS}_{A\times B}=\mathrm{SS}_{AB}+\mathrm{SS}_{AB^2}$.

**Proof** There are $2^r$ choices of the nonzero exponents $a_i\in\{1,2\}$ of the $r$ factors, and normalization pairs each word with its square, so $2^{r-1}$ components; $2^{r-1}\times2=2^r=(3-1)^r$ is the number of degrees of freedom of the interaction. For two different components $W$, $V$ the coefficient vectors $\boldsymbol{a}$, $\boldsymbol{b}$ are not proportional modulo $3$, so the linear map $\boldsymbol{x}\mapsto(\boldsymbol{a}\cdot\boldsymbol{x},\boldsymbol{b}\cdot\boldsymbol{x})$ from $\mathbb{F}_3^k$ to $\mathbb{F}_3^2$ (over the **finite field** $\mathbb{F}_3$, [1.3.3](/1.3.3)) has rank $2$ and every value pair is taken $3^{k-2}$ times. So the two partitions cross in a balanced way, and the centered group-mean vectors of one are orthogonal to those of the other, exactly as rows and treatments in a Latin square ([3.8.8](/3.8.8)). A component of an interaction of the factors in a set $S$ depends only on the cell means of the factors in $S$ and is orthogonal to the main effects and lower-order interactions in $S$ (their components are among the other words), so the components of the interaction span its effect space. $\square$

The partition into components has no connection with the polynomial partition into $AB_{\mathrm{L}\times\mathrm{L}}$, $AB_{\mathrm{L}\times\mathrm{Q}}$, $AB_{\mathrm{Q}\times\mathrm{L}}$, $AB_{\mathrm{Q}\times\mathrm{Q}}$: both split the same $4$-dimensional space, in different ways, and the components $AB$ and $AB^2$ have no separate physical meaning.

Words multiply symbolically by adding exponents modulo $3$. Treat $U=AB$ and $V=AB^2$ as two three-level factors and consider their $4$-degree-of-freedom interaction $U\times V$, whose components are $UV$ and $UV^2$:

$$
UV=AB\cdot AB^2=A^2B^3=A^2\sim A,\qquad UV^2=AB\,(AB^2)^2=A^3B^5=B^2\sim B .
$$
In the pseudo-factor system $U,V$ the original main effects appear as the interaction components, and in a balanced design $\mathrm{SS}_{U\times V}=\mathrm{SS}_A+\mathrm{SS}_B$.

| Symbol | Meaning | df |
|---|---|---|
| $U\times V$ | the complete interaction | 4 |
| $UV$ | first interaction component ($\sim A$) | 2 |
| $UV^2$ | second interaction component ($\sim B$) | 2 |

## 12.2. Confounding the $3^2$ Design

### 12.2.1. Blocks Defined by an Interaction Component

The idea of the previous chapters carries over: purposely confound effects of little interest, to run the design in blocks or as a fraction without disturbing our ability to estimate the effects of most interest. With three levels it is more complicated, because a $p$-factor interaction has $2^p$ degrees of freedom. A set of three blocks has $2$ degrees of freedom, so it can be confounded with one interaction component; to confound a main effect ($2$ df) with a two-factor interaction ($4$ df) we split the interaction into two orthogonal components of $2$ df each and confound with one of them (two choices); a three-factor interaction splits into four components. Each component is represented by a three-level pseudo-factor, and Latin squares help to see the structure.

Suppose the $3^2$ treatments are run in three blocks of three, defined by the levels of $L_{AB}$, so that the $AB$ component is **confounded with blocks** as in [3.8.10](/3.8.10):

| $L_{AB}=0$ | $L_{AB}=1$ | $L_{AB}=2$ |
|---|---|---|
| $(0,0)$ | $(1,0)$ | $(2,0)$ |
| $(2,1)$ | $(0,1)$ | $(1,1)$ |
| $(1,2)$ | $(2,2)$ | $(0,2)$ |

(entries $(x_1,x_2)$). Each block contains each level of $A$ once and each level of $B$ once, so the main effects are orthogonal to blocks, and so is the $AB^2$ component; only $AB$ is lost.

Assume that the experiment is replicated four times, each replicate in three blocks with $AB$ confounded with blocks by $L_{AB}$. The analysis of variance splits the $35$ degrees of freedom as follows.

| Source | df |
|---|---|
| Replicates | $4-1=3$ |
| Blocks within replicates: $AB$ | $3-1=2$ |
| Blocks within replicates: replicates $\times AB$ | $3\times2=6$ |
| Between blocks (total) | $3\times4-1=11$ |
| $A$ | $2$ |
| $B$ | $2$ |
| $A\times B$ (only the $AB^2$ component) | $2$ |
| Error (treatments within blocks $\times$ replicates) | $6\times(4-1)=18$ |
| Within blocks (total) | $12\times(3-1)=24$ |
| Total | $3^2\times4-1=35$ |

The $AB$ component is estimable only from comparisons between blocks, where it is mixed with block differences; since the same component is confounded in every replicate, its within-block information is zero. The alternative design uses $L_{AB^2}$ as the generator, with the blocks

| $L_{AB^2}=0$ | $L_{AB^2}=1$ | $L_{AB^2}=2$ |
|---|---|---|
| $(0,0)$ | $(1,0)$ | $(2,0)$ |
| $(1,1)$ | $(2,1)$ | $(0,1)$ |
| $(2,2)$ | $(0,2)$ | $(1,2)$ |

and then $AB^2$ is lost instead of $AB$.

### 12.2.2. Partial Confounding

Combine the two designs: run two replicates with $AB$ confounded (replicates $1$, $2$) and two with $AB^2$ confounded (replicates $3$, $4$).

**Definition 12.2.1 (Complete and Partial Confounding)** In a replicated design run in blocks, an effect is **completely confounded** if it is confounded with blocks in every replicate, and **partially confounded** if it is confounded with blocks in some replicates and not in others. A partially confounded effect is estimated from the replicates in which it is not confounded.

| Source | df |
|---|---|
| Replicates | $4-1=3$ |
| Blocks: $AB$ (replicates $1,2$) | $3-1=2$ |
| Blocks: $AB^2$ (replicates $3,4$) | $3-1=2$ |
| Replicates $\times AB$ (replicates $1,2$) | $(2-1)\times2=2$ |
| Replicates $\times AB^2$ (replicates $3,4$) | $(2-1)\times2=2$ |
| Between blocks (total) | $11$ |
| $A$ | $2$ |
| $B$ | $2$ |
| $A\times B$: $AB$ (from replicates $3,4$) | $2$ |
| $A\times B$: $AB^2$ (from replicates $1,2$) | $2$ |
| Error | $2\times3+2\times3+2\times1+2\times1=16$ |
| Total | $3^2\times4-1=35$ |

The error degrees of freedom count the interactions with replicates of the within-block effects: $A$ and $B$ with all four replicates ($2\times3$ each), $AB$ with replicates $3$, $4$ and $AB^2$ with replicates $1$, $2$ ($2\times1$ each). In the analysis:

- the main effects $A$ and $B$ are estimated from all four replicates;
- the component $AB$ is estimated from replicates $3$ and $4$, and $AB^2$ from replicates $1$ and $2$, with within-block sums of squares $\mathrm{SS}^{\mathrm{within}}_{AB}$ and $\mathrm{SS}^{\mathrm{within}}_{AB^2}$;
- the complete interaction is tested by

  $$
  \mathrm{SS}^{\mathrm{within}}_{A\times B}=\mathrm{SS}^{\mathrm{within}}_{AB}+\mathrm{SS}^{\mathrm{within}}_{AB^2},\qquad F_{A\times B}=\frac{\mathrm{SS}^{\mathrm{within}}_{A\times B}/4}{\mathrm{MS}_{\mathrm{E}}}\sim F_{4,16}\ \text{under}\ H_0 .
  $$

Partial confounding trades estimation precision for the estimability of all treatment effects. The relative within-block information (the fraction of the replicates in which a component is unconfounded) is:

| Design | $AB$ | $AB^2$ | Complete interaction |
|---|---|---|---|
| $AB$ completely confounded | 0% | 100% | not estimable as a whole |
| $AB$, $AB^2$ partially confounded | 50% | 50% | estimable |
| no confounding (no blocks) | 100% | 100% | estimable |

### 12.2.3. Confounding a Main Effect: Split-Plot Designs

Confounding a main effect with blocks seems absurd, but there is a design that does exactly that, for good reasons. Consider an agricultural experiment with two factors: $A$, the irrigation method, and $B$, the crop variety. Irrigation can only be applied to large areas, so the hard-to-change factor $A$ is assigned to whole plots: $A$ remains constant within each whole plot, which is then divided into smaller plots for the varieties. $A$ can be estimated only through comparisons between whole plots; within a whole plot there is no information on $A$. Nevertheless $A$ can be estimated and tested, through the randomization and replication of the whole plots.

**Definition 12.2.2 (Split-Plot Design)** A **split-plot design** has two kinds of experimental units: **whole plots**, to which the levels of the whole-plot factor are randomly assigned, and **subplots**, obtained by splitting each whole plot, to which the levels of the subplot factor are randomly assigned within each whole plot. The whole-plot factor is confounded with the whole plots.

For a replicated $3^2$ split-plot design, with $A$ the whole-plot factor and $B$ the subplot factor, the randomization proceeds within each replicate in two stages: randomize the three levels of $A$ among three whole plots, then randomize the three levels of $B$ among the three subplots of each whole plot. Four replicates yield $4\times3=12$ whole plots and $4\times3\times3=36$ subplots. In the language of Section 12.2.1, each replicate is a set of three blocks (whole plots) in which the main effect $A$ is completely confounded with blocks.

The two stages of randomization give two error strata. The model is

$$
Y_{rij}=\mu+\rho_r+\alpha_i+\beta_j+(\alpha\beta)_{ij}+w_{ri}+\varepsilon_{rij},\qquad w_{ri}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_{\mathrm{W}}^2),\quad \varepsilon_{rij}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_{\mathrm{S}}^2),
$$
$r=1,\dots,4$, $i,j=1,2,3$, with independent whole-plot errors $w_{ri}$ and subplot errors $\varepsilon_{rij}$, and fixed replicate and treatment effects.

| Source | Sum of squares | df | $F$ | Null distribution |
|---|---|---|---|---|
| Replicates | $9\sum_r(\bar y_{r\cdot\cdot}-\bar y_{\cdot\cdot\cdot})^2$ | 3 | $\mathrm{MS}_{\mathrm{Rep}}/\mathrm{MS}_{\mathrm{E_W}}$ | $F_{3,6}$ |
| $A$ | $12\sum_i(\bar y_{\cdot i\cdot}-\bar y_{\cdot\cdot\cdot})^2$ | 2 | $\mathrm{MS}_A/\mathrm{MS}_{\mathrm{E_W}}$ | $F_{2,6}$ |
| Whole-plot error | $\mathrm{SS}_{\mathrm{Between}}-\mathrm{SS}_{\mathrm{Rep}}-\mathrm{SS}_A$ | 6 | | |
| Between whole plots | $\mathrm{SS}_{\mathrm{Between}}=3\sum_{r,i}(\bar y_{ri\cdot}-\bar y_{\cdot\cdot\cdot})^2$ | 11 | | |
| $B$ | $12\sum_j(\bar y_{\cdot\cdot j}-\bar y_{\cdot\cdot\cdot})^2$ | 2 | $\mathrm{MS}_B/\mathrm{MS}_{\mathrm{E_S}}$ | $F_{2,18}$ |
| $A\times B$ | $4\sum_{i,j}(\bar y_{\cdot ij}-\bar y_{\cdot i\cdot}-\bar y_{\cdot\cdot j}+\bar y_{\cdot\cdot\cdot})^2$ | 4 | $\mathrm{MS}_{A\times B}/\mathrm{MS}_{\mathrm{E_S}}$ | $F_{4,18}$ |
| Subplot error | $\mathrm{SS}_{\mathrm{Within}}-\mathrm{SS}_B-\mathrm{SS}_{A\times B}$ | 18 | | |
| Within whole plots | $\mathrm{SS}_{\mathrm{Within}}=\sum_{r,i,j}(y_{rij}-\bar y_{ri\cdot})^2$ | 24 | | |
| Total | $\sum_{r,i,j}(y_{rij}-\bar y_{\cdot\cdot\cdot})^2$ | 35 | | |

The expected mean squares of the two errors are

$$
\mathbb{E}[\mathrm{MS}_{\mathrm{E_W}}]=3\sigma_{\mathrm{W}}^2+\sigma_{\mathrm{S}}^2,\qquad \mathbb{E}[\mathrm{MS}_{\mathrm{E_S}}]=\sigma_{\mathrm{S}}^2 .
$$
Why the different denominators? The whole-plot factor $A$ is compared between whole plots, and a whole-plot mean $\bar y_{ri\cdot}$ carries the whole-plot error $w_{ri}$ in addition to the average of three subplot errors; its variability is measured by the whole-plot error (replicates $\times A$, $3\times2=6$ df). The subplot factor $B$ and the interaction $A\times B$ are estimated from within-whole-plot contrasts, in which $w_{ri}$ cancels, so they are tested against the subplot error (replicates $\times B$ and replicates $\times A\times B$, $6+12=18$ df). Typically $\sigma_{\mathrm{W}}^2>0$, so the main effect of the whole-plot factor is estimated less precisely, and with fewer error df, than the subplot effects; the design is chosen when $A$ is hard or expensive to change, and the effects of most interest should be assigned to the subplots. Analyzing a split-plot experiment as if it were completely randomized uses the wrong error for $A$ and typically overstates its significance. The model is a mixed model with **variance components** $\sigma_{\mathrm{W}}^2$ and $\sigma_{\mathrm{S}}^2$, which can also be fitted by REML as in [3.8.7](/3.8.7).

### 12.2.4. Connection with Latin Squares

**Example 12.2.1** In the tool life experiment, the life $y$ of a cutting tool (coded) is measured at three levels of the total angle ($A$: $15^\circ$, $20^\circ$, $25^\circ$) and three levels of the cutting speed ($B$: $125$, $150$, $175$ in/min), with two replicates:

| Angle \ Speed | 125 | 150 | 175 |
|---|---|---|---|
| $15^\circ$ | $-2,\ -1$ | $-3,\ 0$ | $2,\ 3$ |
| $20^\circ$ | $0,\ 2$ | $1,\ 3$ | $4,\ 6$ |
| $25^\circ$ | $-1,\ 0$ | $5,\ 6$ | $0,\ -1$ |

The two-way ANOVA gives $\mathrm{SS}_A=24.33$, $\mathrm{SS}_B=25.33$, $\mathrm{SS}_{A\times B}=61.33$ and $\mathrm{SS}_{\mathrm{E}}=13.00$ on $9$ df. With levels $x_1,x_2\in\{0,1,2\}$, the cell totals arranged by $L_{AB}=x_1+x_2\pmod 3$ form a $3\times3$ Latin square, with the letters $Q,R,S$ for $L_{AB}=0,1,2$:

| $A$ \ $B$ | 0 | 1 | 2 |
|---|---|---|---|
| 0 | $Q$: $-3$ | $R$: $-3$ | $S$: $5$ |
| 1 | $R$: $2$ | $S$: $4$ | $Q$: $10$ |
| 2 | $S$: $-1$ | $Q$: $11$ | $R$: $-1$ |

The totals of the letters are $T_Q=18$, $T_R=-2$, $T_S=8$, so $\mathrm{SS}_{AB}=(18^2+2^2+8^2)/6-24^2/18=33.33$. The orthogonal Latin square defined by $L_{AB^2}=x_1+2x_2$ has letter totals $0,18,6$ and $\mathrm{SS}_{AB^2}=(0+18^2+6^2)/6-32=28.00$. Indeed $33.33+28.00=61.33=\mathrm{SS}_{A\times B}$ (Proposition 12.1.2), and both components are significant against $\mathrm{MS}_{\mathrm{E}}=1.444$ ($F=11.54$ and $9.69$ on $2$ and $9$ df, $p=0.003$ and $0.006$).

So the $AB$ and $AB^2$ components are the "letter" factors of two orthogonal Latin squares on the $3\times3$ grid of $A$ and $B$ (figure below). Conversely, a $3\times3$ Latin square design with rows $A$, columns $B$ and letters $C$ is not only equivalent to a $3^2$ design with a blocking factor confounded with $AB$; it is a fractional factorial: its $9$ runs are the treatment combinations of a $3^3$ design in $A$, $B$, $C$ with $x_3=L_{AB}$, a $3^{3-1}$ fraction. Each Latin square of order $3$ corresponds to a one-third fraction of a $3^3$ factorial design (Section 12.4).

![Left and middle, the levels of the AB and AB^2 components on the 3 x 3 grid of the levels of A and B: two orthogonal Latin squares. Right, the nine runs with x1 + x2 + x3 = 0 (mod 3) among the 27 points of the 3^3 design, a one-third fraction](./plots/components.py)

### 12.2.5. Connection with Regression

When a quantitative factor enters a regression model as an ordinary numeric variable (a linear term only), degrees of freedom are lost to the error and $\mathrm{SS}_{\mathrm{E}}$ inflates. With all polynomial terms, the interaction $A\times B$ is subdivided into the four single-degree-of-freedom components $AB_{\mathrm{L}\times\mathrm{L}}$, $AB_{\mathrm{L}\times\mathrm{Q}}$, $AB_{\mathrm{Q}\times\mathrm{L}}$, $AB_{\mathrm{Q}\times\mathrm{Q}}$ by fitting the terms $\beta_{12}x_1x_2$, $\beta_{122}x_1x_2^2$, $\beta_{112}x_1^2x_2$ and $\beta_{1122}x_1^2x_2^2$:

$$
Y=\beta_0+\beta_1x_1+\beta_2x_2+\beta_{11}x_1^2+\beta_{22}x_2^2+\beta_{12}x_1x_2+\beta_{122}x_1x_2^2+\beta_{112}x_1^2x_2+\beta_{1122}x_1^2x_2^2+\varepsilon .
$$
This partitions the sums of squares into $1$-df pieces associated with a polynomial. For the tool life data:

```r
anova(lm(life ~ angle + speed + I(angle^2) + I(speed^2) + I(angle*speed) +
           I(angle^2*speed) + I(angle*speed^2) + I(angle^2*speed^2), tool))
anova(lm(life ~ factor(angle) * factor(speed), tool))
```

```text
                     Df Sum Sq Mean Sq F value    Pr(>F)
angle                 1  8.333   8.333  5.7692 0.0397723 *
speed                 1 21.333  21.333 14.7692 0.0039479 **
I(angle^2)            1 16.000  16.000 11.0769 0.0088243 **
I(speed^2)            1  4.000   4.000  2.7692 0.1304507
I(angle * speed)      1  8.000   8.000  5.5385 0.0430650 *
I(angle^2 * speed)    1  2.667   2.667  1.8462 0.2073056
I(angle * speed^2)    1 42.667  42.667 29.5385 0.0004137 ***
I(angle^2 * speed^2)  1  8.000   8.000  5.5385 0.0430650 *
Residuals             9 13.000   1.444

              Df Sum Sq Mean Sq F value   Pr(>F)
angle          2 24.333 12.1667  8.4231 0.008676 **
speed          2 25.333 12.6667  8.7692 0.007703 **
angle:speed    4 61.333 15.3333 10.6154 0.001844 **
Residuals      9 13.000  1.4444
```

The four interaction pieces add up to $\mathrm{SS}_{A\times B}=8+2.667+42.667+8=61.33$, as do the linear and quadratic pieces of each main effect ($8.333+16=24.33$, $21.333+4=25.33$). The polynomial partition is the right one for interpreting the shape of the response surface (here the $x_1x_2^2$ term dominates), but it does not lead to interpretable confounding patterns: the polynomial contrasts are not partitions of the runs into groups, so they cannot be confounded with blocks. For constructing designs, the components $AB$, $AB^2$ are used.

## 12.3. The $3^3$ Design in Blocks

A $3^3$ design has $27$ treatments and $26$ degrees of freedom: $2$ for each main effect, $4$ for each two-factor interaction, and $8$ for $A\times B\times C$, which has the four components $ABC$, $AB^2C$, $ABC^2$, $AB^2C^2$. To run it in three blocks of nine, confound one component of the three-factor interaction, say $ABC$, with blocks: the blocks are the levels of $L_{ABC}=x_1+x_2+x_3\pmod 3$.

| $L_{ABC}=0$ | $L_{ABC}=1$ | $L_{ABC}=2$ |
|---|---|---|
| $000$, $210$, $120$ | $100$, $010$, $220$ | $200$, $110$, $020$ |
| $201$, $111$, $021$ | $001$, $211$, $121$ | $101$, $011$, $221$ |
| $102$, $012$, $222$ | $202$, $112$, $022$ | $002$, $212$, $122$ |

(entries $x_1x_2x_3$). With one replicate there are $26$ df in total. Suppose this design is replicate $1$, finished in three days, and replicates $2$, $3$, $4$ are added in the same way, giving $3\times4=12$ blocks in $12$ days and $3^3\times4-1=107$ degrees of freedom:

| Source | df |
|---|---|
| Replicates | $4-1=3$ |
| Blocks: $ABC$ | $2$ |
| Replicates $\times ABC$ | $6$ |
| Between blocks (total) | $11$ |
| $A$, $B$, $C$ | $2$ each |
| $A\times B$, $A\times C$, $B\times C$ | $4$ each |
| $A\times B\times C$ (unconfounded $AB^2C$, $ABC^2$, $AB^2C^2$) | $6$ ($2$ each) |
| Error | $24\times(4-1)=72$ |
| Total | $108-1=107$ |

The component $L_{ABC}$ is completely confounded with blocks; all other effects are unconfounded and estimated as in the unblocked design. The error is the interaction of the $24$ within-block treatment degrees of freedom with the replicates.

A better idea is partial confounding: follow the first replicate with a second one that confounds $AB^2C$, confound $ABC^2$ in replicate three, and finally $AB^2C^2$ in replicate four. Then all four components of the three-way interaction can be estimated, each from the three replicates in which it is unconfounded, and the complete three-factor interaction can be tested, with $3/4$ of the within-block information for each component.

## 12.4. $3^{k-p}$ Fractional Factorial Designs

### 12.4.1. The $3^{3-1}$ Design

A $3^{3-1}$ design is a one-third fraction of a $3^3$ design, with $N=9$ runs. Using the $L_{ABC}$ pseudo-factor, we run just one block of the design of Section 12.3, say the principal fraction $L_{ABC}=0$. The defining relation is $I=ABC$, and since a word and its square define the same partition, each effect $X$ is aliased with $XW$ and $XW^2$:

$$
\begin{aligned}
A&=A\cdot ABC=A^2BC\sim AB^2C^2, & A&=A\,(ABC)^2=A^3B^2C^2=B^2C^2\sim BC,\\
B&=B\cdot ABC=AB^2C, & B&=B\,(ABC)^2=A^2B^3C^2=A^2C^2\sim AC,\\
C&=C\cdot ABC=ABC^2, & C&=C\,(ABC)^2=A^2B^2C^3=A^2B^2\sim AB .
\end{aligned}
$$
So $A=AB^2C^2=BC$, $B=AB^2C=AC$ and $C=ABC^2=AB$: each main effect is aliased with a component of a two-factor interaction and a component of the three-factor interaction. With $9$ observations only the main effects can be included in the model:

| Source | df |
|---|---|
| $A$ | 2 |
| $B$ | 2 |
| $C$ | 2 |
| Error | 2 |
| Total | 8 |

The error is the remaining component $AB^2$ ($=AC^2=BC^2$), so the analysis assumes that interactions are absent. Resolution is defined as for two-level designs (Definition 11.3.4), as the length of the shortest defining word; this design, with the word $ABC$, has resolution III. The nine runs, arranged in the grid of $A$ and $B$ with $C$ as the letter, form a Latin square ($x_3=-x_1-x_2=2x_1+2x_2$), as in Section 12.2.4.

Another component gives another Latin square. Take $L_{AB^2C}=x_1+2x_2+x_3\pmod 3$: compute the column $L_{AB^2C}$ from the levels of $A$, $B$, $C$ and keep the treatments with $L_{AB^2C}=0$. The fraction has the defining relation $I=AB^2C$ and is again of resolution III, and again a Latin square. Since $ABC$ and $AB^2C$ are orthogonal components, the two Latin squares are orthogonal.

### 12.4.2. The $3^{4-2}$ Design and Graeco-Latin Squares

With four factors $A$, $B$, $C$, $D$ in $9$ runs we must pick two generators, and the choice is made by trial and error. Begin with $I=ABC=BCD$. The **generalized interactions** of the generators are then also defining words:

$$
ABC\cdot BCD=AB^2C^2D,\qquad ABC\,(BCD)^2=AB^3C^3D^2=AD^2 .
$$
The word $AD^2$ has length $2$: the design has resolution II, and the main effects $A$ and $D$ are aliased ($A\cdot(AD^2)^2=A^3D^4=D$). This is unacceptable. Try instead the generators $I=ABC=BC^2D$. The additional defining words are

$$
ABC\cdot BC^2D=AB^2D,\qquad ABC\,(BC^2D)^2=AB^3C^5D^2=AC^2D^2,
$$
so the complete defining relation $I=ABC=BC^2D=AB^2D=AC^2D^2$ has four words of length $3$: a resolution III design.

To generate it, write out the basic $3^2$ design in $A$ and $B$, then use the generators to compute $C$ and $D$. The principal fraction $L_{ABC}=0$ requires $x_3=2x_1+2x_2\pmod 3$, and $L_{BC^2D}=0$ requires $x_4=2x_2+x_3\pmod 3$:

| $x_1$ | $x_2$ | $x_3$ | $x_4$ |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 2 | 1 |
| 0 | 2 | 1 | 2 |
| 1 | 0 | 2 | 2 |
| 1 | 1 | 1 | 0 |
| 1 | 2 | 0 | 1 |
| 2 | 0 | 1 | 1 |
| 2 | 1 | 0 | 2 |
| 2 | 2 | 2 | 0 |

The column $C$ generated by $x_3=2x_1+2x_2$ preserves $L_{ABC}=x_1+x_2+x_3=3x_1+3x_2\equiv0$, and the column $D$ preserves $L_{BC^2D}=x_2+2x_3+x_4=3x_2+3x_3\equiv0$. In the grid of $A$ (rows) and $B$ (columns), $C$ and $D$ are two superimposed Latin squares, written as Latin and Greek letters with $0,1,2\mapsto$ $a,b,c$ and $\alpha,\beta,\gamma$:

| $A$ \ $B$ | 0 | 1 | 2 |
|---|---|---|---|
| 0 | $a\alpha$ | $c\beta$ | $b\gamma$ |
| 1 | $c\gamma$ | $b\alpha$ | $a\beta$ |
| 2 | $b\beta$ | $a\gamma$ | $c\alpha$ |

Every Latin–Greek pair occurs once: this is a **Graeco-Latin square**. Conversely, the $3\times3$ **Graeco-Latin square design** of [3.8.8](/3.8.8), with four factors in $9$ runs, is simply a $3^{4-2}$ fractional factorial of resolution III. This explains why it leaves no degrees of freedom for error (the four main effects use all $8$) and why it is valid only in the absence of interactions: every main effect is aliased with components of two-factor interactions.

## 12.5. Factors with More Levels

Two-level designs are for screening factors; three levels are the beginning of response surface designs. Moving from a two-level design with center points to a full three-level design is expensive: $3^k$ designs require a whole lot more observations and grow very fast, so more efficient designs are needed.

- A factor with four levels can be represented by two two-level pseudo-factors, since $4=2^2$: the four levels are the four combinations of a $2^2$, and its $3$ degrees of freedom are the two main effects and the interaction of the pseudo-factors. Nothing new is needed; designs for four-level factors are built from $2^k$ designs.
- For factors with five levels, think quantitatively and fit a polynomial regression function. This leads to a new class of designs, the response surface designs of [3.8.13](/3.8.13). For two factors, a $2^2$ design with center points, augmented by four axial ("star") points, studies each factor at five levels with only $9$ points instead of the $25$ of a $5^2$ factorial: the central composite design.

## 12.6. Mixed-Level Designs and Orthogonal Arrays

### 12.6.1. Mixed Factorials

What about designs with factors at $2$, $3$, $4$ or $5$ levels together? The analysis of variance does not distinguish between such factors: main effects have $a-1$ degrees of freedom and interactions the products. What is new is the construction of efficient designs. For example, a $2^3\times3^2$ factorial is a mixed-level design with $8\times9=72$ runs in a single replicate. Its size can be trimmed by using a fraction of one part, such as a $2^{3-1}$ crossed with the $3^2$ ($36$ runs); as the numbers of runs grow larger, one crosses fractions of both parts, or uses orthogonal arrays.

### 12.6.2. Orthogonal Arrays

**Definition 12.6.1 (Orthogonal Array)** An **orthogonal array** $\mathrm{OA}(N,s_1^{m_1}s_2^{m_2}\cdots s_\gamma^{m_\gamma},t)$ of strength $t$ is an $N\times m$ matrix, $m=m_1+\cdots+m_\gamma$, in which $m_i$ columns have $s_i\ge2$ symbols (levels), such that for any $t$ columns every combination of their levels occurs equally often. The rows are the experimental runs and the columns the factors. If $\gamma=1$ (all factors have the same number of levels) the array is **symmetric**; if $\gamma>1$ it is **asymmetric** or **mixed-level**.

Strength $t\ge2$ is required in design use, and then the array is orthogonal in the sense of Definition 11.1.1: for each pair of columns each combination of levels occurs equally often, so the main effects can be estimated independently. Strength is the concept of Definition 11.1.2. Special cases:

- a $2^k$ or $3^k$ full factorial is an orthogonal array of strength $k$;
- the regular $2^{k-p}$ and $3^{k-p}$ fractions are orthogonal arrays, for example the saturated $2^{7-4}_{\mathrm{III}}$ design of [3.8.11](/3.8.11) is an $\mathrm{OA}(8,2^7,2)$, and the Graeco-Latin square of Section 12.4.2 is an $\mathrm{OA}(9,3^4,2)$.

**Proposition 12.6.1** A regular two-level fractional factorial design of resolution $R$ is an orthogonal array of strength $R-1$, and not of strength $R$.

**Proof** By the projection property (Proposition 11.4.1), the projection onto any $R-1$ factors is a replicated full factorial, which is strength $R-1$. The $R$ factors of a defining word of length $R$ project onto a half fraction, in which half of the level combinations of these $R$ columns do not occur at all, so the strength is not $R$. $\square$

For example, the four-run array $\mathrm{OA}(4,2^3,2)$ of [3.8.11](/3.8.11) (Section 11.1.2), with the levels $1,2$ coded $-,+$, has the columns $A=(-,+,-,+)$, $B=(-,+,+,-)$ and $C=(-,-,+,+)$, so $C=-AB$: its defining relation is $I=-ABC$, a $2^{3-1}_{\mathrm{III}}$ design, in agreement with $R=t+1=3$.

Orthogonal arrays are efficient and flexible, and they exist for many run sizes and combinations of levels for which no regular fraction exists (for example $12$-run arrays for up to $11$ two-level factors, or the $36$-run array below). They are usually obtained by looking them up in tables or software. The R package `DoE.base` selects columns from a library of arrays:

```r
library("DoE.base")
des <- oa.design(nlevels = c(3, 3, 2, 6), columns = "min3")
summary(des)
```

```text
Call:
oa.design(nlevels = c(3, 3, 2, 6), columns = "min3")

Experimental design of type  oa
36  runs

Generating Orthogonal Array:
[1] L36.2.13.3.2.6.1

Selected Columns:
[1] 14 15  1 16

Numbers of generalized words of lengths 3 and 4:
3 4
2 0
```

Two three-level factors, one two-level and one six-level factor are placed in $36$ runs, an asymmetric orthogonal array of strength $2$, using columns of the array $L_{36}(2^{13}3^26^1)$; `columns = "min3"` chooses the columns that minimize the number of generalized words of length $3$. For non-regular and mixed-level arrays the aliasing is no longer all-or-nothing, and the generalized wordlength pattern (counting partial aliasing, possibly with fractional values) replaces the wordlength pattern of Definition 11.4.2. With six factors, `oa.design(nlevels = c(2, 3, 3, 2, 2, 6), columns = "min3")` uses the same $36$-run array, now with $4.11$ generalized words of length $3$ and $4.61$ of length $4$: more factors in the same runs mean more aliasing.

## Summary

| Topic | Key facts |
|---|---|
| Goal | $3^k$ designs fit quadratic effects (analysis of factors, not screening); response surface designs are more efficient for curvature |
| Degrees of freedom | main effect $2$; $r$-factor interaction $2^r$, split into $2^{r-1}$ components of $2$ df (Proposition 12.1.2) |
| Components | $L_W=\sum a_ix_i\pmod3$; $W\sim W^2$; first exponent normalized to $1$; $\mathrm{SS}_{A\times B}=\mathrm{SS}_{AB}+\mathrm{SS}_{AB^2}$ |
| Blocks | three blocks = levels of one component; replicates may confound the same component (complete) or different ones (partial) (Definition 12.2.1) |
| Split plot | the whole-plot factor is confounded with whole plots; two error strata, $\mathbb{E}[\mathrm{MS}_{\mathrm{E_W}}]=3\sigma_{\mathrm{W}}^2+\sigma_{\mathrm{S}}^2$ (Definition 12.2.2) |
| Fractions | $3^{3-1}$, $I=ABC$: resolution III, a Latin square; $3^{4-2}$, $I=ABC=BC^2D$: resolution III, a Graeco-Latin square |
| Mixed levels | orthogonal arrays $\mathrm{OA}(N,s_1^{m_1}\cdots s_\gamma^{m_\gamma},t)$ (Definition 12.6.1); a resolution $R$ two-level fraction has strength $R-1$ (Proposition 12.6.1) |

- The $3^2$ interaction can be partitioned three ways: into the local contrasts $C_{ij}$ (Proposition 12.1.1), into the polynomial components $AB_{\mathrm{L}\times\mathrm{L}},\dots,AB_{\mathrm{Q}\times\mathrm{Q}}$ (for interpretation, Section 12.2.5), and into the components $AB$, $AB^2$ (for construction).
- Partial confounding keeps every effect estimable at the cost of precision: in the replicated $3^2$, each of $AB$, $AB^2$ keeps $50\%$ of its within-block information, and $A\times B$ is tested by $F_{4,16}$.
- Pseudo-factors work in both directions: two-level pseudo-factors define a $2^k$-level derived factor (blocks, four-level factors), and three-level pseudo-factors $AB$, $AB^2$ split an interaction.
- Symbolic multiplication adds exponents modulo $3$; the aliases of $X$ in a $3^{k-1}$ design with defining word $W$ are $XW$ and $XW^2$.
- Latin and Graeco-Latin squares are $3^{3-1}$ and $3^{4-2}$ fractions, which explains their assumption of no interactions.

## Questions

1. Two factors $A$ and $B$ each have three levels, and each level combination is replicated twice. How many degrees of freedom do the main effect of $A$, the interaction $AB$, the total and the error have?

   **Answer** $A$: $3-1=2$; $AB$: $2\times2=4$; total: $3^2\times2-1=17$; error: $3^2(2-1)=9$. The tool life experiment (Example 12.2.1) has exactly this layout.

2. Verify that the design with columns $A$, $B$, $AB$, $AB^2$ of Section 12.1.3 is orthogonal, and explain why $AB^2$ was not defined as $x_1+x_2^2$.

   **Answer** Each column has each level three times, and for any two columns the map from the $9$ runs to the pairs of levels is a bijection, because any two of the linear forms $x_1$, $x_2$, $x_1+x_2$, $x_1+2x_2$ are linearly independent over $\mathbb{F}_3$ (for example $x_1+x_2=s$, $x_1+2x_2=t$ has the unique solution $x_2=t-s$, $x_1=2s-t$). So it is an $\mathrm{OA}(9,3^4,2)$. The exponent in $AB^2$ is a coefficient of a linear form, not a power of the level: $x_2^2\bmod 3$ takes the values $0,1,1$ and does not even separate the levels $1$ and $2$ of $B$. Linearity is what makes the partitions balanced against each other.

3. A $3^2$ experiment is run in four replicates, each in three blocks of three. Give the ANOVA degrees of freedom (a) if $AB$ is confounded with blocks in all replicates, (b) if $AB$ is confounded in replicates $1,2$ and $AB^2$ in replicates $3,4$. Which design would you choose, and why?

   **Answer** (a) Replicates $3$, blocks within replicates $8$ ($AB$ $2$, replicates $\times AB$ $6$), $A$ $2$, $B$ $2$, $AB^2$ $2$, error $18$, total $35$; the $AB$ component cannot be estimated within blocks, so the interaction $A\times B$ cannot be tested as a whole. (b) Replicates $3$, blocks $8$ (split as in Section 12.2.2), $A$ $2$, $B$ $2$, $AB$ $2$, $AB^2$ $2$, error $16$, total $35$. Design (b) is preferable when the interaction matters: it gives a test of the complete interaction ($F_{4,16}$), at the cost of two error df and of estimating each component from only half of the replicates. Design (a) is preferable only if the $AB$ component is known to be negligible and the most precise estimate of $AB^2$ is wanted, which is rare because the components have no physical meaning separately.

4. Give the degrees of freedom of the ANOVA of a $3^2$ split-plot design with four replicates ($A$ on whole plots, $B$ on subplots). What changes if the same data are analyzed as a randomized complete block design with replicates as blocks?

   **Answer** Replicates $3$, $A$ $2$, whole-plot error (replicates $\times A$) $6$; $B$ $2$, $A\times B$ $4$, subplot error $18$; total $35$. As an RCBD the error would have $8\times3=24$ df, pooling the two strata, and $A$ would be tested against this pooled error. Since $\mathbb{E}[\mathrm{MS}_{\mathrm{E_W}}]=3\sigma_{\mathrm{W}}^2+\sigma_{\mathrm{S}}^2\ge\sigma_{\mathrm{S}}^2$, the pooled error underestimates the variability of the whole-plot comparisons, and the test of $A$ is anticonservative; the tests of $B$ and $A\times B$ would be roughly right but with a slightly contaminated error.

5. Show that the $3\times3$ Latin square designs built from $L_{AB}$ and $L_{AB^2}$ are equivalent to $3^{3-1}$ fractional factorials, and give the alias structure of the main effects for the fraction $I=AB^2C$.

   **Answer** In the square built from $L_{AB}$, the letter factor $C$ has the level $x_3=x_1+x_2$, so the runs satisfy $x_1+x_2-x_3\equiv x_1+x_2+2x_3\equiv0$: this is the fraction with defining word $ABC^2$ (equivalently $L_{ABC^2}=0$). For $L_{AB^2}$, $x_3=x_1+2x_2$ gives $x_1+2x_2+2x_3\equiv0$, the word $AB^2C^2$. Either way the $9$ runs form a $3^{3-1}$ design. For $I=AB^2C$: $A\cdot AB^2C=A^2B^2C\sim ABC^2$ and $A(AB^2C)^2=A^3B^4C^2=BC^2$, so $A=ABC^2=BC^2$; $B\cdot AB^2C=AB^3C=AC$ and $B(AB^2C)^2=A^2B^5C^2=A^2B^2C^2\sim ABC$, so $B=AC=ABC$; $C\cdot AB^2C=AB^2C^2$ and $C(AB^2C)^2=A^2B^4C^3=A^2B\sim AB^2$, so $C=AB^2C^2=AB^2$. Resolution III.

6. Why is $I=ABC=BCD$ a poor choice of generators for a $3^{4-2}$ design?

   **Answer** The generalized interaction $ABC(BCD)^2=AB^3C^3D^2=AD^2$ is a word of length $2$, so the design has resolution II and the main effects $A$ and $D$ are completely aliased ($A=D$ up to relabeling of levels). The generators $I=ABC=BC^2D$ give the words $AB^2D$ and $AC^2D^2$, all of length $3$, and resolution III, the best possible for four three-level factors in $9$ runs.

7. What are the defining word and the resolution of the array $\mathrm{OA}(4,2^3,2)$ with rows $(1,1,1)$, $(2,2,1)$, $(1,2,2)$, $(2,1,2)$?

   **Answer** Coding $1\mapsto-$, $2\mapsto+$, the columns are $A=(-,+,-,+)$, $B=(-,+,+,-)$, $C=(-,-,+,+)$, and $AB=(+,+,-,-)=-C$. So $I=-ABC$ and the resolution is III, in agreement with $R=t+1$ (Proposition 12.6.1). It is the alternate fraction of the $2^{3-1}$ design.

8. (Open question) A process has three two-level factors and two three-level factors, and $36$ runs can be afforded. Propose a design and say what can be estimated.

   **Answer** One option is the cross of a $2^{3-1}_{\mathrm{III}}$ fraction ($4$ runs, $C=\pm AB$) with the full $3^2$ ($9$ runs): $36$ runs, all main effects estimable, the $3\times3$ interaction and the interactions between the three-level factors and the two-level factors estimable, but the two-level main effects aliased with two-factor interactions among the two-level factors. Alternatively, a $36$-run orthogonal array of strength $2$ (for example from $L_{36}$ via `oa.design(nlevels = c(2, 2, 2, 3, 3))`) keeps all main effects orthogonal and spreads the aliasing of interactions more evenly (partial aliasing), which may be preferable when no interaction is known to be negligible. Since $36$ runs exceed the $1+3+4=8$ main-effect parameters, the residual degrees of freedom give an error estimate if the interactions are small; replication of a few runs, or center-type checks for the quantitative three-level factors, would strengthen the error estimate.
