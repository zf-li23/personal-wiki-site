---
title: 原子光谱
description: 轨道磁矩与自旋磁矩、自旋–轨道耦合与精细结构常数、氢原子的精细结构与 Lamb 位移；角动量耦合、LS 与 jj 耦合、光谱项与微态表；Hund 规则；原子光谱选律；Zeeman 效应与 Landé 因子；Stark 效应。
---

原子光谱是检验原子结构理论最精确的手段。前两章得到的能级只由电子组态决定（氢原子只由 $n$ 决定），但高分辨的光谱显示，同一组态的谱线还会进一步分裂：氢原子的谱线有精细结构，碳原子 $2\mathrm{p}^2$ 组态给出几个能量不同的状态，外加磁场或电场又使谱线再分裂。这些分裂都来自角动量之间的相互作用。本章先由电子的轨道磁矩与自旋磁矩导出自旋–轨道耦合，解释氢原子的精细结构；再用角动量耦合的规则给出多电子原子光谱项的推导方法和 Hund 规则；然后由跃迁偶极矩推出原子光谱的选律；最后讨论外磁场（Zeeman 效应）和外电场（Stark 效应）中的能级分裂。[5.5.4](/5.5.4#sec-4.2) 已从物理的角度介绍了自旋–轨道耦合、光谱项与 Zeeman 效应的基本事实，本章给出定量的处理。分子的光谱项与选律在 [6.2.8](/6.2.8) 与 [6.2.17](/6.2.17) 中沿同样的思路展开。

## 6.1. 氢原子光谱的精细结构

忽略电子自旋时，氢原子的谱线由 Rydberg 公式 $\tilde\nu=R_\infty(1/n_1^2-1/n_2^2)$ 给出（[6.2.4](/6.2.4#sec-4.2.1)），$n_1=1,2,3,\dots$ 依次构成 Lyman 系（紫外）、Balmer 系（可见）、Paschen 系（红外）等谱线系（[5.5.4](/5.5.4#sec-4.1.1)）。但实验显示电子自旋会影响光谱：带电粒子的角动量产生**磁矩**，电子的轨道磁矩与自旋磁矩相互作用，使能级发生微小的位移和分裂，这就是光谱的**精细结构**。它在氢原子中很小，对重原子却非常重要。

### 6.1.1. 轨道磁矩

先用经典图像：电子在 $xy$ 平面内以速率 $v$ 沿半径为 $r$ 的圆周运动，周期 $\tau=2\pi r/v$，形成环形电流 $I=-e/\tau=-ev/(2\pi r)$，产生磁矩

$$
m_z=I\pi r^2=-\frac{ev}{2\pi r}\pi r^2=-\frac12evr .
$$
轨道角动量 $\boldsymbol{l}=\boldsymbol{r}\times\boldsymbol{p}$ 的 $z$ 分量为 $l_z=m_{\mathrm{e}}vr$，所以 $m_z=-\frac{e}{2m_{\mathrm{e}}}l_z$。对任意平面内的轨道运动都有

$$
\boldsymbol{m}=\gamma_{\mathrm{e}}\boldsymbol{l},\qquad \gamma_{\mathrm{e}}=-\frac{e}{2m_{\mathrm{e}}},
$$
$\gamma_{\mathrm{e}}$ 是电子轨道运动的**旋磁比**（化学文献也称磁旋比）。轨道磁矩随角动量量子化，$z$ 分量为

$$
m_z=\gamma_{\mathrm{e}}m_l\hbar=-m_l\mu_{\mathrm{B}},\qquad \mu_{\mathrm{B}}=-\gamma_{\mathrm{e}}\hbar=\frac{e\hbar}{2m_{\mathrm{e}}}\approx9.274\times10^{-24}\,\mathrm{J\,T^{-1}},
$$
**Bohr 磁子** $\mu_{\mathrm{B}}$ 是原子磁矩的基本单位。

### 6.1.2. 自旋磁矩

按轨道磁矩的推导，自旋磁矩应为 $\boldsymbol{m}=\gamma_{\mathrm{e}}\boldsymbol{s}$，但事实并非如此：自旋是纯粹的量子现象，没有经典图像。相对论量子力学（Dirac 方程）给出 $\boldsymbol{m}=2\gamma_{\mathrm{e}}\boldsymbol{s}$，是经典推导结果的两倍；实验测得

$$
\boldsymbol{m}=g_{\mathrm{e}}\gamma_{\mathrm{e}}\boldsymbol{s},\qquad g_{\mathrm{e}}\approx2.0023,
$$
$g_{\mathrm{e}}$ 称为电子的 **g 因子**。它与 Dirac 值 2 的微小差别需要用量子电动力学（quantum electrodynamics），即把电磁场也量子化的理论来解释。自旋磁矩的 $z$ 分量为 $m_z=-g_{\mathrm{e}}m_s\mu_{\mathrm{B}}$，$m_s=\pm\frac12$。

### 6.1.3. 自旋–轨道耦合

在随电子运动的参考系中，原子核绕电子运动，电子感受到磁场，这个磁场与自旋磁矩相互作用，即**自旋–轨道耦合**（旋轨耦合）。经典地，以速度 $\boldsymbol{v}$ 在电场 $\boldsymbol{E}$ 中运动的电子感受到磁场 $\boldsymbol{B}=\boldsymbol{E}\times\boldsymbol{v}/c^2$。若电场来自球对称的电势 $\varphi(r)$，$\boldsymbol{E}=-\frac{\boldsymbol{r}}{r}\frac{\mathrm{d}\varphi}{\mathrm{d}r}$，于是

$$
\boldsymbol{B}=-\frac{1}{rc^2}\frac{\mathrm{d}\varphi}{\mathrm{d}r}\,\boldsymbol{r}\times\boldsymbol{v}=-\frac{1}{m_{\mathrm{e}}rc^2}\frac{\mathrm{d}\varphi}{\mathrm{d}r}\,\boldsymbol{l}.
$$
自旋磁矩在其中的能量为 $-\boldsymbol{m}\cdot\boldsymbol{B}$，取 $g_{\mathrm{e}}\approx2$ 得 $-\frac{e}{m_{\mathrm{e}}^2rc^2}\frac{\mathrm{d}\varphi}{\mathrm{d}r}\,\boldsymbol{s}\cdot\boldsymbol{l}$。但这一结果是 Dirac 方程给出的正确结果的两倍（差别来自电子参考系的转动，即 Thomas 进动），用经典图像处理与自旋有关的问题须格外小心。正确的结果是

$$
\hat H_{\mathrm{so}}=\xi(r)\,\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}},\qquad
\xi(r)=-\frac{e}{2m_{\mathrm{e}}^2c^2}\frac{1}{r}\frac{\mathrm{d}\varphi}{\mathrm{d}r}.
\tag{6.1}
$$

把 $\hat H_{\mathrm{so}}$ 当作微扰，一阶能量修正为它在 $\vert nlm_lm_s\rangle$ 类状态中的期望值。$l=0$ 的 s 电子没有轨道角动量，没有自旋–轨道耦合；$l\ge1$ 时 $\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle$ 不为零、量纲为 $\hbar^2$。

**定义 6.1.1** 量

$$
hc\,\zeta_{nl}=\hbar^2\langle nl\vert\xi(r)\vert nl\rangle
$$
称为**自旋–轨道耦合常数**，$\zeta_{nl}$ 的量纲与波数相同。

原子中的电势球对称，$\xi$ 只依赖于 $r$，所以 $\zeta$ 只由径向函数 $R_{nl}$ 决定，只带下标 $nl$。对类氢原子，$\varphi=Ze/(4\pi\varepsilon_0r)$，$\xi(r)=\frac{Ze^2}{8\pi\varepsilon_0m_{\mathrm{e}}^2c^2r^3}$；利用径向函数的性质可以求得

$$
\Big\langle\frac{1}{r^3}\Big\rangle_{nl}=\frac{Z^3}{n^3a_0^3\,l(l+\frac12)(l+1)}\qquad(l>0),
$$
代入得到冗长的表达式。引入下面的常数可以把它大大简化。

**定义 6.1.2** 量纲一的常数

$$
\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx7.297\times10^{-3}\approx\frac{1}{137.036}
$$
称为**精细结构常数**。

$\alpha$ 衡量电荷与电磁场耦合的强度，是物理学中最基本的常数之一；在原子单位中光速 $c=1/\alpha\approx137$。用它表示，类氢原子的自旋–轨道耦合常数为

$$
\zeta_{nl}=\frac{\alpha^2R_\infty Z^4}{n^3\,l(l+\frac12)(l+1)} ,
\tag{6.2}
$$
其中 $R_\infty\approx1.0974\times10^5\,\mathrm{cm^{-1}}$，$\alpha^2R_\infty\approx5.84\,\mathrm{cm^{-1}}$。关键是 $\zeta\propto Z^4$：氢原子 2p 的 $\zeta_{2\mathrm{p}}\approx0.24\,\mathrm{cm^{-1}}\approx3.0\times10^{-5}\,\mathrm{eV}$，微不足道；重原子中价电子贯穿到核附近，感受到很大的核电荷，自旋–轨道耦合可达 $10^4\,\mathrm{cm^{-1}}$ 量级，例如 $\ce{Pb+}$ 的 $6\mathrm{p}\ {}^2\mathrm{P}_{3/2}$ 比 ${}^2\mathrm{P}_{1/2}$ 高约 $1.4\times10^4\,\mathrm{cm^{-1}}$（约 $1.7\,\mathrm{eV}$）。这有很实际的后果：卤化铅钙钛矿太阳能电池材料（如 $\ce{CH3NH3PbI3}$）的导带由 Pb 6p 构成，强自旋–轨道耦合使带隙显著减小；铅酸电池的电压也有相当一部分来自相对论效应。

### 6.1.4. 精细结构能级

电子的轨道角动量与自旋角动量合成总角动量 $\boldsymbol{j}=\boldsymbol{l}+\boldsymbol{s}$，量子数 $j=l+\frac12$（两者"平行"）或 $j=l-\frac12$（"反平行"）。没有自旋–轨道耦合时两个 $j$ 简并；有耦合时，由

$$
\hat{\boldsymbol{j}}^2=(\hat{\boldsymbol{l}}+\hat{\boldsymbol{s}})^2=\hat{\boldsymbol{l}}^2+\hat{\boldsymbol{s}}^2+2\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}
\quad\Rightarrow\quad
\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\,\vert ls;jm_j\rangle=\frac{\hbar^2}{2}\big[j(j+1)-l(l+1)-s(s+1)\big]\vert ls;jm_j\rangle ,
$$
在耦合表象 $\vert ls;jm_j\rangle$ 中，一阶能量修正为

$$
E_{\mathrm{so}}=\frac12hc\,\zeta_{nl}\big[j(j+1)-l(l+1)-s(s+1)\big]
=Z^4\alpha^2hcR_\infty\,\frac{j(j+1)-l(l+1)-s(s+1)}{2n^3\,l(l+\frac12)(l+1)} .
\tag{6.3}
$$
对 p 电子，$j=\frac32$ 的能级升高 $\frac12hc\zeta$，$j=\frac12$ 的降低 $hc\zeta$，分裂为 $\frac32hc\zeta$。$j=l+\frac12$ 时两个磁矩平行，能量较高；$j=l-\frac12$ 时反平行，能量较低。能量差来自角动量之间的磁相互作用，而不是 $j$ 本身的大小。从式 (6.3) 还可以看出：

- $E_{\mathrm{so}}$ 与 $m_j$ 无关，即与总角动量在空间的方向无关，每个 $j$ 能级 $2j+1$ 重简并；
- 分裂后各能级按简并度加权的平均值（"重心"）不变：自旋–轨道耦合是原子内部的相互作用，不与环境交换能量。例如 p 电子 $4\cdot\frac12\zeta+2\cdot(-\zeta)=0$。

氢原子 2p 的分裂为 $\frac32\zeta_{2\mathrm{p}}\approx0.365\,\mathrm{cm^{-1}}$（约 $4.5\times10^{-5}\,\mathrm{eV}$）。完整的处理还要加上动能的相对论修正等其他相对论效应，Dirac 方程给出的氢原子能级只依赖于 $n$ 与 $j$：

$$
E_{nj}=E_n\Big[1+\frac{\alpha^2}{n^2}\Big(\frac{n}{j+\frac12}-\frac34\Big)\Big],
$$
所以 $2\,{}^2\mathrm{S}_{1/2}$ 与 $2\,{}^2\mathrm{P}_{1/2}$ 简并，$2\,{}^2\mathrm{P}_{3/2}$ 高出 $0.365\,\mathrm{cm^{-1}}$。但实验发现 $2\,{}^2\mathrm{S}_{1/2}$ 比 $2\,{}^2\mathrm{P}_{1/2}$ 略高约 $0.035\,\mathrm{cm^{-1}}$（$1058\,\mathrm{MHz}$），称为 Lamb 位移（Lamb shift）。它来自电磁场的零点涨落对电子运动的影响，必须用量子电动力学解释。Lamb 位移在氢原子中只有约 $4\times10^{-6}\,\mathrm{eV}$，化学中通常可以忽略。

![氢原子 $n=2$ 能级的精细结构（相对于非相对论能级，单位 $\mathrm{cm^{-1}}$）。Dirac 理论中自旋–轨道耦合与其他相对论修正使能级只依赖于 $j$，${}^2\mathrm{S}_{1/2}$ 与 ${}^2\mathrm{P}_{1/2}$ 简并；量子电动力学的 Lamb 位移使 ${}^2\mathrm{S}_{1/2}$ 略高于 ${}^2\mathrm{P}_{1/2}$](./plots/hydrogen-fine-structure.py)

## 6.2. 原子光谱项

原子的谱线来自能级之间的跃迁，所以能级也称**光谱项**。**电子组态**指明了电子在原子轨道上的占据，但不足以确定能级：即使是氢原子的 $2\mathrm{p}^1$ 也有自旋–轨道耦合产生的分裂；多电子原子中，如碳原子的 $2\mathrm{p}^2$，电子之间的静电相互作用还会使同一组态分裂成几个能量不同的状态。这些细分都来自角动量的耦合，用光谱项符号来标记。

### 6.2.1. 角动量耦合

**定理 6.2.1（Clebsch–Gordan 级数）** 两个相互独立的角动量 $\boldsymbol{j}_1$、$\boldsymbol{j}_2$（量子数 $j_1$、$j_2$）耦合成总角动量 $\boldsymbol{j}=\boldsymbol{j}_1+\boldsymbol{j}_2$，$\hat{\boldsymbol{j}}^2$ 的本征值为 $j(j+1)\hbar^2$，其中

$$
j=j_1+j_2,\ j_1+j_2-1,\ \dots,\ \lvert j_1-j_2\rvert ,
$$
最大为 $j_1+j_2$，最小为 $\lvert j_1-j_2\rvert$，相邻取值相差 1。

可以把它理解为矢量相加：两个矢量同向时和最长，反向时最短。状态数守恒：$\sum_{j=\lvert j_1-j_2\rvert}^{j_1+j_2}(2j+1)=(2j_1+1)(2j_2+1)$。耦合之后，下列算符两两对易：

$$
[\hat{\boldsymbol{j}}_1^2,\hat{\boldsymbol{j}}_2^2]=0,\qquad[\hat{\boldsymbol{j}}^2,\hat{\boldsymbol{j}}_1^2]=0,\qquad[\hat{\boldsymbol{j}}^2,\hat{\boldsymbol{j}}_2^2]=0,\qquad[\hat{\boldsymbol{j}}^2,\hat j_z]=0,
$$
但 $[\hat{\boldsymbol{j}}^2,\hat j_{1z}]\ne0$，$[\hat{\boldsymbol{j}}^2,\hat j_{2z}]\ne0$。所以耦合后的状态用 $j_1,j_2,j,m_j$ 四个量子数标记，不能再同时确定 $m_{j1}$、$m_{j2}$。两个 $s=\frac12$ 耦合成 $S=1,0$，正是两电子的三重态与单重态（[6.2.4](/6.2.4#sec-4.4.3)）。

### 6.2.2. LS 耦合与光谱项符号

**定义 6.2.1** 原子中各电子的角动量按以下次序耦合，称为 **LS 耦合**（Russell–Saunders coupling）：

1. 所有电子的轨道角动量耦合成总轨道角动量 $\boldsymbol{L}=\sum_i\boldsymbol{l}_i$，量子数 $L$，其 $z$ 分量量子数 $M_L=0,\pm1,\dots,\pm L$；
2. 所有电子的自旋角动量耦合成总自旋角动量 $\boldsymbol{S}=\sum_i\boldsymbol{s}_i$，量子数 $S$，$M_S=-S,\dots,S$；
3. $\boldsymbol{L}$ 与 $\boldsymbol{S}$ 耦合成总角动量 $\boldsymbol{J}=\boldsymbol{L}+\boldsymbol{S}$，$J=L+S,L+S-1,\dots,\lvert L-S\rvert$，$M_J=-J,\dots,J$。

LS 耦合适用于自旋–轨道耦合较弱、电子间静电相互作用占主导的轻元素（大致 $Z\lesssim30$）。例如 $2\mathrm{p}^2$ 中 $l_1=l_2=1$，由 Clebsch–Gordan 级数 $L=2,1,0$；两个 $s=\frac12$ 给出 $S=1,0$。

LS 耦合下的状态用光谱项符号

$$
{}^{2S+1}L_J
$$
标记：$L=0,1,2,3,\dots$ 记为直立的大写字母 S、P、D、F、…；左上标 $2S+1$ 是**自旋多重度**；右下标 $J$ 标记能级（level）。标出 $J$ 的也称光谱支项，不标 $J$ 的 ${}^{2S+1}L$ 称为光谱项。由组态到状态有清楚的层次：

```mermaid
flowchart LR
  A["组态<br/>如 2p²"] -->|电子间静电相互作用| B["光谱项 ²ˢ⁺¹L<br/>如 ³P、¹D、¹S"]
  B -->|自旋–轨道耦合| C["能级 ²ˢ⁺¹L_J<br/>如 ³P₀、³P₁、³P₂"]
  C -->|外磁场| D["状态 M_J<br/>每个能级 2J+1 个"]
```

对氢原子 $L=l$、$S=s=\frac12$，所有光谱项都是二重态：$n\mathrm{s}^1$ 给出 ${}^2\mathrm{S}_{1/2}$，$n\mathrm{p}^1$ 给出 ${}^2\mathrm{P}_{1/2}$ 与 ${}^2\mathrm{P}_{3/2}$。每个能级还有 $2J+1$ 个状态，可以把 $M_J$ 写在右上角指明，但没有外场时它们简并，很少这样写。

### 6.2.3. 由组态推导光谱项

闭壳层：轨道全部占满的壳层（$\mathrm{s}^2$、$\mathrm{p}^6$、$\mathrm{d}^{10}$……）中 $M_L=\sum_im_{l,i}=0$、$M_S=\sum_im_{s,i}=0$，且只有这一个状态，所以 $L=0$、$S=0$，光谱项为 ${}^1\mathrm{S}_0$。更重要的推论是：闭壳层对 $L$ 和 $S$ 没有贡献，推导光谱项时只需考虑开壳层。

开壳层中只有一个电子：$L=l$，$S=\frac12$。$\mathrm{s}^1$ 给出 ${}^2\mathrm{S}_{1/2}$；$\mathrm{p}^1$ 给出 ${}^2\mathrm{P}_{1/2}$、${}^2\mathrm{P}_{3/2}$；$\mathrm{d}^1$ 给出 ${}^2\mathrm{D}_{3/2}$、${}^2\mathrm{D}_{5/2}$。闭壳层缺一个电子的组态与只有一个电子的组态光谱项相同（"空穴"与电子等价）：$\mathrm{p}^5$ 与 $\mathrm{p}^1$ 相同，$\mathrm{d}^9$ 与 $\mathrm{d}^1$ 相同。

两个非等价电子：$n$、$l$ 中至少有一个不同的电子称为非等价电子，如 $\mathrm{s}^1\mathrm{p}^1$、$\mathrm{p}^1\mathrm{d}^1$、$2\mathrm{p}^13\mathrm{p}^1$。两个电子的量子数必有不同，无论自旋怎样排列都不违反 Pauli 原理，$L$ 与 $S$ 可以任意组合。例如 $\mathrm{p}^1\mathrm{d}^1$ 中 $L=3,2,1$，$S=1,0$，得到 6 个光谱项 ${}^1\mathrm{F}$、${}^3\mathrm{F}$、${}^1\mathrm{D}$、${}^3\mathrm{D}$、${}^1\mathrm{P}$、${}^3\mathrm{P}$（共 $6\times10=60$ 个状态）。

两个等价电子：$n$、$l$ 都相同的电子称为等价电子。此时 Pauli 原理排除了一部分组合。例如 $\mathrm{p}^2$ 若任意组合会有 ${}^3\mathrm{D}$、${}^1\mathrm{D}$、${}^3\mathrm{P}$、${}^1\mathrm{P}$、${}^3\mathrm{S}$、${}^1\mathrm{S}$；但 ${}^3\mathrm{D}$ 含 $M_L=2$、$M_S=1$ 的状态，要求两个电子都有 $m_l=1$、$m_s=\frac12$，即两个自旋相同的电子处于同一轨道，违反 Pauli 原理，所以 ${}^3\mathrm{D}$ 不存在。系统地确定允许的光谱项，可以用微态表。

**定义 6.2.2** 组态中电子在各自旋轨道上的一种具体分布（给定每个电子的 $m_l$ 与 $m_s$，且不违反 Pauli 原理）称为一个**微态**。

**例 6.2.1（$\mathrm{p}^2$ 组态的光谱项）** 两个电子分配到 6 个 p 自旋轨道上，共 $\binom{6}{2}=15$ 个微态：

| $m_l=1$ | $m_l=0$ | $m_l=-1$ | $M_L$ | $M_S$ |
|:---:|:---:|:---:|:---:|:---:|
| ↑ | ↑ | | 1 | 1 |
| ↑ | | ↑ | 0 | 1 |
| | ↑ | ↑ | −1 | 1 |
| ↑↓ | | | 2 | 0 |
| ↑ | ↓ | | 1 | 0 |
| ↓ | ↑ | | 1 | 0 |
| | ↑↓ | | 0 | 0 |
| ↑ | | ↓ | 0 | 0 |
| ↓ | | ↑ | 0 | 0 |
| | ↓ | ↑ | −1 | 0 |
| | ↑ | ↓ | −1 | 0 |
| | | ↑↓ | −2 | 0 |
| ↓ | ↓ | | 1 | −1 |
| ↓ | | ↓ | 0 | −1 |
| | ↓ | ↓ | −1 | −1 |

按 $(M_L,M_S)$ 统计微态数：

| $M_L\backslash M_S$ | $1$ | $0$ | $-1$ |
|:---:|:---:|:---:|:---:|
| $2$ | 0 | 1 | 0 |
| $1$ | 1 | 2 | 1 |
| $0$ | 1 | 3 | 1 |
| $-1$ | 1 | 2 | 1 |
| $-2$ | 0 | 1 | 0 |

依次剥离：最大的 $M_L=2$ 只能属于 $L=2$，而它只有 $M_S=0$，所以 $S=0$，即光谱项 ${}^1\mathrm{D}$，含 $M_L=2,\dots,-2$、$M_S=0$ 共 5 个微态。去掉它们后，最大的 $M_L=1$，对应的 $M_S=1,0,-1$ 各一个，所以 $L=1$、$S=1$，即 ${}^3\mathrm{P}$，含 $3\times3=9$ 个微态。最后剩下 $M_L=0$、$M_S=0$ 一个微态，即 ${}^1\mathrm{S}$。所以 $\mathrm{p}^2$ 允许的光谱项为 ${}^1\mathrm{D}$、${}^3\mathrm{P}$、${}^1\mathrm{S}$（$5+9+1=15$）。

:::

除微态表外，也可以用群论推导光谱项，这里不作介绍。

### 6.2.4. jj 耦合

重元素的自旋–轨道耦合很强，可以与电子间的静电相互作用相比甚至更大，LS 耦合不再适用。

**定义 6.2.3** 每个电子的轨道角动量与自旋角动量先耦合成该电子的总角动量 $\boldsymbol{j}_i=\boldsymbol{l}_i+\boldsymbol{s}_i$，再将各电子的 $\boldsymbol{j}_i$ 耦合成原子的总角动量 $\boldsymbol{J}=\sum_i\boldsymbol{j}_i$，称为 **jj 耦合**。

此时 $L$ 与 $S$ 不再是好量子数，光谱项符号 ${}^{2S+1}L_J$ 失去了严格意义。但两种耦合方案中 $J$ 都有明确的定义，而且 $J$ 相同的状态个数相同，所以随着自旋–轨道耦合由弱到强，LS 耦合的能级可以与 jj 耦合的能级一一关联起来（例如 C、Si、Ge、Sn、Pb 的 $n\mathrm{p}^2$ 组态，能级图由 LS 型逐渐过渡到 jj 型）。因此即使对重原子，人们仍习惯用 LS 耦合的光谱项符号标记状态。

## 6.3. Hund 规则

对给定的组态，Hund 总结了一套确定能量最低的光谱项的经验规则（**Hund 规则**，[5.5.4](/5.5.4#sec-4.4.3) 讨论了它对电子排布的意义）：

1. 多重度最大（$S$ 最大）的光谱项能量最低。例如 $2\mathrm{p}^2$ 中 ${}^3\mathrm{P}$ 最低。这来自自旋相关：自旋相同的电子之间有 Fermi 空穴，排斥被等效削弱（交换积分，[6.2.5](/6.2.5#sec-5.6.2)）。
2. 多重度相同时，$L$ 最大的光谱项能量最低。例如 $3\mathrm{d}^2$ 的 ${}^3\mathrm{F}$ 最低。经典地看，电子沿同一方向绕核运动（$L$ 大）时相遇的机会比沿相反方向运动（$L$ 小）时少，排斥较小。
3. 壳层不到半满时，$J$ 最小的能级能量最低；超过半满时，$J$ 最大的能级能量最低。例如 C 的 $2\mathrm{p}^2$ 基态为 ${}^3\mathrm{P}_0$，O 的 $2\mathrm{p}^4$ 基态为 ${}^3\mathrm{P}_2$。这条规则来自自旋–轨道耦合常数的符号：超过半满时可以把开壳层看作空穴，空穴的 $\zeta$ 等效为负。

Hund 规则用来预测基态光谱项相当可靠（对激发光谱项的排序则不一定可靠）。

**例 6.3.1** 求钒原子（价电子组态 $3\mathrm{d}^34\mathrm{s}^2$）的基态光谱支项。

$4\mathrm{s}^2$ 是闭壳层，只需考虑 $\mathrm{d}^3$。(1) 多重度最大：三个电子自旋平行，$S=\frac32$，$2S+1=4$。(2) $L$ 最大：在自旋平行的前提下，三个电子必须占据不同的 $m_l$，取最大的三个 $m_l=2,1,0$，得 $M_L=3$，所以 $L=3$，光谱项为 ${}^4\mathrm{F}$。(3) $\mathrm{d}^3$ 不到半满，取 $J$ 最小，$J=\lvert L-S\rvert=\frac32$。基态光谱支项为 ${}^4\mathrm{F}_{3/2}$。

:::

## 6.4. 原子光谱选律

原子的能级由 $L$、$S$、$J$、$M_J$ 标记，**选择定则**就是对这些量子数改变的限制。它们由**跃迁偶极矩** $\boldsymbol{p}_{\mathrm{fi}}=\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ 是否为零决定（[6.2.3](/6.2.3)），其中电偶极算符 $\boldsymbol{p}=-e\sum_i\boldsymbol{r}_i$（化学文献常写作 $\boldsymbol{\mu}$）。先看类氢原子。

**定理 6.4.1（Laporte 规则）** 电偶极跃迁只能发生在宇称（奇偶性）相反的状态之间。对类氢原子，轨道的宇称为 $(-1)^l$，所以 $\Delta l$ 必须为奇数。

**证明** 在反演 $\boldsymbol{r}\to-\boldsymbol{r}$（$\theta\to\pi-\theta$，$\varphi\to\varphi+\pi$）下 $Y_l^{m_l}\to(-1)^lY_l^{m_l}$：s、d 轨道是**偶函数**，p、f 轨道是**奇函数**。偶极算符 $-e\boldsymbol{r}$ 是奇函数，所以 $\boldsymbol{p}_{\mathrm{fi}}$ 的被积函数的宇称为 $(-1)^{l_{\mathrm{i}}+1+l_{\mathrm{f}}}$。奇函数在全空间的积分为零，只有 $l_{\mathrm{i}}+l_{\mathrm{f}}$ 为奇数时积分才可能不为零。$\square$

$\Delta l$ 选律：偶极算符的三个分量 $x,y,z$ 与 $l=1$ 的球面调和函数成正比（即 $\mathrm{p}_x,\mathrm{p}_y,\mathrm{p}_z$ 的角度部分），所以被积函数的角度部分是三个角动量函数的乘积。先把 $l_{\mathrm{i}}$ 与 1 耦合，由 Clebsch–Gordan 级数得到 $l_{\mathrm{i}}-1,l_{\mathrm{i}},l_{\mathrm{i}}+1$；再由球面调和函数的正交性，只有 $l_{\mathrm{f}}$ 等于其中之一时积分才可能不为零，即 $\Delta l=0,\pm1$。结合 Laporte 规则（$\Delta l$ 为奇数），

$$
\Delta l=\pm1 .
$$

$\Delta m_l$ 选律：偶极算符的分量 $z$ 与 $x\pm\mathrm{i}y$ 分别对应 $m=0$、$\pm1$，积分中对 $\varphi$ 的部分为

$$
\int_0^{2\pi}\mathrm{e}^{-\mathrm{i}m_{l,\mathrm{f}}\varphi}\,\mathrm{e}^{\mathrm{i}m\varphi}\,\mathrm{e}^{\mathrm{i}m_{l,\mathrm{i}}\varphi}\,\mathrm{d}\varphi=\int_0^{2\pi}\mathrm{e}^{\mathrm{i}(m_{l,\mathrm{i}}+m-m_{l,\mathrm{f}})\varphi}\,\mathrm{d}\varphi ,
$$
只有 $m_{l,\mathrm{f}}=m_{l,\mathrm{i}}+m$ 时不为零，所以 $\Delta m_l=0,\pm1$（$\Delta m_l=0$ 对应沿 $z$ 方向偏振的光，$\pm1$ 对应圆偏振光）。

多电子原子在 LS 耦合下的选律为：

| 量子数 | 选律 | 来源 |
|---|---|---|
| 宇称 | 必须改变（单电子跃迁 $\Delta l=\pm1$） | Laporte 规则 |
| $J$ | $\Delta J=0,\pm1$，但 $J=0\nleftrightarrow J=0$ | 光子的角动量 1 与原子角动量的耦合（Clebsch–Gordan 级数） |
| $M_J$ | $\Delta M_J=0,\pm1$ | 与 $\Delta m_l$ 的推导相同 |
| $L$ | $\Delta L=0,\pm1$，但 $L=0\nleftrightarrow L=0$ | 同 $J$ |
| $S$ | $\Delta S=0$ | 电偶极算符与自旋无关 |

$J$ 的选律是严格的（对电偶极跃迁），而 $L$ 与 $S$ 的选律以它们是好量子数为前提：重原子中自旋–轨道耦合混合了不同 $S$ 的状态，"自旋禁阻"的跃迁就可以观察到，如汞的 $253.7\,\mathrm{nm}$ 谱线（$6\,{}^3\mathrm{P}_1\to6\,{}^1\mathrm{S}_0$）非常强。氦原子中单重态与三重态互不跃迁（[6.2.5](/6.2.5#sec-5.3)）就是 $\Delta S=0$ 的体现。

## 6.5. Zeeman 效应

1896 年 Zeeman 发现，把光源置于磁场中，原子的每条谱线又分裂为几条，这就是 **Zeeman 效应**。它来自能级在磁场中的分裂：没有外场时，能级由 $L,S,J$ 决定，$2J+1$ 个 $M_J$ 状态简并；原子的磁矩来自电子的轨道与自旋运动，

$$
\boldsymbol{m}=-\frac{\mu_{\mathrm{B}}}{\hbar}\big(\boldsymbol{L}+g_{\mathrm{e}}\boldsymbol{S}\big)\approx-\frac{\mu_{\mathrm{B}}}{\hbar}\big(\boldsymbol{L}+2\boldsymbol{S}\big).
$$
由于自旋的 g 因子约为 2，$\boldsymbol{m}$ 并不与 $\boldsymbol{J}=\boldsymbol{L}+\boldsymbol{S}$ 平行。在不太强的磁场中，$\boldsymbol{L}$ 与 $\boldsymbol{S}$ 绕 $\boldsymbol{J}$ 快速进动，只有 $\boldsymbol{m}$ 沿 $\boldsymbol{J}$ 的投影对能量有贡献。

**定义 6.5.1** LS 耦合下能级 ${}^{2S+1}L_J$ 的原子磁矩可写成 $\boldsymbol{m}_J=-g_J\mu_{\mathrm{B}}\boldsymbol{J}/\hbar$，其中

$$
g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}
\tag{6.4}
$$
称为 **Landé 因子**（取 $g_{\mathrm{e}}=2$）。

**证明** $\boldsymbol{m}$ 沿 $\boldsymbol{J}$ 的投影为 $-\frac{\mu_{\mathrm{B}}}{\hbar}\frac{(\boldsymbol{L}+2\boldsymbol{S})\cdot\boldsymbol{J}}{\lvert\boldsymbol{J}\rvert^2}\boldsymbol{J}=-\frac{\mu_{\mathrm{B}}}{\hbar}\Big(1+\frac{\boldsymbol{S}\cdot\boldsymbol{J}}{\lvert\boldsymbol{J}\rvert^2}\Big)\boldsymbol{J}$。由 $\boldsymbol{L}=\boldsymbol{J}-\boldsymbol{S}$ 得 $2\boldsymbol{S}\cdot\boldsymbol{J}=\boldsymbol{J}^2+\boldsymbol{S}^2-\boldsymbol{L}^2$，代入本征值 $J(J+1)\hbar^2$ 等即得式 (6.4)。$\square$

纯轨道（$S=0$）时 $g_J=1$，纯自旋（$L=0$）时 $g_J=2$。在沿 $z$ 方向的磁场 $\boldsymbol{B}$ 中，附加能量为

$$
\Delta E=-\boldsymbol{m}_J\cdot\boldsymbol{B}=g_J\mu_{\mathrm{B}}BM_J,\qquad M_J=J,J-1,\dots,-J ,
\tag{6.5}
$$
能级 $J$ 分裂为 $2J+1$ 个等间距的能级，间距 $g_J\mu_{\mathrm{B}}B$，$M_J$ 越小能量越低（$g_J>0$ 时）。例如 ${}^2\mathrm{P}_{3/2}$ 的 4 个简并状态在磁场中分裂为 4 个能级。跃迁遵守 $\Delta M_J=0,\pm1$，一条谱线于是分裂为几条。

- 单重态之间的跃迁（$S=0$，上下能级的 $g_J$ 都是 1）：每条谱线分裂为等间距的 3 条，间距 $\mu_{\mathrm{B}}B$，称为正常 Zeeman 效应。这是经典理论（Lorentz）也能解释的情形。
- $S\ne0$ 时上下能级的 $g_J$ 不同，谱线分裂的条数与间距各异，称为反常 Zeeman 效应，它是电子自旋的直接证据。例如钠的 D 双线：$D_1$（${}^2\mathrm{P}_{1/2}\to{}^2\mathrm{S}_{1/2}$，$g_J=\frac23$ 与 2）分裂为 4 条，$D_2$（${}^2\mathrm{P}_{3/2}\to{}^2\mathrm{S}_{1/2}$，$g_J=\frac43$ 与 2）分裂为 6 条，共 10 条。

![钠 D 线的反常 Zeeman 效应。左：${}^2\mathrm{P}_{3/2}$、${}^2\mathrm{P}_{1/2}$、${}^2\mathrm{S}_{1/2}$ 在磁场中按 $g_J\mu_{\mathrm{B}}BM_J$ 分裂（$g_J = 4/3, 2/3, 2$）及 $\Delta M_J = 0, \pm1$ 的允许跃迁。右：谱线相对于无磁场位置的位移（以 $\mu_{\mathrm{B}}B$ 为单位），高线为 $\Delta M_J = 0$，矮线为 $\Delta M_J = \pm1$；D₁ 分裂为 4 条，D₂ 分裂为 6 条](./plots/anomalous-zeeman.py)

## 6.6. Stark 效应

**定义 6.6.1** 原子或分子的能级与谱线在外电场中发生位移和分裂的现象称为 **Stark 效应**。

设外电场沿 $z$ 方向，场强大小记为 $F$（以免与能量 $E$ 混淆），微扰为

$$
\hat H^{(1)}=-p_zF=eFz ,
$$
$p_z=-ez$ 是电偶极算符的 $z$ 分量。与选律的推导相同，$z$ 只在 $\Delta l=\pm1$、$\Delta m_l=0$ 的轨道之间有非零矩阵元。因此：

- 对非简并的状态，一阶修正 $E^{(1)}=\langle nlm_l\vert\hat H^{(1)}\vert nlm_l\rangle=0$（被积函数是奇函数）；
- 对简并的状态，要用简并微扰理论：在简并子空间中对角化 $\hat H^{(1)}$。若简并轨道的 $l$ 相同，非对角元 $\langle nlm_l\vert\hat H^{(1)}\vert nlm_l'\rangle$ 也为零，无法混合，仍没有一阶效应。

只有 $l$ 不同的简并轨道才能混合，这只在氢原子中发生（能级只依赖 $n$）。例如 $n=2$ 的 2s 与 $2\mathrm{p}_z$，非零矩阵元为 $\lvert\langle2\mathrm{p}_z\vert\hat H^{(1)}\vert2\mathrm{s}\rangle\rvert=3ea_0F$，对角化 $2\times2$ 矩阵得到

$$
E^{(1)}=\pm3ea_0F,\qquad \psi=\frac{1}{\sqrt2}(2\mathrm{s}\pm2\mathrm{p}_z),
$$
两个能级的分裂 $6ea_0F$ 与场强成正比，称为线性（一级）Stark 效应；$2\mathrm{p}_{\pm1}$ 不受影响。两个混合态的电荷分布分别沿电场方向和反方向偏移，形成大小为 $3ea_0$ 的永久偶极矩，这解释了它们的能量差。分裂很小：$F=1.0\,\mathrm{MV\,m^{-1}}$ 时只有约 $2.6\,\mathrm{cm^{-1}}$。

线性 Stark 效应依赖于氢原子特有的 $l$ 简并，多电子原子中观察不到。多电子原子只有更弱的二次 Stark 效应：电场使电荷分布发生正比于 $F$ 的畸变（诱导偶极矩 $\alpha_{\mathrm{pol}}F$，$\alpha_{\mathrm{pol}}$ 为**极化率**），能量位移来自二阶微扰，

$$
\Delta E=-\frac12\alpha_{\mathrm{pol}}F^2 ,
$$
与场强的平方成正比。

## 小结

- 精细结构：轨道磁矩 $\boldsymbol{m}=\gamma_{\mathrm{e}}\boldsymbol{l}$，自旋磁矩 $\boldsymbol{m}=g_{\mathrm{e}}\gamma_{\mathrm{e}}\boldsymbol{s}$（$g_{\mathrm{e}}\approx2.0023$）；自旋–轨道耦合 $\hat H_{\mathrm{so}}=\xi(r)\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}$（式 (6.1)），$E_{\mathrm{so}}=\frac12hc\zeta_{nl}[j(j+1)-l(l+1)-s(s+1)]$（式 (6.3)）；类氢原子 $\zeta_{nl}\propto\alpha^2Z^4$（式 (6.2)，精细结构常数见定义 6.1.2），所以自旋–轨道耦合在重原子中重要。氢原子能级在 Dirac 理论中只依赖 $n,j$，Lamb 位移需要量子电动力学。
- 角动量耦合：Clebsch–Gordan 级数 $j=j_1+j_2,\dots,\lvert j_1-j_2\rvert$（定理 6.2.1），耦合后用 $j_1,j_2,j,m_j$ 标记。
- 光谱项：LS 耦合（定义 6.2.1）下记为 ${}^{2S+1}L_J$；组态 → 光谱项 → 能级 → 状态。

  | 组态 | 光谱项 |
  |---|---|
  | 闭壳层 | ${}^1\mathrm{S}_0$（对 $L$、$S$ 无贡献） |
  | $\mathrm{p}^1$、$\mathrm{p}^5$ | ${}^2\mathrm{P}_{1/2,3/2}$ |
  | $\mathrm{p}^1\mathrm{d}^1$（非等价） | ${}^{1,3}\mathrm{F}$、${}^{1,3}\mathrm{D}$、${}^{1,3}\mathrm{P}$ |
  | $\mathrm{p}^2$、$\mathrm{p}^4$（等价，微态表，例 6.2.1） | ${}^1\mathrm{D}$、${}^3\mathrm{P}$、${}^1\mathrm{S}$ |

  重元素用 jj 耦合（定义 6.2.3），但仍可与 LS 光谱项关联。
- Hund 规则：$S$ 最大 → $L$ 最大 → 不到半满 $J$ 最小、超过半满 $J$ 最大（例 6.3.1：V 的基态 ${}^4\mathrm{F}_{3/2}$）。
- 选律：类氢原子 $\Delta l=\pm1$，$\Delta m_l=0,\pm1$（Laporte 规则，定理 6.4.1）；多电子原子 $\Delta S=0$，$\Delta L=0,\pm1$，$\Delta J=0,\pm1$（$0\nleftrightarrow0$），$\Delta M_J=0,\pm1$。
- 外场：Zeeman 效应 $\Delta E=g_J\mu_{\mathrm{B}}BM_J$（Landé 因子，定义 6.5.1）；Stark 效应在氢原子中是线性的（$\pm3ea_0F$），在多电子原子中是二次的（$-\frac12\alpha_{\mathrm{pol}}F^2$）。

## 思考题

1. 推导 $\mathrm{p}^1\mathrm{d}^1$ 与 $\mathrm{d}^2$ 组态各自允许的光谱项，并用 Hund 规则确定 $\mathrm{d}^2$（如 Ti 的 $3\mathrm{d}^24\mathrm{s}^2$）的基态光谱支项。

   **答** $\mathrm{p}^1\mathrm{d}^1$ 是非等价电子，$L=3,2,1$ 与 $S=0,1$ 任意组合：${}^1\mathrm{F}$、${}^3\mathrm{F}$、${}^1\mathrm{D}$、${}^3\mathrm{D}$、${}^1\mathrm{P}$、${}^3\mathrm{P}$。$\mathrm{d}^2$ 是等价电子，共 $\binom{10}{2}=45$ 个微态；用微态表剥离（最大 $M_L=4$ 只有 $M_S=0$ → ${}^1\mathrm{G}$；剩余最大 $M_L=3$ 含 $M_S=\pm1$ → ${}^3\mathrm{F}$；再依次得到 ${}^1\mathrm{D}$、${}^3\mathrm{P}$、${}^1\mathrm{S}$），允许的光谱项为 ${}^1\mathrm{G}$、${}^3\mathrm{F}$、${}^1\mathrm{D}$、${}^3\mathrm{P}$、${}^1\mathrm{S}$（$9+21+5+9+1=45$）。由 Hund 规则，$S=1$ 中 $L$ 最大的是 ${}^3\mathrm{F}$；不到半满取 $J=\lvert L-S\rvert=2$，基态为 ${}^3\mathrm{F}_2$。

2. 确定 N（$2\mathrm{p}^3$）与 O（$2\mathrm{p}^4$）的基态光谱支项。

   **答** N：三个电子分占 $m_l=1,0,-1$，自旋平行，$S=\frac32$，$M_L=0$，$L=0$，基态 ${}^4\mathrm{S}_{3/2}$（半满时 $L=0$，只有一个 $J$）。O：$2\mathrm{p}^4$ 与 $2\mathrm{p}^2$ 的光谱项相同；$S=1$，$L=1$，即 ${}^3\mathrm{P}$；超过半满取 $J$ 最大，基态 ${}^3\mathrm{P}_2$。

3. 用式 (6.3) 计算氢原子 3d 的自旋–轨道分裂（以 $\mathrm{cm^{-1}}$ 计），并说明 ${}^2\mathrm{D}_{5/2}$ 与 ${}^2\mathrm{D}_{3/2}$ 的重心不变。

   **答** 由式 (6.2)，$\zeta_{3\mathrm{d}}=\alpha^2R_\infty/(27\cdot2\cdot\frac52\cdot3)=5.84/405\approx0.0144\,\mathrm{cm^{-1}}$。$j=\frac52$：$\frac12[\frac{35}{4}-6-\frac34]\zeta=\zeta$；$j=\frac32$：$\frac12[\frac{15}{4}-6-\frac34]\zeta=-\frac32\zeta$；分裂 $\frac52\zeta\approx0.036\,\mathrm{cm^{-1}}$。重心：$6\cdot\zeta+4\cdot(-\frac32\zeta)=0$。

4. 下列跃迁中哪些是电偶极允许的：(a) ${}^2\mathrm{P}_{3/2}\to{}^2\mathrm{S}_{1/2}$；(b) 组态 $2\mathrm{p}3\mathrm{p}$ 的 ${}^3\mathrm{P}_0$ 到 $2\mathrm{p}^2$ 的 ${}^3\mathrm{P}_0$；(c) ${}^1\mathrm{D}_2\to{}^3\mathrm{P}_1$（均来自 $2\mathrm{p}^2$）；(d) ${}^2\mathrm{D}_{5/2}\to{}^2\mathrm{P}_{1/2}$。

   **答** (a) 允许：$\Delta L=-1$，$\Delta J=-1$，$\Delta S=0$，宇称改变（p → s）。(b) 禁阻：$J=0\to J=0$；而且 $2\mathrm{p}3\mathrm{p}$ 与 $2\mathrm{p}^2$ 宇称相同。(c) 禁阻：$\Delta S\ne0$，且同一组态内宇称不变（Laporte 规则）。(d) 禁阻：$\Delta J=-2$。

5. 计算钠 D₂ 线在 $B=1\,\mathrm{T}$ 中分裂后最外侧两条谱线的间隔（以 $\mathrm{cm^{-1}}$ 计）。$\mu_{\mathrm{B}}/hc\approx0.4669\,\mathrm{cm^{-1}\,T^{-1}}$。

   **答** D₂ 线的位移为 $(g_{\mathrm{u}}M_{J,\mathrm{u}}-g_{\mathrm{l}}M_{J,\mathrm{l}})\mu_{\mathrm{B}}B$，$g_{\mathrm{u}}=\frac43$、$g_{\mathrm{l}}=2$。六条谱线的位移依次为 $\pm\frac13$（$\Delta M_J=0$）与 $\pm1$、$\pm\frac53$（$\Delta M_J=\pm1$），以 $\mu_{\mathrm{B}}B$ 为单位。最外侧两条相距 $\frac{10}{3}\mu_{\mathrm{B}}B\approx\frac{10}{3}\times0.467\approx1.56\,\mathrm{cm^{-1}}$（对应 $M_J=\frac12\to-\frac12$ 与 $-\frac12\to\frac12$）。
