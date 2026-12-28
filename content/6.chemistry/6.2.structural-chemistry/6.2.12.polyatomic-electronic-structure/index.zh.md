---
title: 多原子分子的电子结构
description: 用群论简化的 LCAO-MO 方法（H₂O、NH₃、CH₄ 的分子轨道与光电子能谱）；正则与定域分子轨道，Mulliken 布居、NBO 与 AIM 分析；杂化轨道的成键能力与键角；Hückel 分子轨道法，丁二烯的共轭效应与苯的芳香性。
---

[6.2.8](/6.2.8) 用原子轨道线性组合处理了双原子分子，[6.2.9](/6.2.9)–[6.2.11](/6.2.11) 建立了点群与群表示的工具。本章把两者结合起来处理多原子分子。基本方法仍是 LCAO-MO：用变分法解久期方程，得到遍及整个分子的分子轨道；群论的作用是把久期行列式按不可约表示分块，使计算和解释都大为简化。12.1 节用这一方法求 $\ce{H2O}$、$\ce{NH3}$、$\ce{CH4}$ 的电子结构，并用光电子能谱检验。离域的分子轨道与化学家熟悉的"键"和"孤对"并不对应，12.2 节介绍从分子轨道或电子密度中提取定域图像的几种分析方法，12.3 节从同一角度重新审视杂化轨道。12.4–12.6 节是对久期行列式作进一步近似的 Hückel 方法，它定量地说明了共轭效应与芳香性，也是 [6.2.19](/6.2.19) 中周期性体系能带理论的起点。6.1.3 与 6.5.2、6.5.13 给出了杂化与 Hückel 方法的化学应用，本章侧重它们的量子力学与群论基础。

## 12.1. 分子轨道理论与对称性

### 12.1.1. 基本近似

[6.2.7](/6.2.7)、[6.2.8](/6.2.8) 建立的**分子轨道理论**以两个近似为基础：

- **Born–Oppenheimer 近似**：把原子核看作静止，只解电子的 Schrödinger 方程，得到以核坐标为变量的势能面；
- 独立粒子近似（[6.2.5](/6.2.5) 定义 5.5.1）：每个电子在核与其余电子形成的平均势场中独立运动，多电子问题化为一组单电子方程，其解就是分子轨道 $\psi_i$。多电子波函数由占据的自旋轨道写成 Slater 行列式（[6.2.5](/6.2.5) 定义 5.4.1），例如闭壳层分子

  $$
  \Psi \propto \det\lvert \psi_1\alpha(1)\ \psi_1\beta(2)\ \psi_2\alpha(3)\ \cdots \rvert .
  $$

分子轨道通常用一组基函数展开。符合化学直觉的选择是**原子轨道线性组合**（LCAO）：

$$
\psi = \sum_{i} c_i\phi_i ,
$$
原子轨道 $\{\phi_i\}$ 构成基组（也可以用其他函数，例如周期性体系中常用平面波，见 [6.2.14](/6.2.14)）。由**线性变分法**，系数满足**久期方程**

$$
\sum_j \big(H_{ij} - ES_{ij}\big)c_j = 0, \qquad \text{即}\quad H\boldsymbol{c} = ES\boldsymbol{c}, \tag{12.1}
$$
$H_{ij} = \langle\phi_i\vert\hat{H}\vert\phi_j\rangle$，$S_{ij} = \langle\phi_i\vert\phi_j\rangle$。先由久期行列式 $\det(H - ES) = 0$ 求出能级，再把每个能级代回式 (12.1) 求系数，最后按 **Pauli 不相容原理**与 **Hund 规则**把电子填入分子轨道，写出总波函数。

### 12.1.2. 用群论简化

$n$ 个基函数给出 $n$ 阶久期行列式。由 [6.2.11](/6.2.11) 定理 11.1.1 与 11.4.4 节，属于不同不可约表示的基函数之间 $H_{ij} = S_{ij} = 0$；如果先把基函数组合成**对称性匹配线性组合**（SALC），久期行列式就按不可约表示分成若干低阶的块。

**算法 12.1.1（群论辅助的 LCAO-MO 方法）**

1. 确定分子的**点群**，查出它的**特征标表**。
2. 求原子轨道基组给出的**表示** $\Gamma$ 的**特征标**：位于所有对称元素公共点上的中心原子，其轨道的对称性直接查特征标表的最后两列（$x, y, z$ 与二次函数）；其余原子的轨道用简便规则，对每类操作，原地不动的轨道计 $+1$，原地变号的计 $-1$，移到别处的计 $0$。
3. 用**约化公式** $a_l = \frac{1}{h}\sum_c g(c)\,\chi^{(l)}(c)^*\chi(c)$ 把 $\Gamma$ 分解为不可约表示的直和。
4. 对 $a_l \ne 0$ 的不可约表示，把**投影算符** $\hat{p}^{(l)} = \frac{d_l}{h}\sum_R \chi^{(l)}(R)^*\hat{R}$ 作用于某个原子轨道，得到 SALC。求和遍历每个对称操作，而不只是每一类；必要时可以改用一个子群（[6.2.11](/6.2.11) 11.5 节）。
5. 把 SALC 按不可约表示分组，分别解各组的低阶久期行列式，得到分子轨道的能级与系数。
6. 填入电子，写出电子组态与总波函数；闭壳层分子的基态是**全对称表示**的单重态。

:::

### 12.1.3. 水分子

**例 12.1.1** 用 LCAO-MO 方法求 $\ce{H2O}$ 的价层电子结构。分子在 $xz$ 平面内，$z$ 轴为 $C_2$ 轴，基组为 O 的 $2\mathrm{s}$、$2\mathrm{p}$ 与两个 H 的 $1\mathrm{s}$（$\phi_{1\mathrm{s}}$、$\phi_{1\mathrm{s}'}$）。第 1–4 步已在 [6.2.11](/6.2.11) 例 11.2.3 与 11.3.1 中完成：

| 不可约表示 | SALC |
|---|---|
| $A_1$ | $\phi_{2\mathrm{s}}$，$\phi_{2\mathrm{p}_z}$，$\frac{1}{\sqrt2}(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $B_1$ | $\phi_{2\mathrm{p}_x}$，$\frac{1}{\sqrt2}(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$ |
| $B_2$ | $\phi_{2\mathrm{p}_y}$ |

$B_2$ 只有一个基函数，它自身就是分子轨道：$\psi(b_2) = \phi_{2\mathrm{p}_y}$，能量 $E(b_2) = \alpha_{2\mathrm{p}_y} = \langle\phi_{2\mathrm{p}_y}\vert\hat{H}\vert\phi_{2\mathrm{p}_y}\rangle$。注意 $\hat{H}$ 是分子中的单电子哈密顿算符，含 H 核的吸引与其余电子的平均排斥，所以 $\alpha_{2\mathrm{p}_y}$ 并不等于自由 O 原子的 $2\mathrm{p}$ 轨道能。

$B_1$ 有两个基函数。令 $\phi_1 = \phi_{2\mathrm{p}_x}$，$\phi_2 = \frac{1}{\sqrt2}(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$，则

$$
H_{11} = \alpha_{2\mathrm{p}_x}, \qquad H_{22} = \tfrac12(\alpha_{1\mathrm{s}} + \alpha_{1\mathrm{s}'}) = \alpha_{1\mathrm{s}}, \qquad H_{12} = \tfrac{1}{\sqrt2}\big(\beta_{2\mathrm{p}_x,1\mathrm{s}} - \beta_{2\mathrm{p}_x,1\mathrm{s}'}\big) = \sqrt2\,\beta ,
$$
这里用了 $\beta_{2\mathrm{p}_x,1\mathrm{s}'} = -\beta_{2\mathrm{p}_x,1\mathrm{s}} \equiv -\beta$（两个 H 位于 $\mathrm{p}_x$ 的正负两瓣一侧）。同理 $S_{11} = S_{22} = 1$，$S_{12} = \sqrt2\,S$。久期行列式

$$
\begin{vmatrix} \alpha_{2\mathrm{p}_x} - E & \sqrt2(\beta - ES) \\ \sqrt2(\beta - ES) & \alpha_{1\mathrm{s}} - E \end{vmatrix} = 0
$$
正是 [6.2.8](/6.2.8) 中两个能量不同的轨道相互作用的问题。$A_1$ 的三个基函数给出 $3 \times 3$ 的行列式，解析解已很繁琐，一般数值求解。用最小 Slater 基组与实验几何作自洽场计算，得到（原子单位，把 O $1\mathrm{s}$ 为主的最低轨道记为 $1a_1$）

| 分子轨道 | $\varepsilon/E_{\mathrm{h}}$ | 组成 |
|---|---|---|
| $2a_1$ | $-1.28$ | $0.82\phi_{2\mathrm{s}} + 0.13\phi_{2\mathrm{p}_z} + 0.11(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $1b_1$ | $-0.62$ | $0.62\phi_{2\mathrm{p}_x} + 0.30(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$ |
| $3a_1$ | $-0.47$ | $-0.50\phi_{2\mathrm{s}} + 0.79\phi_{2\mathrm{p}_z} + 0.18(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $1b_2$ | $\approx\alpha_{2\mathrm{p}_y}$ | $\phi_{2\mathrm{p}_y}$（非键） |
| $4a_1$ | $0.61$ | $0.84\phi_{2\mathrm{s}} + 0.70\phi_{2\mathrm{p}_z} - 0.53(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $2b_1$ | $0.75$ | $0.99\phi_{2\mathrm{p}_x} - 0.63(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$ |

（系数是非正交基中的展开系数，平方和不等于 1。）8 个价电子填入最低的四个轨道，基组态为 $(1a_1)^2(2a_1)^2(1b_1)^2(3a_1)^2(1b_2)^2$，**最高占据分子轨道**是 O 的非键 $2\mathrm{p}_y$ 轨道。闭壳层组态中每个轨道都是双占据，总的对称性是各占据轨道不可约表示与自身直积之积，即 $A_1$，所以基态光谱项为 $\tilde{X}\,^1A_1$。

:::

![$\ce{H2O}$（左，$C_{2\mathrm{v}}$，分子在 $xz$ 平面内）与 $\ce{CH4}$（右，$T_{\mathrm{d}}$）的价层分子轨道能级图（示意，未按比例）。虚线连接对称性相同、发生相互作用的原子轨道与分子轨道；$\ce{H2O}$ 的 $1b_2$ 是 O 的非键 $2\mathrm{p}_y$ 轨道，$\ce{CH4}$ 的 4 个成键电子对分布在能量不同的 $a_1$ 与三重简并的 $t_2$ 上](./plots/mo-diagrams.py)

分子轨道图像与价键理论的图像差别很大。按**价键理论**与**杂化轨道**，$\ce{H2O}$ 有两对等价的 O–H 成键电子与两对等价的孤对电子，即两组二重"简并"的电子对；分子轨道理论则给出四个能量各不相同的占据轨道，$2a_1 < 1b_1 < 3a_1 < 1b_2$。两者对光电子能谱的预言截然不同：按 Koopmans 定理（[6.2.5](/6.2.5) 定理 5.6.1），每个占据轨道对应一个电离峰，**电离能**近似等于轨道能的负值。$\ce{H2O}$ 的光电子能谱有四个价层峰，约为 $12.6$、$14.7$、$18.5$、$32.2\,\mathrm{eV}$，依次对应 $1b_2$、$3a_1$、$1b_1$、$2a_1$，支持分子轨道的图像。

这并不意味着价键图像是错的。12.2 节将说明，占据轨道之间的幺正变换不改变多电子波函数，等价的"键"和"孤对"可以从正则轨道变换得到；但电离是从具有确定对称性的能量本征态中移去一个电子，所以光电子能谱看到的是正则分子轨道。

### 12.1.4. 氨与甲烷

**例 12.1.2** $\ce{NH3}$（$C_{3\mathrm{v}}$）。由 [6.2.11](/6.2.11) 例 11.3.2，N 的 $2\mathrm{s}$、$2\mathrm{p}_z$ 与 H 的 $a_1$ 组合 $s_1 = \frac{1}{\sqrt3}(s_{\mathrm{A}} + s_{\mathrm{B}} + s_{\mathrm{C}})$ 属于 $A_1$；N 的 $(2\mathrm{p}_x, 2\mathrm{p}_y)$ 与 H 的 $e$ 组合 $(s_2, s_3)$ 属于 $E$。久期行列式化为一个 $3 \times 3$（$a_1$）和两个相同的 $2 \times 2$（$e$ 的两个分量）。7 个轨道中，4 个占据：$1a_1$（N $1\mathrm{s}$）以外，价层占据轨道为 $2a_1$、二重简并的 $1e$ 与 $3a_1$；$3a_1$ 主要是 N 的 $2\mathrm{p}_z$（混有 $2\mathrm{s}$），即通常所说的孤对，它是 HOMO。基态为 $^1A_1$。光电子能谱在约 $11\,\mathrm{eV}$（$3a_1$）与约 $16\,\mathrm{eV}$（$1e$）处有两个价层峰，后者对应二重简并的轨道，同样不是三个等价的 N–H 键。

:::

**例 12.1.3** $\ce{CH4}$（$T_{\mathrm{d}}$，$h = 24$）。基组为 C 的 $2\mathrm{s}, 2\mathrm{p}_x, 2\mathrm{p}_y, 2\mathrm{p}_z$ 与四个 H 的 $1\mathrm{s}$。取 C 在立方体中心，H 位于互不相邻的四个顶点 $\mathrm{H}_1(1,1,1)$、$\mathrm{H}_2(-1,-1,1)$、$\mathrm{H}_3(1,-1,-1)$、$\mathrm{H}_4(-1,1,-1)$。

第 1–3 步：查 $T_{\mathrm{d}}$ 的特征标表，$\phi_{2\mathrm{s}}$ 属于 $A_1$，$(\phi_{2\mathrm{p}_x}, \phi_{2\mathrm{p}_y}, \phi_{2\mathrm{p}_z})$ 属于 $T_2$。四个 H $1\mathrm{s}$ 的特征标用简便规则求出：

| $T_{\mathrm{d}}$ | $E$ | $8C_3$ | $3C_2$ | $6S_4$ | $6\sigma_{\mathrm{d}}$ |
|---|---|---|---|---|---|
| $\Gamma_{\mathrm{H}}$ | $4$ | $1$ | $0$ | $0$ | $2$ |

$$
\begin{aligned}
a_{A_1} &= \tfrac{1}{24}(4 + 8 + 12) = 1, & a_{A_2} &= \tfrac{1}{24}(4 + 8 - 12) = 0, & a_E &= \tfrac{1}{24}(8 - 8 + 0) = 0,\\
a_{T_1} &= \tfrac{1}{24}(12 + 0 - 12) = 0, & a_{T_2} &= \tfrac{1}{24}(12 + 0 + 12) = 1,
\end{aligned}
$$
所以 $\Gamma_{\mathrm{H}} = A_1 + T_2$。

第 4 步：用纯旋转子群 $T = \{E, 4C_3, 4C_3^2, 3C_2\}$（$h = 12$）构造 SALC，$T_{\mathrm{d}}$ 的 $A_1$ 与 $T_2$ 分别对应 $T$ 的 $A$ 与 $T$。$A$ 的投影：12 个操作把 $\phi_1$ 各变到四个 H 上三次，

$$
\hat{p}^{A}\phi_1 = \tfrac{1}{12}\sum_R \hat{R}\phi_1 = \tfrac14(\phi_1 + \phi_2 + \phi_3 + \phi_4).
$$
$T$ 的特征标为 $\chi(E) = 3$、$\chi(C_3) = 0$、$\chi(C_2) = -1$，三个 $C_2$ 分别把 $\phi_1$ 变为 $\phi_2$（$C_2^z$）、$\phi_3$（$C_2^x$）、$\phi_4$（$C_2^y$）：

$$
\hat{p}^{\mathsf T}\phi_1 = \tfrac{3}{12}\big(3\phi_1 - \phi_2 - \phi_3 - \phi_4\big) = \tfrac14(3\phi_1 - \phi_2 - \phi_3 - \phi_4).
$$
作用于 $\phi_2$、$\phi_3$ 得到另外两个，三者线性无关但不正交。不必作 Gram–Schmidt 正交化：把它们两两相加，

$$
\phi_1 + \phi_2 - \phi_3 - \phi_4, \qquad \phi_1 - \phi_2 + \phi_3 - \phi_4, \qquad \phi_1 - \phi_2 - \phi_3 + \phi_4 ,
$$
它们两两正交，系数的符号分别与四个 H 的 $z$、$x$、$y$ 坐标相同，因此与 C 的 $2\mathrm{p}_z$、$2\mathrm{p}_x$、$2\mathrm{p}_y$ 一一匹配。

第 5 步：$a_1$ 给出一个 $2 \times 2$ 行列式（$\phi_{2\mathrm{s}}$ 与 $\frac12\sum\phi_k$），$t_2$ 给出三个相同的 $2 \times 2$ 行列式，成键组合为 $2a_1$ 与三重简并的 $1t_2$。8 个价电子组成 $(2a_1)^2(1t_2)^6$，基态 $^1A_1$。光电子能谱在约 $23\,\mathrm{eV}$（$2a_1$）与约 $14\,\mathrm{eV}$（三重简并的 $1t_2$）处各有一个价层电离带，与分子轨道图像一致，而与"四个等价 C–H 键"的定域图像所暗示的单一电离能不符。

:::

## 12.2. 定域分子轨道与定域化分析

### 12.2.1. 正则轨道与定域轨道

**定义 12.2.1** 单电子有效哈密顿算符（如 Fock 算符）的本征函数称为**正则分子轨道**（又称离域分子轨道）：它有确定的轨道能，相互正交，并属于分子点群的某个不可约表示，一般遍及整个分子。主要分布在一两个原子附近、对应化学键、孤对或内层电子的轨道称为**定域分子轨道**（LMO）。

正则轨道是能量本征态，有明确的物理意义（电离能、光谱）；定域轨道没有确定的能量，也不体现分子的整体对称性，却符合化学家用"键"和"孤对"思考的语言。两者描述的是同一个多电子态：设 $\psi_1, \dots, \psi_N$ 是占据的正则自旋轨道，$U$ 是任意 $N \times N$ 幺正矩阵，令 $\psi'_i = \sum_j U_{ji}\psi_j$，则由行列式的乘法，

$$
\det\lvert \psi'_1 \cdots \psi'_N \rvert = \det U \cdot \det\lvert \psi_1 \cdots \psi_N \rvert ,
$$
$\lvert\det U\rvert = 1$，Slater 行列式只差一个相因子，总能量与电子密度都不变。因此可以按某种判据选择 $U$，把占据轨道变换为尽量定域的形式：例如使每个轨道的空间范围 $\langle r^2\rangle - \langle\boldsymbol{r}\rangle^2$ 之和最小（Boys 方法），或使每个轨道的电荷尽量集中在少数原子上（Pipek–Mezey 方法）。对 $\ce{H2O}$ 这样做，得到两个等价的 O–H 键轨道和两个孤对轨道。定域化只能在占据轨道之间进行；混入空轨道会改变波函数。

从分子轨道或电子密度中提取原子电荷、键级、化学键等定域信息的方法统称定域化分析，下面是三种常用的方法。

### 12.2.2. Mulliken 布居分析

设归一化的分子轨道 $\psi = \sum_i c_i\phi_i$（$\phi_i$ 归一化、实）上有 $N$ 个电子，则

$$
N = N\int\psi^2\,\mathrm{d}\tau = N\sum_i c_i^2 + 2N\sum_{i<j}c_ic_jS_{ij} .
$$
可以理解为：$Nc_i^2$ 个电子属于 $\phi_i$，$2Nc_ic_jS_{ij}$ 个电子由 $\phi_i$ 与 $\phi_j$ 共享。

**定义 12.2.2（Mulliken 布居分析）** 设分子轨道 $\psi_k = \sum_i c_{ki}\phi_i$ 的占据数为 $N_k$。称

$$
P_{ij} = 2\sum_k N_kc_{ki}c_{kj}S_{ij} \quad (i \ne j), \qquad P_i = \sum_k N_k\Big(c_{ki}^2 + \sum_{j \ne i}c_{ki}c_{kj}S_{ij}\Big)
$$
为原子轨道 $\phi_i$、$\phi_j$ 之间的重叠布居与 $\phi_i$ 的轨道布居（重叠布居平分给两个轨道）。原子 $n$ 的布居 $P_n = \sum_{i \in n}P_i$，其 **Mulliken 电荷**为

$$
Q_n = Z_n - P_n ,
$$
$Z_n$ 是核电荷数（只计价电子时为价层电子数）；原子 $m$、$n$ 之间的键重叠布居 $P_{mn} = \sum_{i \in m,\, j \in n}P_{ij}$。这套分析方法称为 **Mulliken 布居分析**。

所有轨道布居之和等于电子总数。键重叠布居为正表示成键，为负表示反键，可以用来比较化学键的强弱。

**例 12.2.1** $\ce{H2}$，基组为两个 H 的 $1\mathrm{s}$，$\psi_\pm = (\phi_1 \pm \phi_2)/\sqrt{2 \pm 2S}$。两个电子都在 $\psi_+$ 上时

$$
P_{12,+} = 2 \times 2 \times \frac{1}{2 + 2S}\,S = \frac{2S}{1 + S} > 0, \qquad P_{1,+} = \frac{2}{2 + 2S}(1 + S) = 1 ;
$$
两个电子都在 $\psi_-$ 上时

$$
P_{12,-} = -\frac{2S}{1 - S} < 0, \qquad P_{1,-} = \frac{2}{2 - 2S}(1 - S) = 1 .
$$
$\psi_+$ 成键，$\psi_-$ 反键，且 $\lvert P_{12,-}\rvert > P_{12,+}$：反键轨道的去稳定作用大于成键轨道的稳定作用，与 [6.2.8](/6.2.8) 的结论一致。两种情况下两个 H 的电荷都为零，这是对称性的要求。

:::

Mulliken 分析简单，可以作初步的定性讨论，但有严重的缺陷：把重叠布居平分给两个原子是任意的，结果强烈依赖于基组。例如用不同基组计算 $\ce{H2O}$ 中 O 的 Mulliken 电荷，从约 $-0.3$ 到约 $-0.7$ 不等，而且不随基组增大而收敛；含弥散函数的大基组甚至可能给出违反化学常识的结果（如负的轨道布居）。

### 12.2.3. 自然键轨道分析

**定义 12.2.3（自然轨道）** $N$ 电子体系波函数 $\Psi$ 的一阶约化密度矩阵为

$$
\gamma(\boldsymbol{r}_1; \boldsymbol{r}_1') = N\int\Psi(\boldsymbol{r}_1, \boldsymbol{r}_2, \dots, \boldsymbol{r}_N)\,\Psi^*(\boldsymbol{r}_1', \boldsymbol{r}_2, \dots, \boldsymbol{r}_N)\,\mathrm{d}\boldsymbol{r}_2\cdots\mathrm{d}\boldsymbol{r}_N .
$$
（对除电子 1 以外的全部坐标积分，并对电子 1 的自旋求和。）以它为积分核的算符 $\hat\gamma$ 的本征函数 $\theta_i$ 称为**自然轨道**（Löwdin，1955），本征值 $n_i$（$\hat\gamma\theta_i = n_i\theta_i$）称为自然轨道的占据数，$0 \le n_i \le 2$。

$\gamma(\boldsymbol{r}_1; \boldsymbol{r}_1)$ 就是电子密度 $\rho(\boldsymbol{r}_1)$。对单个 Slater 行列式，$\gamma = \sum_i^{\text{occ}}N_i\,\psi_i(\boldsymbol{r}_1)\psi_i^*(\boldsymbol{r}_1')$，用 **Dirac 符号**写成 $\hat\gamma = \sum_i^{\text{occ}}N_i\lvert\psi_i\rangle\langle\psi_i\rvert$；在原子轨道基组中它的矩阵元为 $\gamma_{jk} = \sum_i^{\text{occ}}N_ic_{ij}c_{ik}^*$。对闭壳层的单个 Slater 行列式，自然轨道就是占据的分子轨道，占据数为 2 或 0；对含**电子相关**的波函数（[6.2.14](/6.2.14)），占据数介于 0 与 2 之间，它定量地反映了偏离单行列式图像的程度。自然轨道有清晰的定义，但仍是离域的。

**定义 12.2.4（自然键轨道）** 把一阶约化密度矩阵在原子轨道基组中按原子与原子对分块，分别对角化，依次得到自然原子轨道（NAO）、自然杂化轨道（NHO）与**自然键轨道**（NBO）；NBO 是占据数尽量接近 2 的单中心（孤对、内层）与双中心（键）定域轨道，它们组成分子的"自然 Lewis 结构"。

NAO 给出的原子电荷（自然布居分析）对基组远不如 Mulliken 电荷敏感。对 $\ce{H2O}$，NBO 分析给出两个 O–H 键轨道（BD）、两个孤对轨道（LP）与一个 O 的内层轨道（CR），占据数都接近 2（约 $1.9996$），即两根单键、两对孤对，与 Lewis 结构一致。值得注意的是，两个孤对并不等价：一个是纯的 $2\mathrm{p}$ 轨道（垂直于分子平面），另一个含较多 $2\mathrm{s}$ 成分、能量低得多，这与 12.1.3 节中 $1b_2$ 与 $3a_1$ 的区别相呼应。NBO 的占据数偏离 2 的部分（如成键轨道向反键轨道的离域）还可以定量描述超共轭等效应。

### 12.2.4. 分子中的原子

**定义 12.2.5（分子中的原子理论）** Bader 提出的**分子中的原子理论**（QTAIM，也称 AIM 分析或 Bader 分析）只用电子密度 $\rho(\boldsymbol{r})$ 划分分子：原子核位于 $\rho$ 的极大点；每个原子的区域（原子盆）以零通量面为界，即面上处处满足

$$
\nabla\rho(\boldsymbol{r}) \cdot \boldsymbol{n}(\boldsymbol{r}) = 0
$$
（$\boldsymbol{n}$ 为面的法向量）；$\nabla\rho = \boldsymbol{0}$ 的临界点按 Hesse 矩阵的特征值符号分类，两个原子之间沿 $\rho$ 的"山脊"相连的线称为键径，键径上 $\rho$ 的鞍点称为键临界点。

以乙烯为例，$\rho$ 在 C、H 核处有极大值；从核出发沿 $\nabla\rho$ 的梯度线向外，相邻两核的梯度线在零通量面上分开，面把空间分成各个原子盆；C–C、C–H 之间各有一条键径，正好对应化学结构式中的键。积分原子盆内的电子密度得到原子电荷（Bader 电荷）；键临界点处 $\rho$ 与 $\nabla^2\rho$ 的值可以区分共价键（$\rho$ 较大、$\nabla^2\rho < 0$）与离子键、氢键等闭壳层相互作用（$\rho$ 较小、$\nabla^2\rho > 0$）。QTAIM 在数学上定义明确，只依赖电子密度而不依赖基组，因此在周期性体系的计算中应用尤其广泛（那里常用离域的平面波基组，无法按原子轨道划分电子）。

## 12.3. 杂化轨道理论

### 12.3.1. 杂化与成键能力

价键理论强调电子配对，单靠原子轨道无法解释 $\ce{CH4}$、$\ce{H2O}$ 的键角。Pauling 在 1931 年提出**杂化轨道**（[6.1.3](/6.1.3#sec-3.4)）：同一原子能量相近的原子轨道重新线性组合，

$$
\phi'_j = \sum_i c_{ij}\phi_i ,
$$
杂化轨道仍是这个原子的轨道。杂化要使形成的键更强，即杂化轨道的成键能力应比原来的轨道强。在同一主层中径向部分相近，Pauling 用角向部分的最大值表示成键能力：实球谐函数（[6.2.4](/6.2.4)）的最大值正比于 $\sqrt{2l + 1}$，定义成键能力 $f = \sqrt{2l + 1}$，于是 $f_{\mathrm{s}} = 1$，$f_{\mathrm{p}} = \sqrt3 \approx 1.73$。$\mathrm{sp}^n$ 杂化轨道

$$
\phi_{\mathrm{sp}^n} = \frac{1}{\sqrt{n + 1}}\big(\phi_{\mathrm{s}} + \sqrt{n}\,\phi_{\mathrm{p}}\big), \qquad f_{\mathrm{sp}^n} = \frac{1 + \sqrt{3n}}{\sqrt{n + 1}} ,
$$
$n = 1, 2, 3$ 时 $f = 1.93, 1.99, 2.00$，都大于 $f_{\mathrm{s}}$ 与 $f_{\mathrm{p}}$。一般地，用 $a$ 表示杂化轨道中 s 的成分，$\phi = \sqrt{a}\,\phi_{\mathrm{s}} + \sqrt{1 - a}\,\phi_{\mathrm{p}}$，$f = \sqrt{a} + \sqrt{3(1 - a)}$。各杂化轨道成分相同时称为**等性杂化**，否则为**不等性杂化**。

| 杂化 | s、p、d 成分 | 成键能力 | 构型 |
|---|---|---|---|
| sp | $\frac12, \frac12, 0$ | $1.93$ | 直线形 |
| $\mathrm{sp}^2$ | $\frac13, \frac23, 0$ | $1.99$ | 平面三角形 |
| $\mathrm{sp}^3$ | $\frac14, \frac34, 0$ | $2.00$ | 正四面体 |
| $\mathrm{dsp}^2$ | $\frac14, \frac12, \frac14$ | $2.69$ | 平面正方形 |
| $\mathrm{d}^2\mathrm{sp}^3$ | $\frac16, \frac12, \frac13$ | $2.92$ | 正八面体 |

含 d 轨道时 $f = \sqrt{a_{\mathrm{s}}}\,f_{\mathrm{s}} + \sqrt{a_{\mathrm{p}}}\,f_{\mathrm{p}} + \sqrt{a_{\mathrm{d}}}\,f_{\mathrm{d}}$，其中 $f_{\mathrm{d}}$ 是所用 d 组合在杂化方向上的角向值（$\mathrm{d}_{z^2}$ 沿 $z$ 为 $\sqrt5$，$\mathrm{d}_{x^2-y^2}$ 沿 $x$ 为 $\sqrt{15}/2$）。三角双锥的 $\mathrm{dsp}^3$ 杂化中轴向与赤道方向的轨道成分不同，属于不等性杂化。

### 12.3.2. 正交性与键角

杂化轨道是同一原子上的一组正交归一函数：$\int\phi'_k\phi'_l\,\mathrm{d}\tau = \delta_{kl}$。由此，杂化前后轨道数目守恒，而且杂化轨道之间的夹角由成分决定。

**定理 12.3.1** 设 $\phi_k = \sqrt{a_k}\,\phi_{\mathrm{s}} + \sqrt{1 - a_k}\,\phi_{\mathrm{p}}^{(k)}$ 与 $\phi_l = \sqrt{a_l}\,\phi_{\mathrm{s}} + \sqrt{1 - a_l}\,\phi_{\mathrm{p}}^{(l)}$ 是同一原子上两个正交的 s–p 杂化轨道，$\phi_{\mathrm{p}}^{(k)}$、$\phi_{\mathrm{p}}^{(l)}$ 分别是指向单位矢量 $\boldsymbol{n}_k$、$\boldsymbol{n}_l$ 的 p 轨道，夹角为 $\theta$。则

$$
\cos\theta = -\sqrt{\frac{a_ka_l}{(1 - a_k)(1 - a_l)}} ; \tag{12.2}
$$
等性杂化（$a_k = a_l = a$）时 $\cos\theta = -\dfrac{a}{1 - a}$。

**证明** 指向 $\boldsymbol{n}$ 的 p 轨道是 $\phi_{\mathrm{p}}^{(\boldsymbol{n})} = n_x\phi_{\mathrm{p}_x} + n_y\phi_{\mathrm{p}_y} + n_z\phi_{\mathrm{p}_z}$，所以 $\int\phi_{\mathrm{p}}^{(k)}\phi_{\mathrm{p}}^{(l)}\,\mathrm{d}\tau = \boldsymbol{n}_k \cdot \boldsymbol{n}_l = \cos\theta$，而 s 与 p 正交。于是

$$
0 = \int\phi_k\phi_l\,\mathrm{d}\tau = \sqrt{a_ka_l} + \sqrt{(1 - a_k)(1 - a_l)}\,\cos\theta ,
$$
即得式 (12.2)。$\square$

sp、$\mathrm{sp}^2$、$\mathrm{sp}^3$ 的 $a = \frac12, \frac13, \frac14$，给出 $\theta = 180^\circ, 120^\circ, 109.47^\circ$。唐敖庆把这一结果推广到含 d、f 轨道的杂化：设两个杂化轨道中 s、p、d、f 的成分分别为 $\alpha_i, \beta_i, \gamma_i, \delta_i$（$i = k, l$，每个 $l$ 分量都指向轨道自身的方向），则

$$
\sqrt{\alpha_k\alpha_l} + \sqrt{\beta_k\beta_l}\,P_1(\cos\theta) + \sqrt{\gamma_k\gamma_l}\,P_2(\cos\theta) + \sqrt{\delta_k\delta_l}\,P_3(\cos\theta) = 0 ,
$$
其中 $P_1(x) = x$，$P_2(x) = \frac12(3x^2 - 1)$，$P_3(x) = \frac12(5x^3 - 3x)$ 是 **Legendre 多项式**。这是因为由球面调和函数的加法定理，分别指向 $\boldsymbol{n}_k$、$\boldsymbol{n}_l$ 的两个归一化角动量为 $l$ 的轨道，其重叠积分等于 $P_l(\cos\theta)$；$l = 1$ 时就是上面的 $\cos\theta$。

### 12.3.3. 例子

**例 12.3.1** $\ce{CH4}$ 的等性 $\mathrm{sp}^3$ 杂化。$\phi_k = \frac12(\phi_{\mathrm{s}} + \sqrt3\,\phi_{\mathrm{p}}^{(k)})$，取四个 p 方向指向例 12.1.3 中立方体的四个顶点：

$$
\begin{aligned}
\phi_1 &= \tfrac12(\mathrm{s} + \mathrm{p}_x + \mathrm{p}_y + \mathrm{p}_z), & \phi_2 &= \tfrac12(\mathrm{s} - \mathrm{p}_x - \mathrm{p}_y + \mathrm{p}_z),\\
\phi_3 &= \tfrac12(\mathrm{s} + \mathrm{p}_x - \mathrm{p}_y - \mathrm{p}_z), & \phi_4 &= \tfrac12(\mathrm{s} - \mathrm{p}_x + \mathrm{p}_y - \mathrm{p}_z),
\end{aligned}
$$
容易验证它们正交归一。每个 $\phi_k$ 与对应的 H $1\mathrm{s}$ 组成价键波函数 $\psi_k = c_1\phi_k(1)\phi_{\mathrm{H}_k}(2) + c_2\phi_{\mathrm{H}_k}(1)\phi_k(2)$，系数由变分法确定。

:::

**例 12.3.2** $\ce{NH3}$ 的不等性杂化。实验键角 $\angle\mathrm{HNH} = 107.3^\circ$，三个成键杂化轨道等价，由 $\cos 107.3^\circ = -\frac{a}{1 - a}$ 得 $a = 0.23$，即 $\phi_i = \sqrt{0.23}\,\phi_{\mathrm{s}} + \sqrt{0.77}\,\phi_{\mathrm{p}}^{(i)}$（$i = 1, 2, 3$）。s 轨道的总成分为 1，孤对轨道的 s 成分为 $a' = 1 - 3a = 0.31$，$\phi_4 = \sqrt{0.31}\,\phi_{\mathrm{s}} + \sqrt{0.69}\,\phi_{\mathrm{p}_z}$。孤对轨道含较多 s 成分，与 [6.1.3](/6.1.3#sec-3.4.3) 中的定性结论一致。

:::

从 12.2 节的角度看，杂化轨道本质上是一种定域轨道：它不是能量本征态，没有轨道能，也不属于分子点群的不可约表示（但可以用杂化轨道作基函数构造 SALC）。杂化轨道理论简明地说明了分子的几何构型；杂化轨道一般形成 **σ 键**或容纳孤对电子，未参与杂化的 p 轨道形成 **π 键**，后者由下面的 Hückel 方法处理。

## 12.4. Hückel 分子轨道方法

### 12.4.1. σ–π 分离

Hückel 在 1930 年代提出了计算共轭多烯、芳香化合物 π 体系的近似方法，它为 **Hückel 规则**奠定了理论基础。在平面共轭分子中，σ 与 π 体系可以分开处理：

- 能量上，π 键弱于 σ 键，π 轨道能量居中（HOMO、LUMO 都是 π 轨道），两类轨道之间的相互作用弱；
- 对称性上，分子平面是一个镜面，平面内的原子轨道（$\mathrm{s}$、平面内的 $\mathrm{p}$）对它对称，组成 σ 体系；垂直于平面的 $\mathrm{p}$ 轨道对它反对称，组成 π 体系。两者属于点群的不同不可约表示，相互之间 $H_{ij} = S_{ij} = 0$。

于是久期行列式分块为

$$
\det(H - ES) = \begin{vmatrix} (H - ES)_\sigma & 0 \\ 0 & (H - ES)_\pi \end{vmatrix} = \det(H - ES)_\sigma \cdot \det(H - ES)_\pi = 0 .
$$
这种处理称为 σ–π 分离（σ–π separation）。线形分子如乙炔中，σ 与 π 分属 $D_{\infty\mathrm{h}}$ 的不同不可约表示，"σ""π"的名称本来就来自这些不可约表示的符号。Hückel 认为分子的 σ 骨架固定，π 电子在骨架上运动，分子的许多化学性质主要由 π 电子决定，于是只需求解 π 体系。

### 12.4.2. 三个近似

**定义 12.4.1（Hückel 分子轨道法）** 以共轭体系中每个原子垂直于分子平面的一个 p 轨道 $\phi_i$ 为基，在久期方程 (12.1) 中作如下近似的方法称为 **Hückel 分子轨道法**（HMO）：

1. 所有碳原子的轨道矩阵元（Coulomb 积分）相同：$H_{ii} = \alpha < 0$；
2. 相邻原子之间的共振积分相同，不相邻的为零：$H_{ij} = \beta < 0$（$i$、$j$ 相邻），$H_{ij} = 0$（其他）；
3. 忽略重叠积分：$S_{ij} = \delta_{ij}$。

第一个近似是合理的，因为 $\phi_i$ 都是 C 的 $2\mathrm{p}$ 轨道，环境相近。$\beta$ 是 HMO 中最重要的参数，它决定了能级的分裂。第三个近似其实相当粗糙（苯中相邻 C 的 $2\mathrm{p}_\pi$ 轨道 $S \approx 0.25$），但去掉它不会改变能级的相对顺序，只会使反键轨道比成键轨道升高得更多（[6.2.8](/6.2.8)）。在三个近似下久期方程化为普通的本征值问题 $H\boldsymbol{c} = E\boldsymbol{c}$，$H = \alpha I + \beta A$，$A$ 是分子 σ 骨架的邻接矩阵。

### 12.4.3. 乙烯

**例 12.4.1** 乙烯的久期行列式为

$$
\begin{vmatrix} \alpha - E & \beta \\ \beta & \alpha - E \end{vmatrix} = 0 .
$$
令 $x = (\alpha - E)/\beta$，化为 $\begin{vmatrix} x & 1 \\ 1 & x \end{vmatrix} = x^2 - 1 = 0$，$x = \pm1$，即 $E = \alpha \mp \beta$。代回久期方程 $xc_1 + c_2 = 0$ 得 $c_2 = \mp c_1$：

$$
E_+ = \alpha + \beta, \quad \psi_+ = \tfrac{1}{\sqrt2}(\phi_1 + \phi_2); \qquad E_- = \alpha - \beta, \quad \psi_- = \tfrac{1}{\sqrt2}(\phi_1 - \phi_2).
$$
两个 π 电子占据 $\psi_+$，π 体系的能量 $E_\pi = 2\alpha + 2\beta$。

:::

关于这个结果有几点说明：

- HMO 忽略了电子之间的排斥，π 体系的总能量就是占据轨道能量之和。
- 相对于两个孤立的 p 电子（$2\alpha$），一个 π 键带来 $2\beta$ 的稳定化能，这是下面讨论共轭效应与芳香性的参照。
- 乙烯属于 $D_{2\mathrm{h}}$，没有二维不可约表示，严格说其轨道应标记为 $b_{3\mathrm{u}}$、$b_{2\mathrm{g}}$（取决于坐标轴的选取），"π"是借用双原子分子的名称。
- 固体物理中的**紧束缚模型**与 HMO 本质上相同，用于计算周期性体系的能带（[6.2.19](/6.2.19)）。Hoffmann 把 HMO 推广到包含 σ 体系的所有价电子，发展了推广 Hückel 方法（EHMO），并以此为 **Woodward–Hoffmann 规则**提供了计算基础。

## 12.5. 丁二烯的 π 体系与共轭效应

### 12.5.1. 用对称性分块求解

**例 12.5.1** 顺-丁二烯（s-cis 构象）属于 $C_{2\mathrm{v}}$。取分子平面为 $xz$ 面、$z$ 轴为 $C_2$ 轴，碳原子依次编号 $1, 2, 3, 4$。四个 $\mathrm{p}_y$ 轨道在 $C_2$ 下两两交换，在 $\sigma_{\mathrm{v}}(xz)$（分子平面）下都原地变号，在 $\sigma_{\mathrm{v}}'(yz)$ 下两两交换：

| $C_{2\mathrm{v}}$ | $E$ | $C_2$ | $\sigma_{\mathrm{v}}(xz)$ | $\sigma_{\mathrm{v}}'(yz)$ |
|---|---|---|---|---|
| $\Gamma_\pi$ | $4$ | $0$ | $-4$ | $0$ |

$$
a_{A_1} = \tfrac14(4 - 4) = 0, \quad a_{A_2} = \tfrac14(4 + 4) = 2, \quad a_{B_1} = \tfrac14(4 - 4) = 0, \quad a_{B_2} = \tfrac14(4 + 4) = 2 ,
$$
$\Gamma_\pi = 2A_2 + 2B_2$。投影算符作用于 $\phi_1$、$\phi_2$（$C_2\phi_1 = -\phi_4$，$\sigma_{\mathrm{v}}\phi_1 = -\phi_1$，$\sigma_{\mathrm{v}}'\phi_1 = \phi_4$）：

$$
\hat{p}^{A_2}\phi_1 = \tfrac14\big(\phi_1 - \phi_4 + \phi_1 - \phi_4\big) = \tfrac12(\phi_1 - \phi_4), \qquad \hat{p}^{B_2}\phi_1 = \tfrac12(\phi_1 + \phi_4),
$$
同理 $\hat{p}^{A_2}\phi_2 = \frac12(\phi_2 - \phi_3)$，$\hat{p}^{B_2}\phi_2 = \frac12(\phi_2 + \phi_3)$。归一化的 SALC 为

$$
A_2:\ \phi'_1 = \tfrac{1}{\sqrt2}(\phi_1 - \phi_4),\ \phi'_2 = \tfrac{1}{\sqrt2}(\phi_2 - \phi_3); \qquad B_2:\ \phi''_1 = \tfrac{1}{\sqrt2}(\phi_1 + \phi_4),\ \phi''_2 = \tfrac{1}{\sqrt2}(\phi_2 + \phi_3).
$$

$A_2$ 块：$H_{11} = \frac12(\alpha + \alpha) = \alpha$，$H_{22} = \frac12(\alpha - 2\beta + \alpha) = \alpha - \beta$（$\phi_2$ 与 $\phi_3$ 相邻），$H_{12} = \frac12(\beta + \beta) = \beta$。久期行列式

$$
\begin{vmatrix} x & 1 \\ 1 & x - 1 \end{vmatrix} = x^2 - x - 1 = 0, \qquad x = \frac{1 \pm \sqrt5}{2} = 1.618,\ -0.618 .
$$
$B_2$ 块：$H_{22} = \alpha + \beta$，久期行列式 $x^2 + x - 1 = 0$，$x = \frac{-1 \pm \sqrt5}{2} = 0.618,\ -1.618$。由 $xc_1 + c_2 = 0$ 求出系数并归一化，四个分子轨道按能量从低到高为

| 轨道 | 对称性 | 能量 | 系数 $(c_1, c_2, c_3, c_4)$ | 节面数 |
|---|---|---|---|---|
| $\psi_1$ | $b_2$ | $\alpha + 1.618\beta$ | $(0.372, 0.602, 0.602, 0.372)$ | 0 |
| $\psi_2$ | $a_2$ | $\alpha + 0.618\beta$ | $(0.602, 0.372, -0.372, -0.602)$ | 1 |
| $\psi_3$ | $b_2$ | $\alpha - 0.618\beta$ | $(0.602, -0.372, -0.372, 0.602)$ | 2 |
| $\psi_4$ | $a_2$ | $\alpha - 1.618\beta$ | $(0.372, -0.602, 0.602, -0.372)$ | 3 |

（这里的节面指 π 轨道沿碳链变号的次数，不计分子平面本身。）

:::

这些结果与 [6.5.2](/6.5.2#sec-2.2.3) 中链状多烯的一般公式 $x_k = 2\cos\frac{k\pi}{n + 1}$ 一致。群论把 $4 \times 4$ 的问题化成两个 $2 \times 2$，并且从一开始就保证了每个轨道对 $C_2$ 对称或反对称。

![丁二烯（左，HMO 的结果与构象无关，画成锯齿形）与苯（右）的 Hückel π 分子轨道。纵轴为 $(E - \alpha)/\lvert\beta\rvert$（$\beta < 0$），成键轨道在下；每个轨道画在分子骨架上，圆的面积正比于系数的平方，颜色表示正负号。能量越高，相邻原子间变号的次数越多（节点定理）；苯的 $e_{1\mathrm{g}}$、$e_{2\mathrm{u}}$ 各为二重简并](./plots/huckel-mos.py)

### 12.5.2. 节点与共轭效应

丁二烯的分子轨道能量随节面数增加而升高，这与一维箱中粒子的波函数相同（[6.2.2](/6.2.2)），称为节点定理：在同一体系中，波函数的节点越多，能量越高。

4 个 π 电子填入 $\psi_1$、$\psi_2$：

$$
E_\pi = 2(\alpha + 1.618\beta) + 2(\alpha + 0.618\beta) = 4\alpha + 4.472\beta .
$$
若看作两个孤立的 π 键，能量为 $4\alpha + 2 \times 2\beta = 4\alpha + 4\beta$。丁二烯多出的稳定化能 $\Delta E = 0.472\beta$ 就是**离域能**（共轭能），它定量地表示了**共轭效应**：形成**离域 π 键**带来额外的稳定化。取 $\beta \approx -0.8\,\mathrm{eV}$（由紫外光谱或热化学数据拟合，不同性质给出的 $\beta$ 相差较大），$\Delta E \approx 0.4\,\mathrm{eV}$。

### 12.5.3. 例子：异核三原子簇

HMO 的思路不限于碳的 π 体系。只要选好基组并定义参数，就可以用同样的方法定性讨论其他分子。

**例 12.5.2** 用 Hückel 型方法讨论 $\ce{AuAg2}$ 的电子结构，基组只取 Au 的 $6\mathrm{s}$（$\phi_1$）与两个 Ag 的 $5\mathrm{s}$（$\phi_2$、$\phi_3$）。分子为等腰三角形，属于 $C_{2\mathrm{v}}$，Au 在 $C_2$ 轴上，分子在 $xz$ 平面内。三个 s 轨道的特征标为 $\Gamma = (3, 1, 3, 1)$，约化得 $\Gamma = 2A_1 + B_1$。投影算符给出 SALC：$A_1$ 为 $\phi_1$ 与 $\frac{1}{\sqrt2}(\phi_2 + \phi_3)$，$B_1$ 为 $\frac{1}{\sqrt2}(\phi_2 - \phi_3)$。定义参数

$$
\alpha_{\mathrm{Au}} = H_{11}, \quad \alpha_{\mathrm{Ag}} = H_{22} = H_{33}, \quad \beta_{\mathrm{AuAg}} = H_{12} = H_{13}, \quad \beta_{\mathrm{AgAg}} = H_{23} .
$$
$B_1$ 的 SALC 本身就是分子轨道，能量为 $E(b_1) = \frac12(2\alpha_{\mathrm{Ag}} - 2\beta_{\mathrm{AgAg}}) = \alpha_{\mathrm{Ag}} - \beta_{\mathrm{AgAg}}$。$A_1$ 块的久期行列式为

$$
\begin{vmatrix} \alpha_{\mathrm{Au}} - E & \sqrt2\,\beta_{\mathrm{AuAg}} \\ \sqrt2\,\beta_{\mathrm{AuAg}} & \alpha_{\mathrm{Ag}} + \beta_{\mathrm{AgAg}} - E \end{vmatrix} = 0 .
$$
先作粗略近似 $\alpha_{\mathrm{Au}} = \alpha_{\mathrm{Ag}} \equiv \alpha$、$\beta_{\mathrm{AuAg}} = \beta_{\mathrm{AgAg}} \equiv \beta$：令 $x = (\alpha - E)/\beta$，得 $x(x + 1) - 2 = 0$，$x = -2, 1$，即 $E = \alpha + 2\beta$ 与 $\alpha - \beta$。后者与 $E(b_1)$ 简并，因为这个近似实际上把分子变成了正三角形（$D_{3\mathrm{h}}$），$a_1$ 与 $b_1$ 合成 $D_{3\mathrm{h}}$ 的二维 $e'$。

实际上两种原子不同，$C_{2\mathrm{v}}$ 中 $e'$ 分裂为 $2a_1$ 与 $1b_1$。在简并点作一阶微扰（$2a_1$ 的系数为 $c_1^2 = \frac23$，$c_1c_2 = -\frac{\sqrt2}{3}$），记 $\delta = \alpha_{\mathrm{Au}} - \alpha_{\mathrm{Ag}}$、$\Delta = \beta_{\mathrm{AuAg}} - \beta_{\mathrm{AgAg}}$，

$$
E(2a_1) - E(1b_1) \approx \tfrac23\,\delta - \tfrac43\,\Delta .
$$
二者的次序取决于参数：若 $2a_1$ 较高，3 个价电子的基组态为 $(1a_1)^2(1b_1)^1$，基态 $^2B_1$；反之为 $^2A_1$。无论哪种情况，正离子 $[\ce{AuAg2}]^+$ 只有 2 个价电子，填满 $1a_1$，基态为 $^1A_1$。给定参数的具体数值后，久期方程可以直接数值求解。

:::

## 12.6. 苯的 π 体系与芳香性

### 12.6.1. 求解

**例 12.6.1** 苯属于 $D_{6\mathrm{h}}$（$h = 24$）。6 个 $\mathrm{p}_z$ 轨道（$z$ 轴为 $C_6$ 轴）的特征标为

| $D_{6\mathrm{h}}$ | $E$ | $2C_6$ | $2C_3$ | $C_2$ | $3C_2'$ | $3C_2''$ | $i$ | $2S_3$ | $2S_6$ | $\sigma_{\mathrm{h}}$ | $3\sigma_{\mathrm{d}}$ | $3\sigma_{\mathrm{v}}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\Gamma_\pi$ | $6$ | $0$ | $0$ | $0$ | $-2$ | $0$ | $0$ | $0$ | $0$ | $-6$ | $0$ | $2$ |

（$C_2'$ 与 $\sigma_{\mathrm{v}}$ 通过两个相对的碳原子。）只有 $E$、$C_2'$、$\sigma_{\mathrm{h}}$、$\sigma_{\mathrm{v}}$ 四列不为零，约化时只需看这四列，例如

$$
a_{A_{2\mathrm{u}}} = \tfrac{1}{24}\big[6 + 3(-1)(-2) + (-1)(-6) + 3(1)(2)\big] = 1, \qquad a_{E_{1\mathrm{g}}} = \tfrac{1}{24}\big[12 + 0 + (-2)(-6) + 0\big] = 1 ,
$$
最终 $\Gamma_\pi = A_{2\mathrm{u}} + B_{2\mathrm{g}} + E_{1\mathrm{g}} + E_{2\mathrm{u}}$。

构造 SALC 时改用纯旋转子群 $C_6$，令 $\hat{C}_6\phi_k = \phi_{k+1}$（下标模 6）。$A_{2\mathrm{u}}$ 与 $B_{2\mathrm{g}}$ 分别对应 $C_6$ 的 $A$ 与 $B$：

$$
\psi_1 = \tfrac{1}{\sqrt6}(\phi_1 + \phi_2 + \phi_3 + \phi_4 + \phi_5 + \phi_6), \qquad \psi_6 = \tfrac{1}{\sqrt6}(\phi_1 - \phi_2 + \phi_3 - \phi_4 + \phi_5 - \phi_6),
$$
能量为 $E_1 = \langle\psi_1\vert\hat{H}\vert\psi_1\rangle = \alpha + 2\beta$，$E_6 = \alpha - 2\beta$。$C_6$ 的 $E_1$ 由一对互为复共轭的一维表示组成，特征标含 $\varepsilon = \mathrm{e}^{2\pi\mathrm{i}/6}$；把两者相加，得到实的特征标 $(2, 1, -1, -2, -1, 1)$（依次对应 $E, C_6, C_3, C_2, C_3^2, C_6^5$），用它投影：

$$
\hat{p}^{E_1}\phi_1 = \tfrac{1}{6}\big(2\phi_1 + \phi_2 - \phi_3 - 2\phi_4 - \phi_5 + \phi_6\big), \qquad \hat{p}^{E_1}\phi_2 = \tfrac{1}{6}\big(\phi_1 + 2\phi_2 + \phi_3 - \phi_4 - 2\phi_5 - \phi_6\big).
$$
二者不正交；由第二个减去它在第一个上的投影，得到 $\phi_2 + \phi_3 - \phi_5 - \phi_6$。$E_{2\mathrm{u}}$ 同样处理。这两对 SALC 之间的 $H_{ij}$ 为零，$2 \times 2$ 的块已经是对角的，不需要再解久期方程：

| 轨道 | 对称性 | 能量 | 分子轨道 |
|---|---|---|---|
| $\psi_1$ | $a_{2\mathrm{u}}$ | $\alpha + 2\beta$ | $\frac{1}{\sqrt6}(\phi_1 + \phi_2 + \phi_3 + \phi_4 + \phi_5 + \phi_6)$ |
| $\psi_2, \psi_3$ | $e_{1\mathrm{g}}$ | $\alpha + \beta$ | $\frac{1}{\sqrt{12}}(2\phi_1 + \phi_2 - \phi_3 - 2\phi_4 - \phi_5 + \phi_6)$，$\frac12(\phi_2 + \phi_3 - \phi_5 - \phi_6)$ |
| $\psi_4, \psi_5$ | $e_{2\mathrm{u}}$ | $\alpha - \beta$ | $\frac{1}{\sqrt{12}}(2\phi_1 - \phi_2 - \phi_3 + 2\phi_4 - \phi_5 - \phi_6)$，$\frac12(\phi_2 - \phi_3 + \phi_5 - \phi_6)$ |
| $\psi_6$ | $b_{2\mathrm{g}}$ | $\alpha - 2\beta$ | $\frac{1}{\sqrt6}(\phi_1 - \phi_2 + \phi_3 - \phi_4 + \phi_5 - \phi_6)$ |

:::

能级同样遵守节点定理：$a_{2\mathrm{u}}$ 沿环不变号，$e_{1\mathrm{g}}$ 有一个节面，$e_{2\mathrm{u}}$ 有两个，$b_{2\mathrm{g}}$ 有三个。这与 [6.5.2](/6.5.2#eq-2.3) 中环状多烯的一般公式 $x_k = 2\cos\frac{2\pi k}{n}$ 一致；从这里也能看出为什么环状共轭体系的能级除最低（与 $n$ 为偶数时的最高）外都是二重简并的：$C_n$ 中波矢为 $\pm k$ 的两个一维表示互为复共轭，能量相同。

### 12.6.2. 芳香性与 Hückel 规则

6 个 π 电子填入 $a_{2\mathrm{u}}$ 与 $e_{1\mathrm{g}}$：

$$
E_\pi = 2(\alpha + 2\beta) + 4(\alpha + \beta) = 6\alpha + 8\beta .
$$
三个孤立 π 键的能量为 $6\alpha + 6\beta$，所以苯的离域能 $\Delta E = 2\beta$。若按丁二烯的共轭效应估计，三对相邻 π 键各贡献 $0.472\beta$，共 $1.416\beta$，仍明显小于 $2\beta$；开链的己三烯的离域能也只有 $0.988\beta$。苯的 π 体系这种比共轭多烯大得多的额外稳定性，就是**芳香性**（名称来自苯的衍生物特有的气味；判据与化学后果见 [6.5.13](/6.5.13)）。

由 HMO 得到的 **Hückel 规则**：平面（或接近平面）、单环、连续共轭的体系，π 电子数为 $4n + 2$（$n = 0, 1, 2, \dots$）时具有芳香性。它来自环状共轭体系共同的能级结构：最低是一个非简并的 $a$ 轨道，往上是一系列二重简并的 $e$ 轨道。π 电子数为 $4n + 2$ 时恰好填满 $a$ 与 $n$ 组 $e$ 轨道，形成闭壳层；电子数为 $4n$ 时，最后两个电子分占一对简并轨道（按 Hund 规则自旋平行），体系是双自由基，而且离域能很小或为零，具有**反芳香性**（如平面的环丁二烯，[6.5.13](/6.5.13)）。

芳香性的概念一直在被推广：σ 芳香性、δ 芳香性（过渡金属簇）、球芳香性（富勒烯的 $2(N + 1)^2$ 规则）、Möbius 芳香性（扭转一次的环，$4n$ 规则）、全金属芳香性（如 $\ce{Al4^2-}$）、激发态芳香性（Baird 规则：最低三重态中 $4n$ 芳香、$4n + 2$ 反芳香）等。在具有立方对称性的团簇中还提出了"立方芳香性"：能级为一个 $a$ 加若干组三重简并的 $t$，相应的规则变为 $6n + 2$。这些推广的共同点是：一组离域轨道的简并结构决定了哪些电子数给出特别稳定的闭壳层。

## 小结

- LCAO-MO 与群论（算法 12.1.1）：点群 → 基组的特征标 → 约化公式 → 投影算符构造 SALC → 分块解久期方程 → 填电子、定光谱项。
  - $\ce{H2O}$：$3A_1 + 2B_1 + B_2$，价层占据轨道 $2a_1 < 1b_1 < 3a_1 < 1b_2$（$1b_2$ 为非键的 O $2\mathrm{p}_y$），基态 $^1A_1$。
  - $\ce{NH3}$：价层占据 $2a_1$、$1e$、$3a_1$（孤对，HOMO）；$\ce{CH4}$：H 的 SALC 为 $A_1 + T_2$，占据 $(2a_1)^2(1t_2)^6$。
  - 光电子能谱的峰数与简并度支持正则分子轨道的图像，而不是等价的定域键。
- 正则与定域轨道（定义 12.2.1）：占据轨道之间的幺正变换不改变 Slater 行列式，定域轨道与正则轨道描述同一状态。

  | 方法 | 依据 | 给出 | 特点 |
  |---|---|---|---|
  | Mulliken 布居（定义 12.2.2） | LCAO 系数与重叠 | 原子电荷、键重叠布居 | 简单；强烈依赖基组 |
  | NBO（定义 12.2.4） | 一阶约化密度矩阵（定义 12.2.3）分块对角化 | NAO 电荷、键与孤对、自然 Lewis 结构 | 对基组不敏感；化学图像清楚 |
  | QTAIM（定义 12.2.5） | 电子密度的拓扑 | Bader 电荷、键径与键临界点 | 不依赖基组；适用于周期性体系 |

- **杂化轨道**：成键能力 $f = \sqrt{a} + \sqrt{3(1 - a)}$；正交性决定键角，$\cos\theta = -\sqrt{a_ka_l/[(1 - a_k)(1 - a_l)]}$（定理 12.3.1），等性时 $-a/(1 - a)$；$\ce{NH3}$ 成键轨道 $a = 0.23$、孤对 $a' = 0.31$。杂化轨道是一种定域轨道。
- **Hückel 方法**（定义 12.4.1）：σ–π 分离；$H_{ii} = \alpha$，相邻 $H_{ij} = \beta$，$S_{ij} = \delta_{ij}$；$x = (\alpha - E)/\beta$。

  | 体系 | π 能级（$E = \alpha + x\beta$ 中的 $x$） | $E_\pi$ | 离域能 |
  |---|---|---|---|
  | 乙烯 | $1, -1$ | $2\alpha + 2\beta$ | $0$（参照） |
  | 丁二烯 | $1.618, 0.618, -0.618, -1.618$ | $4\alpha + 4.472\beta$ | $0.472\beta$ |
  | 苯 | $2, 1, 1, -1, -1, -2$ | $6\alpha + 8\beta$ | $2\beta$ |

- 能量随节面数增加而升高（节点定理）；环状共轭体系能级为一个 $a$ 加一系列二重简并的 $e$，$4n + 2$ 个 π 电子形成闭壳层（Hückel 规则）。

## 思考题

1. 例 12.1.1 中为什么 $\ce{H2O}$ 的 $1b_2$ 轨道能量不等于自由 O 原子的 $2\mathrm{p}$ 轨道能？由光电子能谱判断，二者哪个更高？

   **答** $\alpha_{2\mathrm{p}_y} = \langle\phi_{2\mathrm{p}_y}\vert\hat{H}\vert\phi_{2\mathrm{p}_y}\rangle$ 中的 $\hat{H}$ 是分子中的单电子有效哈密顿算符，它与自由原子的不同有两方面：两个 H 核的吸引使能量降低；O 在分子中带部分负电荷，电子间排斥增大，使能量升高。$1b_2$ 的电离能（$12.6\,\mathrm{eV}$）低于 O 原子的第一电离能（$13.6\,\mathrm{eV}$），说明后一效应占优，$1b_2$ 的轨道能比自由 O 的 $2\mathrm{p}$ 略高。所以 $1b_2$ "非键"只是说它不与 H 的轨道混合，其能量仍受分子环境影响。

2. 用群论说明 $\ce{BH3}$（平面，$D_{3\mathrm{h}}$）中 B 的哪些价轨道能与三个 H 的 $1\mathrm{s}$ 组合，哪个是空的非键轨道。

   **答** 三个 H $1\mathrm{s}$ 的特征标：$E$ 下 3，$C_3$ 下 0，$C_2$ 下 1，$\sigma_{\mathrm{h}}$ 下 3，$S_3$ 下 0，$\sigma_{\mathrm{v}}$ 下 1，约化得 $A_1' + E'$。B 的 $2\mathrm{s}$ 属于 $A_1'$，$(2\mathrm{p}_x, 2\mathrm{p}_y)$ 属于 $E'$，$2\mathrm{p}_z$ 属于 $A_2''$。所以 $2\mathrm{s}$ 与 $a_1'$ 组合、$2\mathrm{p}_x, 2\mathrm{p}_y$ 与 $e'$ 组合，形成 $1a_1'$ 与 $1e'$ 成键轨道，容纳 6 个价电子；$2\mathrm{p}_z$ 找不到对称性匹配的 H 组合，成为空的非键轨道（LUMO），这正是 $\ce{BH3}$ 作为 Lewis 酸的轨道基础。

3. 证明在 Mulliken 布居分析中，所有轨道布居 $P_i$ 之和等于电子总数。

   **答** $\sum_iP_i = \sum_kN_k\big(\sum_ic_{ki}^2 + \sum_i\sum_{j \ne i}c_{ki}c_{kj}S_{ij}\big) = \sum_kN_k\sum_{i,j}c_{ki}c_{kj}S_{ij} = \sum_kN_k\langle\psi_k\vert\psi_k\rangle = \sum_kN_k$，用到 $S_{ii} = 1$ 与 $\psi_k$ 的归一化。

4. 用定理 12.3.1 求 $\ce{H2O}$（$\angle\mathrm{HOH} = 104.5^\circ$）中 O 的成键杂化轨道的 s 成分。假设两个孤对轨道等价，它们的 s 成分是多少？两个孤对之间的夹角是多少？

   **答** $\cos 104.5^\circ = -0.2504 = -a/(1 - a)$，$a = 0.200$。两个孤对共享剩余的 s 成分 $1 - 2 \times 0.200 = 0.600$，各为 $a' = 0.300$；夹角 $\cos\theta' = -0.3/0.7 = -0.429$，$\theta' = 115.4^\circ$。注意 NBO 分析（12.2.3 节）给出的两个孤对并不等价，这只是价键模型中的一种选择；两种描述由占据轨道的幺正变换联系，总波函数相同。

5. 用 HMO 求烯丙基（$\ce{CH2=CH-CH2}$，三个碳）的 π 能级，并比较正离子、自由基、负离子的离域能。

   **答** 久期行列式 $\begin{vmatrix} x & 1 & 0 \\ 1 & x & 1 \\ 0 & 1 & x \end{vmatrix} = x^3 - 2x = 0$，$x = -\sqrt2, 0, \sqrt2$，即 $E = \alpha + \sqrt2\beta$、$\alpha$、$\alpha - \sqrt2\beta$。中间的是非键轨道，系数 $\frac{1}{\sqrt2}(1, 0, -1)$。正离子（2 个 π 电子）$E_\pi = 2\alpha + 2.828\beta$，与一个孤立 π 键加一个空 p 轨道（$2\alpha + 2\beta$）比较，离域能 $0.828\beta$；自由基与负离子多出的电子进入非键轨道，能量为 $\alpha$，参照结构也多一个 $\alpha$，离域能同为 $0.828\beta$（HMO 忽略电子排斥，因而给出相同的值）。

6. 平面正方形的环丁二烯按 HMO 有哪些 π 能级？为什么按 Hund 规则它的基态是三重态？实际的环丁二烯为什么是长方形的？

   **答** 由 $x_k = 2\cos(2\pi k/4)$：$x = 2, 0, 0, -2$，即 $\alpha + 2\beta$、$\alpha$（二重简并）、$\alpha - 2\beta$。4 个电子中两个填入最低轨道，另两个分占两个简并的非键轨道，按 Hund 规则自旋平行，为三重态双自由基；$E_\pi = 4\alpha + 4\beta$，离域能为零。正方形构型的电子态轨道简并，这是 **Jahn–Teller 效应**的情形（[6.2.13](/6.2.13)）：畸变为长方形后两个非键轨道分裂，两个电子配对进入较低的一个，能量降低，所以真实分子是单重态的长方形结构，键长交替。

7. 在例 12.5.2 中，若 Au 的 $6\mathrm{s}$ 能量低于 Ag 的 $5\mathrm{s}$（$\delta < 0$），而两种 $\beta$ 相同，$\ce{AuAg2}$ 的基态光谱项是什么？用 numpy 取 $\alpha_{\mathrm{Ag}} = 0$、$\beta = -1$、$\delta = -0.5$（单位任意）验证。

   **答** 由 $E(2a_1) - E(1b_1) \approx \frac23\delta < 0$，$2a_1$ 低于 $1b_1$，3 个价电子为 $(1a_1)^2(2a_1)^1$，基态 $^2A_1$。数值上 `numpy.linalg.eigvalsh([[-0.5, -1.414], [-1.414, -1]])` 给出 $-2.19$ 与 $0.69$，而 $E(b_1) = 1$，确实 $E(2a_1) = 0.69 < 1$。实际分子中 $\beta_{\mathrm{AuAg}}$ 与 $\beta_{\mathrm{AgAg}}$ 也不同，次序还要看几何构型。
