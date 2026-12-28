---
title: 光与物质的相互作用与转动光谱
description: 分子光谱的层次与光谱区；Einstein 系数的量子表达式、自发发射与谱线宽度、由 Einstein 系数推出 Lambert–Beer 定律；总选律与特定选律；Rayleigh 与 Raman 散射的经典图像；刚性转子的转动光谱、谱线强度、离心畸变、多原子转子、转动 Raman 光谱与核自旋统计。
---

**分子光谱**是测定分子结构最重要的实验手段：光（各种电磁辐射）与分子作用后，把分子吸收、发射或散射的光的强度对频率作图，谱线的位置给出能级差，强度与宽度给出跃迁的概率与状态的寿命。本章是分子光谱三章的第一章，先建立所有光谱共同的框架：吸收、发射与散射三类过程及其速率（Einstein 系数），谱线强度由什么决定，选律分哪两个层次；然后讨论能量最小的一类跃迁，即分子的转动光谱。所用的量子力学工具来自前面的章节：**刚性转子**的能级（[6.2.2](/6.2.2#sec-2.5)），含时微扰理论与**跃迁偶极矩**（[6.2.3](/6.2.3#sec-3.2)）。[5.5.5](/5.5.5#sec-5.2) 已从激光的角度介绍了 Einstein 系数，[5.5.5 §5.3.2](/5.5.5#sec-5.3.2) 给出了转动光谱的入门，本章在其上补充量子力学的推导。振动光谱与电子光谱见 [6.2.16](/6.2.16)、[6.2.17](/6.2.17)。

## 15.1. 分子光谱概述

不考虑原子核内部的自由度，分子的内部运动包括电子运动、核的振动与整体转动。按 **Born–Oppenheimer 近似**，忽略三者之间的耦合时，分子的能量是三部分之和：

$$
E = E_{\mathrm{e}} + E_{\mathrm{v}} + E_{\mathrm{r}} .
$$
分子在能级 $E'$ 与 $E''$ 之间跃迁（光谱学的惯例：$'$ 表示上能级，$''$ 表示下能级），对应的波数 $\tilde\nu = 1/\lambda$ 也分解为三部分：

$$
\tilde\nu = \frac{E' - E''}{hc} = \frac{E_{\mathrm{e}}' - E_{\mathrm{e}}''}{hc} + \frac{E_{\mathrm{v}}' - E_{\mathrm{v}}''}{hc} + \frac{E_{\mathrm{r}}' - E_{\mathrm{r}}''}{hc} .
$$
三种运动的能级间隔相差很大，一般是

$$
\Delta E_{\mathrm{r}} \ll \Delta E_{\mathrm{v}} \ll \Delta E_{\mathrm{e}},
$$
大致按 $1 : (m_{\mathrm{e}}/M)^{1/2} : m_{\mathrm{e}}/M$ 的比例递减（$M$ 是核的质量，[5.5.5 §5.3.1](/5.5.5#sec-5.3.1)）。由此得到分子光谱的层次结构：

- 只改变转动状态的跃迁给出纯转动光谱，在微波与远红外区，是一条条分立的谱线；
- 振动跃迁总伴随着转动跃迁，振动光谱（红外光谱）中每个振动跃迁展开成一组转动谱线，是带状的；
- 电子跃迁同时伴随振动与转动跃迁，电子光谱（紫外–可见光谱）最复杂，通常由若干振动谱带组成的带系构成。

所以分子光谱按跃迁能量从小到大介绍：转动光谱（本章 15.5 节）、振动光谱、电子光谱。在此之前，先讨论光与物质相互作用的一般规律，它对三类光谱都适用。

## 15.2. 吸收与发射

### 15.2.1. Einstein 系数

Bohr 的频率条件指出，物质在能级 $\mathrm{i}$ 与 $\mathrm{f}$（$E_{\mathrm{f}} > E_{\mathrm{i}}$）之间跃迁时，以吸收或发射一个频率为 $\nu_{\mathrm{fi}}$ 的光子的方式交换能量：

$$
h\nu_{\mathrm{fi}} = E_{\mathrm{f}} - E_{\mathrm{i}} .
$$
它解释了谱线的位置，但没有说明跃迁发生的快慢。1917 年 Einstein 用三个系数描述光谱中的三种过程：**受激吸收**、**受激辐射**与**自发辐射**（[5.5.5 §5.2.1](/5.5.5#sec-5.2.1)），每种过程的速率正比于一个 **Einstein 系数**。

设单个分子处于 $\mathrm{i}$，单位时间内跃迁到 $\mathrm{f}$ 的概率为跃迁速率 $W_{\mathrm{f}\leftarrow\mathrm{i}}$。它正比于辐射场在跃迁频率处的谱能量密度 $u_\nu$（$u_\nu\,\mathrm{d}\nu$ 是频率在 $\nu$ 到 $\nu + \mathrm{d}\nu$ 之间的电磁场能量密度，单位 $\mathrm{J\,m^{-3}\,Hz^{-1}}$）：

$$
W_{\mathrm{f}\leftarrow\mathrm{i}} = B_{\mathrm{f}\leftarrow\mathrm{i}}\,u_\nu(\nu_{\mathrm{fi}}),
$$
$B_{\mathrm{f}\leftarrow\mathrm{i}}$ 是受激吸收系数。它可以由 **Fermi 黄金规则**（[定理 3.2.1](/6.2.3#thm-3.2.1)）算出。对取向随机的分子，单色场 $\boldsymbol{E}_0\cos\omega t$ 引起的跃迁速率为

$$
W = \frac{\pi}{6\hbar^2}\,\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2E_0^2\,\delta(\omega - \omega_{\mathrm{fi}}),
$$
$\boldsymbol{p}_{\mathrm{fi}} = \langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ 是跃迁偶极矩（$\boldsymbol{p}$ 是分子的**电偶极矩**算符，化学文献常记作 $\boldsymbol\mu$）。单色波的时间平均能量密度为 $\varepsilon_0E_0^2/2$（电场与磁场各占一半）。把连续谱的辐射看作许多单色成分之和，$E_0^2 \to (2/\varepsilon_0)\,u_\omega\,\mathrm{d}\omega$，对 $\omega$ 积分去掉 $\delta$ 函数，再由 $u_\omega\,\mathrm{d}\omega = u_\nu\,\mathrm{d}\nu$ 得 $u_\omega = u_\nu/2\pi$，于是

$$
W_{\mathrm{f}\leftarrow\mathrm{i}} = \frac{\pi\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2}{3\varepsilon_0\hbar^2}\,u_\omega(\omega_{\mathrm{fi}}) = \frac{\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2}{6\varepsilon_0\hbar^2}\,u_\nu(\nu_{\mathrm{fi}}) .
$$

同样的相互作用也使处于 $\mathrm{f}$ 的分子在辐射场中跃迁回 $\mathrm{i}$，速率为 $W_{\mathrm{f}\to\mathrm{i}} = B_{\mathrm{f}\to\mathrm{i}}\,u_\nu$，这就是受激发射。偶极矩算符是厄米算符，$\lvert\boldsymbol{p}_{\mathrm{if}}\rvert = \lvert\boldsymbol{p}_{\mathrm{fi}}\rvert$，所以 $B_{\mathrm{f}\to\mathrm{i}} = B_{\mathrm{f}\leftarrow\mathrm{i}}$。

但只有这两种过程，物质与辐射不可能达到热平衡：平衡时 $N_{\mathrm{i}}W_{\mathrm{f}\leftarrow\mathrm{i}} = N_{\mathrm{f}}W_{\mathrm{f}\to\mathrm{i}}$，若两个速率相等就有 $N_{\mathrm{i}} = N_{\mathrm{f}}$，违背 **Boltzmann 分布** $N_{\mathrm{f}}/N_{\mathrm{i}} = \mathrm{e}^{-h\nu_{\mathrm{fi}}/k_{\mathrm{B}}T}$。Einstein 因此提出，还有一种与辐射场无关的发射，即自发发射，速率为 $A_{\mathrm{f}\to\mathrm{i}}$。总发射速率为 $A_{\mathrm{f}\to\mathrm{i}} + B_{\mathrm{f}\to\mathrm{i}}u_\nu$，把平衡条件与 **Planck 辐射公式**比较（推导见 [5.5.5 定理 5.2.1](/5.5.5#thm-5.2.1)），得到：

**定理 15.2.1（Einstein 系数）** 对两个不简并的能级，

$$
B_{\mathrm{f}\leftarrow\mathrm{i}} = B_{\mathrm{f}\to\mathrm{i}} = \frac{\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2}{6\varepsilon_0\hbar^2},\qquad A_{\mathrm{f}\to\mathrm{i}} = \frac{8\pi h\nu_{\mathrm{fi}}^3}{c^3}\,B_{\mathrm{f}\to\mathrm{i}} = \frac{8\pi^2\nu_{\mathrm{fi}}^3}{3\varepsilon_0\hbar c^3}\,\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2 .
\tag{15.1}
$$

三个系数都由同一个跃迁偶极矩决定：只要知道 $\boldsymbol{p}_{\mathrm{fi}}$，就能算出吸收与发射的全部速率。

### 15.2.2. 自发发射与谱线宽度

半经典理论把光当作经典电磁场，其中不存在自发发射，Einstein 是用热力学论证"补上"它的。在量子电动力学中电磁场也是量子化的，即使没有光子，场仍有零点涨落；这种涨落扰动激发态，使它跃迁到较低的能级。零点涨落不会引起"自发吸收"：没有光子的场无法提供能量，否则违背能量守恒。式 (15.1) 有几个重要推论：

- 受激发射产生的光子与入射光子同频率、同相位、同方向，这是**激光**的物理基础（[5.5.5 §5.2.3](/5.5.5#sec-5.2.3)）。
- $A \propto \nu^3$：频率越高，自发发射越显著。设 $\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert = 1\,\mathrm{D}$（$3.336\times10^{-30}\,\mathrm{C\,m}$），可见光区（$500\,\mathrm{nm}$）的电子跃迁 $A \approx 2.5\times10^6\,\mathrm{s^{-1}}$，寿命约 $0.4\,\mu\mathrm{s}$；同样大小的偶极矩在微波区（$\lambda = 1\,\mathrm{cm}$）的转动跃迁，$A \approx 3\times10^{-7}\,\mathrm{s^{-1}}$，自发发射可以忽略。这也是 X 射线激光难以实现的原因：高激发态主要通过自发发射失去能量，难以维持受激发射所需的粒子数反转。
- 自发发射使激发态的寿命 $\tau$ 有限。由能量–时间不确定性关系（[6.2.1 §1.3.8](/6.2.1#sec-1.3.8)），能级有 $\delta E \approx \hbar/\tau$ 的宽度，所以吸收光谱中没有无限细的谱线，而是有一定**谱线宽度**的吸收峰。换成波数，

  $$
  \delta\tilde\nu \approx \frac{1}{2\pi c\tau} = \frac{5.3\,\mathrm{cm^{-1}}}{\tau/\mathrm{ps}} .
  $$
  这种由寿命决定的宽度称为寿命展宽，自发发射决定的是它的下限（自然线宽）；分子间的碰撞缩短寿命，使谱线进一步变宽。

### 15.2.3. 由 Einstein 系数推出 Lambert–Beer 定律

考虑光通过一层吸光物质。设单位体积中下能级与上能级的分子数为 $N_0$、$N_1$，忽略自发发射（它向各个方向发射，对入射光束的贡献可以忽略），单位体积内光子的净吸收速率为

$$
-\frac{\mathrm{d}n}{\mathrm{d}t} = N_0W_{1\leftarrow0} - N_1W_{1\to0} = (N_0 - N_1)\,B\,u_\nu .
$$
净吸收正比于两个能级的粒子数之差。热平衡时 $N_1/N_0 = \mathrm{e}^{-h\nu/k_{\mathrm{B}}T}$；对电子跃迁与大多数振动跃迁，常温下 $h\nu \gg k_{\mathrm{B}}T$，$N_1 \ll N_0$，于是 $-\mathrm{d}n/\mathrm{d}t \approx NBu_\nu$，$N$ 是单位体积内的分子总数。（若 $N_1 > N_0$，即**粒子数反转**，光在介质中被放大，这就是激光器的增益介质。）

垂直入射的光束，单位面积的光子通量为 $F = cn$，与能量密度的关系为 $u_\nu \propto h\nu\,n$。光走过 $\mathrm{d}x = c\,\mathrm{d}t$ 的距离，

$$
\frac{\mathrm{d}F}{F} = -\frac{Bh\nu}{c}\,N\,\mathrm{d}x = -\sigma N\,\mathrm{d}x,\qquad \sigma = \frac{Bh\nu}{c},
$$
$\sigma$ 称为吸收截面（量纲为面积；这里是对整条谱线积分的值，谱线有宽度时乘以归一化的线形函数）。对光程 $L$ 积分，

$$
\ln\frac{F_0}{F} = \sigma NL .
$$
光强 $I \propto F$，分子数密度 $N = N_{\mathrm{A}}c_{\mathrm{B}}$（$c_{\mathrm{B}}$ 是吸光物质的浓度），改用常用对数：

$$
\lg\frac{I_0}{I} = \varepsilon c_{\mathrm{B}}L,\qquad \varepsilon = \frac{N_{\mathrm{A}}\sigma}{\ln 10} .
$$
这就是 **Lambert–Beer 定律**，$\varepsilon$ 是**摩尔吸收系数**。它是光吸收的基本定律，适用于所有吸光物质和所有波段的电磁辐射，是分光光度法的定量基础（应用与偏离见 [6.4.9 §9.3](/6.4.9#sec-9.3)）。推导表明 $\varepsilon \propto B \propto \lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$：吸收的强弱归根到底由跃迁偶极矩决定。

### 15.2.4. 谱线的强度、宽度与选律

由以上讨论，所有类型的光谱都有共同的规律：

| 谱线的性质 | 决定因素 |
|---|---|
| 位置 | 能级差 $\Delta E = h\nu$ |
| 强度 | 跃迁偶极矩 $\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$；初态与末态的粒子数（Boltzmann 分布） |
| 宽度 | 状态的寿命 |

分子间的碰撞同时影响后两者：它改变状态的布居，从而改变强度；缩短状态的寿命，从而增加宽度。

跃迁偶极矩为零的跃迁不出现，所以首先要判断 $\boldsymbol{p}_{\mathrm{fi}}$ 是否为零，即**选择定则**。光谱学中把选律分为两个层次：

**定义 15.2.1** 一个分子要表现出某一类跃迁（转动、振动、电子等）的光谱所必须具备的性质，称为该类跃迁的**总选律**；在这一类跃迁之内，允许发生的量子数变化称为**特定选律**。

例如，转动光谱的总选律是分子有永久偶极矩，特定选律是 $\Delta J = \pm1$（15.5.2 节）。对吸收与发射，两类选律都由 $\boldsymbol{p}_{\mathrm{fi}}$ 决定。另有一类光与物质的相互作用，选律由分子的**极化率**决定，这就是 Raman 散射。

## 15.3. Raman 散射

### 15.3.1. Rayleigh 散射与 Raman 散射

光射入物质时，除了被吸收和透射，还有一小部分向各个方向散开，即光的散射。散射有两种：

- 弹性散射：光子与分子之间没有能量交换，只改变方向，散射光的频率等于入射光的频率。这就是 **Rayleigh 散射**，强度与波长的四次方成反比（$I_{\mathrm{s}} \propto \lambda^{-4}$），天空呈蓝色即源于此（[5.4.3](/5.4.3#sec-3.4.2)）。
- 非弹性散射：光子与分子交换能量，散射光的频率改变。

**定义 15.3.1（Raman 散射）** 入射光子与分子发生非弹性散射，分子在两个能级之间跃迁，散射光的频率比入射光低或高 $\Delta E/h$（$\Delta E$ 为分子的能级差），这种散射称为 **Raman 散射**。光子把能量交给分子（分子跃迁到较高能级），以较低频率离开，产生 **Stokes 线**；光子从处于较高能级的分子得到能量，以较高频率离开，产生反 Stokes 线。

Raman 散射由 Raman 与 Krishnan 于 1928 年在液体（包括苯）的散射光中发现。它非常弱：Raman 线比本来就很弱的 Rayleigh 线还要弱两三个数量级。与吸收相比，Raman 散射的入射频率 $\nu_0$ 可以任意选择（通常用可见或近红外激光），携带分子信息的是频率的改变量 $\Delta\nu = \Delta E/h$；吸收则要求 $\nu = \Delta E/h$。

![光与分子相互作用的几种过程（i、f 为分子的两个能级）：受激吸收与受激发射的速率正比于 $B\,u_\nu$，自发发射的速率为 $A$；Rayleigh 散射与 Raman 散射经由一个寿命极短的虚态（不是分子的本征态），Stokes 线的频率为 $\nu_0 - \nu_{\mathrm{fi}}$，反 Stokes 线为 $\nu_0 + \nu_{\mathrm{fi}}$，后者要求分子起始处于较高能级](./plots/light-matter-processes.py)

### 15.3.2. 经典图像与总选律

光的电场 $\boldsymbol{E}(t)$ 使分子的电子云变形，产生诱导偶极矩

$$
\boldsymbol{p}_{\mathrm{ind}} = \boldsymbol\alpha\boldsymbol{E},
$$
$\boldsymbol\alpha$ 是分子的极化率，一般是二阶张量（诱导偶极与电场不一定同向）。振荡的诱导偶极向各个方向辐射，这就是散射光。暂且把 $\boldsymbol\alpha$、$\boldsymbol{p}$、$\boldsymbol{E}$ 都当作标量。设入射光 $E(t) = E_0\cos\omega t$，分子的转动或振动使极化率以频率 $\omega_{\mathrm{int}}$ 在平均值 $\alpha_0$ 附近变化，$\alpha(t) = \alpha_0 + \Delta\alpha\cos\omega_{\mathrm{int}}t$，则

$$
p_{\mathrm{ind}}(t) = \alpha_0E_0\cos\omega t + \frac12\Delta\alpha E_0\big[\cos(\omega - \omega_{\mathrm{int}})t + \cos(\omega + \omega_{\mathrm{int}})t\big] .
$$
第一项与入射光同频率，给出 Rayleigh 散射；后两项给出频率为 $\omega - \omega_{\mathrm{int}}$ 的 Stokes 线与 $\omega + \omega_{\mathrm{int}}$ 的反 Stokes 线，它们只在 $\Delta\alpha \ne 0$ 时出现。由此得到 Raman 光谱的总选律：

- 转动 Raman 光谱要求分子的极化率各向异性：转动时分子相对于电场的取向改变，只有极化率随方向变化，诱导偶极才随转动而变化。
- 振动 Raman 光谱要求极化率随振动而变化（[6.2.16](/6.2.16#sec-16.3)）。

这是经典的推导。特定选律需要计算极化率在两个态之间的矩阵元 $\langle\mathrm{f}\vert\boldsymbol\alpha\vert\mathrm{i}\rangle\cdot\boldsymbol{E}$；经典理论也无法解释 Stokes 线比反 Stokes 线强，后者来自能级的 Boltzmann 布居（[6.4.11 §11.5.1](/6.4.11#sec-11.5.1)）。

## 15.4. 光谱范围

光谱学中谱线位置常用波数 $\tilde\nu$（单位 $\mathrm{cm^{-1}}$）表示。常用的换算：$1\,\mathrm{eV}$ 相当于 $8065.5\,\mathrm{cm^{-1}}$，$1\,\mathrm{cm^{-1}}$ 相当于 $29.98\,\mathrm{GHz}$；室温（$298\,\mathrm{K}$）的 $k_{\mathrm{B}}T/hc \approx 207\,\mathrm{cm^{-1}}$。分子光谱的各个光谱区如下：

| 光谱区 | 波长 $\lambda$ | 波数 $\tilde\nu/\mathrm{cm^{-1}}$ | 能量 $E/\mathrm{eV}$ | 主要跃迁 |
|---|---|---|---|---|
| 微波 | $30\,\mathrm{cm}$–$1\,\mathrm{mm}$ | $0.033$–$10$ | $4\times10^{-6}$–$1.2\times10^{-3}$ | 转动 |
| 远红外 | $500$–$25\,\mu\mathrm{m}$ | $20$–$400$ | $2.5\times10^{-3}$–$0.05$ | 转动、低频振动 |
| 中红外 | $25$–$2.5\,\mu\mathrm{m}$ | $400$–$4000$ | $0.05$–$0.5$ | 振动（基频） |
| 近红外 | $2.5$–$1.0\,\mu\mathrm{m}$ | $4000$–$10^4$ | $0.5$–$1.24$ | 振动的倍频与合频 |
| 可见 | $800$–$400\,\mathrm{nm}$ | $1.25\times10^4$–$2.5\times10^4$ | $1.55$–$3.1$ | 价电子 |
| 近紫外 | $400$–$200\,\mathrm{nm}$ | $2.5\times10^4$–$5\times10^4$ | $3.1$–$6.2$ | 价电子 |
| 远紫外 | $200$–$100\,\mathrm{nm}$ | $5\times10^4$–$10^5$ | $6.2$–$12.4$ | 价电子（空气吸收，需真空） |

所以纯转动光谱又称微波谱或远红外光谱，振动光谱又称红外光谱，电子光谱又称紫外–可见光谱。

## 15.5. 转动光谱

转动光谱测定的是分子的转动惯量，由它可以得到极精确的键长与键角；射电天文学也靠星际分子的转动谱线识别它们（已发现的星际分子有两百多种）。本节以双原子分子为主，最后简述多原子分子与转动 Raman 光谱。

### 15.5.1. 转动能级

双原子分子的转动近似为**刚性转子**，能级为 $E_J = J(J+1)\hbar^2/2I$（式 (2.4)），$I = \mu R^2$ 是**转动惯量**，$\mu$ 是**约化质量**，$R$ 是核间距。（分子光谱中转动量子数写 $J$，转动惯量写 $I$。）光谱学习惯用以波数表示的能级，即转动项 $F(J) = E_J/hc$。

**定义 15.5.1（转动常量）** 称

$$
\tilde B = \frac{\hbar}{4\pi cI} = \frac{h}{8\pi^2cI}
$$
为分子的**转动常量**（以波数为单位），转动项为

$$
F(J) = \tilde BJ(J+1),\qquad J = 0, 1, 2, \dots
\tag{15.2}
$$
每个能级有 $2J+1$ 重**简并**（$M_J = -J, \dots, J$）。

转动常量与转动惯量成反比：轻的分子 $\tilde B$ 大（$\ce{H2}$ 约 $60\,\mathrm{cm^{-1}}$，$\ce{HCl}$ 约 $10\,\mathrm{cm^{-1}}$），重的分子 $\tilde B$ 小（$\ce{I2}$ 约 $0.037\,\mathrm{cm^{-1}}$）。

### 15.5.2. 转动跃迁的选律

总选律：分子必须有永久电偶极矩。经典地看，有偶极矩的分子转动时，偶极矩在空间的方向不断改变，相当于一个旋转的偶极子，能与同频率的电磁波交换能量。所以 $\ce{HCl}$、$\ce{CO}$ 有纯转动光谱，同核双原子分子（$\ce{H2}$、$\ce{N2}$）与 $\ce{CO2}$ 这样有对称中心的线形分子没有。

特定选律：$\Delta J = \pm1$，$\Delta M_J = 0, \pm1$。设分子的永久偶极矩 $p_0$ 沿键轴，键轴的方向为 $(\theta, \phi)$，偶极矩在实验室坐标系中的分量为

$$
p_z = p_0\cos\theta,\qquad p_x \pm \mathrm{i}p_y = p_0\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi} .
$$
跃迁偶极矩的 $z$ 分量为 $p_0\int Y_{J'}^{M_J'*}\cos\theta\,Y_J^{M_J}\,\mathrm{d}\Omega$。由连带 Legendre 函数的递推关系，$\cos\theta\,Y_J^{M_J}$ 是 $Y_{J+1}^{M_J}$ 与 $Y_{J-1}^{M_J}$ 的线性组合；再由**球面调和函数**的正交性，积分只在 $J' = J \pm 1$、$M_J' = M_J$ 时不为零。$x$、$y$ 分量含 $\mathrm{e}^{\pm\mathrm{i}\phi}$，给出 $M_J' = M_J \pm 1$。物理上，光子带有一个单位的角动量，吸收或发射一个光子时分子的角动量只能改变一个单位；而 $Y_J$ 的**宇称**为 $(-1)^J$，偶极算符是奇宇称，$\Delta J = 0$ 也被排除。

吸收谱线 $J+1 \leftarrow J$ 的波数为

$$
\tilde\nu(J+1 \leftarrow J) = F(J+1) - F(J) = 2\tilde B(J+1),\qquad J = 0, 1, 2, \dots
\tag{15.3}
$$
纯转动光谱是间隔为 $2\tilde B$ 的一组等距谱线，第一条谱线在 $2\tilde B$。

**例 15.5.1** $^{12}\mathrm{C}^{16}\mathrm{O}$ 的 $J = 1 \leftarrow 0$ 跃迁在 $115.271\,\mathrm{GHz}$，求它的键长。

由式 (15.3)，$2\tilde B c = 115.271\,\mathrm{GHz}$，以频率表示的转动常量 $B = \tilde Bc = 57.636\,\mathrm{GHz}$，$\tilde B = 1.9225\,\mathrm{cm^{-1}}$。$I = h/(8\pi^2 B) = 1.4560\times10^{-46}\,\mathrm{kg\,m^2}$。约化质量 $\mu = \frac{12.000 \times 15.995}{27.995}\,\mathrm{u} = 6.856\,\mathrm{u} = 1.1385\times10^{-26}\,\mathrm{kg}$，所以 $R = (I/\mu)^{1/2} = 113.1\,\mathrm{pm}$。这一谱线是射电天文学中追踪星际分子云的标准谱线。

:::

微波测量的精度可达 $10^{-7}$ 甚至更高，因此转动光谱给出的键长是最精确的分子结构数据之一。严格说，由振动基态测得的是 $R_0 = \langle R^{-2}\rangle^{-1/2}$，与势能极小处的平衡键长 $R_{\mathrm{e}}$ 略有差别（[6.2.16](/6.2.16#sec-16.4)）。

### 15.5.3. 谱线强度

谱线强度主要取决于初态的粒子数。按 Boltzmann 分布，第 $J$ 能级的相对粒子数为

$$
\frac{N_J}{N} \propto (2J+1)\,\mathrm{e}^{-hc\tilde BJ(J+1)/k_{\mathrm{B}}T} .
$$
简并度 $2J+1$ 随 $J$ 增加，Boltzmann 因子随 $J$ 减小，所以 $N_J$ 先增后减。令 $\mathrm{d}N_J/\mathrm{d}J = 0$，粒子数最多的能级为

$$
J_{\max} \approx \Big(\frac{k_{\mathrm{B}}T}{2hc\tilde B}\Big)^{1/2} - \frac12 .
$$
例如 $\ce{H^{35}Cl}$（$\tilde B_0 = 10.44\,\mathrm{cm^{-1}}$）在 $300\,\mathrm{K}$ 时 $k_{\mathrm{B}}T/hc = 208.5\,\mathrm{cm^{-1}}$，$J_{\max} \approx 2.7$，即 $J = 3$ 附近的能级布居最多。吸收强度还要乘上跃迁偶极矩的角度因子 $(J+1)/(2J+1)$ 与频率因子（$\tilde\nu$ 越大，每次吸收的能量越大，受激发射的抵消越小），所以最强的吸收线落在 $5 \leftarrow 4$ 附近（下图左）。

### 15.5.4. 离心畸变

真实的化学键不是刚性的。转动越快，离心作用把两个原子拉得越开，转动惯量变大，能级比刚性转子的低：

**定义 15.5.2** 计入键长随转动的伸长，双原子分子的转动项为

$$
F(J) = \tilde BJ(J+1) - \tilde DJ^2(J+1)^2,
$$
修正项称为**离心畸变**，$\tilde D$ 是离心畸变常量。

对谐振的化学键可以证明 $\tilde D = 4\tilde B^3/\tilde\nu_{\mathrm{vib}}^2$（$\tilde\nu_{\mathrm{vib}}$ 是振动波数）：键越硬，畸变越小。$\ce{HCl}$ 的 $\tilde D = 5.3\times10^{-4}\,\mathrm{cm^{-1}}$，只有 $\tilde B$ 的二万分之一。谱线波数变为

$$
\tilde\nu(J+1 \leftarrow J) = 2\tilde B(J+1) - 4\tilde D(J+1)^3,
$$
高 $J$ 的谱线间隔逐渐缩小。

![左：$300\,\mathrm{K}$ 时 $\ce{H^{35}Cl}$ 的纯转动吸收谱（按式 (15.2)、离心畸变与 Boltzmann 分布计算的相对强度），谱线间隔约 $2\tilde B$；右：$300\,\mathrm{K}$ 时 $^{14}\mathrm{N}_2$ 的转动 Raman 光谱，Stokes 线与反 Stokes 线分布在 Rayleigh 线两侧，相邻谱线的间隔为 $4\tilde B$，第一条离 Rayleigh 线 $6\tilde B$，偶数 $J$ 与奇数 $J$ 的谱线强度按核自旋统计交替为 $2:1$](./plots/rotational-spectra.py)

### 15.5.5. 多原子分子的转动

刚体的转动由三个主转动惯量 $I_a \le I_b \le I_c$ 描述，相应的转动常量 $\tilde A \ge \tilde B \ge \tilde C$（$\tilde A = h/8\pi^2cI_a$ 等）。按主转动惯量的关系，分子分为四类：

| 类型 | 主转动惯量 | 例子 | 转动项 |
|---|---|---|---|
| 线形转子 | $I_a = 0$，$I_b = I_c$ | $\ce{HCl}$、$\ce{CO2}$、$\ce{HC#CH}$ | $\tilde BJ(J+1)$ |
| 球陀螺 | $I_a = I_b = I_c$ | $\ce{CH4}$、$\ce{SF6}$ | $\tilde BJ(J+1)$，简并度 $(2J+1)^2$ |
| 对称陀螺 | 两个相等 | 长形：$\ce{CH3Cl}$（$I_a < I_b = I_c$）；扁形：$\ce{NH3}$、$\ce{C6H6}$（$I_a = I_b < I_c$） | 长形 $\tilde BJ(J+1) + (\tilde A - \tilde B)K^2$；扁形 $\tilde BJ(J+1) + (\tilde C - \tilde B)K^2$ |
| 不对称陀螺 | 三个都不相等 | $\ce{H2O}$、$\ce{CH2O}$ | 无解析式 |

对称陀螺多一个量子数 $K = 0, \pm1, \dots, \pm J$，$K\hbar$ 是角动量在分子对称轴上的分量；$\lvert K\rvert = J$ 时分子基本绕对称轴转动，$K = 0$ 时绕垂直于对称轴的轴转动。对称陀螺的偶极矩沿对称轴，转动不改变它在对称轴方向上的角动量分量，特定选律为 $\Delta J = \pm1$、$\Delta K = 0$，谱线位置仍是 $2\tilde B(J+1)$，与线形分子相同。球陀螺没有永久偶极矩，没有纯转动光谱。线形分子中只有没有对称中心的（$\ce{OCS}$、$\ce{HCN}$）有转动光谱。

### 15.5.6. 转动 Raman 光谱

转动 Raman 光谱的总选律是极化率各向异性：线形分子（包括同核双原子分子 $\ce{H2}$、$\ce{N2}$、$\ce{O2}$ 与 $\ce{CO2}$）和对称陀螺都是转动 Raman 活性的，球陀螺不是。所以没有纯转动吸收光谱的同核双原子分子，可以用转动 Raman 光谱测定键长。

线形分子的特定选律是 $\Delta J = 0, \pm2$。可以这样理解：线形分子的极化率可以想象成一个以键轴为对称轴的椭球，分子转过 $180^\circ$ 后椭球与原来重合，所以转动频率为 $\omega_{\mathrm{rot}}$ 时极化率以 $2\omega_{\mathrm{rot}}$ 变化，相当于角动量改变两个单位；量子力学上，极化率张量的各向异性部分按 $l = 2$ 的球面调和函数变换。$\Delta J = 0$ 就是 Rayleigh 线。Stokes 线（$J+2 \leftarrow J$）与反 Stokes 线（$J \leftarrow J+2$）的位置为

$$
\tilde\nu = \tilde\nu_0 \mp \big[F(J+2) - F(J)\big] = \tilde\nu_0 \mp 2\tilde B(2J+3),\qquad J = 0, 1, 2, \dots
$$
第一条谱线离 Rayleigh 线 $6\tilde B$，此后的间隔为 $4\tilde B$。

### 15.5.7. 核自旋统计

上图右的 $\ce{N2}$ 转动 Raman 光谱中，偶数 $J$ 与奇数 $J$ 的谱线强度交替；$\ce{CO2}$ 的转动光谱中奇数 $J$ 的谱线根本不出现。这是原子核的全同粒子效应。

同核双原子分子的两个原子核是全同粒子。按 **Pauli 原理**，交换两个核时，核为**费米子**（**核自旋量子数** $I$ 为半整数）的总波函数反对称，为**玻色子**（$I$ 为整数）的总波函数对称。对 $\Sigma_{\mathrm{g}}^+$ 电子态，交换两核相当于把分子转过 $180^\circ$，转动波函数 $Y_J^{M_J}$ 变为 $(-1)^JY_J^{M_J}$；核自旋的 $(2I+1)^2$ 个状态中，交换对称的有 $(I+1)(2I+1)$ 个，反对称的有 $I(2I+1)$ 个。于是每个转动能级只能与某一种对称性的核自旋状态组合：

| 核 | 偶数 $J$ 配 | 奇数 $J$ 配 | 统计权重比 偶 : 奇 | 例子 |
|---|---|---|---|---|
| 费米子 | 反对称核自旋 | 对称核自旋 | $I : (I+1)$ | $\ce{H2}$（$I = \frac12$）：$1 : 3$ |
| 玻色子 | 对称核自旋 | 反对称核自旋 | $(I+1) : I$ | $^{14}\mathrm{N}_2$（$I = 1$）：$2 : 1$；$^{16}\mathrm{O}$ 的 $I = 0$：奇数 $J$ 不存在 |

$\ce{H2}$ 中奇数 $J$ 的正氢与偶数 $J$ 的**仲氢**在没有催化剂时几乎不相互转化，表现为两种不同的物质，影响低温热容与转动配分函数（[6.3.11 §11.5](/6.3.11#sec-11.5)）。$\ce{CO2}$ 中两个 $^{16}\mathrm{O}$ 是 $I = 0$ 的玻色子，核自旋只有一个对称的状态，所以基态 $\ce{CO2}$ 只有偶数 $J$ 的转动能级，转动 Raman 光谱的谱线间隔为 $8\tilde B$。

## 小结

- 分子光谱的层次：$\Delta E_{\mathrm{r}} \ll \Delta E_{\mathrm{v}} \ll \Delta E_{\mathrm{e}}$；转动光谱在微波与远红外区（线状），振动光谱在红外区（带状），电子光谱在紫外–可见区（带系）。
- 吸收与发射（$h\nu = \Delta E$）：三个 Einstein 系数由跃迁偶极矩决定（定理 15.2.1），$B = \lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2/6\varepsilon_0\hbar^2$，$A = (8\pi h\nu^3/c^3)B$。自发发射使激发态寿命有限，谱线有宽度 $\delta\tilde\nu \approx 1/2\pi c\tau$；由 Einstein 系数推出 Lambert–Beer 定律，$\varepsilon \propto \lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$。
- 谱线位置 ← 能级差；强度 ← $\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$ 与 Boltzmann 布居；宽度 ← 寿命。选律分总选律与特定选律（定义 15.2.1）。
- Raman 散射（定义 15.3.1）：入射频率任意，频移 $\Delta\nu = \Delta E/h$；由极化率的变化决定选律。
- 转动光谱：

  | | 纯转动吸收 | 转动 Raman |
  |---|---|---|
  | 总选律 | 永久偶极矩 | 极化率各向异性 |
  | 特定选律（线形分子） | $\Delta J = \pm1$ | $\Delta J = 0, \pm2$ |
  | 谱线 | $2\tilde B(J+1)$，间隔 $2\tilde B$ | $\tilde\nu_0 \mp 2\tilde B(2J+3)$，间隔 $4\tilde B$ |

- 转动常量 $\tilde B = h/8\pi^2cI$（定义 15.5.1）给出键长；强度按 $(2J+1)\mathrm{e}^{-hc\tilde BJ(J+1)/k_{\mathrm{B}}T}$ 先增后减；离心畸变 $-\tilde DJ^2(J+1)^2$（定义 15.5.2）。
- 同核双原子分子的谱线强度由核自旋统计决定：$\ce{H2}$ 偶 : 奇 $= 1:3$，$\ce{N2}$ 为 $2:1$，$^{16}\mathrm{O}$ 的分子只有偶数（$\ce{CO2}$）或奇数 $J$。

## 思考题

1. 下列分子中哪些有纯转动吸收光谱，哪些有转动 Raman 光谱：$\ce{H2}$、$\ce{HCl}$、$\ce{CO2}$、$\ce{OCS}$、$\ce{CH4}$、$\ce{CH3Cl}$、$\ce{SF6}$、$\ce{H2O}$？

   **答** 纯转动吸收要求永久偶极矩：$\ce{HCl}$、$\ce{OCS}$、$\ce{CH3Cl}$、$\ce{H2O}$ 有；$\ce{H2}$、$\ce{CO2}$（有对称中心）、$\ce{CH4}$、$\ce{SF6}$（球陀螺）没有。转动 Raman 要求极化率各向异性：除球陀螺 $\ce{CH4}$、$\ce{SF6}$ 外都有。

2. $\ce{H^{35}Cl}$ 纯转动光谱中相邻谱线的间隔约为 $20.9\,\mathrm{cm^{-1}}$。估计 $\ce{D^{35}Cl}$ 的谱线间隔（设键长相同，$m_{\mathrm{D}} = 2.014\,\mathrm{u}$，$m_{\mathrm{H}} = 1.008\,\mathrm{u}$，$m_{\mathrm{Cl}} = 34.969\,\mathrm{u}$）。

   **答** 键长相同时 $\tilde B \propto 1/\mu$。$\mu_{\mathrm{HCl}} = 1.008 \times 34.969/35.977 = 0.9797\,\mathrm{u}$，$\mu_{\mathrm{DCl}} = 2.014 \times 34.969/36.983 = 1.9043\,\mathrm{u}$，比值 $0.5145$。所以 $\ce{DCl}$ 的间隔约为 $20.9 \times 0.5145 = 10.8\,\mathrm{cm^{-1}}$（实测 $2\tilde B_0 \approx 10.8\,\mathrm{cm^{-1}}$）。

3. 证明：同一条谱线 $\mathrm{f} \leftarrow \mathrm{i}$ 的自发发射速率与热辐射场中的受激发射速率之比为 $\mathrm{e}^{h\nu/k_{\mathrm{B}}T} - 1$，并据此说明为什么在室温下的微波区，受激发射与吸收几乎抵消，转动吸收线很弱。

   **答** 由式 (15.1)，$A/(Bu_\nu) = (8\pi h\nu^3/c^3)/u_\nu$；代入 Planck 公式 $u_\nu = (8\pi h\nu^3/c^3)/(\mathrm{e}^{h\nu/k_{\mathrm{B}}T} - 1)$，比值为 $\mathrm{e}^{h\nu/k_{\mathrm{B}}T} - 1$。微波区 $h\nu \ll k_{\mathrm{B}}T$（$\tilde\nu = 1\,\mathrm{cm^{-1}}$ 时 $h\nu/k_{\mathrm{B}}T \approx 0.005$），一方面自发发射远弱于受激发射；另一方面，计入简并度后净吸收正比于 $N_J(1 - \mathrm{e}^{-h\nu/k_{\mathrm{B}}T})$，上下能级（每个状态）的布居几乎相等，净吸收只有总吸收的 $h\nu/k_{\mathrm{B}}T$ 量级。所以微波吸收很弱，需要长光程和灵敏的检测方法。

4. $^{16}\mathrm{O}_2$ 的电子基态是 $^3\Sigma_{\mathrm{g}}^-$。已知 $^{16}\mathrm{O}$ 核的 $I = 0$，而 $\Sigma_{\mathrm{g}}^-$ 电子波函数在交换两核时变号。$^{16}\mathrm{O}_2$ 允许哪些转动能级？$^{16}\mathrm{O}^{18}\mathrm{O}$ 呢？

   **答** 两个 $^{16}\mathrm{O}$ 是 $I = 0$ 的玻色子，总波函数对交换必须对称，核自旋只有一个对称的状态。电子部分贡献因子 $-1$，转动部分贡献 $(-1)^N$（$N$ 为不计自旋的转动量子数），所以只允许 $(-1)^{N+1} = +1$，即奇数 $N$；转动 Raman 光谱中偶数 $N$ 的谱线缺失。$^{16}\mathrm{O}^{18}\mathrm{O}$ 的两个核不是全同粒子，没有这一限制，所有 $N$ 都存在。
