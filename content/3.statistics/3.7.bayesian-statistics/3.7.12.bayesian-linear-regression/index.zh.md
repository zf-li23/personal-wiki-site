---
title: 贝叶斯线性回归
description: 从贝叶斯观点看正态线性模型。无信息先验及其与经典回归的精确对应，共轭正态–逆卡方先验，后验模拟与后验预测分布；作为收缩与变量选择先验的岭回归、贝叶斯 Lasso、马蹄先验与尖峰–平板先验；Zellner g 先验、g 的选取、贝叶斯因子、信息悖论及其经验贝叶斯与完全贝叶斯的补救；超出 σ²I 的误差协方差结构。
source_hash: 4985619012df
---

线性回归是应用统计的主力，[3.3](/3.3) 的经典理论用最小二乘、$t$ 分布与 $F$ 分布回答了它的大部分问题。本章把同一个模型 $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$ 当作贝叶斯模型来处理。它直接推广了 [3.7.3](/3.7.3) 中均值与方差都未知的正态模型：那里的"设计矩阵"是一列 $1$，这里有 $k$ 列，[3.7.3](/3.7.3) 的所有结果，从无信息先验到正态–逆卡方共轭族，都以矩阵代替标量原样成立。全章有三条主线。第一，在标准无信息先验下，贝叶斯的答案与经典答案在数值上一致（§12.2），因此可以用经典软件做贝叶斯计算，而对后验的模拟又把它们推广到参数的任意函数和预测（§12.4）。第二，$\boldsymbol{\beta}$ 上的信息先验就是正则化的贝叶斯形式：[3.3.12](/3.3.12) 的**岭回归**与 **Lasso** 分别是正态先验与 Laplace 先验下的后验众数，先验的观点又引出更多的收缩先验与变量选择先验（§12.5–§12.7）。第三，Zellner g 先验给出封闭形式的边际似然，从而提供了用**贝叶斯因子**（[3.7.8](/3.7.8)）比较回归模型的默认办法，同时带来一个微妙的悖论及其补救（§12.8–§12.9）。最后一节放宽误差独立且方差相等的假定（§12.10）。

记号。$X$ 是 $n\times k$ 设计矩阵，若模型含截距，则 $k$ 列中包括全 $1$ 列（[3.3.7](/3.3.7) 把这个数记作 $p$）；向量用粗体，$\hat{\boldsymbol{\beta}}$ 是最小二乘估计；与前面各章一样，$\mathrm{Inv}\text{-}\chi^2(\nu,s^2)$ 是**尺度逆卡方分布**，$\mathrm{Inv}\text{-}\Gamma(\alpha,\beta)$ 是尺度为 $\beta$ 的逆 Gamma 分布，$t_\nu(\boldsymbol{\mu},\Sigma)$ 是 [3.7.3](/3.7.3) 的位置–尺度（多元）$t$ 分布。§12.6–§12.7 的 Gibbs 抽样器用 [3.7.10](/3.7.10) 的方法，其收敛性按 [3.7.11](/3.7.11) 评估。

## 12.1. 正态线性模型

### 12.1.1. 设定

我们想用单位 $i=1,\dots,n$ 的数据了解响应 $y$ 怎样依赖解释变量 $\boldsymbol{x}=(x_1,\dots,x_k)$。假定线性、独立、正态与方差齐性，

$$
y_i\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}(\beta_1x_{i1}+\cdots+\beta_kx_{ik},\ \sigma^2)\quad\text{相互独立};
$$
令 $x_{i1}=1$ 即含截距。写成矩阵形式，记 $\boldsymbol{y}=(y_1,\dots,y_n)^{\mathsf T}$，$\boldsymbol{\beta}=(\beta_1,\dots,\beta_k)^{\mathsf T}$，$X$ 为行是 $\boldsymbol{x}_i^{\mathsf T}$ 的 $n\times k$ **设计矩阵**，则

$$
\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n).
$$

### 12.1.2. 对解释变量取条件

在观测数据中，$\boldsymbol{x}_i$ 本身也是随机的，完整的模型应当是 $(X,\boldsymbol{y})$ 的联合模型。下面的分解说明何时可以不管 $X$ 的模型。

**命题 12.1.1** 设 $X\sim p(X\mid\psi)$，$\boldsymbol{y}\mid X\sim p(\boldsymbol{y}\mid X,\theta)$，其中 $\psi$ 与 $\theta$ 没有公共分量，且先验独立，$p(\psi,\theta)=p(\psi)p(\theta)$。则 $\psi$ 与 $\theta$ 后验独立，且

$$
p(\theta\mid X,\boldsymbol{y})\propto p(\boldsymbol{y}\mid X,\theta)\,p(\theta).
$$

**证明** 由 Bayes 公式，

$$
p(\psi,\theta\mid X,\boldsymbol{y})=\frac{p(X\mid\psi)p(\psi)\,p(\boldsymbol{y}\mid X,\theta)p(\theta)}{p(X)\,p(\boldsymbol{y}\mid X)}=p(\psi\mid X)\,p(\theta\mid X,\boldsymbol{y}),
$$
这是因为分子分解为 $\psi$ 的函数与 $\theta$ 的函数之积，它们分别由 $p(X)=\int p(X\mid\psi)p(\psi)\,\mathrm{d}\psi$ 与 $p(\boldsymbol{y}\mid X)=\int p(\boldsymbol{y}\mid X,\theta)p(\theta)\,\mathrm{d}\theta$ 归一化。$\square$

因此，要了解 $\theta=(\boldsymbol{\beta},\sigma^2)$，只需要 $\boldsymbol{y}$ 在给定 $X$ 下的条件模型。当解释变量有测量误差时这一假定不成立：若

$$
\boldsymbol{y}\mid X\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n),\qquad\boldsymbol{x}_i^{\mathrm{obs}}\mid\boldsymbol{x}_i\sim\mathcal{N}_k(\boldsymbol{x}_i,\Sigma),\qquad X\sim p(X\mid\psi),
$$
则只能观测到 $X^{\mathrm{obs}}$，真正的 $X$ 是连接模型两部分的潜变量，$(\boldsymbol{\beta},\sigma^2)$ 的后验依赖于 $\Sigma$ 与 $X$ 的模型。今后所有模型都以 $X$ 为条件，并在条件集中省略 $X$：$p(\theta\mid\boldsymbol{y})\propto p(\boldsymbol{y}\mid\theta)p(\theta)$。

### 12.1.3. 经典回归的结果

用本章的记号回顾 [3.3.7](/3.3.7) 与 [3.3.8](/3.3.8) 的经典结果。若 $\operatorname{rank}(X)=k<n$，

$$
\hat{\boldsymbol{\beta}}=(X^{\mathsf T}X)^{-1}X^{\mathsf T}\boldsymbol{y},\qquad V_\beta=(X^{\mathsf T}X)^{-1},\qquad s^2=\frac{1}{n-k}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})^{\mathsf T}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}}).
$$
$\hat{\boldsymbol{\beta}}$ 是最小二乘估计，也是**极大似然估计量**，$s^2$ 是 $\sigma^2$ 的无偏估计。设真值为 $\boldsymbol{\beta}_0,\sigma_0^2$，则 $\hat{\boldsymbol{\beta}}\sim\mathcal{N}_k(\boldsymbol{\beta}_0,\sigma_0^2V_\beta)$，且与 $(n-k)s^2/\sigma_0^2\sim\chi^2_{n-k}$ 独立，于是

$$
\frac{1}{s^2}\sim\mathrm{Inv}\text{-}\chi^2(n-k,\sigma_0^{-2}),\qquad\frac{\hat\beta_j-\beta_{0j}}{s\sqrt{(V_\beta)_{jj}}}\sim t_{n-k},
$$
由此得到置信区间 $\hat\beta_j\pm t_{n-k,\alpha/2}\,s\sqrt{(V_\beta)_{jj}}$。通俗地，常把这一枢轴量陈述写成 $\hat{\boldsymbol{\beta}}\sim t_{n-k}(\boldsymbol{\beta}_0,s^2V_\beta)$。

## 12.2. 无信息先验

### 12.2.1. 后验分布

标准的**无信息先验**如 [3.7.3](/3.7.3)，把位置参数 $\boldsymbol{\beta}$ 上的平坦先验与 $\log\sigma$ 上的平坦先验相互独立地组合起来：

$$
p(\boldsymbol{\beta},\sigma^2)\propto\frac{1}{\sigma^2}.
$$
（若对联合参数用 Jeffreys 规则，则得到 $(\sigma^2)^{-(k/2+1)}$，下面的自由度会由 $n-k$ 变成 $n$，与正态模型的情形相同。）称由此得到的分析为*默认贝叶斯回归*。

**定理 12.2.1** 设 $\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$，$p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$，$\hat{\boldsymbol{\beta}}$、$V_\beta$、$s^2$ 如 §12.1.3。后验是正常的当且仅当 $n>k$ 且 $\operatorname{rank}(X)=k$，此时 $p(\boldsymbol{\beta},\sigma^2\mid\boldsymbol{y})=p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\,p(\sigma^2\mid\boldsymbol{y})$，其中

$$
\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta),\qquad\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2),
$$
且系数的边缘后验是**多元 t 分布**

$$
\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{n-k}(\hat{\boldsymbol{\beta}},s^2V_\beta).
$$

**证明** 由于 $X^{\mathsf T}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})=\boldsymbol{0}$，残差平方和分解为

$$
(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})=(n-k)s^2+(\boldsymbol{\beta}-\hat{\boldsymbol{\beta}})^{\mathsf T}X^{\mathsf T}X(\boldsymbol{\beta}-\hat{\boldsymbol{\beta}}).
$$
因此

$$
p(\boldsymbol{\beta},\sigma^2\mid\boldsymbol{y})\propto(\sigma^2)^{-n/2-1}\exp\Big(-\frac{(n-k)s^2}{2\sigma^2}\Big)\exp\Big(-\frac{1}{2\sigma^2}(\boldsymbol{\beta}-\hat{\boldsymbol{\beta}})^{\mathsf T}V_\beta^{-1}(\boldsymbol{\beta}-\hat{\boldsymbol{\beta}})\Big).
$$
对固定的 $\sigma^2$，最后一个因子是 $\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta)$ 的核：对 $\boldsymbol{\beta}^{\mathsf T}(X^{\mathsf T}X/\sigma^2)\boldsymbol{\beta}-2\boldsymbol{\beta}^{\mathsf T}X^{\mathsf T}\boldsymbol{y}/\sigma^2$ 配方，即得精度 $X^{\mathsf T}X/\sigma^2$ 与均值 $\hat{\boldsymbol{\beta}}$。对 $\boldsymbol{\beta}$ 积分得 $(2\pi\sigma^2)^{k/2}\lvert V_\beta\rvert^{1/2}$，所以

$$
p(\sigma^2\mid\boldsymbol{y})\propto(\sigma^2)^{-(n-k)/2-1}\exp\Big(-\frac{(n-k)s^2}{2\sigma^2}\Big),
$$
这是 $\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ 的核；它可积当且仅当 $n-k>0$，而对 $\boldsymbol{\beta}$ 的积分有限当且仅当 $X^{\mathsf T}X$ 非奇异。最后，$\boldsymbol{\beta}=\hat{\boldsymbol{\beta}}+\sigma\boldsymbol{z}$，其中 $\boldsymbol{z}\sim\mathcal{N}_k(\boldsymbol{0},V_\beta)$，$\sigma^2=(n-k)s^2/u$，$u\sim\chi^2_{n-k}$ 与之独立，这正是 [3.7.3](/3.7.3) 中 $t_{n-k}(\hat{\boldsymbol{\beta}},s^2V_\beta)$ 的表示（定义 3.6.2）。$\square$

这一结构与 [3.7.3](/3.7.3) 的正态模型完全相同：给定数据，$\sigma^2$ 服从自由度为残差自由度的尺度逆 $\chi^2$ 分布，给定 $\sigma^2$，位置参数围绕最小二乘估计服从正态分布。取 $k=1$、$X=\boldsymbol{1}_n$，就回到 $\mu\mid\sigma^2,y\sim\mathcal{N}(\bar y,\sigma^2/n)$ 与 $\sigma^2\mid y\sim\mathrm{Inv}\text{-}\chi^2(n-1,s^2)$。

### 12.2.2. 与经典回归的比较

两种方法得到相同的分布，只是数据与参数的角色互换。

| | 经典回归 | 默认贝叶斯回归 |
|---|---|---|
| 参数 | 固定而未知的 $\boldsymbol{\beta}_0$、$\sigma_0^2$ | 随机的，先验 $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$ |
| 不确定性由什么表达 | $s^2$ 与 $\hat{\boldsymbol{\beta}}$ 的抽样分布 | $\sigma^2$ 与 $\boldsymbol{\beta}$ 的后验分布 |
| 误差方差 | $1/s^2\sim\mathrm{Inv}\text{-}\chi^2(n-k,\sigma_0^{-2})$ | $\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ |
| 系数 | $\hat{\boldsymbol{\beta}}\sim t_{n-k}(\boldsymbol{\beta}_0,s^2V_\beta)$（枢轴量） | $\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{n-k}(\hat{\boldsymbol{\beta}},s^2V_\beta)$ |
| $\beta_j$ 的区间 | $95\%$ 置信区间 $\hat\beta_j\pm t_{n-k,0.025}\,s\sqrt{(V_\beta)_{jj}}$ | 同样的数值，作为 $95\%$ **可信区间** |

由此，经典回归的输出可以读作无信息先验下的贝叶斯后验摘要，计算也可相应简化。差别在于解释；而一旦先验带有信息，或所关心的量是参数的非线性函数，这种差别就体现为数值上的差别：对后者经典理论没有精确的答案，后验却有（§12.4）。

### 12.2.3. 例：奥运会蝶泳

**例 12.2.1** 考虑 1964–2016 年奥运会女子 $100\,\mathrm{m}$ 蝶泳冠军成绩 $y_i$（单位：秒），$n=14$，自变量为 $x_i=\text{年份}-1964$，模型为

$$
y_i\mid\beta_0,\beta_1,\sigma^2\sim\mathcal{N}(\beta_0+\beta_1x_i,\sigma^2),
$$
所以 $\beta_0$ 是 1964 年冠军成绩的期望，$-\beta_1$ 是冠军成绩每年期望的下降量。（本例把截距记作 $\beta_0$，故 $k=2$。）

```r
raceyear <- seq(0, 52, by = 4)                  # year - 1964
racetime <- c(64.70, 65.50, 63.34, 60.13, 60.42, 59.26, 59.00,
              58.62, 59.13, 56.61, 57.72, 56.73, 55.98, 55.48)
summary(m1 <- lm(racetime ~ raceyear))
confint(m1)   # 95% confidence intervals, also 95% credible intervals
```

| | 估计 | 标准误 | $t$ 值 | $95\%$ 区间 |
|---|---|---|---|---|
| $\beta_0$（截距） | $64.055$ | $0.565$ | $113.3$ | $[62.823,\ 65.287]$ |
| $\beta_1$（raceyear） | $-0.1762$ | $0.0185$ | $-9.54$ | $[-0.2165,\ -0.1360]$ |

残差标准误为 $s=1.115$，自由度 $12$，$R^2=0.883$。用贝叶斯的话说：$\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{12}(\hat{\boldsymbol{\beta}},s^2V_\beta)$，所以 $\mathbb{P}(-0.2165<\beta_1<-0.1360\mid\boldsymbol{y})=0.95$；$\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(12,1.115^2)$，由此得 $\sigma$ 的 $95\%$ 后验区间 $[0.800,\ 1.841]$（由 $\sigma^2=12s^2/u$ 及 $u$ 的 $\chi^2_{12}$ 分位数得到）。

## 12.3. 共轭先验

与正态模型一样，与 §12.2 后验结构相同的先验是共轭的：给定 $\sigma^2$ 时 $\boldsymbol{\beta}$ 服从协方差正比于 $\sigma^2$ 的正态分布，$\sigma^2$ 服从尺度逆 $\chi^2$ 分布。

**定理 12.3.1（正态–逆卡方先验）** 设 $\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$，且

$$
\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k(\boldsymbol{m}_0,\sigma^2C_0),\qquad\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_0,s_0^2),
$$
其中 $C_0$ 正定。则

$$
\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k(\boldsymbol{m}_n,\sigma^2C_n),\qquad\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(\nu_n,s_n^2),\qquad\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{\nu_n}(\boldsymbol{m}_n,s_n^2C_n),
$$
其中

$$
\begin{aligned}
C_n&=(C_0^{-1}+X^{\mathsf T}X)^{-1}=C_0-C_0X^{\mathsf T}(XC_0X^{\mathsf T}+I_n)^{-1}XC_0,\\
\boldsymbol{m}_n&=C_n(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}\boldsymbol{y})=\boldsymbol{m}_0+C_0X^{\mathsf T}(XC_0X^{\mathsf T}+I_n)^{-1}(\boldsymbol{y}-X\boldsymbol{m}_0),\\
\nu_n&=\nu_0+n,\\
\nu_ns_n^2&=\nu_0s_0^2+(\boldsymbol{y}-X\boldsymbol{m}_0)^{\mathsf T}(XC_0X^{\mathsf T}+I_n)^{-1}(\boldsymbol{y}-X\boldsymbol{m}_0).
\end{aligned}
$$

**证明** 给定 $\sigma^2$，$p(\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2)p(\boldsymbol{\beta}\mid\sigma^2)$ 的指数是 $-\frac{1}{2\sigma^2}$ 乘以

$$
(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})+(\boldsymbol{\beta}-\boldsymbol{m}_0)^{\mathsf T}C_0^{-1}(\boldsymbol{\beta}-\boldsymbol{m}_0)=(\boldsymbol{\beta}-\boldsymbol{m}_n)^{\mathsf T}C_n^{-1}(\boldsymbol{\beta}-\boldsymbol{m}_n)+R,
$$
其中 $C_n^{-1}=C_0^{-1}+X^{\mathsf T}X$，$\boldsymbol{m}_n=C_n(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}\boldsymbol{y})$，余项 $R$ 与 $\boldsymbol{\beta}$ 无关，这就给出 $\boldsymbol{\beta}$ 的条件后验。$C_n$ 与 $\boldsymbol{m}_n$ 的第二种形式由 Woodbury 公式得到。对 $\sigma^2$，把 $\boldsymbol{\beta}$ 从模型中积分掉：给定 $\sigma^2$，$\boldsymbol{y}=X\boldsymbol{\beta}+\boldsymbol{\varepsilon}$，其中 $X\boldsymbol{\beta}\sim\mathcal{N}_n(X\boldsymbol{m}_0,\sigma^2XC_0X^{\mathsf T})$ 与 $\boldsymbol{\varepsilon}$ 独立，所以 $\boldsymbol{y}\mid\sigma^2\sim\mathcal{N}_n\big(X\boldsymbol{m}_0,\sigma^2(XC_0X^{\mathsf T}+I_n)\big)$，而

$$
p(\sigma^2\mid\boldsymbol{y})\propto(\sigma^2)^{-(\nu_0/2+1)}\mathrm{e}^{-\nu_0s_0^2/(2\sigma^2)}\cdot(\sigma^2)^{-n/2}\exp\Big(-\frac{(\boldsymbol{y}-X\boldsymbol{m}_0)^{\mathsf T}(XC_0X^{\mathsf T}+I_n)^{-1}(\boldsymbol{y}-X\boldsymbol{m}_0)}{2\sigma^2}\Big),
$$
这是 $\mathrm{Inv}\text{-}\chi^2(\nu_n,s_n^2)$ 的核。把正态分布按此分布做混合，如定理 12.2.1 那样得到边缘的 $t$ 分布。$\square$

几点推论：

- 若 $X$ 满秩，则 $X^{\mathsf T}\boldsymbol{y}=X^{\mathsf T}X\hat{\boldsymbol{\beta}}$，$\boldsymbol{m}_n=(C_0^{-1}+X^{\mathsf T}X)^{-1}(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}X\hat{\boldsymbol{\beta}})$：它是先验均值与最小二乘估计的矩阵加权平均，权重为先验精度与数据精度（都以 $\sigma^{-2}$ 为单位），与 [3.7.2](/3.7.2) 的标量情形完全一样。
- 更新公式中不含 $\sigma^2$ 的形式不需要 $X^{\mathsf T}X$ 的逆，因此即使 $X$ 秩亏或 $k>n$ 也能使用：正常先验保证后验正常。
- 证明同时给出**边际似然**：$\boldsymbol{y}\sim t_{\nu_0}\big(X\boldsymbol{m}_0,s_0^2(I_n+XC_0X^{\mathsf T})\big)$。
- §12.2 的默认分析是极限 $C_0^{-1}\to O$、$\nu_0\to-k$、$\nu_0s_0^2\to0$：此时 $C_n=V_\beta$，$\boldsymbol{m}_n=\hat{\boldsymbol{\beta}}$，$\nu_n=n-k$，$\nu_ns_n^2=(n-k)s^2$。
- 如 [3.7.3](/3.7.3)，$\boldsymbol{\beta}$ 的先验方差正比于 $\sigma^2$，当先验信息来自同类的早先数据时这很自然；独立先验 $\boldsymbol{\beta}\sim\mathcal{N}_k(\boldsymbol{\beta}_0,\Sigma_\beta)$ 只是半共轭的，要用 Gibbs 抽样处理（§12.10.2）。

**例 12.3.1（斜率带正态先验的蝶泳数据）** R 函数 `bayesglm`（程序包 arm）用独立的正态、$t$ 或 Cauchy 先验拟合系数的广义线性模型，并报告后验众数与近似标准误。

```r
m2 <- bayesglm(racetime ~ raceyear,
               prior.mean = 0,      # E(beta_1)
               prior.scale = 1,     # SD(beta_1)
               prior.df = Inf)      # normal prior
summary(m2)
confint(m2)
```

读它的输出需要注意两点。第一，`bayesglm` 的正态先验没有乘以 $\sigma^2$，所以它是半共轭先验而不是定理 12.3.1 的共轭先验；对标准误约为 $0.019$ 的斜率而言，$\mathcal{N}(0,1)$ 先验极弱（arm 默认还按 $x$ 与 $y$ 的离散程度重新缩放先验）：估计值与标准误与 `lm` 的结果在三位小数内一致。第二，`confint(m2)` 的确给出比 `confint(m1)` 更窄的区间，但两个系数半宽的比值都是 $1.960/2.179=0.90$，即正态分位数 $z_{0.025}$ 与 $t_{12,0.025}$ 之比：这个拟合的 `confint` 用正态分位数对似然做剖面，忽略了 $\sigma^2$ 的不确定性，而 $\sigma^2$ 未知时的精确后验，边缘分布是 $t_{12}$。所以区间变窄是近似造成的假象，并非先验提供了信息。只有当先验精度 $C_0^{-1}$ 与 $X^{\mathsf T}X$ 相当，即先验携带的信息相当于相当一部分数据时，先验才会明显缩窄区间。

## 12.4. 后验模拟

### 12.4.1. 组合抽样

分解 $p(\boldsymbol{\beta},\sigma^2\mid\boldsymbol{y})=p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\,p(\sigma^2\mid\boldsymbol{y})$ 提示我们使用组合法（[3.7.5](/3.7.5)）。

**算法 12.4.1（线性回归的后验模拟）** 对 $j=1,\dots,S$：

1. 抽取 $\sigma^{2(j)}\sim p(\sigma^2\mid\boldsymbol{y})$；
2. 抽取 $\boldsymbol{\beta}^{(j)}\sim p(\boldsymbol{\beta}\mid\sigma^{2(j)},\boldsymbol{y})$。

在无信息先验下，第 1 步是 $\sigma^{2(j)}=(n-k)s^2/u^{(j)}$，$u^{(j)}\sim\chi^2_{n-k}$；第 2 步是 $\boldsymbol{\beta}^{(j)}=\hat{\boldsymbol{\beta}}+\sigma^{(j)}L\boldsymbol{z}^{(j)}$，其中 $\boldsymbol{z}^{(j)}\sim\mathcal{N}_k(\boldsymbol{0},I_k)$，$LL^{\mathsf T}=V_\beta$（**Cholesky 分解**，也可用 $X$ 的 QR 分解的因子，避免形成 $X^{\mathsf T}X$）。在共轭先验下，把 $(n-k,s^2,\hat{\boldsymbol{\beta}},V_\beta)$ 换成 $(\nu_n,s_n^2,\boldsymbol{m}_n,C_n)$ 即可。

抽样相互独立，因此不需要收敛诊断。在 R 中，程序包 arm 的 `sim()` 对 `lm()` 拟合的模型执行这两步（对 `glm()`、`bayesglm()` 等近似执行）：

```r
library(arm)
set.seed(1000)
bsim <- sim(m1, n.sims = 1000)
apply(coef(bsim), 2, quantile, prob = c(0.025, 0.975))   # parameters
quantile(sigma.hat(bsim), prob = c(0.025, 0.975))        # sigma
mean(coef(bsim)[, 2] < -0.17)                            # P(beta_1 < -0.17 | y)
```

对蝶泳数据，模拟分位数在 Monte Carlo 误差范围内重现了例 12.2.1 的精确区间，最后一行估计 $\mathbb{P}(\beta_1<-0.17\mid\boldsymbol{y})$，其精确值为 $F_{t_{12}}\big((-0.17-\hat\beta_1)/0.0185\big)=0.629$。

### 12.4.2. 参数的函数

对量 $\gamma=f(\boldsymbol{\beta},\sigma^2)$，

$$
p(\gamma\mid\boldsymbol{y})=\iint p(\gamma\mid\boldsymbol{\beta},\sigma^2)\,p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\,p(\sigma^2\mid\boldsymbol{y})\,\mathrm{d}\boldsymbol{\beta}\,\mathrm{d}\sigma^2=\iint\boldsymbol{1}\{\gamma=f(\boldsymbol{\beta},\sigma^2)\}\,p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\,p(\sigma^2\mid\boldsymbol{y})\,\mathrm{d}\boldsymbol{\beta}\,\mathrm{d}\sigma^2,
$$
因为 $\gamma$ 由参数决定。于是在算法 12.4.1 之后加上第三步：

3. 计算 $\gamma^{(j)}=f(\boldsymbol{\beta}^{(j)},\sigma^{2(j)})$；

$\gamma^{(j)}$ 是 $p(\gamma\mid\boldsymbol{y})$ 的抽样，用均值、中位数与分位数概括。这可以处理比值、乘积及其他非线性函数，经典推断对这些要用 delta 方法或自助法。例如，例 12.2.1 中期望冠军成绩降到 $55\,\mathrm{s}$ 的年份是 $\gamma=1964+(55-\beta_0)/\beta_1$；抽取 $10^5$ 个样本，得后验中位数 $2015.4$ 与 $95\%$ 区间 $[2009.6,\ 2024.0]$。

### 12.4.3. 后验预测分布

这一方案的另一个好处是预测抽样不费力气：给定参数，新观测与 $\boldsymbol{y}$ 条件独立，$p(\tilde{\boldsymbol{y}}\mid\boldsymbol{\beta},\sigma^2,\boldsymbol{y})=p(\tilde{\boldsymbol{y}}\mid\boldsymbol{\beta},\sigma^2)$。设新解释变量的取值集中在 $m\times k$ 矩阵 $\tilde X$ 中，再加一步

4. 抽取 $\tilde{\boldsymbol{y}}^{(j)}\sim\mathcal{N}_m(\tilde X\boldsymbol{\beta}^{(j)},\sigma^{2(j)}I_m)$，

就得到**后验预测分布**的抽样。取 $\tilde X=X$ 时，产生用于后验预测检验（[3.7.7](/3.7.7)）的重复数据 $\boldsymbol{y}^{\mathrm{rep}}$。在正态线性模型中，预测分布也有精确的表达式。

**定理 12.4.1** 在无信息先验下，$\tilde{\boldsymbol{y}}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_m\big(\tilde X\hat{\boldsymbol{\beta}},\sigma^2(I_m+\tilde XV_\beta\tilde X^{\mathsf T})\big)$，并且

$$
\tilde{\boldsymbol{y}}\mid\boldsymbol{y}\sim t_{n-k}\big(\tilde X\hat{\boldsymbol{\beta}},\ s^2(I_m+\tilde XV_\beta\tilde X^{\mathsf T})\big),
$$
即 $m$ 维多元 $t$ 分布。

**证明** 给定 $\sigma^2$，$\tilde{\boldsymbol{y}}=\tilde X\boldsymbol{\beta}+\tilde{\boldsymbol{\varepsilon}}$ 是联合正态的 $(\boldsymbol{\beta},\tilde{\boldsymbol{\varepsilon}})$ 的线性函数，所以服从正态分布。由**全期望公式**与**全方差公式**，

$$
\begin{aligned}
\mathbb{E}(\tilde{\boldsymbol{y}}\mid\sigma^2,\boldsymbol{y})&=\mathbb{E}\big[\mathbb{E}(\tilde{\boldsymbol{y}}\mid\boldsymbol{\beta},\sigma^2,\boldsymbol{y})\mid\sigma^2,\boldsymbol{y}\big]=\mathbb{E}(\tilde X\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})=\tilde X\hat{\boldsymbol{\beta}},\\
\operatorname{Cov}(\tilde{\boldsymbol{y}}\mid\sigma^2,\boldsymbol{y})&=\mathbb{E}\big[\sigma^2I_m\mid\sigma^2,\boldsymbol{y}\big]+\operatorname{Cov}(\tilde X\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})=\sigma^2(I_m+\tilde XV_\beta\tilde X^{\mathsf T}).
\end{aligned}
$$
把正态分布按 $\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ 做混合，如定理 12.2.1 那样得到多元 $t$ 分布。$\square$

预测方差由两部分组成：$\sigma^2I_m$ 是新观测的抽样变异，$\sigma^2\tilde XV_\beta\tilde X^{\mathsf T}$ 是 $\boldsymbol{\beta}$ 的后验不确定性。对单个新点 $\tilde{\boldsymbol{x}}$，中心 $95\%$ 预测区间为

$$
\tilde{\boldsymbol{x}}^{\mathsf T}\hat{\boldsymbol{\beta}}\pm t_{n-k,0.025}\cdot s\cdot\sqrt{1+\tilde{\boldsymbol{x}}^{\mathsf T}(X^{\mathsf T}X)^{-1}\tilde{\boldsymbol{x}}},
$$
这恰是标准正态线性回归的经典**预测区间**（[3.3.8](/3.3.8)）；去掉根号中的 $1$，就得到平均响应 $\tilde{\boldsymbol{x}}^{\mathsf T}\boldsymbol{\beta}$ 的区间。

**例 12.4.1** 对蝶泳数据，图中给出回归直线的后验均值、平均冠军成绩的 $95\%$ 可信带与 $95\%$ 预测带，二者都由模拟（第 1–4 步）算出。对 2020 年（$\tilde x=56$），预测分布是 $t_{12}(54.19,\ 1.280^2)$，$95\%$ 区间为 $[51.40,\ 56.98]$；实际冠军成绩 $55.59\,\mathrm{s}$ 落在其中，位于预测分位数 $0.85$ 处。这一做法不限于无信息先验：只要能从某个先验下模拟 $(\boldsymbol{\beta},\sigma^2)$，第 3、4 步都是一样的。线性趋势不可能无限延续（它会预测出负的成绩），所以无论后验怎样说，远在观测年份之外的预测都不可信：不确定的不仅是参数，还有模型。

![1964–2016 年奥运会女子 100 m 蝶泳冠军成绩对"年份 − 1964"的散点，以及无信息先验下回归直线的后验均值、平均成绩的 95% 可信带（深色）和 95% 后验预测带（浅色）；2020 年的冠军成绩（空心圆）没有用于拟合。](./plots/butterfly.py)

:::

小结 §12.2–§12.4：设 $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$，

| 先验 | $\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}$ | $\sigma^2\mid\boldsymbol{y}$ |
|---|---|---|
| $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$（默认，等同于经典回归） | $\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta)$ | $\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ |
| $\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k(\boldsymbol{m}_0,\sigma^2C_0)$，$\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_0,s_0^2)$（共轭，主观） | $\mathcal{N}_k(\boldsymbol{m}_n,\sigma^2C_n)$ | $\mathrm{Inv}\text{-}\chi^2(\nu_n,s_n^2)$ |

而参数的函数及其不确定性，则由联合后验中模拟参数、计算函数、再取后验分位数得到。

## 12.5. 作为贝叶斯模型的岭回归

### 12.5.1. $\boldsymbol{\beta}$ 先验的几种特殊选择

仍设 $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$，考虑形如

$$
\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k(\boldsymbol{b},\sigma^2B),\qquad p(\sigma^2)\propto\frac{1}{\sigma^2}
$$
的先验，其中先验协方差里的因子 $\sigma^2$ 使先验共轭（这是定理 12.3.1 在 $\nu_0=0$ 时的情形，此时 $\nu_n=n$）。常见的特例有

- $\boldsymbol{b}=\boldsymbol{0}$：先验把系数向零收缩；
- $B$ 为对角阵：系数先验独立；
- $B=gI_k$：系数可交换，导出岭回归（§12.5.2）；
- $B=g(X^{\mathsf T}X)^{-1}$：Zellner g 先验（§12.8）。

前三种选择要合理，解释变量须处在可比较的尺度上，所以通常先标准化。

### 12.5.2. 作为后验众数的岭回归

对 $\boldsymbol{y}=X\boldsymbol{\beta}+\boldsymbol{\varepsilon}$，$\mathbb{E}\boldsymbol{\varepsilon}=\boldsymbol{0}$，$\operatorname{Cov}(\boldsymbol{\varepsilon})=\sigma^2I_n$，**岭回归**（[3.3.12](/3.3.12)）通过极小化

$$
(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})+\lambda\boldsymbol{\beta}^{\mathsf T}\boldsymbol{\beta},\qquad\text{即}\qquad\hat{\boldsymbol{\beta}}^{R}=(X^{\mathsf T}X+\lambda I_k)^{-1}X^{\mathsf T}\boldsymbol{y}
$$
来估计 $\boldsymbol{\beta}$，其中 $\lambda>0$ 惩罚较大的 $\boldsymbol{\beta}^{\mathsf T}\boldsymbol{\beta}$（预测变量已标准化，截距不受惩罚）。

**命题 12.5.1** 设 $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$，$\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k(\boldsymbol{0},c_0\sigma^2I_k)$，$p(\sigma^2)\propto\sigma^{-2}$，并令 $\lambda=1/c_0$。则

$$
-2\sigma^2\log p(\boldsymbol{\beta},\sigma^2\mid\boldsymbol{y})=(n+k+2)\,\sigma^2\log\sigma^2+(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})+\lambda\boldsymbol{\beta}^{\mathsf T}\boldsymbol{\beta}-2\sigma^2C
$$
（$C$ 为常数），且

$$
\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k\big(\hat{\boldsymbol{\beta}}^{R},\ \sigma^2(X^{\mathsf T}X+\lambda I_k)^{-1}\big).
$$
因此岭估计是 $\boldsymbol{\beta}$ 的后验众数（与 $\sigma^2$ 联合，或在任何给定的 $\sigma^2$ 下），也是它的条件后验均值。

**证明** 对数后验为 $C-\frac n2\log\sigma^2-\frac{1}{2\sigma^2}(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})-\frac k2\log\sigma^2-\frac{1}{2c_0\sigma^2}\boldsymbol{\beta}^{\mathsf T}\boldsymbol{\beta}-\log\sigma^2$；乘以 $-2\sigma^2$ 即得第一式。对固定的 $\sigma^2$，与 $\boldsymbol{\beta}$ 有关的部分是岭回归的准则除以 $2\sigma^2$，所以无论 $\sigma^2$ 是多少，它都在 $\hat{\boldsymbol{\beta}}^{R}$ 处极小；条件后验是定理 12.3.1 在 $\boldsymbol{m}_0=\boldsymbol{0}$、$C_0=\lambda^{-1}I_k$ 时的情形。$\square$

因此惩罚 $\lambda$ 就是每个标准化系数的先验精度（以 $\sigma^{-2}$ 为单位）：惩罚大，先验就集中在零附近；$\lambda\to0$ 则回到平坦先验。在统计、数学与机器学习中，**正则化**指"为了解决不适定问题或防止过拟合而加入信息的过程"；这恰好就是施加先验意见，只是没有明说先验分布。贝叶斯表述增加了两样东西：不确定性的陈述（条件后验协方差 $\sigma^2(X^{\mathsf T}X+\lambda I_k)^{-1}$，或由算法 12.4.1 得到完整后验），以及由数据选择 $\lambda$ 的办法（它的边际似然，或层次模型中的**超先验**，[3.7.6](/3.7.6)）。

### 12.5.3. 例：Longley 数据

**例 12.5.1** Longley 数据（16 年，1947–1962）含七个美国宏观经济序列，以极端的**多重共线性**著称：散点图矩阵显示 GNP、人口、年份与就业人数几乎完全线性相关。我们把 GNP 平减指数对其余六个变量（GNP、失业人数、武装部队、人口、年份、就业人数）做回归。

```r
summary(lm(GNP.deflator ~ ., longley))          # default Bayesian regression, unscaled
y <- longley$GNP.deflator
X <- scale(longley[, -1])
summary(lm(y ~ X))                              # scaled predictors
```

| 系数 | 估计（未缩放） | 标准误 | 估计（缩放后） | 标准误 | VIF |
|---|---|---|---|---|---|
| 截距 | $2946.856$ | $5647.977$ | $101.681$ | $0.299$ | |
| GNP | $0.2635$ | $0.1082$ | $26.193$ | $10.750$ | $1214.6$ |
| Unemployed | $0.0365$ | $0.0302$ | $3.409$ | $2.826$ | $84.0$ |
| Armed.Forces | $0.0112$ | $0.0155$ | $0.777$ | $1.075$ | $12.2$ |
| Population | $-1.7370$ | $0.6738$ | $-12.083$ | $4.687$ | $230.9$ |
| Year | $-1.4188$ | $2.9446$ | $-6.755$ | $14.019$ | $2065.7$ |
| Employed | $0.2313$ | $1.3039$ | $0.812$ | $4.579$ | $220.4$ |

残差标准误为 $1.195$，自由度 $9$，$R^2=0.9926$，可是只有两个系数满足 $\lvert t\rvert>2$，而且人口的系数为负，尽管平减指数随人口上升。缩放使系数及其标准误改变 $\operatorname{sd}(x_j)$ 倍，但不改变 $t$ 值与拟合。在平坦先验下，这些也是后验均值与后验标准差（相差 $t_9$ 方差的因子 $\sqrt{9/7}$）：在数据几乎不含信息的方向上，后验极宽而且强相关，[3.3.11](/3.3.11) 的**方差膨胀因子**正是指示了这一点。

对标准化预测变量做岭回归：

```r
library(MASS)
gs <- seq(from = 0, to = 0.1, by = 0.0001)
m <- lm.ridge(GNP.deflator ~ ., longley, lambda = gs)
select(m)                                       # choose the ridge penalty
est <- data.frame(lambda = gs, t(m$coef))
est[round(est$lambda, 4) %in% c(.0068, .053, .0057), ]
```

`select` 报告三种由数据确定的 $\lambda$：修正的 Hoerl–Kennard–Baldwin 估计 $0.00684$，修正的 Lawless–Wang 估计 $0.0527$，以及广义**交叉验证**的最小点 $0.0057$。系数（按 `lm.ridge` 的做法，预测变量以其均方根标准化）为

| $\lambda$ | GNP | Unemployed | Armed.Forces | Population | Year | Employed |
|---|---|---|---|---|---|---|
| $0$ | $25.362$ | $3.301$ | $0.752$ | $-11.699$ | $-6.540$ | $0.787$ |
| $0.0057$（GCV） | $17.220$ | $1.785$ | $0.445$ | $-9.047$ | $1.021$ | $-0.196$ |
| $0.0068$（HKB） | $16.412$ | $1.676$ | $0.437$ | $-8.693$ | $1.549$ | $-0.195$ |
| $0.0530$（L-W） | $7.173$ | $1.097$ | $0.719$ | $-2.912$ | $3.684$ | $1.424$ |

与 $X^{\mathsf T}X$ 的对角元 $16$ 相比，小到 $0.006$ 的惩罚就使系数大幅改变，年份的系数甚至变号。原因可以从 $X^{\mathsf T}X$ 的特征值看出：最小特征值为 $0.0050$，所以在相应方向上，岭因子 $d^2/(d^2+\lambda)$ 在 $\lambda=0.0057$ 时约为 $0.47$，而特征值大的方向几乎不受影响。用贝叶斯的话说，似然沿近似共线的方向几乎是平的，在这些方向上，即使很弱的先验（每个标准化系数的先验标准差 $\sigma/\sqrt\lambda\approx13\sigma$）也能决定后验。**岭迹**显示了整条路径。

![Longley 数据的岭迹：六个标准化预测变量的系数随岭惩罚 λ 的变化，标出广义交叉验证、HKB 与 L-W 估计所选的 λ。](./plots/longley_ridge.py)

## 12.6. Lasso 与贝叶斯 Lasso

### 12.6.1. Lasso

**Lasso**（最小绝对收缩与选择算子，Tibshirani 1996；[3.3.12](/3.3.12)）用 $L_1$ 惩罚的最小二乘估计 $\boldsymbol{\beta}$：

$$
\hat{\boldsymbol{\beta}}^{L}=\operatorname*{arg\,min}_{\boldsymbol{\beta}}\Big\{(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}(\boldsymbol{y}-X\boldsymbol{\beta})+\lambda\sum_{j=1}^k\lvert\beta_j\rvert\Big\}=\operatorname*{arg\,min}_{\boldsymbol{\beta}}\big\{\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2+\lambda\|\boldsymbol{\beta}\|_1\big\}.
$$
从约束优化的角度看，在 $\|\boldsymbol{\beta}\|_1\le t$ 的约束下极小化 $\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2$，由 Lagrange 乘数法等价于对偶形式：极小化 $\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2+\lambda(\|\boldsymbol{\beta}\|_1-t)$，在相关范围内 $t$ 与 $\lambda\ge0$ 一一对应。

### 12.6.2. Lasso 与岭回归的比较

两种估计量都有偏，也都做收缩。用一个观测 $y\sim\mathcal{N}(\beta,1)$（或用标准正交设计，此时问题按坐标分离）可以最清楚地看出它们的差别。

- 岭回归：极小化 $(y-\beta)^2+\lambda\beta^2$ 得 $\hat\beta^{R}=y/(1+\lambda)$，是按比例的收缩，永远不会到达零。
- Lasso：极小化 $(y-\beta)^2+\lambda\lvert\beta\rvert$ 得软阈值规则

$$
\hat\beta^{L}=\begin{cases}0,&\lvert y\rvert\le\lambda/2,\\ \operatorname{sgn}(y)\big(\lvert y\rvert-\lambda/2\big),&\text{其他}.\end{cases}
$$
事实上，对 $\beta\neq0$，导数 $-2(y-\beta)+\lambda\operatorname{sgn}(\beta)$ 在 $\beta=y-\frac\lambda2\operatorname{sgn}(\beta)$ 处为零，而此值与 $\beta$ 同号当且仅当 $\lvert y\rvert>\lambda/2$；否则极小点在尖点 $\beta=0$。

| | 岭回归 | Lasso |
|---|---|---|
| 惩罚 / 先验 | $\lambda\sum\beta_j^2$ / 正态 | $\lambda\sum\lvert\beta_j\rvert$ / Laplace |
| 解 | 解析式 $(X^{\mathsf T}X+\lambda I)^{-1}X^{\mathsf T}\boldsymbol{y}$ | 一般没有封闭形式（凸优化，如坐标下降或 LARS） |
| 收缩 | 按比例：大系数在绝对量上损失更多 | 按常数 $\lambda/2$：小系数被恰好置为零，大系数至多缩小 $\lambda/2$ |
| 变量选择 | 否 | 是 |
| 几何 | 圆形约束区域 | 顶点在坐标轴上的菱形（[3.3.12](/3.3.12)） |

与同方差的正态先验相比，Laplace 先验在零点附近更尖、尾部更重（图见 §12.7.1），这正是"零更多、大效应收缩更少"在先验上的对应。

### 12.6.3. 贝叶斯 Lasso

**定义 12.6.1（贝叶斯 Lasso）** **贝叶斯 Lasso**（Park 与 Casella 2008）是带条件 Laplace 先验

$$
p(\boldsymbol{\beta}\mid\sigma^2)=\prod_{j=1}^k\frac{\lambda}{2\sqrt{\sigma^2}}\,\mathrm{e}^{-\lambda\lvert\beta_j\rvert/\sqrt{\sigma^2}},\qquad\text{即}\qquad\beta_j\mid\sigma^2\overset{\text{iid}}{\sim}\mathrm{Laplace}(0,\sigma/\lambda),
$$
且 $p(\sigma^2)\propto\sigma^{-2}$（或取逆 Gamma 先验）的正态线性模型 $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$。

这里 $\mathrm{Laplace}(0,\sigma/\lambda)$ 是 [3.7.4](/3.7.4) 的 **Laplace 分布**，尺度为 $\sigma/\lambda$，即速率为 $\lambda/\sigma$。以 $\sigma$ 为条件使后验单峰（Park 与 Casella 指出，无条件的 Laplace 先验可能给出多峰后验）。

**命题 12.6.1** 在贝叶斯 Lasso 中，对固定的 $\sigma^2$，$\boldsymbol{\beta}$ 的后验众数是惩罚为 $2\sigma\lambda$ 的 Lasso 估计。

**证明** $-2\sigma^2\log p(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})=\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2+2\sigma\lambda\sum_j\lvert\beta_j\rvert+\text{常数}$。$\square$

与岭回归不同，这一对应只对众数成立：先验不是共轭的，后验不是正态的，其均值与众数不同。特别地，后验均值与后验中位数从来不会恰好为零，所以贝叶斯 Lasso 本身只收缩而不选择变量；作为交换，它提供区间估计，并给出选择 $\lambda$ 的合理办法（边际极大似然，或超先验 $\lambda^2\sim\Gamma(r,\delta)$，它是条件共轭的）。

### 12.6.4. 贝叶斯 Lasso 的 Gibbs 抽样

*直接方法。* 单个系数的完全条件分布形如

$$
p(\beta_j\mid\boldsymbol{\beta}_{-j},\sigma^2,\boldsymbol{y})\propto\exp\big(-a\beta_j^2+2b\beta_j-c\lvert\beta_j\rvert\big),\qquad a=\frac{\|\boldsymbol{x}_{\cdot j}\|^2}{2\sigma^2},\quad c=\frac{\lambda}{\sigma},
$$
其中 $b$ 依赖于偏残差。在 $\beta_j\ge0$ 与 $\beta_j<0$ 上，它各是一个正态核，所以条件分布是两个截尾正态分布的混合，可以在 Gibbs（或 Metropolis–Hastings）方案中精确抽样。当某些 $\beta_j$ 的后验高度相关时，这一做法可能效率很低，因为逐个更新只能迈出很小的步长（[3.7.10](/3.7.10)）。

*正态的尺度混合。* 更有效的抽样器基于 Laplace 先验的一个等价表述。

**命题 12.6.2** 对 $a>0$ 与 $z\in\mathbb{R}$，

$$
\frac a2\,\mathrm{e}^{-a\lvert z\rvert}=\int_0^\infty\frac{1}{\sqrt{2\pi s}}\,\mathrm{e}^{-z^2/(2s)}\cdot\frac{a^2}{2}\,\mathrm{e}^{-a^2s/2}\,\mathrm{d}s:
$$
速率为 $a$ 的 Laplace 分布，是对 $s\sim\mathrm{Exp}(a^2/2)$ 混合的正态分布 $\mathcal{N}(0,s)$。

**证明** 利用积分 $\int_0^\infty s^{-1/2}\exp\big(-\frac{z^2}{2s}-\frac{a^2s}{2}\big)\,\mathrm{d}s=\frac{\sqrt{2\pi}}{a}\mathrm{e}^{-a\lvert z\rvert}$，它可由下面逆 Gauss 分布的归一化常数得到（或作代换 $s=u^2$，并用 $\int_0^\infty\mathrm{e}^{-(pu^2+q/u^2)}\mathrm{d}u=\frac12\sqrt{\pi/p}\,\mathrm{e}^{-2\sqrt{pq}}$）。$\square$

取 $a=\lambda/\sigma$、$s=\sigma^2\tau_j^2$，贝叶斯 Lasso 就成为层次模型

$$
\begin{aligned}
\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2&\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n),\\
\boldsymbol{\beta}\mid\sigma^2,\tau_1^2,\dots,\tau_k^2&\sim\mathcal{N}_k(\boldsymbol{0},\sigma^2D_\tau),\qquad D_\tau=\operatorname{diag}(\tau_1^2,\dots,\tau_k^2),\\
\tau_j^2&\overset{\text{iid}}{\sim}\mathrm{Exp}(\lambda^2/2),\qquad p(\sigma^2)\propto\sigma^{-2}:
\end{aligned}
$$
每个系数都有自己的正态先验方差，把 $\tau_j^2$ 积分掉就回到 Laplace 先验。现在所有完全条件分布都是标准分布。其中一个涉及下面的分布。

**定义 12.6.2（逆 Gauss 分布）** 设 $\mu,\lambda'>0$。**逆 Gauss 分布** $\mathrm{InvGauss}(\mu,\lambda')$ 的密度为

$$
p(w)=\sqrt{\frac{\lambda'}{2\pi w^3}}\exp\Big(-\frac{\lambda'(w-\mu)^2}{2\mu^2w}\Big),\qquad w>0,
$$
均值为 $\mu$，方差为 $\mu^3/\lambda'$。它是带正漂移的 Brown 运动首次通过时间的分布（numpy：`rng.wald(mu, lambda')`）。

**算法 12.6.1（贝叶斯 Lasso 的 Gibbs 抽样器）** 从 $(\boldsymbol{\beta},\sigma^2,\boldsymbol{\tau})$ 出发，迭代：

1. $\boldsymbol{\beta}\mid\boldsymbol{y},\sigma^2,\boldsymbol{\tau}\sim\mathcal{N}_k\big(A_\tau^{-1}X^{\mathsf T}\boldsymbol{y},\ \sigma^2A_\tau^{-1}\big)$，其中 $A_\tau=X^{\mathsf T}X+D_\tau^{-1}$；
2. $\tau_j^{-2}\mid\boldsymbol{y},\boldsymbol{\beta},\sigma^2\sim\mathrm{InvGauss}\big(\lambda\sigma/\lvert\beta_j\rvert,\ \lambda^2\big)$，对 $j=1,\dots,k$ 相互独立；
3. $\sigma^2\mid\boldsymbol{y},\boldsymbol{\beta},\boldsymbol{\tau}\sim\mathrm{Inv}\text{-}\Gamma\Big(\dfrac{n+k}{2},\ \dfrac{\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2+\boldsymbol{\beta}^{\mathsf T}D_\tau^{-1}\boldsymbol{\beta}}{2}\Big)$。

若 $\boldsymbol{y}$ 已中心化，且对被积分掉的截距取平坦先验，则第 3 步的形状参数变为 $(n-1+k)/2$。

**证明** 第 1 步是定理 12.3.1 在 $\boldsymbol{m}_0=\boldsymbol{0}$、$C_0=D_\tau$ 且给定 $\sigma^2$ 时的情形。对第 3 步，收集 $\sigma^2$ 的幂：似然给出 $(\sigma^2)^{-n/2}$，$\boldsymbol{\beta}$ 的先验给出 $(\sigma^2)^{-k/2}$，$p(\sigma^2)$ 给出 $(\sigma^2)^{-1}$，指数中是两个二次型。对第 2 步，含 $\tau_j^2$ 的因子是 $(\tau_j^2)^{-1/2}\exp\big(-\frac{\beta_j^2}{2\sigma^2\tau_j^2}-\frac{\lambda^2\tau_j^2}{2}\big)$；令 $w=\tau_j^{-2}$，Jacobi 因子为 $w^{-2}$，$w$ 的密度正比于 $w^{-3/2}\exp\big(-\frac{\beta_j^2}{2\sigma^2}w-\frac{\lambda^2}{2w}\big)$，它与逆 Gauss 分布的核 $w^{-3/2}\exp\big(-\frac{\lambda'w}{2\mu^2}-\frac{\lambda'}{2w}\big)$ 相匹配，其中 $\lambda'=\lambda^2$，$\mu^2=\lambda^2\sigma^2/\beta_j^2$。$\square$

第 1 步一次更新整个向量 $\boldsymbol{\beta}$（分块 Gibbs 步），这使该抽样器在后验强相关时仍有效率。做贝叶斯收缩回归的 R 程序包有 horseshoe、monomvn（`blasso`）与 Nprior。

**例 12.6.1** 对标准化预测变量的 Longley 数据，图中给出算法 12.6.1 所得六个系数的后验中位数随 $\lambda$ 增大的变化。$\lambda$ 小时它们接近最小二乘估计。随着 $\lambda$ 增大，决定得最差的年份系数最先变化，甚至像岭迹那样变号；当 $\lambda$ 趋近 $1$ 时，人口与 GNP 的系数强烈收缩；$\lambda$ 很大时所有系数一起向零收缩。路径是光滑的，没有 Lasso 路径那样恰好退到零的情形。即使 $\lambda=0.01$（先验尺度 $100\sigma$），年份的系数也由 $-6.8$ 移到约 $-5$，因为似然沿共线方向非常平坦。

![Longley 数据的贝叶斯 Lasso：六个标准化系数的后验中位数（Park–Casella Gibbs 抽样器）随 λ（对数尺度）的变化；左侧的方块标出最小二乘估计。](./plots/bayesian_lasso.py)

## 12.7. 其他收缩先验与变量选择先验

反映先验知识的 $\boldsymbol{\beta}$ 先验有许多构造方式，尤其是反映"多数系数可以忽略、少数很大"（稀疏性）的信念。有两个常用的族。

### 12.7.1. 马蹄先验

**定义 12.7.1（马蹄先验）** **马蹄先验**（Carvalho、Polson 与 Scott 2009）是尺度混合

$$
\beta_j\mid\lambda_j,\tau\sim\mathcal{N}(0,\lambda_j^2\tau^2),\qquad\lambda_j\overset{\text{iid}}{\sim}\mathrm{Cauchy}^+(0,1),
$$
其中 $\mathrm{Cauchy}^+(0,1)$ 是半 Cauchy 分布（标准 Cauchy 变量的绝对值）。$\lambda_j$ 是*局部收缩参数*，每个系数一个，$\tau$ 是*全局收缩参数*，由使用者选定或另取先验。

与贝叶斯 Lasso 一样，它是正态的尺度混合，但混合分布的尾部重得多。有两条性质使它很有吸引力。

- *尾部。* 马蹄密度有多项式尾部（$p(\beta)\asymp\beta^{-2}$，与 **Cauchy 分布**相同），而 Laplace 先验是指数尾部。所以强信号几乎不被收缩。
- *尖峰。* 马蹄密度在零点附近无界（按 $\log(1/\lvert\beta\rvert)$ 增长），所以对真正为零的系数，它比 Laplace 先验收缩得更强。

名称来自收缩权重 $\kappa_j=1/(1+\lambda_j^2)$（取 $\tau=\sigma=1$）的隐含先验，它是后验均值把观测值拉向零的比例：它服从 $\mathrm{Beta}(\frac12,\frac12)$，密度呈马蹄形，质量集中在 $\kappa_j=0$（不收缩）与 $\kappa_j=1$（完全收缩）附近。把半 Cauchy 写成逆 Gamma 分布的尺度混合后，所有完全条件分布都是标准分布，Gibbs 抽样很直接。

![回归系数的先验：方差为 1 的正态与 Laplace 密度、标准 Cauchy 与马蹄先验（τ = 1），左图为零点附近，中图为对数–对数坐标下的尾部；右图：由一个观测 y ~ N(β, 1) 得到的 β 估计，分别用最小二乘、岭回归（λ = 1）与 Lasso（λ = 2）惩罚。](./plots/shrinkage.py)

### 12.7.2. 尖峰–平板先验

收缩先验是连续的。要做真正的变量选择，可以让每个系数以正概率恰好为零。

**定义 12.7.2（尖峰–平板先验）** 设 $\gamma_j\in\{0,1\}$ 表示第 $j$ 个变量是否在模型中。**尖峰–平板先验**为

$$
\beta_j\mid\gamma_j\sim(1-\gamma_j)\,\delta_0+\gamma_j\,f(\beta_j),\qquad\gamma_j\overset{\text{iid}}{\sim}\mathrm{Ber}(\alpha),
$$
即零点处的点质量 $\delta_0$（尖峰）与连续密度 $f$（平板）的**混合分布**，通常还取 $\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_0,s_0^2)$。

例如取 $f=\mathcal{N}(0,\tau^2\sigma^2)$。记 $\lvert\boldsymbol{\gamma}\rvert=\sum_j\gamma_j$ 为被选入的变量个数，$X_{\boldsymbol{\gamma}}$ 为 $X$ 中 $\gamma_j=1$ 的列，$\boldsymbol{\beta}_{\boldsymbol{\gamma}}$ 为对应的系数（其余为零）。联合后验为

$$
\begin{aligned}
p(\boldsymbol{\beta}_{\boldsymbol{\gamma}},\boldsymbol{\gamma},\sigma^2\mid\boldsymbol{y})\propto{}&\alpha^{\lvert\boldsymbol{\gamma}\rvert}(1-\alpha)^{k-\lvert\boldsymbol{\gamma}\rvert}(2\pi\tau^2)^{-\lvert\boldsymbol{\gamma}\rvert/2}(\sigma^2)^{-(n+\nu_0+\lvert\boldsymbol{\gamma}\rvert)/2-1}\\
&\times\exp\Big(-\frac{1}{2\sigma^2}\|\boldsymbol{y}-X_{\boldsymbol{\gamma}}\boldsymbol{\beta}_{\boldsymbol{\gamma}}\|^2-\frac{1}{2\sigma^2\tau^2}\|\boldsymbol{\beta}_{\boldsymbol{\gamma}}\|^2-\frac{\nu_0s_0^2}{2\sigma^2}\Big).
\end{aligned}
$$
Gibbs 抽样器可以在 $\beta_j$ 与 $\gamma_j$ 之间交替更新，但效率不高：当 $\beta_j$ 远离零时，给定 $\beta_j$ 后 $\gamma_j=0$ 几乎不可能，反之亦然，所以指示变量很少改变。**折叠 Gibbs 抽样**（[3.7.10](/3.7.10)）把 $\boldsymbol{\beta}_{\boldsymbol{\gamma}}$ 与 $\sigma^2$ 解析地积分掉。

**命题 12.7.1** 取正态平板 $f=\mathcal{N}(0,\tau^2\sigma^2)$，并记 $V_{\boldsymbol{\gamma}}=X_{\boldsymbol{\gamma}}^{\mathsf T}X_{\boldsymbol{\gamma}}+I/\tau^2$，则

$$
p(\boldsymbol{\gamma}\mid\boldsymbol{y})\propto\Big(\frac{\alpha}{\tau(1-\alpha)}\Big)^{\lvert\boldsymbol{\gamma}\rvert}\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}\Big(\boldsymbol{y}^{\mathsf T}\big(I_n-X_{\boldsymbol{\gamma}}V_{\boldsymbol{\gamma}}^{-1}X_{\boldsymbol{\gamma}}^{\mathsf T}\big)\boldsymbol{y}+\nu_0s_0^2\Big)^{-(n+\nu_0)/2}.
$$

**证明** 配方得 $\|\boldsymbol{y}-X_{\boldsymbol{\gamma}}\boldsymbol{\beta}_{\boldsymbol{\gamma}}\|^2+\|\boldsymbol{\beta}_{\boldsymbol{\gamma}}\|^2/\tau^2=(\boldsymbol{\beta}_{\boldsymbol{\gamma}}-\boldsymbol{\mu})^{\mathsf T}V_{\boldsymbol{\gamma}}(\boldsymbol{\beta}_{\boldsymbol{\gamma}}-\boldsymbol{\mu})+\boldsymbol{y}^{\mathsf T}(I_n-X_{\boldsymbol{\gamma}}V_{\boldsymbol{\gamma}}^{-1}X_{\boldsymbol{\gamma}}^{\mathsf T})\boldsymbol{y}$，其中 $\boldsymbol{\mu}=V_{\boldsymbol{\gamma}}^{-1}X_{\boldsymbol{\gamma}}^{\mathsf T}\boldsymbol{y}$。对 $\boldsymbol{\beta}_{\boldsymbol{\gamma}}$ 积分得 $(2\pi\sigma^2)^{\lvert\boldsymbol{\gamma}\rvert/2}\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}$，它与因子 $(2\pi)^{-\lvert\boldsymbol{\gamma}\rvert/2}$ 及幂 $(\sigma^2)^{-\lvert\boldsymbol{\gamma}\rvert/2}$ 相消，只留下 $\tau^{-\lvert\boldsymbol{\gamma}\rvert}$。其余的积分 $\int_0^\infty(\sigma^2)^{-(n+\nu_0)/2-1}\exp(-Q/(2\sigma^2))\,\mathrm{d}\sigma^2$ 正比于 $Q^{-(n+\nu_0)/2}$。$\square$

折叠抽样器由这一公式算出的两点分布 $p(\gamma_j\mid\boldsymbol{\gamma}_{-j},\boldsymbol{y})$ 更新每个 $\gamma_j$，之后在需要时由给定 $\boldsymbol{\gamma}$ 的条件后验抽取 $\sigma^2$ 与 $\boldsymbol{\beta}_{\boldsymbol{\gamma}}$。输出给出后验模型概率，以及每个变量的后验入选概率 $\mathbb{P}(\gamma_j=1\mid\boldsymbol{y})$。另一种选择是 Laplace 平板 $f(\beta)=\frac\tau2\mathrm{e}^{-\tau\lvert\beta\rvert}$：Yuan 与 Lin（2005）证明，取适当的 $\boldsymbol{\gamma}$ 先验并对设计施加条件，则 $2^k$ 个模型中后验概率最大者，恰好就是 Lasso 所选的变量集。

## 12.8. Zellner g 先验

### 12.8.1. 定义与后验

**定义 12.8.1（Zellner g 先验）** 对 $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$，设 $X$ 列满秩（秩 $k$），先验均值为 $\boldsymbol{b}_0$、$g>0$ 的 **Zellner g 先验**为

$$
\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k\big(\boldsymbol{b}_0,\ g\sigma^2(X^{\mathsf T}X)^{-1}\big),
$$
通常与 $p(\sigma^2)\propto\sigma^{-2}$ 搭配使用。

**定理 12.8.1** 在带 $p(\sigma^2)\propto\sigma^{-2}$ 的 g 先验下，设 $\hat{\boldsymbol{\beta}}=(X^{\mathsf T}X)^{-1}X^{\mathsf T}\boldsymbol{y}$，$s^2=\frac{1}{n-k}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})^{\mathsf T}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})$，则

$$
\begin{aligned}
\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}&\sim\mathcal{N}_k\Big(\frac{g}{g+1}\Big(\frac{\boldsymbol{b}_0}{g}+\hat{\boldsymbol{\beta}}\Big),\ \frac{\sigma^2g}{g+1}(X^{\mathsf T}X)^{-1}\Big),\\
\sigma^2\mid\boldsymbol{y}&\sim\mathrm{Inv}\text{-}\chi^2\Big(n,\ \frac1n\Big[(n-k)s^2+\frac{1}{g+1}(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)\Big]\Big),\\
\boldsymbol{\beta}\mid\boldsymbol{y}&\sim t_n\Big(\frac{g}{g+1}\Big(\frac{\boldsymbol{b}_0}{g}+\hat{\boldsymbol{\beta}}\Big),\ \frac1n\frac{g}{g+1}\Big[(n-k)s^2+\frac{1}{g+1}(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)\Big](X^{\mathsf T}X)^{-1}\Big).
\end{aligned}
$$
从而

$$
\mathbb{E}(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})=\frac{1}{g+1}\boldsymbol{b}_0+\frac{g}{g+1}\hat{\boldsymbol{\beta}},\qquad\mathbb{E}(\sigma^2\mid\boldsymbol{y})=\frac{(n-k)s^2+\frac{1}{g+1}(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)}{n-2}.
$$

**证明** 在定理 12.3.1 中取 $\boldsymbol{m}_0=\boldsymbol{b}_0$、$C_0=g(X^{\mathsf T}X)^{-1}$、$\nu_0=0$：$C_n=(\frac1gX^{\mathsf T}X+X^{\mathsf T}X)^{-1}=\frac{g}{g+1}(X^{\mathsf T}X)^{-1}$，$\boldsymbol{m}_n=C_n(\frac1gX^{\mathsf T}X\boldsymbol{b}_0+X^{\mathsf T}X\hat{\boldsymbol{\beta}})=\frac{g}{g+1}(\frac{\boldsymbol{b}_0}{g}+\hat{\boldsymbol{\beta}})$，$\nu_n=n$，而 $\nu_ns_n^2$ 等于残差平方和加上二次型 $(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}(C_0+V_\beta)^{-1}(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)$，其中 $(C_0+V_\beta)^{-1}=\frac{1}{g+1}X^{\mathsf T}X$（把 $\boldsymbol{y}-X\boldsymbol{b}_0$ 分解为残差与 $X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)$）。$\mathrm{Inv}\text{-}\chi^2(\nu,s^2)$ 的均值是 $\frac{\nu}{\nu-2}s^2$。$\square$

后验均值是先验均值与最小二乘估计的加权平均，标量权重为 $\frac{1}{g+1}$ 与 $\frac{g}{g+1}$，对每个系数都一样；$\frac{g}{g+1}$ 称为*收缩因子*。$\sigma^2\mid\boldsymbol{y}$ 与 $t$ 边缘分布的自由度是 $n$ 而不是 $n-k$：$k$ 个系数上的正常先验，通过项 $(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)^{\mathsf T}X^{\mathsf T}X(\hat{\boldsymbol{\beta}}-\boldsymbol{b}_0)/(g+1)$ 对 $\sigma^2$ 贡献了 $k$ 个"观测"。如果像通常那样给截距另取平坦先验（§12.9.1），则损失一个自由度，变成 $n-1$。

### 12.8.2. g 先验为什么有吸引力

- *它反映设计中的信息。* 先验协方差是 $\hat{\boldsymbol{\beta}}$ 的抽样协方差 $\sigma^2(X^{\mathsf T}X)^{-1}$ 的 $g$ 倍：该先验相当于先前一个设计矩阵相同、精度为 $1/g$ 的假想试验的后验。在 $X$ 的**主成分分析**中，$X^{\mathsf T}X=U\operatorname{diag}(d_1^2,\dots,d_k^2)U^{\mathsf T}$，沿 $\boldsymbol{u}_j$ 的分量的先验方差是 $g\sigma^2/d_j^2$，恰在数据决定得差的方向上较大，所以先验不会在某个方向上压倒似然而在另一方向上可以忽略。该先验对解释变量的线性重新参数化 $X\mapsto XA$ 也是不变的。
- *解析结果。* 它的简洁给出封闭形式的后验（定理 12.8.1）与封闭形式的边际似然（§12.8.3）。
- *模型比较。* 无论线性回归模型有多少系数，都只有一个自由参数 $g$，这给出比较模型的默认先验族（§12.9）。

### 12.8.3. g 的选取

由定理 12.8.1：

- $g=1$ 使先验与似然权重相等：后验均值为 $(\boldsymbol{b}_0+\hat{\boldsymbol{\beta}})/2$；
- $g=n$ 表示先验的权重相当于一个观测（因为 $X^{\mathsf T}X$ 是 $n$ 个观测的信息），称为*单位信息先验*，与 BIC 密切相关；
- $g\to\infty$ 回到 $\boldsymbol{\beta}$ 上的平坦先验：条件后验趋于 $\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta)$（而 $\sigma^2\mid\boldsymbol{y}$ 仍保持 $n$ 个自由度，如同先验 $(\sigma^2)^{-(k/2+1)}$ 下的情形）；
- 交叉验证；
- **经验贝叶斯**估计 $\hat g^{\mathrm{EB}}=\arg\max_gp(\boldsymbol{y}\mid g)$，用下面的封闭形式边际似然；
- 给 $g$ 取先验，做完全贝叶斯分析（§12.9.5）。

对边际似然，我们采用模型比较的标准设定：模型含截距并取平坦先验，$X$ 的其余 $k$ 列已中心化，$\boldsymbol{b}_0=\boldsymbol{0}$，

$$
\boldsymbol{y}\sim\mathcal{N}_n(\alpha\boldsymbol{1}_n+X\boldsymbol{\beta},\sigma^2I_n),\qquad\boldsymbol{\beta}\mid\sigma^2\sim\mathcal{N}_k\big(\boldsymbol{0},g\sigma^2(X^{\mathsf T}X)^{-1}\big),\qquad p(\alpha,\sigma^2)\propto\sigma^{-2}.
$$

**命题 12.8.1** 在此模型中，设 $R^2=1-\dfrac{(\boldsymbol{y}-\hat{\boldsymbol{y}})^{\mathsf T}(\boldsymbol{y}-\hat{\boldsymbol{y}})}{(\boldsymbol{y}-\bar y\boldsymbol{1}_n)^{\mathsf T}(\boldsymbol{y}-\bar y\boldsymbol{1}_n)}$ 为最小二乘拟合通常的**决定系数**，则

$$
p(\boldsymbol{y}\mid g)=\frac{\Gamma\big(\frac{n-1}{2}\big)}{\pi^{(n-1)/2}\,n^{1/2}}\,\|\boldsymbol{y}-\bar y\boldsymbol{1}_n\|^{-(n-1)}\,\frac{(1+g)^{(n-1-k)/2}}{\big(1+g(1-R^2)\big)^{(n-1)/2}}.
$$

**证明** 记 $S_{yy}=\|\boldsymbol{y}-\bar y\boldsymbol{1}_n\|^2$，$P_X=X(X^{\mathsf T}X)^{-1}X^{\mathsf T}$。由于 $X$ 已中心化，$\boldsymbol{1}_n^{\mathsf T}X=\boldsymbol{0}$；把 $\alpha$ 上的平坦先验从似然中积分掉，得到因子 $(2\pi\sigma^2)^{1/2}n^{-1/2}$，并把 $\boldsymbol{y}$ 换成中心化的 $\boldsymbol{y}_c$，它位于 $\boldsymbol{1}_n$ 的 $(n-1)$ 维补空间中。在该空间中，给定 $\sigma^2$，$X\boldsymbol{\beta}\sim\mathcal{N}(\boldsymbol{0},g\sigma^2P_X)$，所以 $\boldsymbol{y}_c$ 的协方差为 $\sigma^2(I+gP_X)$，行列式为 $(1+g)^k\sigma^{2(n-1)}$，逆为 $\sigma^{-2}(I-\frac{g}{1+g}P_X)$。由 $\boldsymbol{y}_c^{\mathsf T}P_X\boldsymbol{y}_c=R^2S_{yy}$，

$$
p(\boldsymbol{y}\mid\sigma^2,g)=(2\pi\sigma^2)^{-(n-1)/2}n^{-1/2}(1+g)^{-k/2}\exp\Big(-\frac{Q}{2\sigma^2}\Big),\qquad Q=S_{yy}\frac{1+g(1-R^2)}{1+g}.
$$
最后，$\int_0^\infty(\sigma^2)^{-(n-1)/2-1}\mathrm{e}^{-Q/(2\sigma^2)}\,\mathrm{d}\sigma^2=\Gamma\big(\frac{n-1}{2}\big)(Q/2)^{-(n-1)/2}$；把各因子合并即得公式。$\square$

只有 $R^2$、$k$ 与 $g$ 依赖于模型；其余因子对所有 $\boldsymbol{y}$ 相同的模型都是公共的，在贝叶斯因子中相消。

**例 12.8.1** 对 Longley 数据，函数 `zlm`（程序包 BMS）在未缩放的数据上拟合带 Zellner g 先验、系数先验均值为零的正态共轭线性模型。

```r
library(BMS)
m <- zlm(GNP.deflator ~ ., longley, g = "UIP")   # unit information prior, g = n
summary(m)
```

取 $g=n=16$，收缩因子为 $16/17=0.941$，后验均值与后验标准差（由 $t_{15}$ 边缘分布得到）为

| | GNP | Unemployed | Armed.Forces | Population | Year | Employed |
|---|---|---|---|---|---|---|
| 后验均值 | $0.2480$ | $0.03434$ | $0.01050$ | $-1.6349$ | $-1.3353$ | $0.2177$ |
| 后验标准差 | $0.2610$ | $0.07300$ | $0.03730$ | $1.6264$ | $7.1075$ | $3.1474$ |

截距的后验均值为 $2779.49$。每个后验均值都是例 12.5.1 中最小二乘估计的 $0.941$ 倍。后验标准差是最小二乘标准误的两倍多，因为把大系数收缩 $6\%$，使回归平方和有一部分得不到解释：$\mathbb{E}(\sigma^2\mid\boldsymbol{y})=\big(\mathrm{SSE}+\mathrm{SSR}/(g+1)\big)/(n-3)=(12.84+1734.02/17)/13=8.83$，而 $s^2=1.43$。这显示出当 $R^2$ 接近 $1$ 时固定 $g$ 的弱点，§12.9.4 将继续讨论。（BMS 报告的对数边际似然差一个所有模型共有的加性常数。）

## 12.9. 贝叶斯模型比较

### 12.9.1. g 先验下的贝叶斯因子

考虑两个模型，设计矩阵 $X_1$ 与 $X_2$（不含截距，已中心化）的维数分别为 $n\times k_1$ 与 $n\times k_2$：

$$
M_1:\ \boldsymbol{y}\sim\mathcal{N}_n(\alpha\boldsymbol{1}_n+X_1\boldsymbol{\beta}_1,\sigma^2I_n),\quad\boldsymbol{\beta}_1\mid\sigma^2\sim\mathcal{N}_{k_1}\big(\boldsymbol{0},g_1\sigma^2(X_1^{\mathsf T}X_1)^{-1}\big),\quad p(\alpha,\sigma^2)\propto\sigma^{-2},
$$
$M_2$ 类似，只需换成 $X_2,\boldsymbol{\beta}_2,g_2$。公共参数 $\alpha$ 与 $\sigma^2$ 在两个模型中含义相同，取相同的非正常先验；这是可以接受的，因为任意常数在比值中相消，而在模型之间不同的系数则必须取正常先验（[3.7.8, §8.8.5](/3.7.8#sec-8.8.5)）。最常见的是在嵌套模型之间做选择，也就是判断哪些解释变量是相关的。设 $\boldsymbol{\gamma}\in\{0,1\}^k$ 为指示向量，编码使用 $\boldsymbol{\beta}$ 的哪些分量，例如 $\boldsymbol{\gamma}=(0,0,1,0,1,1,\dots,0)^{\mathsf T}$，并设 $M_{\boldsymbol{\gamma}}:\boldsymbol{y}=\alpha\boldsymbol{1}_n+X_{\boldsymbol{\gamma}}\boldsymbol{\beta}_{\boldsymbol{\gamma}}+\boldsymbol{\varepsilon}$ 含 $k_{\boldsymbol{\gamma}}$ 个系数，决定系数为 $R_{\boldsymbol{\gamma}}^2$。由定义 8.8.1 与命题 12.8.1，对固定的 $g$，

$$
\mathrm{BF}(M_{\boldsymbol{\gamma}};M_{\boldsymbol{\gamma}'})=\frac{p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}},g)}{p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}'},g)},\qquad p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}},g)\propto\frac{(1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}}{\big(1+g(1-R_{\boldsymbol{\gamma}}^2)\big)^{(n-1)/2}}.
$$
于是 Zellner g 先验提供了构造模型比较默认先验的一个相对简单的办法：一个常数 $g$ 就确定了每个模型中的先验，而贝叶斯因子只通过 $R^2$ 的值依赖于数据。

### 12.9.2. 为什么用边际似然？

更复杂的模型总是拟合得更好：在嵌套模型中，极大化的似然随参数个数增加而增大，这就是**过拟合**，频率学派统计发展出许多对复杂度惩罚似然的办法（调整 $R^2$、$C_p$、AIC、BIC；[3.3.11](/3.3.11)）。在贝叶斯框架中，边际似然自带对复杂模型的惩罚（贝叶斯的 Occam 剃刀）。

- *直观。* 边际似然 $p(\boldsymbol{y}\mid M)=\int p(\boldsymbol{y}\mid\theta,M)p(\theta\mid M)\,\mathrm{d}\theta$ 是关于先验平均的似然。模型越复杂，先验就在"好"与"坏"的参数值上摊得越薄。把先验摊到太多的可能性上，分给好的参数值的先验质量就太少，边际似然随之下降：对模型复杂度作图，极大化的似然一直上升，而边际似然先升后降。
- *一个恒等式。* 由 Bayes 公式，对每个 $\theta$ 有 $p(\boldsymbol{y}\mid M)=p(\boldsymbol{y}\mid\theta,M)p(\theta\mid M)/p(\theta\mid\boldsymbol{y},M)$，所以

$$
\log p(\boldsymbol{y}\mid M)=\underbrace{\log p(\boldsymbol{y}\mid\theta,M)}_{\text{随模型复杂度增大}}+\underbrace{\log p(\theta\mid M)-\log p(\theta\mid\boldsymbol{y},M)}_{\text{在后验众数附近为负}}.
$$
第二部分为负，是因为后验通常比先验更集中：给定数据，后验相对于先验"变尖"，参数越多变得越尖。在后验众数处取值时，第二部分是先验密度与后验密度之比的对数，这一惩罚随参数个数增加；**贝叶斯信息准则**（[3.7.8, §8.8.6](/3.7.8#sec-8.8.6)）是它的大样本形式，即 $k$ 个参数的惩罚 $\frac{k}{2}\log n$。

### 12.9.3. 例：Longley 数据

**例 12.9.1** 函数 `BayesReg`（程序包 bayess）在缩放后的数据上（每个预测变量中心化，再除以以 $n$ 为除数的标准差）拟合 $g=n$ 的 g 先验模型，并对每个变量报告全模型对不含该变量的模型的贝叶斯因子的 $\log_{10}$，它按 $g_1=g_2$ 时两个边际似然之比计算：

```r
library(bayess)
m <- BayesReg(longley$GNP.deflator, longley[, -1], g = nrow(longley))
```

| 变量 | GNP | Unemployed | Armed.Forces | Population | Year | Employed |
|---|---|---|---|---|---|---|
| 后验均值 | $23.870$ | $3.107$ | $0.708$ | $-11.011$ | $-6.156$ | $0.740$ |
| $\log_{10}\mathrm{BF}(\text{全模型};\text{不含 }x_j)$ | $-0.397$ | $-0.560$ | $-0.595$ | $-0.371$ | $-0.606$ | $-0.614$ |

在这一尺度下，后验均值是最小二乘估计的 $\frac{16}{17}$（例 12.5.1 中 $\lambda=0$ 的一行），$\mathbb{E}(\sigma^2\mid\boldsymbol{y})=8.83$，与例 12.8.1 一致。六个贝叶斯因子都小于 $1$：对每个变量，不含它的模型都比全模型更受青睐，倍数在 $10^{0.37}=2.4$ 与 $10^{0.61}=4.1$ 之间，尽管全模型的 $R^2=0.993$。这就是贝叶斯意义下的多重共线性：在其余变量已知时，每个变量对拟合几乎没有增益，所以它的先验白白摊薄了质量。然而全模型比零模型好得多（$\log_{10}\mathrm{BF}=5.17$）。用同样的 $g=n$ 与相等的先验概率比较全部 $2^6=64$ 个模型，最好的是单变量模型，只含 GNP（$R^2=0.983$，后验概率 $0.15$）与只含年份（$0.14$）居前，其后是许多双变量模型；GNP 的后验入选概率为 $0.52$，年份为 $0.51$，其余变量为 $0.23$–$0.29$。GNP 与年份几乎共线（$r=0.995$），彼此可以替代，数据无法说明哪一个起作用。

### 12.9.4. 信息悖论

设 $M_N$ 为零模型（只含截距，$R^2=0$，$k=0$）。固定 $g$ 时，

$$
\mathrm{BF}(M_{\boldsymbol{\gamma}};M_N)=\frac{(1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}}{\big(1+g(1-R_{\boldsymbol{\gamma}}^2)\big)^{(n-1)/2}}\ \longrightarrow\ (1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}\qquad(R_{\boldsymbol{\gamma}}^2\to1).
$$
令 $R^2\to1$，是考虑与模型拟合得越来越好的数据集，我们期望 $M_{\boldsymbol{\gamma}}$ 相对零模型的证据无限增长，然而贝叶斯因子却收敛到一个常数。

**定义 12.9.1（信息悖论）** **信息悖论**（Liang 等 2008）指 g 先验取固定的 $g$ 时贝叶斯因子的这样一条性质：当 $R_{\boldsymbol{\gamma}}^2\to1$ 时 $\mathrm{BF}(M_{\boldsymbol{\gamma}};M_N)$ 保持有界，尽管反对零模型的证据已变得压倒性。

原因在于固定的先验尺度：当系数相对于 $\sigma$ 非常大（$R^2\to1$ 的含义）时，$g$ 固定的先验过于集中，容纳不下它们。相反的极限同样是悖论：对固定的数据，令 $g\to\infty$（$\boldsymbol{\beta}$ 上的先验越来越模糊），则 $\mathrm{BF}(M_{\boldsymbol{\gamma}};M_N)\to0$，于是总是选中零模型，这是 Bartlett 悖论的一例，也就是 **Lindley 悖论**（[3.7.8, §8.8.4](/3.7.8#sec-8.8.4)）。固定的 $g$ 无论小还是大都不安全；$g$ 应当随数据自适应。

### 12.9.5. $g$ 的经验贝叶斯选择与完全贝叶斯选择

*经验贝叶斯。* 为避免信息悖论，可以为每个模型取不同的 $g$，由极大化它的边际似然来估计：

$$
\mathrm{BF}^{\mathrm{EB}}(M_{\boldsymbol{\gamma}};M_{\boldsymbol{\gamma}'})=\frac{p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}},\hat g_{\boldsymbol{\gamma}}^{\mathrm{EB}})}{p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}'},\hat g_{\boldsymbol{\gamma}'}^{\mathrm{EB}})}.
$$

**命题 12.9.1** 模型 $M_{\boldsymbol{\gamma}}$ 中 $g$ 的经验贝叶斯估计为

$$
\hat g_{\boldsymbol{\gamma}}^{\mathrm{EB}}=\max(F_{\boldsymbol{\gamma}}-1,\ 0),\qquad F_{\boldsymbol{\gamma}}=\frac{R_{\boldsymbol{\gamma}}^2/k_{\boldsymbol{\gamma}}}{(1-R_{\boldsymbol{\gamma}}^2)/(n-1-k_{\boldsymbol{\gamma}})},
$$
即该模型通常的 $F$ 统计量，且当 $R_{\boldsymbol{\gamma}}^2\to1$ 时 $\mathrm{BF}^{\mathrm{EB}}(M_{\boldsymbol{\gamma}};M_N)\to\infty$。

**证明** $\ell(g)=\frac{n-1-k}{2}\log(1+g)-\frac{n-1}{2}\log\big(1+g(1-R^2)\big)$ 的导数在 $(n-1-k)\big(1+g(1-R^2)\big)=(n-1)(1-R^2)(1+g)$ 处为零，即在 $g=\frac{(n-1)R^2-k}{k(1-R^2)}=F-1$ 处；$\ell'$ 在此点之前为正、之后为负，若 $F\le1$，则 $g\ge0$ 上的最大值在 $0$ 处取到。当 $R^2\to1$ 时，$\hat g\approx F\to\infty$，而 $\hat g(1-R^2)\to\frac{n-1-k}{k}$ 保持有界，所以贝叶斯因子的分子 $(1+\hat g)^{(n-1-k)/2}$ 趋于无穷，分母保持有界。（对零模型，$\hat g_N$ 无关紧要，因为 $p(\boldsymbol{y}\mid M_N)$ 不依赖于 $g$。）$\square$

所以这一方法不受信息悖论的困扰。对 Longley 数据，全模型的 $F=202.5$，$\hat g^{\mathrm{EB}}=201.5$，远大于单位信息的取法 $g=16$，且 $\log_{10}\mathrm{BF}^{\mathrm{EB}}(\text{全模型};M_N)=7.42$，而不是 $5.17$。

*完全贝叶斯。* 经验贝叶斯并不是完全贝叶斯的：数据用了两次，一次选 $g$，一次算后验，这会使后验过于自信。贝叶斯的替代办法是给 $g$ 取先验 $p(g)$，

$$
p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}})=\int_0^\infty p(\boldsymbol{y}\mid M_{\boldsymbol{\gamma}},g)\,p(g)\,\mathrm{d}g.
$$
由单调收敛定理，当 $R_{\boldsymbol{\gamma}}^2\to1$ 时，相对零模型的贝叶斯因子趋于 $\int(1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}p(g)\,\mathrm{d}g$，所以为避免信息悖论，等价地需要

$$
\int_0^\infty(1+g)^{(n-1-k_{\boldsymbol{\gamma}})/2}\,p(g)\,\mathrm{d}g=\infty.
$$
满足这一条件的 $p(g)$ 之一是 *Zellner–Siow 先验*

$$
p(g)\propto g^{-3/2}\mathrm{e}^{-n/(2g)},\qquad\text{即}\qquad g\sim\mathrm{Inv}\text{-}\Gamma\Big(\frac12,\frac n2\Big),
$$
只要 $n-1-k_{\boldsymbol{\gamma}}\ge1$，其尾部 $g^{-3/2}$ 就使积分发散。它还给出 $\boldsymbol{\beta}$ 的好先验：因为 $\boldsymbol{\beta}\mid g,\sigma^2$ 是正态的，且 $g=n/u$，$u\sim\chi^2_1$，所以边缘先验 $p(\boldsymbol{\beta}\mid\sigma^2)=\int p(\boldsymbol{\beta}\mid g,\sigma^2)p(g)\,\mathrm{d}g$ 是多元 Cauchy 分布 $t_1\big(\boldsymbol{0},n\sigma^2(X^{\mathsf T}X)^{-1}\big)$，即 Jeffreys 为检验提出的重尾默认先验。此时边际似然是对 $g$ 的一维积分，容易数值计算。图比较了四种选法。

![含 k = 6 个预测变量的模型相对零模型（n = 16）的贝叶斯因子随拟合改善的变化，横轴为 −log10(1 − R²)：取固定的 g = n 与 g = 1000 时，贝叶斯因子趋于平台 (1 + g)^((n−1−k)/2)（点线），即信息悖论；取经验贝叶斯的 g 以及对 g 取 Zellner–Siow 先验时，它无限增长。](./plots/info_paradox.py)

## 12.10. 其他误差协方差结构

观测的误差结构不一定是独立同方差的。一般地，

$$
\boldsymbol{y}\mid\boldsymbol{\beta},\Sigma_y\sim\mathcal{N}_n(X\boldsymbol{\beta},\Sigma_y),
$$
其中 $\Sigma_y$ 是对称正定矩阵。它可以来自许多不同的方法，下面按一般性递增的顺序介绍。

### 12.10.1. 协方差已知至一个标量因子

设 $\Sigma_y=\sigma^2Q_y$，其中 $Q_y$ 是已知的固定矩阵，$\sigma^2$ 未知。推断化为前面已见过的情形。设 $Q_y^{1/2}$ 是 $Q_y$ 的矩阵平方根，例如满足 $Q_y^{1/2}(Q_y^{1/2})^{\mathsf T}=Q_y$ 的 Cholesky 因子。则

$$
Q_y^{-1/2}\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(Q_y^{-1/2}X\boldsymbol{\beta},\sigma^2I_n),
$$
这是 $Q_y^{-1/2}\boldsymbol{y}$ 对 $Q_y^{-1/2}X$ 的普通回归。例如，取无信息先验 $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$，则定理 12.2.1 适用，其中

$$
\hat{\boldsymbol{\beta}}=(X^{\mathsf T}Q_y^{-1}X)^{-1}X^{\mathsf T}Q_y^{-1}\boldsymbol{y},\qquad V_\beta=(X^{\mathsf T}Q_y^{-1}X)^{-1},\qquad s^2=\frac{1}{n-k}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})^{\mathsf T}Q_y^{-1}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}}),
$$
即**广义最小二乘**估计及其残差方差。矩阵的逆不必直接计算：$Q_y^{-1/2}$ 通常由 $Q_y$ 的 Cholesky 分解或**奇异值分解**得到，乘积则通过解三角方程组来计算。

这种做法合理的一个例子是**加权最小二乘**（[3.3.12](/3.3.12)），

$$
Q_y=\operatorname{diag}\Big(\frac{1}{w_1},\dots,\frac{1}{w_n}\Big),
$$
其中 $w_i$ 是已知权重；例如 $y_i$ 是 $w_i$ 个方差同为 $\sigma^2$ 的独立观测的平均值时就是如此。

### 12.10.2. 参数化的协方差模型

$Q_y$ 也可以不固定，而是参数 $\phi$ 的函数。例子有等相关与一阶自回归（AR(1)）相关，这里取 $n=4$：

$$
Q_y=\begin{bmatrix}1&\rho&\rho&\rho\\ \rho&1&\rho&\rho\\ \rho&\rho&1&\rho\\ \rho&\rho&\rho&1\end{bmatrix},\qquad Q_y=\begin{bmatrix}1&\rho&\rho^2&\rho^3\\ \rho&1&\rho&\rho^2\\ \rho^2&\rho&1&\rho\\ \rho^3&\rho^2&\rho&1\end{bmatrix},
$$
其中 $\phi=\rho$。若用无信息先验 $p(\boldsymbol{\beta},\sigma^2\mid\phi)\propto\sigma^{-2}$，则 §12.10.1 的结果给出 $p(\boldsymbol{\beta},\sigma^2\mid\phi,\boldsymbol{y})$，而 $\phi$ 的边缘后验来自对每个 $(\boldsymbol{\beta},\sigma^2)$ 都成立的恒等式 $p(\phi\mid\boldsymbol{y})=p(\boldsymbol{\beta},\sigma^2,\phi\mid\boldsymbol{y})/p(\boldsymbol{\beta},\sigma^2\mid\phi,\boldsymbol{y})$：

$$
p(\phi\mid\boldsymbol{y})\propto\frac{p(\phi)\,\sigma^{-2}\,\mathcal{N}(\boldsymbol{y}\mid X\boldsymbol{\beta},\sigma^2Q_y)}{\mathrm{Inv}\text{-}\chi^2(\sigma^2\mid n-k,s^2)\,\mathcal{N}(\boldsymbol{\beta}\mid\hat{\boldsymbol{\beta}},V_\beta\sigma^2)}\propto p(\phi)\,\lvert V_\beta\rvert^{1/2}\,\lvert Q_y\rvert^{-1/2}\,(s^2)^{-(n-k)/2}.
$$
（代入各密度后，$\sigma^2$ 的所有幂与 $\boldsymbol{\beta}$ 的所有项都相消；因子 $\lvert Q_y\rvert^{-1/2}$ 来自正态似然，且依赖于 $\phi$。）由于 $\hat{\boldsymbol{\beta}}$、$V_\beta$ 与 $s^2$ 都是 $\phi$ 的函数，这个密度不是标准分布，但 $\phi$ 通常是低维的：在网格上对 $\phi$ 抽样（[3.7.9](/3.7.9)），再按算法 12.4.1 在给定 $\phi$ 下抽取 $\sigma^2$ 与 $\boldsymbol{\beta}$。

如果对 $\boldsymbol{\beta}$ 和（或）$\sigma^2$ 取信息先验，就用 MCMC 抽样。Gibbs 抽样在此常常很有用，特别是取独立先验 $\boldsymbol{\beta}\sim\mathcal{N}_k(\boldsymbol{\beta}_0,\Sigma_\beta)$ 与 $\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(n_0,\sigma_0^2)$ 时。此时条件后验为

$$
\begin{aligned}
\boldsymbol{\beta}\mid\sigma^2,\phi,\boldsymbol{y}&\sim\mathcal{N}_k(\boldsymbol{\mu},\Lambda),\qquad\Lambda=\Big(\Sigma_\beta^{-1}+\frac{1}{\sigma^2}X^{\mathsf T}Q_y^{-1}X\Big)^{-1},\quad\boldsymbol{\mu}=\Lambda\Big(\Sigma_\beta^{-1}\boldsymbol{\beta}_0+\frac{1}{\sigma^2}X^{\mathsf T}Q_y^{-1}\boldsymbol{y}\Big),\\
\sigma^2\mid\boldsymbol{\beta},\phi,\boldsymbol{y}&\sim\mathrm{Inv}\text{-}\chi^2\Big(n_0+n,\ \frac{n_0\sigma_0^2+ns^2}{n_0+n}\Big),\qquad s^2=\frac1n(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}Q_y^{-1}(\boldsymbol{y}-X\boldsymbol{\beta}),
\end{aligned}
$$
其中 $Q_y$ 以及这些条件分布仍依赖于 $\phi$。条件分布 $p(\phi\mid\boldsymbol{\beta},\sigma^2,\boldsymbol{y})$ 视情形而定，很少有共轭结构，可用 Metropolis 步（Metropolis-within-Gibbs，[3.7.10](/3.7.10)）、拒绝抽样或网格法处理。

### 12.10.3. 任意协方差矩阵

$\Sigma_y$ 也可以是任意的对称正定矩阵。依 $\boldsymbol{\beta}$ 与 $\Sigma_y$ 的先验不同，后验 $p(\boldsymbol{\beta},\Sigma_y\mid\boldsymbol{y})$ 可能很难处理，需要 MCMC，但有些情形较容易。

1. 取 $p(\boldsymbol{\beta}\mid\Sigma_y)\propto1$，

   $$
   \boldsymbol{\beta}\mid\Sigma_y,\boldsymbol{y}\sim\mathcal{N}_k\Big((X^{\mathsf T}\Sigma_y^{-1}X)^{-1}X^{\mathsf T}\Sigma_y^{-1}\boldsymbol{y},\ (X^{\mathsf T}\Sigma_y^{-1}X)^{-1}\Big),
   $$

   $$
   p(\Sigma_y\mid\boldsymbol{y})\propto p(\Sigma_y)\,\lvert\Sigma_y\rvert^{-1/2}\,\lvert X^{\mathsf T}\Sigma_y^{-1}X\rvert^{-1/2}\exp\Big(-\frac12(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})^{\mathsf T}\Sigma_y^{-1}(\boldsymbol{y}-X\hat{\boldsymbol{\beta}})\Big),
   $$
   其中 $\hat{\boldsymbol{\beta}}=(X^{\mathsf T}\Sigma_y^{-1}X)^{-1}X^{\mathsf T}\Sigma_y^{-1}\boldsymbol{y}$。$\Sigma_y$ 的边缘后验通常难以处理。若取**逆 Wishart 分布**先验 $\Sigma_y\sim\mathrm{Inv}\text{-}W_n(\nu,\Psi)$（[3.7.3](/3.7.3)），则条件后验是共轭的，$\Sigma_y\mid\boldsymbol{\beta},\boldsymbol{y}\sim\mathrm{Inv}\text{-}W_n\big(\nu+1,\Psi+(\boldsymbol{y}-X\boldsymbol{\beta})(\boldsymbol{y}-X\boldsymbol{\beta})^{\mathsf T}\big)$，因此 Gibbs 抽样器可以在 $\boldsymbol{\beta}$ 与 $\Sigma_y$ 之间交替更新。但只有一个响应向量时，无结构的 $n\times n$ 协方差矩阵实质上只由一个观测提供信息，所以先验起主导作用；实际中这种情形需要重复的响应向量，或采用上面的某种结构化形式。
2. 取 $\boldsymbol{\beta}\mid\Sigma_y\sim\mathcal{N}_k(\boldsymbol{\beta}_0,\Sigma_\beta)$，结构同前：$\boldsymbol{\beta}\mid\Sigma_y,\boldsymbol{y}\sim\mathcal{N}_k(\boldsymbol{\mu},\Lambda)$，其中

   $$
   \Lambda=(\Sigma_\beta^{-1}+X^{\mathsf T}\Sigma_y^{-1}X)^{-1},\qquad\boldsymbol{\mu}=\Lambda(\Sigma_\beta^{-1}\boldsymbol{\beta}_0+X^{\mathsf T}\Sigma_y^{-1}\boldsymbol{y}).
   $$

## 小结

- *模型与条件化。* $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$，对 $X$ 取条件进行分析；当 $X$ 的模型的参数与 $(\boldsymbol{\beta},\sigma^2)$ 先验独立时，这是合理的（命题 12.1.1）；$X$ 有测量误差时不成立。
- **无信息先验** $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$（定理 12.2.1）：$\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k(\hat{\boldsymbol{\beta}},\sigma^2V_\beta)$，$\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$，$\boldsymbol{\beta}\mid\boldsymbol{y}\sim t_{n-k}(\hat{\boldsymbol{\beta}},s^2V_\beta)$，正常当且仅当 $n>k$ 且 $\operatorname{rank}(X)=k$。数值上与经典回归相同，解释相反；结构与 [3.7.3](/3.7.3) 的正态模型相同。
- **共轭先验**（定理 12.3.1）：正态–逆 $\chi^2$，$C_n=(C_0^{-1}+X^{\mathsf T}X)^{-1}$，$\boldsymbol{m}_n=C_n(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}\boldsymbol{y})$，$\nu_n=\nu_0+n$；只有先验精度与 $X^{\mathsf T}X$ 相当时，区间才会变窄。
- *模拟*（算法 12.4.1）：先抽 $\sigma^2$，再抽 $\boldsymbol{\beta}\mid\sigma^2$，然后得到任意 $\gamma=f(\boldsymbol{\beta},\sigma^2)$ 与预测抽样 $\tilde{\boldsymbol{y}}$。预测分布 $t_{n-k}\big(\tilde X\hat{\boldsymbol{\beta}},s^2(I+\tilde XV_\beta\tilde X^{\mathsf T})\big)$（定理 12.4.1）重现经典预测区间。
- *$\boldsymbol{\beta}$ 的先验即正则化。*

| $\boldsymbol{\beta}$ 的先验 | 经典对应 | 后验 | 是否选择变量？ |
|---|---|---|---|
| $\mathcal{N}_k(\boldsymbol{0},\sigma^2\lambda^{-1}I)$ | 岭回归，众数 = 条件均值（命题 12.5.1） | 共轭 | 否 |
| 条件 Laplace $\mathrm{Laplace}(0,\sigma/\lambda)$ | 惩罚为 $2\sigma\lambda$ 的 Lasso = 条件众数（命题 12.6.1） | 经正态尺度混合的 Gibbs 抽样（算法 12.6.1） | 否（均值、中位数 $\ne0$） |
| 马蹄先验（定义 12.7.1） | — | 经尺度混合的 Gibbs 抽样 | 否；对噪声强收缩，对信号几乎不收缩 |
| 尖峰–平板先验（定义 12.7.2） | 最优子集选择 | 对 $\boldsymbol{\gamma}$ 的折叠 Gibbs 抽样（命题 12.7.1） | 是，给出入选概率 |
| g 先验 $\mathcal{N}_k\big(\boldsymbol{b}_0,g\sigma^2(X^{\mathsf T}X)^{-1}\big)$ | — | 共轭，收缩因子 $\frac{g}{g+1}$（定理 12.8.1） | 经由贝叶斯因子 |

- *g 先验与模型比较。* 封闭形式的边际似然 $p(\boldsymbol{y}\mid g)\propto(1+g)^{(n-1-k)/2}\big(1+g(1-R^2)\big)^{-(n-1)/2}$（命题 12.8.1）；贝叶斯因子只通过 $R^2$ 依赖于数据。边际似然自动惩罚复杂度。固定的 $g$ 在 $R^2\to1$ 时遭遇信息悖论（定义 12.9.1），在 $g\to\infty$ 时遭遇 Lindley 悖论；经验贝叶斯 $\hat g=\max(F-1,0)$（命题 12.9.1）与 Zellner–Siow 先验 $g\sim\mathrm{Inv}\text{-}\Gamma(\frac12,\frac n2)$ 可以避免。
- **共线性**（Longley 数据）：似然沿近似共线的方向是平的，所以弱先验就能使估计大幅移动，单变量的贝叶斯因子倾向于去掉每个变量，后验入选概率则在可相互替代的变量之间分摊。
- *误差协方差。* 已知 $Q_y$ 的 $\Sigma_y=\sigma^2Q_y$，经 $Q_y^{-1/2}$ 变换后化为普通回归（广义最小二乘与加权最小二乘）；$Q_y(\phi)$ 给出 $p(\phi\mid\boldsymbol{y})\propto p(\phi)\lvert V_\beta\rvert^{1/2}\lvert Q_y\rvert^{-1/2}(s^2)^{-(n-k)/2}$，或用 Gibbs 抽样器；任意的 $\Sigma_y$ 需要重复观测或结构化。

## 思考题

1. 在无信息先验下，利用定理 12.2.1 与全期望公式、全方差公式，直接证明当 $n-k>2$ 时 $\mathbb{E}(\boldsymbol{\beta}\mid\boldsymbol{y})=\hat{\boldsymbol{\beta}}$，$\operatorname{Cov}(\boldsymbol{\beta}\mid\boldsymbol{y})=\frac{n-k}{n-k-2}s^2V_\beta$。

   **答** $\mathbb{E}(\boldsymbol{\beta}\mid\boldsymbol{y})=\mathbb{E}\big[\mathbb{E}(\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y})\mid\boldsymbol{y}\big]=\hat{\boldsymbol{\beta}}$。$\operatorname{Cov}(\boldsymbol{\beta}\mid\boldsymbol{y})=\mathbb{E}(\sigma^2V_\beta\mid\boldsymbol{y})+\operatorname{Cov}(\hat{\boldsymbol{\beta}}\mid\boldsymbol{y})=\mathbb{E}(\sigma^2\mid\boldsymbol{y})V_\beta$，而 $\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$ 的均值是 $\frac{n-k}{n-k-2}s^2$。这与 $t_\nu(\boldsymbol{\mu},\Sigma)$ 的协方差 $\frac{\nu}{\nu-2}\Sigma$ 一致。

2. 对定理 12.3.1 的共轭先验，设 $X$ 满秩，把 $\boldsymbol{m}_n$ 写成 $\boldsymbol{m}_0$ 与 $\hat{\boldsymbol{\beta}}$ 的矩阵加权平均。当 $k=1$、$X=\boldsymbol{1}_n$、$C_0=1/\kappa_0$ 时会怎样？

   **答** $\boldsymbol{m}_n=(C_0^{-1}+X^{\mathsf T}X)^{-1}(C_0^{-1}\boldsymbol{m}_0+X^{\mathsf T}X\hat{\boldsymbol{\beta}})$，权重 $C_0^{-1}$ 与 $X^{\mathsf T}X$ 分别是先验精度与 $\hat{\boldsymbol{\beta}}$ 的精度（都以 $\sigma^{-2}$ 为单位）。对 $X=\boldsymbol{1}_n$：$X^{\mathsf T}X=n$，$\hat\beta=\bar y$，$m_n=\frac{\kappa_0\mu_0+n\bar y}{\kappa_0+n}$，$C_n=\frac{1}{\kappa_0+n}$：这就是 [3.7.3](/3.7.3) 的正态–逆 $\chi^2$ 更新，$\kappa_n=\kappa_0+n$。

3. 设 $X^{\mathsf T}X=I_k$（标准正交设计）。用 $\hat{\boldsymbol{\beta}}$ 表示岭估计与 Lasso 估计，并求命题 12.5.1 的岭先验下 $\boldsymbol{\beta}$ 的条件后验分布。

   **答** 此时 $\hat{\boldsymbol{\beta}}=X^{\mathsf T}\boldsymbol{y}$，$\|\boldsymbol{y}-X\boldsymbol{\beta}\|^2=\|\boldsymbol{y}-X\hat{\boldsymbol{\beta}}\|^2+\|\boldsymbol{\beta}-\hat{\boldsymbol{\beta}}\|^2$，所以两个问题都按坐标分离。岭回归：$\hat\beta_j^{R}=\hat\beta_j/(1+\lambda)$。Lasso：$\hat\beta_j^{L}=\operatorname{sgn}(\hat\beta_j)(\lvert\hat\beta_j\rvert-\lambda/2)_+$，即 §12.6.2 的软阈值规则。在岭先验下，$\boldsymbol{\beta}\mid\sigma^2,\boldsymbol{y}\sim\mathcal{N}_k\big(\hat{\boldsymbol{\beta}}/(1+\lambda),\ \sigma^2I_k/(1+\lambda)\big)$：各系数后验独立，且收缩同一个因子。

4. 在 $\boldsymbol{b}_0=\boldsymbol{0}$、$g=n=16$ 的 g 先验下，Longley 数据中 GNP 系数的最小二乘估计为 $0.26353$，它的后验均值是多少？$g$ 要多大，后验均值才与最小二乘估计相差不到 $1\%$？

   **答** $\frac{16}{17}\times0.26353=0.24803$，与 `zlm` 的报告一致。后验均值为 $\frac{g}{g+1}\hat\beta$，当 $\frac{1}{g+1}\le0.01$，即 $g\ge99$ 时与 $\hat\beta$ 相差不到 $1\%$。经验贝叶斯值 $\hat g=201.5$ 满足这一条件。

5. 推导命题 12.9.1 的经验贝叶斯估计 $\hat g=\max(F-1,0)$，并对 Longley 全模型（$n=16$，$k=6$，$R^2=0.99265$）计算它。

   **答** 见命题 12.9.1 的证明：令 $\frac{n-1-k}{2}\log(1+g)-\frac{n-1}{2}\log(1+g(1-R^2))$ 的导数为零，得 $g=\frac{(n-1)R^2-k}{k(1-R^2)}$，而 $F-1=\frac{R^2(n-1-k)-k(1-R^2)}{k(1-R^2)}$ 是同一个表达式。数值上 $F=\frac{0.99265/6}{0.00735/9}=202.5$，$\hat g=201.5$。

6. 证明对固定的数据，若 $R_{\boldsymbol{\gamma}}^2<1$，则当 $g\to\infty$ 时 $\mathrm{BF}(M_{\boldsymbol{\gamma}};M_N)\to0$。这为什么是个问题？它与信息悖论有什么关系？

   **答** $\mathrm{BF}=(1+g)^{(n-1-k)/2}\big(1+g(1-R^2)\big)^{-(n-1)/2}\sim g^{-k/2}(1-R^2)^{-(n-1)/2}\to0$。系数上模糊的先验把 $M_{\boldsymbol{\gamma}}$ 的先验质量摊到数据所排除的巨大 $\boldsymbol{\beta}$ 值上，于是无论数据如何，零模型都获胜（Bartlett 悖论或 Lindley 悖论，[3.7.8](/3.7.8)）。固定的小 $g$ 则在相反的情形 $R^2\to1$ 下失效（信息悖论）。两者都说明 $g$ 不能不顾数据而预先固定，这促使人们估计 $g$ 或给它取先验。

7. 验证贝叶斯 Lasso 中 $w=1/\tau_j^2$ 的完全条件分布是 $\mathrm{InvGauss}(\lambda\sigma/\lvert\beta_j\rvert,\lambda^2)$，并说明为什么整块更新 $\boldsymbol{\beta}$ 优于对单个系数做截尾正态更新。

   **答** 含 $\tau_j^2$ 的因子是 $\mathcal{N}(\beta_j\mid0,\sigma^2\tau_j^2)\cdot\frac{\lambda^2}{2}\mathrm{e}^{-\lambda^2\tau_j^2/2}\propto(\tau_j^2)^{-1/2}\exp\big(-\frac{\beta_j^2}{2\sigma^2\tau_j^2}-\frac{\lambda^2\tau_j^2}{2}\big)$。换成变量 $w$（Jacobi 因子 $w^{-2}$）得 $w^{-3/2}\exp\big(-\frac{\beta_j^2w}{2\sigma^2}-\frac{\lambda^2}{2w}\big)$，这是 $\mathrm{InvGauss}(\mu,\lambda')$ 的核 $w^{-3/2}\exp\big(-\frac{\lambda'w}{2\mu^2}-\frac{\lambda'}{2w}\big)$，其中 $\lambda'=\lambda^2$，$\mu=\lambda\sigma/\lvert\beta_j\rvert$。预测变量相关时，$\boldsymbol{\beta}$ 的后验也相关，逐个更新只能沿后验狭窄的山脊迈小步（混合慢、自相关高）；从多元正态条件分布整体抽取 $\boldsymbol{\beta}$，一步就能沿山脊移动。

8. 在带正态平板的尖峰–平板模型中，解释为什么命题 12.7.1 的 $p(\boldsymbol{\gamma}\mid\boldsymbol{y})$ 含有因子 $\tau^{-\lvert\boldsymbol{\gamma}\rvert}\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}$，并在 $X_{\boldsymbol{\gamma}}^{\mathsf T}X_{\boldsymbol{\gamma}}$ 比 $I/\tau^2$ 大得多时，把它解释为复杂度惩罚。

   **答** 它是平板先验与 $\boldsymbol{\beta}_{\boldsymbol{\gamma}}$ 的条件后验的归一化常数之比：$(2\pi\tau^2\sigma^2)^{-\lvert\boldsymbol{\gamma}\rvert/2}$ 对 $(2\pi\sigma^2)^{\lvert\boldsymbol{\gamma}\rvert/2}\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}$，即 §12.9.2 的"先验体积对后验体积"。若 $X_{\boldsymbol{\gamma}}^{\mathsf T}X_{\boldsymbol{\gamma}}\approx n\Sigma_x$，则 $\lvert V_{\boldsymbol{\gamma}}\rvert^{-1/2}\tau^{-\lvert\boldsymbol{\gamma}\rvert}\approx(n\tau^2)^{-\lvert\boldsymbol{\gamma}\rvert/2}\lvert\Sigma_x\rvert^{-1/2}$：每多一个变量，付出量级为 $(n\tau^2)^{-1/2}$ 的因子，必须由残差平方和的足够减少来补偿。这就是每个参数 $-\frac12\log n$ 的 BIC 型惩罚，平板越模糊（$\tau$ 越大），惩罚越大。

9. 设 $y_i$ 是 $w_i$ 个独立测量的平均值，每个测量的方差为 $\sigma^2$，且 $\boldsymbol{y}\mid\boldsymbol{\beta},\sigma^2\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2Q_y)$。写出 $Q_y$、变换后的回归，以及 $p(\boldsymbol{\beta},\sigma^2)\propto\sigma^{-2}$ 下 $\sigma^2$ 的后验。

   **答** $\operatorname{Var}(y_i)=\sigma^2/w_i$，所以 $Q_y=\operatorname{diag}(1/w_1,\dots,1/w_n)$，$Q_y^{-1/2}=\operatorname{diag}(\sqrt{w_i})$：把 $\sqrt{w_i}\,y_i$ 对 $\sqrt{w_i}\,\boldsymbol{x}_i$ 回归，不再加权。于是 $\hat{\boldsymbol{\beta}}=(X^{\mathsf T}WX)^{-1}X^{\mathsf T}W\boldsymbol{y}$，$W=\operatorname{diag}(w_i)$，$\sigma^2\mid\boldsymbol{y}\sim\mathrm{Inv}\text{-}\chi^2(n-k,s^2)$，其中 $s^2=\frac{1}{n-k}\sum_iw_i(y_i-\boldsymbol{x}_i^{\mathsf T}\hat{\boldsymbol{\beta}})^2$ 是加权最小二乘的残差方差。

10. 对蝶泳数据（$n=14$，$\hat\beta_0=64.055$，$\hat\beta_1=-0.17624$，$s=1.115$，年份 $x=0,4,\dots,52$），计算 2020 年（$\tilde x=56$）冠军成绩的 $95\%$ 后验预测区间。观测值 $55.59\,\mathrm{s}$ 在该模型下令人意外吗？

    **答** $\bar x=26$，$S_{xx}=\sum(x_i-\bar x)^2=3640$，$\tilde{\boldsymbol{x}}^{\mathsf T}(X^{\mathsf T}X)^{-1}\tilde{\boldsymbol{x}}=\frac1n+\frac{(\tilde x-\bar x)^2}{S_{xx}}=\frac{1}{14}+\frac{900}{3640}=0.3187$。预测均值为 $64.055-0.17624\times56=54.19$，尺度为 $1.115\sqrt{1.3187}=1.280$，所以区间为 $54.19\pm2.179\times1.280=[51.40,\ 56.98]$（定理 12.4.1）。观测值 $55.59$ 位于预测分位数 $F_{t_{12}}\big((55.59-54.19)/1.280\big)\approx0.85$ 处，并不令人意外；它高于预测均值，与线性趋势无法刻画的改善放缓相符。
