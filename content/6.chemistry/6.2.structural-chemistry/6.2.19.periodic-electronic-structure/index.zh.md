---
title: 周期性体系的电子结构
description: 用分子轨道的语言建立能带理论：从 n 元环的 Hückel 解到 Bloch 函数与色散关系、能带宽度与走向；态密度、s–p 混合与能带的数值求解；由能带分析 Pt(CN)₄²⁻ 链与过渡金属内聚能；超晶胞的能带折叠与 Peierls 畸变；倒易点阵、Brillouin 区与 Fermi 面；石墨烯、h-BN、金刚石与闪锌矿的电子结构。
---

[6.2.18](/6.2.18) 描述了周期性结构的几何与对称性，本章研究其中的电子。物理学从近自由电子或周期势出发得到**能带**（[5.5.6](/5.5.6#sec-6.2)）；化学家则可以把一维晶体看作一个无限大的环状分子，从 **Hückel 分子轨道法**（[6.2.12](/6.2.12)）出发，用平移群的**投影算符**构造晶体中的"分子轨道"。两条路得到同样的数学（**紧束缚模型**），但化学的语言让能带与成键、反键直接对应：能带的宽度反映轨道之间的重叠，能带的走向反映轨道的对称性，能带的占据决定成键的强弱。本章先在一维中建立能带、色散与态密度的概念（19.1、19.2），用它们定性分析实际体系的结构与性质（19.3），讨论超晶胞与 Peierls 畸变（19.4），再推广到三维的倒易空间、Brillouin 区与 Fermi 面（19.5），最后分析石墨烯、金刚石等典型晶体（19.6）。这些工具是下两章分析表面吸附与催化（[6.2.20](/6.2.20)、[6.2.21](/6.2.21)）的基础。

## 19.1. 从分子轨道到能带

### 19.1.1. 无限大的环

考虑一维周期性体系（直线点阵），每个点阵点上可以是任何结构单元，如一个 H 原子或一个 CH 单元。把这条无限长的链首尾相接，看作一个无限大的环状分子：环足够大时，它的任何局部都感受不到曲率。这相当于给链加上**周期性边界条件**（Born–von Kármán 边界条件）。

先看最简单的情形：每个结构单元只贡献一个原子轨道，原子间距均匀，例如假想的一维氢链（每个 H 贡献一个 $1\mathrm{s}$ 轨道）或假想的等键长聚乙炔 π 体系（每个 C 贡献一个 $2\mathrm{p}_\pi$ 轨道）。对 $n$ 元环（对称性 $D_{n\mathrm{h}}$），只需用其中循环子群 $C_n$ 的 $n$ 个一维不可约表示。$C_n^p$ 在第 $j$ 个不可约表示中的**特征标**是 $\mathrm{e}^{2\pi\mathrm{i}pj/n}$（[6.2.10](/6.2.10)），用投影算符（[6.2.11](/6.2.11#sec-11.3.1)）作用于一个原子轨道 $\phi_0$，得到全部 $n$ 个分子轨道：

$$
\psi_j = \frac{1}{\sqrt n}\sum_{p=0}^{n-1}\mathrm{e}^{2\pi\mathrm{i}pj/n}\,\hat{C}_n^p\phi_0 = \frac{1}{\sqrt n}\sum_{p=0}^{n-1}\mathrm{e}^{2\pi\mathrm{i}pj/n}\,\phi_p,
\qquad j = 0, \pm1, \pm2, \dots,
$$
其中 $\phi_p = \hat{C}_n^p\phi_0$ 是第 $p$ 个原子上的轨道，$j$ 取 $n$ 个连续的整数：$n$ 为奇数时 $\lvert j\rvert \le \frac{n-1}{2}$，$n$ 为偶数时 $-\frac n2 < j \le \frac n2$。$j = 0$ 对应全对称表示 $A$，$n$ 为偶数时 $j = \frac n2$ 对应 $B$。

每个不可约表示只出现一次，所以 $\psi_j$ 直接就是 Hückel 近似下的分子轨道，无须再解**久期方程**。只计入相邻原子之间的**共振积分** $\beta$，忽略**重叠积分**，能量为

$$
E_j = \langle\psi_j|\hat{H}|\psi_j\rangle = \alpha + \beta\left(\mathrm{e}^{2\pi\mathrm{i}j/n} + \mathrm{e}^{-2\pi\mathrm{i}j/n}\right) = \alpha + 2\beta\cos\frac{2\pi j}{n}.
\tag{19.1}
$$
$\psi_j$ 与 $\psi_{-j}$ 能量简并，可以线性组合成实函数（$\cos$ 型与 $\sin$ 型）。能量最低的 $j = 0$，$E_0 = \alpha + 2\beta$，$\psi_0 = n^{-1/2}\sum_p\phi_p$ 中所有原子轨道同相，对 s 或 $\mathrm{p}_\pi$ 轨道是全成键的；$n$ 为偶数时能量最高的 $j = \frac n2$，$E = \alpha - 2\beta$，$\psi = n^{-1/2}\sum_p(-1)^p\phi_p$ 中相邻原子轨道全部反相，是全反键的。两者之间的轨道按节点定理（[6.2.2](/6.2.2)）排列：从全成键的轨道出发，逐渐增加相位翻转的次数，能级逐渐升高，直至全反键。苯（$n = 6$）的 $\alpha + 2\beta$、$\alpha + \beta$（二重）、$\alpha - \beta$（二重）、$\alpha - 2\beta$ 正是式 (19.1) 的特例（[6.5.2](/6.5.2)）。

### 19.1.2. 波矢、色散与 Brillouin 区

$n \to \infty$ 时，式 (19.1) 的能级在 $[\alpha + 2\beta, \alpha - 2\beta]$ 中越来越密，按分子轨道能级图的画法将是一条无法分辨的连续带（下图 (a)）。更好的画法是把能量看作一个连续变量的函数。设点阵参数为 $a$，定义**波矢**

$$
k \equiv \frac{2\pi j}{na},
$$
$n \to \infty$ 时 $k$ 准连续地变化，式 (19.1) 变成

$$
E(k) = \alpha + 2\beta\cos ka.
\tag{19.2}
$$
这条曲线就是一条能带，能量随 $k$ 的变化关系 $E(k)$ 称为能带的**色散关系**，所有能带的 $E(k)$ 合起来称为能带结构（band structure）。由 $j$ 的取值范围，

$$
-\frac{\pi}{a} < k \le \frac{\pi}{a},
$$
这个区间包含了所有不同的 $k$：如果不限定 $k$ 的范围，$E(k)$ 是周期为 $2\pi/a$ 的函数，$k$ 与 $k + 2\pi/a$ 描述同一个状态。这一区间称为第一 **Brillouin 区**，$k$ 所在的空间称为倒易空间（reciprocal space）。由于 $E(k) = E(-k)$，能带图通常只画 $0 \le k \le \pi/a$。

$k$ 有两重含义：

- $j$ 标记 $C_n$ 的不可约表示，所以 $k$ 标记周期性体系中能带波函数所属的平移群的**不可约表示**，即它的对称性。平移群是无限阶的 Abel 群，不可约表示有无数个，因此需要一个连续变量作标记。
- $j$ 也对应分子轨道的节点数，所以 $k$ 也反映能带波函数的节点数：对 s 轨道，$k = 0$ 没有节点，$k = \pi/a$ 每两个原子之间都有一个节点。但"$k$ 越大节点越多、能量越高"并不总是成立，要看组成能带的轨道（§19.1.5）。

能带中的波函数称为晶体轨道（crystal orbital），也称能带轨道。

![从 Hückel 环到一维能带。(a) n 元环的能级（式 19.1，β < 0），n → ∞ 时填满宽为 4|β| 的能带；(b) 第一 Brillouin 区中的色散关系：s 能带（虚线计入重叠 S = 0.15，反键一端被抬得更高）与走向相反的 pσ 能带；(c) 一维 s 能带的态密度，在两个带边发散，阴影为半满时的占据部分](./plots/ring-to-band.py)

### 19.1.3. Bloch 函数

令 $n \to \infty$，用 $k$ 代替 $j$，环的分子轨道成为

$$
\psi_k = \frac{1}{\sqrt n}\sum_{p}\mathrm{e}^{\mathrm{i}kpa}\,\phi_p.
$$
同一结果也可以直接用平移群得到。$\hat{T}_p$ 是平移 $pa$ 的操作（[6.2.18](/6.2.18#def-18.1.1)），它把位于原点的原子轨道 $\phi(\boldsymbol{r})$ 变成 $\phi(\boldsymbol{r} - pa\boldsymbol{e}_x) = \phi_p$；它在不可约表示 $k$ 中的特征标是 $\mathrm{e}^{\mathrm{i}kpa}$。平移群的投影算符给出

$$
\psi_k(\boldsymbol{r}) \propto \sum_p \mathrm{e}^{\mathrm{i}kpa}\,\hat{T}_p\phi(\boldsymbol{r}) = \sum_p \mathrm{e}^{\mathrm{i}kpa}\,\phi(\boldsymbol{r} - pa\boldsymbol{e}_x).
$$

**定义 19.1.1（Bloch 函数）** 由一个晶胞中的轨道 $\phi$ 按平移群的不可约表示 $k$ 组合成的函数

$$
\psi_k(\boldsymbol{r}) = \frac{1}{\sqrt n}\sum_p \mathrm{e}^{\mathrm{i}kpa}\,\phi(\boldsymbol{r} - pa\boldsymbol{e}_x)
$$
称为 **Bloch 函数**（Bloch sum）。它就是平移群的**对称性匹配线性组合**。

直接验证：$\psi_k(\boldsymbol{r} + a\boldsymbol{e}_x) = \frac{1}{\sqrt n}\sum_p\mathrm{e}^{\mathrm{i}kpa}\phi(\boldsymbol{r} - (p-1)a\boldsymbol{e}_x) = \mathrm{e}^{\mathrm{i}ka}\psi_k(\boldsymbol{r})$。这正是 **Bloch 定理**（[5.5.6](/5.5.6#sec-6.2.2)）对周期体系本征态的要求：平移一个周期，波函数只乘一个相因子。从群论看，Bloch 定理不过是说能量本征函数可以按平移群的不可约表示分类（[6.2.11](/6.2.11#sec-11.1)），每个 $k$ 就是一个对称类。式 (19.2) 就是 [5.5.6](/5.5.6#sec-6.2.3) 中的紧束缚能带 $E = \varepsilon_0 - 2t\cos ka$，其中 $\varepsilon_0 = \alpha$，跳跃积分 $t = -\beta$。

对 s 或 $\mathrm{p}_\pi$ 轨道：$k = 0$（对应 $j = 0$）时各原子轨道同相，全成键；$k = \pi/a$（对应 $j = \frac n2$）时相邻轨道反相，全反键。

### 19.1.4. 能带的宽度

由式 (19.2)，能带的宽度为 $4\lvert\beta\rvert$。式 (19.2) 是在忽略相邻轨道重叠积分 $S$ 的 Hückel 近似下得到的；计入 $S$ 后，$\langle\psi_k|\psi_k\rangle = 1 + 2S\cos ka$，

$$
E(k) = \frac{\alpha + 2\beta\cos ka}{1 + 2S\cos ka}.
$$
取 $\alpha = 0$，$S > 0$、$\beta < 0$ 时带底为 $2\beta/(1+2S)$，带顶为 $-2\beta/(1-2S)$，带顶升高得比带底降低得多，能带的重心上移：反键的去稳定化大于成键的稳定化，与 $\ce{H2+}$ 中成键与反键轨道的不对称（[6.2.8](/6.2.8)）是同一件事。

由此得到两条认识：

- 能带宽度随 $\lvert\beta\rvert$（大致与 $S$ 成正比）增大。一维氢链的原子间距越小，$1\mathrm{s}$ 能带越宽，并且围绕能带重心不对称地展开。
- 反过来，能带在能量上宽，说明 $\beta$ 大，能带轨道在空间上离域程度大：能量上的"离域"对应空间上的离域。每个原子与 $z$ 个近邻相互作用时，能带宽度为 $2z\lvert\beta\rvert$（一维 $4\lvert\beta\rvert$，二维正方晶格 $8\lvert\beta\rvert$，简单立方 $12\lvert\beta\rvert$），所以能带宽度随配位数增加而增加，例如表面原子的能带比体相窄（[6.2.20](/6.2.20)）。

### 19.1.5. 能带的走向

$E(k)$ 从 $k = 0$ 到 $\pi/a$ 是升高还是降低，取决于晶胞中轨道的对称性：

- s、$\mathrm{p}_\pi$ 以及 $\mathrm{d}_{z^2}$（$\mathrm{d}_\sigma$，沿链轴）：$k = 0$ 时同相的相邻轨道相互成键，$k = \pi/a$ 时全反键，能带从 $k = 0$ 到 $\pi/a$ 不断升高；$\mathrm{d}_\pi$、$\mathrm{d}_\delta$ 同理，只是宽度依次变小。
- $\mathrm{p}_\sigma$（沿链轴的 p 轨道）：$k = 0$ 时各轨道同相，相邻原子相对的两瓣符号相反，反而是全反键；$k = \pi/a$ 时相邻轨道反相，相对的两瓣同号，是全成键。所以 $\mathrm{p}_\sigma$ 能带从 $k = 0$ 到 $\pi/a$ 不断降低。

晶胞中的轨道也可以是分子轨道而不只是原子轨道，规则相同：能带的色散由晶胞中轨道之间在 $k = 0$ 与 $k = \pi/a$ 处的成键或反键性质决定。不论走向如何，能带中能量较高的部分总是含有更多的反键成分。

## 19.2. 态密度与能带的求解

### 19.2.1. 态密度与 Fermi 能级

能带中每个 $k$ 对应一个态。比能带结构更简化的描述是**态密度** $\rho(E)$（简称 DOS）：能量在 $E$ 到 $E + \mathrm{d}E$ 之间的态数为 $\rho(E)\,\mathrm{d}E$。长为 $na$ 的链上允许的 $k$ 间隔为 $\frac{2\pi}{na}$，再计入 $\pm k$ 两支，有

$$
\rho(E) = \frac{na}{\pi}\left\lvert\frac{\mathrm{d}E}{\mathrm{d}k}\right\rvert^{-1}.
$$
对式 (19.2)，$\frac{\mathrm{d}E}{\mathrm{d}k} = -2\beta a\sin ka$，每个原子平均

$$
\frac{\rho(E)}{n} = \frac{1}{\pi\sqrt{4\beta^2 - (E-\alpha)^2}}.
$$
能带在 $k = 0$ 与 $k = \pi/a$ 处是平的，$\mathrm{d}E/\mathrm{d}k = 0$，DOS 发散（van Hove 奇点）。由此得到一个普遍的特点：一维能带的 DOS 在两头各有一个尖峰（上图 (c)），这一特点常用来从 DOS 中辨认一维能带。DOS 也继承了能带的性质：一个能带对应的 DOS 的上半部分通常含有更多的反键成分，电子占据这部分会削弱相应的化学键；DOS 在能量上分布得宽，说明能带轨道在空间上离域。

电子按 Pauli 原理从低到高填充能带。0 K 时被占据的最高能级称为 Fermi 能级，其能量即 **Fermi 能量** $E_{\mathrm{F}}$（[5.5.6](/5.5.6#def-6.1.3)），对应的波矢称为 Fermi 波矢 $k_{\mathrm{F}}$。一维氢链每个原子一个电子，能带半满，$E_{\mathrm{F}} = \alpha$，$k_{\mathrm{F}} = \pi/2a$。

### 19.2.2. 能带的求解：s 与 pσ 的混合

再看一个稍复杂的一维体系：每个晶胞一个原子，提供 s 与 $\mathrm{p}_\sigma$ 两个轨道。它们在平移群下的 SALC 是两个 Bloch 函数

$$
\psi_{\mathrm{s}}(k) = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}kpa}\phi_{\mathrm{s},p},\qquad
\psi_{\mathrm{p}\sigma}(k) = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}kpa}\phi_{\mathrm{p}\sigma,p}.
$$
若不考虑两者的混合，各自给出一条能带 $E_{\mathrm{s}}(k) = \alpha_{\mathrm{s}} + 2\beta_{\mathrm{ss}}\cos ka$ 与 $E_{\mathrm{p}\sigma}(k) = \alpha_{\mathrm{p}} + 2\beta_{\mathrm{pp}}\cos ka$（$\beta_{\mathrm{pp}} > 0$，走向向下）。但同一个 $k$ 下两者属于平移群的同一个不可约表示，可以混合。以 $|1\rangle = \psi_{\mathrm{s}}(k)$、$|2\rangle = \psi_{\mathrm{p}\sigma}(k)$ 为基，Hückel 近似下的久期行列式为

$$
\begin{vmatrix}
\alpha_{\mathrm{s}} + 2\beta_{\mathrm{ss}}\cos ka - E & 2\mathrm{i}\beta_{\mathrm{sp}}\sin ka \\
-2\mathrm{i}\beta_{\mathrm{sp}}\sin ka & \alpha_{\mathrm{p}} + 2\beta_{\mathrm{pp}}\cos ka - E
\end{vmatrix} = 0,
$$
其中 $\beta_{\mathrm{sp}}$ 是 s 轨道与相邻原子 $\mathrm{p}_\sigma$ 轨道的共振积分。非对角元来自 s 轨道与左右两个邻居的 $\mathrm{p}_\sigma$ 的相互作用：$\mathrm{p}_\sigma$ 的正瓣朝向一个邻居、负瓣朝向另一个，两项符号相反，合起来是 $\beta_{\mathrm{sp}}(\mathrm{e}^{\mathrm{i}ka} - \mathrm{e}^{-\mathrm{i}ka})$。

- $k = 0$ 与 $k = \pi/a$ 时非对角元为零，s 与 $\mathrm{p}_\sigma$ 不混合。这两点上 Bloch 函数对通过原子的反演有确定的宇称：s 的 Bloch 函数是偶的，$\mathrm{p}_\sigma$ 的是奇的。
- 其他 $k$ 处两者混合（杂化），两条能带被推得更开；若未混合的两条能带相交，混合使它们避免交叉，能带轨道的成分随 $k$ 由 s 逐渐变为 p（下图 (b)）。
- s 与 $\mathrm{p}_\pi$ 在任何 $k$ 都不混合：$\mathrm{p}_\pi$ 对包含链轴的镜面是反对称的，s 是对称的。

![一维链中 s 与 pσ 能带的混合（颜色表示 s 成分）。(a) 两条能带不相交时，混合使它们分得更开；(b) 未混合的能带（虚线、点线）相交时，混合使它们避免交叉，每条能带的成分由 s 逐渐变为 p](./plots/sp-mixing.py)

### 19.2.3. 实际体系的能带计算

实际体系的晶胞中有许多轨道，能带能量与能带轨道都不可能写成 $k$ 的解析函数。实际计算（如用密度泛函理论，[6.2.14](/6.2.14)）在 Brillouin 区中取一组离散的 $k$ 点，在每个 $k$ 点上像分子一样求解广义久期方程

$$
\det\bigl(H(k) - E\,S(k)\bigr) = 0,
$$
其中 $H(k)$、$S(k)$ 是以晶胞中各轨道的 Bloch 函数为基的哈密顿矩阵与重叠矩阵，阶数等于晶胞中的轨道数。真实晶体中有约 $10^{23}$ 个 $k$ 点，计算时用几十到几千个 $k$ 点的解来近似：沿高对称路径的点给出能带结构图，在整个 Brillouin 区中均匀撒点再统计能量分布给出 DOS。

### 19.2.4. 金属、半导体与绝缘体

能带结构中的几个基本概念（[5.5.6](/5.5.6#sec-6.3.2)）：被电子占满的最高能带称为**价带**（简称 VB），其最高点称为价带顶（VBM）；其上的空能带称为**导带**（简称 CB），其最低点称为导带底（CBM）；VBM 与 CBM 之间的能量间隔称为带隙（**禁带**宽度）$E_{\mathrm{g}}$。

- 金属导体有部分填充的能带（或价带与导带交叠），$E_{\mathrm{F}}$ 处 DOS 不为零；
- **半导体**与**绝缘体**都有满的价带和空的导带，区别在于带隙的大小：半导体的带隙约 $10^0\,\mathrm{eV}$ 量级，绝缘体约 $10^1\,\mathrm{eV}$ 量级。

金属的电导率随温度升高而下降（晶格振动对电子的散射增强）；半导体的电导率随温度升高而升高，因为热激发到导带的电子与价带中留下的空穴随温度按 $\exp(-E_{\mathrm{g}}/2k_{\mathrm{B}}T)$ 增加。

## 19.3. 从能带到周期性体系的性质

能带结构与 DOS 可以像分子轨道能级图一样定性地画出，并用来理解周期性体系的结构与性质。

### 19.3.1. 四氰合铂酸盐链

$\ce{K2[Pt(CN)4]}$ 晶体中，平面正方形的 $\ce{[Pt(CN)4]^2-}$ 单元沿垂直于分子平面的方向（取为 $z$ 轴）堆积成一维链，$\ce{Pt}$–$\ce{Pt}$ 间距记为 $a$。在其水合物中 $a \approx 3.48\,\text{Å}$，远大于铂金属中的 $2.77\,\text{Å}$。部分氧化后，例如在 $\ce{K2[Pt(CN)4]Br_{0.3}*3H2O}$（KCP）中，阴离子变为 $\ce{[Pt(CN)4]^{(2-\delta)-}}$（$\delta = 0.3$），晶体呈金属光泽，沿链方向导电，$a$ 显著缩短到约 $2.88\,\text{Å}$。这可以用能带理解。

从 $\ce{[Pt(CN)4]^2-}$（$D_{4\mathrm{h}}$）的分子轨道出发，只需关注主要由 $\ce{Pt}$ 的 d 轨道（以及 $\mathrm{p}_z$）组成的轨道，因为它们包含 HOMO 与 LUMO。$\ce{Pt^2+}$ 是 $\mathrm{d}^8$，与配体 σ 作用最强的 $\mathrm{d}_{x^2-y^2}$（$b_{1g}$）被推得很高、空着，$\mathrm{d}_{xy}$（$b_{2g}$）、$\mathrm{d}_{xz}, \mathrm{d}_{yz}$（$e_g$）、$\mathrm{d}_{z^2}$（$a_{1g}$）全部占据，$\mathrm{d}_{z^2}$ 是 HOMO；$\mathrm{p}_z$（$a_{2u}$，与 CN 的 π* 混合）是 LUMO。沿链堆积时，各轨道组成的能带可以定性地判断：

| 轨道 | 沿链的重叠类型 | 能带宽度 | $k = 0 \to \pi/a$ 的走向 |
|---|---|---|---|
| $\mathrm{d}_{z^2}$（$a_{1g}$） | σ | 宽 | 升高 |
| $\mathrm{d}_{xz}, \mathrm{d}_{yz}$（$e_g$） | π | 中等 | 升高 |
| $\mathrm{d}_{xy}$、$\mathrm{d}_{x^2-y^2}$ | δ | 很窄 | 升高 |
| $\mathrm{p}_z$（$a_{2u}$） | σ（$\mathrm{p}_\sigma$ 型） | 宽 | 降低 |

即：分子轨道的能级决定能带的位置，轨道的对称性决定色散的走向，重叠的大小（σ > π > δ）决定能带的相对宽度。

![[Pt(CN)₄]²⁻ 链的定性能带结构（a）与 DOS（b）。d⁸ 的 Pt(II) 填满 z² 能带，Fermi 能级位于它的顶部，即全反键的一端；部分氧化从这里拿走电子](./plots/pt-chain-bands.py)

于是：

- 未氧化的 $\ce{[Pt(CN)4]^2-}$ 链中，$\mathrm{d}_{z^2}$ 能带全满，$E_{\mathrm{F}}$ 在它的顶部。满的能带中成键与反键部分都被占据，链方向没有净的成键作用，所以 $a$ 很大，晶体是绝缘体。
- 部分氧化时，电子从 $\mathrm{d}_{z^2}$ 能带的顶部被拿走，这部分是 $\ce{Pt}$–$\ce{Pt}$ 反键的，于是链方向产生净成键，$a$ 缩短；能带不再全满，体系成为一维导体。
- 若部分还原，电子进入 $\mathrm{p}_z$ 能带的底部，这部分在 $k = \pi/a$ 处，是 $\ce{Pt}$–$\ce{Pt}$ 成键的，$a$ 同样会缩短。

KCP 在低温下电导率下降，正是下面 19.4 所讲的 Peierls 畸变的一个实例。

### 19.3.2. 单质固体的内聚能

一个更普遍的例子是单质固体的内聚能（cohesive energy），即把固体拆成相互远离的中性原子所需的能量（原子化能），它反映固体中化学键的强弱。可以通过固体中电子的总能量来理解它。设 $\rho(E)$ 为每个晶胞的轨道态密度，每个轨道容纳自旋相反的两个电子，总能量为

$$
E_{\mathrm{T}} = \int_{-\infty}^{E_{\mathrm{F}}} 2\rho(E)\,E\,\mathrm{d}E.
$$
这与分子中把占据轨道的能量相加类似，重复计算了电子之间的排斥，这里不进一步考虑。

为了普遍地比较各种单质，只考虑价轨道形成的 DOS，并把它近似为宽为 $W$ 的矩形，且假设 $W$ 不随元素和电子数变化，这称为刚带近似（rigid band approximation）。设每个晶胞有 $M$ 个价轨道，则 $\rho(E) = M/W$；取 DOS 的中心（也是重心）为能量零点，带底与带顶分别在 $-W/2$ 与 $W/2$。$N$ 个电子两两配对填充，

$$
E_{\mathrm{F}} = -\frac W2 + \frac{N}{2\rho} = -\frac W2 + \frac{NW}{2M},
$$

$$
E_{\mathrm{T}} = \int_{-W/2}^{E_{\mathrm{F}}} \frac{2M}{W}\,E\,\mathrm{d}E = \frac{M}{W}\left(E_{\mathrm{F}}^2 - \frac{W^2}{4}\right) = -\frac{W}{4M}N(2M - N).
\tag{19.3}
$$
由 $N \le 2M$，$E_{\mathrm{T}} \le 0$。$E_{\mathrm{T}}$ 是 $N$ 的二次函数，由 $\frac{\mathrm{d}E_{\mathrm{T}}}{\mathrm{d}N} = -\frac{W}{4M}(2M - 2N) = 0$ 得 $N = M$：价轨道的 DOS 半满时 $E_{\mathrm{T}}$ 最低，$E_{\mathrm{T}} = -WM/4$，固体最稳定，内聚能最大。半满以下填入的是 DOS 下半部分的成键态，半满以上填入的是上半部分的反键态。

这个极其简化的模型很好地解释了实验规律：

- 主族元素的价轨道是 s 与 p，$M = 4$，内聚能应在 $N = 4$ 即第 14 族达到最大：第二周期的 $\ce{C}$（金刚石，$7.37\,\mathrm{eV}$）、第三周期的 $\ce{Si}$（$4.63\,\mathrm{eV}$）都是各自周期的最大值。
- 过渡金属的成键以 d 轨道为主，$M = 5$，内聚能应在 d 能带半满附近即第 5、6 族达到最大：4d 的 $\ce{Nb}$、$\ce{Mo}$ 与 5d 的 $\ce{Ta}$、$\ce{W}$ 内聚能最大（$\ce{W}$ 为 $8.90\,\mathrm{eV}$，熔点也最高），两侧对称地下降，到第 12 族的 $\ce{Zn}$、$\ce{Cd}$、$\ce{Hg}$ 降到很低。
- 3d 系列在 $\ce{Mn}$ 处明显偏低（$\ce{Fe}$、$\ce{Co}$、$\ce{Ni}$ 也略低）。内聚能以自由原子为参照，而自由的 $\ce{Mn}$ 原子是 $3\mathrm{d}^5 4\mathrm{s}^2$，半满 d 壳层有很大的交换稳定化能（[6.2.5](/6.2.5)），这部分能量在形成金属时大量失去；3d 轨道较为紧缩、能带较窄，金属中还保留着磁性，刚带近似对它们最不适用。

![(a) 矩形 DOS 模型给出的总能量随电子数的抛物线（式 19.3）；(b) 主族元素与 (c) 过渡金属的内聚能实验值，数据取自 Kittel, Introduction to Solid State Physics, 8th ed., Table 3.1](./plots/cohesive-energy.py)

这一结论也反映了价轨道 DOS 上半部分的反键性质：半满之后继续填入电子会削弱固体中的化学键，$E_{\mathrm{T}}$ 升高，键长变长。同一周期的原子半径从左到右减小，但过渡金属单质中的金属半径（键长的一半）先减小，在第 8 族附近达到最小，随后又增大，因为反键态开始被填充。同样可以理解一个实验规律：前过渡金属与后过渡金属形成的合金（如 $\ce{ZrPt3}$）通常特别稳定，因为平均下来价轨道 DOS 更接近半满。

## 19.4. 超晶胞的能带与 Peierls 畸变

### 19.4.1. 超晶胞与能带折叠

**定义 19.4.1（超晶胞）** 把若干个原始晶胞（原胞）合在一起当作一个晶胞来描述周期性体系，这样的晶胞称为**超晶胞**。

周期性体系本身没有任何变化，但能带结构的样子会改变。以一维氢链（或等键长聚乙炔的 π 体系）为例：原胞中只有一个 s（或 $\mathrm{p}_\pi$）轨道，给出一条能带；取两个原胞为超晶胞，晶格参数 $a' = 2a$，晶胞中有两个轨道，应当给出两条能带。

超晶胞中的两个原子轨道（编号为奇数与偶数的原子）构成两个 Bloch 函数

$$
\psi_1(k') = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}k'pa'}\phi_{2p+1},\qquad
\psi_2(k') = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}k'pa'}\phi_{2p+2},\qquad -\frac{\pi}{a'} < k' \le \frac{\pi}{a'}.
$$
奇数原子 $2p+1$ 与同一超晶胞中的偶数原子 $2p+2$ 以及前一个超晶胞中的偶数原子 $2p$ 相邻，久期行列式为

$$
\begin{vmatrix}
\alpha - E & \beta\left(1 + \mathrm{e}^{-\mathrm{i}k'a'}\right) \\
\beta\left(1 + \mathrm{e}^{\mathrm{i}k'a'}\right) & \alpha - E
\end{vmatrix} = 0,
$$
解得两条能带

$$
E(k') = \alpha \pm 2\beta\cos\frac{k'a'}{2},\qquad \lvert k'\rvert \le \frac{\pi}{a'} = \frac{\pi}{2a}.
$$
两条能带在 Brillouin 区边界 $k' = \pi/a'$ 处相接（都等于 $\alpha$）。与原胞的能带 $E(k) = \alpha + 2\beta\cos ka$（$\lvert k\rvert \le \pi/a$）相比，超晶胞的 Brillouin 区缩小了一半，能带的总宽度却完全一样。两者其实完全等价：超晶胞的能带结构就是原胞能带结构的折叠（下图 (a)）。$k' = k$ 处的两个值 $\alpha \pm 2\beta\cos ka$ 中，$\alpha + 2\beta\cos ka$ 是原胞能带在 $k$ 处的值，$\alpha - 2\beta\cos ka = \alpha + 2\beta\cos(ka - \pi)$ 是它在 $k - \pi/a$ 处的值：原胞 Brillouin 区的外半部分平移超晶胞的倒易点阵向量 $2\pi/a' = \pi/a$ 后叠到了内半部分上。

能带轨道之间的对应也可以看清楚。用超晶胞中的"分子轨道" $\psi_{\mathrm{b}} = (\phi_1 + \phi_2)/\sqrt2$（成键）与 $\psi_{\mathrm{a}} = (\phi_1 - \phi_2)/\sqrt2$（反键）分别构成 Bloch 函数作为基，久期行列式变为

$$
\begin{vmatrix}
\alpha + \beta + \beta\cos k'a' - E & -\mathrm{i}\beta\sin k'a' \\
\mathrm{i}\beta\sin k'a' & \alpha - \beta - \beta\cos k'a' - E
\end{vmatrix} = 0,
$$
本征值不变。在 $k' = 0$ 与 $\pi/a'$ 处非对角元为零，两组 Bloch 函数不混合，带边的能带轨道可以直接写出：$k' = 0$ 处 $\psi_{\mathrm{b}}$ 同相重复是全成键（$\alpha + 2\beta$，即原胞的 $k = 0$），$\psi_{\mathrm{a}}$ 同相重复是相邻原子全部反相的全反键（$\alpha - 2\beta$，即原胞的 $k = \pi/a$）；$k' = \pi/a'$ 处两者都给出 $\alpha$（原胞的 $k = \pm\pi/2a$）。可见折叠只是把原胞能带轨道按相位的变化方式重新分组。更大的超晶胞（3 个、4 个原胞）则对应更多重的折叠。

### 19.4.2. 两种原子交替的链

超晶胞本身不改变什么，但它使我们能讨论使周期加倍的结构变化。先看假想的由聚乙炔衍生的 $\ce{(BHNH)_n}$ 链：B 与 N 交替，等距排列。记 $\bar\alpha = (\alpha_{\mathrm{N}} + \alpha_{\mathrm{B}})/2$，$\delta\alpha = (\alpha_{\mathrm{N}} - \alpha_{\mathrm{B}})/2$，同样可以解得两条能带

$$
E(k') = \bar\alpha \pm \sqrt{\delta\alpha^2 + 4\beta^2\cos^2\frac{k'a'}{2}}.
$$
在 $k' = \pi/a'$ 处两条能带不再相接，出现宽为 $2\lvert\delta\alpha\rvert$ 的带隙，它来自两种原子轨道的能量之差。那么全由碳组成的聚乙炔能不能产生带隙？

### 19.4.3. Peierls 畸变

设等距链（一维氢链或聚乙炔的 π 体系）发生如下畸变：超晶胞的参数 $a'$ 不变，晶胞中的两个原子相向靠近（二聚化），形成短、长交替的键。短键的共振积分 $\beta_1$ 与长键的 $\beta_2$ 满足 $\lvert\beta_1\rvert > \lvert\beta\rvert > \lvert\beta_2\rvert$，即 $\beta_1 < \beta < \beta_2 < 0$。仍以 $\phi_1$、$\phi_2$ 构成的 Bloch 函数为基：

$$
\begin{vmatrix}
\alpha - E & \beta_1 + \beta_2\mathrm{e}^{-\mathrm{i}k'a'} \\
\beta_1 + \beta_2\mathrm{e}^{\mathrm{i}k'a'} & \alpha - E
\end{vmatrix} = 0,
\qquad
E(k') = \alpha \pm \sqrt{\beta_1^2 + \beta_2^2 + 2\beta_1\beta_2\cos k'a'}.
$$
两条能带之差 $\Delta E = 2\sqrt{\beta_1^2 + \beta_2^2 + 2\beta_1\beta_2\cos k'a'} \ge 2\sqrt{(\beta_1 - \beta_2)^2} = 2\lvert\beta_1 - \beta_2\rvert > 0$，最小值在 $k' = \pi/a'$。畸变后的链一定有带隙。

![(a) 二倍超晶胞的能带是原胞能带的折叠；(b) 二聚化（β₁,₂ = β(1 ± δ)）在 Brillouin 区边界打开宽 2|β₁ − β₂| 的带隙；(c) 半满时每个原子的电子能量随 δ 的降低（蓝）与加上弹性能 Kδ² 后的总能量（红），后者在 δ ≠ 0 处有极小值](./plots/peierls.py)

带隙的出现意味着这种畸变会自发进行：半满时只有下面一条能带被占据，带隙打开使它的上端（$k' = \pi/a'$ 附近）降低，而升高的上一条能带是空的。用一个极其简化的估计：把占据能带的平均能量近似为最低与最高占据能级的平均。每个超晶胞两个电子，畸变前

$$
E_{\mathrm{T}} = 2 \times \frac{(\alpha + 2\beta) + \alpha}{2} = 2(\alpha + \beta),
$$
畸变后

$$
E_{\mathrm{T}}' = 2 \times \frac{(\alpha + \beta_1 + \beta_2) + (\alpha + \beta_1 - \beta_2)}{2} = 2(\alpha + \beta_1) < E_{\mathrm{T}}.
$$
所以二聚化降低体系的总能量，具有能量驱动力。准确的计算（上图 (c)）表明，取 $\beta_{1,2} = \beta(1 \pm \delta)$，电子能量的降低在 $\delta$ 小时正比于 $\delta^2\ln(1/\delta)$，比弹性能（正比于 $\delta^2$）随 $\delta$ 增大得更快，因此对任何刚度的链，均匀结构都不稳定。

**定义 19.4.2（Peierls 畸变）** 一维金属（部分填充的能带）中原子自发地发生使周期加倍（一般地，使周期与 $\pi/k_{\mathrm{F}}$ 相称）的位移，在 Fermi 能级处打开带隙、降低电子总能量，这种畸变称为 **Peierls 畸变**。

Peierls 畸变与 **Jahn–Teller 效应**（[6.2.13](/6.2.13)）本质相同：具有简并的、部分占据的轨道（这里是 $E_{\mathrm{F}}$ 处 $\pm k_{\mathrm{F}}$ 的能带轨道，经折叠后在同一个 $k'$ 处简并）的体系，通过自发畸变降低对称性，从而降低总能量。

因此聚乙炔的结构是单双键交替的。但其中单双键长之差（约 $0.06$–$0.08\,\text{Å}$）远小于标准单键与双键之差（约 $0.2\,\text{Å}$），这是弹性力抵抗的结果。把键近似为劲度系数为 $k$ 的弹簧，键长交替 $\pm\Delta a$ 时弹性能

$$
E = \frac12 k(a - \Delta a)^2 + \frac12 k(a + \Delta a)^2 = ka^2 + k(\Delta a)^2,
$$
（这里 $a$ 是弹簧的平衡长度），$\Delta a = 0$ 时最低。弹性力使键长倾向于均匀，但不能完全消除 Peierls 畸变。在石墨（烯）中，弹性力压过了电子的驱动力，结构没有畸变。另外，聚乙炔可以通过掺杂（氧化或还原，即移走或加入电子）改变能带的占据，削弱 Peierls 畸变的影响，电导率提高十几个数量级而成为导体：白川英树、Heeger 与 MacDiarmid 因发现导电聚合物获得 2000 年诺贝尔化学奖。

## 19.5. 倒易空间、Brillouin 区与 Fermi 面

### 19.5.1. 三维的 Bloch 定理与倒易点阵

三维周期性体系的势能满足 $V(\boldsymbol{r} + \boldsymbol{R}) = V(\boldsymbol{r})$，$\boldsymbol{R} = n_1\boldsymbol{a}_1 + n_2\boldsymbol{a}_2 + n_3\boldsymbol{a}_3$ 为任意晶格向量。Bloch 定理的一般形式是：单电子本征态（能带轨道）可以取成

$$
\psi_{\boldsymbol{k}}(\boldsymbol{r} + \boldsymbol{R}) = \mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{R}}\psi_{\boldsymbol{k}}(\boldsymbol{r}),
\qquad\text{或等价地}\qquad
\psi_{\boldsymbol{k}}(\boldsymbol{r}) = \mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{r}}u_{\boldsymbol{k}}(\boldsymbol{r}),\quad u_{\boldsymbol{k}}(\boldsymbol{r} + \boldsymbol{R}) = u_{\boldsymbol{k}}(\boldsymbol{r}).
$$
以一维氢链为例：$u(\boldsymbol{r}) = \sum_p\phi_{1\mathrm{s},p}$ 是与晶格同周期的函数，相位因子 $\mathrm{e}^{\mathrm{i}kx}$ 从 $k = 0$ 到 $\pi/a$ 逐渐给波函数添加节点。Bloch 定理的实质就是构建平移群每个不可约表示 $\boldsymbol{k}$ 的 SALC。

在三维中，相因子 $\mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{R}}$ 在 $\boldsymbol{k}$ 加上某些向量时不变，这些向量组成另一个点阵。

**定义 19.5.1（倒易点阵）** 由晶格向量 $\boldsymbol{a}_1$、$\boldsymbol{a}_2$、$\boldsymbol{a}_3$ 定义满足 $\boldsymbol{b}_i\cdot\boldsymbol{a}_j = 2\pi\delta_{ij}$ 的三个向量

$$
\boldsymbol{b}_1 = \frac{2\pi}{V}\,\boldsymbol{a}_2\times\boldsymbol{a}_3,\qquad
\boldsymbol{b}_2 = \frac{2\pi}{V}\,\boldsymbol{a}_3\times\boldsymbol{a}_1,\qquad
\boldsymbol{b}_3 = \frac{2\pi}{V}\,\boldsymbol{a}_1\times\boldsymbol{a}_2,
$$
其中 $V = \boldsymbol{a}_1\cdot(\boldsymbol{a}_2\times\boldsymbol{a}_3)$ 是晶胞体积。以 $\boldsymbol{b}_1, \boldsymbol{b}_2, \boldsymbol{b}_3$ 为晶格向量的点阵 $\boldsymbol{G} = m_1\boldsymbol{b}_1 + m_2\boldsymbol{b}_2 + m_3\boldsymbol{b}_3$（$m_i \in \mathbb{Z}$）称为**倒易点阵**。

对任意 $\boldsymbol{G}$ 与 $\boldsymbol{R}$，$\boldsymbol{G}\cdot\boldsymbol{R} = 2\pi\times$整数，$\mathrm{e}^{\mathrm{i}\boldsymbol{G}\cdot\boldsymbol{R}} = 1$，所以 $\boldsymbol{k}$ 与 $\boldsymbol{k} + \boldsymbol{G}$ 属于平移群的同一个不可约表示，描述同一组状态。把 $\boldsymbol{k}$ 写成 $\boldsymbol{k} = \kappa_1\boldsymbol{b}_1 + \kappa_2\boldsymbol{b}_2 + \kappa_3\boldsymbol{b}_3$，则 $\boldsymbol{k}\cdot\boldsymbol{a}_i = 2\pi\kappa_i$：$\boldsymbol{k}$ 在 $\boldsymbol{b}_i$ 上的分量 $\kappa_i$ 就是沿 $\boldsymbol{a}_i$ 方向平移的不可约表示的标记，相位 $\mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{r}}$ 用来构建沿 $\boldsymbol{a}_i$ 方向平移对称性的 SALC。一维时 $b = 2\pi/a$，回到 §19.1.2。X 射线晶体学通常采用不带 $2\pi$ 的定义（$\boldsymbol{a}^*\cdot\boldsymbol{a} = 1$，[7.6.10](/7.6.10#def-10.2.1)），两者只差一个因子；倒易点阵向量 $h\boldsymbol{b}_1 + k\boldsymbol{b}_2 + l\boldsymbol{b}_3$ 垂直于晶面 $(hkl)$（[6.2.18](/6.2.18#sec-18.4.1)）。

### 19.5.2. Brillouin 区

$\boldsymbol{k}$ 只需取遍倒易点阵的一个原胞。原胞有许多取法，最能体现倒易空间对称性的是下面这种。

**定义 19.5.2（Wigner–Seitz 原胞）** 在一个点阵中，从某个点阵点出发，作它与其他各点阵点连线的垂直平分面，这些平面所围成的包含该点的最小区域称为 **Wigner–Seitz 原胞**。它含一个点阵点，具有点阵的全部点对称性。

第一 **Brillouin 区**就是倒易点阵的 Wigner–Seitz 原胞。几个例子：

- 面心立方点阵的倒易点阵是体心立方点阵，反之亦然。fcc 晶体（如铜、金刚石、闪锌矿）的第一 Brillouin 区是截角八面体。
- 简单正交晶格（$a, b, c$ 互相垂直）的倒易点阵也是简单正交的，$\lvert\boldsymbol{b}_i\rvert = 2\pi/a_i$，第一 Brillouin 区是长方体 $\lvert\kappa_i\rvert \le \frac12$。

能带图关心 Brillouin 区中的高对称点，用 $\boldsymbol{k}$ 在 $\boldsymbol{b}_i$ 上的分数坐标 $(\kappa_1, \kappa_2, \kappa_3)$ 标识，$\pm\frac12$ 对应各方向的 Brillouin 区边界。简单正交晶格的对称点有 $\Gamma(0,0,0)$，$\mathrm{X}(\frac12,0,0)$，$\mathrm{Y}(0,\frac12,0)$，$\mathrm{Z}(0,0,\frac12)$，$\mathrm{S}(\frac12,\frac12,0)$，$\mathrm{U}(\frac12,0,\frac12)$，$\mathrm{T}(0,\frac12,\frac12)$，$\mathrm{R}(\frac12,\frac12,\frac12)$。fcc 晶体的对称点有 $\Gamma$、$\mathrm{X}(\frac12,0,\frac12)$、$\mathrm{L}(\frac12,\frac12,\frac12)$、$\mathrm{W}$、$\mathrm{K}$ 等（坐标取在原胞的倒易向量上）。复杂晶格的 Brillouin 区、对称点与对称路径可在 Bilbao 晶体学服务器上输入空间群查询（[6.2.18](/6.2.18#sec-18.2.6)）。三维的能带结构无法完整画出，能带结构图通常沿连接高对称点的路径绘制。

### 19.5.3. Fermi 面

**定义 19.5.3（Fermi 面）** 倒易空间中能量等于 Fermi 能量的等能面 $E_n(\boldsymbol{k}) = E_{\mathrm{F}}$，即分隔占据态与未占据态的曲面，称为 **Fermi 面**。

看一个简单的例子：H 原子组成的二维正方晶格，晶格参数 $a$。Brillouin 区是正方形，对称点为 $\Gamma(0,0)$、$\mathrm{X}(\frac12,0)$、$\mathrm{M}(\frac12,\frac12)$。每个 H 原子有 4 个近邻，易得

$$
E(\boldsymbol{k}) = \alpha + 2\beta\cos(\boldsymbol{k}\cdot\boldsymbol{a}_1) + 2\beta\cos(\boldsymbol{k}\cdot\boldsymbol{a}_2) = \alpha + 2\beta(\cos k_xa + \cos k_ya).
$$
能带宽度为 $8\lvert\beta\rvert$，是一维链的两倍，与配位数直接相关（§19.1.4）。由 $E(\boldsymbol{k})$ 可以画出整个 Brillouin 区中的等能线图，但对三维体系这样的图过于复杂，所以能带结构沿 $\Gamma$–X–M–$\Gamma$ 绘制。每个晶胞一个电子，能带半满，$E_{\mathrm{F}} = \alpha$，Fermi 面（二维中是 Fermi 线）由 $\cos k_xa + \cos k_ya = 0$ 即 $\lvert k_x\rvert + \lvert k_y\rvert = \pi/a$ 给出，是连接四个 X 点的正方形。这条 Fermi 线的对边可以由同一个向量 $(\pi/a, \pi/a)$ 互相平移重合（称为完全嵌套），这使二维正方晶格同样对类似 Peierls 的周期加倍畸变不稳定。

![二维正方晶格的 1s 能带。(a) 整个 Brillouin 区中的 E(k) 等能线，紫线为半满时的 Fermi 面，绿线为对称路径；(b) 沿 Γ–X–M–Γ 的能带；(c) DOS，宽 8|β|，在能带中心（X 点处的鞍点）有对数发散](./plots/square-lattice.py)

实际体系的 Fermi 面要复杂得多，例如铜的 Fermi 面接近球形，但在 Brillouin 区的六边形面（L 点）处伸出"颈"与相邻区的 Fermi 面相连。Fermi 面附近的电子决定金属的电导、热导、磁性与超导等许多性质。

## 19.6. 典型晶体的电子结构

### 19.6.1. 石墨烯与 h-BN

**石墨烯**（[6.1.14](/6.1.14)）是典型的二维晶体。取夹角 $120^\circ$ 的晶格向量 $\boldsymbol{a}_1$、$\boldsymbol{a}_2$，每个晶胞有两个碳原子（两套子晶格），Brillouin 区是六边形，对称点 $\Gamma(0,0)$、$\mathrm{K}(\frac13,\frac13)$、$\mathrm{M}(\frac12,0)$。只考虑 π 体系，每个碳贡献一个 $\mathrm{p}_\pi$ 轨道，以两个碳的 $\mathrm{p}_\pi$ 构成的 Bloch 函数 $\psi_1(\boldsymbol{k})$、$\psi_2(\boldsymbol{k})$ 为基。每个碳原子的 3 个近邻都在另一套子晶格上，分别位于同一晶胞和两个相邻晶胞中，久期行列式为

$$
\begin{vmatrix}
\alpha - E & \beta f(\boldsymbol{k}) \\
\beta f^*(\boldsymbol{k}) & \alpha - E
\end{vmatrix} = 0,\qquad
f(\boldsymbol{k}) = 1 + \mathrm{e}^{-\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{a}_1} + \mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{a}_2},
$$
解得两条能带

$$
E(\boldsymbol{k}) = \alpha \pm \beta\sqrt{A(\boldsymbol{k})},\qquad
A(\boldsymbol{k}) = \lvert f\rvert^2 = 3 + 2\cos(\boldsymbol{k}\cdot\boldsymbol{a}_1) + 2\cos(\boldsymbol{k}\cdot\boldsymbol{a}_2) + 2\cos\bigl(\boldsymbol{k}\cdot(\boldsymbol{a}_1 + \boldsymbol{a}_2)\bigr).
$$
（若以"分子轨道" $(\phi_1 \pm \phi_2)/\sqrt2$ 构成的 Bloch 函数为基，久期行列式的形式不同，本征值相同。）在各对称点上：

- $\Gamma$：$\boldsymbol{k}\cdot\boldsymbol{a}_i = 0$，$A = 9$，$E = \alpha \pm 3\beta$，即全成键与全反键；
- $\mathrm{M}$：$\boldsymbol{k}\cdot\boldsymbol{a}_1 = \pi$，$\boldsymbol{k}\cdot\boldsymbol{a}_2 = 0$，$A = 1$，$E = \alpha \pm \beta$；
- $\mathrm{K}$：$\boldsymbol{k}\cdot\boldsymbol{a}_1 = \boldsymbol{k}\cdot\boldsymbol{a}_2 = \frac{2\pi}{3}$，$A = 0$，$E = \alpha$。

两条能带在 K 点简并。每个碳一个 π 电子，下面一条能带恰好填满，$E_{\mathrm{F}} = \alpha$ 正好落在简并点上：

- K 点的简并使石墨烯（以及石墨）成为价带与导带恰好相接、Fermi 能级处 DOS 为零的半金属（semimetal）。
- K 点处 $f = 0$，两个子晶格之间没有相互作用，简并的两个能带轨道分别只由一套子晶格的 $\mathrm{p}_\pi$ 轨道组成，是非键的能带轨道。
- 导带由"π* 分子轨道"组成，所以 n 型掺杂（如插入钾形成 $\ce{KC8}$）会使 $\ce{C}$–$\ce{C}$ 键变长。
- K 点附近 $E - \alpha$ 与 $\lvert\boldsymbol{k} - \boldsymbol{K}\rvert$ 成正比，能带形如上下对顶的两个圆锥，称为 Dirac 锥（Dirac cone）。其中的电子像无质量的相对论性粒子，速度约 $10^6\,\mathrm{m\,s^{-1}}$，与 Geim 和 Novoselov 获得 2010 年诺贝尔物理学奖的许多奇特性质有关。

![石墨烯与 h-BN 的 π 能带（Hückel 近似）。(a) 六边形的 Brillouin 区与对称路径；(b) 沿 Γ–M–K–Γ 的能带：石墨烯（实线）在 K 点简并，h-BN（虚线，δα = 1.1|β|）在 K 点打开带隙 2|δα|；(c) 石墨烯在 K 点附近的 Dirac 锥](./plots/graphene-bands.py)

把石墨烯的两套碳换成 B 与 N，得到六方氮化硼（h-BN）。与 §19.4.2 的 BN 链一样，两个子晶格的 $\alpha$ 不同，久期行列式的对角元变为 $\bar\alpha \pm \delta\alpha$，能带变为 $E = \bar\alpha \pm \sqrt{\delta\alpha^2 + \beta^2 A(\boldsymbol{k})}$，K 点的简并被打开，带隙为 $2\lvert\delta\alpha\rvert$。h-BN 的带隙约 $6\,\mathrm{eV}$，是白色的绝缘体，常被称为"白石墨"。

### 19.6.2. 金刚石：间接带隙

再看一个三维晶体：金刚石的 $\mathrm{s}$、$\mathrm{p}$ 价轨道形成的能带。金刚石的晶胞有两种取法：惯用晶胞（conventional cell）是约定俗成的、最能体现晶体对称性的立方晶胞，含 8 个碳原子；原胞（即**素晶胞**）是最小的晶胞，含 2 个碳原子。第一 Brillouin 区是倒易点阵的 Wigner–Seitz 原胞，所以研究能带结构时通常取原胞。每个原胞有 8 个价轨道（两个碳各一个 s、三个 p）和 8 个价电子。

先看 $\Gamma(0,0,0)$：原胞中的原子轨道在三个晶格方向上都同相。以原点的碳原子为中心，它的局部对称性是 $T_{\mathrm{d}}$，周围 4 个碳原子的 s 轨道以同相组合，属于 $a_1$；中心碳原子的 p 轨道属于 $t_2$。对称性不同，两者在 $\Gamma$ 点不能相互作用（成键）。

假设 s 与 p 在所有 $\boldsymbol{k}$ 都不混合，久期行列式分块为以 s 轨道为基的 2 阶与以 p 轨道为基的 6 阶行列式，分别给出 s 能带与 p 能带。把两者合起来填 8 个电子，会发现电子正好填到 s 能带与 p 能带在 $\mathrm{X}(\frac12,0,\frac12)$ 点的简并处：金刚石将与石墨烯一样是半金属。这显然与事实不符，必须考虑 s 与 p 的混合。

在 $T_{\mathrm{d}}$ 对称性下，中心原子的 p 轨道怎样与周围 4 个原子的 s 轨道成键？回顾 $\ce{CH4}$ 的分子轨道（[6.2.12](/6.2.12)）：4 个 H 的 $1\mathrm{s}$ 组成 $t_2$ 的 SALC 需要两正两负的相位。金刚石中，原点碳的 4 个近邻分别位于同一个原胞以及 $-\boldsymbol{a}_1$、$-\boldsymbol{a}_2$、$-\boldsymbol{a}_3$ 方向的原胞中，它们的相因子是 $1$ 与 $\mathrm{e}^{-\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{a}_i}$。要实现 $\ce{CH4}$ 中那样的 s–p 组合，只需三个相邻原胞中任意两个的轨道相位相反：$\boldsymbol{k}\cdot\boldsymbol{a}_1 = \boldsymbol{k}\cdot\boldsymbol{a}_3 = \pi$、$\boldsymbol{k}\cdot\boldsymbol{a}_2 = 0$，这正是 X 点（另外两个与之等价的点同理）。

以全部 s 与 p 轨道为基求解，s 与 p 在 X 点混合，使成键的能带降低、反键的升高，打开了带隙；而 $\Gamma$ 点的能带没有变化。于是带隙的两端不在同一个 $\boldsymbol{k}$：VBM 在 $\Gamma$ 点，CBM 在 X 点附近（精确的计算给出 CBM 在 $\Gamma$–X 线上距 $\Gamma$ 约 $\frac34$ 处）。这种由不同 $\boldsymbol{k}$ 点上的 VBM 与 CBM 形成的带隙称为间接带隙（indirect band gap）。金刚石的间接带隙约 $5.5\,\mathrm{eV}$，硅约 $1.1\,\mathrm{eV}$。

### 19.6.3. 闪锌矿：直接带隙

由金刚石结构衍生的闪锌矿结构中，两套碳原子分别换成不同的元素，如 $\ce{ZnSe}$：

- 与从石墨烯到 h-BN 类似，即使不考虑 s 与 p 的混合，s 能带与 p 能带在 X 点也不简并，已经有带隙；
- 考虑 s 与 p 的混合后，X 点的反键态被进一步抬高，CBM 转到不受混合影响的 $\Gamma$ 点。导带底主要由 $\ce{Zn}$ 的 4s 组成，价带顶主要由 $\ce{Se}$ 的 4p 组成。

VBM 与 CBM 位于同一个 $\boldsymbol{k}$ 点的带隙称为直接带隙（direct band gap），如 $\ce{ZnSe}$（约 $2.7\,\mathrm{eV}$）、$\ce{GaAs}$（约 $1.4\,\mathrm{eV}$）。光子的动量很小，吸收或发射光子时电子的 $\boldsymbol{k}$ 几乎不变；直接带隙半导体中导带底的电子可以直接与价带顶的空穴复合发光，而间接带隙半导体还需要声子提供动量，发光效率很低。所以发光二极管与半导体激光器（[5.5.6](/5.5.6#sec-6.6.1)）用 $\ce{GaAs}$、$\ce{GaN}$ 等直接带隙材料，而不用硅。

## 小结

| 主题 | 要点 |
|---|---|
| 从分子轨道到能带 | 周期性边界条件把链变成无限大的环；$C_n$ 的投影算符给出 $E_j = \alpha + 2\beta\cos(2\pi j/n)$（式 19.1）；$k = 2\pi j/(na)$，$E(k) = \alpha + 2\beta\cos ka$（式 19.2），$-\pi/a < k \le \pi/a$ 为第一 Brillouin 区 |
| Bloch 函数 | 平移群的 SALC $\psi_k = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}kpa}\phi_p$（定义 19.1.1），满足 Bloch 定理；$k$ 标记平移群的不可约表示 |
| 能带的形状 | 宽度 $4\lvert\beta\rvert$（一般 $2z\lvert\beta\rvert$），随重叠与配位数增大；计入 $S$ 后反键端更高；s、$\mathrm{p}_\pi$、$\mathrm{d}_{z^2}$ 能带向上，$\mathrm{p}_\sigma$ 向下；上半部分反键成分多 |
| DOS 与求解 | $\rho(E) \propto \lvert\mathrm{d}E/\mathrm{d}k\rvert^{-1}$，一维 DOS 两端有尖峰；$E_{\mathrm{F}}$、$k_{\mathrm{F}}$；s–$\mathrm{p}_\sigma$ 在 $k \ne 0, \pi/a$ 处混合，s–$\mathrm{p}_\pi$ 不混合；实际计算在离散 $k$ 点上解 $\det(H(k) - ES(k)) = 0$ |
| 由能带到性质 | $\ce{[Pt(CN)4]^2-}$ 链：氧化移走 $\mathrm{d}_{z^2}$ 能带顶部的反键电子，$\ce{Pt}$–$\ce{Pt}$ 缩短；矩形 DOS 下 $E_{\mathrm{T}} = -\frac{W}{4M}N(2M - N)$（式 19.3），半满最稳定：主族第 14 族、过渡金属第 5–6 族内聚能最大 |
| 超晶胞与 Peierls 畸变 | 超晶胞（定义 19.4.1）的能带是原胞能带的折叠；两种原子交替打开带隙 $2\lvert\delta\alpha\rvert$；二聚化打开带隙 $2\lvert\beta_1 - \beta_2\rvert$ 并降低能量，即 Peierls 畸变（定义 19.4.2），与 Jahn–Teller 效应同源；弹性力限制其幅度 |
| 倒易空间 | $\boldsymbol{b}_i\cdot\boldsymbol{a}_j = 2\pi\delta_{ij}$（定义 19.5.1）；第一 Brillouin 区 = 倒易点阵的 Wigner–Seitz 原胞（定义 19.5.2）；能带沿高对称路径绘制；Fermi 面（定义 19.5.3），二维正方晶格半满时为正方形 |
| 典型晶体 | 石墨烯：$E = \alpha \pm \beta\sqrt{A(\boldsymbol{k})}$，K 点简并，半金属，Dirac 锥；h-BN：带隙 $2\lvert\delta\alpha\rvert$；金刚石：s–p 在 X 点混合打开间接带隙；闪锌矿：CBM 移到 $\Gamma$，直接带隙 |

## 思考题

1. 用式 (19.1) 写出环丁二烯（$n = 4$）的 Hückel 能级，并说明为什么无限长的等距氢链是金属。

   **答** $n = 4$ 时 $j = 0, \pm1, 2$，$E = \alpha + 2\beta$、$\alpha$（二重，$j = \pm1$）、$\alpha - 2\beta$。4 个 π 电子填满 $\alpha + 2\beta$ 后，剩下 2 个电子分占简并的非键轨道 $\alpha$，这是反芳香性的来源。等距氢链每个原子一个电子，1s 能带半满，$E_{\mathrm{F}} = \alpha$ 处 DOS 不为零，紧挨 $E_{\mathrm{F}}$ 之上有空态，电子可以在任意小的电场下被加速，所以是金属（尽管它会发生 Peierls 畸变成为 $\ce{H2}$ 分子链）。
2. 一维链中 s 与 $\mathrm{p}_\pi$ 会不会混合？$\mathrm{d}_{xz}$ 与 $\mathrm{p}_x$ 呢（链轴为 $z$）？

   **答** s 与 $\mathrm{p}_\pi$（如 $\mathrm{p}_x$）对包含链轴的 $yz$ 镜面一个对称、一个反对称，平移操作不改变这一性质，所以在任何 $k$ 处的 Bloch 函数都属于不同的对称类，不会混合。$\mathrm{d}_{xz}$ 与 $\mathrm{p}_x$ 对 $yz$ 镜面都是反对称的，对 $xz$ 镜面都是对称的，可以混合；但在 $k = 0$ 与 $\pi/a$ 处，两者对通过原子的反演宇称不同（$\mathrm{d}_{xz}$ 为偶、$\mathrm{p}_x$ 为奇），不混合，与 s–$\mathrm{p}_\sigma$ 的情形相同。
3. 若不是氧化而是部分还原 $\ce{[Pt(CN)4]^2-}$ 链，$\ce{Pt}$–$\ce{Pt}$ 距离怎样变化？为什么？

   **答** 多出的电子进入最低的空能带，即 $\mathrm{p}_z$ 能带的底部。$\mathrm{p}_z$ 能带是 $\mathrm{p}_\sigma$ 型，走向向下，底部在 $k = \pi/a$，此时相邻 $\mathrm{p}_z$ 反相，相对的两瓣同号，是 $\ce{Pt}$–$\ce{Pt}$ 成键的。所以 $\ce{Pt}$–$\ce{Pt}$ 距离也会缩短。
4. 用矩形 DOS 模型估计：价轨道 DOS 宽 $W = 10\,\mathrm{eV}$ 的过渡金属，d 电子数从 5 增加到 10 时，$E_{\mathrm{T}}$ 变化多少？这一模型忽略了什么？

   **答** $M = 5$，$E_{\mathrm{T}} = -\frac{W}{20}N(10 - N)$。$N = 5$ 时 $E_{\mathrm{T}} = -12.5\,\mathrm{eV}$，$N = 10$ 时 $E_{\mathrm{T}} = 0$，升高 $12.5\,\mathrm{eV}$：填满的 d 能带对成键没有净贡献，这与第 11、12 族金属（$\ce{Cu}$、$\ce{Zn}$ 等）内聚能小相符（它们的结合主要来自 s 电子）。模型忽略了 s、p 能带的贡献、能带宽度随元素的变化（5d 能带比 3d 宽，所以 5d 金属内聚能更大）、电子间排斥的重复计算、自由原子的交换能与磁性等。
5. 说明为什么超晶胞的能带结构与原胞的完全等价，而 Peierls 畸变却真正改变了能带结构。

   **答** 取超晶胞只是换了一种描述，原子位置没有变，哈密顿量的平移对称性仍是原来的 $a$；超晶胞的 Brillouin 区小一半，原胞能带中 $\lvert k\rvert > \pi/2a$ 的部分平移倒易点阵向量 $\pi/a$ 后折叠进来，在新的区边界 $k' = \pi/a'$ 处两条能带简并相接，没有带隙。Peierls 畸变改变了原子位置，哈密顿量的平移周期真正变成 $2a$，$\beta_1 \ne \beta_2$ 使区边界处原本的简并解除，打开带隙 $2\lvert\beta_1 - \beta_2\rvert$。
6. 证明面心立方点阵（立方晶胞边长 $a$）的倒易点阵是体心立方点阵。

   **答** fcc 的原胞向量取 $\boldsymbol{a}_1 = \frac a2(0,1,1)$、$\boldsymbol{a}_2 = \frac a2(1,0,1)$、$\boldsymbol{a}_3 = \frac a2(1,1,0)$，原胞体积 $V = a^3/4$。$\boldsymbol{a}_2\times\boldsymbol{a}_3 = \frac{a^2}{4}(-1,1,1)$，所以 $\boldsymbol{b}_1 = \frac{2\pi}{V}\cdot\frac{a^2}{4}(-1,1,1) = \frac{2\pi}{a}(-1,1,1)$；同理 $\boldsymbol{b}_2 = \frac{2\pi}{a}(1,-1,1)$，$\boldsymbol{b}_3 = \frac{2\pi}{a}(1,1,-1)$。这正是边长为 $\frac{4\pi}{a}$ 的立方晶胞所对应的体心立方点阵的原胞向量（从立方体中心指向四个顶点中的三个，$\frac{4\pi}{a}\cdot\frac12(\pm1,\pm1,\pm1)$）。
7. 为什么硅不适合做发光二极管，而 $\ce{GaAs}$ 适合？从能带的角度说明，从硅到 $\ce{GaAs}$ 发生了什么。

   **答** 硅与金刚石结构相同，s–p 混合只在 X 点附近打开带隙，VBM 在 $\Gamma$、CBM 在 X 附近，是间接带隙：导带底电子与价带顶空穴的 $\boldsymbol{k}$ 不同，辐射复合必须同时吸收或放出声子来补足动量，概率很低，能量大多以热的形式放出。$\ce{GaAs}$ 是闪锌矿结构，两种原子的轨道能量不同，即使不考虑 s–p 混合 X 点也已有带隙，混合又把 X 点的反键态抬高，CBM 转到 $\Gamma$ 点，成为直接带隙，电子与空穴可以直接复合发光。
