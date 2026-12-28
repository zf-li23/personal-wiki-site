---
title: 群论在化学中的应用
---

[6.2.10](/6.2.10) 建立了点群、矩阵表示与特征标表。本章把这些工具变成解决化学问题的几个标准步骤。出发点是一个定理：分子的能量本征函数按不可约表示分类，能级的简并度等于不可约表示的维数。于是，面对任意一组基函数（原子轨道、原子的位移坐标），先用约化公式求出它包含哪些不可约表示，再用投影算符构造属于每个不可约表示的线性组合（SALC）。这样，久期行列式按对称性分块，分子振动分解为有确定对称性的简正模式。最后，直积表示判断积分是否必然为零，由此推导光谱项与光谱选律。这些方法在多原子分子的电子结构（[6.2.12](/6.2.12)）、配位场理论（[6.2.13](/6.2.13)）、振动光谱与电子光谱（[6.2.16](/6.2.16)、[6.2.17](/6.2.17)）中反复使用。

## 11.1. 能量本征函数是不可约表示的基

分子的哈密顿算符在点群的每个对称操作下不变：动能算符在旋转与反映下不变，势能只依赖于粒子间的距离，而对称操作把等价的核互换，不改变这些距离。所以对点群中任意 $R$，$\hat{R}^{-1}\hat{H}\hat{R} = \hat{H}$，即 $\hat{H}\hat{R} = \hat{R}\hat{H}$。

**定理 11.1.1** 设 $\hat{H}$ 与点群中的所有对称操作对易。则属于同一能级 $E$ 的本征函数在对称操作下只变成彼此的线性组合，构成点群一个表示的基；不计偶然简并，非简并的本征函数是一维不可约表示的基，$g$ 重**简并**的一组本征函数是 $g$ 维不可约表示的基。

**证明** 若 $\hat{H}\psi = E\psi$，则 $\hat{H}(\hat{R}\psi) = \hat{R}\hat{H}\psi = E(\hat{R}\psi)$，所以 $\hat{R}\psi$ 仍是能量为 $E$ 的本征函数，属于同一个 $g$ 维本征空间。于是以这 $g$ 个函数为基，每个操作的矩阵都是 $g \times g$ 的，构成一个 $g$ 维表示；以全部本征函数为基，所有操作的矩阵都按能级分块对角。若这个 $g$ 维表示可约，本征空间就能分成在所有操作下各自不变的几部分，它们的能量相同只能是巧合（偶然简并），而不是对称性要求的。$\square$

因此：

- 本征函数可以用不可约表示的 Mulliken 符号标记，不可约表示的维数就是对称性所要求的简并度。$C_{3\mathrm{v}}$ 的分子最多有二重简并，$T_{\mathrm{d}}$、$O_{\mathrm{h}}$ 的分子可以有三重简并；阿贝尔群（如 $C_{2\mathrm{v}}$）的分子没有对称性导致的简并。
- 这里的"本征函数"包括多电子状态（光谱项，用大写字母，如 $\ce{H2O}$ 基态 $\tilde{X}\,^1A_1$）、分子轨道（小写字母，如苯的 $e_{1\mathrm{g}}$ 轨道）和振动模式（小写字母，如 $\ce{H2O}$ 的 $b_1$ 振动）。

## 11.2. 表示的约化

### 11.2.1. 约化公式

任意一组基函数给出的表示 $\Gamma$ 都可以约化为不可约表示的直和，

$$
\Gamma = \bigoplus_l a_l\,\Gamma^{(l)},
$$

$a_l$ 是 $\Gamma^{(l)}$ 出现的次数。例如 [6.2.10](/6.2.10) 中 $\ce{NH3}$ 的四个 s 轨道给出 $\Gamma = 2A_1 \oplus E$（化学文献常写成 $2A_1 + E$）。问题是怎样不经过相似变换就求出 $a_l$。

**定理 11.2.1（约化公式）** 表示 $\Gamma$ 中不可约表示 $\Gamma^{(l)}$ 出现的次数为

$$
a_l = \frac{1}{h}\sum_R \chi^{(l)}(R)^*\,\chi(R) = \frac{1}{h}\sum_c g(c)\,\chi^{(l)}(c)^*\,\chi(c). \tag{11.1}
$$

**证明** 相似变换不改变特征标，所以约化前后每个操作的特征标相等：$\chi(R) = \sum_l a_l\,\chi^{(l)}(R)$。两边乘 $\chi^{(l')}(R)^*$ 并对所有操作求和，由小正交定理（[6.2.10](/6.2.10) 定理 10.4.2），

$$
\sum_R \chi^{(l')}(R)^*\chi(R) = \sum_l a_l \sum_R \chi^{(l')}(R)^*\chi^{(l)}(R) = h\,a_{l'}.
$$
同类的操作特征标相同，求和可以按类进行。$\square$

$a_l$ 必须是非负整数，这是检查计算的好办法。约化只需要两样东西：可约表示的特征标和特征标表。

### 11.2.2. 求特征标的简便方法

特征标是矩阵的对角元之和，不必写出整个矩阵。若一组基函数在操作下彼此置换（可能带符号），则：

- 不动的基函数贡献 $+1$；
- 不动但变号的基函数贡献 $-1$；
- 移到别处（变成另一个基函数）的贡献 $0$。

这条规则只适用于"整体移动或保持"的基函数。若操作把一个基函数变成包含它自身的线性组合（例如 $C_3$ 把 $\mathrm{p}_x$ 变成 $-\frac12\mathrm{p}_x + \frac{\sqrt3}{2}\mathrm{p}_y$），对角元是那个系数，不能当作 $0$。中心原子的轨道直接从特征标表的右侧两栏读出即可。

对原子的位移坐标（每个原子上的 $x_k, y_k, z_k$，共 $3N$ 个），只有不动的原子有贡献，每个不动原子贡献的是三维坐标在该操作下的特征标：

$$
\chi_{3N}(R) = N_{\text{unmoved}}(R)\cdot\chi_{xyz}(R), \qquad
\chi_{xyz}(C_\theta) = 1 + 2\cos\theta, \quad \chi_{xyz}(S_\theta) = -1 + 2\cos\theta, \tag{11.2}
$$

其中 $C_\theta$、$S_\theta$ 表示转角为 $\theta$ 的真转动与非真转动，于是 $\chi_{xyz}(E) = 3$、$\chi_{xyz}(C_2) = -1$、$\chi_{xyz}(\sigma) = 1$、$\chi_{xyz}(i) = -3$。

### 11.2.3. 例子

**例 11.2.1** $\ce{NH3}$ 的 $(s_{\mathrm{N}}, s_{\mathrm{A}}, s_{\mathrm{B}}, s_{\mathrm{C}})$。$E$ 下四个都不动，$\chi = 4$；$C_3$ 下只有 $s_{\mathrm{N}}$ 不动，$\chi = 1$；$\sigma_{\mathrm{v}}$ 下 $s_{\mathrm{N}}$ 和镜面上的一个 H 不动，$\chi = 2$。用 $C_{3\mathrm{v}}$ 的特征标表（$h = 6$）：

$$
\begin{aligned}
a_{A_1} &= \tfrac16(1 \cdot 1 \cdot 4 + 2 \cdot 1 \cdot 1 + 3 \cdot 1 \cdot 2) = 2, \\
a_{A_2} &= \tfrac16(1 \cdot 1 \cdot 4 + 2 \cdot 1 \cdot 1 + 3 \cdot (-1) \cdot 2) = 0, \\
a_E &= \tfrac16(1 \cdot 2 \cdot 4 + 2 \cdot (-1) \cdot 1 + 3 \cdot 0 \cdot 2) = 1,
\end{aligned}
$$
所以 $\Gamma = 2A_1 + E$，与 [6.2.10](/6.2.10) 10.2.3 节用相似变换得到的结果一致。

**例 11.2.2** $\ce{NH3}$ 中 N 的 $(\mathrm{p}_x, \mathrm{p}_y, \mathrm{p}_z)$。$\mathrm{p}$ 轨道写成 $xf(r)$、$yf(r)$、$zf(r)$，N 在所有对称元素的公共点上，对称操作不改变 $r$，所以它们与 $(x, y, z)$ 的变换方式相同。若机械地套用简便规则，会以为 $C_3$ 下只有 $\mathrm{p}_z$ 不动而得 $\chi(C_3) = 1$，这是错的：$C_3$ 的矩阵（[6.2.10](/6.2.10) 例 10.2.1）对角元为 $-\frac12, -\frac12, 1$，$\chi(C_3) = 0$；$\chi(\sigma_{\mathrm{v}}) = 1 - 1 + 1 = 1$。于是 $\Gamma = (3, 0, 1)$，$a_{A_1} = \frac16(3 + 0 + 3) = 1$，$a_{A_2} = \frac16(3 + 0 - 3) = 0$，$a_E = \frac16(6 + 0 + 0) = 1$，$\Gamma = A_1 + E$。更快的办法是直接查特征标表：$z$ 属于 $A_1$，$(x, y)$ 属于 $E$，所以 $\mathrm{p}_z$ 是 $a_1$，$(\mathrm{p}_x, \mathrm{p}_y)$ 是 $e$。注意这只对中心原子成立，H 原子上的 p 轨道不能这样查表。

**例 11.2.3** $\ce{H2O}$ 的价轨道基组 $(\phi_{1\mathrm{s}}, \phi_{1\mathrm{s}'}, \phi_{2\mathrm{s}}, \phi_{2\mathrm{p}_x}, \phi_{2\mathrm{p}_y}, \phi_{2\mathrm{p}_z})$，分子在 $xz$ 平面内，$z$ 轴为 $C_2$ 轴。O 是中心原子，查 $C_{2\mathrm{v}}$ 的特征标表：$\phi_{2\mathrm{s}}$、$\phi_{2\mathrm{p}_z}$ 属于 $A_1$，$\phi_{2\mathrm{p}_x}$ 属于 $B_1$，$\phi_{2\mathrm{p}_y}$ 属于 $B_2$。两个 H 的 $1\mathrm{s}$ 用简便规则：

| $C_{2\mathrm{v}}$ | $E$ | $C_2$ | $\sigma_{\mathrm{v}}(xz)$ | $\sigma_{\mathrm{v}}'(yz)$ |
|---|---|---|---|---|
| $\Gamma_{\mathrm{H}}$ | $2$ | $0$ | $2$ | $0$ |

$a_{A_1} = \frac14(2 + 0 + 2 + 0) = 1$，$a_{A_2} = \frac14(2 + 0 - 2 - 0) = 0$，$a_{B_1} = \frac14(2 - 0 + 2 - 0) = 1$，$a_{B_2} = 0$，即 $\Gamma_{\mathrm{H}} = A_1 + B_1$。整个六维基组为

$$
\Gamma = 3A_1 + 2B_1 + B_2.
$$

所以原来的 $6 \times 6$ 久期行列式拆成一个 $3 \times 3$（三个 $a_1$ 基）、一个 $2 \times 2$（两个 $b_1$ 基）和一个 $1 \times 1$（$\phi_{2\mathrm{p}_y}$ 自成一个 $b_2$ 分子轨道，即非键的孤对轨道）。前两个块还需要知道 H 轨道的 $a_1$ 与 $b_1$ 组合的具体形式，这由投影算符给出（例 11.3.1）。

**例 11.2.4** $\ce{H2O}$ 的 $9$ 个运动自由度。由式 (11.2)：$E$ 下三个原子不动，$\chi = 3 \times 3 = 9$；$C_2$ 下只有 O 不动，$\chi = 1 \times (-1) = -1$；$\sigma_{\mathrm{v}}(xz)$（分子平面）下三个原子都不动，$\chi = 3 \times 1 = 3$；$\sigma_{\mathrm{v}}'(yz)$ 下只有 O 不动，$\chi = 1$。

$$
\begin{aligned}
a_{A_1} &= \tfrac14(9 - 1 + 3 + 1) = 3, & a_{A_2} &= \tfrac14(9 - 1 - 3 - 1) = 1, \\
a_{B_1} &= \tfrac14(9 + 1 + 3 - 1) = 3, & a_{B_2} &= \tfrac14(9 + 1 - 3 + 1) = 2,
\end{aligned}
$$
$\Gamma_{3N} = 3A_1 + A_2 + 3B_1 + 2B_2$。其中平动按 $(x, y, z)$ 变换，$\Gamma_{\text{trans}} = A_1 + B_1 + B_2$；转动按 $(R_x, R_y, R_z)$ 变换，$\Gamma_{\text{rot}} = A_2 + B_1 + B_2$。扣除后得到振动的表示

$$
\Gamma_{\text{vib}} = \Gamma_{3N} - \Gamma_{\text{trans}} - \Gamma_{\text{rot}} = 2A_1 + B_1,
$$

即 $\ce{H2O}$ 的 $3N - 6 = 3$ 个**简正模式**中有两个 $a_1$、一个 $b_1$。它们的具体形式见例 11.3.3。

:::

## 11.3. 投影算符与对称性匹配的线性组合

### 11.3.1. 投影算符

约化公式告诉我们一组基函数中含有哪些不可约表示，但不给出属于每个不可约表示的组合。

**定义 11.3.1（对称性匹配线性组合）** 由一组基函数线性组合而成、作为某个不可约表示的基的函数，称为该不可约表示的**对称性匹配线性组合**（SALC）。

**定义 11.3.2（投影算符）** 不可约表示 $\Gamma^{(l)}$（维数 $d_l$，矩阵 $D^{(l)}$）的**投影算符**为

$$
\hat{P}^{(l)}_{ij} = \frac{d_l}{h}\sum_R D^{(l)}_{ij}(R)^*\,\hat{R}. \tag{11.3}
$$

**定理 11.3.1** 设 $f^{(l')}_{j'}$ 是不可约表示 $\Gamma^{(l')}$ 的第 $j'$ 个基函数（按矩阵 $D^{(l')}$ 变换），则

$$
\hat{P}^{(l)}_{ij}\,f^{(l')}_{j'} = \delta_{ll'}\,\delta_{jj'}\,f^{(l)}_i.
$$

**证明** 由 $\hat{R}f^{(l')}_{j'} = \sum_k f^{(l')}_k D^{(l')}_{kj'}(R)$ 和广义正交定理（[6.2.10](/6.2.10) 定理 10.4.1），

$$
\hat{P}^{(l)}_{ij}f^{(l')}_{j'} = \frac{d_l}{h}\sum_k f^{(l')}_k \sum_R D^{(l)}_{ij}(R)^* D^{(l')}_{kj'}(R) = \frac{d_l}{h}\sum_k f^{(l')}_k\,\frac{h}{d_l}\,\delta_{ll'}\delta_{ik}\delta_{jj'} = \delta_{ll'}\delta_{jj'}f^{(l)}_i. \quad\square
$$

之所以称为投影算符：任何函数 $f$ 都可以展开成各不可约表示的基函数之和 $f = \sum_{l', j'} f^{(l')}_{j'}$，于是 $\hat{P}^{(l)}_{ii}f = f^{(l)}_i$，即 $\hat{P}^{(l)}_{ii}$ 把任意函数中属于 $\Gamma^{(l)}$ 第 $i$ 个分量的部分挑出来。投影得到的函数一般没有归一化，结果为零说明 $f$ 中不含这一成分。

式 (11.3) 要求事先知道不可约表示的矩阵元，不实用。与小正交定理类似，对 $i$ 求和得到只需要特征标的版本：

$$
\hat{p}^{(l)} = \sum_i \hat{P}^{(l)}_{ii} = \frac{d_l}{h}\sum_R \chi^{(l)}(R)^*\,\hat{R}, \qquad \hat{p}^{(l)}f = \sum_i f^{(l)}_i. \tag{11.4}
$$

对一维不可约表示，$\hat{p}^{(l)}$ 直接给出 SALC；对多维不可约表示，它给出该表示各个基函数之和，需要把它作用在几个不同的函数上，再把结果正交化。使用式 (11.4) 时要对每个操作分别求和，不能按类合并：同类的操作作用在同一个函数上，结果通常不同。

### 11.3.2. 分子轨道的 SALC

**例 11.3.1** $\ce{H2O}$ 中两个 H 的 $1\mathrm{s}$ 轨道。由例 11.2.3，它们给出 $A_1 + B_1$。把 $\hat{p}^{A_1}$、$\hat{p}^{B_1}$ 作用于 $\phi_{1\mathrm{s}}$（$C_2$ 与 $\sigma_{\mathrm{v}}'(yz)$ 把它变成 $\phi_{1\mathrm{s}'}$，$\sigma_{\mathrm{v}}(xz)$ 保持它不变）：

$$
\begin{aligned}
\hat{p}^{A_1}\phi_{1\mathrm{s}} &= \tfrac14(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'} + \phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'}) = \tfrac12(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'}), \\
\hat{p}^{B_1}\phi_{1\mathrm{s}} &= \tfrac14(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'} + \phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'}) = \tfrac12(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'}).
\end{aligned}
$$

归一化后（忽略两个 H 轨道之间的重叠），六维基组分成三组对称性匹配的函数：

| 不可约表示 | SALC |
|---|---|
| $A_1$ | $\phi_{2\mathrm{s}}$，$\phi_{2\mathrm{p}_z}$，$\frac{1}{\sqrt2}(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $B_1$ | $\phi_{2\mathrm{p}_x}$，$\frac{1}{\sqrt2}(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$ |
| $B_2$ | $\phi_{2\mathrm{p}_y}$ |

同一组内的函数可以相互作用形成分子轨道；不同组的函数之间哈密顿矩阵元与重叠积分都为零（11.4.4 节），所以 $6 \times 6$ 的久期行列式化为 $3 \times 3$、$2 \times 2$、$1 \times 1$ 三块。这正是 [6.2.9](/6.2.9) 9.1 节凭直觉得到的结论；完整的 $\ce{H2O}$ 分子轨道能级图在 [6.2.12](/6.2.12) 中给出。

**例 11.3.2** $\ce{NH3}$ 的价轨道 $(s_{\mathrm{A}}, s_{\mathrm{B}}, s_{\mathrm{C}}, s_{\mathrm{N}}, \mathrm{p}_x, \mathrm{p}_y, \mathrm{p}_z)$，取向同 [6.2.10](/6.2.10) 例 10.1.1（$\mathrm{H_A}$ 在 $xz$ 平面内、位于 $+x$ 一侧）。查表：$s_{\mathrm{N}}$、$\mathrm{p}_z$ 属于 $A_1$，$(\mathrm{p}_x, \mathrm{p}_y)$ 属于 $E$；三个 H 轨道给出 $A_1 + E$（例 11.2.1）。

$A_1$：六个操作把 $s_{\mathrm{A}}$ 依次变为 $s_{\mathrm{A}}$（$E$）、$s_{\mathrm{B}}$（$C_3^+$）、$s_{\mathrm{C}}$（$C_3^-$）、$s_{\mathrm{A}}$（$\sigma_{\mathrm{v}}$）、$s_{\mathrm{C}}$（$\sigma_{\mathrm{v}}'$）、$s_{\mathrm{B}}$（$\sigma_{\mathrm{v}}''$）。同类的三个反映结果各不相同，必须逐个计算。

$$
\hat{p}^{A_1}s_{\mathrm{A}} = \tfrac16(s_{\mathrm{A}} + s_{\mathrm{B}} + s_{\mathrm{C}} + s_{\mathrm{A}} + s_{\mathrm{C}} + s_{\mathrm{B}}) = \tfrac13(s_{\mathrm{A}} + s_{\mathrm{B}} + s_{\mathrm{C}}).
$$

$E$：$\chi^E = (2, -1, -1, 0, 0, 0)$，反映的项为零，

$$
\hat{p}^{E}s_{\mathrm{A}} = \tfrac26(2s_{\mathrm{A}} - s_{\mathrm{B}} - s_{\mathrm{C}}), \qquad
\hat{p}^{E}s_{\mathrm{B}} = \tfrac26(2s_{\mathrm{B}} - s_{\mathrm{C}} - s_{\mathrm{A}}).
$$
两者都属于 $E$，但不正交。令 $s_2 = \frac{1}{\sqrt6}(2s_{\mathrm{A}} - s_{\mathrm{B}} - s_{\mathrm{C}})$、$s_3' = \frac{1}{\sqrt6}(2s_{\mathrm{B}} - s_{\mathrm{C}} - s_{\mathrm{A}})$（忽略 H 轨道间的重叠），$\langle s_2 | s_3'\rangle = \frac16(-2 - 2 + 1) = -\frac12$。用 **Gram–Schmidt 正交化**：

$$
s_3' - \langle s_2 | s_3'\rangle s_2 = \tfrac{1}{\sqrt6}\left(2s_{\mathrm{B}} - s_{\mathrm{C}} - s_{\mathrm{A}} + s_{\mathrm{A}} - \tfrac12 s_{\mathrm{B}} - \tfrac12 s_{\mathrm{C}}\right) = \tfrac{3}{2\sqrt6}(s_{\mathrm{B}} - s_{\mathrm{C}}),
$$
归一化得 $s_3 = \frac{1}{\sqrt2}(s_{\mathrm{B}} - s_{\mathrm{C}})$。于是

| 不可约表示 | SALC |
|---|---|
| $A_1$ | $s_{\mathrm{N}}$，$\mathrm{p}_z$，$s_1 = \frac{1}{\sqrt3}(s_{\mathrm{A}} + s_{\mathrm{B}} + s_{\mathrm{C}})$ |
| $E$ | $(\mathrm{p}_x, \mathrm{p}_y)$；$(s_2, s_3) = \left(\frac{1}{\sqrt6}(2s_{\mathrm{A}} - s_{\mathrm{B}} - s_{\mathrm{C}}), \frac{1}{\sqrt2}(s_{\mathrm{B}} - s_{\mathrm{C}})\right)$ |

$E$ 的两组基要按分量配对：$(s_2, s_3)$ 与 $(x, y)$ 的变换矩阵完全相同（[6.2.10](/6.2.10) 10.2.3 节），所以 $s_2$ 与 $\mathrm{p}_x$ 对称性匹配，$s_3$ 与 $\mathrm{p}_y$ 对称性匹配，而 $s_2$ 与 $\mathrm{p}_y$ 的重叠为零（图 11.3.1）。因此 $7 \times 7$ 的久期行列式拆成一个 $3 \times 3$（$a_1$）和两个相同的 $2 \times 2$（$e$ 的两个分量，给出相同的能级，即二重简并的 $e$ 轨道）。

![$\ce{NH3}$ 的 H $1\mathrm{s}$ SALC 与 N 的价轨道的对称性匹配（沿 $C_3$ 轴俯视；圆的大小表示系数的绝对值，蓝色为正、红色为负）。左：$a_1$ 组合 $s_1$ 与 N 的 $2\mathrm{s}$（$2\mathrm{p}_z$ 沿视线方向，未画出）；中：$s_2$ 与 $2\mathrm{p}_x$；右：$s_3$ 与 $2\mathrm{p}_y$。](./plots/nh3-salc.py)

:::

### 11.3.3. 振动的 SALC

**例 11.3.3** $\ce{H2O}$ 的简正模式。例 11.2.4 求出 $\Gamma_{\text{vib}} = 2A_1 + B_1$。投影算符不能直接作用于 $9$ 个笛卡儿位移，因为其中混有平动和转动；改用三个内坐标的变化 $(\Delta d_1, \Delta d_2, \Delta\theta)$：两个 O–H 键长与 H–O–H 键角。

$\Delta\theta$ 在四个操作下都不变，特征标 $(1, 1, 1, 1)$，本身就是 $A_1$ 的 SALC。$\Delta d_1$、$\Delta d_2$ 被 $C_2$ 与 $\sigma_{\mathrm{v}}'(yz)$ 互换，被 $\sigma_{\mathrm{v}}(xz)$ 保持：

$$
\begin{aligned}
\hat{p}^{A_1}\Delta d_1 &= \tfrac14(\Delta d_1 + \Delta d_2 + \Delta d_1 + \Delta d_2) = \tfrac12(\Delta d_1 + \Delta d_2), \\
\hat{p}^{B_1}\Delta d_1 &= \tfrac14(\Delta d_1 - \Delta d_2 + \Delta d_1 - \Delta d_2) = \tfrac12(\Delta d_1 - \Delta d_2).
\end{aligned}
$$

| 对称性 | SALC | 名称 | 实测基频（气相） |
|---|---|---|---|
| $a_1$ | $\frac{1}{\sqrt2}(\Delta d_1 + \Delta d_2)$ | 对称伸缩振动 $\nu_1$ | $3657\,\mathrm{cm^{-1}}$ |
| $a_1$ | $\Delta\theta$ | 弯曲振动 $\nu_2$ | $1595\,\mathrm{cm^{-1}}$ |
| $b_1$ | $\frac{1}{\sqrt2}(\Delta d_1 - \Delta d_2)$ | 不对称伸缩振动 $\nu_3$ | $3756\,\mathrm{cm^{-1}}$ |

两个 $a_1$ 坐标对称性相同，真正的简正模式是它们的线性组合（以**伸缩振动**或**弯曲振动**为主），混合程度由力常数与质量决定；$b_1$ 模式只有一个，它的形状完全由对称性确定。图 11.3.2 是由简单的价力场模型计算的简正模式。

![$\ce{H2O}$ 的三个简正模式（价力场模型计算，箭头表示原子位移，O 的位移很小）。左：对称伸缩 $\nu_1$（$a_1$）；中：弯曲 $\nu_2$（$a_1$）；右：不对称伸缩 $\nu_3$（$b_1$，按分子在 $xz$ 平面内的约定）。](./plots/h2o-normal-modes.py)

:::

## 11.4. 直积

### 11.4.1. 直积表示

**定义 11.4.1（直积表示）** 设 $(\psi_1, \dots, \psi_{d_i})$ 与 $(\phi_1, \dots, \phi_{d_j})$ 分别是表示 $\Gamma_i$ 与 $\Gamma_j$ 的基，则全部乘积 $\psi_k\phi_m$（共 $d_id_j$ 个）构成一个新表示的基，这个表示称为 $\Gamma_i$ 与 $\Gamma_j$ 的**直积表示**，记作 $\Gamma_i \otimes \Gamma_j$，常简写为 $\Gamma_i\Gamma_j$。

它的矩阵是两个表示矩阵的 Kronecker 积 $D_i(R) \otimes D_j(R)$，即线性代数中的**张量积**。

**定理 11.4.1** 直积表示的特征标是两个表示特征标之积：$\chi_{\Gamma_i \otimes \Gamma_j}(R) = \chi_{\Gamma_i}(R)\,\chi_{\Gamma_j}(R)$。

**证明** $\hat{R}(\psi_k\phi_m) = \sum_{k', m'} \psi_{k'}\phi_{m'}\,D^{(i)}_{k'k}(R)\,D^{(j)}_{m'm}(R)$，对角元为 $D^{(i)}_{kk}(R)D^{(j)}_{mm}(R)$，对 $k$、$m$ 求和即得。$\square$

有了特征标，再用约化公式就能把直积分解为不可约表示。

**定义 11.4.2（全对称表示）** 特征标全为 $1$ 的一维表示称为**全对称表示**，在特征标表中总列在第一行（$A_1$、$A_{1\mathrm{g}}$、$A'$、$\Sigma^+$ 等）。

**例 11.4.1** $C_{3\mathrm{v}}$ 中的直积。$A_1$ 乘任何表示都不改变它：$A_1A_2 = A_2$，$A_1E = E$。其余：$A_2A_2 = A_1$，$A_2E = E$，$EE$ 的特征标为 $(4, 1, 0)$，约化得 $EE = A_1 + A_2 + E$。

:::

**定理 11.4.2** 两个不可约表示的直积 $\Gamma^{(l)} \otimes \Gamma^{(l')}$ 含有全对称表示，当且仅当 $\Gamma^{(l')}$ 是 $\Gamma^{(l)}$ 的复共轭；对特征标为实数的点群（化学中绝大多数点群），即当且仅当 $\Gamma^{(l)} = \Gamma^{(l')}$。此时全对称表示恰好出现一次。

**证明** 由约化公式与小正交定理，$a_{A_1} = \frac1h\sum_R \chi^{(l)}(R)\chi^{(l')}(R) = \frac1h\sum_R \big(\chi^{(l)}(R)^*\big)^*\chi^{(l')}(R)$，它等于 $1$ 当且仅当 $\chi^{(l')} = \chi^{(l)*}$，否则为 $0$。$\square$

### 11.4.2. 对称直积与反对称直积

同一个表示与自身的直积可以进一步分解。以 $E$ 的基 $(x, y)$ 为例，$EE$ 的基是 $x^2$、$xy$、$yx$、$y^2$，但查特征标表，这几个二次函数只给出 $A_1 + E$，缺少 $A_2$。原因是 $xy$ 与 $yx$ 组成对称组合 $\frac12(xy + yx)$ 与反对称组合 $\frac12(xy - yx)$；对同一组坐标，反对称组合恒为零，对应消失的 $A_2$。但若两个因子是不同的函数（例如两个电子各占 $e$ 轨道的一个分量，$\psi_1(1)\psi_2(2) - \psi_2(1)\psi_1(2)$），反对称组合不为零，这部分不能丢掉。

**定理 11.4.3** 表示 $\Gamma$ 与自身的直积分解为对称直积 $[\Gamma^2]$ 与反对称直积 $\{\Gamma^2\}$ 之和，二者的特征标为

$$
\chi_{\pm}(R) = \frac12\left[\chi(R)^2 \pm \chi(R^2)\right], \tag{11.5}
$$

$+$ 对应对称直积（维数 $\frac12 d(d+1)$），$-$ 对应反对称直积（维数 $\frac12 d(d-1)$）。

**证明** 对称组合 $\psi_k\phi_m + \psi_m\phi_k$（$k \le m$）与反对称组合 $\psi_k\phi_m - \psi_m\phi_k$（$k < m$）分别张成不变子空间。以 $D(R)$ 的特征值 $\lambda_1, \dots, \lambda_d$ 计算（可设 $D(R)$ 对角化），对称部分的特征标为 $\sum_{k \le m}\lambda_k\lambda_m = \frac12\big[(\sum_k\lambda_k)^2 + \sum_k\lambda_k^2\big]$，反对称部分为 $\sum_{k<m}\lambda_k\lambda_m = \frac12\big[(\sum_k\lambda_k)^2 - \sum_k\lambda_k^2\big]$，而 $\sum_k\lambda_k^2 = \operatorname{tr}D(R)^2 = \chi(R^2)$。$\square$

**例 11.4.2** $C_{3\mathrm{v}}$ 的 $EE$。$C_3^2 = C_3^{-1}$ 与 $C_3$ 同类，$\sigma_{\mathrm{v}}^2 = E$：

| | $E$ | $2C_3$ | $3\sigma_{\mathrm{v}}$ | 约化 |
|---|---|---|---|---|
| $\chi_+$ | $\frac12(4 + 2) = 3$ | $\frac12(1 - 1) = 0$ | $\frac12(0 + 2) = 1$ | $A_1 + E$ |
| $\chi_-$ | $\frac12(4 - 2) = 1$ | $\frac12(1 + 1) = 1$ | $\frac12(0 - 2) = -1$ | $A_2$ |

所以 $EE = [E^2] + \{E^2\} = (A_1 + E) + A_2$，常写作 $EE = A_1 + [A_2] + E$，方括号标出反对称部分。

:::

### 11.4.3. 应用一：光谱项

在轨道近似下，多电子状态由电子组态给出，而占据的轨道都是不可约表示的基，所以组态对应的状态的对称性就是这些轨道的不可约表示的直积。全满的壳层贡献全对称表示，只需考虑未满的部分。

两个电子占据同一组简并轨道（等价电子）时，总波函数必须对交换两个电子反对称（[6.2.5](/6.2.5)）：空间部分对称时自旋部分必须反对称，即单重态；空间部分反对称时自旋部分对称，即三重态。所以对称直积给出单重态，反对称直积给出三重态。

**例 11.4.3** C 原子的 $\mathrm{p}^2$ 组态。在原子的完全旋转群中，$\mathrm{P} \otimes \mathrm{P} = \mathrm{S} + \mathrm{P} + \mathrm{D}$，其中对称直积为 $\mathrm{S} + \mathrm{D}$，反对称直积为 $\mathrm{P}$（$\mathrm{P}$ 中 $L = 1$ 的三个函数就是 $\boldsymbol{r}_1 \times \boldsymbol{r}_2$ 的三个分量，对交换反对称）。允许的光谱项为 $^1\mathrm{S}$、$^1\mathrm{D}$、$^3\mathrm{P}$，与 [6.2.6](/6.2.6) 用微态表得到的结果一致。

**例 11.4.4** $\ce{O2}$ 的基组态 $\cdots(1\pi_{\mathrm{g}})^2$。在 $D_{\infty\mathrm{h}}$ 中 $\Pi_{\mathrm{g}} \otimes \Pi_{\mathrm{g}} = \Sigma_{\mathrm{g}}^+ + \Sigma_{\mathrm{g}}^- + \Delta_{\mathrm{g}}$，反对称直积是 $\Sigma_{\mathrm{g}}^-$（$\pi_x\pi_y - \pi_y\pi_x$ 对含分子轴的镜面反对称）。允许的光谱项为 $^3\Sigma_{\mathrm{g}}^-$、$^1\Delta_{\mathrm{g}}$、$^1\Sigma_{\mathrm{g}}^+$，由 Hund 规则基态是 $^3\Sigma_{\mathrm{g}}^-$，$\ce{O2}$ 因而是顺磁性的（[6.2.8](/6.2.8)）。

:::

### 11.4.4. 应用二：矩阵元何时为零

**定理 11.4.4** 设积分区域在点群的所有操作下不变（例如全空间）。积分 $\int f\,\mathrm{d}\tau$ 不为零的必要条件是：被积函数 $f$ 所属的表示含有全对称表示。

**证明** 把 $f$ 分解为各不可约表示的分量。对称操作只是变换积分变量，不改变积分值，所以 $\int f\,\mathrm{d}\tau = \int \hat{R}f\,\mathrm{d}\tau$ 对所有 $R$ 成立，对 $R$ 平均得 $\int f\,\mathrm{d}\tau = \int \hat{p}^{A_1}f\,\mathrm{d}\tau$（$\hat{p}^{A_1} = \frac1h\sum_R\hat{R}$）。若 $f$ 不含全对称分量，$\hat{p}^{A_1}f = 0$，积分为零。$\square$

由定理 11.4.2 立即得到：

- 重叠积分 $S_{ij} = \int\psi_i^*\psi_j\,\mathrm{d}\tau$ 只在 $\psi_i$ 与 $\psi_j$ 属于同一个不可约表示时才可能不为零；
- $\hat{H}$ 是全对称的，所以哈密顿矩阵元 $H_{ij} = \int\psi_i^*\hat{H}\psi_j\,\mathrm{d}\tau$ 也只在 $\psi_i$、$\psi_j$ 属于同一个不可约表示时才可能不为零。

这就是用 SALC 作基时久期行列式按不可约表示分块的原因（例 11.3.1、例 11.3.2）。对多维表示还有更强的结论：属于同一不可约表示不同分量的函数之间矩阵元也为零，同一分量之间的矩阵元与分量无关，所以 $\ce{NH3}$ 的两个 $e$ 块完全相同。

### 11.4.5. 应用三：光谱选律

电偶极跃迁的强度正比于**跃迁偶极矩** $\boldsymbol{p}_{\mathrm{fi}} = \int\psi_{\mathrm{f}}^*\,\boldsymbol{p}\,\psi_{\mathrm{i}}\,\mathrm{d}\tau$ 的模的平方（[6.2.3](/6.2.3)），其中偶极矩算符 $\boldsymbol{p} = \sum_k q_k\boldsymbol{r}_k$ 对所有带电粒子求和，它的三个分量与 $x$、$y$、$z$ 的变换方式相同。由定理 11.4.4，跃迁允许的必要条件是

$$
\Gamma_{\mathrm{f}} \otimes \Gamma_{x,y,z} \otimes \Gamma_{\mathrm{i}} \ni \text{全对称表示}，
$$

即 $\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ 含有与 $x$、$y$ 或 $z$ 相同的不可约表示；含哪一个，跃迁就沿哪个方向偏振。这是电子光谱**选择定则**的群论形式。

**例 11.4.5** $C_{2\mathrm{v}}$ 分子从 $A_1$ 基态的跃迁。$A_1 \otimes B_1 = B_1 \ni x$：$A_1 \to B_1$ 允许，沿 $x$ 偏振；$A_1 \to B_2$ 允许，沿 $y$ 偏振；$A_1 \to A_1$ 允许，沿 $z$ 偏振；$A_1 \otimes A_2 = A_2$ 不含 $x, y, z$，$A_1 \to A_2$ 是偶极禁阻的。

:::

振动跃迁的判断原理相同，只是基态振动波函数是全对称的，红外活性取决于振动模式本身是否与 $x, y, z$ 同属一个不可约表示，Raman 活性取决于它是否与二次函数（极化率分量）同属一个不可约表示，详见 [6.2.16](/6.2.16)；电子光谱的应用见 [6.2.17](/6.2.17)。

## 11.5. 子群的应用

两个**群**的**直积**也有用处。设 $h$ 阶群 $G$ 与 $h'$ 阶群 $G'$ 只有一个公共元素 $E$，且 $G$ 的每个元素与 $G'$ 的每个元素对易，则两两乘积 $RR'$ 构成一个 $hh'$ 阶群 $G'' = G \otimes G'$，称为直积群，$G$、$G'$ 都是它的**子群**（群直积的一般理论见 [1.3.2](/1.3.2) 2.8 节）。直积群中 $RR'$ 的特征标是两个因子特征标之积，$\chi(RR') = \chi(R)\chi(R')$，所以高阶群的特征标表可以由低阶群构造。

**例 11.5.1** $D_{3\mathrm{h}} = C_{3\mathrm{v}} \otimes C_{\mathrm{s}}$，其中 $C_{\mathrm{s}} = \{E, \sigma_{\mathrm{h}}\}$。$\sigma_{\mathrm{h}}$ 与 $C_{3\mathrm{v}}$ 的每个操作对易，乘积给出 $\sigma_{\mathrm{h}}C_3 = S_3$，$\sigma_{\mathrm{h}}\sigma_{\mathrm{v}} = C_2$（两个互相垂直的镜面之积是沿交线的二重轴），于是 $D_{3\mathrm{h}} = \{E, 2C_3, 3\sigma_{\mathrm{v}}, \sigma_{\mathrm{h}}, 2S_3, 3C_2\}$，阶为 $12$。例如 $z$ 在 $C_{3\mathrm{v}}$ 中属于 $A_1$，在 $C_{\mathrm{s}}$ 中对 $\sigma_{\mathrm{h}}$ 反对称（$A''$），乘积表示的特征标为 $\chi(\sigma_{\mathrm{v}}) = 1$、$\chi(C_2) = \chi(\sigma_{\mathrm{h}})\chi(\sigma_{\mathrm{v}}) = -1$、$\chi(\sigma_{\mathrm{h}}) = \chi(S_3) = -1$，这正是 $D_{3\mathrm{h}}$ 中的 $A_2''$（按 Mulliken 规则，对垂直的 $C_2$ 反对称，下标为 $2$）。

:::

子群的另一个用处是简化投影。式 (11.4) 要对每个操作求和，若改在子群中投影，操作数目少几倍。高阶群的每个不可约表示在子群中对应一个确定的（一般可约的）表示，称为相关。例如 $C_{2\mathrm{v}}$ 降到其子群 $C_2 = \{E, C_2\}$ 时，$A_1, A_2 \to A$，$B_1, B_2 \to B$。

**例 11.5.2** 用 $C_2$ 子群构造 $\ce{H2O}$ 中 H $1\mathrm{s}$ 的 SALC。$A_1$ 对应 $C_2$ 的 $A$，$B_1$ 对应 $B$：

$$
\hat{p}^{A}\phi_{1\mathrm{s}} = \tfrac12(E + C_2)\phi_{1\mathrm{s}} = \tfrac12(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'}), \qquad
\hat{p}^{B}\phi_{1\mathrm{s}} = \tfrac12(E - C_2)\phi_{1\mathrm{s}} = \tfrac12(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'}),
$$
与例 11.3.1 的结果相同，计算量减半。降低对称性时要确认：在子群中属于同一表示的高阶群表示（如 $A_1$ 与 $A_2$ 都变成 $A$）不会在所研究的基中同时出现，否则需要回到原群区分；这里两个 H 轨道只含 $A_1 + B_1$，可以放心地在 $C_2$ 中计算。

:::

## 小结

| 问题 | 工具 | 公式 |
|---|---|---|
| 本征函数怎样分类 | 定理 11.1.1 | 不可约表示的维数 $=$ 对称性要求的简并度 |
| 一组基含哪些不可约表示 | 约化公式（定理 11.2.1） | $a_l = \frac1h\sum_c g(c)\chi^{(l)}(c)^*\chi(c)$ |
| 求可约表示的特征标 | 简便规则（11.2.2 节） | 不动 $+1$、变号 $-1$、移走 $0$；$\chi_{3N} = N_{\text{unmoved}}\chi_{xyz}$ |
| 构造 SALC | 投影算符（式 (11.4)） | $\hat{p}^{(l)} = \frac{d_l}{h}\sum_R\chi^{(l)}(R)^*\hat{R}$，逐个操作求和 |
| 直积的对称性 | 定理 11.4.1、定理 11.4.3 | $\chi_{\Gamma_i\Gamma_j} = \chi_i\chi_j$；$\chi_\pm = \frac12[\chi(R)^2 \pm \chi(R^2)]$ |
| 积分是否为零 | 定理 11.4.4 | 被积函数须含全对称表示 |
| 选律 | 11.4.5 节 | $\Gamma_{\mathrm{f}}\otimes\Gamma_{\mathrm{i}}$ 含 $x, y$ 或 $z$ 的表示 |

- 典型结果：$\ce{H2O}$ 价轨道 $3A_1 + 2B_1 + B_2$，振动 $2A_1 + B_1$；$\ce{NH3}$ 的 H $1\mathrm{s}$ 为 $A_1 + E$，SALC 为 $s_1$、$(s_2, s_3)$。
- 等价电子：对称直积对应单重态，反对称直积对应三重态（$\mathrm{p}^2$：$^1\mathrm{S}$、$^1\mathrm{D}$、$^3\mathrm{P}$；$\ce{O2}$：$^3\Sigma_{\mathrm{g}}^-$、$^1\Delta_{\mathrm{g}}$、$^1\Sigma_{\mathrm{g}}^+$）。
- 子群：直积群的特征标是因子特征标之积；在子群中投影可以减少计算量。

## 思考题

1. 求平面 $\ce{BF3}$（$D_{3\mathrm{h}}$）中三个 F 的 $2\mathrm{p}_z$ 轨道（垂直于分子平面）所属的不可约表示。$D_{3\mathrm{h}}$ 的有关特征标：$A_2''$ 为 $(1, 1, -1, -1, -1, 1)$，$E''$ 为 $(2, -1, 0, -2, 1, 0)$，类的次序为 $E, 2C_3, 3C_2, \sigma_{\mathrm{h}}, 2S_3, 3\sigma_{\mathrm{v}}$。

   **答** $E$：$3$；$C_3$：三个轨道都移走，$0$；$C_2$（沿一个 B–F 键）：该 F 不动但 $\mathrm{p}_z$ 变号，$-1$；$\sigma_{\mathrm{h}}$：三个都变号，$-3$；$S_3$：移走，$0$；$\sigma_{\mathrm{v}}$：一个 F 不动且 $\mathrm{p}_z$ 不变，$+1$。$\Gamma = (3, 0, -1, -3, 0, 1)$。$a_{A_2''} = \frac{1}{12}(3 + 0 + 3 + 3 + 0 + 3) = 1$，$a_{E''} = \frac{1}{12}(6 + 0 + 0 + 6 + 0 + 0) = 1$，其余为零（可验证维数 $1 + 2 = 3$）。所以 $\Gamma = A_2'' + E''$。B 的 $2\mathrm{p}_z$ 属于 $A_2''$（与 $z$ 相同），它与 F 的 $a_2''$ 组合形成离域 π 键，$e''$ 组合是非键的。

2. 用投影算符求 $\ce{CO2}$ 两个 O 原子 $2\mathrm{p}_z$ 轨道（$z$ 为分子轴）的 SALC，并说明它们分别与 C 的哪个轨道作用。

   **答** 只需要反演 $i$：它交换两个 O，并使 $\mathrm{p}_z$ 变号（$i\,\mathrm{p}_z^{(1)} = -\mathrm{p}_z^{(2)}$）。在子群 $C_{\mathrm{i}} = \{E, i\}$ 中投影：$\hat{p}^{\mathrm{g}}\mathrm{p}_z^{(1)} = \frac12(\mathrm{p}_z^{(1)} - \mathrm{p}_z^{(2)})$，$\hat{p}^{\mathrm{u}}\mathrm{p}_z^{(1)} = \frac12(\mathrm{p}_z^{(1)} + \mathrm{p}_z^{(2)})$。前者是 $\sigma_{\mathrm{g}}^+$（两个 $\mathrm{p}_z$ 都以正瓣指向 C 时的组合），与 C 的 $2\mathrm{s}$ 作用；后者是 $\sigma_{\mathrm{u}}^+$，与 C 的 $2\mathrm{p}_z$ 作用。（两个 O 的 $\mathrm{p}_z$ 取同一个 $+z$ 方向。）

3. 用式 (11.2) 求 $\ce{NH3}$ 的振动表示，并说明各振动模式是否红外活性。

   **答** $E$：$4 \times 3 = 12$；$C_3$：只有 N 不动，$1 \times 0 = 0$；$\sigma_{\mathrm{v}}$：N 与一个 H 不动，$2 \times 1 = 2$。$\Gamma_{3N} = (12, 0, 2)$，约化：$a_{A_1} = \frac16(12 + 0 + 6) = 3$，$a_{A_2} = \frac16(12 - 6) = 1$，$a_E = \frac16(24) = 4$。扣除 $\Gamma_{\text{trans}} = A_1 + E$、$\Gamma_{\text{rot}} = A_2 + E$，得 $\Gamma_{\text{vib}} = 2A_1 + 2E$（共 $2 + 4 = 6 = 3N - 6$ 个自由度）。$A_1$ 含 $z$，$E$ 含 $(x, y)$，所以四个基频（两个 $a_1$、两个 $e$）都是红外活性的。

4. 在 $O_{\mathrm{h}}$ 中，$d^1$ 配合物 $[\ce{Ti(H2O)6}]^{3+}$ 的 $t_{2\mathrm{g}} \to e_{\mathrm{g}}$ 跃迁是否电偶极允许？实际上为什么能观察到这个吸收带？

   **答** $T_{2\mathrm{g}} \otimes E_{\mathrm{g}}$ 只含 g 表示，而 $(x, y, z)$ 属于 $T_{1\mathrm{u}}$，所以跃迁偶极矩为零，是禁阻的（Laporte 禁阻：g↔g）。观察到的吸收带很弱（摩尔吸收系数只有个位数，单位 $\mathrm{L\,mol^{-1}\,cm^{-1}}$）来自振动–电子耦合：与 $t_{1\mathrm{u}}$、$t_{2\mathrm{u}}$ 等 u 对称性的振动同时激发时，振动–电子波函数的直积可以含 $T_{1\mathrm{u}}$，跃迁变成部分允许（[6.2.17](/6.2.17)）。

5. 证明：若 $\psi_i$ 属于 $A_2$、$\psi_j$ 属于 $A_1$（$C_{3\mathrm{v}}$），则无论 $\hat{O}$ 是 $\hat{H}$ 还是偶极算符的 $z$ 分量，$\int\psi_i^*\hat{O}\psi_j\,\mathrm{d}\tau$ 都为零；而若 $\hat{O}$ 是 $\hat{L}_z$（按 $R_z$ 变换），积分可以不为零。

   **答** 被积函数的表示为 $A_2 \otimes \Gamma_{\hat{O}} \otimes A_1 = A_2 \otimes \Gamma_{\hat{O}}$。$\hat{H}$ 属于 $A_1$，$z$ 属于 $A_1$，乘积都是 $A_2$，不含全对称表示，积分为零（定理 11.4.4）。$R_z$ 属于 $A_2$，$A_2 \otimes A_2 = A_1$，含全对称表示，积分可以不为零。这正是"角动量算符可以耦合 $A_1$ 与 $A_2$ 状态"的群论说法。
