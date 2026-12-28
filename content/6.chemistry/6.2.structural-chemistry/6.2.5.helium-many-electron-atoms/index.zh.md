---
title: 氦原子与多电子原子
description: 氦原子基态的微扰与变分处理（有效核电荷 27/16）、激发态的 Coulomb 积分与交换积分、Fermi 空穴与氦原子光谱；Pauli 原理与 Slater 行列式；多电子原子的独立粒子近似、中心场近似、屏蔽模型、Hartree 与 Hartree–Fock 自洽场方法、Koopmans 定理和周期律。
---

氦原子只比氢原子多一个电子，但电子–电子排斥 $1/r_{12}$ 使 Schrödinger 方程不再能分离变量，从此只能求近似解。本章以氦原子为样板，建立处理多电子原子的整套近似方案：用第 3 章的微扰理论与变分法（[6.2.3](/6.2.3)）求基态，引出轨道近似与有效核电荷；由激发态引出 Coulomb 积分、交换积分与 Fermi 空穴；再由氦原子光谱中"消失"的一半状态，归纳出量子力学的又一条基本假设——Pauli 原理及其数学表达 Slater 行列式。最后把这些工具推广到一般的多电子原子：独立粒子近似、中心场近似、屏蔽模型与自洽场方法，并由此理解核外电子排布与周期律（[6.1.2](/6.1.2) 给出了它们的定性图像）。本章用到的电子自旋、单重态与三重态见上一章（[6.2.4](/6.2.4#sec-4.4)）；Hartree–Fock 方法在分子中的推广与超越它的量子化学方法见 [6.2.14](/6.2.14)。

## 5.1. 氦原子的基态

### 5.1.1. 哈密顿算符

取原子核静止（核质量远大于电子质量，[6.2.7](/6.2.7) 的 Born–Oppenheimer 近似会说明这一点），氦原子（$Z=2$）中电子的哈密顿算符为

$$
\hat H=-\frac{\hbar^2}{2m_{\mathrm{e}}}\big(\nabla_1^2+\nabla_2^2\big)-\frac{2e^2}{4\pi\varepsilon_0r_1}-\frac{2e^2}{4\pi\varepsilon_0r_2}+\frac{e^2}{4\pi\varepsilon_0r_{12}},
$$
$r_{12}=\lvert\boldsymbol{r}_1-\boldsymbol{r}_2\rvert$。采用原子单位制（[6.2.1](/6.2.1)：$\hbar=e=m_{\mathrm{e}}=4\pi\varepsilon_0=1$，长度单位 $a_0$，能量单位 $E_{\mathrm{h}}\approx27.211\,\mathrm{eV}$），形式大为简化：

$$
\hat H=-\frac12\nabla_1^2-\frac12\nabla_2^2-\frac{2}{r_1}-\frac{2}{r_2}+\frac{1}{r_{12}} .
\tag{5.1}
$$
在原子单位制中，氢原子基态能量为 $-\frac12E_{\mathrm{h}}$，Rydberg 常量相当于 $\frac12E_{\mathrm{h}}$。物理量看似失去了量纲（可以随时还原），因此不能再用量纲分析检验公式。

### 5.1.2. 轨道近似与一阶微扰

波函数 $\Psi(\boldsymbol{r}_1,\boldsymbol{r}_2)$（大写表示多电子波函数）依赖六个坐标，严格求解几乎不可能。最简单的近似是把电子排斥 $1/r_{12}$ 当作微扰，参考体系为

$$
\hat H^{(0)}=\hat h_1+\hat h_2,\qquad \hat h_i=-\frac12\nabla_i^2-\frac{2}{r_i},
$$
它是两个互不相关的类氢原子（$Z=2$）之和。

**定理 5.1.1** 若体系的哈密顿算符 $\hat H=\hat H_1+\hat H_2+\cdots+\hat H_n$，各 $\hat H_i$ 只含互不相同的独立变量，$\hat H_i\psi_i=E_i\psi_i$，则

$$
\Psi=\psi_1\psi_2\cdots\psi_n,\qquad E=E_1+E_2+\cdots+E_n
$$
是 $\hat H$ 的本征函数与本征值。

**证明** $\hat H_i$ 只作用于 $\psi_i$，所以 $\hat H\Psi=\sum_i\psi_1\cdots(\hat H_i\psi_i)\cdots\psi_n=\sum_iE_i\Psi=E\Psi$。$\square$

乘积形式 $\Psi=\psi_1\psi_2\cdots\psi_n$ 称为 Hartree 乘积（Hartree product）。

**定义 5.1.1** 用单电子波函数（轨道）的乘积 $\Psi(\boldsymbol{r}_1,\dots,\boldsymbol{r}_N)=\prod_{i=1}^N\psi_i(\boldsymbol{r}_i)$ 近似真实的多电子波函数，称为**轨道近似**。

忽略电子排斥时，氦原子的波函数就是两个 $Z=2$ 的类氢轨道之积 $\Psi^{(0)}=\psi_{n_1l_1m_{l1}}(\boldsymbol{r}_1)\psi_{n_2l_2m_{l2}}(\boldsymbol{r}_2)$，能量为 $E^{(0)}=-2\big(\frac{1}{n_1^2}+\frac{1}{n_2^2}\big)$。基态 $1\mathrm{s}^2$ 的 $E^{(0)}=-4\,E_{\mathrm{h}}$。能量的一阶修正是微扰在零级波函数下的期望值。

**定义 5.1.2** 积分

$$
J=\Big\langle\psi_a(1)\psi_b(2)\Big\vert\frac{1}{r_{12}}\Big\vert\psi_a(1)\psi_b(2)\Big\rangle=\int\frac{\lvert\psi_a(\boldsymbol{r}_1)\rvert^2\,\lvert\psi_b(\boldsymbol{r}_2)\rvert^2}{r_{12}}\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2
$$
称为轨道 $a$ 与 $b$ 之间的 **Coulomb 积分**。

$\lvert\psi_a(\boldsymbol{r}_1)\rvert^2$ 与 $\lvert\psi_b(\boldsymbol{r}_2)\rvert^2$ 分别是电子 1、2 出现在 $\boldsymbol{r}_1$、$\boldsymbol{r}_2$ 处的概率密度，被积函数就是两个体积元 $\mathrm{d}\tau_1$、$\mathrm{d}\tau_2$ 中电荷之间的经典静电排斥，所以 $J$ 是两个轨道中的电子云之间的总排斥能，恒为正。对 $Z$ 的类氢 1s 轨道可以解析计算 $J_{1\mathrm{s}1\mathrm{s}}=\frac58Z$，氦原子为 $\frac54E_{\mathrm{h}}$。于是基态能量为

$$
E\approx E^{(0)}+E^{(1)}=-4+\frac54=-\frac{11}{4}\,E_{\mathrm{h}}=-2.75\,E_{\mathrm{h}}\approx-74.8\,\mathrm{eV}.
$$
实验值是氦的第一与第二电离能之和的负值，$-(24.587+54.418)\,\mathrm{eV}=-79.005\,\mathrm{eV}=-2.9034\,E_{\mathrm{h}}$（约 $-7623\,\mathrm{kJ\,mol^{-1}}$）。思路是对的，但误差约 5%：微扰 $1/r_{12}$ 并不小，一阶微扰理论不够可靠。

### 5.1.3. 变分法：有效核电荷

一个电子会部分抵消原子核对另一个电子的吸引。把这一点写进试探函数：仍用 1s 轨道的乘积，但核电荷取可调参数 $\zeta$，

$$
\Psi=\phi_{1\mathrm{s}}(1)\phi_{1\mathrm{s}}(2)=\frac{\zeta^3}{\pi}\mathrm{e}^{-\zeta(r_1+r_2)} .
$$
它是核电荷为 $\zeta$ 的两个类氢原子的基态，所以把式 (5.1) 改写成

$$
\hat H=\Big(-\frac12\nabla_1^2-\frac{\zeta}{r_1}\Big)+\Big(-\frac12\nabla_2^2-\frac{\zeta}{r_2}\Big)+\frac{\zeta-2}{r_1}+\frac{\zeta-2}{r_2}+\frac{1}{r_{12}},
$$
逐项计算变分能量 $E(\zeta)=\langle\Psi\vert\hat H\vert\Psi\rangle$（**Rayleigh 商**，$\Psi$ 已归一化）：

- 前两项各为核电荷 $\zeta$ 的类氢基态能量 $-\frac12\zeta^2$；
- 由位力定理（[6.2.4](/6.2.4#thm-4.2.1)），核电荷 $\zeta$ 的类氢基态有 $\langle-\zeta/r\rangle=2E=-\zeta^2$，所以 $\langle1/r_i\rangle=\zeta$，中间两项共为 $2(\zeta-2)\zeta$；
- 最后一项是核电荷 $\zeta$ 的 1s–1s Coulomb 积分 $\frac58\zeta$。

合起来

$$
E(\zeta)=-\zeta^2+2\zeta(\zeta-2)+\frac58\zeta=\zeta^2-\frac{27}{8}\zeta .
\tag{5.2}
$$
由变分原理（[6.2.3](/6.2.3)），$E(\zeta)$ 是真实基态能量的上界，取 $\mathrm{d}E/\mathrm{d}\zeta=0$ 得最优参数

$$
\zeta=\frac{27}{16}=1.6875,\qquad E=-\Big(\frac{27}{16}\Big)^2\approx-2.848\,E_{\mathrm{h}}\approx-77.49\,\mathrm{eV}.
$$
结果比一阶微扰（$-2.75\,E_{\mathrm{h}}$）更接近实验值。$\zeta<Z$ 有清楚的物理意义：每个电子感受到的核电荷被另一个电子屏蔽掉 $\frac{5}{16}$，$\zeta$ 就是**有效核电荷**，这一认识在 §5.5 推广到所有多电子原子。

![氦原子的变分能量 $E(\zeta)=\zeta^2-\frac{27}{8}\zeta$（原子单位）。$\zeta=Z=2$ 处等于一阶微扰的结果；最小值在 $\zeta=27/16$；虚线为非相对论精确能量 $-2.9037\,E_{\mathrm{h}}$，所有试探能量都在它之上](./plots/helium-variation.py)

## 5.2. 氦原子的激发态

激发态揭示了新的物理。第一激发态中两个电子占据不同的轨道 $a$ 与 $b$（如 1s 与 2s），轨道近似给出两个函数

$$
a(1)b(2)\qquad\text{与}\qquad b(1)a(2),
$$
它们在参考体系 $\hat H^{(0)}$ 中能量简并，都等于 $E_a+E_b$。以这两个正交归一的函数为基做线性变分（Ritz 方法，[6.2.3](/6.2.3)），矩阵元为

$$
\begin{aligned}
H_{11}&=\Big\langle a(1)b(2)\Big\vert\hat h_1+\hat h_2+\frac{1}{r_{12}}\Big\vert a(1)b(2)\Big\rangle=E_a+E_b+J=H_{22},\\
H_{12}&=\Big\langle a(1)b(2)\Big\vert\hat h_1+\hat h_2+\frac{1}{r_{12}}\Big\vert b(1)a(2)\Big\rangle=\Big\langle a(1)b(2)\Big\vert\frac{1}{r_{12}}\Big\vert b(1)a(2)\Big\rangle=H_{21},
\end{aligned}
$$
$H_{12}$ 中单电子算符的贡献因 $a$、$b$ 正交而为零。

**定义 5.2.1** 积分

$$
K=\Big\langle a(1)b(2)\Big\vert\frac{1}{r_{12}}\Big\vert b(1)a(2)\Big\rangle=\int\frac{\psi_a^*(\boldsymbol{r}_1)\psi_b^*(\boldsymbol{r}_2)\,\psi_b(\boldsymbol{r}_1)\psi_a(\boldsymbol{r}_2)}{r_{12}}\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2
$$
称为轨道 $a$ 与 $b$ 之间的**交换积分**。

与 Coulomb 积分一样，交换积分也是正的。久期行列式

$$
\begin{vmatrix}E_a+E_b+J-E&K\\K&E_a+E_b+J-E\end{vmatrix}=0
$$
给出

$$
E_\pm=E_a+E_b+J\pm K,\qquad
\Psi_\pm(1,2)=\frac{1}{\sqrt2}\big[a(1)b(2)\pm b(1)a(2)\big].
\tag{5.3}
$$
电子排斥消除了参考体系中的简并，两个线性组合的能量相差 $2K$。$\Psi_+$ 在交换两个电子时对称，$\Psi_-$ 反对称：

$$
\Psi_\pm(2,1)=\pm\Psi_\pm(1,2).
$$
这一对称性极其重要。

交换积分没有经典类比，应看作对 Coulomb 积分的量子力学修正。考察两个电子靠近时的概率就可以理解它：$\boldsymbol{r}_1=\boldsymbol{r}_2$ 时 $\Psi_-=0$，两个电子出现在同一点的概率为零；$\Psi_+$ 不但不为零，反而比简单乘积的概率更大。

**定义 5.2.2** 交换反对称的空间波函数中，两个电子相互靠近（$\boldsymbol{r}_1\approx\boldsymbol{r}_2$）时概率密度 $\lvert\Psi\rvert^2$ 趋于零的区域称为 **Fermi 空穴**。

Fermi 空穴是纯粹的量子力学效应，来自波函数的交换对称性，与电子带电无关：即使是"不带电的电子"也会有 Fermi 空穴。由于它，$\Psi_-$ 中的电子倾向于彼此回避，排斥能由 $J$ 降为 $J-K$；$\Psi_+$ 中的电子倾向于靠近，排斥能升为 $J+K$。

![一维箱中两个粒子分别占据 $n=1$（$a$）与 $n=2$（$b$）轨道时的两粒子概率密度。左、中：$\lvert\Psi_+\rvert^2$ 与 $\lvert\Psi_-\rvert^2$ 随 $(x_1,x_2)$ 的分布，虚线为 $x_1=x_2$；$\Psi_-$ 在对角线上为零。右：两粒子间距的概率密度，$\Psi_-$ 在小间距处被挖空（Fermi 空穴），$\Psi_+$ 则在那里最大](./plots/fermi-hole.py)

## 5.3. 氦原子光谱

现在已知：基态 $1\mathrm{s}^2$ 只有一个空间函数，能量 $2E_{1\mathrm{s}}+J$（微扰或变分的结果都是这一形式）；激发组态 $a^1b^1$ 有 $\Psi_\pm$ 两个态，能量差 $2K$，光谱中应能看到这一分裂。两个电子同时激发的能量超过电离能，所以只需考虑单电子激发的组态 $1\mathrm{s}^1n l^1$：$1\mathrm{s}^12\mathrm{s}^1$ 给出 S 态，$1\mathrm{s}^12\mathrm{p}^1$ 给出 P 态，等等。

还要考虑选律。$\Psi_+$ 与 $\Psi_-$ 之间的**跃迁偶极矩**为

$$
\boldsymbol{p}_{+-}=-e\int\Psi_+^*(\boldsymbol{r}_1,\boldsymbol{r}_2)\,(\boldsymbol{r}_1+\boldsymbol{r}_2)\,\Psi_-(\boldsymbol{r}_1,\boldsymbol{r}_2)\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2 .
$$
两电子的电偶极算符 $-e(\boldsymbol{r}_1+\boldsymbol{r}_2)$ 交换对称，被积函数因而交换反对称；而积分值不可能依赖于积分变量的命名（交换 $\boldsymbol{r}_1$ 与 $\boldsymbol{r}_2$ 不改变积分），所以积分只能为零：电偶极跃迁只能发生在空间波函数交换对称性相同的态之间。

再加上自旋。两个电子的总自旋 $S=1$（三重态，交换对称）或 $S=0$（单重态，交换反对称）（[6.2.4](/6.2.4#sec-4.4.3)）。电偶极算符与自旋无关，所以单看空间部分与选律，$\Psi_+$ 与 $\Psi_-$ 都应该各有单重态与三重态，即每个激发组态应有 $\Psi_+$ 单重、$\Psi_+$ 三重、$\Psi_-$ 单重、$\Psi_-$ 三重四类状态。

实验光谱确实分成两组互不跃迁的状态：只含单重态的仲氦（parahelium）与只含三重态的正氦（orthohelium），历史上曾被当作两种不同的氦。但分析发现：

$$
\text{所有 }\Psi_+\text{ 都是单重态，所有 }\Psi_-\text{ 都是三重态。}
$$
预期的状态有一半不存在。例如 $1\mathrm{s}^12\mathrm{p}^1$ 只有 $^1\mathrm{P}$（$\Psi_+$）与 $^3\mathrm{P}$（$\Psi_-$），而且三重态能量较低（$E_-=E_a+E_b+J-K$）；基态 $1\mathrm{s}^2$ 的空间函数对称，只能是单重态 $^1\mathrm{S}$。两组状态之间不跃迁，也就是选律 $\Delta S=0$。

![氦原子最低的几个能级（实验值，以基态为零点；纵轴中断）。左侧为单重态（仲氦），右侧为三重态（正氦）；同一组态的三重态都低于单重态，差值为 $2K$。箭头表示允许的跃迁，只发生在同一多重度的状态之间](./plots/helium-levels.py)

## 5.4. Pauli 原理与全同粒子

### 5.4.1. Pauli 原理

要解释氦原子光谱中消失的一半状态，必须引入自然界一条全新的基本规律。把空间与自旋合在一起写出 $1\mathrm{s}^1n\mathrm{p}^1$ 的全部组合：

| 空间部分 | $\chi_{0,0}$（反对称） | $\chi_{1,M_S}$（对称，$M_S=1,0,-1$） |
|---|---|---|
| $\Psi_+$（对称） | $\Psi_+\chi_{0,0}$：观测到 | $\Psi_+\chi_{1,M_S}$：不存在 |
| $\Psi_-$（反对称） | $\Psi_-\chi_{0,0}$：不存在 | $\Psi_-\chi_{1,M_S}$：观测到 |

观测到的状态有一个共同特征：包含自旋的总波函数都是交换反对称的。

**定理 5.4.1（Pauli 原理）** 多电子体系包含自旋的总波函数，在交换任意两个电子的全部坐标（空间与自旋）时必须反对称。更一般地，对**全同粒子**：

- 交换任意一对全同的**费米子**，总波函数变号，$\Psi(1,2)=-\Psi(2,1)$；
- 交换任意一对全同的**玻色子**，总波函数不变，$\Psi(1,2)=\Psi(2,1)$。

在非相对论量子力学中，Pauli 原理是一条额外的基本假设（第 1 章所说的多粒子体系的附加假设，[6.2.1](/6.2.1)）。它有更深的根源：相对论量子场论中的自旋–统计定理表明，要求能量有下界与因果性，半整数自旋的粒子就必须服从反对称、整数自旋的必须服从对称。对化学而言，它就是对氦光谱等实验事实简洁而优雅的总结，对物质的结构与性质影响深远，且从未发现被违背。

**推论 5.4.1（Pauli 不相容原理）** 两个电子不能处于同一个状态（占据同一个自旋轨道）。

**证明** 设两个电子的自旋相同，如 $\alpha(1)\alpha(2)$，自旋函数对称，由定理 5.4.1 空间函数必须反对称，$\frac{1}{\sqrt2}[a(1)b(2)-b(1)a(2)]$。若 $a=b$，它处处为零，这样的状态不存在。$\square$

所以两个电子占据同一空间轨道时必须配对：自旋相反。准确地说，"自旋相反"不是指自旋函数为 $\alpha(1)\beta(2)$ 或 $\beta(1)\alpha(2)$，而是指反对称的单重态 $\chi_{0,0}$。这就是 [5.5.4](/5.5.4#sec-4.3.2) 中 **Pauli 不相容原理**的来源：它是 Pauli 原理在轨道近似下的推论。

### 5.4.2. Slater 行列式

氦原子基态的总波函数为空间对称函数与单重态之积：

$$
\Psi(1,2)=\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\psi_{1\mathrm{s}}(\boldsymbol{r}_2)\cdot\frac{1}{\sqrt2}\big[\alpha(1)\beta(2)-\beta(1)\alpha(2)\big]
=\frac{1}{\sqrt2}\begin{vmatrix}\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\alpha(1)&\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\beta(1)\\\psi_{1\mathrm{s}}(\boldsymbol{r}_2)\alpha(2)&\psi_{1\mathrm{s}}(\boldsymbol{r}_2)\beta(2)\end{vmatrix}.
$$
用自旋轨道（[6.2.4](/6.2.4#def-4.4.1)）$\psi_{1\mathrm{s}}^\alpha(1)=\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\alpha(1)$、$\psi_{1\mathrm{s}}^\beta(1)=\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\beta(1)$ 可以写得更简洁。**行列式**巧妙地体现了反对称性：交换电子 1 与 2 就是交换行列式的两行，行列式变号；若两个电子占据同一自旋轨道，两列相同，行列式为零，与 Pauli 不相容原理一致。

**定义 5.4.1** 由 $N$ 个正交归一的自旋轨道 $\psi_1,\dots,\psi_N$ 构成的 $N$ 电子波函数

$$
\Psi(1,2,\dots,N)=\frac{1}{\sqrt{N!}}\begin{vmatrix}
\psi_1(1)&\psi_1(2)&\cdots&\psi_1(N)\\
\psi_2(1)&\psi_2(2)&\cdots&\psi_2(N)\\
\vdots&\vdots&&\vdots\\
\psi_N(1)&\psi_N(2)&\cdots&\psi_N(N)
\end{vmatrix}
$$
称为 **Slater 行列式**，常只写对角元，简记为 $\Psi=\frac{1}{\sqrt{N!}}\det\lvert\psi_1(1)\psi_2(2)\cdots\psi_N(N)\rvert$。

这里同一行是同一自旋轨道，同一列是同一电子（转置的写法等价）。Slater 行列式对任意一对电子的交换反对称，且任意两个自旋轨道相同时为零。它是满足 Pauli 原理的轨道近似波函数。

**例 5.4.1** 写出 Li 原子基态组态 $1\mathrm{s}^22\mathrm{s}^1$ 的 Slater 行列式。

三个电子占据自旋轨道 $\psi_{1\mathrm{s}}^\alpha$、$\psi_{1\mathrm{s}}^\beta$、$\psi_{2\mathrm{s}}^\alpha$（也可以取 $\psi_{2\mathrm{s}}^\beta$，两者简并）：

$$
\Psi(1,2,3)=\frac{1}{\sqrt{3!}}\begin{vmatrix}
\psi_{1\mathrm{s}}^\alpha(1)&\psi_{1\mathrm{s}}^\alpha(2)&\psi_{1\mathrm{s}}^\alpha(3)\\
\psi_{1\mathrm{s}}^\beta(1)&\psi_{1\mathrm{s}}^\beta(2)&\psi_{1\mathrm{s}}^\beta(3)\\
\psi_{2\mathrm{s}}^\alpha(1)&\psi_{2\mathrm{s}}^\alpha(2)&\psi_{2\mathrm{s}}^\alpha(3)
\end{vmatrix}
=\frac{1}{\sqrt6}\det\big\lvert\psi_{1\mathrm{s}}^\alpha(1)\,\psi_{1\mathrm{s}}^\beta(2)\,\psi_{2\mathrm{s}}^\alpha(3)\big\rvert .
$$
第三个电子不能再进入 1s（否则有两行相同），只能进入 2s：周期表第二周期由此开始。

:::

若两个电子的自旋态是对称的三重态，空间函数必然反对称，电子彼此回避（Fermi 空穴）。所以自旋平行的电子倾向于互相避开，这种效应称为自旋相关（spin correlation）。它的直接后果是：同一组态产生的三重态能量低于单重态。原因不是自旋之间有直接的相互作用，而是 Pauli 原理通过自旋相关改变了电子的空间分布，从而降低了 Coulomb 排斥。这就是 **Hund 规则**的物理基础（§5.6、[6.2.6](/6.2.6#sec-6.3)）。

## 5.5. 多电子原子的近似

### 5.5.1. 多电子原子的哈密顿算符

在原子单位下，核电荷为 $Z$ 的 $N$ 电子原子的电子哈密顿算符为

$$
\hat H=\sum_{i=1}^N\Big(-\frac12\nabla_i^2-\frac{Z}{r_i}\Big)+\frac12\sum_{i=1}^N\sum_{j\ne i}\frac{1}{r_{ij}}=\sum_{i=1}^N\hat h_i+\sum_{i<j}\frac{1}{r_{ij}} .
\tag{5.4}
$$
$\hat h_i$ 包含第 $i$ 个电子的动能与原子核对它的吸引，只含一个电子的坐标，称为单电子算符；$1/r_{ij}$ 只与两个电子的相对坐标有关，称为双电子算符（这里核质量取无穷大，电子质量直接用 $m_{\mathrm{e}}$）。已有的工具是：核电荷 $Z$ 的类氢原子轨道（加上自旋为 $1\mathrm{s}\alpha$、$2\mathrm{p}\beta$……），以及满足 Pauli 原理的 Slater 行列式。但还要回答：多电子原子中轨道近似还成立吗？成立的话，轨道怎样求？求出后电子怎样占据？

### 5.5.2. 独立粒子近似

双电子算符使 $\hat H$ 不能写成单电子算符之和，定理 5.1.1 不能直接用。为此引入下面的近似。

**定义 5.5.1** 把多电子体系中的每个电子看作在原子核与其他电子构成的有效平均势场中独立运动，称为**独立粒子近似**。第 $i$ 个电子感受到的平均势场是其他电子对它的瞬时作用对其他电子状态的统计平均：

$$
V_i(\boldsymbol{r}_i)=\Big\langle\sum_{j\ne i}\frac{1}{r_{ij}}\Big\rangle_{j},
$$
下标 $j$ 表示对电子 $j$ 的坐标求平均，结果只含 $\boldsymbol{r}_i$。

独立粒子近似也称平均场近似。此时 $\hat H\approx\sum_i[\hat h_i+V_i(\boldsymbol{r}_i)]$ 是单电子算符之和，可以应用轨道近似，得到单电子 Schrödinger 方程

$$
\big[\hat h_i+V_i(\boldsymbol{r}_i)\big]\psi_i(\boldsymbol{r}_i)=\varepsilon_i\psi_i(\boldsymbol{r}_i).
\tag{5.5}
$$
它的解 $\psi_i$ 是单个电子在平均势场中运动的波函数，即（原子）轨道，本征值 $\varepsilon_i$ 称为轨道能。总能量不是轨道能的简单加和：每个 $\varepsilon_i$ 都包含该电子与其他所有电子的排斥，求和时每对电子的排斥被计算了两次，须减去一次，

$$
E=\sum_i\varepsilon_i-\frac12\sum_i\langle V_i\rangle .
$$
总波函数写成这些自旋轨道的 Slater 行列式。剩下的问题是：$V_i$ 的具体形式是什么，怎样求解式 (5.5)，以及 $N$ 个电子占据哪些轨道。

### 5.5.3. 中心场近似

**定义 5.5.2** 假设电子 $i$ 受到的其他电子的平均作用是以原子核为中心的球对称势场，$V_i(\boldsymbol{r}_i)\approx V_i(r_i)$，称为**中心场近似**。

此时单电子方程

$$
\Big[-\frac12\nabla_i^2-\frac{Z}{r_i}+V_i(r_i)\Big]\psi_i=\varepsilon_i\psi_i
$$
仍是中心力场问题，分离变量后角向部分与类氢原子完全相同（[6.2.4](/6.2.4#sec-4.1.2)），径向方程只多了 $V_i(r_i)$ 一项。所以多电子原子的轨道仍为 $\psi=R_{nl}(r)Y_l^{m_l}(\theta,\varphi)$，仍由 $n,l,m_l$ 标记，s、p、d、f 的形状不变；但 $V_i(r)$ 不再是 $1/r$ 势，能量不仅与 $n$ 有关，也与 $l$ 有关，记作 $E_{nl}$：$n$ 相同时 $l$ 越大，$E_{nl}$ 越高。

### 5.5.4. 屏蔽模型

要具体求出 $R_{nl}$ 与 $E_{nl}$，需要 $V_i(r)$ 的形式。Slater 于 1930 年提出屏蔽模型：其他电子对电子 $i$ 的排斥的总效果相当于一个以原子核为中心的球对称静电场，即抵消了一部分核电荷。电子 $j$ 对电子 $i$ 的排斥近似为

$$
V_j(r_i)=\frac{\sigma_j}{r_i},
$$
相当于在原子核上放置电荷 $-\sigma_j$；总**屏蔽常数** $\sigma=\sum_{j\ne i}\sigma_j$。单电子方程成为类氢形式

$$
\Big(-\frac12\nabla_i^2-\frac{Z-\sigma}{r_i}\Big)\psi_i=\varepsilon_i\psi_i,\qquad
\varepsilon_i=-\frac{Z_{\mathrm{eff}}^2}{2n^2},\quad Z_{\mathrm{eff}}=Z-\sigma ,
$$
$Z_{\mathrm{eff}}$ 是**有效核电荷**（氦原子的 $\zeta=27/16$ 就是一例）。$\sigma$ 与 $n$、$l$ 都有关，所以轨道能也与两者有关。估算 $\sigma$ 的经验方法是 **Slater 规则**（[6.1.2](/6.1.2#sec-2.3.1)）。$n$、$l$ 的影响可以从两方面理解：

1. **屏蔽效应**：电子离核越远，被内层电子屏蔽得越多，$Z_{\mathrm{eff}}$ 越小，能量越高。$l$ 相同时 $\langle r\rangle$ 随 $n$ 增大（[6.2.4](/6.2.4#sec-4.2.3)），所以 $E_{1\mathrm{s}}<E_{2\mathrm{s}}<E_{3\mathrm{s}}<\cdots$。但若只看 $\langle r\rangle$，$n$ 相同时 $l$ 越大 $\langle r\rangle$ 越小，应该能量越低，与事实相反。
2. **钻穿效应**：径向分布函数有 $n-l$ 个峰；$n$ 相同时 $l$ 越小，峰越多，最内侧的峰钻得越深、越靠近原子核。这个峰虽小，但几乎不受屏蔽，势能很低。所以 $n$ 相同时 $E_{n\mathrm{s}}<E_{n\mathrm{p}}<E_{n\mathrm{d}}<E_{n\mathrm{f}}$。

$n$ 与 $l$ 同时变化时，徐光宪从光谱数据中归纳出如下近似规律：

- 原子的外层电子，$n+0.7l$ 越大，能量越高；
- 离子的外层电子，$n+0.4l$ 越大，能量越高；
- 原子或离子较深的内层电子，能量高低基本取决于 $n$。

把 $n+0.7l$ 整数部分相同的轨道归为一个能级组，分组和次序为

$$
\lvert1\mathrm{s}\rvert\;2\mathrm{s},2\mathrm{p}\;\vert\;3\mathrm{s},3\mathrm{p}\;\vert\;4\mathrm{s},3\mathrm{d},4\mathrm{p}\;\vert\;5\mathrm{s},4\mathrm{d},5\mathrm{p}\;\vert\;6\mathrm{s},4\mathrm{f},5\mathrm{d},6\mathrm{p}\;\vert\;7\mathrm{s},5\mathrm{f},6\mathrm{d},\dots
$$
（如 $3\mathrm{d}$：$3+1.4=4.4$，与 4s、4p 同组），每组对应周期表的一个周期。这一规律虽粗略，却很有用；但轨道能还受电子占据数、自旋排布（电子相关）与相对论效应等影响，例如过渡金属离子中 3d 低于 4s（[6.1.2](/6.1.2#sec-2.3.1)）。

## 5.6. 自洽场方法

### 5.6.1. Hartree 方法

屏蔽模型用经验参数表示平均势场。Hartree 于 1928 年提出直接由轨道计算平均势场：电子 $j$ 的电荷分布为 $\lvert\psi_j\rvert^2$，它对位于 $\boldsymbol{r}_i$ 的电子的平均排斥为

$$
V_i(\boldsymbol{r}_i)=\sum_{j\ne i}\int\frac{\lvert\psi_j(\boldsymbol{r}_j)\rvert^2}{r_{ij}}\,\mathrm{d}\tau_j .
$$
代入式 (5.5) 得 Hartree 方程

$$
\Big[-\frac12\nabla_i^2-\frac{Z}{r_i}+\sum_{j\ne i}\int\frac{\lvert\psi_j\rvert^2}{r_{ij}}\,\mathrm{d}\tau_j\Big]\psi_i(\boldsymbol{r}_i)=\varepsilon_i\psi_i(\boldsymbol{r}_i),\qquad i=1,\dots,N .
$$
方程中的势场依赖于待求的轨道本身，只能迭代求解。

**算法 5.6.1（自洽场迭代）**

1. 给出 $N$ 个归一化轨道的初始猜测 $\psi_j^{(0)}$（例如类氢轨道），由它们计算平均势场 $V_i$；
2. 求解单电子方程，得到一组新的轨道 $\psi_j^{(1)}$；
3. 用新轨道重新计算 $V_i$，再求解，如此循环（迭代）；
4. 直到新得到的轨道（或能量）与本轮开始时的差别小于设定的阈值（收敛），此时轨道产生的势场与轨道本身相互一致。

:::

满足这一条件的势场称为自洽场，这种求解方法称为自洽场方法（self-consistent field method），简称 SCF。

### 5.6.2. Hartree–Fock 方法

Hartree 乘积不满足 Pauli 原理。Fock 与 Slater 改用 Slater 行列式作为总波函数，得到 Hartree–Fock（HF）方程，其解称为 HF 轨道；这一方法称为 Hartree–Fock 方法（Hartree–Fock method）。以两个电子为例，设自旋轨道为 $\phi_1\eta_1$ 与 $\phi_2\eta_2$（$\phi$ 为空间部分，$\eta$ 为自旋部分），

$$
\Psi(1,2)=\frac{1}{\sqrt2}\big[\phi_1(1)\eta_1(1)\,\phi_2(2)\eta_2(2)-\phi_1(2)\eta_1(2)\,\phi_2(1)\eta_2(1)\big].
$$
两电子的平均排斥 $\bar V=\langle\Psi\vert1/r_{12}\vert\Psi\rangle$ 展开为四项。$1/r_{12}$ 与自旋无关，自旋部分可以单独积分；两个"直接项"只差电子编号，相等，两个"交叉项"也相等，于是

$$
\bar V=\int\frac{\lvert\phi_1(1)\rvert^2\lvert\phi_2(2)\rvert^2}{r_{12}}\,\mathrm{d}\tau
-\langle\eta_1\vert\eta_2\rangle^2\int\frac{\phi_1^*(1)\phi_2^*(2)\,\phi_1(2)\phi_2(1)}{r_{12}}\,\mathrm{d}\tau
=J_{12}-\delta_{\eta_1\eta_2}K_{12}.
$$
第一项是 Coulomb 积分；第二项中，两个自旋不同时自旋函数正交，该项为零，只有两个电子自旋相同时它才存在，等于交换积分。所以：

- 交换积分只在自旋平行的电子之间出现，它使自旋平行的电子之间的排斥减小、体系更稳定，这就是 §5.4.2 的自旋相关；
- 由于自旋相关，简并轨道中的电子尽可能分占不同轨道并保持自旋平行，这就是 Hund 规则的来源。

推广到 $N$ 电子，以 $i,j$ 标记占据的自旋轨道，$\phi_i$ 为其空间部分：

$$
J_{ij}=\int\frac{\lvert\phi_i(1)\rvert^2\lvert\phi_j(2)\rvert^2}{r_{12}}\,\mathrm{d}\tau_1\mathrm{d}\tau_2,\qquad
K_{ij}=\int\frac{\phi_i^*(1)\phi_j^*(2)\,\phi_i(2)\phi_j(1)}{r_{12}}\,\mathrm{d}\tau_1\mathrm{d}\tau_2,\qquad
h_i=\int\phi_i^*\Big(-\frac12\nabla^2-\frac Zr\Big)\phi_i\,\mathrm{d}\tau .
$$
单个 Slater 行列式的能量为

$$
E=\sum_ih_i+\sum_{i<j}\big(J_{ij}-\delta_{ij}^{\uparrow\uparrow}K_{ij}\big),
\tag{5.6}
$$
其中 $\delta_{ij}^{\uparrow\uparrow}$ 在自旋轨道 $i$、$j$ 的自旋相同时为 1，否则为 0。$J$ 的项数等于电子对数，不为零的 $K$ 的项数等于自旋相同的电子对数。HF 轨道的轨道能为

$$
\varepsilon_i=h_i+\sum_{j\ne i}\big(J_{ij}-\delta_{ij}^{\uparrow\uparrow}K_{ij}\big),
$$
即该电子的动能与核吸引能，加上它与其他所有电子的平均排斥。对 $\varepsilon_i$ 求和时电子对的排斥被算了两次，所以

$$
E=\sum_i\varepsilon_i-\sum_{i<j}\big(J_{ij}-\delta_{ij}^{\uparrow\uparrow}K_{ij}\big).
\tag{5.7}
$$

**例 5.6.1** 写出 Li（$1\mathrm{s}^22\mathrm{s}^1$）与 C（$1\mathrm{s}^22\mathrm{s}^22\mathrm{p}^2$，两个 2p 电子分占两个 p 轨道、自旋平行）基态的总能量表达式。

Li 的三个自旋轨道为 $1\mathrm{s}\alpha$、$1\mathrm{s}\beta$、$2\mathrm{s}\alpha$，电子对为 $(1\mathrm{s}\alpha,1\mathrm{s}\beta)$、$(1\mathrm{s}\alpha,2\mathrm{s}\alpha)$、$(1\mathrm{s}\beta,2\mathrm{s}\alpha)$，只有第二对自旋相同：

$$
E_{\mathrm{Li}}=2h_{1\mathrm{s}}+h_{2\mathrm{s}}+J_{1\mathrm{s}1\mathrm{s}}+2J_{1\mathrm{s}2\mathrm{s}}-K_{1\mathrm{s}2\mathrm{s}} .
$$
C 有 6 个电子、15 对。逐类计数（$J_{2\mathrm{p}2\mathrm{p}}$、$K_{2\mathrm{p}2\mathrm{p}}$ 指两个不同 2p 轨道之间的积分）：

$$
\begin{aligned}
E_{\mathrm{C}}={}&2h_{1\mathrm{s}}+2h_{2\mathrm{s}}+2h_{2\mathrm{p}}
+J_{1\mathrm{s}1\mathrm{s}}+4J_{1\mathrm{s}2\mathrm{s}}+4J_{1\mathrm{s}2\mathrm{p}}+J_{2\mathrm{s}2\mathrm{s}}+4J_{2\mathrm{s}2\mathrm{p}}+J_{2\mathrm{p}2\mathrm{p}}\\
&-2K_{1\mathrm{s}2\mathrm{s}}-2K_{1\mathrm{s}2\mathrm{p}}-2K_{2\mathrm{s}2\mathrm{p}}-K_{2\mathrm{p}2\mathrm{p}} .
\end{aligned}
$$
例如两个 2p 电子都是 $\alpha$，各与 $1\mathrm{s}\alpha$、$2\mathrm{s}\alpha$ 自旋相同，给出 $2K_{1\mathrm{s}2\mathrm{p}}$ 与 $2K_{2\mathrm{s}2\mathrm{p}}$，两者之间还有一个 $K_{2\mathrm{p}2\mathrm{p}}$。

:::

上面的表达式要在解出 HF 轨道后才能具体计算。HF 方程同样用自洽场方法求解：先给出初始轨道，在这组轨道的表象中计算 HF 方程中算符的矩阵（Fock 矩阵），对角化得到新的轨道，再计算新的 Fock 矩阵，迭代至收敛。

### 5.6.3. Koopmans 定理与电子相关

HF 轨道能有直接的物理意义。

**定理 5.6.1（Koopmans 定理）** 若从 $N$ 电子体系的 HF 行列式中移去自旋轨道 $k$ 上的电子，而其余轨道保持不变，所得 $N-1$ 电子体系的能量与原体系之差为 $-\varepsilon_k$。因此占据轨道的轨道能的负值近似等于从该轨道电离的电离能：$I_k\approx-\varepsilon_k$。

**证明** 由式 (5.6)，移去电子 $k$ 后，减少的项恰好是 $h_k$ 与所有含 $k$ 的电子对 $\sum_{j\ne k}(J_{kj}-\delta_{kj}^{\uparrow\uparrow}K_{kj})$，两者之和就是 $\varepsilon_k$。$\square$

"其余轨道不变"忽略了电离后电子的重新分布（轨道弛豫，使真实电离能更小），HF 方法本身又忽略了下面所说的电子相关（使真实电离能更大），两种误差部分抵消，所以 Koopmans 定理对最高占据轨道的估计相当好。例如 Ne 的 2p 轨道能约 $-0.850\,E_{\mathrm{h}}=-23.1\,\mathrm{eV}$，实验第一电离能为 $21.6\,\mathrm{eV}$。光电子能谱测得的电离能也因此可以与轨道能对照（[6.4](/6.4)）。

HF 方法不含任何经验参数，是一种从头算（ab initio）或第一性原理（first-principles）方法。但它基于独立粒子近似，每个电子只感受其他电子的平均场：自旋平行的电子之间已因反对称性而相互回避（Fermi 空穴），自旋相反的电子却没有体现瞬时的相互回避。HF 中缺失的这部分电子–电子相互作用称为电子相关（electron correlation），对应的能量差 $E_{\text{精确}}-E_{\mathrm{HF}}$ 称为相关能。氦原子的 HF 极限能量为 $-2.8617\,E_{\mathrm{h}}$，精确（非相对论）能量为 $-2.9037\,E_{\mathrm{h}}$，相关能约 $-0.042\,E_{\mathrm{h}}\approx-1.1\,\mathrm{eV}$，只占总能量的 1.4%，却与化学反应能同一量级。计算电子相关需要更高级的方法（[6.2.14](/6.2.14)）。

## 5.7. 核外电子排布与周期律

由自洽场方法得到原子轨道及其能量顺序后，原子基态的**电子组态**由三条规则决定（[6.1.2](/6.1.2#sec-2.3.2)）：

- **Pauli 不相容原理**：一个原子轨道最多容纳两个电子，且自旋相反（推论 5.4.1）；
- **能量最低原理**（构造原理）：在不违反 Pauli 原理的前提下，电子尽可能占据能量最低的轨道，使整个原子的能量最低；
- **Hund 规则**：在简并轨道中，电子尽可能分占不同的轨道，且自旋平行（来自交换积分，§5.6.2）。

Pauli 不相容原理不可违反，优先级最高，其次是能量最低原理和 Hund 规则。1869 年 Mendeleev 发现元素的性质随原子量周期性地变化，现在可以从量子力学理解：电子填充的顺序就是周期表的结构，能级组对应周期，最后填入的轨道类型对应 s、p、d、f 区。几种性质的周期性可以用屏蔽模型半定量地解释（数据与讨论见 [6.1.2](/6.1.2#sec-2.4)）：

- 原子半径：由式 (4.7)，外层轨道的 $\langle r\rangle\propto n^2/Z_{\mathrm{eff}}$。同一周期 $n$ 不变，每增加一个同层电子只增加约 0.35 的屏蔽，$Z_{\mathrm{eff}}$ 增大，半径减小；同一族向下 $n$ 增大，半径增大。
- **电离能**：近似为最外层电子的 $-\varepsilon\approx Z_{\mathrm{eff}}^2/(2n^2)$，同一周期随 $Z_{\mathrm{eff}}$ 增大而总体升高，同族随 $n$ 增大而降低；稀有气体处于极大，碱金属处于极小。全满、半满亚层（如 N、P 的 $n\mathrm{p}^3$，Be、Mg 的 $n\mathrm{s}^2$）比后一元素的电离能更高，来自交换稳定化与钻穿的差别。
- **电子亲和能**：理解方式与电离能类似，但受新增电子能否进入低能轨道的限制：卤素最大，稀有气体与 $n\mathrm{s}^2$、$n\mathrm{p}^3$ 组态的元素很小甚至为负。

## 小结

- 氦原子基态的三种近似（原子单位，实验值 $-2.9034\,E_{\mathrm{h}}$）：

  | 方法 | 波函数 | 能量 / $E_{\mathrm{h}}$ |
  |---|---|---|
  | 零级（忽略排斥） | $1\mathrm{s}(1)1\mathrm{s}(2)$，$Z=2$ | $-4$ |
  | 一阶微扰 | 同上，$E=2E_{1\mathrm{s}}+J$，$J=\frac58Z$ | $-2.75$ |
  | 变分（式 (5.2)） | 核电荷 $\zeta=27/16$ | $-2.848$ |
  | Hartree–Fock 极限 | 最优的 1s 轨道 | $-2.862$ |

- 激发组态 $a^1b^1$：$E_\pm=E_a+E_b+J\pm K$（式 (5.3)），Coulomb 积分 $J$（定义 5.1.2）是电子云间的经典排斥，交换积分 $K$（定义 5.2.1）没有经典对应；空间反对称的 $\Psi_-$ 有 Fermi 空穴（定义 5.2.2），能量较低。
- 氦原子光谱：$\Psi_+$ 只与单重态、$\Psi_-$ 只与三重态结合，归纳为 Pauli 原理（定理 5.4.1）：费米子的总波函数交换反对称；推论为 Pauli 不相容原理（推论 5.4.1）。满足它的轨道近似波函数是 Slater 行列式（定义 5.4.1）。
- 多电子原子的近似层次：轨道近似（定义 5.1.1）→ 独立粒子近似（定义 5.5.1）→ 中心场近似（定义 5.5.2，轨道仍为 $R_{nl}Y_l^{m_l}$，能量 $E_{nl}$）→ 屏蔽模型（$Z_{\mathrm{eff}}=Z-\sigma$；屏蔽、钻穿、$n+0.7l$ 规则）或自洽场方法（算法 5.6.1）。
- HF 能量：$E=\sum_ih_i+\sum_{i<j}(J_{ij}-\delta^{\uparrow\uparrow}_{ij}K_{ij})=\sum_i\varepsilon_i-\sum_{i<j}(J_{ij}-\delta^{\uparrow\uparrow}_{ij}K_{ij})$；交换积分只出现在自旋平行的电子之间，是 Hund 规则的来源；$I_k\approx-\varepsilon_k$（Koopmans 定理，定理 5.6.1）；HF 缺失的部分是电子相关。
- 电子排布：Pauli 不相容原理 > 能量最低原理、Hund 规则；周期性由 $n$ 与 $Z_{\mathrm{eff}}$ 的竞争解释。

## 思考题

1. 写出 He 原子第一激发组态 $1\mathrm{s}^12\mathrm{s}^1$ 的全部满足 Pauli 原理的波函数，并用 Slater 行列式表示其中 $M_S=1$ 的一个。

   **答** 单重态 $^1\mathrm{S}$：$\Psi_+\chi_{0,0}=\frac{1}{\sqrt2}[1\mathrm{s}(1)2\mathrm{s}(2)+2\mathrm{s}(1)1\mathrm{s}(2)]\cdot\frac{1}{\sqrt2}[\alpha(1)\beta(2)-\beta(1)\alpha(2)]$，能量 $E_{1\mathrm{s}}+E_{2\mathrm{s}}+J+K$；三重态 $^3\mathrm{S}$：$\Psi_-\chi_{1,M_S}$（$M_S=1,0,-1$），能量 $E_{1\mathrm{s}}+E_{2\mathrm{s}}+J-K$。$M_S=1$ 的态 $\Psi_-\alpha(1)\alpha(2)$ 就是一个 Slater 行列式：

   $$
   \frac{1}{\sqrt2}\begin{vmatrix}1\mathrm{s}(1)\alpha(1)&1\mathrm{s}(2)\alpha(2)\\2\mathrm{s}(1)\alpha(1)&2\mathrm{s}(2)\alpha(2)\end{vmatrix}.
   $$
   而 $M_S=0$ 的单重态与三重态都不是单个行列式，是 $\det\lvert1\mathrm{s}^\alpha2\mathrm{s}^\beta\rvert$ 与 $\det\lvert1\mathrm{s}^\beta2\mathrm{s}^\alpha\rvert$ 的差与和（各乘 $1/\sqrt2$）。

2. 写出 B 原子（$1\mathrm{s}^22\mathrm{s}^22\mathrm{p}^1$）基态的总能量表达式。

   **答** 5 个电子、10 对；2p 电子取 $\alpha$，与 $1\mathrm{s}\alpha$、$2\mathrm{s}\alpha$ 自旋相同：

   $$
   E_{\mathrm{B}}=2h_{1\mathrm{s}}+2h_{2\mathrm{s}}+h_{2\mathrm{p}}+J_{1\mathrm{s}1\mathrm{s}}+4J_{1\mathrm{s}2\mathrm{s}}+2J_{1\mathrm{s}2\mathrm{p}}+J_{2\mathrm{s}2\mathrm{s}}+2J_{2\mathrm{s}2\mathrm{p}}-2K_{1\mathrm{s}2\mathrm{s}}-K_{1\mathrm{s}2\mathrm{p}}-K_{2\mathrm{s}2\mathrm{p}} .
   $$
   检查：$J$ 共 $1+4+2+1+2=10$ 项，等于电子对数；自旋相同的对为 $(1\mathrm{s}\alpha,2\mathrm{s}\alpha)$、$(1\mathrm{s}\beta,2\mathrm{s}\beta)$、$(1\mathrm{s}\alpha,2\mathrm{p}\alpha)$、$(2\mathrm{s}\alpha,2\mathrm{p}\alpha)$，共 4 个 $K$。

3. 氦原子变分计算中，若把有效核电荷 $\zeta$ 理解为"屏蔽"，屏蔽常数是多少？与 Slater 规则的估计（同为 1s 电子的屏蔽贡献 0.30）比较。

   **答** $\sigma=2-\frac{27}{16}=\frac{5}{16}=0.3125$，与 Slater 规则的 0.30 非常接近。Slater 规则正是参照这类变分结果拟合得到的经验参数。

4. 为什么 He 原子 $1\mathrm{s}^12\mathrm{p}^1$ 的 $^3\mathrm{P}$ 态不能通过电偶极跃迁回到基态，而 $^1\mathrm{P}$ 态可以？

   **答** 基态 $1\mathrm{s}^2\ {}^1\mathrm{S}$ 的空间函数对称、自旋为单重态。$^1\mathrm{P}$ 的空间函数 $\Psi_+$ 也对称，跃迁偶极矩可以不为零，发出约 $58.4\,\mathrm{nm}$ 的强紫外线；$^3\mathrm{P}$ 的空间函数 $\Psi_-$ 反对称，与 $\Psi_+$ 之间的跃迁偶极矩恒为零（等价地，$\Delta S\ne0$）。所以 $1\mathrm{s}2\mathrm{s}\ {}^3\mathrm{S}$ 等三重态寿命很长（$1\mathrm{s}2\mathrm{s}\ {}^3\mathrm{S}_1$ 是已知寿命最长的原子激发态之一），只能通过很弱的自旋–轨道耦合或碰撞失活。

5. （开放题）Koopmans 定理为什么对电子亲和能（$N+1$ 电子体系）的估计通常很差？

   **答** 思路：用 HF 虚轨道能估计电子亲和能时，轨道弛豫与电子相关两种误差不再相互抵消——加入电子后弛豫使能量降低，相关能的增加也使 $N+1$ 体系更稳定，两者同向，都使真实的电子亲和能大于 $-\varepsilon_{\text{LUMO}}$ 的估计；而且虚轨道本身只是数学上的副产物，用有限基组时并不代表真实的附加电子状态。因此 Koopmans 估计的电子亲和能常常偏小，甚至符号相反。
