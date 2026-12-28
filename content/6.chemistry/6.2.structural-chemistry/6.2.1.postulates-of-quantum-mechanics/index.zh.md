---
title: 量子力学的基本概念与假设
description: 从黑体辐射到物质波的简要回顾；波函数的统计诠释、归一化与品优条件；线性算符、厄米算符的三条性质、可观测量的算符与期望值、原子单位制与氢原子的稳定性、对易子与 Robertson 不确定性关系；Dirac 符号与完备性关系；量子力学的五条基本假设。
---

结构化学用量子力学回答化学的基本问题：原子为什么稳定，化学键为什么形成，分子为什么有确定的形状和光谱。本章建立这套语言。§1.1 简要回顾量子论的诞生，物理细节见量子物理的 [5.5.1](/5.5.1)、[5.5.2](/5.5.2) 与 [5.5.4](/5.5.4)；§1.2 讲波函数；§1.3 是本章的核心，用算符表示可观测量，并由此得到测量、期望值与不确定性关系；§1.4 引入量子化学通用的 Dirac 符号；§1.5 把前面的内容归结为五条基本假设。数学上需要线性代数中的**内积空间**、**Hermite 变换**与**谱定理**（[2.1.12](/2.1.12)、[2.1.13](/2.1.13)）：量子力学的态空间就是一个（通常无穷维的）内积空间，可观测量就是其上的 Hermite 变换。下一章 [6.2.2](/6.2.2) 用这些工具求解平动、振动与转动的模型，[6.2.3](/6.2.3) 讲不能精确求解时的近似方法。

## 1.1. 量子力学的诞生

20 世纪初，经典力学、热力学与电磁学几乎能解释所有已知现象，但黑体辐射的"紫外灾难"与以太漂移实验的零结果是两朵"乌云"；前者导致了量子力学，后者导致了狭义相对论。从 1900 年到 1924 年，人们为解释一系列实验，先后假设某些物理量必须量子化，这套局部修补经典力学的理论称为旧量子论。

### 1.1.1. 黑体辐射与能量的量子化

**黑体**辐射的谱分布与材料无关，是一个普适的理论问题。经典理论把空腔中的电磁场看成驻波振子的集合，频率在 $\nu$ 到 $\nu+\mathrm{d}\nu$ 之间的振子数（计入两个偏振方向）为 $8\pi L^3\nu^2\,\mathrm{d}\nu/c^3$；按**能量均分定理**每个振子的平均能量为 $k_{\mathrm{B}}T$，得到 Rayleigh–Jeans 公式

$$
\rho(\lambda,T)=\frac{8\pi k_{\mathrm{B}}T}{\lambda^4},
$$
它在长波区与实验相符，但 $\lambda\to0$ 时能量密度发散（紫外灾难）。Wien 的经验公式 $\rho=a\lambda^{-5}\mathrm{e}^{-b/\lambda T}$ 则只在短波区正确。

1900 年 Planck 假设频率为 $\nu$ 的振子的能量只能是 $h\nu$ 的整数倍，$\varepsilon_n=nh\nu$（$n=0,1,2,\dots$），即**能量子**假说。振子按 **Boltzmann 分布**占据这些能级，记 $\beta=1/k_{\mathrm{B}}T$、配分和 $S=\sum_n\mathrm{e}^{-\beta nh\nu}=(1-\mathrm{e}^{-\beta h\nu})^{-1}$，则平均能量为

$$
\langle\varepsilon\rangle=\frac{\sum_n nh\nu\,\mathrm{e}^{-\beta nh\nu}}{S}=-\frac{\mathrm{d}\ln S}{\mathrm{d}\beta}=\frac{h\nu}{\mathrm{e}^{h\nu/k_{\mathrm{B}}T}-1}.
$$
分子的求和看似难算，用"对 $\beta$ 求导"的技巧就化成了几何级数的导数。用 $\langle\varepsilon\rangle$ 代替 $k_{\mathrm{B}}T$，就得到 **Planck 辐射公式**

$$
\rho(\lambda,T)=\frac{8\pi hc}{\lambda^5}\,\frac{1}{\mathrm{e}^{hc/\lambda k_{\mathrm{B}}T}-1}.
$$
一个新的假设必须兼容旧理论成功的部分。$k_{\mathrm{B}}T\gg h\nu$ 时 $\langle\varepsilon\rangle\approx k_{\mathrm{B}}T$，Planck 公式退化为 Rayleigh–Jeans 公式；$\lambda\to0$ 时分母中的 1 可略去，得到 Wien 公式，并给出其常数 $a=8\pi hc$、$b=hc/k_{\mathrm{B}}$。实验定律与经典推导的细节见 [5.5.1 §1.1](/5.5.1#sec-1.1)。1907 年 Einstein 把同样的振子量子化用于晶体中原子的振动，解释了固体热容在低温下的下降，所得的 **Einstein 函数**见 [6.3.11](/6.3.11#sec-11.6.1)。

### 1.1.2. 光电效应与光子

按经典的电磁波图像，光电子的动能应随光强增加；实验却表明，只有频率高于阈值 $\nu_0$ 的光才能打出电子，光电子的最大动能随频率线性增加，光强只决定光电流的大小。1905 年 Einstein 提出光由**光子**组成，光子的能量与动量为

$$
E=h\nu,\qquad p=\frac{h\nu}{c}=\frac{h}{\lambda},
$$
电子吸收一个光子后克服逸出功 $W_0$ 逸出，$\tfrac12m_{\mathrm{e}}v_{\max}^2=h\nu-W_0$（**光电效应方程**）。**Compton 散射**进一步证实了光子带有动量。详见 [5.5.1 §1.2–1.4](/5.5.1#sec-1.2)。

### 1.1.3. 氢原子光谱与 Bohr 理论

氢原子的谱线满足 Rydberg 的经验公式 $1/\lambda=R_\infty(1/n^2-1/n'^2)$（$n'>n$）。1913 年 Bohr 假设：电子只能在一些分立的轨道上做圆周运动而不辐射（定态），轨道角动量是 $\hbar=h/2\pi$ 的整数倍，$L=n\hbar$；电子在两个定态之间跃迁时吸收或发射 $h\nu=\lvert E_i-E_j\rvert$ 的光子。由圆周运动的力平衡与角动量量子化得

$$
r_n=\frac{4\pi\varepsilon_0\hbar^2}{m_{\mathrm{e}}e^2}\,n^2,\qquad E_n=-\frac{m_{\mathrm{e}}e^4}{8\varepsilon_0^2h^2}\,\frac{1}{n^2},
$$
从而推出 Rydberg 公式并算出 **Rydberg 常量**（**Bohr 模型**，详见 [5.5.4 §4.1.3](/5.5.4#sec-4.1.3)）。1916 年 Sommerfeld 加入径向量子化条件 $\oint p_r\,\mathrm{d}q_r=n_rh$，允许椭圆轨道，用两个量子数 $n$、$l$ 描述轨道，并借相对论修正算出了氢光谱的精细结构；这一结果与实验相符在相当程度上是巧合，正确的解释要等到 Dirac 方程（[6.2.6](/6.2.6)）。旧量子论无法处理多电子原子，也回答不了"为什么要量子化"。

### 1.1.4. 波粒二象性

光的干涉、衍射表明它是波，光电效应与 Compton 散射表明它是粒子；Planck 常量 $h$ 通过 $E=h\nu$、$p=h/\lambda$ 把粒子性的量（$E$、$p$）与波动性的量（$\nu$、$\lambda$）联系起来，这就是**波粒二象性**。1924 年 de Broglie 提出实物粒子同样具有波动性，

$$
\lambda=\frac{h}{p}=\frac{h}{mv}
$$
（**物质波**），1927 年的电子衍射实验证实了这一点（[5.5.2 §2.1](/5.5.2#sec-2.1)）。物质波揭示了量子化的本质：束缚在有限区域里的波只能取分立的驻波模式，量子化源于微观粒子的波动性。

**例 1.1.1** 氢原子中电子的速率约为 $2.19\times10^6\,\mathrm{m\,s^{-1}}$，其 **de Broglie 波长** $\lambda=h/m_{\mathrm{e}}v=3.32\times10^{-10}\,\mathrm{m}$，比 **Bohr 半径** $a_0=5.29\times10^{-11}\,\mathrm{m}$ 还大，量子效应不可忽略。以 $20\,\mathrm{m\,s^{-1}}$ 运动的乒乓球（$2.7\,\mathrm{g}$）的波长为 $1.2\times10^{-32}\,\mathrm{m}$，远小于球本身的尺度，宏观物体的量子效应可以完全忽略。

## 1.2. 波函数

### 1.2.1. 波函数与统计诠释

描述一个体系状态的物质波称为体系的**波函数**，记作 $\Psi(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots,t)$，自变量是所有粒子的坐标与时间；势能不显含时间时可以分离出不含时的定态波函数 $\psi(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots)$（§1.5.4）。

1926 年 Born 提出：若粒子的波函数为 $\psi$，则在 $\boldsymbol{r}$ 处体积元 $\mathrm{d}\tau$ 中找到粒子的概率正比于 $\lvert\psi(\boldsymbol{r})\rvert^2\,\mathrm{d}\tau$，$\lvert\psi\rvert^2$ 称为概率密度（**Born 诠释**）。对多粒子体系，粒子 1 在 $\boldsymbol{r}_1$、粒子 2 在 $\boldsymbol{r}_2$……处的联合概率正比于

$$
\lvert\psi(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots)\rvert^2\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2\cdots .
$$
因此波函数有量纲，且取决于粒子数和所用的表象：位置表象下单粒子的波函数量纲为 $\mathsf{L}^{-3/2}$。

波函数本身是概率幅，没有直接的物理意义，但它的相位是有意义的：两个波函数叠加时相位决定干涉是相长还是相消，轨道的能级高低与轨道之间的相互作用（成键与反键，[6.2.7](/6.2.7)）都由相位决定。

### 1.2.2. 归一化

在全空间找到粒子的概率为 1，因此可以要求

$$
\int\lvert\psi\rvert^2\,\mathrm{d}\tau=1,
$$
称为归一化条件；多粒子体系对所有粒子的坐标积分。求解 Schrödinger 方程得到的 $\psi$ 一般未归一化，乘以归一化系数

$$
N=\Big(\int\lvert\psi\rvert^2\,\mathrm{d}\tau\Big)^{-1/2}
$$
即可。$N$ 取正实数只是一种选择，乘以任意相位因子 $\mathrm{e}^{\mathrm{i}\alpha}$ 不改变任何可观测量。归一化不是波函数必须满足的条件（自由粒子的平面波就不能归一化，见 [6.2.2](/6.2.2)），但通常都归一化，以便直接把 $\lvert\psi\rvert^2$ 读成概率密度。

### 1.2.3. Schrödinger 方程

1926 年 Schrödinger 提出了决定波函数的方程（**Schrödinger 方程**）：

$$
\mathrm{i}\hbar\frac{\partial\Psi}{\partial t}=\Big[-\sum_j\frac{\hbar^2}{2m_j}\nabla_j^2+V(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots,t)\Big]\Psi,
\tag{1.1}
$$
其中 $\nabla_j^2=\partial^2/\partial x_j^2+\partial^2/\partial y_j^2+\partial^2/\partial z_j^2$ 是对粒子 $j$ 的坐标的 **Laplace 算子**，求和遍及所有粒子。$V$ 不含时间时，用**分离变量法**得到不含时的**定态 Schrödinger 方程**

$$
\Big[-\sum_j\frac{\hbar^2}{2m_j}\nabla_j^2+V(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots)\Big]\psi=E\psi,
\tag{1.2}
$$
方括号中两项分别对应动能与势能，$E$ 是总能量（§1.3.3）。Schrödinger 方程是量子力学的基本假设，不能从更基本的原理推出，但可以检验它与 de Broglie 关系相容：一维自由粒子（$V=0$）的方程 $-\frac{\hbar^2}{2m}\psi''=E\psi$ 有解 $\psi=\sin(2\pi x/\lambda)$，代入得 $E=h^2/2m\lambda^2$；与 $E=p^2/2m$ 比较即得 $p=h/\lambda$。

### 1.2.4. 品优波函数

由统计诠释与 Schrödinger 方程的形式，合理的（品优的，well-behaved）波函数应满足：

| 条件 | 含义 | 来源 |
|---|---|---|
| 有限（平方可积） | 不能在有限区域内取无穷大；在一点上发散是允许的，只要 $\int\lvert\psi\rvert^2\,\mathrm{d}\tau$ 有限 | 概率有限 |
| 单值 | 空间每一点只有一个值 | 概率密度唯一 |
| 连续 | $\psi$ 连续，一阶导数存在 | 方程含二阶导数 |
| 一阶导数连续 | 二阶导数存在 | 同上；在势能跳到无穷大的点（如箱壁）可以不成立，只要动能与势能之和有定义 |

这些条件正是束缚态能量量子化的来源：[6.2.2](/6.2.2) 中箱中粒子的能级来自边界上的连续性，刚性转子的角动量量子化来自单值性与有限性。

## 1.3. 算符与可观测量

### 1.3.1. 线性算符与本征方程

**定义 1.3.1** 把一个函数 $u(x)$ 变成另一个函数 $v(x)$ 的运算 $\hat\Omega u=v$ 称为**算符**。若对任意常数 $a$ 与函数 $f$、$g$ 有

$$
\hat\Omega(af)=a\hat\Omega f,\qquad\hat\Omega(f+g)=\hat\Omega f+\hat\Omega g,
$$
则称 $\hat\Omega$ 为**线性算符**。

$\mathrm{d}/\mathrm{d}x$、乘以函数 $V(x)$ 都是线性算符；取平方根不是。量子力学中的算符都是线性算符，也就是函数空间上的**线性变换**，这保证了波函数的叠加仍然是允许的态（**态叠加原理**）。

**定义 1.3.2** 若算符作用于函数 $\omega$ 的结果是 $\omega$ 的常数倍，

$$
\hat\Omega\omega=\lambda\omega,
$$
则称 $\omega$ 为 $\hat\Omega$ 的**本征函数**（对应一个本征态），$\lambda$ 为相应的**本征值**，此方程称为 $\hat\Omega$ 的本征方程。

例如 $\mathrm{e}^{ax}$ 是 $\mathrm{d}/\mathrm{d}x$ 的本征函数，本征值为 $a$；$\mathrm{e}^{ax^2}$ 则不是。定态 Schrödinger 方程 (1.2) 就是能量算符的本征方程。

### 1.3.2. 厄米算符

**定义 1.3.3** 若对任意两个（品优的）函数 $f_m$、$f_n$，算符 $\hat\Omega$ 满足

$$
\int f_m^*\,\hat\Omega f_n\,\mathrm{d}\tau=\int(\hat\Omega f_m)^*f_n\,\mathrm{d}\tau=\Big(\int f_n^*\,\hat\Omega f_m\,\mathrm{d}\tau\Big)^*,
$$
则称 $\hat\Omega$ 为**厄米算符**，$^*$ 表示复共轭。

用平方可积函数的内积 $\langle f,g\rangle=\int f^*g\,\mathrm{d}\tau$ 来写，这就是 $\langle f,\hat\Omega g\rangle=\langle\hat\Omega f,g\rangle$：厄米算符就是这个内积空间上的 **Hermite 变换**（[2.1.13](/2.1.13)），后面的三条性质也正是 Hermite 矩阵的性质在函数空间中的推广。

积分 $S_{mn}=\int f_m^*f_n\,\mathrm{d}\tau$ 称为 $f_m$ 与 $f_n$ 的重叠积分。$S_{mn}=0$ 时称两函数正交；若一组函数满足 $S_{mn}=\delta_{mn}$（Kronecker 符号），则称它们是正交归一的。

**定理 1.3.1（厄米算符的性质）** 设 $\hat\Omega$ 是厄米算符，则

1. 它的本征值都是实数；
2. 属于不同本征值的本征函数相互正交；
3. 它的全部本征函数构成一个完备集：任意（品优的）函数 $g$ 都可以展开为本征函数的线性组合 $g=\sum_ic_i\omega_i$，其中 $\hat\Omega\omega_i=\lambda_i\omega_i$。

**证明** (1) 设 $\hat\Omega\omega=\lambda\omega$。一方面 $\int\omega^*\hat\Omega\omega\,\mathrm{d}\tau=\lambda\int\omega^*\omega\,\mathrm{d}\tau$；另一方面由厄米性，它等于 $\int(\hat\Omega\omega)^*\omega\,\mathrm{d}\tau=\lambda^*\int\omega^*\omega\,\mathrm{d}\tau$。由于 $\int\lvert\omega\rvert^2\,\mathrm{d}\tau>0$，$\lambda=\lambda^*$。

(2) 设 $\hat\Omega\omega_1=\lambda_1\omega_1$，$\hat\Omega\omega_2=\lambda_2\omega_2$，$\lambda_1\ne\lambda_2$。同理，$\int\omega_1^*\hat\Omega\omega_2\,\mathrm{d}\tau$ 一方面等于 $\lambda_2\int\omega_1^*\omega_2\,\mathrm{d}\tau$，另一方面等于 $\int(\hat\Omega\omega_1)^*\omega_2\,\mathrm{d}\tau=\lambda_1\int\omega_1^*\omega_2\,\mathrm{d}\tau$（已用 (1)，$\lambda_1$ 是实数）。相减得 $(\lambda_2-\lambda_1)\int\omega_1^*\omega_2\,\mathrm{d}\tau=0$，故 $\int\omega_1^*\omega_2\,\mathrm{d}\tau=0$。

(3) 在有限维空间中这就是 Hermite 变换的**谱定理**（[2.1.12](/2.1.12#sec-12.10)）；无穷维的情形需要泛函分析，这里作为假设接受。$\square$

属于同一本征值的几个本征函数（简并的情形）不一定正交，但总可以用 Gram–Schmidt 方法在它们张成的子空间中重新组合成正交归一的，因此以后总假定本征函数组是正交归一的完备集。完备性是**态叠加原理**的数学基础。

**例 1.3.1** 线段函数 $g(x)=ax$（$-L/2\le x\le L/2$）可以用 $\mathrm{d}^2/\mathrm{d}x^2$ 的本征函数展开。$g$ 是奇函数，只需正弦项：

$$
g(x)=\frac{aL}{\pi}\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n}\sin\frac{2n\pi x}{L},
$$
这就是 **Fourier 级数**。

### 1.3.3. 可观测量的算符

量子力学中每个可观测量（observable）都由一个厄米算符表示，所有这些算符都可以由位置与动量的算符构造：把可观测量的经典表达式写成坐标与动量的函数 $\Omega=f(x,p_x)$，再把 $x$、$p_x$ 换成算符，

$$
\text{经典：}\Omega=f(x,p_x)\quad\longrightarrow\quad\text{量子：}\hat\Omega=f(\hat x,\hat p_x).
$$
在位置表象下，

$$
\hat xg=x\cdot g,\qquad\hat p_xg=\frac{\hbar}{\mathrm{i}}\frac{\mathrm{d}g}{\mathrm{d}x}=-\mathrm{i}\hbar\frac{\mathrm{d}g}{\mathrm{d}x},
\tag{1.3}
$$
这两个形式本身是量子力学的基本假设（§1.5.2）。由此得到最常用的几个算符：

| 可观测量 | 经典表达式 | 算符 |
|---|---|---|
| 动能（三维） | $T=\dfrac{p^2}{2m}$ | $\hat T=-\dfrac{\hbar^2}{2m}\nabla^2$ |
| 势能 | $V(\boldsymbol{r})$ | 乘以 $V(\boldsymbol{r})$ |
| 总能量 | $T+V$ | $\hat H=\hat T+\hat V$ |
| 角动量 | $\boldsymbol{L}=\boldsymbol{r}\times\boldsymbol{p}$ | $\hat L_z=-\mathrm{i}\hbar\Big(x\dfrac{\partial}{\partial y}-y\dfrac{\partial}{\partial x}\Big)$ 等 |

总能量算符就是**哈密顿量**，见 [5.5.3](/5.5.3#sec-3.1.2)。含时 Schrödinger 方程 (1.1) 写成 $\mathrm{i}\hbar\,\partial\Psi/\partial t=\hat H\Psi$，定态方程 (1.2) 就是 $\hat H\psi=E\psi$。

**例 1.3.2** 原子序数为 $Z$ 的核对电子的势能为 $V=-Ze^2/4\pi\varepsilon_0r$，它的算符就是乘以这个函数。氢原子（核与电子）的完整哈密顿量为

$$
\hat H=-\frac{\hbar^2}{2m_{\mathrm{e}}}\nabla_{\mathrm{e}}^2-\frac{\hbar^2}{2m_{\mathrm{p}}}\nabla_{\mathrm{p}}^2-\frac{e^2}{4\pi\varepsilon_0r},
$$
不能遗漏核的动能项。核比电子重得多，把核固定（Born–Oppenheimer 近似，[6.2.7](/6.2.7)）后，电子的哈密顿量为 $\hat H=-\frac{\hbar^2}{2m_{\mathrm{e}}}\nabla^2-\frac{e^2}{4\pi\varepsilon_0r}$。

### 1.3.4. 期望值与测量

**定义 1.3.4** 体系处于态 $\psi$ 时，可观测量 $\Omega$ 的**期望值**是

$$
\langle\Omega\rangle=\frac{\int\psi^*\hat\Omega\psi\,\mathrm{d}\tau}{\int\psi^*\psi\,\mathrm{d}\tau},
$$
$\psi$ 已归一化时分母为 1。

量子力学假设：可观测量的测量平均值等于期望值。这里的"平均"不是对同一个体系反复测量取平均，而是对处于同一状态的大量全同体系（系综）各测一次取平均。原因在于测量假设（§1.5.3）的完整表述：

- 把 $\psi$ 按 $\hat\Omega$ 的正交归一本征函数展开，$\psi=\sum_ic_i\omega_i$（完备性）；
- 单次测量只能得到某个本征值 $\lambda_i$，概率为 $\lvert c_i\rvert^2$；
- 测量之后体系坍缩到所测本征值的本征态 $\omega_i$，因此立即重复测量得到同一个 $\lambda_i$。

把展开式代入期望值，利用本征函数的正交归一性，

$$
\langle\Omega\rangle=\sum_{i,j}c_i^*c_j\int\omega_i^*\hat\Omega\omega_j\,\mathrm{d}\tau=\sum_{i,j}c_i^*c_j\lambda_j\delta_{ij}=\sum_i\lvert c_i\rvert^2\lambda_i,
$$
即本征值按概率 $\lvert c_i\rvert^2$ 的加权平均，也就是系综测量的平均值。若 $\psi$ 本身是 $\hat\Omega$ 的本征函数，则每次测量都得到同一个本征值，$\langle\Omega\rangle=\lambda$。

**例 1.3.3** 一维箱中粒子（[6.2.2](/6.2.2)，本征函数 $\psi_n=\sqrt{2/L}\sin(n\pi x/L)$，$E_n=n^2h^2/8mL^2$）处于态 $\psi(x)=C[\sin(\pi x/L)+\mathrm{i}\sin(2\pi x/L)]$。求测得各能量值的概率与能量的平均值。

归一化：$\int_0^L\lvert\psi\rvert^2\,\mathrm{d}x=C^2(L/2+L/2)=C^2L=1$，$C=1/\sqrt L$。于是 $\psi=\frac{1}{\sqrt2}\psi_1+\frac{\mathrm{i}}{\sqrt2}\psi_2$，展开系数 $c_1=1/\sqrt2$、$c_2=\mathrm{i}/\sqrt2$，其余为零（由正交性立即读出）。测得 $E_1=h^2/8mL^2$ 与 $E_2=h^2/2mL^2$ 的概率各为 $\lvert c_1\rvert^2=\lvert c_2\rvert^2=1/2$，平均能量

$$
\langle E\rangle=\tfrac12E_1+\tfrac12E_2=\frac{5h^2}{16mL^2},
$$
与直接计算 $\int_0^L\psi^*\hat H\psi\,\mathrm{d}x$ 的结果相同。注意两种算法都要先归一化。

### 1.3.5. 原子单位制与氢原子的稳定性

**定义 1.3.5（原子单位制）** 取约化 Planck 常量 $\hbar$、元电荷 $e$、电子质量 $m_{\mathrm{e}}$ 与 $4\pi\varepsilon_0$ 为 1 的单位制称为**原子单位制**，简记 a.u.。

在原子单位制下，氢原子中电子的动能与势能算符化为 $\hat T=-\tfrac12\nabla^2$、$\hat V=-1/r$，公式中的常数全部消失。由这四个量导出的长度与能量单位正好是原子的特征尺度（数值取 CODATA 2022，$e$ 为精确值）：

| 量 | 原子单位 | SI 数值 |
|---|---|---|
| 角动量 | $\hbar$ | $1.054\,571\,8\times10^{-34}\,\mathrm{J\,s}$ |
| 电荷 | $e$ | $1.602\,176\,634\times10^{-19}\,\mathrm{C}$ |
| 质量 | $m_{\mathrm{e}}$ | $9.109\,383\,7\times10^{-31}\,\mathrm{kg}$ |
| 电容率 | $4\pi\varepsilon_0$ | $1.112\,650\times10^{-10}\,\mathrm{F\,m^{-1}}$ |
| 长度 | Bohr 半径 $a_0=4\pi\varepsilon_0\hbar^2/m_{\mathrm{e}}e^2$ | $5.291\,772\times10^{-11}\,\mathrm{m}$ |
| 能量 | Hartree 能量 $E_{\mathrm{h}}=\hbar^2/m_{\mathrm{e}}a_0^2$ | $4.359\,745\times10^{-18}\,\mathrm{J}=27.211\,39\,\mathrm{eV}$ |
| 时间 | $\hbar/E_{\mathrm{h}}$ | $2.418\,884\times10^{-17}\,\mathrm{s}$ |

有了算符与期望值，就可以定性回答一个基本的化学问题：氢原子为什么稳定？按经典力学，能量最低的状态是 $p=0$、$r=0$，电子会落到核上。在量子力学中，基态能量是 $\langle E\rangle=\langle\hat T\rangle+\langle\hat V\rangle$ 的最小值：

- 势能 $\langle\hat V\rangle=-\langle r^{-1}\rangle$，定义平均半径 $\bar R=\langle r^{-1}\rangle^{-1}$，则 $\langle\hat V\rangle=-1/\bar R$，波函数越集中，势能越低；只考虑势能，电子同样会坍缩到核上。
- 动能 $\langle\hat T\rangle=-\tfrac12\int\psi^*\nabla^2\psi\,\mathrm{d}\tau=\tfrac12\int\lvert\nabla\psi\rvert^2\,\mathrm{d}\tau$（分部积分，边界项为零），因此 $\langle\hat T\rangle\ge0$，且波函数越陡，动能越大；只考虑动能，电子会弥散到无穷远。

以 $\psi=(\pi\bar R^3)^{-1/2}\mathrm{e}^{-r/\bar R}$ 为例，可算出 $\langle\hat T\rangle=1/2\bar R^2$，于是

$$
\langle E\rangle(\bar R)=\frac{1}{2\bar R^2}-\frac{1}{\bar R},
$$
在 $\bar R=1$（即 $a_0$）处取最小值 $-\tfrac12E_{\mathrm{h}}=-13.6\,\mathrm{eV}$，正是氢原子的基态能量。

![原子单位制下氢原子的期望能量随平均半径的变化：动能 1/(2R²) 阻止电子落向核，势能 −1/R 阻止电子远离，两者之和在 R = a₀ 处取最小值 −1/2 Eh](./plots/hydrogen-stability.py)

所以，量子力学中的动能是阻止电子坍缩到核上的关键：原子能够稳定存在，进而形成丰富的化学世界，源于动能与势能的相互制衡。这种制衡与不确定性关系（§1.3.8）密切相关：把电子限制在越小的区域，它的动量就越不确定，动能也就越大。

### 1.3.6. 对易子

几个算符连续作用于函数时，结果一般与作用的顺序有关。例如 $\hat x\hat p_x(x^2)=x\cdot(-2\mathrm{i}\hbar x)=-2\mathrm{i}\hbar x^2$，而 $\hat p_x\hat x(x^2)=-\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}x^3=-3\mathrm{i}\hbar x^2$。

**定义 1.3.6** 两个算符的**对易子**是

$$
[\hat A,\hat B]=\hat A\hat B-\hat B\hat A.
$$
若 $[\hat A,\hat B]=0$，则称 $\hat A$ 与 $\hat B$ 对易。

**定理 1.3.2** 位置与动量算符满足

$$
[\hat x,\hat p_x]=\mathrm{i}\hbar.
\tag{1.4}
$$

**证明** 对任意函数 $f$，

$$
[\hat x,\hat p_x]f=x\Big(-\mathrm{i}\hbar\frac{\partial f}{\partial x}\Big)+\mathrm{i}\hbar\frac{\partial}{\partial x}(xf)=-\mathrm{i}\hbar x\frac{\partial f}{\partial x}+\mathrm{i}\hbar f+\mathrm{i}\hbar x\frac{\partial f}{\partial x}=\mathrm{i}\hbar f,
$$
消去 $f$ 即得。$\square$

由此 $[\hat p_x,\hat x]=-\mathrm{i}\hbar$，而 $[\hat y,\hat p_x]=[\hat z,\hat p_x]=0$。式 (1.4) 是整个量子力学的基础之一。算符不对易与矩阵乘法不交换相对应，Heisenberg 正是以此建立了量子力学的矩阵形式（§1.4）。

### 1.3.7. 同时可观测量

用可观测量的本征值（量子数）标记体系的态时，一个关键问题是：一个态最多能同时用几个可观测量的本征值来标记？例如（不计自旋）类氢原子的态用 $n$、$l$、$m_l$ 三个量子数标记（[6.2.4](/6.2.4)），为什么是三个？

**定理 1.3.3** 两个可观测量 $A$、$B$ 能同时取确定值（同时测得各自的本征值），当且仅当它们的算符对易；对易的算符有一组共同的本征函数。

**证明**（非简并情形，"对易 ⇒ 共同本征函数"）设 $[\hat A,\hat B]=0$，$\hat A\psi=a\psi$。则

$$
\hat A(\hat B\psi)=\hat B\hat A\psi=a(\hat B\psi),
$$
即 $\hat B\psi$ 也是 $\hat A$ 的属于本征值 $a$ 的本征函数。若 $a$ 非简并，$\hat B\psi$ 只能是 $\psi$ 的常数倍，$\hat B\psi=b\psi$，$\psi$ 也是 $\hat B$ 的本征函数。若 $a$ 简并，$\hat B$ 把 $a$ 的本征子空间映到自身，在这个有限维子空间中把 $\hat B$（厄米）对角化，仍可选出共同本征函数。反之，若 $\hat A$、$\hat B$ 有一组完备的共同本征函数 $\{\psi_k\}$，则 $[\hat A,\hat B]\psi_k=(a_kb_k-b_ka_k)\psi_k=0$，由完备性 $[\hat A,\hat B]=0$。$\square$

能同时取确定值的可观测量称为同时可观测量；两两对易的可观测量的最大集合决定了标记一个态需要多少个量子数。不对易的一对可观测量称为互补可观测量，不能同时取确定值。由式 (1.4)，$x$ 与 $p_x$ 是互补的，$y$ 与 $p_y$、$z$ 与 $p_z$ 也是；而 $x$ 与 $p_y$ 对易。经典力学可以用任意多个可观测量刻画体系的状态，量子力学只能用一组同时可观测量。

### 1.3.8. 不确定性关系

互补可观测量不能同时精确测定，但可以牺牲一个的精度来提高另一个的精度。1927 年 Heisenberg 提出了位置与动量的**不确定关系** $\Delta x\,\Delta p_x\ge\hbar/2$（[5.5.2 定理 2.3.1](/5.5.2#thm-2.3.1)）；1929 年 Robertson 给出了对任意一对可观测量成立的一般形式。可观测量的不确定度用均方根差（标准差）衡量：

$$
\Delta A=\big\langle(\hat A-\langle A\rangle)^2\big\rangle^{1/2}=\big(\langle A^2\rangle-\langle A\rangle^2\big)^{1/2},
$$
第二个等号来自 $\langle(\hat A-\langle A\rangle)^2\rangle=\langle A^2\rangle-2\langle A\rangle^2+\langle A\rangle^2$。

**定理 1.3.4（Robertson 不确定性关系）** 对任意归一化的态与任意两个可观测量 $A$、$B$，

$$
\Delta A\,\Delta B\ge\frac12\big\lvert\langle[\hat A,\hat B]\rangle\big\rvert.
\tag{1.5}
$$

**证明** 两个厄米算符的对易子是反厄米的，可以写成 $[\hat A,\hat B]=\mathrm{i}\hat C$，$\hat C$ 厄米（例如 $A=x$、$B=p_x$ 时 $\hat C=\hbar$）。定义偏差算符 $\delta\hat A=\hat A-\langle A\rangle$、$\delta\hat B=\hat B-\langle B\rangle$，它们也是厄米的；期望值是实常数，与一切算符对易，故 $[\delta\hat A,\delta\hat B]=[\hat A,\hat B]=\mathrm{i}\hat C$。对任意实数 $\alpha$，

$$
I(\alpha)=\int\big\lvert(\alpha\,\delta\hat A-\mathrm{i}\,\delta\hat B)\psi\big\rvert^2\,\mathrm{d}\tau\ge0 .
$$
利用 $\delta\hat A$、$\delta\hat B$ 的厄米性把左边的因子移到右边，

$$
I=\int\psi^*(\alpha\,\delta\hat A+\mathrm{i}\,\delta\hat B)(\alpha\,\delta\hat A-\mathrm{i}\,\delta\hat B)\psi\,\mathrm{d}\tau=\alpha^2\langle(\delta A)^2\rangle+\langle(\delta B)^2\rangle-\mathrm{i}\alpha\langle[\delta\hat A,\delta\hat B]\rangle=\alpha^2\langle(\delta A)^2\rangle+\langle(\delta B)^2\rangle+\alpha\langle C\rangle .
$$
这个关于 $\alpha$ 的二次式对一切实数 $\alpha$ 非负，故判别式非正：$\langle C\rangle^2\le4\langle(\delta A)^2\rangle\langle(\delta B)^2\rangle=4(\Delta A)^2(\Delta B)^2$。开方并代入 $\langle C\rangle=\langle[\hat A,\hat B]\rangle/\mathrm{i}$ 即得 (1.5)。$\square$

由 (1.5)：两算符对易时下限为零，二者可以同时精确测定；不对易时下限为正，若精确测定了 $A$（$\Delta A=0$），$B$ 就完全不确定。对 $x$ 与 $p_x$，$\lvert\langle[\hat x,\hat p_x]\rangle\rvert=\hbar$，回到 $\Delta x\,\Delta p_x\ge\hbar/2$。

**例 1.3.4** 验证一维箱中粒子的基态 $\psi_1=\sqrt{2/L}\sin(\pi x/L)$ 满足不确定性关系。逐项计算：

$$
\langle x\rangle=\frac L2,\quad\langle x^2\rangle=\Big(\frac13-\frac{1}{2\pi^2}\Big)L^2,\quad\langle p_x\rangle=0,\quad\langle p_x^2\rangle=\frac{\pi^2\hbar^2}{L^2},
$$
于是 $\Delta x=L\big(\frac{1}{12}-\frac{1}{2\pi^2}\big)^{1/2}$，$\Delta p_x=\pi\hbar/L$，

$$
\Delta x\,\Delta p_x=\hbar\Big(\frac{\pi^2}{12}-\frac12\Big)^{1/2}\approx0.568\,\hbar>\frac{\hbar}{2}.
$$
三维箱的基态 $\psi_1(x)\psi_1(y)\psi_1(z)$ 中，$y$、$z$ 方向的积分只给出归一化因子 1，结果相同。

能量与时间的关系常写作 $\Delta E\,\Delta t\ge\hbar/2$，但它不是 (1.5) 的特例：时间在量子力学中是参数而不是可观测量，没有对应的算符。它的含义是：寿命为 $\tau$ 的态，能量有一个与 $\hbar/\tau$ 同量级的不确定度。指数衰减的态给出 Lorentz 线形，其半高全宽为 $\Gamma=\hbar/\tau$，这就是谱线的寿命展宽（[6.2.15](/6.2.15)）。

## 1.4. Dirac 符号

量子化学的公式里充满了 $\int f_m^*\hat\Omega f_n\,\mathrm{d}\tau$ 这样的积分。Dirac 引入的符号把它们写得紧凑，并且不依赖于具体用哪组坐标（表象）来写波函数。

**定义 1.4.1（Dirac 符号）** 在 **Dirac 符号**（又称 bra–ket 符号）中：

- 右矢（ket）$\lvert\psi\rangle$ 表示一个抽象的态，是态空间（Hilbert 空间，一个完备的**内积空间**）中的向量，可以想象成一个列向量；
- 左矢（bra）$\langle\psi\rvert$ 是相应右矢的共轭转置，可以想象成行向量；
- 内积 $\langle\phi\vert\psi\rangle$ 是 $\lvert\psi\rangle$ 在 $\lvert\phi\rangle$ 上的投影，满足 $\langle\phi\vert\psi\rangle=\langle\psi\vert\phi\rangle^*$；
- 矩阵元 $\langle m\vert\hat\Omega\vert n\rangle$ 表示 $\lvert m\rangle$ 与 $\hat\Omega\lvert n\rangle$ 的内积。

波函数是态在某个表象中的分量。选位置作表象，位置算符的本征态 $\lvert x\rangle$ 相当于一个"无穷维的单位向量"，

$$
\psi(x)=\langle x\vert\psi\rangle,\qquad\psi^*(x)=\langle\psi\vert x\rangle;
$$
同样可以选动量作表象，$\psi(p_x)=\langle p_x\vert\psi\rangle$，它是 $\psi(x)$ 的 Fourier 变换。

### 1.4.1. 完备性关系与内积

**定义 1.4.2** 一组正交归一的本征态 $\{\lvert n\rangle\}$ 完备，等价于

$$
\sum_n\lvert n\rangle\langle n\rvert=\hat 1,
$$
称为**完备性关系**，$\hat 1$ 是恒等算符。对连续的本征值，求和换成积分，例如位置本征态满足 $\int\lvert x\rangle\langle x\rvert\,\mathrm{d}x=\hat 1$。

把恒等算符插入内积，就把抽象的内积化成了积分：

$$
\langle\phi\vert\psi\rangle=\langle\phi\vert\hat 1\vert\psi\rangle=\int\langle\phi\vert x\rangle\langle x\vert\psi\rangle\,\mathrm{d}x=\int\phi^*(x)\psi(x)\,\mathrm{d}x .
$$
所以重叠积分就是内积，$S_{mn}=\langle m\vert n\rangle$，正交归一条件写成 $\langle m\vert n\rangle=\delta_{mn}$。连续本征值的本征态不能归一化为 1，而是归一化为 **δ 函数**：$\langle x\vert x'\rangle=\delta(x-x')$，$\langle p_x\vert p_x'\rangle=\delta(p_x-p_x')$。δ 函数满足 $\int\delta(x-x')f(x')\,\mathrm{d}x'=f(x)$。

插入完备性关系也给出了按本征态的展开：

$$
\lvert\psi\rangle=\hat 1\lvert\psi\rangle=\sum_i\lvert\omega_i\rangle\langle\omega_i\vert\psi\rangle,
$$
展开系数就是投影 $c_i=\langle\omega_i\vert\psi\rangle$。

### 1.4.2. 算符的矩阵表示

在位置表象中，位置与动量算符的矩阵元是（§1.5.2 的假设）

$$
\langle x\vert\hat x\vert x'\rangle=x\,\delta(x-x'),\qquad\langle x\vert\hat p_x\vert x'\rangle=-\mathrm{i}\hbar\frac{\mathrm{d}}{\mathrm{d}x}\delta(x-x').
$$
算符要与它所作用的态一起选表象。两次插入完备性关系，

$$
\langle x\vert\hat x\vert\psi\rangle=\iint\langle x\vert x'\rangle\langle x'\vert\hat x\vert x''\rangle\langle x''\vert\psi\rangle\,\mathrm{d}x'\,\mathrm{d}x''=x\,\psi(x),\qquad\langle x\vert\hat p_x\vert\psi\rangle=-\mathrm{i}\hbar\frac{\mathrm{d}\psi}{\mathrm{d}x},
$$
这正是式 (1.3)。在动量表象中则反过来：$\langle p_x\vert\hat x\vert\psi\rangle=\mathrm{i}\hbar\,\mathrm{d}\psi(p_x)/\mathrm{d}p_x$，$\langle p_x\vert\hat p_x\vert\psi\rangle=p_x\psi(p_x)$。推导用到动量本征态在位置表象中的形式 $\langle x\vert p_x\rangle=(2\pi\hbar)^{-1/2}\mathrm{e}^{\mathrm{i}p_xx/\hbar}$。同理，任意算符 $\hat\Omega=f(\hat x,\hat p_x)$ 的矩阵元为

$$
\Omega_{mn}=\langle m\vert\hat\Omega\vert n\rangle=\int f_m^*(x)\,f\Big(x,-\mathrm{i}\hbar\frac{\mathrm{d}}{\mathrm{d}x}\Big)f_n(x)\,\mathrm{d}x,
$$
所以积分 $\int f_m^*\hat\Omega f_n\,\mathrm{d}\tau$ 与矩阵元 $\langle m\vert\hat\Omega\vert n\rangle$ 是同一个东西：选定一组基后，算符就是一个矩阵。

在算符自身的正交归一本征态 $\{\lvert\omega_i\rangle\}$ 下，矩阵元 $\langle\omega_i\vert\hat\Omega\vert\omega_j\rangle=\omega_i\delta_{ij}$，矩阵是对角的，算符可以写成

$$
\hat\Omega=\sum_i\omega_i\lvert\omega_i\rangle\langle\omega_i\rvert,
$$
这就是**谱定理**给出的谱分解（作用在 $\lvert\omega_j\rangle$ 上即可验证）。期望值随之写成

$$
\langle\psi\vert\hat\Omega\vert\psi\rangle=\sum_i\omega_i\langle\psi\vert\omega_i\rangle\langle\omega_i\vert\psi\rangle=\sum_i\omega_i\lvert\langle\omega_i\vert\psi\rangle\rvert^2,
$$
与 §1.3.4 的 $\sum_i\lvert c_i\rvert^2\lambda_i$ 一致。算符的乘法对应矩阵乘法：插入 $\sum_k\lvert k\rangle\langle k\rvert=\hat 1$，

$$
(AB)_{ij}=\langle i\vert\hat A\hat B\vert j\rangle=\sum_k\langle i\vert\hat A\vert k\rangle\langle k\vert\hat B\vert j\rangle=\sum_kA_{ik}B_{kj}.
$$

## 1.5. 量子力学的基本假设

前几节的内容可以归结为五条基本假设。它们不能从更基本的原理推出，其正确性由全部实验结果检验。

**定义 1.5.1（量子力学的基本假设）** 非相对论量子力学建立在以下五条假设之上：

1. 态：体系的状态由态矢量 $\lvert\Psi(t)\rangle$ 完全描述，波函数 $\Psi(\boldsymbol{r},t)=\langle\boldsymbol{r}\vert\Psi(t)\rangle$ 是它在位置表象中的分量。
2. 可观测量：每个可观测量对应一个厄米算符；基本的位置算符 $\hat q$ 与动量算符 $\hat p_q$（$q=x,y,z$）满足 $[\hat q,\hat p_{q'}]=\mathrm{i}\hbar\,\delta_{qq'}$，$[\hat q,\hat q']=0$，$[\hat p_q,\hat p_{q'}]=0$，在位置表象中 $\langle x\vert\hat x\vert x'\rangle=x\,\delta(x-x')$，$\langle x\vert\hat p_x\vert x'\rangle=-\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}\delta(x-x')$。
3. 测量：把归一化的态按可观测量 $\Omega$ 的本征态展开，$\lvert\psi\rangle=\sum_i\langle\omega_i\vert\psi\rangle\lvert\omega_i\rangle$；单次测量得到某个本征值 $\omega_i$，概率为 $P(\omega_i)=\lvert\langle\omega_i\vert\psi\rangle\rvert^2$，测量后体系坍缩到 $\lvert\omega_i\rangle$。
4. 时间演化：态服从含时 Schrödinger 方程 $\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}t}\lvert\Psi(t)\rangle=\hat H\lvert\Psi(t)\rangle$。
5. 全同粒子：交换全同粒子体系中的任意两个粒子，态是对称的（玻色子）或反对称的（费米子）。

### 1.5.1. 态

"完全描述"是指态包含了体系在该状态下所有可观测性质的信息。波函数除了依赖位置，还可能依赖其他变量，例如电子的自旋（[6.2.4](/6.2.4)）。不关心时间演化时只写不含时的 $\psi(\boldsymbol{r})$。态通常用一组量子数标记，例如一维箱中粒子的能级 $n=1,2,\dots$，原子轨道 $1\mathrm{s}$、$2\mathrm{p}_x$ 等。

### 1.5.2. 可观测量

可观测量用厄米算符表示，保证了测量值（本征值）是实数。对易关系与算符的具体形式都是假设，它们奠定了用 $\hat\Omega=f(\hat q,\hat p_q)$ 构造一切可观测量算符的基础（§1.3.3）。

### 1.5.3. 测量

假设三的另一种等价表述是：对处于同一态的大量全同体系各测一次，平均值等于期望值，$\langle\psi\vert\hat\Omega\vert\psi\rangle=\sum_i\omega_i\lvert\langle\omega_i\vert\psi\rangle\rvert^2$。结合假设二，期望值在位置表象中的计算就是把 $x\to x$、$p_x\to-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$ 代入积分。

**Born 诠释**是假设三的推论，不必单列为一条假设：对可观测量"位置"，把态按 $\hat x$ 的本征态展开，

$$
\lvert\psi\rangle=\int\lvert x\rangle\langle x\vert\psi\rangle\,\mathrm{d}x,
$$
测量得到 $x$（粒子出现在 $x$ 处）的概率密度为 $\lvert\langle x\vert\psi\rangle\rvert^2=\lvert\psi(x)\rvert^2$。

### 1.5.4. 时间演化与定态

当 $\hat H=\hat T+\hat V$ 中的势能不随时间变化时，Schrödinger 方程可以分离成空间与时间两部分。以一维为例，令 $\Psi(x,t)=\psi(x)\theta(t)$，代入并两边除以 $\psi\theta$：

$$
\mathrm{i}\hbar\frac{1}{\theta}\frac{\mathrm{d}\theta}{\mathrm{d}t}=-\frac{\hbar^2}{2m}\frac{1}{\psi}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2}+V(x).
$$
左边只是 $t$ 的函数，右边只是 $x$ 的函数，二者只能等于同一个常数 $E$。时间方程 $\mathrm{i}\hbar\,\mathrm{d}\theta/\mathrm{d}t=E\theta$ 的解为 $\theta=\mathrm{e}^{-\mathrm{i}Et/\hbar}$（常数因子并入 $\psi$ 的归一化），空间方程就是定态方程 $\hat H\psi=E\psi$。于是

$$
\Psi(\boldsymbol{r},t)=\psi(\boldsymbol{r})\,\mathrm{e}^{-\mathrm{i}Et/\hbar}.
\tag{1.6}
$$
相位因子 $\mathrm{e}^{-\mathrm{i}Et/\hbar}=\cos(Et/\hbar)-\mathrm{i}\sin(Et/\hbar)$ 以频率 $E/h$ 振荡（$1\to-\mathrm{i}\to-1\to\mathrm{i}\to1\to\cdots$），但不影响概率密度：$\lvert\Psi\rvert^2=\psi^*\mathrm{e}^{\mathrm{i}Et/\hbar}\psi\,\mathrm{e}^{-\mathrm{i}Et/\hbar}=\lvert\psi\rvert^2$。因此这样的态称为**定态**。一般的态是定态的叠加 $\Psi=\sum_nc_n\psi_n\mathrm{e}^{-\mathrm{i}E_nt/\hbar}$，其概率密度含有以频率 $(E_m-E_n)/h$ 振荡的交叉项，这是光谱跃迁的根源（[6.2.3](/6.2.3)）。

### 1.5.5. 全同粒子

**全同粒子**是内禀性质完全相同、无法区分的粒子（[5.5.4 §4.3](/5.5.4#sec-4.3)）。设交换算符 $\hat P_{ij}$ 交换粒子 $i$ 与 $j$ 的全部坐标。交换后一切可观测量不变，特别是对任意位置 $\lvert\langle x\vert\hat P_{ij}\Psi\rangle\rvert^2=\lvert\langle x\vert\Psi\rangle\rvert^2$，故 $\hat P_{ij}\lvert\Psi\rangle=\mathrm{e}^{\mathrm{i}\phi}\lvert\Psi\rangle$；又交换两次回到原状，$\hat P_{ij}^2\lvert\Psi\rangle=\mathrm{e}^{2\mathrm{i}\phi}\lvert\Psi\rangle=\lvert\Psi\rangle$，所以 $\mathrm{e}^{\mathrm{i}\phi}=\pm1$：

| 交换对称性 | 粒子 | 自旋 | 例子 |
|---|---|---|---|
| $\hat P_{ij}\lvert\Psi\rangle=+\lvert\Psi\rangle$ | **玻色子** | 整数 | 光子、$^4\mathrm{He}$ 原子 |
| $\hat P_{ij}\lvert\Psi\rangle=-\lvert\Psi\rangle$ | **费米子** | 半整数 | 电子、质子 |

自旋与交换对称性的这种对应在非相对论量子力学中是一条实验事实（相对论量子场论中的自旋–统计定理）。由假设五得到量子化学中最关键的原理之一，**Pauli 不相容原理**：两个或更多的全同费米子不能处于同一个量子态。它在 [6.2.5](/6.2.5) 中表现为多电子波函数的 Slater 行列式，并决定了原子的电子排布与周期律。

## 小结

| 主题 | 核心内容 |
|---|---|
| 量子论的诞生 | 黑体辐射 $\varepsilon_n=nh\nu$；光子 $E=h\nu$、$p=h/\lambda$；Bohr 角动量量子化 $L=n\hbar$；de Broglie 关系 $\lambda=h/p$：量子化源于波动性 |
| 波函数 | $\lvert\psi\rvert^2$ 是概率密度；归一化 $\int\lvert\psi\rvert^2\,\mathrm{d}\tau=1$；品优：有限、单值、连续（一阶导数连续） |
| 算符 | 线性算符与本征方程 $\hat\Omega\omega=\lambda\omega$；厄米算符的本征值为实数、本征函数正交且完备（定理 1.3.1） |
| 可观测量 | $\hat\Omega=f(\hat x,\hat p_x)$，$\hat p_x=-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$；$\hat H=-\sum_j\frac{\hbar^2}{2m_j}\nabla_j^2+V$ |
| 测量 | 单次测量得本征值 $\lambda_i$，概率 $\lvert c_i\rvert^2$，随后坍缩；$\langle\Omega\rangle=\int\psi^*\hat\Omega\psi\,\mathrm{d}\tau=\sum_i\lvert c_i\rvert^2\lambda_i$ |
| 原子单位制 | $\hbar=e=m_{\mathrm{e}}=4\pi\varepsilon_0=1$，长度 $a_0$，能量 $E_{\mathrm{h}}$；原子的稳定来自动能与势能的制衡 |
| 对易与不确定性 | $[\hat x,\hat p_x]=\mathrm{i}\hbar$（定理 1.3.2）；对易 ⇔ 共同本征函数（定理 1.3.3）；$\Delta A\,\Delta B\ge\frac12\lvert\langle[\hat A,\hat B]\rangle\rvert$（定理 1.3.4） |
| Dirac 符号 | $\psi(x)=\langle x\vert\psi\rangle$；$\sum_n\lvert n\rangle\langle n\rvert=\hat 1$；$\langle m\vert\hat\Omega\vert n\rangle=\int f_m^*\hat\Omega f_n\,\mathrm{d}\tau$；$\hat\Omega=\sum_i\omega_i\lvert\omega_i\rangle\langle\omega_i\rvert$ |
| 基本假设 | 态、可观测量、测量、时间演化（定态 $\psi\,\mathrm{e}^{-\mathrm{i}Et/\hbar}$）、全同粒子（玻色子与费米子），见定义 1.5.1 |

## 思考题

1. 由 Wien 公式 $\rho(\lambda,T)=a\lambda^{-5}\mathrm{e}^{-b/\lambda T}$ 推出位移定律 $\lambda_{\mathrm{peak}}T=\text{常数}$，并用 Planck 公式给出的 $b=hc/k_{\mathrm{B}}$ 求这个常数。

   **答** 令 $\partial\rho/\partial\lambda=0$：$a\mathrm{e}^{-b/\lambda T}\lambda^{-7}(-5\lambda+b/T)=0$，得 $\lambda_{\mathrm{peak}}T=b/5=hc/5k_{\mathrm{B}}=2.88\times10^{-3}\,\mathrm{m\,K}$。由完整的 Planck 公式求极大值，要解 $x=5(1-\mathrm{e}^{-x})$（$x=hc/\lambda k_{\mathrm{B}}T$），得 $x=4.965$，$\lambda_{\mathrm{peak}}T=2.898\times10^{-3}\,\mathrm{m\,K}$，与实验值一致；Wien 公式在峰值附近已经相当准确。

2. 证明动能的期望值 $\langle\hat T\rangle=\frac{\hbar^2}{2m}\int\lvert\nabla\psi\rvert^2\,\mathrm{d}\tau\ge0$，并对 $\psi=(\pi\bar R^3)^{-1/2}\mathrm{e}^{-r/\bar R}$ 算出 $\langle\hat T\rangle=\hbar^2/2m\bar R^2$ 与 $\langle r^{-1}\rangle=1/\bar R$。

   **答** 由 Green 第一恒等式，$\int\psi^*\nabla^2\psi\,\mathrm{d}\tau=\oint\psi^*\nabla\psi\cdot\mathrm{d}\boldsymbol{S}-\int\nabla\psi^*\cdot\nabla\psi\,\mathrm{d}\tau$，平方可积的束缚态在无穷远处的面积分为零，故 $\langle\hat T\rangle=-\frac{\hbar^2}{2m}\int\psi^*\nabla^2\psi\,\mathrm{d}\tau=\frac{\hbar^2}{2m}\int\lvert\nabla\psi\rvert^2\,\mathrm{d}\tau\ge0$。对所给函数，$\lvert\nabla\psi\rvert^2=\psi^2/\bar R^2$，于是 $\langle\hat T\rangle=\hbar^2/2m\bar R^2$；$\langle r^{-1}\rangle=\frac{4\pi}{\pi\bar R^3}\int_0^\infty r\,\mathrm{e}^{-2r/\bar R}\,\mathrm{d}r=\frac{4}{\bar R^3}\cdot\frac{\bar R^2}{4}=\frac{1}{\bar R}$。

3. 证明两个厄米算符的乘积 $\hat A\hat B$ 是厄米的当且仅当 $[\hat A,\hat B]=0$；并说明 $\mathrm{i}[\hat A,\hat B]$ 总是厄米的。

   **答** 厄米共轭满足 $(\hat A\hat B)^\dagger=\hat B^\dagger\hat A^\dagger=\hat B\hat A$，所以 $\hat A\hat B$ 厄米 $\Leftrightarrow\hat A\hat B=\hat B\hat A$。又 $[\hat A,\hat B]^\dagger=[\hat B,\hat A]=-[\hat A,\hat B]$，对易子反厄米，乘以 $\mathrm{i}$ 后 $(\mathrm{i}[\hat A,\hat B])^\dagger=-\mathrm{i}\cdot(-[\hat A,\hat B])=\mathrm{i}[\hat A,\hat B]$，是厄米的。这就是定理 1.3.4 证明中 $\hat C$ 为厄米算符的原因。

4. 计算 $[\hat x,\hat p_x^2]$ 与 $[\hat H,\hat x]$，其中 $\hat H=\hat p_x^2/2m+V(\hat x)$。

   **答** $[\hat x,\hat p_x^2]=\hat p_x[\hat x,\hat p_x]+[\hat x,\hat p_x]\hat p_x=2\mathrm{i}\hbar\,\hat p_x$。$V(\hat x)$ 与 $\hat x$ 对易，故 $[\hat H,\hat x]=-\frac{1}{2m}[\hat x,\hat p_x^2]=-\frac{\mathrm{i}\hbar}{m}\hat p_x$。由此可得 $\frac{\mathrm{d}}{\mathrm{d}t}\langle x\rangle=\frac{\mathrm{i}}{\hbar}\langle[\hat H,\hat x]\rangle=\langle p_x\rangle/m$，即期望值服从经典关系（Ehrenfest 定理）。

5. 在 Dirac 符号中，若 $\{\lvert n\rangle\}$ 正交归一且完备，证明 $\sum_n\lvert\langle n\vert\psi\rangle\rvert^2=\langle\psi\vert\psi\rangle$，并说明它的物理意义。

   **答** $\sum_n\lvert\langle n\vert\psi\rangle\rvert^2=\sum_n\langle\psi\vert n\rangle\langle n\vert\psi\rangle=\langle\psi\vert\big(\sum_n\lvert n\rangle\langle n\rvert\big)\vert\psi\rangle=\langle\psi\vert\psi\rangle$。$\lvert\psi\rangle$ 归一化时右边为 1：测得各本征值的概率之和为 1，测量假设自洽。这是 Parseval 等式在态空间中的形式。
