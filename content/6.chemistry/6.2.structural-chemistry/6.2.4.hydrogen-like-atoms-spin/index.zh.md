---
title: 类氢原子与电子自旋
description: 类氢原子 Schrödinger 方程的分离变量求解、量子数与简并度、位力定理与半径期望值；原子轨道的复数与实数形式、径向分布函数、量子初轨效应；电子自旋、Pauli 矩阵与两电子的单重态和三重态。
---

核电荷为 $Z$、只有一个电子的原子或离子（H、$\ce{He+}$、$\ce{Li^2+}$……）称为类氢原子（hydrogen-like atom），也称单电子原子。它没有电子–电子相互作用，是唯一能严格求解的原子：它的解给出了原子轨道、量子数和能级的全部概念，也是近似处理多电子原子（[6.2.5](/6.2.5)）与分子（[6.2.7](/6.2.7)）的出发点。[5.5.4](/5.5.4#sec-4.1.4) 已经从物理的角度推导了氢原子的能级，本章不重复全部计算，而是在第 2 章的刚性转子模型（[6.2.2](/6.2.2)）之上补齐化学需要的内容：解的性质与位力定理、原子轨道的各种图示与实函数形式、径向分布函数，以及电子自旋的算符表示与两电子自旋态的耦合。后者直接引出下一章的 Pauli 原理。

## 4.1. Schrödinger 方程的求解

### 4.1.1. 质心运动的分离

类氢原子的**哈密顿算符**包含电子与原子核两个粒子的动能和它们之间的 Coulomb 吸引：

$$
\hat H=-\frac{\hbar^2}{2m_{\mathrm{e}}}\nabla_{\mathrm{e}}^2-\frac{\hbar^2}{2m_{\mathrm{N}}}\nabla_{\mathrm{N}}^2-\frac{Ze^2}{4\pi\varepsilon_0 r},\qquad r=\lvert\boldsymbol{r}_{\mathrm{e}}-\boldsymbol{r}_{\mathrm{N}}\rvert .
$$
这是一个二体问题，与刚性转子一样引入总质量 $M=m_{\mathrm{N}}+m_{\mathrm{e}}$、**约化质量** $\mu=m_{\mathrm{N}}m_{\mathrm{e}}/M$、**质心**坐标 $\boldsymbol{R}=(m_{\mathrm{N}}\boldsymbol{r}_{\mathrm{N}}+m_{\mathrm{e}}\boldsymbol{r}_{\mathrm{e}})/M$ 和相对坐标 $\boldsymbol{r}=\boldsymbol{r}_{\mathrm{e}}-\boldsymbol{r}_{\mathrm{N}}$，哈密顿算符化为

$$
\hat H=-\frac{\hbar^2}{2M}\nabla_{\boldsymbol{R}}^2-\frac{\hbar^2}{2\mu}\nabla_{\boldsymbol{r}}^2-\frac{Ze^2}{4\pi\varepsilon_0 r}.
$$
两部分变量独立，用**分离变量法**得到两个单粒子方程：原子整体的自由平动 $-\frac{\hbar^2}{2M}\nabla_{\boldsymbol{R}}^2\psi_M=E_M\psi_M$，以及质量为 $\mu$ 的粒子在中心 Coulomb 场中的运动

$$
\Big(-\frac{\hbar^2}{2\mu}\nabla^2-\frac{Ze^2}{4\pi\varepsilon_0 r}\Big)\psi=E\psi .
\tag{4.1}
$$
即使对最轻的氢原子，质子质量也有 $m_{\mathrm{p}}\approx1836\,m_{\mathrm{e}}$，所以 $\boldsymbol{R}\approx\boldsymbol{r}_{\mathrm{N}}$、$\mu\approx m_{\mathrm{e}}$：式 (4.1) 可以看作电子绕静止于原点的原子核的运动，常直接称为电子的 Schrödinger 方程。

### 4.1.2. 角向方程

在球坐标中 $\nabla^2=\frac{1}{r}\frac{\partial^2}{\partial r^2}r+\frac{1}{r^2}\Lambda^2$，其中 $\Lambda^2$ 是只含 $\theta,\varphi$ 的 Legendre 算符（$\hat L^2=-\hbar^2\Lambda^2$）。令 $\psi(r,\theta,\varphi)=R(r)Y(\theta,\varphi)$，代入式 (4.1) 后两边乘以 $r^2/(RY)$，左边只含 $r$，右边只含 $\theta,\varphi$，两边必须等于同一常数，记作 $l(l+1)$：

$$
\Lambda^2 Y=-l(l+1)Y,\qquad
\frac{1}{r}\frac{\mathrm{d}^2(rR)}{\mathrm{d}r^2}+\frac{2\mu}{\hbar^2}\Big(E+\frac{Ze^2}{4\pi\varepsilon_0 r}\Big)R-\frac{l(l+1)}{r^2}R=0 .
$$
角向方程与势能无关，正是刚性转子已经解过的方程（[6.2.2](/6.2.2)），解是**球面调和函数**

$$
Y_l^{m_l}(\theta,\varphi)=\Theta_{l m_l}(\theta)\,\Phi_{m_l}(\varphi),\qquad
\Phi_{m_l}=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{\mathrm{i}m_l\varphi},\qquad
\Theta_{l m_l}\propto P_l^{\lvert m_l\rvert}(\cos\theta),
$$
$l=0,1,2,\dots$ 是**角量子数**，$m_l=0,\pm1,\dots,\pm l$ 是**磁量子数**，$P_l^{\lvert m_l\rvert}$ 是**连带 Legendre 函数**。因此任何中心力场中的粒子，角向部分都相同；不同的势能只改变径向部分。

### 4.1.3. 径向方程与能级

令 $u(r)=rR(r)$，径向方程化为一维 Schrödinger 方程的形式

$$
-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2u}{\mathrm{d}r^2}+V_{\mathrm{eff}}(r)\,u=Eu,\qquad
V_{\mathrm{eff}}(r)=-\frac{Ze^2}{4\pi\varepsilon_0 r}+\frac{l(l+1)\hbar^2}{2\mu r^2}.
\tag{4.2}
$$
$V_{\mathrm{eff}}$ 是**有效势能**：第一项是 Coulomb 吸引，第二项是转动能，相当于离心排斥。由两者的竞争可以定性地得到解在原点附近的行为：

- $l>0$ 时，$r\to0$ 处离心排斥（$\propto1/r^2$）压倒 Coulomb 吸引（$\propto1/r$），电子被推离原子核，$R(r)\to0$；
- $l=0$ 时没有离心项，$R(0)$ 可以不为零：s 电子在原子核处有非零的概率密度。

![氢原子（$Z = 1$）的有效势能 $V_{\mathrm{eff}}(r)$（原子单位），水平线为能级 $E_n = -1/(2n^2)$。$l > 0$ 时离心项在原子核附近形成排斥的势垒，$l$ 越大，势阱越浅、越靠外](./plots/effective-potential.py)

求 $E<0$ 的束缚态解，要求 $R$ 在原点有限、在无穷远处趋于零，归一化的径向函数为

$$
R_{nl}(r)=\sqrt{\Big(\frac{2Z}{na}\Big)^3\frac{(n-l-1)!}{2n\,(n+l)!}}\;\rho^l\,\mathrm{e}^{-\rho/2}\,L_{n-l-1}^{(2l+1)}(\rho),\qquad
\rho=\frac{2Zr}{na},\quad a=\frac{4\pi\varepsilon_0\hbar^2}{\mu e^2},
\tag{4.3}
$$
其中 $L_{k}^{(\alpha)}$ 是 $k$ 次的连带（广义）Laguerre 多项式（较早的文献写作 $L_{n+l}^{2l+1}$，归一化系数相应不同）。$L_{n-l-1}^{(2l+1)}$ 有 $n-l-1$ 个正实根，所以 $R_{nl}$ 有 $n-l-1$ 个**径向节点**；$\rho^l$ 因子体现了上面的渐近分析。

把 $\mu$ 换成 $m_{\mathrm{e}}$，$a$ 就成为 **Bohr 半径**

$$
a_0=\frac{4\pi\varepsilon_0\hbar^2}{m_{\mathrm{e}}e^2}\approx52.92\,\mathrm{pm}.
$$
求解过程中得到的能量本征值为

$$
E_n=-\frac{Z^2\mu e^4}{32\pi^2\varepsilon_0^2\hbar^2}\frac{1}{n^2}\approx-\frac{Z^2}{2n^2}\frac{e^2}{4\pi\varepsilon_0a_0}=-\frac{Z^2}{2n^2}E_{\mathrm{h}},\qquad n=1,2,\dots
\tag{4.4}
$$
$n$ 是**主量子数**，它限制 $l=0,1,\dots,n-1$。$E_{\mathrm{h}}=e^2/(4\pi\varepsilon_0a_0)\approx27.211\,\mathrm{eV}$ 是 Hartree 能量，即原子单位制中的能量单位（[6.2.1](/6.2.1)），所以在原子单位中 $E_n=-Z^2/(2n^2)$，氢原子基态能量为 $-\frac12E_{\mathrm{h}}\approx-13.6\,\mathrm{eV}$。类氢原子能级的特点：

- 只与 $n$ 有关，与 $l$、$m_l$ 无关；
- 基态能量有限（$n=1$），即存在**零点能**，原子不会塌缩；
- 随 $n$ 增大，能级间隔减小，$n\to\infty$ 时趋于电离限 $E=0$。

## 4.2. 解的性质

### 4.2.1. 量子数与简并度

类氢原子的电子本征函数为

$$
\psi_{nlm_l}(r,\theta,\varphi)=R_{nl}(r)\,Y_l^{m_l}(\theta,\varphi),
$$
径向部分由 $n,l$ 决定，角向部分由 $l,m_l$ 决定。它们满足正交归一关系

$$
\int_0^\infty R_{nl}R_{n'l}\,r^2\,\mathrm{d}r=\delta_{nn'}\ (\text{同一 }l),\qquad
\langle Y_l^{m_l}\vert Y_{l'}^{m_l'}\rangle=\delta_{ll'}\delta_{m_lm_l'},\qquad
\langle\psi_{nlm_l}\vert\psi_{n'l'm_l'}\rangle=\delta_{nn'}\delta_{ll'}\delta_{m_lm_l'} .
$$
注意径向函数只在 $l$ 相同时才互相正交：不同 $l$ 的正交由角向部分保证。三个量子数的意义（[5.5.4](/5.5.4#def-4.1.1)）：

| 量子数 | 取值 | 决定 |
|---|---|---|
| **主量子数** $n$ | $1,2,3,\dots$ | 能级 $E_n=-\frac{Z^2}{2n^2}E_{\mathrm{h}}\approx-13.6\,\mathrm{eV}\cdot Z^2/n^2$ |
| **角量子数** $l$ | $0,1,\dots,n-1$ | 轨道角动量的大小 $\lvert\boldsymbol{L}\rvert=\sqrt{l(l+1)}\,\hbar$ |
| **磁量子数** $m_l$ | $0,\pm1,\dots,\pm l$ | 轨道角动量的 $z$ 分量 $L_z=m_l\hbar$ |

由式 (4.4) 可以得到氢原子（$Z=1$）的谱线公式

$$
\tilde\nu=\frac{E_{n_2}-E_{n_1}}{hc}=R_\infty\Big(\frac{1}{n_1^2}-\frac{1}{n_2^2}\Big),\qquad R_\infty=\frac{E_{\mathrm{h}}}{2hc}\approx1.0974\times10^{7}\,\mathrm{m^{-1}},
$$
形式与系数都与实验总结的 Rydberg 公式一致（理论值中的 $\mu\approx m_{\mathrm{e}}$ 换回真实的约化质量，就得到氢的 $R_{\mathrm{H}}=R_\infty\mu/m_{\mathrm{e}}$）。**Rydberg 常量**由此获得了微观解释。

每个波函数有 $l$ 个角向节面（**节面**或节锥面）和 $n-l-1$ 个**径向节点**，共 $n-1$ 个节点。由于能级只与 $n$ 有关（这是 $1/r$ 势特有的，见 §4.2.3），能级 $E_n$ 的**简并**度为

$$
g_n=\sum_{l=0}^{n-1}(2l+1)=n^2 .
$$
计入电子自旋（§4.4）后再乘以 2。

### 4.2.2. 位力定理

位置算符与动量算符不对易，所以 $\psi_{nlm_l}$ 不是动能算符或势能算符的本征函数，但可以求它们的期望值。利用 $\langle 1/r\rangle$（§4.2.3）得

$$
\langle V\rangle=-\frac{Ze^2}{4\pi\varepsilon_0}\Big\langle\frac1r\Big\rangle=-\frac{Z^2}{n^2}\frac{e^2}{4\pi\varepsilon_0a_0},\qquad
\langle T\rangle=E_n-\langle V\rangle=\frac{Z^2}{2n^2}\frac{e^2}{4\pi\varepsilon_0a_0}=-\frac12\langle V\rangle .
$$
动能与势能的这一关系对应经典力学中的位力定理（又称维里定理）。

**定理 4.2.1（位力定理）** 由 $N$ 个粒子组成、运动保持在有限区域内的孤立体系，粒子受力为 $\boldsymbol{F}_i$、位矢为 $\boldsymbol{r}_i$，则总动能的时间平均值 $\bar T$ 满足

$$
\bar T=-\frac12\overline{\sum_i\boldsymbol{F}_i\cdot\boldsymbol{r}_i}.
$$
若 $\boldsymbol{F}_i=-\partial V/\partial\boldsymbol{r}_i$，且势能 $V$ 是坐标的 $k$ 次齐次函数，则

$$
2\bar T=k\,\bar V .
\tag{4.5}
$$

**证明** 考察 $G=\sum_i\boldsymbol{p}_i\cdot\boldsymbol{r}_i$。由 $\dot{\boldsymbol{p}}_i=\boldsymbol{F}_i$，

$$
\frac{\mathrm{d}G}{\mathrm{d}t}=\sum_i\big(\dot{\boldsymbol{p}}_i\cdot\boldsymbol{r}_i+\boldsymbol{p}_i\cdot\dot{\boldsymbol{r}}_i\big)=\sum_i\boldsymbol{F}_i\cdot\boldsymbol{r}_i+\sum_i m_iv_i^2=\sum_i\boldsymbol{F}_i\cdot\boldsymbol{r}_i+2T .
$$
在时间间隔 $\tau$ 内取平均，左边为 $[G(\tau)-G(0)]/\tau$。运动有界时 $G$ 有界，令 $\tau\to\infty$，左边趋于零，即得 $2\bar T+\overline{\sum_i\boldsymbol{F}_i\cdot\boldsymbol{r}_i}=0$。若 $V$ 是 $k$ 次齐次函数，由 Euler 齐次函数定理 $\sum_i\boldsymbol{r}_i\cdot\partial V/\partial\boldsymbol{r}_i=kV$，于是 $2\bar T=k\bar V$。$\square$

量子力学中有完全相同的结论，时间平均换成定态中的期望值：对能量本征态 $\psi$，任何算符 $\hat G$ 都满足 $\langle\psi\vert[\hat H,\hat G]\vert\psi\rangle=(E-E)\langle\psi\vert\hat G\vert\psi\rangle=0$；取 $\hat G=\sum_i\boldsymbol{r}_i\cdot(-\mathrm{i}\hbar\nabla_i)$，计算对易子（[6.2.1](/6.2.1)）得 $[\hat H,\hat G]=-\mathrm{i}\hbar\,\big(2\hat T-\sum_i\boldsymbol{r}_i\cdot\nabla_iV\big)$，从而 $2\langle T\rangle=\langle\sum_i\boldsymbol{r}_i\cdot\nabla_iV\rangle=k\langle V\rangle$。

Coulomb 势 $V\propto r^{-1}$ 的 $k=-1$，于是

$$
2\langle T\rangle=-\langle V\rangle,\qquad E=\langle T\rangle+\langle V\rangle=\tfrac12\langle V\rangle=-\langle T\rangle .
\tag{4.6}
$$
这一关系对任何只含 Coulomb 相互作用的体系的精确定态都成立，包括多电子原子和（在核构型平衡时的）分子，[6.2.7](/6.2.7) 讨论化学键的成因时还要用到它。谐振子 $V\propto x^2$ 的 $k=2$，给出 $\langle T\rangle=\langle V\rangle$。

### 4.2.3. 半径的期望值

原子轨道的径向延展可以用 $r$ 的期望值衡量：

$$
\langle r\rangle_{nl}=\frac{n^2a_0}{Z}\Big[1+\frac12\Big(1-\frac{l(l+1)}{n^2}\Big)\Big]=\frac{a_0}{2Z}\big[3n^2-l(l+1)\big].
\tag{4.7}
$$
主要由 $n^2$ 决定；同一 $n$ 下，$l$ 越大平均半径越小（例如 $\langle r\rangle_{2\mathrm{s}}=6a_0/Z$，$\langle r\rangle_{2\mathrm{p}}=5a_0/Z$）。这似乎与角动量带来的离心排斥相矛盾，原因在于径向节点数 $n-l-1$ 随 $l$ 增大而减少：节点少的函数不必向外"铺开"，轨道反而收缩。

$1/r$ 的期望值只与 $n$ 有关：

$$
\Big\langle\frac1r\Big\rangle_{nl}=\frac{Z}{n^2a_0}.
\tag{4.8}
$$
这与能级的 $n^2$ 重简并是一致的：势能 $V\propto1/r$，所以 $n$ 相同的状态势能期望值相同；再由位力定理 $\langle T\rangle=-\frac12\langle V\rangle$，总能量也只与 $n$ 有关。

## 4.3. 原子轨道

### 4.3.1. 原子轨道的图示

类氢原子的单电子波函数 $\psi_{nlm_l}$ 称为**原子轨道**，多电子原子中的近似单电子波函数（[6.2.5](/6.2.5)）沿用这一名称。按角量子数，$l=0,1,2,3,\dots$ 的轨道记为 s、p、d、f……（来自早期光谱学的谱线名称 sharp、principal、diffuse、fundamental）。$\psi$ 是三维空间的函数，有几种常用的表示：

- 灰度（点密度）图：用点的疏密表示 $\lvert\psi\rvert^2$，即**电子云**图；
- 边界面图：取一个曲面，使面内找到电子的总概率为定值（如 90%）；等值面图取 $\lvert\psi\rvert$ 为定值的曲面。两者都把轨道的形状直观化，曲面按 $\psi$ 的正负着色；
- 等值线图：在指定的截面上把 $\psi$ 或 $\lvert\psi\rvert^2$ 相等的点连成线，或用连续的颜色表示数值。

因为 $\psi_{nlm_l}=R_{nl}Y_l^{m_l}$，也常把径向分布与角向分布分开画。[6.1.2](/6.1.2#sec-2.2.4) 已给出氢原子轨道在 $xz$ 平面内的等值线图与 p、d 轨道的角度分布曲面，下面补充径向分布函数和 f 轨道。

### 4.3.2. 径向分布函数

径向分布可以画 $R_{nl}(r)$ 或 $\lvert R_{nl}(r)\rvert^2$ 对 $r$ 的图，两者都能清楚地显示 $n-l-1$ 个径向节点。更常用的是在 $r$ 到 $r+\mathrm{d}r$ 的球壳内找到电子的概率：

$$
P(r)\,\mathrm{d}r=\int_0^\pi\!\!\int_0^{2\pi}\lvert R_{nl}(r)\rvert^2\lvert Y_l^{m_l}\rvert^2 r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi\;\mathrm{d}r=\lvert R_{nl}(r)\rvert^2r^2\,\mathrm{d}r ,
$$
$P(r)=r^2R_{nl}^2$ 就是**径向分布函数**（[5.5.4](/5.5.4#def-4.1.2)）。它与 $\lvert R_{nl}\rvert^2$ 有本质的不同：多出的 $r^2$ 是球壳的面积因子。径向分布函数有 $n-l-1$ 个零点（节点）和 $n-l$ 个极大值，峰的位置与高低随 $n,l$ 变化，这是讨论多电子原子中屏蔽与钻穿的依据（[6.2.5](/6.2.5)）。

![氢原子 $n = 1, 2, 3$ 的径向函数 $R_{nl}(r)$（上）与径向分布函数 $r^2R_{nl}^2$（下）。$l = 0$ 的 $R_{nl}$ 在原子核处不为零，$l > 0$ 的为零；虚线标出平均半径 $\langle r\rangle_{nl}$，同一 $n$ 下 $l$ 越大越靠内](./plots/radial-functions.py)

**例 4.3.1（1s 轨道的最概然半径）** 取 $\mu\approx m_{\mathrm{e}}$，1s 轨道的径向分布函数为

$$
P(r)=4\Big(\frac{Z}{a_0}\Big)^3r^2\,\mathrm{e}^{-2Zr/a_0}.
$$
它只有一个极大值。由 $\mathrm{d}P/\mathrm{d}r=0$ 得 $2r-2Zr^2/a_0=0$，即最概然半径 $r_{\max}=a_0/Z$。对氢原子 $r_{\max}=a_0$：Bohr 半径就是氢原子基态电子云的最概然半径，而平均半径 $\langle r\rangle=\frac32a_0$ 更大一些。注意 s 轨道的 $\lvert R\rvert^2$ 在原子核处最大，但径向分布函数在那里为零。

### 4.3.3. 量子初轨效应

由径向节点数 $n-l-1$ 可知，每个角动量第一次出现时（每个 $n$ 允许的最大 $l=n-1$）的轨道，即 1s、2p、3d、4f，没有径向节点。

**定义 4.3.1** 1s、2p、3d、4f 等 $l=n-1$ 的轨道没有径向节点，不必与同角动量的内层轨道正交，因而相对收缩、靠近原子核，由此产生的一系列结构与化学性质上的特点称为**量子初轨效应**。

例如，2p 轨道没有径向节点，平均半径与 2s 非常接近（真实原子中两者的径向分布几乎重叠），所以第二周期元素容易形成 $\mathrm{sp}^n$ 杂化，有机化学因此丰富多彩；而第三周期以后 $n\mathrm{p}$ 与 $n\mathrm{s}$ 的径向分布差别变大，杂化不再那样有效。3d 与 4f 的紧缩同样解释了第一过渡系与镧系的许多特殊性（如 4f 电子几乎不参与成键）。系统的讨论见 Z. L. Wang 等，*Chem. Eur. J.* 2020, 26, 15558。

### 4.3.4. 角向分布：s、p、d、f 轨道

角向部分 $Y_l^{m_l}$ 决定了轨道的形状和方向，它们在空间的伸展方向与相位对讨论化学键和化学反应非常重要。角向分布有两种画法：波函数角度分布图是从原点沿每个方向 $(\theta,\varphi)$ 引长度为 $\lvert Y\rvert$ 的线段，端点构成的曲面上标出 $Y$ 的正负；电子云角度分布图用 $\lvert Y\rvert^2$ 作长度，曲面更"瘦"，没有正负。

s 轨道（$l=0$）是球对称的。s 电子没有轨道角动量，在原子核处概率密度不为零（但径向分布函数为零）。按经典力学，没有角动量的电子会在 Coulomb 吸引下落入原子核；量子力学中 s 态之所以稳定，是波函数中动能与势能竞争的结果：要使势能趋于 $-\infty$，波函数须收缩成 $\delta(\boldsymbol{r})$，但此时曲率趋于无穷、动能趋于无穷；要使动能趋于零，波函数须平坦地铺满整个空间，势能又很不利。1s 轨道是两者的最优折中，它的能量就是氢原子的零点能。

p 轨道（$l=1$）的复数形式是 $L_z$ 的本征函数，适合描述原子和线性分子：

$$
\mathrm{p}_0=\sqrt{\frac{3}{4\pi}}R_{n1}\cos\theta,\qquad
\mathrm{p}_{\pm1}=\mp\sqrt{\frac{3}{8\pi}}R_{n1}\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\varphi}.
$$
$m_l$ 与 $-m_l$ 的两个复函数简并，它们的线性组合仍是同一能级的本征函数。组合成**实原子轨道**，分别沿 $x,y,z$ 轴伸展，适合非线性分子：

$$
\mathrm{p}_x=\frac{1}{\sqrt2}(\mathrm{p}_{-1}-\mathrm{p}_{+1})=\sqrt{\frac{3}{4\pi}}R_{n1}\frac{x}{r},\qquad
\mathrm{p}_y=\frac{\mathrm{i}}{\sqrt2}(\mathrm{p}_{-1}+\mathrm{p}_{+1})=\sqrt{\frac{3}{4\pi}}R_{n1}\frac{y}{r},\qquad
\mathrm{p}_z=\mathrm{p}_0=\sqrt{\frac{3}{4\pi}}R_{n1}\frac{z}{r}.
$$
实轨道不再是 $\hat L_z$ 的本征函数（它们是 $m_l=\pm1$ 的等权叠加），但仍是 $\hat H$ 和 $\hat L^2$ 的本征函数。

d 轨道（$l=2$）的复数形式绕 $z$ 轴旋转对称（$\lvert Y\rvert$ 与 $\varphi$ 无关），化学中更常用由 $\mathrm{d}_{\pm m}$ 组合得到的实数形式：

$$
\begin{aligned}
\mathrm{d}_{z^2}&=\sqrt{\frac{5}{16\pi}}R_{n2}\frac{3z^2-r^2}{r^2},&
\mathrm{d}_{x^2-y^2}&=\sqrt{\frac{15}{16\pi}}R_{n2}\frac{x^2-y^2}{r^2},\\
\mathrm{d}_{xy}&=\sqrt{\frac{15}{4\pi}}R_{n2}\frac{xy}{r^2},&
\mathrm{d}_{yz}&=\sqrt{\frac{15}{4\pi}}R_{n2}\frac{yz}{r^2},\qquad
\mathrm{d}_{zx}=\sqrt{\frac{15}{4\pi}}R_{n2}\frac{zx}{r^2}.
\end{aligned}
$$
其中 $\mathrm{d}_{z^2}=\mathrm{d}_0$ 本身是实函数，其余四个分别由 $\mathrm{d}_{\pm2}$、$\mathrm{d}_{\pm1}$ 的和与差得到。轨道的下标就是角度部分的直角坐标表达式，这正是后面判断轨道对称性（[6.2.10](/6.2.10)）和晶体场分裂（[6.2.13](/6.2.13)）的依据。

f 轨道（$l=3$）的七个实函数有几种常用的组合方式。一般组合（general set）为

$$
\begin{gathered}
\mathrm{f}_{z^3}\propto\frac{z(5z^2-3r^2)}{r^3},\quad
\mathrm{f}_{xz^2}\propto\frac{x(5z^2-r^2)}{r^3},\quad
\mathrm{f}_{yz^2}\propto\frac{y(5z^2-r^2)}{r^3},\quad
\mathrm{f}_{xyz}\propto\frac{xyz}{r^3},\\
\mathrm{f}_{z(x^2-y^2)}\propto\frac{z(x^2-y^2)}{r^3},\quad
\mathrm{f}_{x(x^2-3y^2)}\propto\frac{x(x^2-3y^2)}{r^3},\quad
\mathrm{f}_{y(3x^2-y^2)}\propto\frac{y(3x^2-y^2)}{r^3},
\end{gathered}
$$
前三个对应 $m_l=0,\pm1$，中间两个对应 $\pm2$，最后两个对应 $\pm3$。立方场中的配合物常用另一套"立方组合"（cubic set），两套之间是线性变换。

![七个实 f 轨道（一般组合）的角度分布曲面 $\lvert Y(\theta, \varphi)\rvert$，按 $Y$ 的符号着色（红色为正，蓝色为负）。每个 f 轨道有 3 个角向节面（平面或圆锥面）](./plots/f-orbitals-3d.py)

## 4.4. 电子自旋

### 4.4.1. 自旋的提出

1922 年的 **Stern–Gerlach 实验**中，中性银原子束经过不均匀磁场后裂分为两束（[5.5.4](/5.5.4#sec-4.2.2)）。磁矩与粒子质量成反比，原子核的磁矩比电子小约三个数量级，所以裂分来自电子的磁矩，并反映了角动量的空间量子化。问题在于裂分成两束：若来自轨道角动量，应有 $2l+1=2$，即 $l=\frac12$，而轨道角量子数只能是整数。

1925 年，Uhlenbeck 与 Goudsmit 提出电子具有内禀角动量，即**电子自旋**：自旋角动量的大小由**自旋量子数** $s=\frac12$ 决定，$z$ 分量由**自旋磁量子数** $m_s=\pm\frac12$ 决定，自旋产生的磁矩与磁场相互作用（[6.2.6](/6.2.6)）。这一假设完美解释了 Stern–Gerlach 实验。自旋是电子的内禀性质，虽然可以用角动量理论完整描述，但不能理解为带电小球绕自身轴的自转：[6.2.6](/6.2.6) 将看到，自旋磁矩与自旋角动量之比就不同于经典的轨道运动。

于是完整描述一个电子状态的波函数包括空间部分和自旋部分。

**定义 4.4.1** 单个电子的空间波函数与自旋波函数的乘积

$$
\psi_{nlm_lm_s}(x,y,z,\omega)=\psi_{nlm_l}(x,y,z)\,\chi_{m_s}(\omega)
$$
称为**自旋轨道**，其中 $\omega$ 表示自旋坐标。类氢原子的自旋轨道由四个量子数 $n,l,m_l,m_s$ 确定。

自旋的性质与轨道角动量完全相同：自旋算符 $\hat{\boldsymbol{S}}=(\hat S_x,\hat S_y,\hat S_z)$ 满足角动量的对易关系 $[\hat S_x,\hat S_y]=\mathrm{i}\hbar\hat S_z$（及其轮换），且

$$
\hat{\boldsymbol{S}}^2\chi_{m_s}=s(s+1)\hbar^2\chi_{m_s},\qquad \hat S_z\chi_{m_s}=m_s\hbar\chi_{m_s}.
$$
所以单个电子的自旋角动量大小为 $\sqrt{s(s+1)}\,\hbar=\frac{\sqrt3}{2}\hbar$，$z$ 分量为 $S_z=\pm\frac12\hbar$。

### 4.4.2. 自旋算符的矩阵表示

自旋只有两个状态，自旋算符可以用 $2\times2$ 矩阵表示。

**定义 4.4.2（Pauli 矩阵）** 矩阵

$$
\sigma_x=\begin{bmatrix}0&1\\1&0\end{bmatrix},\qquad
\sigma_y=\begin{bmatrix}0&-\mathrm{i}\\\mathrm{i}&0\end{bmatrix},\qquad
\sigma_z=\begin{bmatrix}1&0\\0&-1\end{bmatrix}
$$
称为 **Pauli 矩阵**。单个电子的自旋算符为 $\hat{\boldsymbol{S}}=\frac{\hbar}{2}(\sigma_x,\sigma_y,\sigma_z)$。

这里采用的表象是 $\hat S_z$ 的两个本征态，自旋向上与自旋向下分别记为 $\alpha$ 与 $\beta$（或 $\uparrow$、$\downarrow$）：

$$
\Big\vert m_s=\tfrac12\Big\rangle=\vert\alpha\rangle=\begin{bmatrix}1\\0\end{bmatrix},\qquad
\Big\vert m_s=-\tfrac12\Big\rangle=\vert\beta\rangle=\begin{bmatrix}0\\1\end{bmatrix},
$$
它们正交归一：$\langle\alpha\vert\alpha\rangle=\langle\beta\vert\beta\rangle=1$，$\langle\alpha\vert\beta\rangle=0$。直接做矩阵乘法得

$$
\sigma_x\alpha=\beta,\quad\sigma_y\alpha=\mathrm{i}\beta,\quad\sigma_z\alpha=\alpha;\qquad
\sigma_x\beta=\alpha,\quad\sigma_y\beta=-\mathrm{i}\alpha,\quad\sigma_z\beta=-\beta .
\tag{4.9}
$$
于是 $\hat S_z\alpha=\frac\hbar2\alpha$、$\hat S_z\beta=-\frac\hbar2\beta$。又因每个 Pauli 矩阵的平方都是单位矩阵，

$$
\hat{\boldsymbol{S}}^2=\frac{\hbar^2}{4}(\sigma_x^2+\sigma_y^2+\sigma_z^2)=\frac{3\hbar^2}{4}\begin{bmatrix}1&0\\0&1\end{bmatrix},
$$
作用于任何自旋态都给出 $s(s+1)\hbar^2=\frac34\hbar^2$，符合角动量的性质。

### 4.4.3. 两电子体系的自旋：单重态与三重态

两个电子的总自旋算符为 $\hat{\boldsymbol{S}}=\hat{\boldsymbol{S}}_1+\hat{\boldsymbol{S}}_2$，$\hat S_z=\hat S_{1z}+\hat S_{2z}$，下标表示电子。每个算符只作用于同一电子的自旋函数。两个电子各有 $\alpha,\beta$ 两种状态，乘积函数有四个：

$$
\alpha(1)\alpha(2),\qquad\beta(1)\beta(2),\qquad\alpha(1)\beta(2),\qquad\beta(1)\alpha(2).
$$
它们都是 $\hat S_z$ 的本征函数，本征值分别为 $\hbar$、$-\hbar$、$0$、$0$，例如

$$
\hat S_z\,\alpha(1)\alpha(2)=\big[\hat S_{1z}\alpha(1)\big]\alpha(2)+\alpha(1)\big[\hat S_{2z}\alpha(2)\big]=\hbar\,\alpha(1)\alpha(2).
$$
再看 $\hat{\boldsymbol{S}}^2=\hat{\boldsymbol{S}}_1^2+\hat{\boldsymbol{S}}_2^2+2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2$，其中前两项各给出 $\frac34\hbar^2$，交叉项为

$$
2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2=\frac{\hbar^2}{2}\big(\sigma_{1x}\sigma_{2x}+\sigma_{1y}\sigma_{2y}+\sigma_{1z}\sigma_{2z}\big).
$$
用式 (4.9) 逐项计算：

$$
\begin{aligned}
2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2\,\alpha(1)\alpha(2)&=\frac{\hbar^2}{2}\big[\beta\beta+(\mathrm{i}\beta)(\mathrm{i}\beta)+\alpha\alpha\big]=\frac{\hbar^2}{2}\alpha(1)\alpha(2),\\
2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2\,\alpha(1)\beta(2)&=\frac{\hbar^2}{2}\big[\beta\alpha+(\mathrm{i}\beta)(-\mathrm{i}\alpha)-\alpha\beta\big]=\frac{\hbar^2}{2}\big[2\beta(1)\alpha(2)-\alpha(1)\beta(2)\big],
\end{aligned}
$$
（方括号中省略了电子编号，前一个因子属于电子 1。）所以 $\hat{\boldsymbol{S}}^2\alpha(1)\alpha(2)=(\frac34+\frac34+\frac12)\hbar^2\alpha(1)\alpha(2)=2\hbar^2\alpha(1)\alpha(2)$，同理 $\hat{\boldsymbol{S}}^2\beta(1)\beta(2)=2\hbar^2\beta(1)\beta(2)$：它们对应 $S(S+1)=2$，即 $S=1$、$M_S=\pm1$。但 $\alpha(1)\beta(2)$ 与 $\beta(1)\alpha(2)$ 不是 $\hat{\boldsymbol{S}}^2$ 的本征函数：交叉项把一个变成另一个。上式提示取它们的对称与反对称组合：

$$
2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2\,\frac{\alpha\beta\pm\beta\alpha}{\sqrt2}=\frac{\hbar^2}{2}\cdot\frac{(2\beta\alpha-\alpha\beta)\pm(2\alpha\beta-\beta\alpha)}{\sqrt2}
=\begin{cases}\dfrac{\hbar^2}{2}\,\dfrac{\alpha\beta+\beta\alpha}{\sqrt2},\\[2ex]-\dfrac{3\hbar^2}{2}\,\dfrac{\alpha\beta-\beta\alpha}{\sqrt2}.\end{cases}
$$
于是对称组合的 $\hat{\boldsymbol{S}}^2$ 本征值为 $(\frac32+\frac12)\hbar^2=2\hbar^2$（$S=1$），反对称组合为 $(\frac32-\frac32)\hbar^2=0$（$S=0$），两者的 $M_S$ 都是 0。

**定义 4.4.3** 两电子体系总自旋的本征态分为两类。总自旋 $S=1$ 的三个态

$$
\chi_{1,1}=\alpha(1)\alpha(2),\qquad
\chi_{1,0}=\frac{1}{\sqrt2}\big[\alpha(1)\beta(2)+\beta(1)\alpha(2)\big],\qquad
\chi_{1,-1}=\beta(1)\beta(2)
$$
（$M_S=1,0,-1$）称为**三重态**，它们在交换两个电子时都是对称的；总自旋 $S=0$ 的态

$$
\chi_{0,0}=\frac{1}{\sqrt2}\big[\alpha(1)\beta(2)-\beta(1)\alpha(2)\big]
$$
称为**单重态**，它在交换两个电子时是反对称的。

单重态与三重态构成两电子自旋态的完整正交归一基。"多重度" $2S+1$ 等于 $M_S$ 可取值的个数，这正是光谱项左上标的来源（[6.2.6](/6.2.6)）。等价地，也可以在四个乘积函数的表象中写出 $\hat{\boldsymbol{S}}^2$ 的 $4\times4$ 矩阵，对角化后得到同样的结果（思考题 4）。值得注意的是：$\alpha(1)\beta(2)$ 并不表示"两个电子自旋相反"的确定状态，自旋配对的电子对处于反对称的单重态 $\chi_{0,0}$；三重态的 $\chi_{1,0}$ 虽然 $M_S=0$，却是"自旋平行"的状态（总自旋 $S=1$）。下一章将看到，自旋态的交换对称性通过 Pauli 原理决定了空间波函数的对称性，进而决定能量。

## 小结

- 类氢原子的 Schrödinger 方程分离为质心平动与相对运动；在中心力场中分离变量，角向部分是球面调和函数（与刚性转子相同），径向部分由有效势能 (4.2) 决定，解为式 (4.3)。
- 解的结果：

  | 项目 | 结果 |
  |---|---|
  | 波函数 | $\psi_{nlm_l}=R_{nl}(r)Y_l^{m_l}(\theta,\varphi)$ |
  | 能级 | $E_n=-\frac{Z^2}{2n^2}E_{\mathrm{h}}$（$\mu\approx m_{\mathrm{e}}$），简并度 $n^2$ |
  | 量子数 | $n=1,2,\dots$；$l=0,\dots,n-1$；$m_l=0,\pm1,\dots,\pm l$ |
  | 节点 | 角向 $l$ 个，径向 $n-l-1$ 个，共 $n-1$ 个 |
  | 期望值 | $\langle r\rangle=\frac{a_0}{2Z}[3n^2-l(l+1)]$，$\langle1/r\rangle=Z/(n^2a_0)$ |
  | 位力定理 | Coulomb 体系 $2\langle T\rangle=-\langle V\rangle$，$E=-\langle T\rangle$（定理 4.2.1） |

- 径向分布函数 $P(r)=r^2R_{nl}^2$ 有 $n-l$ 个极大值；氢原子 1s 的最概然半径为 $a_0$（例 4.3.1）。$l=n-1$ 的轨道没有径向节点，相对收缩，产生量子初轨效应（定义 4.3.1）。
- 复数轨道是 $\hat L_z$ 的本征函数，适合原子与线性分子；实轨道（$\mathrm{p}_x$、$\mathrm{d}_{xy}$……）由 $\pm m_l$ 组合而成，下标即角度部分的直角坐标形式。
- 电子有自旋 $s=\frac12$，$m_s=\pm\frac12$；自旋轨道是空间轨道与自旋函数的乘积（定义 4.4.1）；自旋算符 $\hat{\boldsymbol{S}}=\frac\hbar2\boldsymbol{\sigma}$（定义 4.4.2）。
- 两电子的自旋态：三重态（$S=1$，交换对称）与单重态（$S=0$，交换反对称）（定义 4.4.3）。

## 思考题

1. 用原子单位验证氢原子基态满足不确定关系 $\Delta x\,\Delta p_x\ge\frac12$。

   **答** 基态 $\psi_{100}=\pi^{-1/2}\mathrm{e}^{-r}$ 球对称，$\langle x\rangle=0$，$\langle x^2\rangle=\frac13\langle r^2\rangle=\frac13\int_0^\infty4r^4\mathrm{e}^{-2r}\,\mathrm{d}r=\frac13\cdot3=1$，所以 $\Delta x=1$。$\hat p_x\psi_{100}=-\mathrm{i}\,\partial_x\psi_{100}=\mathrm{i}\frac{x}{r}\psi_{100}$，被积函数为奇函数，$\langle p_x\rangle=0$；由球对称 $\langle p_x^2\rangle=\frac13\langle p^2\rangle=\frac23\langle T\rangle$，而由位力定理 $\langle T\rangle=-E=\frac12$，故 $\langle p_x^2\rangle=\frac13$，$\Delta p_x=1/\sqrt3$。于是 $\Delta x\,\Delta p_x=1/\sqrt3\approx0.577>\frac12$。

2. 为什么同一 $n$ 下 $l$ 越大，$\langle r\rangle$ 越小，而 $\langle1/r\rangle$ 却与 $l$ 无关？两者矛盾吗？

   **答** 不矛盾。$\langle r\rangle$ 由式 (4.7) 随 $l$ 增大而减小，因为径向节点减少、径向分布集中成一个峰；$l$ 小的轨道有伸得更远的外峰，也有贴近原子核的内峰。$\langle1/r\rangle$ 对小 $r$ 处更敏感，内峰的贡献恰好补偿了外峰，结果只与 $n$ 有关，这是 Coulomb 势下能级只依赖 $n$ 的必然结果（位力定理）。两个期望值衡量的是分布的不同"矩"。

3. 求 $\sigma_x$ 的本征值与本征态，并说明测量结果的意义。

   **答** 由 $\det(\sigma_x-\lambda I)=\lambda^2-1=0$ 得 $\lambda=\pm1$，即 $\hat S_x=\pm\frac\hbar2$。代回本征方程得 $b=\pm a$，归一化后 $\vert\uparrow\rangle_x=\frac{1}{\sqrt2}(\alpha+\beta)$，$\vert\downarrow\rangle_x=\frac{1}{\sqrt2}(\alpha-\beta)$。同理 $\sigma_y$ 的本征态为 $\frac{1}{\sqrt2}(\alpha\pm\mathrm{i}\beta)$。因此自旋 $x$ 分量确定的电子，测量 $z$ 分量时各以 50% 的概率得到 $\pm\frac\hbar2$，反之亦然：$\hat S_x$ 与 $\hat S_z$ 不对易，只能用总自旋和一个方向上的分量来标记自旋态。

4. 以 $\alpha\alpha,\ \alpha\beta,\ \beta\alpha,\ \beta\beta$ 为基，写出两电子体系 $\hat{\boldsymbol{S}}^2$ 的矩阵并求其本征值和本征向量。

   **答** 由 §4.4.3 的计算，$\hat{\boldsymbol{S}}^2/\hbar^2$ 作用于 $\alpha\alpha$、$\beta\beta$ 给出 2 倍自身，作用于 $\alpha\beta$ 给出 $\alpha\beta+\beta\alpha$，作用于 $\beta\alpha$ 给出 $\alpha\beta+\beta\alpha$。矩阵为

   $$
   \hat{\boldsymbol{S}}^2=\hbar^2\begin{bmatrix}2&0&0&0\\0&1&1&0\\0&1&1&0\\0&0&0&2\end{bmatrix}.
   $$
   中间的 $2\times2$ 块 $\begin{bmatrix}1&1\\1&1\end{bmatrix}$ 的本征值为 2 与 0，本征向量为 $\frac{1}{\sqrt2}(1,1)$ 与 $\frac{1}{\sqrt2}(1,-1)$。所以本征值 $2\hbar^2$ 三重简并（$\alpha\alpha$、$\frac{1}{\sqrt2}(\alpha\beta+\beta\alpha)$、$\beta\beta$，三重态），本征值 0 一个（$\frac{1}{\sqrt2}(\alpha\beta-\beta\alpha)$，单重态）。

5. 由径向分布函数，比较 $\ce{He+}$ 的 1s 电子与 H 的 1s 电子的最概然半径和电离能。

   **答** 类氢原子 1s 的最概然半径为 $a_0/Z$，$\ce{He+}$ 的 $Z=2$，为 $a_0/2\approx26\,\mathrm{pm}$，是氢的一半；电离能 $Z^2\times13.6\,\mathrm{eV}=54.4\,\mathrm{eV}$，是氢的 4 倍。核电荷增大使轨道按 $1/Z$ 收缩、能量按 $Z^2$ 降低。
