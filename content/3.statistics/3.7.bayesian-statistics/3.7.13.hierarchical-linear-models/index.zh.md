---
title: 分层线性模型
source_hash: c5846012ce3e
---

数据常常是分组收集的：海滩内的样点、育苗盘内的幼苗、学校内的学生、同一受试对象上的重复测量。前面两章已经为这类数据准备好了工具。[3.7.6](/3.7.6) 引入了**分层模型**，其中各组参数抽自一个超参数未知的总体分布，并用**部分合并**来估计；[3.7.12](/3.7.12) 从贝叶斯观点处理了正态线性模型 $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta},\sigma^2I_n)$。本章把两者结合起来：回归模型的全部或部分系数随组而变，并被赋予分层先验。这类模型称为分层线性模型、多层模型，在实验设计的经典传统中则称为混合效应模型；经典的**随机效应模型**及其**方差分量**见 [3.8.5](/3.8.5)，区组实验的混合模型见 [3.8.7](/3.8.7)。

我们从固定效应与随机效应的区分讲起（§13.1）。随机效应模型（§13.2）与随机截距模型（§13.3）是最简单的情形；后者引出一般的**线性混合模型** $\boldsymbol{y}=X\boldsymbol{\beta}+Z\boldsymbol{u}+\boldsymbol{\varepsilon}$ 及其贝叶斯形式。让截距与斜率一起变化（§13.4），就需要给协方差矩阵指定先验。§13.5 说明为什么分层的表述对计算也有帮助。§13.6 越出线性的范围：在回归函数上放置 Gauss 过程先验，得到一种非参数回归，它在确切的意义下就是具有无穷多个特征的贝叶斯线性回归。§13.7 说明方差分析模型是带有若干批可交换效应的分层线性模型。所有模型都在 R 中用 Stan 拟合，Markov 链用 [3.7.11](/3.7.11) 的诊断方法评估。

## 13.1. 固定效应与随机效应

### 13.1.1. 两类分类变量

考虑两项关于森林碳密度的研究。在第一项研究中，关心的是三片特定森林的平均碳密度以及它们是否不同：这是以森林为因子的单因素方差分析（[3.8.3](/3.8.3)），因子的三个水平就是仅有的感兴趣的水平。在第二项研究中，样本中的森林是从一个国家的全部森林中选出的一部分，关心的是全国的平均碳密度以及森林之间的变异：这时森林效应是从一个总体中的抽样，模型是方差分量（随机效应）模型。

类似地，用来自若干地点的数据把 $y$ 对 $x$ 作回归时，只拟合一条回归直线（完全合并）会忽略空间结构，从而可能得出错误结论：同一地点的观测彼此相关，地点内部 $x$ 与 $y$ 的关系也可能不同于地点之间的关系。混合效应模型把 $x$ 作为固定效应，把地点作为随机效应。

Eisenhart（1947）认识到，分类解释变量有两种本质上不同的类型。

**定义 13.1.1（固定效应与随机效应）** 如果一个因子的各水平本身带有信息，即研究中的这些水平是仅有的感兴趣的水平，每个水平有自己的参数，就称该因子具有**固定效应**。如果各水平本身不带信息，即它们是从大量或无穷多个水平中随机选出的，水平效应被建模为从某个总体分布中的抽样，感兴趣的是该分布的参数（首先是它的方差），就称该因子具有**随机效应**。

用贝叶斯的语言说，这一区分并不是“随机”参数与“固定”参数之分，因为所有参数都是随机的；它区分的是给独立（通常是平坦或弱信息）先验的效应，与给方差未知的可交换分层先验的效应。当各水平具有**可交换性**（[3.7.6](/3.7.6)，定义 6.3.1）时，第二种选择是合理的。

### 13.1.2. 随机效应在什么情况下出现

- *具有层次结构的观察性研究*：来自不同地点或时间、不同家庭或学校的成组样本。
- *涉及不同空间或时间尺度的设计实验*：对同一单元的重复测量（时间上的**伪重复**），以及嵌套设计或裂区设计（空间上的伪重复）。把这类重复或嵌套的观测当作独立重复会低估不确定性；为单元加入随机效应就能恢复正确的相关结构。

## 13.2. 随机效应模型

**例 13.2.1（海滩的物种丰富度）** RIKZ 数据（Zuur 等，*Mixed Effects Models and Extensions in Ecology with R*，2009）记录了荷兰沿岸各海滩潮间带动物的物种丰富度 $y$。共抽查九处海滩，每处海滩五个样点（$n=45$）。除丰富度外，每个样点还记录了采样站相对于平均海平面的高程 NAP（Normaal Amsterdams Peil），它在 §13.3 中将用作解释变量。

数据有两个层次：海滩内的样点。如果关心的是各海滩的平均丰富度以及海滩之间的变异，模型就是

$$
y_{ij}=\beta_0+u_j+\varepsilon_{ij},\qquad u_j\sim\mathcal{N}(0,\sigma_u^2),\qquad \varepsilon_{ij}\sim\mathcal{N}(0,\sigma_\mathrm{e}^2),
$$
其中 $i$ 表示海滩 $j$ 上的样点，所有各项相互独立。模型有一个*固定部分* $\beta_0$（需要估计的系数）和一个*随机部分* $u_j+\varepsilon_{ij}$（需要估计的参数是方差 $\sigma_u^2$ 与 $\sigma_\mathrm{e}^2$）。随机部分的随机性与单层回归中的误差项相同：$u_j$ 与 $\varepsilon_{ij}$ 可以变动，由某些未测量的过程产生。这就是 [3.8.5](/3.8.5) 的单因素随机效应模型（[定义 5.3.3](/3.8.5#def-5.3.3)）。

*经典拟合。* REML 估计（`lmer(Richness ~ 1 + (1 | Beach))`）为 $\hat\beta_0=5.69$、$\hat\sigma_u=3.24$、$\hat\sigma_\mathrm{e}=3.94$。注意 $\hat\sigma_u^2$ 估计的是总体中海滩之间的方差，而不是样本中这九处海滩之间的方差。

*贝叶斯拟合。* 对两个标准差取半 Cauchy 先验，对 $\beta_0$ 取平坦先验，Stan 中的模型为：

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

四条链各迭代 2000 次（其中预热 1000 次），主要参数的结果为

| | 均值 | 标准差 | 2.5% | 中位数 | 97.5% | $n_{\mathrm{eff}}$ | $\hat R$ |
|---|---|---|---|---|---|---|---|
| $\sigma_\mathrm{e}$ | 4.06 | 0.52 | 3.21 | 4.00 | 5.20 | 2054 | 1.00 |
| $\beta_0$ | 5.67 | 1.24 | 3.14 | 5.70 | 8.11 | 1515 | 1.00 |
| $\sigma_u$（`sigma_tau`） | 3.04 | 1.15 | 1.13 | 2.89 | 5.72 | 1348 | 1.00 |

海滩效应 $u_1,\dots,u_9$ 的后验中位数依次为 $3.58,\ 4.48,\ -1.51,\ -2.22,\ 1.16,\ -1.09,\ -2.28,\ -1.14,\ -0.69$。后验中位数与 REML 估计一致；此外，后验还显示出仅有九处海滩时 $\sigma_u$ 有多么不确定：其 $95\%$ 区间从 $1.1$ 到 $5.7$。

*对例子的再思考。* 专业知识告诉我们 NAP 很重要：海滩上位置较低的样点被淹没的时间更长，物种也更多。利用它有两种极端做法：一是把全部数据合并，做丰富度对 NAP 的一个回归，这忽略了海滩；二是拟合九个彼此独立的回归，每处海滩一个，而每处海滩只有五个点，截距和斜率的估计噪声很大（海滩 2 和 5 的斜率很陡，且很难确定）。§13.3 与 §13.4 的分层模型介于这两个极端之间，正如 [3.7.6](/3.7.6) 中部分合并所做的那样。

## 13.3. 随机截距模型与混合效应模型

### 13.3.1. 随机截距模型

**定义 13.3.1（随机截距模型）** 设观测 $i$ 属于组 $j$，解释变量为 $x_{ij}$，**随机截距模型**是

$$
y_{ij}=\beta_0+\beta_1x_{ij}+\tau_j+\varepsilon_{ij},\qquad\tau_j\sim\mathcal{N}(0,\sigma_\tau^2),\qquad \varepsilon_{ij}\sim\mathcal{N}(0,\sigma_\mathrm{e}^2),
$$
所有各项相互独立。它的固定部分含系数 $\beta_0,\beta_1$，随机部分含方差 $\sigma_\tau^2,\sigma_\mathrm{e}^2$。

它把简单回归模型 $y_i=\beta_0+\beta_1x_i+\varepsilon_i$ 与 §13.2 的随机效应模型结合起来：各组有相同的斜率 $\beta_1$，各有自己的截距 $\beta_0+\tau_j$，这些截距抽自一个正态总体。对海滩数据，REML 估计为 $\hat\beta_0=6.58$、$\hat\beta_1=-2.57$、$\hat\sigma_\tau=2.94$、$\hat\sigma_\mathrm{e}=3.06$：得到九条平行直线，残差标准差比 §13.2 中小得多，因为 NAP 解释了一部分海滩内的变异。

### 13.3.2. 矩阵形式的线性混合模型

本章的所有模型都是**线性混合模型**

$$
\boldsymbol{y}=X\boldsymbol{\beta}+Z\boldsymbol{u}+\boldsymbol{\varepsilon}
$$
的特例，其中 $\boldsymbol{y}$ 是观测响应的 $n$ 维向量；$X$（$n\times p$）与 $Z$（$n\times q$）分别是固定效应与随机效应的已知**设计矩阵**；$\boldsymbol{\beta}$ 是未知的固定效应向量；$\boldsymbol{u}$ 是未知的随机效应向量；$\boldsymbol{\varepsilon}$ 是随机误差向量。对海滩数据的随机截距模型，$\boldsymbol{\beta}=(\beta_0,\beta_1)^{\mathsf T}$，$X$ 由一列 $1$ 和一列 NAP 值组成，$\boldsymbol{u}=(\tau_1,\dots,\tau_9)^{\mathsf T}$，$Z$ 的第 $j$ 列是海滩 $j$ 的示性向量。

通常的假定是
- $\mathbb{E}\boldsymbol{u}=\boldsymbol{0}$，$\mathbb{E}\boldsymbol{\varepsilon}=\boldsymbol{0}$；
- $\operatorname{Cov}(\boldsymbol{u})=G$，$\operatorname{Cov}(\boldsymbol{\varepsilon})=R$，$\operatorname{Cov}(\boldsymbol{u},\boldsymbol{\varepsilon})=O$。

由此得到

$$
\mathbb{E}(\boldsymbol{y}\mid\boldsymbol{\beta},G,R)=X\boldsymbol{\beta},\qquad\operatorname{Cov}(\boldsymbol{y}\mid\boldsymbol{\beta},G,R)=ZGZ^{\mathsf T}+R=\Sigma_y.
$$
常见的附加假定有：$R=\sigma_\mathrm{e}^2I_n$；$G=\operatorname{diag}(\sigma_{\tau_1}^2,\dots,\sigma_{\tau_q}^2)$，当随机变异只有一个来源时则为 $G=\sigma_\tau^2I_q$；以及 $\boldsymbol{u}$ 与 $\boldsymbol{\varepsilon}$ 服从正态分布。因此，把 $\boldsymbol{u}$ 积掉就得到一个误差协方差为结构化矩阵 $\Sigma_y$ 的线性回归，即 [3.7.12](/3.7.12) §12.10.2 的情形。

*另一种写法。* 把固定效应与随机效应拼接成一个向量，

$$
\boldsymbol{y}=\tilde X\tilde{\boldsymbol{\beta}}+\boldsymbol{\varepsilon},\qquad\tilde X=\begin{bmatrix}X&Z\end{bmatrix}\ (n\times(p+q)),\qquad\tilde{\boldsymbol{\beta}}=\begin{bmatrix}\boldsymbol{\beta}\\\boldsymbol{u}\end{bmatrix},
$$
模型就是关于 $\tilde{\boldsymbol{\beta}}$ 的普通线性回归；随机效应的特别之处只在于它们的先验。

### 13.3.3. 贝叶斯表述

假定 $\boldsymbol{y}\mid\tilde{\boldsymbol{\beta}},R\sim\mathcal{N}_n(\tilde X\tilde{\boldsymbol{\beta}},R)$。贝叶斯分析给 $\tilde{\boldsymbol{\beta}}$ 与 $R$ 指定先验分布，并分别处理分量 $\boldsymbol{\beta}$ 与 $\boldsymbol{u}$：

$$
\boldsymbol{\beta}\sim\mathcal{N}_p(\boldsymbol{b},B)\quad\text{与}\quad\boldsymbol{u}\sim\mathcal{N}_q(\boldsymbol{0},G)\qquad\text{相互独立}.
$$
对固定效应，通常取定 $\boldsymbol{b}$ 与 $B$，或使用无信息先验；对随机效应，则给 $G$ 一个先验，即 [3.7.6](/3.7.6) 意义下的**超先验**。

**定义 13.3.2（分层线性模型）** 在线性回归 $\boldsymbol{y}\sim\mathcal{N}_n(X\boldsymbol{\beta}+Z\boldsymbol{u},R)$ 中，若系数 $\boldsymbol{u}$ 具有先验 $\mathcal{N}_q(\boldsymbol{0},G)$，而协方差矩阵 $G$ 本身未知并另有先验，则称之为**分层线性模型**。它也称为混合效应模型或多层模型。

超参数的地位各不相同：固定效应先验的超参数（$\boldsymbol{b},B$）通常不是关心的对象，而随机效应的超参数（$G$）通常是，因为它描述了各组所来自的总体。后验没有闭式表达式，推断靠模拟完成（§13.5）。

**例 13.3.1（海滩丰富度：随机截距）** 随机截距模型的 Stan 代码如下：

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

后验中位数为 $\sigma_\mathrm{e}=3.00$（$95\%$ 区间 $[2.52,3.95]$），$\beta_0=6.46$（$[3.97,8.79]$），$\beta_1=-2.41$（$[-3.54,-1.53]$），$\sigma_\tau=2.98$（$[1.54,5.55]$），与 REML 估计接近；NAP 对丰富度有明显的负效应。这些数值来自一个变体的运行结果，该变体还给标量 $\beta_0$ 和 $\beta_1$ 加了“分层”先验 $\mathcal{N}(\mu_{\beta_0},\sigma_{\beta_0}^2)$ 与 $\mathcal{N}(\mu_{\beta_1},\sigma_{\beta_1}^2)$，其均值未知，尺度取半 Cauchy 先验。这个变体是一个值得认识的错误：只凭一次抽样提供信息的总体分布是无法估计的，其超参数不能由数据识别，抽样器也表现出了这一点（部分参数的 $\hat R$ 高达 $1.12$，有效样本量低于 $100$）。总体分布需要有若干个可交换的成员；标量固定效应应像上面的代码那样取平坦或弱信息先验。

:::

### 13.3.4. 例子：玉米幼苗

**例 13.3.2（幼苗干重）** 研究者比较两种基因型 A 与 B 的玉米幼苗干重（数据来自 D. Nettleton）。每种基因型在四个育苗盘中各播九粒种子；八个盘随机摆放在生长室中。第一株幼苗出土三周后，收获各盘中出土的幼苗，干燥后称重。并非所有种子都出苗：基因型 A 有 $29$ 株幼苗（第 1–4 盘分别为 $5,9,6,9$ 株），基因型 B 有 $27$ 株（第 5–8 盘分别为 $6,7,6,8$ 株），重量从 $6$ 到 $24$（均值 $13.9$）。重量明显按盘聚集。

设 $y_{gts}$ 为基因型 $g=1,2$ 的第 $t=1,\dots,4$ 盘中第 $s=1,\dots,n_{gt}$ 株幼苗的重量。盘是施加基因型的实验单元，幼苗是子样本，因此模型中必须包含盘效应：

$$
y_{gts}=\gamma_g+\tau_{gt}+\varepsilon_{gts},\qquad\tau_{gt}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\tau^2),\qquad \varepsilon_{gts}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\mathrm{e}^2)\ \text{且相互独立}.
$$
关心的量是平均幼苗重量之差 $\gamma_2-\gamma_1$。写成矩阵形式 $\boldsymbol{y}=X\boldsymbol{\beta}+Z\boldsymbol{u}+\boldsymbol{\varepsilon}$，其中 $X$ 有两列，全为 $1$ 的列（系数 $\gamma_1$）与基因型 B 的示性列（系数 $\gamma_2-\gamma_1$）；$Z$ 有八列，即各盘的示性列（系数 $\tau_{11},\tau_{12},\dots,\tau_{24}$）；$\boldsymbol{u}\sim\mathcal{N}_8(\boldsymbol{0},\sigma_\tau^2I)$，并且独立地 $\boldsymbol{\varepsilon}\sim\mathcal{N}_n(\boldsymbol{0},\sigma_\mathrm{e}^2I)$。

假定缺失数据机制（未出苗）是可忽略的。编程时，把幼苗编号为 $s=1,\dots,n$ 较方便，其基因型为 $g[s]\in\{1,2\}$，唯一的盘编号为 $t[s]\in\{1,\dots,8\}$：

$$
y_s=\gamma_{g[s]}+\tau_{t[s]}+\varepsilon_s,\qquad \varepsilon_s\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\mathrm{e}^2),\qquad\tau_t\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\tau^2),
$$
先验为

$$
p(\gamma_1,\gamma_2,\sigma_\mathrm{e},\sigma_\tau)\propto\frac{1}{1+\sigma_\mathrm{e}^2}\boldsymbol{1}\{\sigma_\mathrm{e}>0\}\,\frac{1}{1+\sigma_\tau^2}\boldsymbol{1}\{\sigma_\tau>0\},
$$
即基因型均值取平坦先验，两个标准差取独立的半 Cauchy 先验。差值 $\delta=\gamma_2-\gamma_1$ 在 `generated quantities` 块中计算，使每个后验抽样都附带一个 $\delta$ 的抽样：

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

| | 均值 | 标准差 | 2.5% | 中位数 | 97.5% |
|---|---|---|---|---|---|
| $\gamma_1$ | 15.24 | 1.89 | 11.49 | 15.25 | 19.06 |
| $\gamma_2$ | 11.64 | 1.92 | 7.80 | 11.67 | 15.41 |
| $\sigma_\mathrm{e}$ | 1.90 | 0.19 | 1.57 | 1.88 | 2.32 |
| $\sigma_\tau$ | 3.56 | 1.20 | 2.00 | 3.32 | 6.59 |
| $\delta$ | $-3.60$ | 2.75 | $-9.32$ | $-3.59$ | 1.74 |

（所有 $\hat R=1.00$，有效样本量都超过 $1300$。）盘间标准差大于幼苗间标准差，因此，忽略育苗盘而把 $56$ 株幼苗当作独立重复的比较会严重地过于自信。

*差异的后验概率。* 基因型 B 的平均重量更大的后验概率是

$$
\mathbb{P}(\gamma_2>\gamma_1\mid\boldsymbol{y})=\mathbb{P}(\delta>0\mid\boldsymbol{y})=\mathbb{E}\big[\boldsymbol{1}\{\delta>0\}\bigm|\boldsymbol{y}\big].
$$
若 $\delta^{(1)},\dots,\delta^{(M)}$ 是来自 $p(\delta\mid\boldsymbol{y})$ 的 MCMC 抽样，则由遍历定理

$$
\frac1M\sum_{m=1}^M\boldsymbol{1}\{\delta^{(m)}>0\}\xrightarrow{\text{a.s.}}\mathbb{P}(\gamma_2>\gamma_1\mid\boldsymbol{y}),
$$
并且在 Markov 链中心极限定理的条件下，该估计量近似正态，均值为 $\mathbb{P}(\gamma_2>\gamma_1\mid\boldsymbol{y})=:q$，方差为 $q(1-q)/M_{\mathrm{eff}}$，其中 $M_{\mathrm{eff}}$ 是示性链的**有效样本量**；对独立抽样有 $M_{\mathrm{eff}}=M$。$\delta$ 的 $4000$ 个抽样的直方图大部分质量位于 $0$ 以下，约 $10\%$ 在 $0$ 以上：数据倾向于基因型 A 更重，但只有八个盘，尚不足以确认。

*预测。* 这一结论能推广到两种基因型的其他幼苗吗？设 $\tilde y_A$ 与 $\tilde y_B$ 是种在同一个盘中的基因型 A 与 B 的未来幼苗重量，$\tilde\delta=\tilde y_B-\tilde y_A$。在同一个盘中盘效应相消，若 $\tilde y_A,\tilde y_B$ 在给定 $\gamma_1,\gamma_2,\sigma_\mathrm{e}$ 时独立，则

$$
\tilde\delta\mid\gamma_1,\gamma_2,\sigma_\mathrm{e}\sim\mathcal{N}(\gamma_2-\gamma_1,2\sigma_\mathrm{e}^2),\qquad p(\tilde\delta\mid\boldsymbol{y})=\int\mathcal{N}(\tilde\delta\mid\gamma_2-\gamma_1,2\sigma_\mathrm{e}^2)\,p(\gamma_1,\gamma_2,\sigma_\mathrm{e}\mid\boldsymbol{y})\,\mathrm{d}\gamma_1\,\mathrm{d}\gamma_2\,\mathrm{d}\sigma_\mathrm{e}.
$$
用抽样计算：对每个后验抽样 $m$，抽取 $\tilde\delta^{(m)}\sim\mathcal{N}(\delta^{(m)},2\sigma_\mathrm{e}^{(m)2})$，再用正的 $\tilde\delta^{(m)}$ 所占比例估计 $\mathbb{P}(\tilde y_B>\tilde y_A\mid\boldsymbol{y})$。如果两株幼苗生长在两个新盘中，则各自从总体中得到一个新的盘效应，$\tilde\delta^{(m)}\sim\mathcal{N}\big(\delta^{(m)},2\sigma_\mathrm{e}^{(m)2}+2\sigma_\tau^{(m)2}\big)$：这就是 [3.7.6](/3.7.6) §6.6.6 中已有组与新组的区别。

## 13.4. 随机截距与斜率模型

### 13.4.1. 模型

对海滩数据，合理的做法是认为各海滩在截距和斜率上都是可交换的，并对二者给出联合分布。

**定义 13.4.1（随机截距与斜率模型）** 对组 $b$ 中的观测 $s$，**随机截距与斜率模型**为

$$
y_{bs}\overset{\text{ind}}{\sim}\mathcal{N}(\beta_{b,0}+x_{bs}\beta_{b,1},\sigma^2),\qquad\boldsymbol{\beta}_b=(\beta_{b,0},\beta_{b,1})^{\mathsf T}\overset{\text{iid}}{\sim}\mathcal{N}_2(\boldsymbol{\mu}_\beta,\Sigma_\beta),
$$
其中参数 $\sigma^2$、$\boldsymbol{\mu}_\beta$ 与 $\Sigma_\beta$ 有待估计。

对海滩数据，$y_{bs}$ 是丰富度，$x_{bs}$ 是海滩 $b$ 的样点 $s$ 处的 NAP。残差方差 $\sigma^2$ 为各海滩所共有（§13.4.5 中放宽）。把 $\Sigma_\beta$ 用标准差 $\sigma_{\beta_0},\sigma_{\beta_1}$ 和相关系数 $\rho_{01}$ 表示，REML 估计为 $\hat{\boldsymbol{\mu}}_\beta=(6.59,-2.83)$、$\hat\sigma_{\beta_0}=3.55$、$\hat\sigma_{\beta_1}=1.71$、$\hat\sigma_\mathrm{e}=2.70$、$\hat\rho_{01}=-0.99$。相关系数估计落在边界 $-1$ 处是一个警示信号：只有九组时，数据几乎不提供关于相关系数的信息，REML 把估计放在似然碰巧达到峰值的地方。

相关系数决定了这族直线的样子。当 $\rho>0$ 时，截距大的组斜率也陡，各直线呈扇形散开；当 $\rho<0$ 时，截距大的组斜率小，各直线彼此靠拢；当 $\rho=0$ 时，斜率的变化与截距无关。

![15 个模拟组的回归直线（上）及其截距对斜率的散点（下），总体直线及其系数用黑色表示：简单回归、随机截距模型，以及截距与斜率呈正相关、负相关和零相关的随机截距与斜率模型。](./plots/model_overview.py)

完整的贝叶斯模型还要加上先验

$$
p(\sigma,\boldsymbol{\mu}_\beta,\Sigma_\beta)=p(\sigma)\,p(\boldsymbol{\mu}_\beta)\,p(\Sigma_\beta),\qquad\text{例如}\quad p(\sigma)\propto\frac{1}{1+\sigma^2}\boldsymbol{1}\{\sigma>0\},\quad p(\boldsymbol{\mu}_\beta)\propto1,
$$
问题在于如何给协方差矩阵 $\Sigma_\beta$ 指定先验。

### 13.4.2. 逆 Wishart 先验及其问题

$d\times d$ 协方差矩阵的自然共轭先验是 [3.7.3](/3.7.3)（定义 3.6.1，尺度矩阵的约定）的**逆 Wishart 分布** $\mathrm{Inv}\text{-}W_d(\nu,S)$，其密度为

$$
p(\Sigma)\propto(\det\Sigma)^{-(\nu+d+1)/2}\exp\Big(-\frac12\operatorname{tr}(S\Sigma^{-1})\Big),\qquad\nu>d-1,
$$
$S$ 正定，当 $\nu>d+1$ 时均值为 $\mathbb{E}\Sigma=S/(\nu-d-1)$。Gelman 等人把同一分布记作 $\mathrm{Inv}\text{-}\mathrm{Wishart}_\nu(S^{-1})$。有两个特例很常用：

- 若 $\nu=d+1$ 且 $S$ 为对角阵，则 $\Sigma$ 中每个相关系数的边缘先验都是 $(-1,1)$ 上的均匀分布；
- Jeffreys 先验 $p(\Sigma)\propto(\det\Sigma)^{-(d+1)/2}$ 是 $\nu\to0$、$S\to O$ 的极限。

**命题 13.4.1** 若 $\Sigma\sim\mathrm{Inv}\text{-}W_d(\nu,S)$，则每个对角元服从逆 Gamma 分布

$$
\Sigma_{ii}\sim\mathrm{Inv}\text{-}\Gamma\Big(\frac{\nu-d+1}{2},\frac{S_{ii}}{2}\Big).
$$
特别地，当 $\nu=d+1$、$S=I_d$（相关系数边缘均匀）时，$\Sigma_{ii}\sim\mathrm{Inv}\text{-}\Gamma(1,\frac12)$。

**证明** 逆 Wishart 矩阵的主子矩阵仍服从逆 Wishart 分布：若 $\Sigma\sim\mathrm{Inv}\text{-}W_d(\nu,S)$，$\Sigma_{11}$ 是一个 $k\times k$ 主子块，则 $\Sigma_{11}\sim\mathrm{Inv}\text{-}W_k(\nu-d+k,S_{11})$（这可由 Bartlett 分解得到，或者由 $(\Sigma_{11})^{-1}$ 是 $\Sigma^{-1}\sim W_d(\nu,S^{-1})$ 的一个 Schur 补、其分布为 $W_k(\nu-d+k,S_{11}^{-1})$ 得到）。取 $k=1$，再用 [3.7.3](/3.7.3) 的关系 $\mathrm{Inv}\text{-}W_1(\nu',\psi)=\mathrm{Inv}\text{-}\Gamma(\nu'/2,\psi/2)$，即得结论。$\square$

这暴露出逆 Wishart 先验的问题：

- 尽管相关系数的边缘分布是均匀的，它们在先验中与各方差（$\Sigma$ 的对角元）并不独立：绝对值大的相关系数伴随着大的方差；
- 逆 Gamma 分布在零附近有一个密度极低的区域，当真实方差很小时，会造成向较大值的强烈偏倚；
- 由于上述相依性，这又反过来使相关系数向零收缩。

单独一个自由度参数 $\nu$ 同时控制着所有方差与相关系数的不确定性，因此该先验无法既对相关系数无信息，又允许方差有很宽的不确定范围。

### 13.4.3. 分离标准差与相关系数

补救办法（Barnard、McCulloch 与 Meng，2000）是作分解

$$
\Sigma=\operatorname{diag}(\boldsymbol{\sigma})\,\Omega\,\operatorname{diag}(\boldsymbol{\sigma}),
$$
其中 $\boldsymbol{\sigma}$ 是标准差向量，$\Omega$ 是相关矩阵，再对 $\boldsymbol{\sigma}$ 与 $\Omega$ 分别指定独立的先验。这样标准差可以取任何适合尺度参数的先验，例如 $\sigma_i\overset{\text{iid}}{\sim}\mathrm{Cauchy}^+(0,1)$，相关矩阵则另取自己的先验。$\Omega$ 的标准选择是 [3.7.4](/3.7.4)（定义 4.2.4）的 **LKJ 分布**（Lewandowski、Kurowicka 与 Joe，2009），它是 $d\times d$ 相关矩阵上的分布

$$
p(\Omega)\propto(\det\Omega)^{\eta-1},\qquad\eta>0:
$$

- $\eta=1$ 时，密度在相关矩阵上均匀；
- $\eta>1$ 时，单位矩阵是众数，$\eta$ 越大峰越尖；
- $\eta<1$ 时，密度在单位矩阵处呈低谷。

每个非对角元 $\omega$ 的边缘分布为 $\frac{1+\omega}{2}\sim\mathrm{Beta}\big(\eta-1+\frac d2,\eta-1+\frac d2\big)$。当 $d=2$、$\eta=1$ 时，这是 $(-1,1)$ 上的均匀分布；当 $d$ 较大时，即使 $\eta=1$，单个相关系数也向 $0$ 集中，因为含有许多大相关系数的矩阵不大可能是正定的。

![2 × 2（左）与 5 × 5（右）相关矩阵在 LKJ(η) 先验下单个相关系数的边缘先验密度，形状参数 η 取若干值。](./plots/lkj_marginal.py)

### 13.4.4. 例子：随机截距与斜率下的海滩丰富度

**例 13.4.1** 对 $\sigma$ 以及 $\boldsymbol{\sigma}_\beta$ 中的两个标准差取半 Cauchy 先验，对 $\boldsymbol{\mu}_\beta$ 取平坦先验，并取 $\Omega\sim\mathrm{LKJ}(1)$：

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

| | 中位数 | 2.5% | 97.5% |
|---|---|---|---|
| $\sigma_\mathrm{e}$ | 2.72 | 2.09 | 3.61 |
| $\mu_{\beta_0}$ | 6.69 | 4.14 | 9.10 |
| $\mu_{\beta_1}$ | $-2.72$ | $-4.18$ | $-1.43$ |
| $\sigma_{\beta_0}$ | 3.18 | 1.81 | 5.75 |
| $\sigma_{\beta_1}$ | 1.30 | 0.28 | 3.05 |
| $\rho_{01}$ | $-0.68$ | $-0.98$ | 0.31 |

总体直线与 REML 拟合一致，但 REML 估为 $-0.99$ 的相关系数，其后验中位数为 $-0.68$，$95\%$ 区间延伸到正值：后验如实地表明，九处海滩对它所能说的很少。各海滩的斜率向 $-2.7$ 收缩；最陡的斜率属于海滩 5（中位数 $-4.90$）和海滩 2（$-4.01$），它们恰是截距最大的海滩（$10.4$ 与 $12.2$），这就产生了负相关。在拟合直线中，低 NAP 处丰富度高的海滩，物种数随 NAP 升高下降得最快。

:::

### 13.4.5. 方差随组变化

海滩 2 和 5 的残差比其他海滩大得多。自然的推广是让各组有自己的残差标准差，同样取分层先验：

$$
y_{bs}\overset{\text{ind}}{\sim}\mathcal{N}(\beta_{b,0}+x_{bs}\beta_{b,1},\sigma_b^2),\qquad\boldsymbol{\beta}_b\overset{\text{iid}}{\sim}\mathcal{N}_2(\boldsymbol{\mu}_\beta,\Sigma_\beta),\qquad\sigma_b\overset{\text{iid}}{\sim}\mathrm{LN}(\mu_\sigma,\tau_\sigma^2),
$$
先验为 $p(\mu_\sigma,\tau_\sigma,\boldsymbol{\mu}_\beta,\Sigma_\beta)=p(\mu_\sigma)p(\tau_\sigma)p(\boldsymbol{\mu}_\beta)p(\Sigma_\beta)$，其中 $p(\mu_\sigma)\propto1$，$p(\tau_\sigma)\propto\frac{1}{1+\tau_\sigma^2}\boldsymbol{1}\{\tau_\sigma>0\}$，$p(\boldsymbol{\mu}_\beta)\propto1$，$\Sigma_\beta$ 的先验同前。这里 $\mu_\sigma$ 与 $\tau_\sigma$ 是 $\log\sigma_b$ 的均值与标准差。

**例 13.4.2** 对海滩数据，九个残差标准差的后验中位数为 $1.84,\ 4.67,\ 1.02,\ 0.58,\ 6.24,\ 0.85,\ 0.84,\ 1.17,\ 3.27$，$\tau_\sigma=0.95$（$[0.54,1.82]$）：各海滩的残差变异确实不同，海滩 5 与海滩 4 之间相差约十倍。其他参数也有明显变化：

| | 公共 $\sigma$ | 变化的 $\sigma_b$ |
|---|---|---|
| $\mu_{\beta_0}$ | 6.69 $[4.14,9.10]$ | 5.72 $[3.53,8.29]$ |
| $\mu_{\beta_1}$ | $-2.72$ $[-4.18,-1.43]$ | $-1.60$ $[-2.45,-1.07]$ |
| $\sigma_{\beta_0}$ | 3.18 $[1.81,5.75]$ | 2.74 $[0.69,5.27]$ |
| $\sigma_{\beta_1}$ | 1.30 $[0.28,3.05]$ | 0.29 $[0.05,1.11]$ |
| $\rho_{01}$ | $-0.68$ $[-0.98,0.31]$ | $-0.29$ $[-0.98,0.90]$ |

在公共残差方差下，噪声大的海滩 2 和 5 被拟合得和安静的海滩一样紧，它们陡峭的斜率造成了表面上的斜率差异和负相关。当它们有自己的较大 $\sigma_b$ 时，其观测的权重变小；斜率的标准差降到 $0.29$，九个斜率的中位数都落在 $-1.70$ 到 $-1.41$ 之间，相关系数基本上无法确定。关于海滩之间变异的结论依赖于残差方差的模型，因此这一模型应当接受检验（[3.7.7](/3.7.7)）和比较（[3.7.8](/3.7.8)）。

:::

## 13.5. 关于模拟计算

### 13.5.1. 为什么要分层？

回顾 [3.7.6](/3.7.6) 的正态分层模型

$$
y_{ij}\mid\theta,\sigma^2\sim\mathcal{N}(\theta_j,\sigma^2),\qquad\theta_j\mid\mu,\tau^2\sim\mathcal{N}(\mu,\tau^2).
$$
把 $\theta_j$ 积掉，得到等价模型 $\boldsymbol{y}\mid\mu,\Sigma_y\sim\mathcal{N}(\mu\boldsymbol{1},\Sigma_y)$，其中

$$
\operatorname{Var}(y_i)=\sigma^2+\tau^2,\qquad\operatorname{Cov}(y_{i_1},y_{i_2})=\begin{cases}\rho(\sigma^2+\tau^2),&i_1,i_2\text{ 同组},\\0,&\text{其他},\end{cases}\qquad\rho=\frac{\tau^2}{\sigma^2+\tau^2}.
$$
在这一框架下，$\rho$ 就是**组内相关系数**（[3.8.5，定义 5.3.4](/3.8.5#def-5.3.4)）。在大小为四的组内，$\Sigma_y$ 是 [3.7.12](/3.7.12) §12.10.2 的等相关（复合对称）结构

$$
(\sigma^2+\tau^2)\begin{bmatrix}1&\rho&\rho&\rho\\\rho&1&\rho&\rho\\\rho&\rho&1&\rho\\\rho&\rho&\rho&1\end{bmatrix}.
$$
因此，同一个模型既可以写成带参数化误差协方差的回归，也可以写成分层模型。通常更偏爱分层形式：它更容易表述、理解和推广（到更多层次、变化的斜率、非正态数据），并且常常使模拟更简单，因为所有条件分布都很简单。把组效应作为额外的未知量引入，是辅助变量思想的一个实例，数据扩充背后也是同一思想。

### 13.5.2. 分层线性模型的拟合

这类模型没有精确的分布结果，需要用 Monte Carlo 方法。通常的做法是某种形式的 **Gibbs 抽样**，在回归参数 $\tilde{\boldsymbol{\beta}}=(\boldsymbol{\beta}^{\mathsf T},\boldsymbol{u}^{\mathsf T})^{\mathsf T}$ 与方差参数之间循环（[3.7.10](/3.7.10)）。给定方差时，$\tilde{\boldsymbol{\beta}}$ 的条件后验是正态的（[3.7.12](/3.7.12) 的定理 12.3.1，先验协方差为 $\operatorname{diag}(B,G)$），抽取它有几种办法。

| 策略 | 抽取什么 | 优缺点 |
|---|---|---|
| 整体 Gibbs | 在给定 $\boldsymbol{y}$ 与方差的条件下，联合抽取整个 $\tilde{\boldsymbol{\beta}}$ | 理论上简单；问题规模大时维数 $p+q$ 极大，每次抽样代价高昂 |
| 逐个 Gibbs | 逐一抽取每个系数 | 每次抽样代价低，但当系数后验相关时链混合缓慢 |
| 分块 Gibbs | 分块抽取系数（例如先抽 $\boldsymbol{\beta}$，再抽各组的随机效应） | 即**分块 Gibbs 抽样**：避免了维数问题，混合比逐个 Gibbs 快 |

方差参数同样需要小心对待。在模型

$$
y_j\sim\mathcal{N}(\theta_j,\sigma_j^2),\qquad\theta_j\sim\mathcal{N}(\mu,\tau^2),\qquad j=1,\dots,J,
$$
中，当 $\tau$ 接近零时 Gibbs 抽样可能陷住：给定较小的 $\tau$，抽出的 $\theta_j$ 靠近 $\mu$；给定彼此靠近的 $\theta_j$，抽出的 $\tau$ 又很小。链要很久才能离开这一区域。

**定义 13.5.1（非中心化参数化）** 正态分层模型的**非中心化参数化**把组参数写成 $\theta_j=\mu+\tau\eta_j$：

$$
y_j\sim\mathcal{N}(\mu+\tau\eta_j,\sigma_j^2),\qquad\eta_j\overset{\text{iid}}{\sim}\mathcal{N}(0,1),\qquad j=1,\dots,J.
$$

模型没有变，但 $\eta_j$ 在先验中与 $\tau$ 独立，因此当各 $\theta_j$ 靠近时，$\tau$ 的条件分布不再塌缩；抽样器能在 $\tau$ 的小值区域自由移动。当数据对每一组提供的信息较弱（$\sigma_j$ 相对于 $\tau$ 较大）时，非中心化形式效果较好；信息较强时则中心化形式较好。Stan 中的哈密顿蒙特卡洛同样从中受益，因为 $(\theta,\log\tau)$ 的中心化后验呈漏斗形，很难探索。另一种相关但不同的手段由 Liu、Rubin 与 Wu（1998）提出，称为参数扩展（parameter expansion）：添加一个冗余的乘性参数，$\theta_j=\mu+\alpha\xi_j$，$\xi_j\sim\mathcal{N}(0,\tau_\xi^2)$，于是 $\tau=\lvert\alpha\rvert\tau_\xi$ 可识别，而 $\alpha$ 与 $\tau_\xi$ 各自不可识别；扩展模型中的 Gibbs 抽样一次性对所有组更新 $\alpha$，混合快得多，这一冗余参数化还引出了 $\tau$ 的半 $t$ 先验族。

## 13.6. 基于 Gauss 过程的非参数回归

### 13.6.1. Gauss 过程

许多应用中，我们希望探索响应与连续特征向量之间超出线性的关系，

$$
y=f(\boldsymbol{x})+\varepsilon,\qquad\varepsilon\sim\mathcal{N}(0,\sigma^2),
$$
这就是**非参数回归**（[3.6.14](/3.6.14)）。从贝叶斯观点看，我们需要在所有“合理”函数 $f$ 构成的空间上指定先验分布。Gauss 过程先验是其中特别吸引人的一种。

**定义 13.6.1（Gauss 过程）** 称 $\mathbb{R}^p$ 上的随机函数 $f(\boldsymbol{x})$ 是均值为 $0$、协方差核为 $K$ 的 **Gauss 过程**，记作 $f\sim\mathrm{GP}(0,K)$，如果对任意有限个点 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_n\in\mathbb{R}^p$ 有

$$
\big(f(\boldsymbol{x}_1),\dots,f(\boldsymbol{x}_n)\big)^{\mathsf T}\sim\mathcal{N}_n(\boldsymbol{0},K_n),\qquad(K_n)_{ij}=K(\boldsymbol{x}_i,\boldsymbol{x}_j).
$$

要使它定义一个分布，每个 $K_n$ 必须半正定，即 $K$ 必须是**正定核**（[3.4.6，定义 6.3.1](/3.4.6#def-6.3.1)），它对称，且对某个特征映射 $\phi$ 有 $K(\boldsymbol{x},\boldsymbol{x}')=\langle\phi(\boldsymbol{x}),\phi(\boldsymbol{x}')\rangle$。核刻画了两个输入的相似程度：$K(\boldsymbol{x},\boldsymbol{x}')$ 大的点，函数值强相关。例如 $\phi(x_1,x_2)=(x_1^2,x_2^2,\sqrt2x_1x_2)^{\mathsf T}$ 给出 $K(\boldsymbol{x},\boldsymbol{x}')=(\boldsymbol{x}^{\mathsf T}\boldsymbol{x}')^2$。常用的核如下（$\gamma>0$）：

| 核 | $K(\boldsymbol{x},\boldsymbol{x}')$ |
|---|---|
| 多项式核 | $(1+\boldsymbol{x}^{\mathsf T}\boldsymbol{x}')^d$ |
| Gauss 核 | $\exp(-\gamma\|\boldsymbol{x}-\boldsymbol{x}'\|^2)$ |
| Ornstein–Uhlenbeck 核 | $\exp(-\gamma\|\boldsymbol{x}-\boldsymbol{x}'\|)$ |
| 有理二次核 | $(1+\gamma\|\boldsymbol{x}-\boldsymbol{x}'\|^2)^{-\alpha}$，$\alpha>0$ |

后三种核满足 $K(\boldsymbol{x},\boldsymbol{x})=1$，因此 $K_n$ 是相关矩阵。参数 $\gamma$ 决定长度尺度：$\gamma$ 大时，邻近的函数值几乎独立，样本路径粗糙；$\gamma$ 小时，路径光滑。Gauss 核给出无穷次可微的路径，Ornstein–Uhlenbeck 核给出连续但处处不可微的路径（一维时即平稳的 Ornstein–Uhlenbeck 过程）。

### 13.6.2. 核回归模型

假定 $K(\boldsymbol{x},\boldsymbol{x})=1$，且

$$
y=\beta_1f(\boldsymbol{x})+\varepsilon,\qquad f\sim\mathrm{GP}(0,K),\qquad\varepsilon\sim\mathcal{N}(0,\sigma^2),
$$
这样 $\beta_1$ 是信号的振幅，$\sigma$ 是噪声水平。记 $\boldsymbol{f}=(f(\boldsymbol{x}_1),\dots,f(\boldsymbol{x}_n))^{\mathsf T}$，则

$$
\boldsymbol{f}\sim\mathcal{N}_n(\boldsymbol{0},K_n),\qquad\boldsymbol{y}\mid\boldsymbol{f},\beta_1,\sigma^2\sim\mathcal{N}_n(\beta_1\boldsymbol{f},\sigma^2I_n),
$$
并给 $(\beta_1,\sigma^2)$ 取均值为 $0$ 的正态–逆 $\chi^2$ 先验，即 $\sigma^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_0,s_0^2)$，$\beta_1\mid\sigma^2\sim\mathcal{N}(0,\sigma^2/\kappa_0)$。给定 $\beta_1$ 与 $\sigma^2$，向量 $(\boldsymbol{f},\boldsymbol{y})$ 联合正态，

$$
\begin{bmatrix}\boldsymbol{f}\\\boldsymbol{y}\end{bmatrix}\Bigm|\beta_1,\sigma^2\sim\mathcal{N}_{2n}\left(\boldsymbol{0},\begin{bmatrix}K_n&\beta_1K_n\\\beta_1K_n&\sigma^2I_n+\beta_1^2K_n\end{bmatrix}\right),
$$
由此得到简单的边缘分布

$$
\boldsymbol{y}\mid\beta_1,\sigma^2\sim\mathcal{N}_n(\boldsymbol{0},\sigma^2I_n+\beta_1^2K_n).
$$
这是 §13.3 意义下的分层线性模型：$\boldsymbol{f}$ 充当随机效应，每个观测自成一“组”，组间的相关性由核给出。

### 13.6.3. 推断

*方法 1。* 直接用边际似然。由边缘分布，

$$
\log p(\boldsymbol{y}\mid\beta_1,\sigma^2)=-\frac12\boldsymbol{y}^{\mathsf T}(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y}-\frac12\log\det(\sigma^2I_n+\beta_1^2K_n)-\frac n2\log(2\pi).
$$
作分解 $K_n=UDU^{\mathsf T}$，其中 $U$ 正交，$D=\operatorname{diag}(d_1,\dots,d_n)$，并记 $\tilde{\boldsymbol{y}}=U^{\mathsf T}\boldsymbol{y}$。由于 $\sigma^2I_n+\beta_1^2K_n=U(\sigma^2I_n+\beta_1^2D)U^{\mathsf T}$，

$$
\log p(\boldsymbol{y}\mid\beta_1,\sigma^2)=-\frac12\sum_{i=1}^n\frac{\tilde y_i^2}{\sigma^2+\beta_1^2d_i}-\frac12\sum_{i=1}^n\log(\sigma^2+\beta_1^2d_i)-\frac n2\log(2\pi).
$$
一次特征分解耗费 $O(n^3)$，此后每次求值只需 $O(n)$，因此二维后验 $p(\beta_1,\sigma^2\mid\boldsymbol{y})\propto p(\beta_1,\sigma^2)p(\boldsymbol{y}\mid\beta_1,\sigma^2)$ 可以在格点上计算，或用 Metropolis–Hastings 抽样；$\gamma$ 这样的核参数可以作为第三维加入，每个取值需要重新分解一次。

*方法 2。* 带 $\boldsymbol{f}$ 的 Gibbs 抽样。把 $\boldsymbol{f}$ 保留为未知量，在两个条件分布之间交替抽样。给定 $\boldsymbol{f}$，$\boldsymbol{y}$ 的模型是以 $\boldsymbol{f}$ 为唯一协变量的过原点回归，

$$
p(\beta_1,\sigma^2\mid\boldsymbol{y},\boldsymbol{f})\propto(\sigma^2)^{-(n+1+\nu_0)/2-1}\exp\Big(-\frac{\beta_1^2(\|\boldsymbol{f}\|^2+\kappa_0)-2\beta_1\boldsymbol{y}^{\mathsf T}\boldsymbol{f}+\|\boldsymbol{y}\|^2+\nu_0s_0^2}{2\sigma^2}\Big),
$$
对 $\beta_1$ 配方（即 [3.7.12](/3.7.12) 的定理 12.3.1 取 $k=1$）得

$$
\sigma^2\mid\boldsymbol{y},\boldsymbol{f}\sim\mathrm{Inv}\text{-}\chi^2(\nu_n,s_n^2),\quad\nu_n=\nu_0+n,\quad\nu_ns_n^2=\nu_0s_0^2+\|\boldsymbol{y}\|^2-\frac{(\boldsymbol{y}^{\mathsf T}\boldsymbol{f})^2}{\|\boldsymbol{f}\|^2+\kappa_0};\qquad\beta_1\mid\sigma^2,\boldsymbol{y},\boldsymbol{f}\sim\mathcal{N}\Big(\frac{\boldsymbol{y}^{\mathsf T}\boldsymbol{f}}{\|\boldsymbol{f}\|^2+\kappa_0},\frac{\sigma^2}{\|\boldsymbol{f}\|^2+\kappa_0}\Big).
$$
给定 $(\beta_1,\sigma^2)$，对 $(\boldsymbol{f},\boldsymbol{y})$ 的联合正态分布取条件（[3.4.2](/3.4.2)）得

$$
\boldsymbol{f}\mid\boldsymbol{y},\beta_1,\sigma^2\sim\mathcal{N}_n(\hat{\boldsymbol{f}},V_n),\qquad\hat{\boldsymbol{f}}=\beta_1K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y},\qquad V_n=K_n-\beta_1^2K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}K_n.
$$
这是一个两块的 Gibbs 抽样；方法 1 是它的折叠版本，即把 $\boldsymbol{f}$ 积掉。

### 13.6.4. 预测

对新的特征向量 $\boldsymbol{x}_{\mathrm{new}}$，我们想知道 $f_{\mathrm{new}}=f(\boldsymbol{x}_{\mathrm{new}})$。记 $\boldsymbol{k}=K(\boldsymbol{x}_{\mathrm{new}},X)=\big(K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_1),\dots,K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_n)\big)^{\mathsf T}$。由 Gauss 过程假定，$(\boldsymbol{f},f_{\mathrm{new}})$ 是均值为 $\boldsymbol{0}$、协方差为 $\begin{bmatrix}K_n&\boldsymbol{k}\\\boldsymbol{k}^{\mathsf T}&K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})\end{bmatrix}$ 的正态向量，类似地

$$
\begin{bmatrix}\boldsymbol{y}\\f_{\mathrm{new}}\end{bmatrix}\Bigm|\beta_1,\sigma^2\sim\mathcal{N}_{n+1}\left(\boldsymbol{0},\begin{bmatrix}\sigma^2I_n+\beta_1^2K_n&\beta_1\boldsymbol{k}\\\beta_1\boldsymbol{k}^{\mathsf T}&K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})\end{bmatrix}\right).
$$
平方误差损失下的最优预测是条件均值，

$$
\hat f_{\mathrm{new}}(\beta_1,\sigma^2)=\mathbb{E}(f_{\mathrm{new}}\mid\boldsymbol{y},\beta_1,\sigma^2)=\mathbb{E}\big[\mathbb{E}(f_{\mathrm{new}}\mid\boldsymbol{f})\bigm|\boldsymbol{y},\beta_1,\sigma^2\big]=\beta_1\boldsymbol{k}^{\mathsf T}(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y},
$$
条件方差为 $K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})-\beta_1^2\boldsymbol{k}^{\mathsf T}(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{k}$。预测的平均响应是 $\beta_1\hat f_{\mathrm{new}}$，它是观测值的加权和，权重由 $\boldsymbol{x}_{\mathrm{new}}$ 与各观测输入的相似程度决定。对 $(\beta_1,\sigma^2)$ 的后验取平均（用方法 1 或方法 2）就得到完全贝叶斯预测。

![Gauss 核的 Gauss 过程回归。左：三种长度尺度 γ 下来自先验的抽样路径。中：30 个模拟观测、β₁f 的后验均值及 95% 逐点带，其中 (β₁, σ) 在 γ = 2 处使方法 1 的边际似然达到最大。右：粗糙得多（γ = 50）与光滑得多（γ = 0.05）的核给出的后验均值。](./plots/gp_regression.py)

### 13.6.5. 理解

核度量两点 $\boldsymbol{x}$ 与 $\boldsymbol{x}'$ 的相似（或接近）程度，预测则对观测值取平均，相似输入的权重较大。因此，基于核的回归可以看作最近邻方法和**核回归**（[3.6.14](/3.6.14)）的推广，只是权重由概率模型导出，而非人为选定。反过来，贝叶斯线性回归是具有特定核的 Gauss 过程。

**命题 13.6.1（权重空间与函数空间）** 比较

- 模型 A：$\boldsymbol{y}=X\boldsymbol{\beta}+\boldsymbol{\varepsilon}$，$\boldsymbol{\varepsilon}\sim\mathcal{N}_n(\boldsymbol{0},\sigma^2I_n)$，$\boldsymbol{\beta}\sim\mathcal{N}_p(\boldsymbol{0},\Sigma)$；
- 模型 B：$y=f(\boldsymbol{x})+\varepsilon$，$\boldsymbol{\varepsilon}\sim\mathcal{N}_n(\boldsymbol{0},\sigma^2I_n)$，$f\sim\mathrm{GP}(0,K)$，其中 $K(\boldsymbol{x},\boldsymbol{x}')=\boldsymbol{x}^{\mathsf T}\Sigma\boldsymbol{x}'$。

给定 $\sigma^2$，两个模型等价：
1. 先验：在输入 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_n$ 处，模型 A 中 $X\boldsymbol{\beta}$ 的先验等于模型 B 中 $\boldsymbol{f}$ 的先验；
2. 边际似然：两个模型中 $\boldsymbol{y}$ 有相同的边缘分布；
3. 预测：对新输入 $\boldsymbol{x}_{\mathrm{new}}$，模型 A 中给定 $\boldsymbol{y},X,\sigma^2$ 时 $\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\boldsymbol{\beta}$ 的条件后验分布等于模型 B 中 $f(\boldsymbol{x}_{\mathrm{new}})$ 的条件后验分布。

**证明** 1. $X\boldsymbol{\beta}\sim\mathcal{N}_n(\boldsymbol{0},X\Sigma X^{\mathsf T})$，且 $(X\Sigma X^{\mathsf T})_{ij}=\boldsymbol{x}_i^{\mathsf T}\Sigma\boldsymbol{x}_j=K(\boldsymbol{x}_i,\boldsymbol{x}_j)$，故 $X\Sigma X^{\mathsf T}=K_n$。2. 两个模型中都有 $\boldsymbol{y}\sim\mathcal{N}_n(\boldsymbol{0},K_n+\sigma^2I_n)$。3. 更一般地，模型 A 中 $(X\boldsymbol{\beta},\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\boldsymbol{\beta},\boldsymbol{y})$ 的联合分布等于模型 B 中 $(\boldsymbol{f},f(\boldsymbol{x}_{\mathrm{new}}),\boldsymbol{y})$ 的联合分布，因为二者都是零均值正态分布，且协方差一致：$\operatorname{Cov}(\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\boldsymbol{\beta},\boldsymbol{y})=\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\Sigma X^{\mathsf T}=\boldsymbol{k}^{\mathsf T}$，$\operatorname{Var}(\boldsymbol{x}_{\mathrm{new}}^{\mathsf T}\boldsymbol{\beta})=K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})$。于是给定 $\boldsymbol{y}$ 的条件分布也一致，都是 $\mathcal{N}\big(\boldsymbol{k}^{\mathsf T}(K_n+\sigma^2I_n)^{-1}\boldsymbol{y},\,K(\boldsymbol{x}_{\mathrm{new}},\boldsymbol{x}_{\mathrm{new}})-\boldsymbol{k}^{\mathsf T}(K_n+\sigma^2I_n)^{-1}\boldsymbol{k}\big)$。$\square$

在模型 A 中，人们在权重 $\boldsymbol{\beta}$ 的空间里思考；在模型 B 中，则在函数空间里思考。函数空间的观点只需要核，从不需要特征：把 $\boldsymbol{x}^{\mathsf T}\Sigma\boldsymbol{x}'$ 换成 Gauss 核，相当于在无穷多个特征上做贝叶斯线性回归，代价是矩阵计算的规模由 $p\times p$ 变为 $n\times n$（**核技巧**，[3.4.6](/3.4.6)）。

## 13.7. 作为分层线性模型的方差分析

### 13.7.1. 单因素方差分析

许多分层线性模型就是方差分析模型。这并不奇怪，因为任何方差分析模型都可以写成预测变量全为指示变量的回归模型（[3.3.13](/3.3.13)）。于是系数分成若干批，对应研究中的各个因子。单因素设计

$$
y_{ij}\overset{\text{ind}}{\sim}\mathcal{N}(\beta_0+u_j,\sigma^2)
$$
只有一批系数，即主效应 $u_j$。给它们先验 $u_j\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_u^2)$，就得到 §13.2 的随机效应模型，它有两层方差：类间（$\sigma_u$）与类内（$\sigma$）。它对海滩数据的贝叶斯拟合即例 13.2.1。

### 13.7.2. 双因素方差分析

考虑带交互作用的双因素设计，

$$
y_{ijk}\overset{\text{ind}}{\sim}\mathcal{N}\big(\mu+\phi_i+\theta_j+(\phi\theta)_{ij},\sigma^2\big),
$$
见 [3.3.14](/3.3.14) 和 [3.8.6](/3.8.6)。现在有三批系数：主效应 $\phi_i$、主效应 $\theta_j$，以及交互作用 $(\phi\theta)_{ij}$。常见的做法是给每一批单独指定可交换先验，

$$
\phi_i\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\phi^2),\qquad\theta_j\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_\theta^2),\qquad(\phi\theta)_{ij}\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma_{\phi\theta}^2),
$$
对方差参数，可取共轭超先验

$$
\sigma_\phi^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_\phi,\sigma_{0\phi}^2),\qquad\sigma_\theta^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_\theta,\sigma_{0\theta}^2),\qquad\sigma_{\phi\theta}^2\sim\mathrm{Inv}\text{-}\chi^2(\nu_{\phi\theta},\sigma_{0\phi\theta}^2),
$$
也可对标准差取无信息（或弱信息，例如半 Cauchy）先验。每一批的标准差概括了相应变异来源的重要性，它是**方差分析表**中一行的贝叶斯对应物；水平数少的那一批，其标准差难以确定，部分合并会把这一点考虑在内。

**例 13.7.1（海滩丰富度：双因素）** 为演示双因素分析，从 RIKZ 数据中去掉一处海滩，把其余八处海滩人为地重新编为四个“海滩”水平（代表环境相近的海滩），与暴露程度的两个水平交叉；八个单元格各含一处海滩的五个样点（$n=40$）。数据提示海滩和暴露程度都有效应，我们要问是否存在交互作用。经典分析为：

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

对三批系数分别设置标准差的 Stan 分层模型给出如下后验摘要

| | 均值 | 中位数 | 2.5% | 97.5% |
|---|---|---|---|---|
| $\sigma$ | 3.86 | 3.81 | 3.01 | 4.91 |
| $\sigma_\phi$（暴露程度） | 2.27 | 1.72 | 0.15 | 7.99 |
| $\sigma_\theta$（海滩） | 0.97 | 0.72 | 0.07 | 3.42 |
| $\sigma_{\phi\theta}$（交互作用） | 1.29 | 1.06 | 0.13 | 3.78 |

暴露程度效应为 $\phi_1=1.18$、$\phi_2=-1.14$（后验均值），海滩效应在 $-0.40$ 到 $0.58$ 之间，交互作用在 $-0.52$ 到 $1.55$ 之间。残差标准差与 $\sqrt{13.86}=3.72$ 一致。各批标准差的大小次序是暴露程度高于交互作用和海滩，与均方的次序相符，但区间很宽：暴露程度只有两个水平，因此其超总体标准差几乎无法确定（从 $0.15$ 到 $8$），尽管在经典检验中两个暴露水平之间的差异明显非零。效应本身向零收缩，其中海滩效应和交互作用收缩得很强，这正是对估计方差较小的批次做部分合并应有的结果。

:::

## 小结

- 固定效应与随机效应（定义 13.1.1）：带信息、各有自己参数的水平，对比从总体中抽出的可交换水平；随机效应出现在层次化的观察数据以及重复测量、嵌套或裂区设计中（伪重复）。
- 分组数据的模型，由简到繁：

| 模型 | 方程 | 组层面先验 |
|---|---|---|
| 随机效应（§13.2） | $y_{ij}=\beta_0+u_j+\varepsilon_{ij}$ | $u_j\sim\mathcal{N}(0,\sigma_u^2)$ |
| 随机截距（定义 13.3.1） | $y_{ij}=\beta_0+\beta_1x_{ij}+\tau_j+\varepsilon_{ij}$ | $\tau_j\sim\mathcal{N}(0,\sigma_\tau^2)$ |
| 随机截距与斜率（定义 13.4.1） | $y_{bs}\sim\mathcal{N}(\beta_{b,0}+x_{bs}\beta_{b,1},\sigma^2)$ | $\boldsymbol{\beta}_b\sim\mathcal{N}_2(\boldsymbol{\mu}_\beta,\Sigma_\beta)$ |
| 方差随组变化（§13.4.5） | 同上，方差为 $\sigma_b^2$ | 另加 $\sigma_b\sim\mathrm{LN}(\mu_\sigma,\tau_\sigma^2)$ |
| 一般形式（定义 13.3.2） | $\boldsymbol{y}=X\boldsymbol{\beta}+Z\boldsymbol{u}+\boldsymbol{\varepsilon}$ | $\boldsymbol{u}\sim\mathcal{N}_q(\boldsymbol{0},G)$，$G$ 另有先验 |

- 边缘地 $\operatorname{Cov}(\boldsymbol{y})=ZGZ^{\mathsf T}+R$；只有一个随机因子时，组内等相关，组内相关系数 $\rho=\tau^2/(\sigma^2+\tau^2)$（§13.5.1）。
- 用模拟作推断：$\mathbb{P}(\gamma_2>\gamma_1\mid\boldsymbol{y})$ 这样的后验概率是示性量的平均，Monte Carlo 方差为 $q(1-q)/M_{\mathrm{eff}}$；对已有组的预测沿用其效应，对新组的预测则抽取新效应（例 13.3.2）。
- 协方差先验：逆 Wishart 分布的方差边缘上服从逆 Gamma 分布（命题 13.4.1），且与相关系数相依；应分解为 $\Sigma=\operatorname{diag}(\boldsymbol{\sigma})\Omega\operatorname{diag}(\boldsymbol{\sigma})$，取半 Cauchy 的 $\sigma_i$ 与 $\Omega\sim\mathrm{LKJ}(\eta)$。
- 计算：回归系数用分块 Gibbs；用非中心化参数化 $\theta_j=\mu+\tau\eta_j$（定义 13.5.1）和参数扩展应对链在 $\tau\approx0$ 处的停滞。
- Gauss 过程回归（定义 13.6.1）：$\boldsymbol{y}\mid\beta_1,\sigma^2\sim\mathcal{N}_n(\boldsymbol{0},\sigma^2I_n+\beta_1^2K_n)$；通过 $K_n=UDU^{\mathsf T}$ 计算边际似然，或带 $\boldsymbol{f}$ 做 Gibbs 抽样；预测为 $\beta_1\boldsymbol{k}^{\mathsf T}(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y}$；贝叶斯线性回归就是核为 $\boldsymbol{x}^{\mathsf T}\Sigma\boldsymbol{x}'$ 的 GP（命题 13.6.1）。
- 方差分析模型是分层线性模型，每一批效应取一个可交换先验；各批的标准差取代了方差分析表中的各行（§13.7）。

## 思考题

1. 证明：在随机截距模型中，给定 $x$ 时，同组两个观测的相关系数为 $\sigma_\tau^2/(\sigma_\tau^2+\sigma_\mathrm{e}^2)$，不同组的观测不相关。用海滩数据的 REML 估计计算它。

   **答** 对 $i\ne i'$，$\operatorname{Cov}(y_{ij},y_{i'j})=\operatorname{Cov}(\tau_j+\varepsilon_{ij},\tau_j+\varepsilon_{i'j})=\sigma_\tau^2$，且 $\operatorname{Var}(y_{ij})=\sigma_\tau^2+\sigma_\mathrm{e}^2$；对不同的组，所有项都独立。代入 $\hat\sigma_\tau=2.94$、$\hat\sigma_\mathrm{e}=3.06$：$\rho=8.64/(8.64+9.36)=0.48$，即在扣除 NAP 之后，丰富度的残差方差约有一半来自海滩之间。
2. 在幼苗例子中，为什么忽略育苗盘、直接把重量对基因型作回归会产生误导？在基因型比较中，哪个量充当样本量？

   **答** 基因型是分配给育苗盘的，因此实验单元是八个盘，幼苗是子样本（伪重复）。忽略盘就等于把 $56$ 株相关的幼苗当作独立的：残差方差约为 $\sigma_\mathrm{e}^2+\sigma_\tau^2\approx1.9^2+3.3^2\approx14.5$，再除以每种基因型约 $28$ 株幼苗，得到 $\delta$ 的标准误约为 $\sqrt{14.5\,(1/29+1/27)}\approx1.0$。在正确的模型中，盘方差以 $\sigma_\tau^2/4$（四个盘）而不是 $\sigma_\tau^2/28$ 进入每个基因型均值的方差，于是 $\operatorname{Var}(\hat\delta)\approx2(3.3^2/4+1.9^2/28)\approx5.7$，标准差约 $2.4$，而后验标准差 $2.75$ 还加上了关于 $\sigma_\tau$ 的不确定性。比较基因型时，有效样本量是每种基因型约四个盘，而不是 $28$ 株幼苗。
3. 若有 $M=4000$ 个实际独立的抽样，估得 $\mathbb{P}(\delta>0\mid\boldsymbol{y})=0.10$，Monte Carlo 标准误是多少？对相关的 MCMC 抽样有什么变化？

   **答** $\sqrt{0.1\times0.9/4000}=0.0047$。对 Markov 链，$\boldsymbol{1}\{\delta^{(m)}>0\}$ 平均值的方差是 $q(1-q)/M_{\mathrm{eff}}$，其中 $M_{\mathrm{eff}}=M/(1+2\sum_{t\ge1}\rho_t)$ 是示性链的有效样本量（[3.7.11](/3.7.11)）；正自相关会增大标准误。
4. 对同一盘中的两株幼苗，用后验中位数 $\delta=-3.6$ 与 $\sigma_\mathrm{e}=1.9$ 并忽略参数不确定性，近似预测 $\mathbb{P}(\tilde y_B>\tilde y_A\mid\boldsymbol{y})$；再定性说明 $\delta$ 的不确定性如何改变答案，以及两株幼苗分别在两个新盘中时会怎样。

   **答** $\tilde\delta\sim\mathcal{N}(-3.6,2\times1.9^2)$，标准差 $2.69$，故 $\mathbb{P}(\tilde\delta>0)\approx\Phi(-3.6/2.69)=\Phi(-1.34)=0.09$。对 $\delta$ 的后验（标准差 $2.75$）取平均使预测分布的标准差扩大到约 $\sqrt{2.69^2+2.75^2}\approx3.8$，概率大致为 $\Phi(-0.94)\approx0.17$。在两个新盘中时，方差再增加 $2\sigma_\tau^2\approx2\times3.3^2$，预测标准差约为 $6.0$，概率升至约 $\Phi(-0.6)\approx0.27$：尽管均值偏向 A，单株 B 幼苗仍常常比 A 重。
5. 证明 $\nu=d+1$、$S=I_d$ 的逆 Wishart 先验对小方差给予的概率质量很少：计算 $\mathbb{P}(\Sigma_{11}<0.1)$。

   **答** 由命题 13.4.1，$\Sigma_{11}\sim\mathrm{Inv}\text{-}\Gamma(1,\frac12)$，故 $1/\Sigma_{11}\sim\Gamma(1,\frac12)=\mathrm{Exp}(\frac12)$（速率 $\frac12$）。于是 $\mathbb{P}(\Sigma_{11}<0.1)=\mathbb{P}(1/\Sigma_{11}>10)=\mathrm{e}^{-5}=0.0067$。因此真实标准差低于 $0.32$ 在先验上几乎被排除，这使小方差向上偏倚。
6. 验证在 $\mathrm{LKJ}(\eta)$ 下，当 $d=2$ 时相关系数 $\omega$ 的密度与 $(1-\omega^2)^{\eta-1}$ 成正比，并与 §13.4.3 的 Beta 边缘分布一致。

   **答** 当 $d=2$ 时，$\Omega=\begin{bmatrix}1&\omega\\\omega&1\end{bmatrix}$，$\det\Omega=1-\omega^2$，故在 $(-1,1)$ 上 $p(\omega)\propto(1-\omega^2)^{\eta-1}$。令 $u=(1+\omega)/2$，则 $1-\omega^2=4u(1-u)$，故 $p(u)\propto u^{\eta-1}(1-u)^{\eta-1}$，即 $\mathrm{Beta}(\eta,\eta)$ 密度，它就是 $d=2$ 时的 $\mathrm{Beta}(\eta-1+\frac d2,\eta-1+\frac d2)$。
7. 解释为什么中心化模型中 $(\theta,\mu,\tau)$ 的 Gibbs 抽样可能在 $\tau=0$ 附近陷住，而非中心化版本不会。

   **答** 在中心化模型中，给定 $\theta$ 时 $\tau^2$ 的全条件分布取决于 $\sum_j(\theta_j-\mu)^2$，而给定 $\tau$ 时 $\theta_j$ 的全条件分布以因子 $\sigma_j^2/(\sigma_j^2+\tau^2)$ 把 $\theta_j$ 向 $\mu$ 收缩。小的 $\tau$ 产生几乎相等的 $\theta_j$，后者又产生小的 $\tau$：两块强相依，每一步只移动一点。在非中心化模型中，无论 $\tau$ 如何，先验上 $\eta_j\sim\mathcal{N}(0,1)$；当数据较弱时，$\eta_j$ 的条件分布接近其先验，$\tau$ 在给定 $\eta$ 时作为 $y_j-\mu$ 对 $\eta_j$ 的回归系数来更新，并不会被推向零。（当数据较强时情形相反，中心化形式混合得更好。）
8. 推导方法 2 中 $\boldsymbol{f}$ 的后验均值 $\hat{\boldsymbol{f}}=\beta_1K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y}$，并证明当 $K_n$ 可逆时它等于 $\beta_1(\beta_1^2I_n+\sigma^2K_n^{-1})^{-1}\boldsymbol{y}$。当 $\sigma^2\to0$ 时会怎样？

   **答** 对联合正态向量，$\mathbb{E}(\boldsymbol{f}\mid\boldsymbol{y})=\operatorname{Cov}(\boldsymbol{f},\boldsymbol{y})\operatorname{Cov}(\boldsymbol{y})^{-1}\boldsymbol{y}=\beta_1K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}\boldsymbol{y}$。由 $K_n(\sigma^2I_n+\beta_1^2K_n)^{-1}=\big((\sigma^2I_n+\beta_1^2K_n)K_n^{-1}\big)^{-1}=(\sigma^2K_n^{-1}+\beta_1^2I_n)^{-1}$ 即得第二种形式：它是惩罚矩阵为 $\sigma^2K_n^{-1}$ 的岭型光滑器。当 $\sigma^2\to0$ 时，$\hat{\boldsymbol{f}}\to\boldsymbol{y}/\beta_1$：$\beta_1\hat{\boldsymbol{f}}$ 插值数据，即无噪声的 GP 插值（kriging）。
9. 在命题 13.6.1 中取 $p=1$、$x_i\in\mathbb{R}$、$\Sigma=s^2$。写出 GP 核与预测均值，并验证它是过原点贝叶斯回归中 $\beta x_{\mathrm{new}}$ 的后验均值。

   **答** $K(x,x')=s^2xx'$，$K_n=s^2\boldsymbol{x}\boldsymbol{x}^{\mathsf T}$，$\boldsymbol{k}=s^2x_{\mathrm{new}}\boldsymbol{x}$。由 Sherman–Morrison 公式，$(\sigma^2I+s^2\boldsymbol{x}\boldsymbol{x}^{\mathsf T})^{-1}\boldsymbol{x}=\boldsymbol{x}/(\sigma^2+s^2\|\boldsymbol{x}\|^2)$，故 GP 均值为 $s^2x_{\mathrm{new}}\boldsymbol{x}^{\mathsf T}\boldsymbol{y}/(\sigma^2+s^2\|\boldsymbol{x}\|^2)=x_{\mathrm{new}}\frac{\boldsymbol{x}^{\mathsf T}\boldsymbol{y}}{\|\boldsymbol{x}\|^2+\sigma^2/s^2}$。在回归模型中，$\beta\mid\boldsymbol{y}\sim\mathcal{N}\big(\frac{\boldsymbol{x}^{\mathsf T}\boldsymbol{y}}{\|\boldsymbol{x}\|^2+\sigma^2/s^2},\frac{\sigma^2}{\|\boldsymbol{x}\|^2+\sigma^2/s^2}\big)$（[3.7.12](/3.7.12) 的定理 12.3.1，取 $C_0=s^2/\sigma^2$），$\beta x_{\mathrm{new}}$ 的后验均值与之相同。
10. （开放题）在双因素例子中，经典 $F$ 检验表明暴露程度效应显著，而 $\sigma_\phi$ 的 $95\%$ 区间却从 $0.15$ 到 $8$。这两个结论矛盾吗？

    **答** 不矛盾。$F$ 检验针对的是两个特定的暴露水平，是一个有限总体问题：是否 $\phi_1\ne\phi_2$？数据能很好地回答它，$\phi_1-\phi_2$ 的后验（平均约 $2.3$）也大部分远离零。超总体标准差 $\sigma_\phi$ 描述的是暴露水平所来自的分布，而两个水平几乎不提供关于方差的信息：即使 $\phi_1-\phi_2$ 被精确知道，容量为二的样本也只能把标准差限定在很宽的范围内。对于水平很少而每个水平都确实受关注的因子，应当报告的量是已实现效应的有限总体标准差，或者对比本身。
