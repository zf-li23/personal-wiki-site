---
title: 平动、振动与转动的量子模型
description: 能精确求解的几个模型：一维自由粒子与动量本征态；一维与三维箱中粒子、节点定理、零点能、简并与对应原理；谐振子的约化质量与升降算符解法；刚性转子的二体约化、球面调和函数与角动量量子化。
---

分子的运动可以分解为质心的平动、原子间距离的振动与整体的转动。本章用 [6.2.1](/6.2.1) 的语言求解它们最简单的模型：自由粒子与箱中粒子（平动）、谐振子（振动）与刚性转子（转动）。这些模型能精确求解，而且反复出现：箱中粒子给出零点能、节点与简并的基本图像，并用于共轭分子和平动配分函数；谐振子是分子振动光谱（[6.2.16](/6.2.16)）与振动配分函数的基础；刚性转子的本征函数即球面调和函数，它们在 [6.2.4](/6.2.4) 中成为氢原子轨道的角度部分。无限深方势阱与谐振子的直接解法已在量子物理的 [5.5.3](/5.5.3) 中给出，本章着重于其中的普遍规律、升降算符方法与角动量。

## 2.1. 一维自由粒子

势能处处为零的粒子是最简单的体系，哈密顿量与定态 Schrödinger 方程为

$$
\hat H=-\frac{\hbar^2}{2m}\frac{\mathrm{d}^2}{\mathrm{d}x^2},\qquad-\frac{\hbar^2}{2m}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2}=E\psi .
$$
通解为

$$
\psi=A\,\mathrm{e}^{\mathrm{i}kx}+B\,\mathrm{e}^{-\mathrm{i}kx}\quad(\text{或 }C\cos kx+D\sin kx),\qquad k=\Big(\frac{2mE}{\hbar^2}\Big)^{1/2}\ge0,
$$
$k$ 称为（角）波数，系数由初始条件决定。用动量算符 $\hat p_x=-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$ 作用：$B=0$ 时 $\hat p_x\psi=k\hbar\psi$，$A=0$ 时 $\hat p_x\psi=-k\hbar\psi$。所以通解的两个分量是大小相同、方向相反的两个动量本征态，$A$、$B$ 反映粒子的运动方向。由 $p=k\hbar$ 得 $\lambda=2\pi/k=h/p$，即 de Broglie 关系。

$\hat p_x$ 与 $\hat H=\hat p_x^2/2m$ 对易，二者有共同本征函数（[定理 1.3.3](/6.2.1#thm-1.3.3)），因此可以用物理意义更清楚的动量本征态作为自由粒子的定态：动量与动能可以同时精确测定。动量本征值连续，本征函数按 **δ 函数**归一化，$\langle p\vert p'\rangle=\delta(p-p')$，

$$
\psi_p(x)=\langle x\vert p\rangle=\frac{1}{\sqrt{2\pi\hbar}}\,\mathrm{e}^{\mathrm{i}px/\hbar},\qquad E=\frac{p^2}{2m}=\frac{k^2\hbar^2}{2m}.
$$
$\lvert\psi_p\rvert^2$ 处处相同：动量完全确定的粒子位置完全不确定，与不确定性关系一致；$p=0$ 的态是一个常数，粒子静止且均匀分布在整条直线上。自由粒子的能量是连续的，没有量子化。能量的量子化在什么情况下出现？下一节表明：粒子被束缚时。

## 2.2. 一维箱中粒子

### 2.2.1. 模型与求解

一维箱中粒子（particle in a one-dimensional box）即**无限深方势阱**：粒子被无穷高的势垒限制在长度为 $L$ 的区域内，

$$
V(x)=\begin{cases}0,&0\le x\le L,\\ \infty,&x<0\text{ 或 }x>L.\end{cases}
$$
势阱外粒子无法进入，$\psi=0$；势阱内就是自由粒子，$\psi=C\cos kx+D\sin kx$。波函数在边界上连续：$\psi(0)=C=0$，$\psi(L)=D\sin kL=0$，故 $k=n\pi/L$。再由归一化 $D^2\int_0^L\sin^2(n\pi x/L)\,\mathrm{d}x=D^2L/2=1$ 得

$$
\psi_n(x)=\sqrt{\frac2L}\sin\frac{n\pi x}{L},\qquad E_n=\frac{\hbar^2k^2}{2m}=\frac{n^2h^2}{8mL^2},\qquad n=1,2,\dots
\tag{2.1}
$$
$n$ 就是标记量子态的量子数。能量的量子化来自求解 Schrödinger 方程时的边界条件：束缚在有限区域内的波只能是驻波。（以阱中心为原点的写法与数值求解见 [5.5.3 §3.2](/5.5.3#sec-3.2)。）

![一维箱中粒子 n = 1–4 的本征函数（左，圆点为节点）与概率密度（右），各画在自己的能级处。低能态的粒子集中在箱的中部，高能态的分布趋于均匀](./plots/box-wavefunctions.py)

### 2.2.2. 节点

波函数穿过零的点称为节点（node）。$\psi_n$ 在箱内有 $n-1$ 个节点。节点越多，波函数的曲率越大，动能越大，体系的能量越高。这条规律（节点定理）对一维束缚态普遍成立：按能量排列的第 $n$ 个本征函数恰有 $n-1$ 个节点，谐振子（§2.4）、原子轨道的径向函数（[6.2.4](/6.2.4)）与 π 分子轨道（[6.2.12](/6.2.12)）都遵守它。

箱中粒子的本征函数不是动量的本征函数：$\sin(n\pi x/L)=(\mathrm{e}^{\mathrm{i}n\pi x/L}-\mathrm{e}^{-\mathrm{i}n\pi x/L})/2\mathrm{i}$，是动量 $\pm n\pi\hbar/L$ 的两个行波的等量叠加，在箱壁间来回反射。所以 $\langle p_x\rangle=0$，而 $\langle p_x^2\rangle=(n\pi\hbar/L)^2=2mE_n$。

### 2.2.3. 零点能与对应原理

由 (2.1)：

- $n$ 不能取 0，否则 $\psi=0$，处处找不到粒子。因此能量有最小值 $E_1=h^2/8mL^2>0$，即**零点能**，这是纯粹的量子效应。它与不确定性关系有关：粒子被限制在 $\Delta x\le L$ 的区域内，$\Delta p_x$ 不能为零；又 $\langle p_x\rangle=0$，故 $\langle p_x^2\rangle=(\Delta p_x)^2>0$，动能必为正。
- 能级间隔 $E_{n+1}-E_n=(2n+1)h^2/8mL^2$。对宏观体系，$h$ 极小而 $m$、$L$ 很大，零点能与能级间隔都趋于零，能量趋于连续，回到经典力学。
- 低量子数的态中粒子集中在箱的中部；量子数越大，概率密度的振荡越密，平均起来趋于经典粒子的均匀分布。量子数增大时经典行为逐渐显现，这就是**对应原理**。

### 2.2.4. 化学中的应用：共轭分子

共轭多烯中的 π 电子沿碳链离域，可以粗略地看作一维箱中的自由电子（自由电子分子轨道模型）。含 $N$ 个 π 电子（$N$ 为偶数）的多烯，按 Pauli 原理每个能级填两个电子，最高占据能级为 $n=N/2$，最低的吸收对应 $N/2\to N/2+1$：

$$
\Delta E=\frac{h^2}{8m_{\mathrm{e}}L^2}\Big[\Big(\frac N2+1\Big)^2-\Big(\frac N2\Big)^2\Big]=\frac{h^2(N+1)}{8m_{\mathrm{e}}L^2}.
$$

**例 2.2.1** 丁二烯 $N=4$，取箱长 $L=578\,\mathrm{pm}$（三个 C–C 键长加两端各半个键长），得 $\lambda=hc/\Delta E=8m_{\mathrm{e}}cL^2/h(N+1)\approx220\,\mathrm{nm}$，与实验的 $217\,\mathrm{nm}$ 接近。模型说明了共轭链越长、吸收波长越长的趋势；定量上它忽略了键长交替与电子间的相互作用，长链多烯的误差很大。用 Hückel 方法的处理见 [6.2.12](/6.2.12)。

这个吸收是否允许，取决于跃迁的选择定则：[6.2.3](/6.2.3) 将证明箱中带电粒子只能在 $n$ 一奇一偶的能级之间跃迁，$N/2\to N/2+1$ 正满足这一条件。

## 2.3. 三维箱中粒子

粒子限制在 $0\le x\le L_x$、$0\le y\le L_y$、$0\le z\le L_z$ 的长方体中，箱外 $\psi=0$，箱内

$$
-\frac{\hbar^2}{2m}\Big(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}\Big)\Psi=E\Psi .
$$
用**分离变量法**，令 $\Psi=\psi_x(x)\psi_y(y)\psi_z(z)$，代入并除以 $\Psi$，左边三项分别只依赖 $x$、$y$、$z$，三者之和为常数，只能各自为常数，$E=E_x+E_y+E_z$，方程分离成三个独立的一维箱中粒子。因此

$$
\Psi_{n_xn_yn_z}=\sqrt{\frac{8}{L_xL_yL_z}}\sin\frac{n_x\pi x}{L_x}\sin\frac{n_y\pi y}{L_y}\sin\frac{n_z\pi z}{L_z},\qquad E_{n_xn_yn_z}=\frac{h^2}{8m}\Big(\frac{n_x^2}{L_x^2}+\frac{n_y^2}{L_y^2}+\frac{n_z^2}{L_z^2}\Big),
$$
$n_x,n_y,n_z=1,2,\dots$ 称为平动量子数。三维箱同样有零点能，宏观容器中可以忽略。这个能谱是计算气体平动配分函数的出发点（[6.3.11 §11.2](/6.3.11#sec-11.2)）。

立方箱（$L_x=L_y=L_z=L$）中 $E=\frac{h^2}{8mL^2}(n_x^2+n_y^2+n_z^2)$，不同的态可以有相同的能量，例如 $E_{211}=E_{121}=E_{112}=6h^2/8mL^2$，这一能级三重**简并**（简并度为 3）。简并通常源于对称性：立方体的三个方向等价，交换量子数不改变能量；把箱子沿某个方向拉长，对称性降低，简并随之解除。也有少数与几何对称无关的"偶然简并"，例如 $(5,1,1)$ 与 $(3,3,3)$ 的 $n_x^2+n_y^2+n_z^2$ 都等于 27。

![立方箱中粒子的能级与简并度 g（以 h²/8mL² 为单位）；每条短线代表一个态，右侧列出量子数组合](./plots/cubic-box-levels.py)

## 2.4. 谐振子

### 2.4.1. 模型与约化质量

质量为 $\mu$ 的粒子受到 Hooke 弹性力 $F=-k_{\mathrm{f}}(x-x_0)$，势能 $V=\frac12k_{\mathrm{f}}(x-x_0)^2$，$k_{\mathrm{f}}$ 是力常数。取平衡位置为原点，定态方程为

$$
\Big[-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2}+\frac12k_{\mathrm{f}}x^2\Big]\psi=E\psi .
\tag{2.2}
$$
分子与固体中的振动在平衡位置附近都可以近似为谐振子。以双原子分子为例，两个原子 $m_1$、$m_2$ 由力常数为 $k_{\mathrm{f}}$ 的"弹簧"相连：

$$
\hat H=-\frac{\hbar^2}{2m_1}\frac{\partial^2}{\partial x_1^2}-\frac{\hbar^2}{2m_2}\frac{\partial^2}{\partial x_2^2}+\frac12k_{\mathrm{f}}(x_1-x_2-x_0)^2 .
$$
与经典的两体问题（[5.1.4 §4.11](/5.1.4#sec-4.11)）一样，引入总质量 $M=m_1+m_2$、**约化质量** $\mu=m_1m_2/(m_1+m_2)$、质心坐标 $X=(m_1x_1+m_2x_2)/M$ 与相对坐标 $x=x_1-x_2$，哈密顿量分成两部分：

$$
\hat H=\underbrace{-\frac{\hbar^2}{2M}\frac{\partial^2}{\partial X^2}}_{\hat H_M}\;\underbrace{-\frac{\hbar^2}{2\mu}\frac{\partial^2}{\partial x^2}+\frac12k_{\mathrm{f}}(x-x_0)^2}_{\hat H_\mu},
$$
$\hat H_M$ 是质量为 $M$ 的质心的自由平动，$\hat H_\mu$ 是质量为 $\mu$ 的谐振子。若 $m_1\gg m_2$，$\mu\approx m_2$：HCl 的振动几乎就是 H 原子相对于 Cl 的运动。多原子分子的振动可以用**简正模式**分解为一组独立的一维谐振子（[6.2.16](/6.2.16)）。

### 2.4.2. 升降算符法

方程 (2.2) 可以直接用级数法求解（[5.5.3 §3.4](/5.5.3#sec-3.4)），这里介绍一种只用对易关系的代数方法，它同样适用于角动量等问题。令

$$
\omega=\Big(\frac{k_{\mathrm{f}}}{\mu}\Big)^{1/2},\qquad y=\Big(\frac{\mu\omega}{\hbar}\Big)^{1/2}x,
$$
(2.2) 化为 $\frac12\hbar\omega\big(-\frac{\mathrm{d}^2}{\mathrm{d}y^2}+y^2\big)\psi=E\psi$。

**定义 2.4.1（升降算符）** 算符

$$
\hat a=\frac{1}{\sqrt2}\Big(y+\frac{\mathrm{d}}{\mathrm{d}y}\Big)=\frac{1}{\sqrt{2\hbar\mu\omega}}(\mu\omega\hat x+\mathrm{i}\hat p_x),\qquad\hat a^\dagger=\frac{1}{\sqrt2}\Big(y-\frac{\mathrm{d}}{\mathrm{d}y}\Big)=\frac{1}{\sqrt{2\hbar\mu\omega}}(\mu\omega\hat x-\mathrm{i}\hat p_x)
$$
分别称为下降算符（湮灭算符）与上升算符（产生算符），合称**升降算符**（ladder operators）。

$\hat a$ 与 $\hat a^\dagger$ 互为厄米共轭，本身都不是厄米算符。由 $[\hat x,\hat p_x]=\mathrm{i}\hbar$ 得

$$
[\hat a,\hat a^\dagger]=1,\qquad\hat H=\hbar\omega\Big(\hat a^\dagger\hat a+\frac12\Big)=\hbar\omega\Big(\hat a\hat a^\dagger-\frac12\Big).
$$
设 $\hat H\psi_E=E\psi_E$。利用对易关系，

$$
\hat H(\hat a\psi_E)=\hbar\omega\Big(\hat a\hat a^\dagger\hat a-\hat a+\frac12\hat a\Big)\psi_E=\hat a(\hat H-\hbar\omega)\psi_E=(E-\hbar\omega)\,\hat a\psi_E,
$$
同理 $\hat H(\hat a^\dagger\psi_E)=(E+\hbar\omega)\,\hat a^\dagger\psi_E$。所以 $\hat a$ 每作用一次使能量下降 $\hbar\omega$，$\hat a^\dagger$ 使能量上升 $\hbar\omega$，能级是一个等间隔的梯子。

能量有下界：$\langle\hat H\rangle=\hbar\omega(\langle\hat a\psi\vert\hat a\psi\rangle+\frac12)\ge\frac12\hbar\omega$。因此梯子必有最低一级 $\psi_0$，它不能再下降，只能满足

$$
\hat a\psi_0=0\quad\Longrightarrow\quad\hat H\psi_0=\hbar\omega\Big(\hat a^\dagger\hat a+\frac12\Big)\psi_0=\frac12\hbar\omega\,\psi_0 .
$$
从 $\psi_0$ 出发反复作用 $\hat a^\dagger$ 就得到全部能级

$$
E_v=\Big(v+\frac12\Big)\hbar\omega,\qquad v=0,1,2,\dots
\tag{2.3}
$$
$v$ 称为振动量子数（光谱学惯例写 $v$，本站不用 $n$ 以免与其他量子数混淆）。本征函数同样由代数得到：$\hat a\psi_0=\frac{1}{\sqrt2}(y+\frac{\mathrm{d}}{\mathrm{d}y})\psi_0=0$ 是一阶方程，解得 Gauss 函数 $\psi_0=N_0\mathrm{e}^{-y^2/2}$；再依次作用上升算符，

$$
\psi_1\propto\hat a^\dagger\psi_0\propto y\,\mathrm{e}^{-y^2/2},\qquad\psi_2\propto\hat a^\dagger\psi_1\propto(2y^2-1)\,\mathrm{e}^{-y^2/2},\qquad\dots
$$
一般地，

$$
\psi_v(x)=N_vH_v(y)\,\mathrm{e}^{-y^2/2},\qquad N_v=\Big(\frac{1}{2^vv!}\Big)^{1/2}\Big(\frac{\mu\omega}{\pi\hbar}\Big)^{1/4},
$$
其中 $H_v(z)=(-1)^v\mathrm{e}^{z^2}\frac{\mathrm{d}^v}{\mathrm{d}z^v}\mathrm{e}^{-z^2}$ 是 **Hermite 多项式**（$H_0=1$，$H_1=2z$，$H_2=4z^2-2$），一类经典的正交多项式。归一化后，升降算符的作用是

$$
\hat a\lvert v\rangle=\sqrt v\,\lvert v-1\rangle,\qquad\hat a^\dagger\lvert v\rangle=\sqrt{v+1}\,\lvert v+1\rangle,\qquad\hat a^\dagger\hat a\lvert v\rangle=v\lvert v\rangle .
$$

**例 2.4.1** 用升降算符计算 $\lvert v\rangle$ 态的 $\Delta x\,\Delta p_x$。由定义 2.4.1 反解，

$$
\hat x=\Big(\frac{\hbar}{2\mu\omega}\Big)^{1/2}(\hat a+\hat a^\dagger),\qquad\hat p_x=-\mathrm{i}\Big(\frac{\hbar\mu\omega}{2}\Big)^{1/2}(\hat a-\hat a^\dagger).
$$
$\hat a$、$\hat a^\dagger$ 改变 $v$，故 $\langle v\vert\hat x\vert v\rangle=\langle v\vert\hat p_x\vert v\rangle=0$；$\langle v\vert(\hat a+\hat a^\dagger)^2\vert v\rangle=\langle v\vert\hat a\hat a^\dagger+\hat a^\dagger\hat a\vert v\rangle=2v+1$，于是 $\langle x^2\rangle=\frac{\hbar}{2\mu\omega}(2v+1)$，$\langle p_x^2\rangle=\frac{\hbar\mu\omega}{2}(2v+1)$，

$$
\Delta x\,\Delta p_x=\Big(v+\frac12\Big)\hbar\ge\frac{\hbar}{2},
$$
基态恰好取到下限：Gauss 函数是最小不确定态。顺便得到 $\langle T\rangle=\langle V\rangle=\frac12E_v$。

### 2.4.3. 能级与本征函数的特点

![谐振子的本征函数（左，画在各自的能级处，阴影为经典禁区 V > E 中的部分）与粒子出现在经典转折点之外的概率随 v 的变化（右）](./plots/harmonic-oscillator.py)

- 能量量子化，能级间隔均匀，$E_{v+1}-E_v=\hbar\omega$。这正是 Planck 为解释黑体辐射所假设的振子能谱 $nh\nu$，只是多了零点能（[6.2.1 §1.1.1](/6.2.1#sec-1.1.1)）。
- 有**零点能** $E_0=\frac12\hbar\omega$，同样源于不确定性关系（例 2.4.1）。它使分子在 $0\,\mathrm{K}$ 也在振动，是同位素效应与零点振动校正的来源。
- 本征函数满足节点定理：$\psi_v$ 有 $v$ 个节点，偶数 $v$ 为偶函数，奇数 $v$ 为奇函数。
- $v$ 小时粒子最可能出现在平衡位置附近，与经典振子（在转折点附近停留最久）相反；$v\to\infty$ 时概率密度趋于经典分布（对应原理）。
- 粒子有一定概率出现在 $V>E$ 的经典禁区：经典力学中这意味着负的动能，量子力学中却允许，这是**隧道效应**的体现。基态中这一概率为 $\operatorname{erfc}(1)\approx0.157$，并随 $v$ 增大缓慢减小。
- 宏观极限 $\mu\to\infty$ 时 $\omega\to0$，零点能与能级间隔都消失；$k_{\mathrm{f}}$ 越大（束缚越强），能级间隔越大；$k_{\mathrm{f}}\to0$ 时势能不再束缚粒子，量子化消失。

真实分子的势能在大振幅时偏离抛物线，能级随 $v$ 增大而变密，最终在解离能处变为连续，用 **Morse 势**描述（[6.2.16](/6.2.16)）。

## 2.5. 刚性转子

### 2.5.1. 二体问题的约化

**定义 2.5.1（刚性转子）** 两个质量为 $m_1$、$m_2$ 的质点保持相对距离 $a$ 不变地运动，这一模型称为**刚性转子**（rigid rotor），是双原子分子转动的最简单模型。

二体问题的哈密顿量为

$$
\hat H=-\frac{\hbar^2}{2m_1}\nabla_1^2-\frac{\hbar^2}{2m_2}\nabla_2^2+V(\lvert\boldsymbol{r}_1-\boldsymbol{r}_2\rvert).
$$
与 §2.4.1 一样引入质心坐标 $\boldsymbol{R}=(m_1\boldsymbol{r}_1+m_2\boldsymbol{r}_2)/M$ 与相对坐标 $\boldsymbol{r}=\boldsymbol{r}_1-\boldsymbol{r}_2$，

$$
\hat H=-\frac{\hbar^2}{2M}\nabla_{\boldsymbol{R}}^2-\frac{\hbar^2}{2\mu}\nabla_{\boldsymbol{r}}^2+V(r).
$$
令 $\Psi=\psi_{\mathrm{cm}}(\boldsymbol{R})\psi(\boldsymbol{r})$ 分离变量，得到质心的自由平动 $-\frac{\hbar^2}{2M}\nabla_{\boldsymbol{R}}^2\psi_{\mathrm{cm}}=E_{\mathrm{cm}}\psi_{\mathrm{cm}}$ 与相对运动 $-\frac{\hbar^2}{2\mu}\nabla_{\boldsymbol{r}}^2\psi=E\psi$，$E_{\mathrm{tot}}=E_{\mathrm{cm}}+E$。刚性转子中 $V=0$，但有约束 $r\equiv a$，所以相对运动不是自由平动，而是在半径为 $a$ 的球面上的转动。同样的约化在 [6.2.4](/6.2.4) 中把氢原子化为一个约化质量为 $\mu$ 的粒子在核的 Coulomb 场中的运动。

### 2.5.2. 球坐标中的分离变量

在**球坐标**（$x=r\sin\theta\cos\phi$，$y=r\sin\theta\sin\phi$，$z=r\cos\theta$；$0\le\theta\le\pi$，$0\le\phi<2\pi$，体积元 $\mathrm{d}\tau=r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\phi$）中，**Laplace 算子**为

$$
\nabla^2=\frac{1}{r}\frac{\partial^2}{\partial r^2}r+\frac{1}{r^2}\Lambda^2,\qquad\Lambda^2=\frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\sin\theta\frac{\partial}{\partial\theta}+\frac{1}{\sin^2\theta}\frac{\partial^2}{\partial\phi^2},
$$
$\Lambda^2$ 是它的角度部分，即单位球面上的 Laplace 算子（[2.5.5](/2.5.5#sec-5.1) 记作 $\Delta_S$），化学文献也称为 Legendre 算子。$r\equiv a$ 时 $\psi$ 只依赖 $\theta$、$\phi$，径向导数项消失，方程化为

$$
-\frac{\hbar^2}{2I}\Lambda^2\psi=E\psi,\qquad I=\mu a^2,
$$
$I$ 是**转动惯量**。（力学中转动惯量写 $J$；在分子光谱与化学中 $J$ 留给转动量子数，转动惯量写 $I$，本课程一律如此。）

令 $\psi(\theta,\phi)=\Theta(\theta)\Phi(\phi)$，代入后两边乘以 $-2I\sin^2\theta/\hbar^2\Theta\Phi$，整理得

$$
\frac{\sin\theta}{\Theta}\frac{\mathrm{d}}{\mathrm{d}\theta}\Big(\sin\theta\frac{\mathrm{d}\Theta}{\mathrm{d}\theta}\Big)+\frac{2IE}{\hbar^2}\sin^2\theta=-\frac{1}{\Phi}\frac{\mathrm{d}^2\Phi}{\mathrm{d}\phi^2}.
$$
左边只依赖 $\theta$，右边只依赖 $\phi$，二者等于同一个常数，记为 $M_J^2$。

$\phi$ 方程 $\Phi''=-M_J^2\Phi$ 的解为 $\mathrm{e}^{\pm\mathrm{i}M_J\phi}$。波函数必须单值，$\Phi(\phi+2\pi)=\Phi(\phi)$，故 $\mathrm{e}^{2\pi\mathrm{i}M_J}=1$，

$$
\Phi_{M_J}(\phi)=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{\mathrm{i}M_J\phi},\qquad M_J=0,\pm1,\pm2,\dots
$$
$\Phi$ 的实部与虚部都随 $\phi$ 变化，但概率密度 $\lvert\Phi\rvert^2=1/2\pi$ 是均匀的。

$\theta$ 方程在代换 $z=\cos\theta$、$P(z)=\Theta(\theta)$ 下化为连带 Legendre 方程

$$
\frac{\mathrm{d}}{\mathrm{d}z}\Big[(1-z^2)\frac{\mathrm{d}P}{\mathrm{d}z}\Big]+\Big[\frac{2IE}{\hbar^2}-\frac{M_J^2}{1-z^2}\Big]P=0 .
$$
它在 $z=\pm1$（两极）处有界的解，当且仅当 $2IE/\hbar^2=J(J+1)$，$J=0,1,2,\dots$，且 $\lvert M_J\rvert\le J$；解是**连带 Legendre 函数** $P_J^{\lvert M_J\rvert}(z)$（[2.5.5 §5.4.2](/2.5.5#sec-5.4.2)）。这里的量子化来自波函数的有限性。

### 2.5.3. 本征函数与能级

刚性转子的本征函数是**球面调和函数**

$$
\psi_{JM_J}=Y_J^{M_J}(\theta,\phi)=\Theta_{JM_J}(\theta)\Phi_{M_J}(\phi),\qquad\Theta_{JM_J}=\Big[\frac{2J+1}{2}\,\frac{(J-\lvert M_J\rvert)!}{(J+\lvert M_J\rvert)!}\Big]^{1/2}P_J^{\lvert M_J\rvert}(\cos\theta)
$$
（相位因子有不同约定，不影响物理结果），满足 $\Lambda^2Y_J^{M_J}=-J(J+1)Y_J^{M_J}$。能级为

$$
E_J=J(J+1)\frac{\hbar^2}{2I},\qquad J=0,1,2,\dots,\qquad M_J=J,J-1,\dots,-J .
\tag{2.4}
$$
$J$ 称为转动量子数。

![刚性转子的能级、简并度与相邻能级的间隔（左）；球面调和函数的概率密度 |Y_J^M|² 画成极坐标曲面（右），竖线为 z 轴](./plots/rigid-rotor.py)

- 能量只依赖 $J$，与 $M_J$ 无关，每个能级 $2J+1$ 重**简并**，对应角动量的 $2J+1$ 种取向（§2.5.4）。
- 没有零点能：$E_0=0$，基态 $Y_0^0=1/\sqrt{4\pi}$ 是常数，没有动能，类似于 $p=0$ 的自由粒子。这与不确定性关系并不矛盾：转角 $\phi$ 完全不确定，而 $L_z=0$ 完全确定；$\phi$ 是周期变量，取值有界，不能简单套用 $\Delta x\,\Delta p_x\ge\hbar/2$。
- 相邻能级间隔 $E_{J+1}-E_J=2(J+1)\hbar^2/2I=(J+1)\hbar^2/I$，随 $J$ 线性增加；转动光谱的谱线因此近似等间隔（[6.2.15](/6.2.15)，入门见 [5.5.5 §5.3.2](/5.5.5#sec-5.3.2)）。
- 宏观物体 $I$ 很大，能级间隔趋于零，回到经典的连续转动。

### 2.5.4. 角动量的量子化

经典刚性转子的能量为 $E=L^2/2I$，$\boldsymbol{L}$ 是**角动量**。与 (2.4) 比较可知，角动量的大小是量子化的：

$$
\lvert\boldsymbol{L}\rvert=\sqrt{J(J+1)}\,\hbar .
$$
事实上 $\hat L^2=-\hbar^2\Lambda^2$，球面调和函数正是它的本征函数，$\hat L^2Y_J^{M_J}=J(J+1)\hbar^2Y_J^{M_J}$。由 $\hat{\boldsymbol{L}}=\hat{\boldsymbol{r}}\times\hat{\boldsymbol{p}}$，$z$ 分量为

$$
\hat L_z=\hat x\hat p_y-\hat y\hat p_x=-\mathrm{i}\hbar\Big(x\frac{\partial}{\partial y}-y\frac{\partial}{\partial x}\Big)=-\mathrm{i}\hbar\frac{\partial}{\partial\phi},
$$
于是 $\hat L_zY_J^{M_J}=M_J\hbar\,Y_J^{M_J}$：角动量的 $z$ 分量也是量子化的，由 $M_J$ 决定。

$\hat L_x$、$\hat L_y$、$\hat L_z$ 两两不对易（$[\hat L_x,\hat L_y]=\mathrm{i}\hbar\hat L_z$ 及其轮换），但各自都与 $\hat L^2$ 对易。由[定理 1.3.3](/6.2.1#thm-1.3.3)，只能同时确定角动量的大小与一个分量；这个方向通常由外加磁场确定，取为 $z$ 轴，所以 $M_J$ 也称为磁量子数。在原子中，同样的量子数记作 $l$ 与 $m_l$，即**角量子数**与**磁量子数**（[6.2.4](/6.2.4)）。

角动量分量的这种限制就是**空间量子化**：在矢量模型中，长度为 $\sqrt{J(J+1)}\hbar$ 的角动量矢量只能有 $2J+1$ 种取向，与 $z$ 轴的夹角满足

$$
\cos\theta=\frac{M_J}{\sqrt{J(J+1)}},
$$
矢量绕 $z$ 轴的方位不确定，可以想象为分布在一个圆锥面上。$\lvert M_J\rvert<\sqrt{J(J+1)}$，所以角动量永远不能完全沿 $z$ 轴。而在经典物理中，角动量的分量可以连续变化。

球面调和函数的概率密度 $\lvert Y_J^{M_J}\rvert^2$ 与 $\phi$ 无关；$\lvert M_J\rvert$ 越大，概率越集中于赤道面附近，越像在 $xy$ 平面内的经典转动，此时角动量矢量越贴近 $z$ 轴。$Y_J^{M_J}$ 在 $\theta$ 方向上有 $J-\lvert M_J\rvert$ 个节面（圆锥面或 $xy$ 平面），加上实组合 $\cos M_J\phi$、$\sin M_J\phi$ 的 $\lvert M_J\rvert$ 个含 $z$ 轴的节面，共 $J$ 个角节面。例如 $Y_1^0\propto\cos\theta$ 的节面是 $xy$ 平面，$Y_1^{\pm1}\propto\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi}$ 在 $z$ 轴上为零。$J$ 很大、$\lvert M_J\rvert=J$ 时，概率集中在赤道附近的窄带内，接近经典的平面转动（对应原理）。

## 小结

| 模型 | 本征函数 | 能级 | 要点 |
|---|---|---|---|
| 一维自由粒子 | $\psi_p=(2\pi\hbar)^{-1/2}\mathrm{e}^{\mathrm{i}px/\hbar}$ | $E=p^2/2m$，连续 | 动量本征态，$\delta$ 函数归一化 |
| 一维箱中粒子 | $\sqrt{2/L}\sin(n\pi x/L)$ | $\dfrac{n^2h^2}{8mL^2}$，$n=1,2,\dots$ | 边界条件 → 量子化；$n-1$ 个节点；零点能；对应原理 |
| 三维箱中粒子 | 三个一维解之积 | $\dfrac{h^2}{8m}\Big(\dfrac{n_x^2}{L_x^2}+\dfrac{n_y^2}{L_y^2}+\dfrac{n_z^2}{L_z^2}\Big)$ | 分离变量；立方箱中简并源于对称性 |
| 谐振子 | $N_vH_v(y)\mathrm{e}^{-y^2/2}$ | $(v+\frac12)\hbar\omega$，$\omega=\sqrt{k_{\mathrm{f}}/\mu}$ | 约化质量；升降算符 $[\hat a,\hat a^\dagger]=1$；等间隔；零点能；隧道效应 |
| 刚性转子 | $Y_J^{M_J}(\theta,\phi)$ | $J(J+1)\dfrac{\hbar^2}{2I}$，$I=\mu a^2$ | $2J+1$ 重简并；无零点能；$\lvert\boldsymbol{L}\rvert=\sqrt{J(J+1)}\hbar$，$L_z=M_J\hbar$，空间量子化 |

共同的规律：束缚（边界条件、单值性、有限性）导致量子化；能量随节点数增加；除自由转动外都有零点能；量子数增大或体系变为宏观时回到经典力学。

## 思考题

1. 一维箱中粒子处于基态。求在 $0\le x\le L/4$ 中找到粒子的概率，并与经典的均匀分布比较。

   **答** $P=\frac2L\int_0^{L/4}\sin^2\frac{\pi x}{L}\,\mathrm{d}x=\frac14-\frac{1}{2\pi}\approx0.091$，小于经典值 $0.25$：基态的粒子集中在箱的中部。

2. 边长为 $L$ 的立方箱中，能量为 $14h^2/8mL^2$ 的能级简并度是多少？把箱子沿 $z$ 方向拉长为 $L_z=1.1L$，这个能级如何分裂？

   **答** $n_x^2+n_y^2+n_z^2=14$ 只有 $\{1,2,3\}$ 的排列，简并度为 $3!=6$。拉长后能量 $\frac{h^2}{8mL^2}\big(n_x^2+n_y^2+n_z^2/1.21\big)$ 只在 $x$、$y$ 互换时不变，6 个态分成 3 组二重简并：$n_z=1,2,3$ 时分别为 $13+1/1.21\approx13.83$、$10+4/1.21\approx13.31$、$5+9/1.21\approx12.44$（单位 $h^2/8mL^2$）。对称性降低，简并部分解除。

3. $\mathrm{H^{35}Cl}$ 的振动波数为 $2991\,\mathrm{cm^{-1}}$（谐振子近似）。求力常数 $k_{\mathrm{f}}$ 与零点能，并估计 $\mathrm{D^{35}Cl}$ 的振动波数。（原子质量取 $1.008$、$2.014$、$34.97\,\mathrm{u}$。）

   **答** $\omega=2\pi c\tilde\nu$，$\mu(\mathrm{HCl})=\frac{1.008\times34.97}{35.98}\,\mathrm{u}=0.9797\,\mathrm{u}=1.627\times10^{-27}\,\mathrm{kg}$，$k_{\mathrm{f}}=\mu\omega^2=\mu(2\pi c\tilde\nu)^2=1.627\times10^{-27}\times(5.634\times10^{14}\,\mathrm{s^{-1}})^2\approx516\,\mathrm{N\,m^{-1}}$。零点能 $\frac12hc\tilde\nu=2.97\times10^{-20}\,\mathrm{J}$，即 $17.9\,\mathrm{kJ\,mol^{-1}}$。力常数由电子结构决定，同位素替换不变，$\tilde\nu\propto\mu^{-1/2}$：$\mu(\mathrm{DCl})=\frac{2.014\times34.97}{36.98}=1.904\,\mathrm{u}$，$\tilde\nu(\mathrm{DCl})\approx2991\times(0.9797/1.904)^{1/2}\approx2145\,\mathrm{cm^{-1}}$（实验约 $2091\,\mathrm{cm^{-1}}$，差别来自非谐性，见 [6.2.16](/6.2.16)）。

4. 用升降算符证明 $\langle v\vert\hat x\vert v'\rangle$ 只在 $v'=v\pm1$ 时不为零。这对谐振子的红外吸收意味着什么？

   **答** $\hat x\propto\hat a+\hat a^\dagger$，$\hat x\lvert v'\rangle\propto\sqrt{v'}\lvert v'-1\rangle+\sqrt{v'+1}\lvert v'+1\rangle$，与 $\langle v\rvert$ 的内积只在 $v=v'\pm1$ 时非零。分子的偶极矩在平衡位置附近对 $x$ 线性展开，跃迁偶极矩正比于 $\langle v\vert\hat x\vert v'\rangle$（[6.2.3](/6.2.3)），所以谐振子只能发生 $\Delta v=\pm1$ 的跃迁，且偶极矩必须随振动改变。这是振动光谱选择定则的来源（[6.2.16](/6.2.16)）。

5. 写出 $J=1$ 的三个球面调和函数，组合出三个实函数，并说明它们与 p 轨道的关系。

   **答** $Y_1^0=\sqrt{3/4\pi}\cos\theta$，$Y_1^{\pm1}=\mp\sqrt{3/8\pi}\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi}$（Condon–Shortley 相位）。组合 $\frac{1}{\sqrt2}(Y_1^{-1}-Y_1^1)=\sqrt{3/4\pi}\sin\theta\cos\phi\propto x/r$，$\frac{\mathrm{i}}{\sqrt2}(Y_1^{-1}+Y_1^1)=\sqrt{3/4\pi}\sin\theta\sin\phi\propto y/r$，$Y_1^0\propto z/r$。它们正是 $\mathrm{p}_x$、$\mathrm{p}_y$、$\mathrm{p}_z$ 轨道的角度部分（[6.2.4](/6.2.4)）。实组合仍是 $\hat L^2$ 的本征函数（同一 $J$ 的线性组合），但 $\mathrm{p}_x$、$\mathrm{p}_y$ 不再是 $\hat L_z$ 的本征函数。

6. 刚性转子的基态没有零点能，而箱中粒子和谐振子都有。从边界条件的角度解释这一差别。

   **答** 箱中粒子与谐振子的粒子被限制在有限区域（箱壁或势阱），波函数必须在两侧衰减为零，至少要弯曲一次，因而动能为正。刚性转子在球面上的运动没有边界，周期性条件允许常数波函数 $Y_0^0$，它的梯度为零，动能为零。不确定性关系中的 $\Delta\phi$ 最大只能是有界的，不能迫使 $L_z$ 不确定。
