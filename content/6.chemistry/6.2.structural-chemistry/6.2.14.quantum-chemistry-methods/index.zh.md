---
title: 量子化学计算方法
description: Hartree–Fock 方法的矩阵形式（Fock 算符、Roothaan–Hall 方程、自洽场迭代）；Slater 型与 Gauss 型基组、收缩、分裂价层、极化与弥散函数、完备基组极限；电子相关能与后 Hartree–Fock 方法（组态相互作用、耦合簇、Møller–Plesset 微扰）；密度泛函理论（Hohenberg–Kohn 定理、Kohn–Sham 方程、交换–相关泛函与 Jacob 阶梯）。
---

前面各章用分子轨道、Hückel 方法与配位场理论定性或半定量地理解了原子与分子的电子结构。本章介绍现代计算化学中实际求解电子 Schrödinger 方程的方法。它们分为两大类。一类是波函数理论（wavefunction theory，WFT）方法，也称从头算方法：在 **Born–Oppenheimer 近似**下，从 Hartree–Fock 方法出发，逐步加入电子相关，原则上可以系统地逼近精确解。另一类是密度泛函理论（DFT）方法：以电子密度而不是波函数为基本变量，计算量小得多，是当今计算复杂体系电子结构最主要的工具。两类方法都要用基组把方程化为矩阵问题。[6.2.5](/6.2.5) 已经从原子出发介绍了自洽场与 Hartree–Fock 方法，本章写出它对分子的矩阵形式；[6.2.19](/6.2.19)–[6.2.21](/6.2.21) 中周期性体系与表面催化的计算几乎都用本章的 DFT 方法完成。

## 14.1. Hartree–Fock 方法

### 14.1.1. Hartree–Fock 方程

Hartree–Fock（HF）方法（[6.2.5](/6.2.5) 5.6.2 节）把 $N$ 电子波函数近似为由 $N$ 个正交归一的自旋轨道构成的一个 Slater 行列式（[6.2.5](/6.2.5) 定义 5.4.1），用**变分原理**求使能量最低的轨道。在轨道正交归一的约束下对能量变分（用 **Lagrange 乘子法**），再作一个不改变行列式的幺正变换使乘子矩阵对角化，得到正则 HF 方程。

**定义 14.1.1** 设 $\psi_1, \dots, \psi_N$ 是占据的自旋轨道（原子单位制）。单电子算符

$$
\hat{f}(1) = -\frac12\nabla_1^2 - \sum_A\frac{Z_A}{r_{1A}} + \sum_{j=1}^{N}\big[\hat{J}_j(1) - \hat{K}_j(1)\big]
$$
称为 **Fock 算符**，其中 Coulomb 算符与交换算符定义为

$$
\hat{J}_j(1)\,\psi(1) = \Big[\int\frac{\lvert\psi_j(2)\rvert^2}{r_{12}}\,\mathrm{d}\tau_2\Big]\psi(1), \qquad \hat{K}_j(1)\,\psi(1) = \Big[\int\frac{\psi_j^*(2)\,\psi(2)}{r_{12}}\,\mathrm{d}\tau_2\Big]\psi_j(1) .
$$
（积分 $\mathrm{d}\tau_2$ 包括对电子 2 自旋坐标的求和，所以交换项只在自旋相同的轨道之间不为零。）

正则 HF 方程是 Fock 算符的本征方程

$$
\hat{f}\,\psi_i = \varepsilon_i\,\psi_i , \tag{14.1}
$$
其解是 12.2.1 节所说的正则分子轨道，每个轨道属于分子点群的某个不可约表示，$\varepsilon_i$ 是轨道能。$\hat{J}_j$ 是电子 $j$ 的平均电荷分布产生的经典静电势；$\hat{K}_j$ 没有经典对应，它来自波函数的反对称性。$j = i$ 时 $\hat{J}_i\psi_i = \hat{K}_i\psi_i$，两项抵消，所以 HF 方法中一个电子不会与自己相互作用。

$\hat{f}$ 依赖于它自己的本征函数，式 (14.1) 是一组非线性的积分–微分方程。对原子，可以利用球对称数值求解径向方程；对一般分子，严格求解是不可能的，需要引入基组。

### 14.1.2. Roothaan–Hall 方程

把空间轨道用 $K$ 个已知的基函数展开，

$$
\psi_i = \sum_{\mu=1}^{K} C_{\mu i}\,\chi_\mu .
$$
所有轨道的系数组成 $K \times K$ 的系数矩阵 $C$。代入式 (14.1)，左乘 $\chi_\nu^*$ 并积分，得到

**定理 14.1.1（Roothaan–Hall 方程）** 闭壳层（$N$ 个电子成对占据 $N/2$ 个空间轨道）的 HF 方程在基组 $\{\chi_\mu\}$ 中化为广义矩阵本征值问题

$$
FC = SC\varepsilon , \tag{14.2}
$$
其中 $S_{\mu\nu} = \langle\chi_\mu\vert\chi_\nu\rangle$ 是重叠矩阵，$\varepsilon$ 是以轨道能 $\varepsilon_i$ 为对角元的对角矩阵，Fock 矩阵为

$$
F_{\mu\nu} = H^{\mathrm{core}}_{\mu\nu} + \sum_{\lambda\sigma}P_{\lambda\sigma}\Big[(\mu\nu\vert\lambda\sigma) - \tfrac12(\mu\lambda\vert\nu\sigma)\Big], \qquad P_{\lambda\sigma} = 2\sum_{a=1}^{N/2}C_{\lambda a}C_{\sigma a}^* ,
$$
$H^{\mathrm{core}}_{\mu\nu}$ 是动能与核吸引的矩阵元，$P$ 是密度矩阵，$(\mu\nu\vert\lambda\sigma) = \iint\chi_\mu^*(1)\chi_\nu(1)\,r_{12}^{-1}\,\chi_\lambda^*(2)\chi_\sigma(2)\,\mathrm{d}\boldsymbol{r}_1\mathrm{d}\boldsymbol{r}_2$ 是双电子积分。

:::

式 (14.2) 与 LCAO 的久期方程 $H\boldsymbol{c} = ES\boldsymbol{c}$（式 (12.1)）形式相同，只是哈密顿矩阵换成了 Fock 矩阵：解 HF 方程就是把 $F$ 对角化。区别在于 $F$ 通过密度矩阵依赖于待求的系数 $C$，所以必须迭代。双电子积分约有 $K^4/8$ 个，这决定了 HF 方法的计算量形式上按 $K^4$ 增长。

### 14.1.3. 自洽场迭代

**算法 14.1.1（Roothaan–Hall 方程的自洽场求解）**

1. 选定分子几何与基组，计算 $S$、$H^{\mathrm{core}}$ 与双电子积分；
2. 给出系数矩阵 $C$ 的初始猜测（例如把 $H^{\mathrm{core}}$ 对角化，或用 Hückel 型方法），计算密度矩阵 $P$；
3. 由 $P$ 构造 Fock 矩阵 $F$；
4. 解广义本征值问题 $FC = SC\varepsilon$，得到新的 $C$ 与 $\varepsilon$，按能量由低到高占据 $N/2$ 个轨道，得到新的 $P$；
5. 若新旧 $P$（或总能量）之差小于阈值，则收敛，计算总能量 $E_{\mathrm{HF}} = \frac12\sum_{\mu\nu}P_{\nu\mu}\big(H^{\mathrm{core}}_{\mu\nu} + F_{\mu\nu}\big) + V_{\mathrm{nn}}$（$V_{\mathrm{nn}}$ 为核间排斥）；否则回到第 3 步。

:::

```mermaid
flowchart LR
  A[几何与基组] --> B[积分 S、H、双电子积分]
  B --> C[初始猜测 C → P]
  C --> D[构造 Fock 矩阵 F]
  D --> E[解 FC = SCε]
  E --> F{P 收敛？}
  F -- 否 --> D
  F -- 是 --> G[E、轨道、性质]
```

实际程序还用外推与加速收敛的技巧（如把前几步的 Fock 矩阵线性组合的 DIIS 方法）。收敛后得到的轨道能，按 Koopmans 定理（[6.2.5](/6.2.5) 定理 5.6.1）近似给出电离能（12.1.3 节）。开壳层体系可以对 $\alpha$、$\beta$ 自旋分别使用不同的空间轨道（非限制性 HF，UHF），代价是波函数不再是 $\hat{S}^2$ 的本征函数。

## 14.2. 基组

### 14.2.1. Slater 型轨道与 Gauss 型轨道

**定义 14.2.1（基组）** 用来展开分子轨道（或其他单电子函数）的一组已知函数 $\{\chi_\mu\}$ 称为**基组**。

LCAO 用原子轨道作基组（[6.2.8](/6.2.8)、[6.2.12](/6.2.12)）。原子轨道的具体函数形式有两种主要选择。

**定义 14.2.2** 以原子核为中心、形如

$$
\chi^{\mathrm{STO}}_{n,l,m}(r, \theta, \phi) = N\,r^{n-1}\mathrm{e}^{-\zeta r}\,Y_{lm}(\theta, \phi)
$$
的函数称为 **Slater 型轨道**（STO，Slater 1930）；形如

$$
\chi^{\mathrm{GTO}}(x, y, z) = N\,x^{a}y^{b}z^{c}\,\mathrm{e}^{-\alpha r^2}
$$
（$a + b + c = l$，坐标以核为原点）的函数称为 **Gauss 型轨道**（GTO，Boys 1950）。$\zeta$、$\alpha$ 是轨道指数，$N$ 是归一化常数（$r$ 以 $a_0$ 为单位）。

STO 的形式来自类氢原子轨道（[6.2.4](/6.2.4)），有两个正确的物理特征：在核处有尖点（电子密度的斜率由核电荷决定），在远处按 $\mathrm{e}^{-\zeta r}$ 衰减。轨道指数 $\zeta$ 一般预先由原子计算优化好（与 Slater 规则的有效核电荷相近）。STO 的缺点是多中心的 Coulomb 与交换积分没有简单的解析式，计算极慢。GTO 在核处斜率为零、远处衰减过快，单个 GTO 不是好的原子轨道；但它满足 Gauss 乘积定理：分别以 $\boldsymbol{A}$、$\boldsymbol{B}$ 为中心的两个 Gauss 函数之积是以连线上一点为中心的 Gauss 函数，

$$
\mathrm{e}^{-\alpha\lvert\boldsymbol{r} - \boldsymbol{A}\rvert^2}\,\mathrm{e}^{-\beta\lvert\boldsymbol{r} - \boldsymbol{B}\rvert^2} = \exp\!\Big(-\frac{\alpha\beta}{\alpha + \beta}\lvert\boldsymbol{A} - \boldsymbol{B}\rvert^2\Big)\,\mathrm{e}^{-(\alpha + \beta)\lvert\boldsymbol{r} - \boldsymbol{P}\rvert^2}, \qquad \boldsymbol{P} = \frac{\alpha\boldsymbol{A} + \beta\boldsymbol{B}}{\alpha + \beta} .
$$
于是四中心的双电子积分化为双中心积分，全部可以高效地解析计算。用几个 GTO 的固定线性组合拟合一个 STO，就兼得两者的优点。

**定义 14.2.3（收缩 Gauss 函数）** 若干个 GTO（称为原始函数）以固定系数线性组合成的一个基函数 $\chi_\mu = \sum_k d_{k\mu}\,g_k(\alpha_k)$ 称为收缩 Gauss 函数（contracted Gaussian function）；系数 $d_{k\mu}$ 与指数 $\alpha_k$ 预先确定，在分子计算中不变。

GTO 现在是分子计算的主流基组。常见的几类（名称沿用 Pople 等人的记号）：

- STO-$n$G（$n = 2$–$6$）：每个原子轨道用一个由 $n$ 个原始 GTO 拟合的收缩函数表示。每个占据的原子轨道只有一个基函数，称为最小基组。例如 STO-3G 中 $\zeta = 1$ 的 $1\mathrm{s}$ 函数为 $0.1543\,g(2.2277) + 0.5353\,g(0.4058) + 0.4446\,g(0.1098)$（$g(\alpha)$ 为归一化的 s 型 GTO）。
- 分裂价层基组：内层轨道仍用一个收缩函数，价层轨道用两个（double-ζ）或三个（triple-ζ）收缩程度不同的函数，使价层轨道在分子中能够伸缩。6-31G：内层 1 个由 6 个原始函数收缩的函数，价层分为由 3 个与 1 个原始函数构成的两个函数；6-311G 是 triple-ζ 价层。
- 极化函数：角动量高于占据价层轨道的函数（重原子加 d、H 加 p），使轨道能够在成键方向上变形，记作 6-31G(d)（旧写 6-31G\*）、6-31G(d,p)（6-31G\*\*）。
- 弥散函数：指数很小、在空间中很伸展的函数，用于负离子、激发态、弱相互作用，记作 6-31+G（重原子加）、6-31++G（H 也加）。
- 相关一致基组 cc-pV$X$Z（$X$ = D, T, Q, 5, …，Dunning）：按对相关能的贡献系统地成组加入函数，前缀 aug- 表示加弥散函数。

![$\ce{H}$ 原子 $1\mathrm{s}$ STO（$\zeta = 1$）与用 1、2、3 个 Gauss 函数的最小二乘拟合（STO-1G、STO-2G、STO-3G）。左：径向函数 $R(r)$，GTO 在核处没有尖点、远处衰减过快；右：径向分布函数 $r^2R^2$，3 个 GTO 已能很好地重现电子主要分布的区域](./plots/sto-ng.py)

周期性体系（[6.2.19](/6.2.19)）常用平面波 $\mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{r}}$ 作基组，与晶体的平移对称性天然相容，内层电子则用赝势代替。

### 14.2.2. 完备基组极限

基组越大，结果越接近这一方法在完备基组下的值，计算量也越大。系统地增大基组（如 cc-pVDZ → cc-pVTZ → cc-pVQZ），把能量外推到无穷大基组，得到完备基组极限（complete basis set limit），简称 CBS 极限；常用的外推式对相关能取 $E_X = E_{\mathrm{CBS}} + AX^{-3}$。HF 方法的 CBS 极限称为 HF 极限。一个计算结果的误差因此来自两方面：方法本身的近似（如 HF 忽略电子相关）与基组不完备，二者需要分别控制。

## 14.3. 电子相关与后 Hartree–Fock 方法

### 14.3.1. 电子相关能

HF 极限并不能很好地预测化学过程的能量变化。原因是 HF 的独立粒子图像中，每个电子只感受其他电子的平均场：自旋平行的电子因波函数反对称而相互回避，自旋相反的电子却没有瞬时的相互回避（**电子相关**，[6.2.5](/6.2.5) 5.6.3 节）。

**定义 14.3.1（电子相关能）** 在 Born–Oppenheimer 近似下，体系的精确非相对论能量与 HF 极限能量之差 $E_{\mathrm{corr}} = E_{\mathrm{exact}} - E_{\mathrm{HF}}$ 称为**电子相关能**；由变分原理，$E_{\mathrm{corr}} < 0$。

相关能只占总能量的约 1%，但与键能、反应能同一量级：例如 HF 方法预测的 $\ce{F2}$ 解离能是负的（分子不稳定）。电子相关常分为两类：动态相关来自电子瞬时的相互回避，所有体系都有；静态相关来自若干个能量相近的组态同等重要，单个行列式在定性上就是错的，例如拉长的 $\ce{H2}$（[6.2.8](/6.2.8) 8.2.3 节）、双自由基与许多过渡金属体系。

计算电子相关能的方法统称后 Hartree–Fock 方法（post-Hartree–Fock methods）。它们都从 HF 解出发。基组有 $K$ 个函数时，HF 给出 $2K$ 个自旋轨道，其中 $N$ 个占据（记为 $i, j, k, \dots$），其余 $2K - N$ 个是空轨道（虚轨道，记为 $a, b, c, \dots$）。把占据轨道中的电子"激发"到空轨道，就得到不同于基态行列式 $\Phi_0$ 的激发行列式：单激发 $\Phi_i^a$、双激发 $\Phi_{ij}^{ab}$，依此类推。

### 14.3.2. 组态相互作用

**组态相互作用**（CI，[6.2.8](/6.2.8) 定义 8.3.1）把波函数写成基态行列式与激发行列式的线性组合，

$$
\Psi_{\mathrm{CI}} = c_0\Phi_0 + \sum_{i,a}c_i^a\Phi_i^a + \sum_{i<j,\, a<b}c_{ij}^{ab}\Phi_{ij}^{ab} + \sum_{i<j<k,\, a<b<c}c_{ijk}^{abc}\Phi_{ijk}^{abc} + \cdots ,
$$
系数由**线性变分法**确定，即对角化以这些行列式为基的哈密顿矩阵。

- 只保留单激发为 CIS，保留到双激发为 CISD，依此类推。由 Brillouin 定理，HF 行列式与单激发行列式之间的哈密顿矩阵元 $\langle\Phi_0\vert\hat{H}\vert\Phi_i^a\rangle = 0$，所以 CIS 不改善基态能量（它用于计算激发态），对基态相关能贡献最大的是双激发。
- 包含全部激发的是全组态相互作用（FCI）。FCI 在给定基组中是 Schrödinger 方程的精确解，FCI 的 CBS 极限就是 Born–Oppenheimer 近似下的精确非相对论解。但行列式的数目为 $\binom{2K}{N}$，随体系增大呈指数增长，目前只能用于很小的分子。
- 截断的 CI 不满足尺寸一致性。

**定义 14.3.2（尺寸一致性）** 若一种方法对两个相距无穷远、无相互作用的体系 A、B 给出 $E(\mathrm{A} \cdots \mathrm{B}) = E(\mathrm{A}) + E(\mathrm{B})$，则称它具有**尺寸一致性**。

例如两个相距无穷远的 He 原子，每个原子各自的双激发同时发生是整体的四激发，CISD 不包含它，所以 CISD 给出的 $E(\mathrm{He} \cdots \mathrm{He})$ 高于 $2E(\mathrm{He})$。HF、FCI、耦合簇与 MP 微扰方法都具有尺寸一致性。

激发内层电子对化学性质影响很小，可以只在价层附近的若干轨道（活性空间）中作 FCI，称为完全活性空间 CI（CASCI）。CI 计算中轨道固定为 HF 轨道；若同时优化组态系数与轨道，就是多组态自洽场（MCSCF）方法，在活性空间中作 MCSCF 即 CASSCF。CASSCF 是处理静态相关的标准方法。

### 14.3.3. 耦合簇方法

**定义 14.3.3（耦合簇方法）** 把波函数写成指数形式

$$
\Psi_{\mathrm{CC}} = \mathrm{e}^{\hat{T}}\Phi_0, \qquad \hat{T} = \hat{T}_1 + \hat{T}_2 + \hat{T}_3 + \cdots ,
$$
其中簇算符 $\hat{T}_1\Phi_0 = \sum_{i,a}t_i^a\Phi_i^a$、$\hat{T}_2\Phi_0 = \sum_{i<j,\, a<b}t_{ij}^{ab}\Phi_{ij}^{ab}$ 等分别产生所有单激发、双激发……，振幅 $t$ 由投影的 Schrödinger 方程求解。这种方法称为**耦合簇方法**（CC）。

把指数展开并按激发级次归类，

$$
\mathrm{e}^{\hat{T}} = 1 + \hat{T}_1 + \Big(\hat{T}_2 + \tfrac12\hat{T}_1^2\Big) + \Big(\hat{T}_3 + \hat{T}_1\hat{T}_2 + \tfrac16\hat{T}_1^3\Big) + \cdots .
$$
即使只取 $\hat{T} = \hat{T}_1 + \hat{T}_2$（CCSD），波函数中也含有 $\frac12\hat{T}_2^2$ 这样的四激发项，它们正好描述了两对电子各自独立地相关；这使 CC 方法具有尺寸一致性，而 CISD 没有。包含所有 $\hat{T}_n$ 时 CC 与 FCI 等价。CCSDT 计算量太大，通常在 CCSD 的基础上用微扰方法估计三激发，即 CCSD(T)；对单参考体系，CCSD(T) 的 CBS 极限通常可达约 $4\,\mathrm{kJ\,mol^{-1}}$ 的"化学精度"，被称为量子化学的"金标准"。

### 14.3.4. Møller–Plesset 微扰理论

**定义 14.3.4（Møller–Plesset 微扰理论）** 取零级哈密顿算符为各电子 Fock 算符之和 $\hat{H}^{(0)} = \sum_i\hat{f}(i)$，微扰为 $\hat{H} - \hat{H}^{(0)}$，按 Rayleigh–Schrödinger **微扰理论**（[6.2.3](/6.2.3)）逐级计算能量的方法称为 **Møller–Plesset 微扰理论**，计算到 $n$ 阶记为 MP$n$。

HF 行列式是 $\hat{H}^{(0)}$ 的本征函数，零级能量是占据轨道能之和，零级与一级能量之和恰好是 HF 能量，所以电子相关从二阶开始。由二阶能量公式与 Brillouin 定理，只有双激发有贡献：

$$
E^{(2)} = \sum_{i<j}\sum_{a<b}\frac{\lvert\langle ij\Vert ab\rangle\rvert^2}{\varepsilon_i + \varepsilon_j - \varepsilon_a - \varepsilon_b} \le 0 ,
$$
$\langle ij\Vert ab\rangle$ 是反对称化的双电子积分。MP2 是最便宜的相关方法，常用于弱相互作用与几何优化；MP$n$ 不是变分方法，级数也不一定收敛，实际很少超过 MP4。

### 14.3.5. 计算量

上面的方法组成一个层级：从 HF 到 FCI，可以系统地提高精度，直至精确解。这是波函数方法最吸引人的地方。代价是计算量随基函数数目 $K$ 急剧增长：

| 方法 | HF | MP2 | CISD、CCSD | CCSD(T) | FCI |
|---|---|---|---|---|---|
| 形式标度 | $K^4$ | $K^5$ | $K^6$ | $K^7$ | 指数增长 |

$K^7$ 意味着体系增大一倍，计算量增大约 128 倍。HF 计算量尚可，精度却不足以描述化学变化；能达到化学精度的方法又只能用于小分子。密度泛函理论提供了另一条路：常用的 DFT 方法计算量约为 $K^3$–$K^4$，精度却远好于 HF。

## 14.4. 密度泛函理论

### 14.4.1. Hohenberg–Kohn 定理

$N$ 电子波函数 $\Psi(\boldsymbol{r}_1, \dots, \boldsymbol{r}_N)$ 有 $3N$ 个空间变量，而电子密度

$$
\rho(\boldsymbol{r}) = N\int\lvert\Psi(\boldsymbol{r}, \boldsymbol{r}_2, \dots, \boldsymbol{r}_N)\rvert^2\,\mathrm{d}\boldsymbol{r}_2\cdots\mathrm{d}\boldsymbol{r}_N
$$
只有 3 个（这里略去自旋）。电子哈密顿算符中，动能与电子间排斥对所有 $N$ 电子体系都相同，区别只在核产生的外势 $v_{\mathrm{ext}}(\boldsymbol{r}) = -\sum_A Z_A/\lvert\boldsymbol{r} - \boldsymbol{R}_A\rvert$。Hohenberg 与 Kohn 在 1964 年证明了两个定理，即 Hohenberg–Kohn 定理（Hohenberg–Kohn theorems），它们奠定了用密度代替波函数的基础。

**定理 14.4.1（Hohenberg–Kohn 第一定理）** 非简并基态的电子密度 $\rho_0(\boldsymbol{r})$ 唯一地确定外势 $v_{\mathrm{ext}}(\boldsymbol{r})$（至多差一个常数）。因此 $\rho_0$ 确定了哈密顿算符，从而确定了体系的基态能量与一切性质：基态能量是基态密度的泛函 $E_0 = E[\rho_0]$。

**证明** 设两个外势 $v$ 与 $v'$ 之差不是常数，对应的基态 $\Psi \ne \Psi'$，却给出同一个密度 $\rho$。由**变分原理**，以 $\Psi'$ 作为 $\hat{H}$ 的试探函数，

$$
E_0 < \langle\Psi'\vert\hat{H}\vert\Psi'\rangle = \langle\Psi'\vert\hat{H}'\vert\Psi'\rangle + \langle\Psi'\vert\hat{H} - \hat{H}'\vert\Psi'\rangle = E_0' + \int\big[v(\boldsymbol{r}) - v'(\boldsymbol{r})\big]\rho(\boldsymbol{r})\,\mathrm{d}\boldsymbol{r} .
$$
交换带撇与不带撇的量，同理 $E_0' < E_0 + \int(v' - v)\rho\,\mathrm{d}\boldsymbol{r}$。两式相加得 $E_0 + E_0' < E_0' + E_0$，矛盾。$\square$

**定理 14.4.2（Hohenberg–Kohn 第二定理）** 对外势 $v_{\mathrm{ext}}$ 定义的能量泛函 $E_v[\rho]$，任一满足 $\rho'(\boldsymbol{r}) \ge 0$、$\int\rho'(\boldsymbol{r})\,\mathrm{d}\boldsymbol{r} = N$ 并对应某个 $N$ 电子波函数的试探密度都有 $E_v[\rho'] \ge E_0$，当且仅当 $\rho' = \rho_0$ 时取等号。

第二定理是密度形式的变分原理：基态密度使能量泛函取最小值。

**定义 14.4.1（密度泛函理论）** 以电子密度为基本变量、通过求能量泛函的极小来确定基态能量与性质的理论称为**密度泛函理论**（DFT）。

DFT 在理论上是严格的，以它为基础的计算方法也被称为第一性原理方法。困难在于 $E[\rho]$ 的形式未知，尤其是动能。早期直接用密度作变量的 Thomas–Fermi–Dirac 模型把动能写成均匀电子气的局域形式，精度很差，甚至不能给出化学键。

### 14.4.2. Kohn–Sham 方程

Kohn 与沈吕九（Sham）在 1965 年找到了出路：引入一个假想的、电子之间没有相互作用的参考体系，令它的基态密度与真实体系相同。无相互作用体系的波函数严格是一个 Slater 行列式，其动能 $T_{\mathrm{s}}$ 可以由轨道精确算出，而且是真实动能的主要部分。

**定义 14.4.2（Kohn–Sham 方程）** 把能量泛函写成

$$
E[\rho] = T_{\mathrm{s}}[\rho] + \int v_{\mathrm{ext}}(\boldsymbol{r})\rho(\boldsymbol{r})\,\mathrm{d}\boldsymbol{r} + \frac12\iint\frac{\rho(\boldsymbol{r})\rho(\boldsymbol{r}')}{\lvert\boldsymbol{r} - \boldsymbol{r}'\rvert}\,\mathrm{d}\boldsymbol{r}\,\mathrm{d}\boldsymbol{r}' + E_{\mathrm{xc}}[\rho] ,
$$
依次为无相互作用体系的动能、核–电子吸引、经典的电子–电子 Coulomb 排斥（Hartree 能 $J[\rho]$）与交换–相关能。对 $\rho = \sum_i^{\text{occ}}\lvert\psi_i\rvert^2$ 中的轨道变分，得到单电子方程

$$
\Big[-\frac12\nabla^2 + v_{\mathrm{ext}}(\boldsymbol{r}) + \int\frac{\rho(\boldsymbol{r}')}{\lvert\boldsymbol{r} - \boldsymbol{r}'\rvert}\,\mathrm{d}\boldsymbol{r}' + v_{\mathrm{xc}}(\boldsymbol{r})\Big]\psi_i = \varepsilon_i\psi_i, \qquad v_{\mathrm{xc}}(\boldsymbol{r}) = \frac{\delta E_{\mathrm{xc}}[\rho]}{\delta\rho(\boldsymbol{r})} ,
$$
称为 **Kohn–Sham 方程**，$\psi_i$ 称为 Kohn–Sham 轨道。

Kohn–Sham 方程与 HF 方程 (14.1) 形式相似，也用基组化为矩阵方程、用自洽场方法迭代求解（算法 14.1.1 中把 Fock 矩阵换成 Kohn–Sham 矩阵），计算量与 HF 相当甚至更低。两者的区别在于：HF 中有精确的交换项、完全没有相关；Kohn–Sham 方程中交换与相关都包含在 $E_{\mathrm{xc}}$ 里。

**定义 14.4.3（交换–相关泛函）** Kohn–Sham 能量表达式中的 $E_{\mathrm{xc}}[\rho]$ 称为**交换–相关泛函**。它包含交换能、相关能，以及真实动能与 $T_{\mathrm{s}}$ 之差、真实电子排斥与 Hartree 能之差中所有未计入的部分。

如果知道精确的 $E_{\mathrm{xc}}$，Kohn–Sham 方法就给出精确的基态能量与密度。但它的形式未知，所有的近似都集中在这一项上：DFT 方法的发展，基本上就是寻找越来越好的近似交换–相关泛函。

### 14.4.3. 近似泛函与 Jacob 阶梯

**定义 14.4.4** 只依赖于各点电子密度的近似 $E_{\mathrm{xc}}^{\mathrm{LDA}}[\rho] = \int\rho(\boldsymbol{r})\,\varepsilon_{\mathrm{xc}}^{\mathrm{unif}}\big(\rho(\boldsymbol{r})\big)\,\mathrm{d}\boldsymbol{r}$ 称为**局域密度近似**（LDA），其中 $\varepsilon_{\mathrm{xc}}^{\mathrm{unif}}(\rho)$ 是密度为 $\rho$ 的均匀电子气中每个电子的交换–相关能；再引入密度梯度 $\nabla\rho$ 的近似 $E_{\mathrm{xc}}^{\mathrm{GGA}}[\rho] = \int f\big(\rho, \nabla\rho\big)\,\mathrm{d}\boldsymbol{r}$ 称为**广义梯度近似**（GGA）。

LDA 的交换部分有解析式 $E_{\mathrm{x}}^{\mathrm{LDA}} = -\frac34\big(\frac3\pi\big)^{1/3}\int\rho^{4/3}\,\mathrm{d}\boldsymbol{r}$，相关部分由均匀电子气的量子 Monte Carlo 计算拟合。LDA 对固体的结构尚可，但普遍高估结合能，现在已较少用于分子。GGA 的函数 $f$ 由理论约束导出（如 PBE）或用实验数据拟合（如 BLYP），在效率与精度之间取得了很好的平衡，是周期性体系计算的主流选择。meta-GGA 进一步引入 $\nabla^2\rho$ 或动能密度 $\tau(\boldsymbol{r}) = \sum_i^{\text{occ}}\frac12\lvert\nabla\psi_i\rvert^2$（如 TPSS、SCAN），精度有所提高。

**定义 14.4.5（杂化泛函）** 在交换部分按一定比例混入用 Kohn–Sham 轨道计算的 HF 交换能的泛函

$$
E_{\mathrm{xc}}^{\mathrm{hybrid}} = a\,E_{\mathrm{x}}^{\mathrm{HF}} + (1 - a)\,E_{\mathrm{x}}^{\mathrm{DFT}} + E_{\mathrm{c}}^{\mathrm{DFT}}
$$
称为**杂化泛函**（Becke，1993），$a$ 由理论模型或拟合热化学数据确定。

杂化泛函显著提高了分子热化学与反应能垒的精度，迅速成为分子计算的主流，例如 B3LYP（GGA 杂化，$a = 0.20$）、PBE0（$a = 0.25$）、M06-2X（meta-GGA 杂化）。在此基础上，双杂化泛函在相关部分再混入用 Kohn–Sham 轨道计算的 MP2 相关能：

$$
E_{\mathrm{xc}}^{\mathrm{DH}} = a_{\mathrm{x}}E_{\mathrm{x}}^{\mathrm{HF}} + (1 - a_{\mathrm{x}})E_{\mathrm{x}}^{\mathrm{DFT}} + a_{\mathrm{c}}E_{\mathrm{c}}^{\mathrm{MP2}} + (1 - a_{\mathrm{c}})E_{\mathrm{c}}^{\mathrm{DFT}} ,
$$
如 B2PLYP 与张颖、徐昕、Goddard 发展的 XYG3，在弱相互作用与反应能垒上更为准确。

近似泛函有数百种。Perdew 把它们排成一架通向"化学精度"的 Jacob 阶梯：每升一级，泛函用到的信息更多，一般也更准确、更昂贵。

| 阶 | 类型 | 额外用到的信息 | 例子 |
|---|---|---|---|
| 1 | LDA | $\rho$ | SVWN |
| 2 | GGA | $\nabla\rho$ | PBE、BLYP |
| 3 | meta-GGA | $\tau$ 或 $\nabla^2\rho$ | TPSS、SCAN |
| 4 | 杂化 | 占据轨道（HF 交换） | B3LYP、PBE0、M06-2X |
| 5 | 双杂化等 | 空轨道（MP2、RPA 相关） | B2PLYP、XYG3 |

![Jacob 阶梯示意：从 Hartree 的"地面"到化学精度的"天堂"，每一级泛函多用一种信息，精度一般提高，计算量也增大](./plots/jacobs-ladder.py)

对主族元素化学，这一排序很可靠，可以按可承受的计算量与要求的精度选择泛函。对强相关的过渡金属体系，情况复杂得多：有时纯泛函（不含 HF 交换）反而比杂化泛函好，杂化泛函甚至给出定性错误的自旋态次序。

### 14.4.4. 近似泛函的问题

近似泛函的误差可以追溯到精确泛函的几个性质没有被满足（Cohen、Mori-Sánchez、杨伟涛，2008）：

- 自相互作用误差：对单电子体系，Hartree 能 $J[\rho]$ 应与交换能严格抵消（HF 中由 $\hat{J}_i\psi_i = \hat{K}_i\psi_i$ 自动保证），近似泛函中抵消不完全，电子与自己有残余的排斥。$\ce{H2+}$ 的解离曲线因此严重错误。
- 离域误差：精确的 $E(N)$ 在整数电子数之间是分段线性的，近似泛函给出向下弯曲的曲线，偏好电荷分散的状态。后果是低估反应能垒与半导体的带隙，高估电荷转移与共轭体系的离域。
- 静态相关误差：精确泛函对分数自旋的状态应给出与整数自旋相同的能量，近似泛函做不到，因此无法描述拉长的 $\ce{H2}$ 与许多强相关体系。
- 色散：局域与半局域泛函只依赖一点附近的密度，无法描述两个不重叠的电子分布之间长程的 $-C_6/R^6$ 色散吸引，需要另加经验的色散校正（如 DFT-D）或非局域相关泛函。

与波函数方法不同，DFT 没有系统地提高精度直至精确解的途径：$E_{\mathrm{xc}}$ 的精确形式完全未知。

## 14.5. 发展方向

DFT 把多电子问题的困难全部转移到 $E_{\mathrm{xc}}$ 这个"黑箱"中，再用越来越复杂的形式去近似（拟合）它。一个自然的发展是借助**机器学习**：用高精度计算的数据训练机器学习泛函；训练机器学习势函数（力场），以接近 DFT 甚至 CCSD(T) 的精度、远低的代价做大规模分子动力学；建立从结构到性质的机器学习模型。另一方面，波函数方法也在向大体系推进，例如利用电子相关的局域性使计算量近似线性增长的局域相关方法。但正如 Wigner 所说："It is nice to know that the computer understands the problem. But I would like to understand it too." 计算给出数字，理解还需要前面各章建立的分子轨道、对称性与化学键的概念。

## 小结

- HF 方法：Fock 算符（定义 14.1.1）$\hat{f} = \hat{h} + \sum_j(\hat{J}_j - \hat{K}_j)$；基组展开得 Roothaan–Hall 方程 $FC = SC\varepsilon$（定理 14.1.1），$F$ 依赖密度矩阵 $P$，用自洽场迭代（算法 14.1.1）。
- 基组（定义 14.2.1）：

  | 类型 | 特点 |
  |---|---|
  | STO（定义 14.2.2） | 核处有尖点、正确的指数衰减；积分难算 |
  | GTO（定义 14.2.2） | Gauss 乘积定理，积分可解析计算；单个函数形状差 |
  | 收缩 GTO（定义 14.2.3） | STO-$n$G 最小基组；分裂价层 6-31G、6-311G；极化（d,p）、弥散（+）；cc-pV$X$Z |
  | 平面波 | 周期性体系，配合赝势 |

- 误差 = 方法误差 + 基组误差；外推到完备基组极限，HF 的 CBS 极限即 HF 极限。
- 电子相关能 $E_{\mathrm{corr}} = E_{\mathrm{exact}} - E_{\mathrm{HF}}$（定义 14.3.1）；动态相关与静态相关。后 HF 方法：

  | 方法 | 波函数或能量 | 尺寸一致性 | 标度 |
  |---|---|---|---|
  | CISD | $\Phi_0$ + 单、双激发的线性组合 | 否 | $K^6$ |
  | FCI | 全部激发 | 是 | 指数 |
  | CASSCF | 活性空间 FCI + 轨道优化 | 是 | 随活性空间指数增长 |
  | CCSD(T) | $\mathrm{e}^{\hat{T}_1 + \hat{T}_2}\Phi_0$ + 微扰三激发 | 是 | $K^7$ |
  | MP2 | $\hat{H}^{(0)} = \sum\hat{f}$ 的二阶微扰 | 是 | $K^5$ |

- DFT：Hohenberg–Kohn 定理（定理 14.4.1、14.4.2）保证基态由密度确定、密度满足变分原理；Kohn–Sham 方程（定义 14.4.2）用无相互作用参考体系精确计算 $T_{\mathrm{s}}$，未知部分归入 $E_{\mathrm{xc}}$（定义 14.4.3）。
- Jacob 阶梯：LDA → GGA → meta-GGA → 杂化（定义 14.4.5）→ 双杂化；主要误差：自相互作用、离域误差、静态相关误差、色散。
- WFT 可以系统地逼近精确解但代价高；DFT 兼顾效率与精度，但没有系统改进的途径。

## 思考题

1. 证明 HF 方程中 $j = i$ 的 Coulomb 项与交换项相互抵消，并说明这对单电子体系（如 H 原子）意味着什么。

   **答** $\hat{J}_i\psi_i(1) = \big[\int\lvert\psi_i(2)\rvert^2r_{12}^{-1}\,\mathrm{d}\tau_2\big]\psi_i(1)$，$\hat{K}_i\psi_i(1) = \big[\int\psi_i^*(2)\psi_i(2)r_{12}^{-1}\,\mathrm{d}\tau_2\big]\psi_i(1)$，两式相同。所以 Fock 算符中对 $j$ 的求和可以包含 $j = i$ 而不引入自相互作用。对单电子体系，$\hat{f} = -\frac12\nabla^2 - Z/r$，HF 给出精确解。近似 DFT 泛函中 Hartree 项与近似交换项并不抵消，单电子体系也有误差（自相互作用误差，14.4.4 节）。

2. 用 Gauss 乘积定理说明：为什么用 GTO 时四中心双电子积分 $(\mu\nu\vert\lambda\sigma)$ 可以化为双中心积分？

   **答** $\chi_\mu^*(1)\chi_\nu(1)$ 是电子 1 在中心 $\boldsymbol{A}$、$\boldsymbol{B}$ 上的两个 Gauss 函数之积，由乘积定理等于一个常数因子乘以以 $\boldsymbol{P}$ 为中心的 Gauss 函数（对角动量不为零的函数，多项式因子可以按 $\boldsymbol{P}$ 重新展开）；同理 $\chi_\lambda^*(2)\chi_\sigma(2)$ 化为以 $\boldsymbol{Q}$ 为中心的 Gauss 函数。于是积分只涉及 $\boldsymbol{P}$、$\boldsymbol{Q}$ 两个中心，可以用 Boys 函数解析计算。STO 之积没有这样的性质。

3. 为什么 CISD 不具有尺寸一致性，而 CCSD 具有？以两个无相互作用的 $\ce{H2}$ 分子说明。

   **答** 对单个 $\ce{H2}$（最小基组，2 个电子），CISD 就是 FCI，是精确的。两个相距无穷远的 $\ce{H2}$ 的精确波函数是两个分子精确波函数之积，其中包含两个分子同时双激发的项，即整体的四激发；CISD 截断在双激发，缺少这一项，能量高于两个单分子能量之和。CCSD 的 $\mathrm{e}^{\hat{T}_2} = 1 + \hat{T}_2 + \frac12\hat{T}_2^2 + \cdots$，令 $\hat{T}_2 = \hat{T}_2^{\mathrm{A}} + \hat{T}_2^{\mathrm{B}}$，则 $\mathrm{e}^{\hat{T}_2} = \mathrm{e}^{\hat{T}_2^{\mathrm{A}}}\mathrm{e}^{\hat{T}_2^{\mathrm{B}}}$，波函数自动成为两个分子的乘积，能量可加。

4. 一个含 100 个基函数的分子用 CCSD(T) 计算需要 1 小时。若基函数增至 200 个，估计需要多长时间？用 MP2 呢（假设 MP2 计算 100 个基函数需要 1 分钟）？

   **答** CCSD(T) 按 $K^7$：$2^7 = 128$ 倍，约 128 小时（5 天多）。MP2 按 $K^5$：$2^5 = 32$ 倍，约 32 分钟。这就是为什么在大体系上常用 DFT 或 MP2，并发展局域相关方法降低标度。

5. 为什么说 Hohenberg–Kohn 第一定理保证了"密度决定一切"，但并没有告诉我们怎样由密度求能量？Kohn–Sham 方法又是怎样绕开这一困难的？

   **答** 第一定理只证明了泛函 $E[\rho]$ 存在且唯一，没有给出它的形式；第二定理给出了变分原理。直接把能量写成密度的显式泛函（Thomas–Fermi 型）时，最难的是动能，局域近似误差很大。Kohn–Sham 方法引入与真实体系密度相同的无相互作用体系，用轨道精确计算其动能 $T_{\mathrm{s}}$（占真实动能的绝大部分），Coulomb 排斥的经典部分也精确计算，只把剩余的、数值较小的部分归入 $E_{\mathrm{xc}}$ 去近似。代价是重新引入了轨道，方程形式与 HF 类似。

6. 半导体带隙常用 PBE（GGA）计算，结果系统偏小；改用杂化泛函（如 HSE06）后明显改善。从离域误差的角度解释。

   **答** 精确泛函的 $E(N)$ 在整数之间分段线性，带隙等于 $E(N+1) + E(N-1) - 2E(N)$，包含 $E(N)$ 在整数处斜率的跳变（导数不连续性）。GGA 的 $E(N)$ 向下弯曲、没有斜率跳变，Kohn–Sham 的 HOMO–LUMO 能隙远小于真实带隙（离域误差）。HF 的 $E(N)$ 则向上弯曲，倾向于高估带隙。杂化泛函混入一部分 HF 交换，两种相反的曲率部分抵消，$E(N)$ 更接近线性，带隙因而改善。
