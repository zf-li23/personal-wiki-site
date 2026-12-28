---
title: 氢分子离子与价键理论
---

从本章起，研究对象从原子转向分子。化学成键是化学的核心问题：原子为什么能结合成分子（合成），化学反应中原子又为什么会重新组合（转化）。回答这些问题需要分子的电子结构，而它的第一步是把原子核与电子的运动分开，这就是 Born–Oppenheimer 近似（7.1），它给出了**势能曲线**与**势能面**的概念，是后面分子光谱、统计热力学与反应动力学的共同起点。在这一近似下，只有一个电子的 $\ce{H2+}$ 可以精确求解（7.2），它的成键轨道与反键轨道是理解所有分子的轨道图像；我们借它讨论一个看似简单、实则微妙的问题：化学键的能量降低究竟来自哪里（7.3）。描述多电子分子的电子结构有两种互补的语言：**价键理论**与**分子轨道理论**。本章用价键理论处理 $\ce{H2}$（7.4），由此引出共振的概念（7.5）与现代价键理论（7.6）；分子轨道理论与双原子分子见 [6.2.8](/6.2.8)。[6.1.3](/6.1.3) 已经给出了两种理论的定性图像，本章与下一章补上量子力学的推导。所用的数学工具是 [6.2.3](/6.2.3) 的线性变分法与久期方程，以及 [6.2.4](/6.2.4)、[6.2.5](/6.2.5) 中两电子体系的自旋函数与交换对称性。

## 7.1. Born–Oppenheimer 近似

### 7.1.1. 分子的哈密顿算符

$\ce{H2+}$ 是最简单的分子：两个质子 A、B 与一个电子。记两个质子的位置为 $\boldsymbol{R}_{\mathrm{A}}$、$\boldsymbol{R}_{\mathrm{B}}$，电子到两核的距离为 $r_{\mathrm{A}}$、$r_{\mathrm{B}}$，核间距为 $R$，它的**哈密顿量**是

$$
\hat{H} = -\frac{\hbar^2}{2m_{\mathrm{p}}}\nabla_{\mathrm{A}}^2 - \frac{\hbar^2}{2m_{\mathrm{p}}}\nabla_{\mathrm{B}}^2 - \frac{\hbar^2}{2m_{\mathrm{e}}}\nabla^2 - \frac{e^2}{4\pi\varepsilon_0 r_{\mathrm{A}}} - \frac{e^2}{4\pi\varepsilon_0 r_{\mathrm{B}}} + \frac{e^2}{4\pi\varepsilon_0 R},
$$
其中 $\nabla_{\mathrm{A}}^2$、$\nabla_{\mathrm{B}}^2$ 是对两个质子坐标的 Laplace 算子。这是一个三体问题，不能解析求解。但其中两个粒子是质子，质量是电子的 $m_{\mathrm{p}}/m_{\mathrm{e}} \approx 1836$ 倍，这一质量差别使我们可以把核的运动与电子的运动分开处理。

一般分子含电子 $i, j, \dots$ 与核 $N$（核电荷数 $Z_N$、质量 $M_N$），哈密顿量可以写成

$$
\hat{H} = \hat{T}_{\mathrm{N}} + \hat{T}_{\mathrm{e}} + \hat{V}, \qquad
\hat{T}_{\mathrm{N}} = -\sum_N \frac{\hbar^2}{2M_N}\nabla_N^2, \quad
\hat{T}_{\mathrm{e}} = -\sum_i \frac{\hbar^2}{2m_{\mathrm{e}}}\nabla_i^2,
$$
$\hat{V}$ 是全部 Coulomb 作用：核与电子之间的吸引、电子之间的排斥、核之间的排斥。

### 7.1.2. 核运动与电子运动的分离

**定义 7.1.1（Born–Oppenheimer 近似）** 电子比原子核轻得多、运动快得多，核的位置一改变，电子几乎立刻调整到相应的状态。因此可以先把原子核看作静止在位置 $\boldsymbol{R} = (\boldsymbol{R}_1, \boldsymbol{R}_2, \dots)$，求解电子在这些核的 Coulomb 场中的 Schrödinger 方程，得到以核坐标为参数的电子能量 $E_{\mathrm{e}}(\boldsymbol{R})$；再把 $E_{\mathrm{e}}(\boldsymbol{R})$ 作为核运动的势能，求解核的 Schrödinger 方程。这种近似称为 **Born–Oppenheimer 近似**（BO 近似）。

推导如下。把分子波函数写成乘积

$$
\Psi(\boldsymbol{r}, \boldsymbol{R}) = \psi(\boldsymbol{r}; \boldsymbol{R})\,\Phi(\boldsymbol{R}),
$$
其中 $\boldsymbol{r}$ 是全部电子坐标，$\psi(\boldsymbol{r}; \boldsymbol{R})$ 是以核坐标为参数的电子波函数，$\Phi(\boldsymbol{R})$ 是核波函数。$\hat{T}_{\mathrm{e}}$ 与 $\hat{V}$ 不含对 $\boldsymbol{R}$ 的微分，只作用于 $\psi$；$\hat{T}_{\mathrm{N}}$ 作用于乘积时，由乘积的求导法则

$$
\hat{T}_{\mathrm{N}}(\psi\Phi) = \psi\,\hat{T}_{\mathrm{N}}\Phi + W, \qquad
W = -\sum_N \frac{\hbar^2}{2M_N}\left(2\nabla_N\psi\cdot\nabla_N\Phi + \Phi\,\nabla_N^2\psi\right).
$$
$W$ 来自电子波函数随核坐标的变化，每一项都带有因子 $\hbar^2/M_N$。电子波函数随 $\boldsymbol{R}$ 变化的尺度与随 $\boldsymbol{r}$ 变化的尺度相近，所以含 $\nabla_N^2\psi$ 的一项与电子动能之比约为 $m_{\mathrm{e}}/M_N$；含 $\nabla_N\psi\cdot\nabla_N\Phi$ 的一项对实的、归一化的非简并电子态没有对角贡献（$\int\psi\nabla_N\psi\,\mathrm{d}\boldsymbol{r} = \frac{1}{2}\nabla_N\int\psi^2\,\mathrm{d}\boldsymbol{r} = 0$），只耦合不同的电子态。因此 $W$ 可以忽略。令 $W \approx 0$，Schrödinger 方程 $\hat{H}\Psi = E\Psi$ 分离为两个方程：

1. 电子 Schrödinger 方程（固定核坐标）：

   $$
   \left(\hat{T}_{\mathrm{e}} + \hat{V}\right)\psi_k(\boldsymbol{r}; \boldsymbol{R}) = E_k(\boldsymbol{R})\,\psi_k(\boldsymbol{r}; \boldsymbol{R}).
   $$
   电子能量 $E_k(\boldsymbol{R})$ 包括电子动能、电子与核的吸引、电子之间的排斥，以及该核构型下核之间的排斥（一个常数）。
2. 核 Schrödinger 方程：

   $$
   \left[\hat{T}_{\mathrm{N}} + E_k(\boldsymbol{R})\right]\Phi(\boldsymbol{R}) = E\,\Phi(\boldsymbol{R}).
   $$
   电子能量 $E_k(\boldsymbol{R})$ 在这里扮演核运动的势能，$E$ 是分子的总能量。分子的平动、转动、振动以及化学反应中的核运动，都由这个方程描述（[6.2.15](/6.2.15)、[6.2.16](/6.2.16)）。

$W$ 描述电子态之间由核运动引起的耦合，称为非绝热耦合（non-adiabatic coupling）。它把核运动与电子态 $k$ 联系起来：当两个电子态的能量 $E_k(\boldsymbol{R})$ 与 $E_{k'}(\boldsymbol{R})$ 相互接近时，非绝热耦合变大，核运动会引起电子态之间的跃迁，BO 近似失效。保留 $W$ 的对角部分（同一电子态内的修正）、只忽略不同电子态之间耦合的近似称为绝热近似，BO 近似常被不严格地称作绝热近似。基态分子在平衡结构附近，电子激发能远大于振动能量，BO 近似非常好；它的失效主要出现在电子激发态，例如两个势能面交叉的锥形交叉附近，这是光化学中无辐射跃迁（**内转换**，[6.3.17](/6.3.17)）的通道。

### 7.1.3. 原子单位制下的电子哈密顿算符

用原子单位制（[6.2.1](/6.2.1)：$\hbar = m_{\mathrm{e}} = e = 4\pi\varepsilon_0 = 1$，长度单位 $a_0$，能量单位 $E_{\mathrm{h}}$），任意分子的电子哈密顿算符为

$$
\hat{H}_{\mathrm{e}} = -\frac{1}{2}\sum_i \nabla_i^2 - \sum_{i,N}\frac{Z_N}{\lvert\boldsymbol{r}_i - \boldsymbol{R}_N\rvert} + \sum_{i<j}\frac{1}{\lvert\boldsymbol{r}_i - \boldsymbol{r}_j\rvert} + \sum_{N<N'}\frac{Z_N Z_{N'}}{\lvert\boldsymbol{R}_N - \boldsymbol{R}_{N'}\rvert}.
\tag{7.1}
$$
最后一项在 BO 近似下只是常数，求解电子方程时可以先略去，得到电子能量后再加回。以后各章都只讨论电子方程，并把 $\hat{H}_{\mathrm{e}}$、$E_k$ 简写为 $\hat{H}$、$E$，常记 $r_{iN} = \lvert\boldsymbol{r}_i - \boldsymbol{R}_N\rvert$、$r_{ij} = \lvert\boldsymbol{r}_i - \boldsymbol{r}_j\rvert$、$R_{NN'} = \lvert\boldsymbol{R}_N - \boldsymbol{R}_{N'}\rvert$。

**例 7.1.1** 在 BO 近似与原子单位制下写出 $\ce{H2+}$ 与 $\ce{H2}$ 的电子哈密顿算符。

$\ce{H2+}$ 只有一个电子：

$$
\hat{H} = -\frac{1}{2}\nabla^2 - \frac{1}{r_{\mathrm{A}}} - \frac{1}{r_{\mathrm{B}}} + \frac{1}{R}.
$$

$\ce{H2}$ 有两个电子 1、2：

$$
\hat{H} = -\frac{1}{2}\nabla_1^2 - \frac{1}{2}\nabla_2^2 - \frac{1}{r_{\mathrm{A}1}} - \frac{1}{r_{\mathrm{B}1}} - \frac{1}{r_{\mathrm{A}2}} - \frac{1}{r_{\mathrm{B}2}} + \frac{1}{r_{12}} + \frac{1}{R}.
$$

:::

### 7.1.4. 势能曲线与势能面

对每个核构型求解电子方程，就得到电子能量作为核坐标的函数。

**定义 7.1.2（势能面）** BO 近似下，电子态 $k$ 的能量 $E_k(\boldsymbol{R})$（含核间排斥）作为核坐标的函数，在核坐标空间中构成的曲面（多原子分子是超曲面）称为该电子态的**势能面**（PES）。双原子分子只有一个核坐标 $R$，势能面退化为一条**势能曲线** $E_k(R)$。

$N$ 个原子的分子有 $3N$ 个核坐标，扣除整体平动与转动后，势能面是 $3N - 6$ 个内坐标（线形分子 $3N - 5$）的函数。势能面上的极小点是稳定的平衡结构，双原子分子势能曲线的最低点对应平衡键长 $R_{\mathrm{e}}$；连接两个极小点的最低能量路径经过鞍点，即反应的过渡态（[6.3.16](/6.3.16)）。势能面的概念完全建立在 BO 近似之上：没有核与电子运动的分离，就没有"核在其上运动的势能"。

## 7.2. 氢分子离子的分子轨道

### 7.2.1. 精确解

在 BO 近似下，$\ce{H2+}$ 是唯一能精确求解的分子。它的电子哈密顿算符（例 7.1.1）中，电子只受两个固定点电荷的吸引。采用以两核为焦点的椭球坐标

$$
\mu = \frac{r_{\mathrm{A}} + r_{\mathrm{B}}}{R}\ (1 \le \mu < \infty), \qquad
\nu = \frac{r_{\mathrm{A}} - r_{\mathrm{B}}}{R}\ (-1 \le \nu \le 1), \qquad \varphi,
$$
Schrödinger 方程可以用**分离变量法**化为 $\mu$、$\nu$、$\varphi$ 的三个常微分方程，数值上可以求得任意精度的解。$\ce{H2+}$ 在分子中的地位，与类氢原子在原子中的地位相同（[6.2.4](/6.2.4)）：

- 它的每个本征函数是一个单电子波函数，遍布整个分子，称为**分子轨道**；多电子分子的轨道图像就建立在它之上（[6.2.8](/6.2.8)）。
- 它的每个本征能量是 $R$ 的函数，各给出一条势能曲线。

分子轨道按对称性标记。绕键轴转动的角动量分量 $\lambda = 0, 1, 2, \dots$ 记为 σ、π、δ…；两核相同时，波函数对分子中心的反演或者不变（g，德文 gerade）或者变号（u，ungerade）；同一对称性中按能量从低到高编号。能量最低的两个态是 $1\sigma_{\mathrm{g}}$ 与 $1\sigma_{\mathrm{u}}$（由两个 H 1s 轨道的同相与反相组合演变而来，也记作 $\sigma_{1\mathrm{s}}$、$\sigma^*_{1\mathrm{s}}$）。这些对称性标记的严格含义来自群论（[6.2.9](/6.2.9)–[6.2.11](/6.2.11)），这里先当作标签。

### 7.2.2. 势能曲线

![H₂⁺ 的精确 BO 势能曲线：成键的 1σg 态在 R = 2.00 a₀ 处有极小，反键的 1σu 态单调下降、没有极小（能量零点取 H(1s) + H⁺）](./plots/h2plus-exact-curves.py)

两条曲线有共同的特征：$R \to 0$ 时核间排斥 $1/R$ 占主导，能量上升；$R \to \infty$ 时两条曲线汇合于解离产物，即一个基态氢原子与一个质子，通常取作能量零点。不同之处是：

- $1\sigma_{\mathrm{g}}$ 曲线在 $R_{\mathrm{e}} = 2.00\,a_0 = 106\,\mathrm{pm}$ 处有极小，阱深 $D_{\mathrm{e}} = 0.1026\,E_{\mathrm{h}} = 2.79\,\mathrm{eV}$。$\ce{H2+}$ 能稳定存在，一个电子就足以形成化学键。扣除振动零点能，计算的解离能 $D_0 = 2.65\,\mathrm{eV}$，与实验的键长 $106\,\mathrm{pm}$、解离能 $2.65\,\mathrm{eV}$ 完全一致。$1\sigma_{\mathrm{g}}$ 因此称为成键态。
- $1\sigma_{\mathrm{u}}$ 曲线的能量随 $R$ 减小单调升高，没有极小，不能成键，称为反键态。电子激发到 $1\sigma_{\mathrm{u}}$ 的 $\ce{H2+}$ 会解离（光解离）。

### 7.2.3. 分子轨道的形状

![H₂⁺ 的精确 1σg 与 1σu 轨道（R = 2 a₀）：左、中为 xz 平面上的等值线（蓝色为正、红色为负，1σu 在两核中垂面上有节面）；右为沿键轴的电子密度，与两个氢原子密度的平均值比较](./plots/h2plus-orbitals.py)

$1\sigma_{\mathrm{g}}$ 在两核之间相位相同，波函数在键区"连成一片"；$1\sigma_{\mathrm{u}}$ 在两核之间相位相反，中垂面是一个**节面**。所以在两核之间的成键区域，$1\sigma_{\mathrm{g}}$ 电子的概率密度比两个原子密度的平均值大，$1\sigma_{\mathrm{u}}$ 电子则小。由此得到化学成键的传统解释：聚集在成键区域的电子同时受到两个核的吸引，势能降低，所以能量低于解离体系。下一节说明，这个解释过于简略，并不正确。

## 7.3. 化学成键的驱动力

### 7.3.1. 静电图像的问题

电子–核吸引势 $V_{\mathrm{Ne}} = -\frac{1}{r_{\mathrm{A}}} - \frac{1}{r_{\mathrm{B}}}$ 在两个原子核附近趋于 $-\infty$，在两核之间的键区反而较高。对电子而言，势能最有利的位置是紧贴原子核，而不是键区。$1\sigma_{\mathrm{g}}$ 把一部分电子密度从核附近移到键区，单就这一点而言会使势能升高；$1\sigma_{\mathrm{u}}$ 把密度从键区推回核附近，反而使势能降低。分别计算两个态的势能期望值随 $R$ 的变化也证实了这一点：在核间距较大、成键刚开始的阶段，$1\sigma_{\mathrm{g}}$ 的势能高于解离体系（下图的红线）。所以"键区电子密度增加导致势能降低"不是成键的原因。

### 7.3.2. 动能的降低

动能期望值 $\langle\hat{T}\rangle = \frac{1}{2}\int\lvert\nabla\psi\rvert^2\,\mathrm{d}\tau$ 与波函数的梯度正相关：波函数越平缓，动能越低。在键区，两个 1s 轨道同相叠加后，$1\sigma_{\mathrm{g}}$ 比单个原子的 1s 轨道更平缓；反相叠加的 $1\sigma_{\mathrm{u}}$ 在节面两侧急剧变号，更陡峭。因此 $1\sigma_{\mathrm{g}}$ 降低了动能，$1\sigma_{\mathrm{u}}$ 升高了动能。这一图像（Hellmann 1933，Ruedenberg 1962）认为：电子在两核之间离域，波函数的相长干涉降低动能，这才是成键的驱动力，而这是一个纯粹的量子力学效应。

### 7.3.3. 位力定理的约束

上述动能图像遇到一个有力的反驳。对 Coulomb 体系，位力定理（[6.2.4](/6.2.4)）给出原子的 $\langle\hat{V}\rangle = -2\langle\hat{T}\rangle$；对 BO 近似下的分子，精确的电子本征态满足（Slater 1933）

$$
2\langle\hat{T}\rangle + \langle\hat{V}\rangle = -R\,\frac{\mathrm{d}E}{\mathrm{d}R},
\tag{7.2}
$$
其中 $\hat{V}$ 包括核间排斥。在平衡键长处 $\mathrm{d}E/\mathrm{d}R = 0$，于是分子与解离后的原子都满足 $E = -\langle\hat{T}\rangle = \langle\hat{V}\rangle/2$。成键使能量降低 $\Delta E = -D_{\mathrm{e}} < 0$，所以在 $R_{\mathrm{e}}$ 处

$$
\Delta\langle\hat{T}\rangle = -\Delta E = D_{\mathrm{e}} > 0, \qquad \Delta\langle\hat{V}\rangle = 2\Delta E = -2D_{\mathrm{e}} < 0 .
$$
平衡态的分子与解离的原子相比，动能反而升高、势能降低。对 $\ce{H2+}$，动能升高 $2.79\,\mathrm{eV}$，势能降低 $5.58\,\mathrm{eV}$。

由式 (7.2) 与 $E = \langle\hat{T}\rangle + \langle\hat{V}\rangle$，只要知道精确的势能曲线 $E(R)$，就能求出每个 $R$ 处的动能与势能：

$$
\langle\hat{T}\rangle = -E - R\frac{\mathrm{d}E}{\mathrm{d}R}, \qquad \langle\hat{V}\rangle = 2E + R\frac{\mathrm{d}E}{\mathrm{d}R}.
$$

![由精确势能曲线与位力定理算出的 H₂⁺（1σg）的能量分解：相对于 H(1s) + H⁺，核间距较大时动能降低、势能升高；核间距较小时动能升高、势能大幅降低](./plots/h2plus-virial.py)

图中可以看到成键的两个阶段：两核从远处接近时（$R \gtrsim 3\,a_0$），动能降低、势能升高，能量降低由动能驱动；接近平衡键长时，动能转为升高，势能大幅降低。这里的势能降低并不来自键区的电子聚集，而来自另一个效应：成键后，分子轨道在每个原子核附近比孤立原子的 1s 轨道收缩。收缩使电子更靠近原子核，势能显著降低，动能有所升高，按位力定理前者胜过后者。这一点可以用 LCAO 波函数直接验证：若让 1s 轨道的指数 $\zeta$ 作为变分参数（$\chi \propto \mathrm{e}^{-\zeta r}$），$\ce{H2+}$ 在平衡键长处的最优值是 $\zeta \approx 1.24 > 1$（[6.2.8](/6.2.8)）。$1\sigma_{\mathrm{u}}$ 则相反，核附近的波函数扩展，势能升高。

### 7.3.4. 现代的能量分解观点

于是有两种似乎矛盾的说法："成键来自动能的降低"与"平衡时动能升高、势能降低"。Ruedenberg 等人把成键过程分解为两步，调和了这两种说法：

1. 原子内收缩：每个原子的轨道先收缩，$\phi \to \phi'$。这一步单独看使能量升高（孤立原子的 1s 轨道已经是最优的），其中动能升高、势能降低。
2. 原子间离域：收缩后的原子轨道组合成分子轨道 $\phi'_{\mathrm{A}} + \phi'_{\mathrm{B}}$，电子在两核之间离域，相长干涉降低动能。

第二步的动能降低是唯一使能量降低的步骤，是成键的驱动力。离域使键区的动能降低，抵消了收缩所需付出的动能，轨道因此能够收缩以换取更低的势能；最终的能量分配满足位力定理。量子化学计算的定量分析（Bacskay, Nordholm, Ruedenberg, *J. Phys. Chem. A* 2018, 122, 7880）对 $\ce{H2+}$、$\ce{H2}$ 及第二周期双原子分子都支持这一结论：共价键的驱动力是电子在原子间离域所导致的动能降低。这仍是化学键理论中有讨论的问题，但可以确定的是，经典的静电图像不足以解释化学键，成键本质上是量子力学效应。

## 7.4. 价键理论：H₂ 的 Heitler–London 处理

### 7.4.1. 基函数与久期行列式

1916 年 Lewis 在 "The Atom and the Molecule" 中提出共用电子对与八电子规则，奠定了**Lewis 结构式**与经典价键理论的基础（[6.1.3](/6.1.3)）。1927 年 Heitler 与 London 首次用量子力学处理 $\ce{H2}$ 分子并取得成功，开创了价键理论。

$\ce{H2}$ 的电子哈密顿算符见例 7.1.1。当 $R \to \infty$ 时，体系是两个独立的氢原子，两个电子各属一个质子，有两个能量相同的波函数（$\chi_{\mathrm{A}}$、$\chi_{\mathrm{B}}$ 是两个原子的 1s 轨道）：

$$
\varphi_1 = \chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2), \qquad \varphi_2 = \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2).
$$
两个电子不可区分，$\varphi_1$ 与 $\varphi_2$ 没有理由偏向哪一个。对成键的 $\ce{H2}$，取它们的线性组合作为试探函数（暂时只考虑空间部分，自旋放到 7.4.2）：

$$
\psi(1, 2) = c_1\varphi_1 + c_2\varphi_2 .
$$
按线性变分法（[6.2.3](/6.2.3)），系数由久期方程决定，它有非零解的条件是久期行列式为零：

$$
\begin{vmatrix} H_{11} - ES_{11} & H_{12} - ES_{12} \\ H_{21} - ES_{21} & H_{22} - ES_{22} \end{vmatrix} = 0,
\qquad H_{ij} = \int\varphi_i\hat{H}\varphi_j\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2, \quad S_{ij} = \int\varphi_i\varphi_j\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2 .
$$
$H_{ij}$ 是哈密顿算符在基 $\{\varphi_1, \varphi_2\}$ 下的矩阵元，$S_{ij}$ 是基函数的重叠矩阵元。

两个原子核相同，交换两个电子的标号不改变 $\hat{H}$，所以 $H_{11} = H_{22}$；$\hat{H}$ 是厄米的、函数是实的，所以 $H_{12} = H_{21}$。两者都是负数。$\chi_{\mathrm{A}}$、$\chi_{\mathrm{B}}$ 归一化，所以 $S_{11} = S_{22} = 1$，而

$$
S_{12} = \int\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(1)\,\mathrm{d}\tau_1\int\chi_{\mathrm{B}}(2)\chi_{\mathrm{A}}(2)\,\mathrm{d}\tau_2 = S^2, \qquad S = \int\chi_{\mathrm{A}}\chi_{\mathrm{B}}\,\mathrm{d}\tau,
$$
$S$ 是两个原子轨道的重叠积分。久期行列式化为 $(H_{11} - E)^2 = (H_{12} - ES^2)^2$，即 $H_{11} - E = \pm(H_{12} - ES^2)$，解得

$$
E_1 = \frac{H_{11} + H_{12}}{1 + S^2}, \qquad E_2 = \frac{H_{11} - H_{12}}{1 - S^2}, \qquad E_1 < E_2 .
$$
把 $E_1$ 代回久期方程得 $c_1 = c_2$，再归一化；$E_2$ 同理得 $c_1 = -c_2$：

$$
\psi_1 = \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}{\sqrt{2 + 2S^2}}, \qquad
\psi_2 = \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) - \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}{\sqrt{2 - 2S^2}} .
$$

### 7.4.2. 单重态与三重态

电子是**费米子**，总波函数（空间 × 自旋）对交换两个电子必须反对称（**Pauli 不相容原理**，[6.2.5](/6.2.5)）。$\psi_1$ 对交换对称，$\psi_2$ 反对称，所以 $\psi_1$ 只能与反对称的单重态自旋函数相乘，$\psi_2$ 只能与对称的三重态自旋函数相乘（两电子自旋函数见 [6.2.4](/6.2.4)）：

$$
\begin{aligned}
\Psi_{\mathrm{HL}} &= \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}{\sqrt{2 + 2S^2}}\cdot\frac{\alpha(1)\beta(2) - \beta(1)\alpha(2)}{\sqrt{2}}, \\
\Psi_{\mathrm{T}} &= \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) - \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}{\sqrt{2 - 2S^2}}\cdot
\begin{cases} \alpha(1)\alpha(2) \\ [\alpha(1)\beta(2) + \beta(1)\alpha(2)]/\sqrt{2} \\ \beta(1)\beta(2) \end{cases}
\end{aligned}
$$
$\Psi_{\mathrm{HL}}$ 就是 Heitler 与 London 求得的基态波函数：两个电子自旋相反（配对），是**单重态**，光谱项为 $^1\Sigma_{\mathrm{g}}^+$（[6.2.8](/6.2.8)）。三个 $\Psi_{\mathrm{T}}$ 能量相同，是简并的**三重态** $^3\Sigma_{\mathrm{u}}^+$。

**定义 7.4.1（Heitler–London 方法）** 以组成分子的各原子的原子轨道为基，令每对成键电子分别占据两个原子的轨道、自旋配对成单重态，用这样的电子配对波函数作变分处理分子的方法称为 **Heitler–London 方法**。推广到一般分子，就是价键理论（VB 理论）的出发点。

### 7.4.3. 价键行列式

价键理论"自旋相反的电子配对形成共价键"的图像，可以从一开始就把自旋写进去。用 [6.2.5](/6.2.5) 的 Slater 行列式记号，并用上横线表示 β 自旋（无横线为 α 自旋），定义 VB 行列式

$$
\lvert\chi_{\mathrm{A}}\bar\chi_{\mathrm{B}}\rvert = \frac{1}{\sqrt{2}}
\begin{vmatrix} \chi_{\mathrm{A}}(1)\alpha(1) & \chi_{\mathrm{A}}(2)\alpha(2) \\ \chi_{\mathrm{B}}(1)\beta(1) & \chi_{\mathrm{B}}(2)\beta(2) \end{vmatrix}
= \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)\alpha(1)\beta(2) - \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)\beta(1)\alpha(2)}{\sqrt{2}},
$$
简记为 $\lvert \mathrm{A}\bar{\mathrm{B}}\rvert$。它表示：原子 A 的轨道上有一个 α 电子，原子 B 的轨道上有一个 β 电子，即一种确定的"箭头图" $\mathrm{A}{\uparrow}\ \mathrm{B}{\downarrow}$；行列式保证了交换反对称性。但 $\lvert \mathrm{A}\bar{\mathrm{B}}\rvert$ 不是总自旋的本征函数，也不等于 $\Psi_{\mathrm{HL}}$。把它与自旋互换的 $\lvert \mathrm{B}\bar{\mathrm{A}}\rvert$（$\mathrm{A}{\downarrow}\ \mathrm{B}{\uparrow}$）组合，展开即可验证

$$
\Psi_{\mathrm{HL}} \propto \lvert \mathrm{A}\bar{\mathrm{B}}\rvert + \lvert \mathrm{B}\bar{\mathrm{A}}\rvert, \qquad
\Psi_{\mathrm{T}}(M_S = 0) \propto \lvert \mathrm{A}\bar{\mathrm{B}}\rvert - \lvert \mathrm{B}\bar{\mathrm{A}}\rvert .
$$
因此价键理论中 $\ce{H2}$ 的基态是两种经典图像 $\mathrm{A}{\uparrow}\ \mathrm{B}{\downarrow}$ 与 $\mathrm{A}{\downarrow}\ \mathrm{B}{\uparrow}$ 的叠加，这引出了共振的概念。

## 7.5. 共振

### 7.5.1. 准经典态与交换项

先略去核间排斥，把 $\ce{H2}$ 的电子哈密顿算符写成

$$
\hat{H} = \hat{h}(1) + \hat{h}(2) + \frac{1}{r_{12}}, \qquad \hat{h}(i) = -\frac{1}{2}\nabla_i^2 - \frac{1}{r_{\mathrm{A}i}} - \frac{1}{r_{\mathrm{B}i}} .
$$
记 $h_{\mathrm{AA}} = \langle\chi_{\mathrm{A}}|\hat{h}|\chi_{\mathrm{A}}\rangle$、$h_{\mathrm{AB}} = \langle\chi_{\mathrm{A}}|\hat{h}|\chi_{\mathrm{B}}\rangle$（单电子积分），以及两个双电子积分

$$
J_{\mathrm{AB}} = \left\langle\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)\right|\frac{1}{r_{12}}\left|\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)\right\rangle, \qquad
K_{\mathrm{AB}} = \left\langle\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)\right|\frac{1}{r_{12}}\left|\chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)\right\rangle,
$$
它们与 [6.2.5](/6.2.5) 中氦原子激发态的 Coulomb 积分与交换积分同类，只是两个轨道分属两个原子。以两个 VB 行列式为基，矩阵元为

$$
\begin{aligned}
Q &= \langle\mathrm{A}\bar{\mathrm{B}}|\hat{H}|\mathrm{A}\bar{\mathrm{B}}\rangle = 2h_{\mathrm{AA}} + J_{\mathrm{AB}} < 0, \\
K &= \langle\mathrm{A}\bar{\mathrm{B}}|\hat{H}|\mathrm{B}\bar{\mathrm{A}}\rangle = K_{\mathrm{AB}} + 2S h_{\mathrm{AB}} < 0, \\
&\phantom{=}\ \langle\mathrm{A}\bar{\mathrm{B}}|\mathrm{B}\bar{\mathrm{A}}\rangle = S^2 .
\end{aligned}
$$
$K$ 中 $K_{\mathrm{AB}} > 0$ 较小，$2Sh_{\mathrm{AB}}$ 是较大的负数，所以 $K < 0$。由此得到三个电子态的总能量（加回核间排斥 $1/R$）：

1. 准经典态 $\Psi_{\mathrm{QC}} = \lvert \mathrm{A}\bar{\mathrm{B}}\rvert$（两个电子各属一个原子、自旋确定）：

   $$
   E_{\mathrm{QC}} = Q + \frac{1}{R}.
   $$
2. 价键基态 $\Psi_{\mathrm{HL}} \propto \lvert \mathrm{A}\bar{\mathrm{B}}\rvert + \lvert \mathrm{B}\bar{\mathrm{A}}\rvert$：

   $$
   E_{\mathrm{HL}} = \frac{Q + K}{1 + S^2} + \frac{1}{R}.
   $$
3. 价键三重态 $\Psi_{\mathrm{T}} \propto \lvert \mathrm{A}\bar{\mathrm{B}}\rvert - \lvert \mathrm{B}\bar{\mathrm{A}}\rvert$：

   $$
   E_{\mathrm{T}} = \frac{Q - K}{1 - S^2} + \frac{1}{R}.
   $$

![Heitler–London 处理（H 1s 基）得到的 H₂ 势能曲线：单重态 Ψ_HL 有明显的极小，三重态 Ψ_T 是排斥的，准经典态 Ψ_QC 只有很弱的结合；黑点为精确计算的极小](./plots/h2-heitler-london.py)

所有积分对 1s 轨道都有解析式，图中的曲线就是由它们算出的。几点结论：

- $\Psi_{\mathrm{HL}}$ 的势能曲线在定性上正确：$R_{\mathrm{e}} = 1.64\,a_0 = 87\,\mathrm{pm}$，$D_{\mathrm{e}} = 3.16\,\mathrm{eV}$（$304\,\mathrm{kJ\,mol^{-1}}$），而精确值是 $74.1\,\mathrm{pm}$ 与 $4.75\,\mathrm{eV}$（$458\,\mathrm{kJ\,mol^{-1}}$）。电子配对形成的价键是 $\ce{H2}$ 成键的主要贡献。
- $\Psi_{\mathrm{QC}}$ 的能量 $Q$ 中每一项都有经典对应：电子的动能、各粒子之间的静电作用。它从无穷远到平衡位置只有约 $0.5\,\mathrm{eV}$ 的结合。以它为参照，$\Psi_{\mathrm{HL}}$ 的绝大部分成键能来自交换项 $K = \langle\mathrm{A}\bar{\mathrm{B}}|\hat{H}|\mathrm{B}\bar{\mathrm{A}}\rangle$，也就是两种电子状态 $\mathrm{A}{\uparrow}\,\mathrm{B}{\downarrow}$ 与 $\mathrm{A}{\downarrow}\,\mathrm{B}{\uparrow}$ 之间的耦合。不同电子状态之间的这种耦合称为共振，它是化学成键的关键。
- 三重态中两个电子自旋平行，$K < 0$ 使能量升高，在所有核间距上都是排斥的。

### 7.5.2. 离子结构与共振杂化

1931–1934 年，Pauling 在 "The Nature of the Chemical Bond" 系列论文中把 Heitler–London 的量子力学图像与 Lewis 的共价键联系起来，提出分子可以在若干价键结构之间共振：若一个分子能写出几个合理的价键结构，真实的基态是它们的叠加，能量低于其中任何一个结构，降低的部分称为共振能。这就是有机化学中**共振论**（[6.5.1](/6.5.1)）的量子力学依据：每个价键结构对应一个**共振式**，真实的电子态是**共振杂化体**。需要注意，叠加态是一个确定的定态，分子并不在各个结构之间来回切换。

共振的思想可以改进 $\Psi_{\mathrm{HL}}$。$\Psi_{\mathrm{HL}}$ 只包含两种共价结构，而忽略了两个电子同在一个原子上的离子结构 $\ce{H^-H+}$ 与 $\ce{H+H^-}$：

$$
\Psi_{\mathrm{ionic}} = \lvert \mathrm{A}\bar{\mathrm{A}}\rvert + \lvert \mathrm{B}\bar{\mathrm{B}}\rvert \propto [\chi_{\mathrm{A}}(1)\chi_{\mathrm{A}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{B}}(2)]\,[\alpha(1)\beta(2) - \beta(1)\alpha(2)] .
$$
取

$$
\Psi = \Psi_{\mathrm{HL}} + \kappa\,\Psi_{\mathrm{ionic}},
\tag{7.3}
$$
以 $\kappa$ 为新的变分参数，相当于四种电子结构 $\mathrm{A}{\uparrow}\,\mathrm{B}{\downarrow}$、$\mathrm{A}{\downarrow}\,\mathrm{B}{\uparrow}$、$\mathrm{A}{\uparrow\downarrow}\,\mathrm{B}$、$\mathrm{A}\,\mathrm{B}{\uparrow\downarrow}$ 之间的共振。由变分原理，能量只会更低、更接近真实的基态。用 H 1s 轨道计算，最优 $\kappa \approx 0.16$，$D_{\mathrm{e}}$ 从 $3.16\,\mathrm{eV}$ 增至 $3.23\,\mathrm{eV}$；若同时优化轨道指数（Weinbaum 1933），$\kappa \approx 0.26$，$D_{\mathrm{e}} \approx 4.0\,\mathrm{eV}$。离子结构的权重虽小，却不可忽略。

## 7.6. 价键理论的发展

1949 年 Coulson 与 Fischer 提出了另一种写法，既保留 $\Psi_{\mathrm{HL}}$ 的简洁形式，又包含了离子结构的贡献：

$$
\Psi_{\mathrm{CF}} = \lvert\varphi_{\mathrm{A}}\bar\varphi_{\mathrm{B}}\rvert + \lvert\varphi_{\mathrm{B}}\bar\varphi_{\mathrm{A}}\rvert, \qquad
\varphi_{\mathrm{A}} = \chi_{\mathrm{A}} + \varepsilon\chi_{\mathrm{B}}, \quad \varphi_{\mathrm{B}} = \chi_{\mathrm{B}} + \varepsilon\chi_{\mathrm{A}} .
$$
形式上它仍是"两个电子分占两个轨道、自旋配对"，但轨道 $\varphi_{\mathrm{A}}$、$\varphi_{\mathrm{B}}$ 不再是纯粹的原子轨道，而是部分离域到另一个原子上，变分参数 $\varepsilon$ 刻画离域的程度。展开空间部分，

$$
\varphi_{\mathrm{A}}(1)\varphi_{\mathrm{B}}(2) + \varphi_{\mathrm{B}}(1)\varphi_{\mathrm{A}}(2) = (1 + \varepsilon^2)[\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)] + 2\varepsilon[\chi_{\mathrm{A}}(1)\chi_{\mathrm{A}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{B}}(2)],
$$
可见 $\Psi_{\mathrm{CF}}$ 正是式 (7.3) 的共振杂化式，$\kappa = 2\varepsilon/(1 + \varepsilon^2)$。离子结构的贡献被吸收进了略微离域的轨道之中。核间距增大时最优的 $\varepsilon \to 0$，$\Psi_{\mathrm{CF}}$ 自动回到 $\Psi_{\mathrm{HL}}$，正确地解离为两个氢原子；在 [6.2.8](/6.2.8) 中会看到，最简单的分子轨道波函数恰恰做不到这一点。

Coulson–Fischer 波函数奠定了现代价键理论的基础。对多电子分子，Goddard 等人发展的广义价键方法（generalized valence bond，GVB）让每一对成键电子占据一对非正交的、完全变分优化的轨道，并耦合成单重态；自旋耦合价键方法进一步允许所有电子的自旋耦合方式都参与变分。这些方法的轨道保留了"原子轨道略向成键伙伴变形"的直观图像，同时有接近相关计算的精度。价键理论与分子轨道理论在加入组态相互作用之后殊途同归（[6.2.8](/6.2.8)）。

## 小结

| 主题 | 要点 |
|---|---|
| BO 近似（定义 7.1.1） | $M_N \gg m_{\mathrm{e}}$，核看作静止，先解电子方程得 $E_k(\boldsymbol{R})$，再解核方程；忽略的非绝热耦合在电子态接近简并时重要 |
| 电子哈密顿算符 | 式 (7.1)，原子单位制；核间排斥为常数 |
| 势能面（定义 7.1.2） | $E_k(\boldsymbol{R})$；极小 = 平衡结构，鞍点 = 过渡态；双原子分子为势能曲线 |
| $\ce{H2+}$ | 唯一可精确求解的分子；$1\sigma_{\mathrm{g}}$ 成键（$R_{\mathrm{e}} = 106\,\mathrm{pm}$，$D_{\mathrm{e}} = 2.79\,\mathrm{eV}$），$1\sigma_{\mathrm{u}}$ 反键（中垂面为节面） |
| 成键的驱动力 | 静电图像不成立；位力定理式 (7.2) 要求平衡时 $\Delta\langle\hat{T}\rangle = D_{\mathrm{e}}$、$\Delta\langle\hat{V}\rangle = -2D_{\mathrm{e}}$；离域降低动能是驱动力，轨道收缩使势能降低 |
| Heitler–London（定义 7.4.1） | $\Psi_{\mathrm{HL}} \propto [\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)]\,[\alpha\beta - \beta\alpha] \propto \lvert\mathrm{A}\bar{\mathrm{B}}\rvert + \lvert\mathrm{B}\bar{\mathrm{A}}\rvert$；$E_{\mathrm{HL}} = \frac{Q + K}{1 + S^2} + \frac{1}{R}$，三重态排斥 |
| 共振 | 成键能主要来自交换项 $K$；加入离子结构 $\Psi = \Psi_{\mathrm{HL}} + \kappa\Psi_{\mathrm{ionic}}$ 进一步降低能量 |
| 现代价键理论 | Coulson–Fischer：$\varphi_{\mathrm{A}} = \chi_{\mathrm{A}} + \varepsilon\chi_{\mathrm{B}}$，等价于共价 + 离子的共振；GVB |

## 思考题

1. 在 BO 近似与原子单位制下写出 $\ce{LiH}$ 的电子哈密顿算符。

   **答** $\ce{LiH}$ 有 4 个电子 $i = 1, \dots, 4$，核 Li（$Z = 3$）与 H（$Z = 1$），核间距 $R$：

   $$
   \hat{H} = -\frac{1}{2}\sum_{i=1}^{4}\nabla_i^2 - \sum_{i=1}^{4}\left(\frac{3}{r_{\mathrm{Li}\,i}} + \frac{1}{r_{\mathrm{H}\,i}}\right) + \sum_{i<j}\frac{1}{r_{ij}} + \frac{3}{R}.
   $$
   最后一项在 BO 近似下是常数。
2. $\ce{H2+}$ 的 $D_{\mathrm{e}} = 2.79\,\mathrm{eV}$，振动波数约 $2320\,\mathrm{cm^{-1}}$。估计 $D_0$。

   **答** 振动零点能 $\frac{1}{2}hc\tilde\nu \approx \frac{1}{2}\times 2320\,\mathrm{cm^{-1}} \times 1.24\times 10^{-4}\,\mathrm{eV\,cm} \approx 0.14\,\mathrm{eV}$，所以 $D_0 = D_{\mathrm{e}} - 0.14\,\mathrm{eV} \approx 2.65\,\mathrm{eV}$，与实验一致。$D_0$ 是从振动基态算起的解离能，总小于从势能曲线极小算起的 $D_{\mathrm{e}}$。
3. $\ce{H2}$ 的 $D_{\mathrm{e}} = 4.75\,\mathrm{eV}$。在平衡键长处，与两个孤立氢原子相比，电子的动能与势能（含核间排斥）各改变多少？这是否说明"成键由势能降低驱动"？

   **答** 由位力定理，$\Delta\langle\hat{T}\rangle = D_{\mathrm{e}} = +4.75\,\mathrm{eV}$，$\Delta\langle\hat{V}\rangle = -2D_{\mathrm{e}} = -9.49\,\mathrm{eV}$。这只说明平衡态的能量分配，不说明成键的原因：位力定理对任何 Coulomb 体系的平衡态都成立，与成键机理无关。按 7.3.4 的分析，能量降低来自电子离域所导致的动能降低，平衡时的动能升高与势能降低来自随之发生的轨道收缩。
4. 证明 Heitler–London 的三重态 $\Psi_{\mathrm{T}}$ 在任何核间距上的能量都高于 $\Psi_{\mathrm{HL}}$，并说明符号 $K < 0$ 的作用。

   **答** $E_{\mathrm{T}} - E_{\mathrm{HL}} = \frac{Q - K}{1 - S^2} - \frac{Q + K}{1 + S^2} = \frac{2(QS^2 - K)}{1 - S^4}$。代入 $Q$、$K$：

   $$
   QS^2 - K = 2S\left(Sh_{\mathrm{AA}} - h_{\mathrm{AB}}\right) + \left(S^2J_{\mathrm{AB}} - K_{\mathrm{AB}}\right).
   $$
   第一项中 $Sh_{\mathrm{AA}} - h_{\mathrm{AB}} > 0$：它正是 [6.2.8](/6.2.8) 中使 $\ce{H2+}$ 成键的量 $k' - j'S$。第二项是两个相近的双电子积分之差，是小量。用 1s 轨道的解析积分计算，$QS^2 - K$ 在所有核间距上都为正（例如 $R = 1.4\,a_0$ 时约为 $0.16\,E_{\mathrm{h}}$），所以 $E_{\mathrm{T}} > E_{\mathrm{HL}}$。物理上，$K < 0$ 使空间对称的组合（单重态）能量降低、空间反对称的组合（三重态）能量升高，准经典态处在两者之间。
5. 把 $\Psi_{\mathrm{HL}}$、$\Psi_{\mathrm{ionic}}$ 改写为空间函数，说明为什么 $\Psi = \Psi_{\mathrm{HL}} + \kappa\Psi_{\mathrm{ionic}}$ 在 $R \to \infty$ 时应有 $\kappa \to 0$。

   **答** 空间部分分别是 $\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)$ 与 $\chi_{\mathrm{A}}(1)\chi_{\mathrm{A}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{B}}(2)$。$R \to \infty$ 时，共价结构的能量趋于两个氢原子的能量 $-1\,E_{\mathrm{h}}$，离子结构趋于 $\ce{H+}$ 与 $\ce{H-}$ 的能量，高出 $I - A_{\mathrm{e}} \approx 13.6 - 0.75 = 12.85\,\mathrm{eV}$（$I$ 为电离能，$A_{\mathrm{e}}$ 为电子亲和能），而两者之间的耦合随轨道重叠指数衰减为零。变分使高能的离子结构权重趋于零，于是 $\kappa \to 0$，波函数正确地解离为两个中性氢原子。
