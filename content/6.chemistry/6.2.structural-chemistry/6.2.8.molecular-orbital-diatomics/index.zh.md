---
title: 分子轨道理论与双原子分子
---

与价键理论同时，Hund 与 Mulliken 提出了**分子轨道理论**：原子形成分子后，电子不再属于某个原子的原子轨道，而是属于遍布整个分子的**分子轨道**。分子轨道彼此正交，便于数值计算，随着计算机的发展，分子轨道理论成为量子化学的主流。本章先用**原子轨道线性组合**（LCAO）近似求解 $\ce{H2+}$，引出重叠积分、共振积分与成键、反键轨道（8.1）；再用独立粒子近似处理 $\ce{H2}$（8.2），看到最简单的分子轨道波函数在解离时的失败，以及组态相互作用怎样修正它并与价键理论统一（8.3）。然后从两个轨道的相互作用总结出组成分子轨道的三条原则（8.4）与分子轨道的对称性分类（8.5），用它们讨论第二周期同核双原子分子（8.6）和异核双原子分子（8.7），最后给出双原子分子的光谱项（8.8）与光谱选律（8.9）。

本章承接 [6.2.7](/6.2.7)（BO 近似、$\ce{H2+}$ 的精确解、价键理论）。[6.1.3](/6.1.3) 已经给出了分子轨道理论的定性图像、第二周期分子的能级图与**键级**，这里补上推导与定量的结果。所用的工具是 [6.2.3](/6.2.3) 的线性变分法与久期方程、[6.2.5](/6.2.5) 的 Slater 行列式与轨道近似，以及 [6.2.6](/6.2.6) 中原子光谱项的微态表方法。分子轨道的对称性标记在 [6.2.9](/6.2.9)–[6.2.11](/6.2.11) 中由群论严格化，多原子分子的分子轨道见 [6.2.12](/6.2.12)，自洽场计算见 [6.2.14](/6.2.14)。

## 8.1. 原子轨道线性组合：氢分子离子

### 8.1.1. LCAO-MO 方法

$\ce{H2+}$ 的精确解（[6.2.7](/6.2.7)）数学上很复杂。换一个有化学图像的近似：电子由两个质子 A、B 共享，它在 A、B 附近都应有分布，所以把分子轨道近似写成两个原子轨道 $\chi_{\mathrm{A}}$、$\chi_{\mathrm{B}}$ 的线性组合

$$
\psi = c_{\mathrm{A}}\chi_{\mathrm{A}} + c_{\mathrm{B}}\chi_{\mathrm{B}} .
$$
这就是原子轨道线性组合（LCAO），由它构造的近似分子轨道称为 LCAO-MO。对一般分子，

$$
\psi = \sum_i c_i\chi_i,
$$
所用的原子轨道 $\{\chi_i\}$ 称为基组（一般取归一化的实函数）。基组有限时这只是近似，基组越大越接近精确的分子轨道（[6.2.14](/6.2.14)）。系数由线性变分法（[6.2.3](/6.2.3)）确定，满足久期方程组

$$
\sum_i c_i\left(H_{ij} - ES_{ij}\right) = 0, \qquad H_{ij} = \langle\chi_i|\hat{H}|\chi_j\rangle, \quad S_{ij} = \langle\chi_i|\chi_j\rangle,
\tag{8.1}
$$
它有非零解的条件是久期行列式 $\det(H - ES) = 0$。这是一个广义特征值问题：$H$ 与 $S$ 是对称矩阵，$S$ 正定。求解步骤是：计算矩阵元 $H_{ij}$、$S_{ij}$，解久期行列式得到分子轨道能级 $E$，再把每个 $E$ 代回式 (8.1)，结合归一化条件求出系数 $c_i$。

### 8.1.2. 重叠积分与共振积分

对 $\ce{H2+}$，取最简单的基：两个氢原子的归一化 1s 轨道（原子单位制）

$$
\chi_{\mathrm{A}} = \frac{1}{\sqrt{\pi}}\,\mathrm{e}^{-r_{\mathrm{A}}}, \qquad \chi_{\mathrm{B}} = \frac{1}{\sqrt{\pi}}\,\mathrm{e}^{-r_{\mathrm{B}}} .
$$
久期行列式为

$$
\begin{vmatrix} H_{\mathrm{AA}} - ES_{\mathrm{AA}} & H_{\mathrm{AB}} - ES_{\mathrm{AB}} \\ H_{\mathrm{AB}} - ES_{\mathrm{AB}} & H_{\mathrm{BB}} - ES_{\mathrm{BB}} \end{vmatrix} = 0 .
$$

**定义 8.1.1** 设 $\chi_{\mathrm{A}}$、$\chi_{\mathrm{B}}$ 是两个原子上的归一化实原子轨道，$\hat{H}$ 是分子的单电子哈密顿算符。称

$$
S = S_{\mathrm{AB}} = \int\chi_{\mathrm{A}}\chi_{\mathrm{B}}\,\mathrm{d}\tau
$$
为两个原子轨道的**重叠积分**；称非对角矩阵元 $\beta = H_{\mathrm{AB}} = \langle\chi_{\mathrm{A}}|\hat{H}|\chi_{\mathrm{B}}\rangle$ 为**共振积分**（又称耦合矩阵元）；对角矩阵元 $\alpha = H_{\mathrm{AA}} = \langle\chi_{\mathrm{A}}|\hat{H}|\chi_{\mathrm{A}}\rangle$ 称为轨道矩阵元，常称 Coulomb 积分（与 [6.2.5](/6.2.5) 中双电子的 Coulomb 积分同名，含义不同）。

重叠积分衡量两个轨道在空间中重合的程度，$\lvert S\rvert \le 1$，两核重合时 $S = 1$，相距无穷远时 $S = 0$。对两个 H 1s 轨道，$S_{\mathrm{AA}} = S_{\mathrm{BB}} = 1$，且（$R$ 以 $a_0$ 为单位）

$$
S = \left(1 + R + \frac{R^2}{3}\right)\mathrm{e}^{-R} .
$$
由对称性 $H_{\mathrm{AA}} = H_{\mathrm{BB}} = \alpha$。由于 $\chi_{\mathrm{A}}$ 是氢原子 A 的本征函数，$\left(-\frac{1}{2}\nabla^2 - \frac{1}{r_{\mathrm{A}}}\right)\chi_{\mathrm{A}} = E_{1\mathrm{s}}\chi_{\mathrm{A}}$（$E_{1\mathrm{s}} = -\frac{1}{2}\,E_{\mathrm{h}}$），在电子哈密顿算符 $\hat{H} = -\frac{1}{2}\nabla^2 - \frac{1}{r_{\mathrm{A}}} - \frac{1}{r_{\mathrm{B}}}$（暂不含核间排斥）下：

- 轨道矩阵元

  $$
  \alpha = E_{1\mathrm{s}} - j', \qquad j' = \int\frac{\chi_{\mathrm{A}}^2}{r_{\mathrm{B}}}\,\mathrm{d}\tau = \frac{1}{R}\left[1 - (1 + R)\,\mathrm{e}^{-2R}\right] > 0 .
  $$
  $-j'$ 是原子 A 的电子密度 $\chi_{\mathrm{A}}^2$ 与核 B 之间的 Coulomb 吸引。所以 $\alpha < E_{1\mathrm{s}} < 0$。
- 共振积分

  $$
  \beta = E_{1\mathrm{s}}S - k', \qquad k' = \int\frac{\chi_{\mathrm{A}}\chi_{\mathrm{B}}}{r_{\mathrm{B}}}\,\mathrm{d}\tau = (1 + R)\,\mathrm{e}^{-R} > 0 .
  $$
  $-k'$ 是重叠电荷密度 $\chi_{\mathrm{A}}\chi_{\mathrm{B}}$ 与核 B（或核 A）之间的 Coulomb 作用。$\beta < 0$。

### 8.1.3. 成键轨道与反键轨道

代入 $S_{\mathrm{AA}} = S_{\mathrm{BB}} = 1$、$S_{\mathrm{AB}} = S$、$H_{\mathrm{AA}} = H_{\mathrm{BB}} = \alpha$、$H_{\mathrm{AB}} = \beta$，久期行列式化为 $(\alpha - E)^2 = (\beta - ES)^2$，即 $\alpha - E = \pm(\beta - ES)$，得到两个能级

$$
E_+ = \frac{\alpha + \beta}{1 + S}, \qquad E_- = \frac{\alpha - \beta}{1 - S} .
\tag{8.2}
$$
代回久期方程得 $c_{\mathrm{A}} = \pm c_{\mathrm{B}}$，再归一化：

$$
\psi_+ = \frac{\chi_{\mathrm{A}} + \chi_{\mathrm{B}}}{\sqrt{2 + 2S}}, \qquad \psi_- = \frac{\chi_{\mathrm{A}} - \chi_{\mathrm{B}}}{\sqrt{2 - 2S}} .
$$
代入 $\alpha$、$\beta$ 的表达式，

$$
E_\pm = E_{1\mathrm{s}} - j' \mp \frac{k' - j'S}{1 \pm S} .
$$
可以验证 $k' - j'S > 0$，因此

$$
E_+ < \alpha = E_{1\mathrm{s}} - j' < E_- .
$$
相对于原子轨道，电子占据 $\psi_+$ 使分子能量降低，占据 $\psi_-$ 使能量升高，所以 $\psi_+$ 是**成键轨道**，$\psi_-$ 是**反键轨道**。

这个能级图有一个重要的不对称性：反键轨道升高的能量 $\frac{k' - j'S}{1 - S}$ 大于成键轨道降低的能量 $\frac{k' - j'S}{1 + S}$。如果成键与反键轨道都填满（如 $\ce{He2}$ 的 $\sigma_{1\mathrm{s}}^2\sigma_{1\mathrm{s}}^{*2}$），净效果是排斥。两个闭壳层体系相互靠近时的这种排斥称为 Pauli 排斥（Pauli repulsion），它是分子间短程排斥与空间位阻效应的来源。

$\psi_+$ 与 $\psi_-$ 还可以用一类重要的对称性区分。

**定义 8.1.2（宇称）** 设分子有对称中心，以它为原点作反演 $\boldsymbol{r} \to -\boldsymbol{r}$。若单电子波函数满足 $\psi(-\boldsymbol{r}) = \psi(\boldsymbol{r})$，称它具有偶**宇称**，记作 g（gerade）；若 $\psi(-\boldsymbol{r}) = -\psi(\boldsymbol{r})$，称它具有奇宇称，记作 u（ungerade）。

同核双原子分子以两核连线中点为对称中心，反演把 $\chi_{\mathrm{A}}$ 变成 $\chi_{\mathrm{B}}$。所以 $\psi_+$ 是 g、$\psi_-$ 是 u，分别记作 $\sigma_{\mathrm{g}}$、$\sigma_{\mathrm{u}}$，它们对应精确解的 $1\sigma_{\mathrm{g}}$ 与 $1\sigma_{\mathrm{u}}$（[6.2.7](/6.2.7)）。异核双原子分子没有对称中心，没有宇称标记。

### 8.1.4. 与精确解的比较

把核间排斥加回总能量，

$$
E_\pm = E_{1\mathrm{s}} - j' \mp \frac{k' - j'S}{1 \pm S} + \frac{1}{R},
$$
用 $j'$、$k'$、$S$ 的解析式即可画出势能曲线。

![H₂⁺ 的势能曲线：最简单的 LCAO（两个 H 1s 轨道）与精确解的比较（虚线为 LCAO，实线为精确解）](./plots/h2plus-lcao.py)

最简单的 LCAO-MO 在定性上正确：$\psi_+$ 有极小，$\psi_-$ 是排斥的。定量上有明显误差：$R_{\mathrm{e}} = 2.49\,a_0 = 132\,\mathrm{pm}$，$D_{\mathrm{e}} = 1.76\,\mathrm{eV}$，而精确值是 $106\,\mathrm{pm}$ 与 $2.79\,\mathrm{eV}$。LCAO-MO 的精度可以系统地提高：

- 让原子轨道的指数作为变分参数（$\chi \propto \mathrm{e}^{-\zeta r}$），最优 $\zeta = 1.24$，得 $R_{\mathrm{e}} = 2.00\,a_0$、$D_{\mathrm{e}} = 2.35\,\mathrm{eV}$。$\zeta > 1$ 说明成键后轨道在核附近收缩（[6.2.7](/6.2.7) 中关于成键驱动力的讨论）。
- 采用更大的基组，如 1s、2s、2p 等更多原子轨道。加入 2p 轨道可以描述电子云向键区的极化，结果随基组增大收敛到精确解。

## 8.2. 独立粒子近似：氢分子

### 8.2.1. 分子轨道近似与 Slater 行列式

电子之间的相互作用是多电子体系的主要困难。最基本的处理是 [6.2.5](/6.2.5) 中的独立粒子近似：每个电子在核与其余电子的平均场中独立运动，多电子波函数用轨道的乘积（反对称化后即 Slater 行列式）表示。对分子，这些轨道就是分子轨道，称为分子轨道近似。

以 $\ce{H2}$ 为例。基态的两个电子应占据最低的分子轨道。仍用两个 H 1s 轨道作基，久期行列式的形式与 $\ce{H2+}$ 相同（只是在自洽场意义下 $\alpha$、$\beta$ 的值不同），最低的分子轨道仍是 $\psi_+ = \sigma_{\mathrm{g}}$。为避免与积分 $\alpha$、$\beta$ 混淆，本章把自旋函数记作 ${\uparrow}$、${\downarrow}$。基态组态 $1\sigma_{\mathrm{g}}^2$ 的波函数是一个 Slater 行列式：

$$
\Psi_1(1, 2) = \frac{1}{\sqrt{2}}\begin{vmatrix} \psi_+(1){\uparrow}(1) & \psi_+(2){\uparrow}(2) \\ \psi_+(1){\downarrow}(1) & \psi_+(2){\downarrow}(2) \end{vmatrix}
= \psi_+(1)\psi_+(2)\cdot\frac{{\uparrow}(1){\downarrow}(2) - {\downarrow}(1){\uparrow}(2)}{\sqrt{2}},
$$
简记为 $\lvert\psi_+\bar\psi_+\rvert$（上横线表示 ${\downarrow}$ 自旋）。空间部分对称，自旋部分是单重态。一般地，$N$ 电子分子的分子轨道近似波函数是

$$
\Psi(1, 2, \dots, N) = \frac{1}{\sqrt{N!}}\det\left[\phi_1(1)\phi_2(2)\cdots\phi_N(N)\right],
$$
$\phi_k$ 是自旋轨道（分子轨道 × 自旋函数）。

### 8.2.2. 能量与双电子积分

记单电子算符 $\hat{h}$（动能与对两核的吸引）的矩阵元为 $h_{++} = \langle\psi_+|\hat{h}|\psi_+\rangle$，它就是 $\ce{H2+}$ 的成键轨道能量 $\frac{\alpha + \beta}{1 + S}$（不含核间排斥）。哈密顿算符 $\hat{h}(1) + \hat{h}(2) + 1/r_{12}$ 的期望值为

$$
E = 2h_{++} + J_{++}, \qquad J_{++} = \left\langle\psi_+(1)\psi_+(2)\right|\frac{1}{r_{12}}\left|\psi_+(1)\psi_+(2)\right\rangle .
$$
把 $\psi_+$ 按原子轨道展开，$J_{++}$ 化为四个双电子积分（$\chi$ 均为实函数）：

| 积分 | 定义 | 物理意义 |
|---|---|---|
| $m$ | $\int\chi_{\mathrm{A}}(1)^2\frac{1}{r_{12}}\chi_{\mathrm{A}}(2)^2\,\mathrm{d}\tau_1\mathrm{d}\tau_2$ | 同一原子 A 上两个电子密度之间的排斥（$= \frac{5}{8}$） |
| $j$ | $\int\chi_{\mathrm{A}}(1)^2\frac{1}{r_{12}}\chi_{\mathrm{B}}(2)^2\,\mathrm{d}\tau_1\mathrm{d}\tau_2$ | A 上与 B 上的电子密度之间的排斥 |
| $k$ | $\int\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(1)\frac{1}{r_{12}}\chi_{\mathrm{A}}(2)\chi_{\mathrm{B}}(2)\,\mathrm{d}\tau_1\mathrm{d}\tau_2$ | 两个重叠密度之间的排斥 |
| $l$ | $\int\chi_{\mathrm{A}}(1)^2\frac{1}{r_{12}}\chi_{\mathrm{A}}(2)\chi_{\mathrm{B}}(2)\,\mathrm{d}\tau_1\mathrm{d}\tau_2$ | A 上的电子密度与重叠密度之间的排斥 |

展开 $\psi_+(1)^2\psi_+(2)^2$ 的 16 项并利用对称性，$J_{++} = \frac{m + j + 2k + 4l}{2(1 + S)^2}$。加上核间排斥，$\ce{H2}$ 的基态总能量为

$$
E = 2E_{1\mathrm{s}} - 2j' - \frac{2(k' - j'S)}{1 + S} + \frac{m + j + 2k + 4l}{2(1 + S)^2} + \frac{1}{R} .
\tag{8.3}
$$
前三项是两个电子都占据 $\ce{H2+}$ 成键轨道的能量，第四项是电子之间的排斥。四个双电子积分都是正的，所以 $\ce{H2}$ 的成键轨道能量 $\varepsilon_+ = h_{++} + J_{++}$ 比 $\ce{H2+}$ 的高：每个电子还感受到另一个电子的排斥。注意总能量不是轨道能量之和：$E = 2\varepsilon_+ - J_{++}$，直接相加会把电子间排斥计算两次。

由式 (8.3) 算出（H 1s 基，$\zeta = 1$）$R_{\mathrm{e}} = 1.60\,a_0 = 85\,\mathrm{pm}$，$D_{\mathrm{e}} = 2.70\,\mathrm{eV}$（$260\,\mathrm{kJ\,mol^{-1}}$）；优化轨道指数（$\zeta = 1.19$）后 $R_{\mathrm{e}} = 1.39\,a_0 = 73\,\mathrm{pm}$，$D_{\mathrm{e}} = 3.49\,\mathrm{eV}$（$337\,\mathrm{kJ\,mol^{-1}}$）。精确值是 $R_{\mathrm{e}} = 1.401\,a_0 = 74.1\,\mathrm{pm}$，$D_{\mathrm{e}} = 4.75\,\mathrm{eV}$（$458\,\mathrm{kJ\,mol^{-1}}$；扣除零点能后 $D_0 = 4.48\,\mathrm{eV}$，即 $432\,\mathrm{kJ\,mol^{-1}}$）。键长已经很好，键能还差得多。提高准确性的途径有：更大的基组；用自洽场方法求最优的分子轨道（[6.2.14](/6.2.14)）；引入电子相关，例如下一节的组态相互作用。

### 8.2.3. 解离极限的失败

把 $\psi_+ \propto \chi_{\mathrm{A}} + \chi_{\mathrm{B}}$ 代入空间部分：

$$
\psi_+(1)\psi_+(2) = \frac{\overbrace{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}^{\text{共价}} + \overbrace{\chi_{\mathrm{A}}(1)\chi_{\mathrm{A}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{B}}(2)}^{\text{离子}}}{2(1 + S)} .
$$
分子轨道波函数中共价结构 $\ce{H-H}$ 与离子结构 $\ce{H^-H+}$、$\ce{H+H^-}$ 的权重总是相等，与核间距无关。平衡键长附近，离子结构的权重偏大，这是 $D_{\mathrm{e}}$ 偏小的一个原因；$R \to \infty$ 时问题更严重：真实的 $\ce{H2}$ 解离为两个氢原子，而 $\Psi_1$ 却解离为"一半是两个氢原子、一半是 $\ce{H+}$ 与 $\ce{H-}$"，能量远高于两个氢原子。相比之下，价键波函数 $\Psi_{\mathrm{HL}}$ 只含共价结构，解离极限是正确的（[6.2.7](/6.2.7)）。这一失败的根源是独立粒子近似：两个电子各自独立地在两个核上分布，没有"一个电子在 A 时另一个倾向于在 B"的关联。下图（8.3.2 节）中红线显示了这一点。

## 8.3. 组态相互作用

### 8.3.1. 氢分子的电子组态

计算电子相关的一种方法是让不同的电子组态相互混合。用 $\sigma_{\mathrm{g}}$（$\psi_+$）与 $\sigma_{\mathrm{u}}$（$\psi_-$）两个分子轨道，$\ce{H2}$ 有三种组态、四个电子态（光谱项记号见 8.8；$\Theta_{\mathrm{S}}$、$\Theta_{\mathrm{T}}$ 分别是单重态与三重态自旋函数）：

| 组态 | 波函数 | 光谱项 |
|---|---|---|
| $1\sigma_{\mathrm{g}}^2$ | $\Psi_1 = \psi_+(1)\psi_+(2)\,\Theta_{\mathrm{S}}(1, 2)$ | $^1\Sigma_{\mathrm{g}}^+$ |
| $1\sigma_{\mathrm{g}}^1 1\sigma_{\mathrm{u}}^1$ | $\Psi_2 = \frac{1}{\sqrt{2}}[\psi_+(1)\psi_-(2) - \psi_-(1)\psi_+(2)]\,\Theta_{\mathrm{T}}(1, 2)$ | $^3\Sigma_{\mathrm{u}}^+$ |
| $1\sigma_{\mathrm{g}}^1 1\sigma_{\mathrm{u}}^1$ | $\Psi_3 = \frac{1}{\sqrt{2}}[\psi_+(1)\psi_-(2) + \psi_-(1)\psi_+(2)]\,\Theta_{\mathrm{S}}(1, 2)$ | $^1\Sigma_{\mathrm{u}}^+$ |
| $1\sigma_{\mathrm{u}}^2$ | $\Psi_4 = \psi_-(1)\psi_-(2)\,\Theta_{\mathrm{S}}(1, 2)$ | $^1\Sigma_{\mathrm{g}}^+$ |

8.2 节的分子轨道处理只考虑了 $\Psi_1$。$\Psi_2$ 是 $\ce{H2}$ 最低的三重态，即价键理论中的 $\Psi_{\mathrm{T}}$（展开可验证两者相同）；$\Psi_3$ 是第一个单重激发态，$\ce{H2}$ 在真空紫外的强吸收（Lyman 带）就是 $^1\Sigma_{\mathrm{u}}^+ \leftarrow {}^1\Sigma_{\mathrm{g}}^+$。

### 8.3.2. 两组态的相互作用

可以把这四个电子态的波函数作为新的基，再做一次线性变分。由于哈密顿算符不改变对称性，不同对称性的态之间的矩阵元 $H_{ij}$ 与 $S_{ij}$ 都是零，它们不会混合（这一结论的一般证明见 [6.2.11](/6.2.11)）。所以只有与 $\Psi_1$ 对称性相同（$^1\Sigma_{\mathrm{g}}^+$）的 $\Psi_4$ 能与它组合：

$$
\Psi = c_1\Psi_1 + c_4\Psi_4 .
$$
解 $2\times 2$ 久期方程，两个 $^1\Sigma_{\mathrm{g}}^+$ 能级相互"排斥"：低的更低，高的更高。由此得到比 $\Psi_1$ 更低的基态。

**定义 8.3.1（组态相互作用）** 把多电子波函数写成若干个电子组态的波函数（Slater 行列式或其自旋匹配的组合）的线性组合，用线性变分法确定组合系数，以计入电子相关的方法称为**组态相互作用**（CI）。只有对称性相同的组态之间才有相互作用。

把 $\Psi_1$、$\Psi_4$ 的空间部分按原子轨道展开：

$$
c_1\psi_+(1)\psi_+(2) + c_4\psi_-(1)\psi_-(2)
= \left[\frac{c_1}{2(1 + S)} + \frac{c_4}{2(1 - S)}\right]\left[\chi_{\mathrm{A}}\chi_{\mathrm{A}} + \chi_{\mathrm{B}}\chi_{\mathrm{B}}\right]
+ \left[\frac{c_1}{2(1 + S)} - \frac{c_4}{2(1 - S)}\right]\left[\chi_{\mathrm{A}}\chi_{\mathrm{B}} + \chi_{\mathrm{B}}\chi_{\mathrm{A}}\right],
$$
其中 $\chi_{\mathrm{A}}\chi_{\mathrm{B}}$ 是 $\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)$ 的简写。三种波函数都是它的特例：

- 分子轨道理论：$c_4 = 0$，共价与离子的权重相等；
- 价键理论（$\Psi_{\mathrm{HL}}$）：$c_4/c_1 = -(1 - S)/(1 + S)$，离子项消失（$S \to 0$ 时 $c_1 = -c_4 = 1/\sqrt{2}$）；
- 组态相互作用：$c_1$、$c_4$ 都由变分确定，等价于价键理论中加入离子结构的共振杂化 $\Psi_{\mathrm{HL}} + \kappa\Psi_{\mathrm{ionic}}$，也等价于 Coulson–Fischer 波函数（[6.2.7](/6.2.7)）。

![最小基（H 1s）下 H₂ 的势能曲线：单行列式的分子轨道波函数（红）解离到错误的极限；价键波函数（绿色虚线）与两组态 CI（蓝）解离正确，且 CI 的能量最低；黑点为精确计算的极小](./plots/h2-mo-ci.py)

在同一基组下，CI 的能量最低（$\zeta = 1$ 时 $D_{\mathrm{e}} = 3.23\,\mathrm{eV}$；优化轨道指数后约 $4.0\,\mathrm{eV}$），并且在任何核间距上都正确：$R \to \infty$ 时 $c_4/c_1 \to -1$，离子项自动消失。CI 把分子轨道理论与价键理论（包括现代价键理论）联系起来：两者都是同一个变分空间中的近似，差别只在出发点。系统的 CI 计算是重要的后 Hartree–Fock 方法（[6.2.14](/6.2.14)）。

## 8.4. 原子轨道组成分子轨道的规则

考察两个轨道 A、B（原子轨道，或两个分子片段的轨道）的相互作用。久期行列式为

$$
\begin{vmatrix} \alpha_{\mathrm{A}} - E & \beta - ES \\ \beta - ES & \alpha_{\mathrm{B}} - E \end{vmatrix} = 0,
\qquad \alpha_{\mathrm{A}} = \langle\mathrm{A}|\hat{H}|\mathrm{A}\rangle,\ \alpha_{\mathrm{B}} = \langle\mathrm{B}|\hat{H}|\mathrm{B}\rangle,\ \beta = \langle\mathrm{A}|\hat{H}|\mathrm{B}\rangle,\ S = \langle\mathrm{A}|\mathrm{B}\rangle,
$$
$\alpha_{\mathrm{A}}$、$\alpha_{\mathrm{B}}$ 可以近似看作两个轨道的能量。解得

$$
E_\pm = \frac{\alpha_{\mathrm{A}} + \alpha_{\mathrm{B}} - 2\beta S \mp \sqrt{(\alpha_{\mathrm{A}} + \alpha_{\mathrm{B}} - 2\beta S)^2 - 4(1 - S^2)(\alpha_{\mathrm{A}}\alpha_{\mathrm{B}} - \beta^2)}}{2(1 - S^2)} .
$$
若忽略重叠（$S = 0$），上式简化为

$$
E_\pm = \frac{\alpha_{\mathrm{A}} + \alpha_{\mathrm{B}}}{2} \mp \frac{1}{2}\sqrt{(\alpha_{\mathrm{A}} - \alpha_{\mathrm{B}})^2 + 4\beta^2} .
\tag{8.4}
$$
由此得到原子轨道有效组成分子轨道的三条原则（俗称"成键三原则"，[6.1.3](/6.1.3) 已有定性叙述）：

1. 对称性匹配原则（决定能否成键）：只有对称性相同的轨道才能组成分子轨道。对称性不匹配时，被积函数的正、负部分严格抵消，$S = \beta = 0$，式 (8.4) 给出 $E_\pm = \alpha_{\mathrm{A}}$ 或 $\alpha_{\mathrm{B}}$，两个轨道原样保留，不能成键。例如键轴为 $z$ 时，s 与 $\mathrm{p}_x$ 的重叠为零。
2. 能量相近原则：若 $\alpha_{\mathrm{A}} = \alpha_{\mathrm{B}} = \alpha$，则 $E_\pm = \alpha \pm \beta$，成键效应最显著（成键与反键的不对称在这里消失，是忽略 $S$ 的结果）。若 $\lvert\alpha_{\mathrm{A}} - \alpha_{\mathrm{B}}\rvert \gg \lvert\beta\rvert$（设 $\alpha_{\mathrm{A}} < \alpha_{\mathrm{B}}$），把根式展开，

   $$
   E_+ \approx \alpha_{\mathrm{A}} - \frac{\beta^2}{\alpha_{\mathrm{B}} - \alpha_{\mathrm{A}}}, \qquad E_- \approx \alpha_{\mathrm{B}} + \frac{\beta^2}{\alpha_{\mathrm{B}} - \alpha_{\mathrm{A}}},
   $$
   成键轨道只比低能轨道稍低，成键作用很弱（这正是二阶微扰的形式，[6.2.3](/6.2.3)）。所以讨论两个原子或片段之间的成键，只需考虑能量相近的轨道。
3. 最大重叠原则：$\alpha_{\mathrm{A}}$、$\alpha_{\mathrm{B}}$ 一定时，$\lvert\beta\rvert$ 越大成键越强，而 $\lvert\beta\rvert$ 大致与 $\lvert S\rvert$ 成正比。参与成键的轨道既不能太弥散，也不能太紧缩，否则重叠太小：一般只需考虑价层轨道之间的重叠（更外层的太弥散，内层的太紧缩）。s 以外的原子轨道都有方向性，最大重叠原则决定了共价键的方向性（价键理论中的**最大重叠原理**）。

![两个轨道的相互作用（忽略重叠）：(a) 成键轨道相对于低能原子轨道的稳定化与反键轨道相对于高能原子轨道的去稳定化，随能量差增大而减小，大能量差时趋于二阶微扰的结果；(b) 成键轨道中低能原子轨道的权重随能量差增大而趋于 1](./plots/two-orbital-mixing.py)

## 8.5. 分子轨道的对称性分类

双原子分子取键轴为 $z$ 轴。按分子轨道绕键轴的对称性分类：

| 类型 | 绕键轴的对称性 | 成键方式 | $\lambda$ |
|---|---|---|---|
| σ 轨道 | 圆柱对称，无过键轴的节面 | "头碰头" | 0 |
| π 轨道 | 有 1 个过键轴的节面 | "肩并肩" | 1 |
| δ 轨道 | 有 2 个过键轴的节面 | "面对面" | 2 |

$\lambda$ 是轨道角动量沿键轴分量的量子数（$m_\lambda = \pm\lambda$，π、δ 轨道二重简并）。相互作用的强度通常是 σ > π > δ。成键与反键轨道常记作 σ 与 $\sigma^*$、π 与 $\pi^*$、δ 与 $\delta^*$，分别对应 **σ 键**、**π 键**、**δ 键**（[6.1.3](/6.1.3)）。

同核双原子分子还有宇称。取统一的坐标轴，A 在 $z$ 轴负侧、B 在正侧，两组 2p 轨道组成：

$$
\begin{aligned}
\sigma_{\mathrm{g}} &= N(\chi_{\mathrm{A}2\mathrm{p}_z} - \chi_{\mathrm{B}2\mathrm{p}_z})\ (\text{成键}), &\qquad \sigma_{\mathrm{u}} &= N(\chi_{\mathrm{A}2\mathrm{p}_z} + \chi_{\mathrm{B}2\mathrm{p}_z})\ (\text{反键}), \\
\pi_{\mathrm{u}} &= N(\chi_{\mathrm{A}2\mathrm{p}_x} + \chi_{\mathrm{B}2\mathrm{p}_x})\ (\text{成键}), &\qquad \pi_{\mathrm{g}} &= N(\chi_{\mathrm{A}2\mathrm{p}_x} - \chi_{\mathrm{B}2\mathrm{p}_x})\ (\text{反键}),
\end{aligned}
$$
（$2\mathrm{p}_y$ 同理，$N$ 为归一化常数）。反演把 $\chi_{\mathrm{A}2\mathrm{p}_z}$ 变为 $-\chi_{\mathrm{B}2\mathrm{p}_z}$，所以 σ 轨道成键为 g、反键为 u，π 轨道则成键为 u、反键为 g。规律是：节面越多，分子轨道能量越高；反键轨道比对应的成键轨道多一个垂直于键轴的节面。

两组 d 轨道可以形成 σ、π、δ 三种分子轨道：$\mathrm{d}_{z^2}$ 之间成 σ，$\mathrm{d}_{xz}$、$\mathrm{d}_{yz}$ 之间成 π，$\mathrm{d}_{xy}$（或 $\mathrm{d}_{x^2-y^2}$）之间成 δ。

**例 8.5.1** $\ce{[Re2Cl8]^2-}$ 中的金属–金属键。每个 $\ce{Re^3+}$ 有 4 个 d 电子（$5\mathrm{d}^4$），$\mathrm{d}_{x^2-y^2}$ 用于与四个 Cl 成键，其余四个 d 轨道两两组成 σ、2π、δ 四个成键轨道与相应的反键轨道。两个 $\ce{Re^3+}$ 的 8 个 d 电子恰好填满四个成键轨道，组态为 $\sigma^2\pi^4\delta^2$，没有反键电子，键级为 4：这是第一个被确认的金属–金属四重键（Cotton，1964）。Re–Re 距离只有 $224\,\mathrm{pm}$；δ 键要求两端的 $\mathrm{d}_{xy}$ 平行，所以两组 $\ce{ReCl4}$ 呈重叠式构象，而不是空间位阻更小的交错式。

:::

## 8.6. 同核双原子分子

### 8.6.1. 分子轨道能级与 s–p 混合

第二周期原子有 4 个价轨道（2s、$2\mathrm{p}_x$、$2\mathrm{p}_y$、$2\mathrm{p}_z$），同核双原子分子由此形成 8 个价层分子轨道（1s 内层轨道几乎不参与成键，记作 KK）。按对称性与能量从低到高编号（只数价层轨道）：主要由 2s 组成的 $1\sigma_{\mathrm{g}}$、$1\sigma_{\mathrm{u}}$，主要由 2p 组成的 $2\sigma_{\mathrm{g}}$、$1\pi_{\mathrm{u}}$、$1\pi_{\mathrm{g}}$、$2\sigma_{\mathrm{u}}$。按最大重叠原则，σ 型重叠强于 π 型，$2\sigma_{\mathrm{g}}$ 应低于 $1\pi_{\mathrm{u}}$。但实际的能级顺序有两种：

- $Z \ge 8$（$\ce{O2}$、$\ce{F2}$）：$1\sigma_{\mathrm{g}} < 1\sigma_{\mathrm{u}} < 2\sigma_{\mathrm{g}} < 1\pi_{\mathrm{u}} < 1\pi_{\mathrm{g}} < 2\sigma_{\mathrm{u}}$；
- $Z \le 7$（$\ce{Li2}$–$\ce{N2}$）：$1\sigma_{\mathrm{g}} < 1\sigma_{\mathrm{u}} < 1\pi_{\mathrm{u}} < 2\sigma_{\mathrm{g}} < 1\pi_{\mathrm{g}} < 2\sigma_{\mathrm{u}}$。

原因是 s–p 混合。主要由 2s 组成的 $1\sigma_{\mathrm{g}}$ 与主要由 2p 组成的 $2\sigma_{\mathrm{g}}$ 对称性相同，按 8.4 节的两轨道规则，它们之间还有相互作用：$1\sigma_{\mathrm{g}}$ 被压低，$2\sigma_{\mathrm{g}}$ 被推高（$1\sigma_{\mathrm{u}}$ 与 $2\sigma_{\mathrm{u}}$ 同理）。这种相互作用的大小取决于 2s 与 2p 的能级差：$Z \le 7$ 时能级差小，混合明显，$2\sigma_{\mathrm{g}}$ 被推到 $1\pi_{\mathrm{u}}$ 之上；从 Li 到 F 核电荷增大，2s 能级比 2p 下降得快，能级差增大，混合减弱，到 O、F 时顺序恢复。这与 8.3 节组态相互作用中"相同对称性的态相互排斥"是同一个道理，只是这里混合的是轨道而不是组态。两种顺序的能级图见 [6.1.3](/6.1.3)。

![s–p 混合的模型计算（Hückel 型，忽略重叠，耦合参数固定）：2s–2p 能级差小时，2σg 被推到 1πu 之上；能级差大时恢复正常顺序](./plots/sp-mixing.py)

### 8.6.2. 电子组态、键级与磁性

确定能级后，按 **Pauli 不相容原理**、构造原理与 **Hund 规则**填充电子，就得到分子的电子组态。由组态可以求**键级** $b = \frac{1}{2}(N_{\text{成键}} - N_{\text{反键}})$：键级越大，键越短、越强。基态光谱项的推导见 8.8 节。

| 分子 | 价层电子组态 | 键级 | 基态 | 磁性 |
|---|---|---|---|---|
| $\ce{Li2}$ | $1\sigma_{\mathrm{g}}^2$ | 1 | $^1\Sigma_{\mathrm{g}}^+$ | 抗磁 |
| $\ce{Be2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2$ | 0 | $^1\Sigma_{\mathrm{g}}^+$ | 抗磁 |
| $\ce{B2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 1\pi_{\mathrm{u}}^2$ | 1 | $^3\Sigma_{\mathrm{g}}^-$ | 顺磁 |
| $\ce{C2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 1\pi_{\mathrm{u}}^4$ | 2 | $^1\Sigma_{\mathrm{g}}^+$ | 抗磁 |
| $\ce{N2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 1\pi_{\mathrm{u}}^4 2\sigma_{\mathrm{g}}^2$ | 3 | $^1\Sigma_{\mathrm{g}}^+$ | 抗磁 |
| $\ce{O2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 2\sigma_{\mathrm{g}}^2 1\pi_{\mathrm{u}}^4 1\pi_{\mathrm{g}}^2$ | 2 | $^3\Sigma_{\mathrm{g}}^-$ | 顺磁 |
| $\ce{F2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 2\sigma_{\mathrm{g}}^2 1\pi_{\mathrm{u}}^4 1\pi_{\mathrm{g}}^4$ | 1 | $^1\Sigma_{\mathrm{g}}^+$ | 抗磁 |

键长与解离能的数据见 [6.1.3](/6.1.3)。两点值得注意：

- $\ce{B2}$ 与 $\ce{O2}$ 的**最高占据分子轨道**都是二重简并的 π 轨道（分别是 $1\pi_{\mathrm{u}}$ 与 $1\pi_{\mathrm{g}}$），最后两个电子按 Hund 规则分占两个 π 轨道、自旋平行，总自旋 $S = 1$，两个分子都是三重态。电子自旋产生磁矩，所以两者都是顺磁性的，这为实验证实。$\ce{B2}$ 的顺磁性同时证明了它的 $1\pi_{\mathrm{u}}$ 低于 $2\sigma_{\mathrm{g}}$，否则最后两个电子会配对进入 $2\sigma_{\mathrm{g}}$。
- 按键级，$\ce{Be2}$ 不应成键。实验上它是一个结合极弱的分子：键长 $245\,\mathrm{pm}$，$D_{\mathrm{e}} = 929\,\mathrm{cm^{-1}}$（$0.115\,\mathrm{eV}$，Merritt, Bondybey, Heaven, *Science* 2009, 324, 1548）。它的结合来自两个效应：s–p 混合使 $1\sigma_{\mathrm{u}}$ 带有 2p 成分、反键性减弱；以及电子相关，即基态组态与 $1\sigma_{\mathrm{u}}^2 \to 1\pi_{\mathrm{u}}^2$、$2\sigma_{\mathrm{g}}^2$ 等组态的组态相互作用（Be 原子的 2s 与 2p 能量很近，这些组态的能量不高）。单行列式的 Hartree–Fock 计算得出 $\ce{Be2}$ 不成键。

## 8.7. 异核双原子分子

### 8.7.1. 极性键的轨道图像

异核双原子分子的 LCAO-MO 仍是 $\psi = c_{\mathrm{A}}\chi_{\mathrm{A}} + c_{\mathrm{B}}\chi_{\mathrm{B}}$，与同核的区别是两个原子轨道的能量不同。设 $\alpha_{\mathrm{A}} < \alpha_{\mathrm{B}}$（A 的**电负性**较大），由式 (8.4) 及其系数：

- 成键轨道中 $c_{\mathrm{A}}$、$c_{\mathrm{B}}$ 同号，$c_{\mathrm{A}}^2 > c_{\mathrm{B}}^2$，以低能的 $\chi_{\mathrm{A}}$ 为主；
- 反键轨道中 $c_{\mathrm{A}}$、$c_{\mathrm{B}}$ 异号，$c_{\mathrm{A}}^2 < c_{\mathrm{B}}^2$，以高能的 $\chi_{\mathrm{B}}$ 为主。

成键电子偏向电负性大的原子，这正是**极性键**的图像；能量差极大时成键轨道几乎完全是 $\chi_{\mathrm{A}}$，电子转移到 A 上，就过渡到**离子键**。由于存在能量差，分子轨道相对于原子轨道的能量移动比同核分子小（8.4 节的能量相近原则）。所以同核双原子分子的能级图可以推广到异核：减小成键与反键轨道之间的能量差，成键轨道中低能原子轨道的成分增大，反键轨道中高能原子轨道的成分增大。异核分子没有对称中心，分子轨道只按 σ、π 分类并统一编号（1σ、2σ、3σ…）。

### 8.7.2. HF

H 1s 的能量（$-13.6\,\mathrm{eV}$）与 F 2p 相近，而 F 2s 低得多，所以 H 1s 主要与 F 的 $2\mathrm{p}_z$ 组合。$\ce{HF}$ 的基态组态为 $1\sigma^2 2\sigma^2 3\sigma^2 1\pi^4$：$1\sigma$ 是 F 1s，$2\sigma$ 基本是 F 2s，$3\sigma$ 是成键轨道，$1\pi$ 是 F 的 $2\mathrm{p}_x$、$2\mathrm{p}_y$（对称性与 H 1s 不匹配，是非键轨道，即 F 上的孤对电子），反键的 $4\sigma$ 空着。一个简单的计算给出 $3\sigma \approx 0.24\chi_{\mathrm{H}} + 0.97\chi_{\mathrm{F}}$，成键轨道以 F 的 $2\mathrm{p}_z$ 为主；两个成键电子偏向 F，使 F 带部分负电荷、H 带部分正电荷，$\ce{HF}$ 有很大的**电偶极矩**（$6.09\times 10^{-30}\,\mathrm{C\,m}$，即 1.83 D）。

![HF 的价层分子轨道能级示意图（未按比例）：成键的 3σ 以 F 2pz 为主，2σ（F 2s）与 1π（F 2px、2py）基本是非键轨道，4σ 是空的反键轨道](./plots/hf-mo-diagram.py)

### 8.7.3. CO

$\ce{CO}$ 与 $\ce{N2}$ 是**等电子体**，分子轨道能级类似（能级图见 [6.1.3](/6.1.3)）。基态组态为 $1\sigma^2 2\sigma^2 3\sigma^2 4\sigma^2 1\pi^4 5\sigma^2$（$1\sigma$、$2\sigma$ 是 O 1s 与 C 1s；只数价层轨道时写作 $1\sigma^2 2\sigma^2 1\pi^4 3\sigma^2$）。O 的轨道能量低，成键的 $3\sigma$、$1\pi$ 偏向 O；HOMO $5\sigma$ 的主要成分是 C 外侧的孤对电子，**最低未占分子轨道** $2\pi$（$\pi^*$）也以 C 的 2p 为主。于是 $\ce{CO}$ 的 HOMO 能向金属的空轨道给出电子形成 σ 配位键，LUMO 能接受金属 d 电子形成**反馈 π 键**。这解释了羰基的强配位能力，以及它一般以 C 端与金属结合（[6.1.5](/6.1.5)）；同样的轨道图像也用于 CO 在金属表面的吸附（[6.2.20](/6.2.20)）。

## 8.8. 双原子分子的光谱项

### 8.8.1. 光谱项符号

与原子一样（[6.2.6](/6.2.6)），确定了电子组态还不能完全确定分子的电子态，需要用**光谱项**来标记。光谱项由角动量量子数表示，但分子没有原子的球对称性。双原子分子的键轴决定了绕 $z$ 轴的轴对称性，因此：

- 总轨道角动量不守恒，只有它沿键轴的分量守恒。单个电子的分量量子数 $m_\lambda = \pm\lambda$，总分量 $M_\Lambda = \sum_i m_{\lambda,i}$，$\Lambda = \lvert M_\Lambda\rvert$。分量只能取 $\pm\Lambda$，而不是 $0, \pm 1, \dots, \pm\Lambda$。
- 两个电子的耦合给出 $\Lambda = \lambda_1 + \lambda_2$ 或 $\lvert\lambda_1 - \lambda_2\rvert$（分量相加或相减），而不是原子中的 Clebsch–Gordan 级数。
- 自旋角动量的性质与耦合与原子中相同，总自旋 $S$ 给出**自旋多重度** $2S + 1$。

**定义 8.8.1** 双原子分子的电子态用光谱项符号

$$
{}^{2S+1}\Lambda_{\mathrm{g/u}}^{(\pm)}
$$
标记：$\Lambda = 0, 1, 2, 3, \dots$ 分别记作 $\Sigma, \Pi, \Delta, \Phi, \dots$；右下角 g 或 u 是总宇称（只适用于同核双原子分子），等于各电子宇称的乘积（$\mathrm{g}\times\mathrm{g} = \mathrm{u}\times\mathrm{u} = \mathrm{g}$，$\mathrm{g}\times\mathrm{u} = \mathrm{u}$）；右上角的 + 或 − 只用于 Σ 态，表示总波函数对包含键轴的镜面反映对称（+）或反对称（−）。

闭壳层的贡献是 $^1\Sigma_{\mathrm{g}}^+$（同核）或 $^1\Sigma^+$（异核），所以只需考虑开壳层电子。例如 $\ce{H2}$ 基态 $1\sigma_{\mathrm{g}}^2$：两个 σ 电子 $\Lambda = 0$；配对，$S = 0$；宇称 $\mathrm{g}\times\mathrm{g} = \mathrm{g}$；σ 轨道对镜面对称，$+\times+ = +$。基态光谱项为 $^1\Sigma_{\mathrm{g}}^+$。

### 8.8.2. 微态表方法：O₂

$\ce{O2}$ 的基态组态是 $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 2\sigma_{\mathrm{g}}^2 1\pi_{\mathrm{u}}^4 1\pi_{\mathrm{g}}^2$。开壳层 $1\pi_{\mathrm{g}}^2$ 是两个电子占据四个自旋轨道（$m_\lambda = \pm 1$，各有 ${\uparrow}$、${\downarrow}$），共 $\binom{4}{2} = 6$ 个微态：

| $m_\lambda = +1$ | $m_\lambda = -1$ | $M_\Lambda$ | $M_S$ |
|---|---|---|---|
| ${\uparrow\downarrow}$ | | 2 | 0 |
| | ${\uparrow\downarrow}$ | −2 | 0 |
| ${\uparrow}$ | ${\downarrow}$ | 0 | 0 |
| ${\downarrow}$ | ${\uparrow}$ | 0 | 0 |
| ${\uparrow}$ | ${\uparrow}$ | 0 | 1 |
| ${\downarrow}$ | ${\downarrow}$ | 0 | −1 |

按 $(M_\Lambda, M_S)$ 统计微态数目：

| $M_\Lambda \backslash M_S$ | 1 | 0 | −1 |
|---|---|---|---|
| 2 | 0 | 1 | 0 |
| 0 | 1 | 2 | 1 |
| −2 | 0 | 1 | 0 |

从最大的 $M_\Lambda = 2$ 开始：它只能属于 $\Lambda = 2$、$S = 0$ 的 $^1\Delta$，包括 $M_\Lambda = \pm 2$、$M_S = 0$ 两个微态。划去后剩下 $M_\Lambda = 0$ 的四个微态：$M_S = 1, 0, -1$ 各一个属于 $\Lambda = 0$、$S = 1$ 的 $^3\Sigma$，余下一个属于 $\Lambda = 0$、$S = 0$ 的 $^1\Sigma$。所以 $\pi^2$ 组态给出 $^1\Delta$、$^3\Sigma$、$^1\Sigma$ 三个光谱项。

再确定宇称与镜面对称性。宇称：$\mathrm{g}\times\mathrm{g} = \mathrm{g}$，三个光谱项都是 g。镜面对称性：用复数形式的 π 轨道 $\pi_{+1}$、$\pi_{-1}$（$m_\lambda = \pm 1$），包含键轴的镜面（如 $xz$ 平面）把 $\varphi \to -\varphi$，即把 $\pi_{+1}$ 与 $\pi_{-1}$ 互换。两个 Σ 态的空间部分是

$$
{}^3\Sigma:\ \pi_{+1}(1)\pi_{-1}(2) - \pi_{-1}(1)\pi_{+1}(2), \qquad
{}^1\Sigma:\ \pi_{+1}(1)\pi_{-1}(2) + \pi_{-1}(1)\pi_{+1}(2)
$$
（三重态的空间部分必须反对称，单重态必须对称）。镜面反映后前者变号、后者不变，所以三重态是 $\Sigma^-$，单重态是 $\Sigma^+$。$\ce{O2}$ 的三个光谱项是 $^3\Sigma_{\mathrm{g}}^-$、$^1\Delta_{\mathrm{g}}$、$^1\Sigma_{\mathrm{g}}^+$。按与 Hund 规则类似的经验规律，自旋多重度最大的 $^3\Sigma_{\mathrm{g}}^-$ 能量最低，是基态（记作 $\mathrm{X}\,{}^3\Sigma_{\mathrm{g}}^-$）；其次是 $\Lambda$ 较大的 $\mathrm{a}\,{}^1\Delta_{\mathrm{g}}$（高 $0.98\,\mathrm{eV}$），再次是 $\mathrm{b}\,{}^1\Sigma_{\mathrm{g}}^+$（高 $1.63\,\mathrm{eV}$），与实验一致。$\mathrm{a}\,{}^1\Delta_{\mathrm{g}}$ 就是光化学与光动力疗法中的单线态氧，它的反应性与基态的三重态氧很不相同。同样的推导用群论更简单（[6.2.11](/6.2.11)）。$\ce{B2}$ 的 $1\pi_{\mathrm{u}}^2$ 给出同样的三个光谱项（宇称为 g），基态也是 $^3\Sigma_{\mathrm{g}}^-$。

## 8.9. 双原子分子的光谱选律

与原子光谱一样，电偶极跃迁的选律由**跃迁偶极矩** $\boldsymbol{p}_{\mathrm{fi}} = \langle\Psi_{\mathrm{f}}|-e\sum_i\boldsymbol{r}_i|\Psi_{\mathrm{i}}\rangle$ 是否为零决定（[6.2.3](/6.2.3)）。双原子分子在两个光谱项之间的电偶极跃迁满足：

1. $\Delta\Lambda = 0, \pm 1$：偶极算符的 $z$ 分量相当于 $\lambda = 0$，$x \pm \mathrm{i}y$ 分量相当于 $\lambda = \pm 1$，与初态耦合后只能改变 0 或 $\pm 1$。
2. $\Delta S = 0$：电偶极算符与自旋无关。
3. 对 Σ 态：$\Sigma^+ \leftrightarrow \Sigma^+$ 与 $\Sigma^- \leftrightarrow \Sigma^-$ 允许，$\Sigma^+ \leftrightarrow \Sigma^-$ 禁阻，因为偶极算符的 $z$ 分量对包含键轴的镜面对称（属于 $\Sigma^+$）。
4. 对同核双原子分子：$\mathrm{g} \leftrightarrow \mathrm{u}$ 允许，$\mathrm{g} \leftrightarrow \mathrm{g}$ 与 $\mathrm{u} \leftrightarrow \mathrm{u}$ 禁阻，因为偶极算符 $-e\boldsymbol{r}$ 在反演下变号（是 u）。这就是 Laporte 规则在双原子分子中的形式。

**例 8.9.1** 判断 $\ce{O2}$ 的两个跃迁是否允许：(a) $\mathrm{B}\,{}^3\Sigma_{\mathrm{u}}^- \leftarrow \mathrm{X}\,{}^3\Sigma_{\mathrm{g}}^-$；(b) $\mathrm{b}\,{}^1\Sigma_{\mathrm{g}}^+ \leftarrow \mathrm{X}\,{}^3\Sigma_{\mathrm{g}}^-$。

(a) $\Delta\Lambda = 0$，$\Delta S = 0$，$\Sigma^- \leftrightarrow \Sigma^-$，$\mathrm{u} \leftrightarrow \mathrm{g}$，全部满足，是允许跃迁。这就是 $\ce{O2}$ 在 $175$–$200\,\mathrm{nm}$ 的 Schumann–Runge 带，它的强吸收使高层大气中的 $\ce{O2}$ 吸收波长较短的紫外线并光解。

(b) $\Delta S \ne 0$，$\Sigma^+ \leftrightarrow \Sigma^-$，$\mathrm{g} \leftrightarrow \mathrm{g}$，三条都违反，电偶极跃迁严格禁阻。它在 $762\,\mathrm{nm}$ 的吸收（大气 A 带）是磁偶极跃迁，极弱，但大气中 $\ce{O2}$ 的光程极长，仍能在太阳光谱中观测到。

:::

这些判断用群论的直积方法可以统一而简单地完成（[6.2.11](/6.2.11)、[6.2.17](/6.2.17)）。

## 小结

| 主题 | 要点 |
|---|---|
| LCAO-MO | $\psi = \sum_i c_i\chi_i$；久期方程 (8.1)，$\det(H - ES) = 0$ |
| $\ce{H2+}$ | 重叠积分 $S$、共振积分 $\beta$（定义 8.1.1）；$E_\pm = \frac{\alpha \pm \beta}{1 \pm S}$（式 (8.2)），$\psi_\pm \propto \chi_{\mathrm{A}} \pm \chi_{\mathrm{B}}$；反键升高多于成键降低（Pauli 排斥）；宇称 g/u（定义 8.1.2） |
| $\ce{H2}$ 的 MO 处理 | $\Psi_1 = \lvert\psi_+\bar\psi_+\rvert$；$E = 2h_{++} + J_{++} = 2\varepsilon_+ - J_{++}$，式 (8.3)；共价与离子权重相等，解离极限错误 |
| 组态相互作用（定义 8.3.1） | 同对称性组态 $\Psi_1$、$\Psi_4$（$^1\Sigma_{\mathrm{g}}^+$）混合；MO（$c_4 = 0$）、VB、CI 是同一变分空间中的特例 |
| 成键三原则 | 对称性匹配（$S = \beta = 0$ 则不成键）、能量相近（大能量差时 $\Delta E \approx \beta^2/\Delta\alpha$）、最大重叠 |
| 对称性分类 | σ、π、δ（$\lambda = 0, 1, 2$）；同核：σ 成键为 g，π 成键为 u；$\ce{[Re2Cl8]^2-}$ 的四重键（例 8.5.1） |
| 同核双原子分子 | s–p 混合使 $Z \le 7$ 时 $2\sigma_{\mathrm{g}} > 1\pi_{\mathrm{u}}$；键级 $b = \frac{1}{2}(N_{\text{成键}} - N_{\text{反键}})$；$\ce{B2}$、$\ce{O2}$ 为 $^3\Sigma_{\mathrm{g}}^-$，顺磁 |
| 异核双原子分子 | 成键轨道偏向低能（电负性大）原子：极性键；HF 的 $3\sigma$ 以 F 2p 为主；CO 的 $5\sigma$（σ 给予）与 $2\pi$（π 反馈）都在 C 端 |
| 光谱项（定义 8.8.1） | ${}^{2S+1}\Lambda_{\mathrm{g/u}}^{(\pm)}$；$\Lambda = \lvert\sum m_\lambda\rvert$；微态表；$\ce{O2}$：$^3\Sigma_{\mathrm{g}}^- < {}^1\Delta_{\mathrm{g}} < {}^1\Sigma_{\mathrm{g}}^+$ |
| 选律 | $\Delta\Lambda = 0, \pm 1$；$\Delta S = 0$；$\Sigma^+ \leftrightarrow \Sigma^+$、$\Sigma^- \leftrightarrow \Sigma^-$；$\mathrm{g} \leftrightarrow \mathrm{u}$ |

## 思考题

1. $R = 2\,a_0$ 时，两个 H 1s 轨道的 $S = 0.586$，$j' = 0.473$，$k' = 0.406$（原子单位）。求 LCAO 下 $\ce{H2+}$ 两个态的能量（相对于 $\ce{H}(1\mathrm{s}) + \ce{H+}$，含核间排斥），并与精确值 $-2.79\,\mathrm{eV}$（成键态）比较。

   **答** $E_\pm - E_{1\mathrm{s}} = -j' \mp \frac{k' - j'S}{1 \pm S} + \frac{1}{R}$，其中 $k' - j'S = 0.406 - 0.473\times 0.586 = 0.129$。成键态：$-0.473 - 0.129/1.586 + 0.500 = -0.054\,E_{\mathrm{h}} = -1.46\,\mathrm{eV}$；反键态：$-0.473 + 0.129/0.414 + 0.500 = 0.339\,E_{\mathrm{h}} = 9.2\,\mathrm{eV}$。成键态的结合能只有精确值的一半左右（LCAO 的极小在 $2.49\,a_0$，$1.76\,\mathrm{eV}$），反键态的升高远大于成键态的降低。
2. 比较 $\ce{N2}$ 与 $\ce{N2+}$、$\ce{O2}$ 与 $\ce{O2+}$ 的键长，并写出两个正离子的基态光谱项。

   **答** $\ce{N2}$ 的 HOMO $2\sigma_{\mathrm{g}}$ 是成键轨道，电离后键级从 3 降为 2.5，键变长（$110 \to 112\,\mathrm{pm}$）；$\ce{N2+}$ 的开壳层是 $2\sigma_{\mathrm{g}}^1$，基态 $^2\Sigma_{\mathrm{g}}^+$。$\ce{O2}$ 的 HOMO $1\pi_{\mathrm{g}}$ 是反键轨道，电离后键级从 2 升为 2.5，键变短（$121 \to 112\,\mathrm{pm}$）；$\ce{O2+}$ 的开壳层是 $1\pi_{\mathrm{g}}^1$，$\Lambda = 1$，$S = \frac{1}{2}$，基态 $^2\Pi_{\mathrm{g}}$。
3. 写出 $\ce{NO}$ 的价层电子组态与基态光谱项，判断它的磁性。

   **答** $\ce{NO}$ 有 11 个价电子，比 $\ce{N2}$、$\ce{CO}$ 多一个，这个电子进入反键的 $2\pi$（$\pi^*$）：$\cdots 1\pi^4 5\sigma^2 2\pi^1$（按含内层的编号）。键级 2.5。开壳层 $\pi^1$：$\Lambda = 1$，$S = \frac{1}{2}$，异核分子没有宇称，基态 $^2\Pi$（自旋–轨道耦合再分裂为 $^2\Pi_{1/2}$ 与 $^2\Pi_{3/2}$）。有一个未成对电子，顺磁。
4. 证明：CI 波函数 $c_1\Psi_1 + c_4\Psi_4$ 中取 $c_4/c_1 = -(1 - S)/(1 + S)$ 时，它与 Heitler–London 的 $\Psi_{\mathrm{HL}}$ 相同。

   **答** 由 8.3.2 的展开式，离子项的系数是 $\frac{c_1}{2(1 + S)} + \frac{c_4}{2(1 - S)}$，代入 $c_4 = -c_1(1 - S)/(1 + S)$ 得 $\frac{c_1}{2(1 + S)} - \frac{c_1}{2(1 + S)} = 0$；共价项的系数为 $\frac{c_1}{1 + S} \ne 0$。所以空间部分 $\propto \chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)$，自旋部分都是单重态，即 $\Psi_{\mathrm{HL}}$（差一个归一化常数）。
5. $\ce{N2}$ 的第一个强的电偶极吸收在真空紫外。下列从基态 $\mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$ 出发的跃迁中，哪些是电偶极允许的：$^1\Pi_{\mathrm{g}}$、$^1\Pi_{\mathrm{u}}$、$^1\Sigma_{\mathrm{u}}^+$、$^1\Sigma_{\mathrm{u}}^-$、$^3\Sigma_{\mathrm{u}}^+$？

   **答** 只有 $^1\Pi_{\mathrm{u}}$ 与 $^1\Sigma_{\mathrm{u}}^+$ 允许。$^1\Pi_{\mathrm{g}}$ 违反 g ↔ u；$^1\Sigma_{\mathrm{u}}^-$ 违反 $\Sigma^+ \leftrightarrow \Sigma^-$ 禁阻；$^3\Sigma_{\mathrm{u}}^+$ 违反 $\Delta S = 0$。（$\ce{N2}$ 的 $\mathrm{a}\,{}^1\Pi_{\mathrm{g}} \leftarrow \mathrm{X}$ 跃迁，即 Lyman–Birge–Hopfield 带，是很弱的磁偶极与电四极跃迁。）
