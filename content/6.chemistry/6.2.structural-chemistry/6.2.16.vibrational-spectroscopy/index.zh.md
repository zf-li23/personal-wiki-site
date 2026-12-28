---
title: 振动光谱
description: 双原子分子的谐振子近似与 Morse 势、非谐性常数与解离能；振动跃迁的总选律与特定选律、电非谐性与机械非谐性、倍频；振动 Raman 选律；振转光谱的 P 支与 R 支；多原子分子的简正坐标、振动零点能；用群论判断红外与 Raman 活性，互斥规则；红外光谱的特征峰。
---

分子中的原子核在平衡位置附近不停地振动。振动能级的间隔在 $10^2$–$10^3\,\mathrm{cm^{-1}}$，振动跃迁落在红外区，所以振动光谱也称红外光谱；振动能级之间的跃迁也能通过 Raman 散射观测。振动频率由化学键的力常数和原子的质量决定，振动光谱因此是鉴定官能团、研究化学键强弱的基本手段。本章先用**量子谐振子**与 Morse 势处理双原子分子，由跃迁偶极矩推出振动光谱的选律（[6.2.15](/6.2.15) 的框架），并讨论振动与转动同时跃迁的振转光谱；然后引入简正模式，把多原子分子的振动分解为一组独立的谐振子，再用 [6.2.11](/6.2.11) 的群论方法判断每个简正模式是否有红外与 Raman 活性。谐振子的升降算符解法见 [6.2.2 §2.4](/6.2.2#sec-2.4)；红外与 Raman 光谱的仪器与应用见 [6.4.11](/6.4.11)。

## 16.1. 双原子分子的振动能级

### 16.1.1. 简谐近似

设双原子分子处于某个电子态，核间距为 $R$，平衡核间距为 $R_{\mathrm{e}}$，位移 $x = R - R_{\mathrm{e}}$。按 **Born–Oppenheimer 近似**，核在**势能曲线** $V(x)$ 上运动。把 $V$ 在 $x = 0$ 处作 Taylor 展开：

$$
V(x) = V(0) + \Big(\frac{\mathrm{d}V}{\mathrm{d}x}\Big)_0x + \frac{1}{2}\Big(\frac{\mathrm{d}^2V}{\mathrm{d}x^2}\Big)_0x^2 + \frac{1}{6}\Big(\frac{\mathrm{d}^3V}{\mathrm{d}x^3}\Big)_0x^3 + \cdots
$$
取势能极小值为零点，$V(0) = 0$；平衡位置处 $(\mathrm{d}V/\mathrm{d}x)_0 = 0$。$x$ 很小时略去三次及以上的项，

$$
V(x) \approx \frac12k_{\mathrm{f}}x^2,\qquad k_{\mathrm{f}} = \Big(\frac{\mathrm{d}^2V}{\mathrm{d}x^2}\Big)_0,
$$
$k_{\mathrm{f}}$ 是化学键的力常数，即势能曲线在极小点的曲率。两个核的动能经二体约化后，相对运动的哈密顿量为

$$
\hat H = -\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2} + \frac12k_{\mathrm{f}}x^2,\qquad \mu = \frac{m_1m_2}{m_1 + m_2},
$$
正是谐振子（[6.2.2 §2.4.1](/6.2.2#sec-2.4.1)）。$\mu$ 在振动问题中也称有效质量，它由较轻的原子主导。振动能级为

$$
E_v = \Big(v + \frac12\Big)\hbar\omega,\qquad \omega = \Big(\frac{k_{\mathrm{f}}}{\mu}\Big)^{1/2},\qquad v = 0, 1, 2, \dots
\tag{16.1}
$$
以波数表示，振动项 $G(v) = E_v/hc = (v + \frac12)\tilde\nu$，$\tilde\nu = \omega/2\pi c$。

### 16.1.2. Morse 势

简谐近似只在振幅很小时成立。真实分子的势能曲线不对称：压缩时核间斥力急剧增大，拉伸时势能逐渐趋于解离极限。所以振动能级不再等间隔，而是随 $v$ 增大逐渐靠拢，最后在解离极限处变为连续，这时非谐振动变得重要。描述它最常用的模型是

**定义 16.1.1（Morse 势）** 势能函数

$$
V(x) = hc\tilde D_{\mathrm{e}}\big(1 - \mathrm{e}^{-ax}\big)^2,\qquad a = \Big(\frac{k_{\mathrm{f}}}{2hc\tilde D_{\mathrm{e}}}\Big)^{1/2}
$$
称为 **Morse 势**，其中 $hc\tilde D_{\mathrm{e}}$ 是势阱深度（$\tilde D_{\mathrm{e}}$ 以波数为单位），$a$ 决定势阱的宽度。

$x \to \infty$ 时 $V \to hc\tilde D_{\mathrm{e}}$，即解离极限；$x$ 很小时 $1 - \mathrm{e}^{-ax} \approx ax$，$V \approx hc\tilde D_{\mathrm{e}}a^2x^2 = \frac12k_{\mathrm{f}}x^2$，回到谐振子。（以解离的原子为能量零点时写作 $V = \tilde D_{\mathrm{e}}hc[\mathrm{e}^{-2ax} - 2\mathrm{e}^{-ax}]$，二者只差常数 $hc\tilde D_{\mathrm{e}}$，[6.3.16](/6.3.16#sec-16.2.1) 用的是后一种形式。）Morse 势形式简单，Schrödinger 方程可以精确求解，能级为

$$
E_v = \Big(v + \frac12\Big)\hbar\omega - \Big(v + \frac12\Big)^2\hbar\omega x_{\mathrm{e}},\qquad \omega x_{\mathrm{e}} = \frac{a^2\hbar}{2\mu},
\tag{16.2}
$$
$\omega$ 仍由 $k_{\mathrm{f}}/\mu$ 给出。

**定义 16.1.2** 式 (16.2) 中的量纲一的常数 $x_{\mathrm{e}} = \hbar\omega/4hc\tilde D_{\mathrm{e}}$ 称为**非谐性常数**。

第二项使能级间隔 $E_{v+1} - E_v = \hbar\omega[1 - 2(v + 1)x_{\mathrm{e}}]$ 随 $v$ 线性减小，间隔减到零处就是束缚能级的上限：

$$
v_{\max} < \frac{1}{2x_{\mathrm{e}}} - \frac12 = \frac{2hc\tilde D_{\mathrm{e}}}{\hbar\omega} - \frac12,
$$
Morse 振子只有有限个束缚态。基态能量，即振动**零点能**，为

$$
E_0 = \frac12\hbar\omega\Big(1 - \frac12x_{\mathrm{e}}\Big) .
$$
因为有零点能，从振动基态算起的解离能比势阱深度小一个零点能：

$$
hc\tilde D_0 = hc\tilde D_{\mathrm{e}} - E_0 .
$$
实验测得的解离能是 $\tilde D_0$，量子化学计算给出的势能曲线极小值对应 $\tilde D_{\mathrm{e}}$，比较二者时必须作零点能校正。另一个差别是：Morse 势不对称，基态的核间距期望值 $R_0 = \langle R\rangle$ 略大于势能极小处的 $R_{\mathrm{e}}$，振动激发后差别更大。

真实分子的能级一般写成级数

$$
G(v) = \Big(v + \frac12\Big)\tilde\nu_{\mathrm{e}} - \Big(v + \frac12\Big)^2\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} + \Big(v + \frac12\Big)^3\tilde\nu_{\mathrm{e}}y_{\mathrm{e}} + \cdots,
$$
$\tilde\nu_{\mathrm{e}}$、$\tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$、$\tilde\nu_{\mathrm{e}}y_{\mathrm{e}}$ 等由拟合实验光谱得到（$\tilde\nu_{\mathrm{e}}$ 即谐振波数，文献中常记作 $\omega_{\mathrm{e}}$）。现代高精度光谱学使用形式更复杂、以 Morse 势为基础的势函数，如 Morse/长程（MLR）势。

![$\ce{HCl}$ 的 Morse 势（实线）与谐振子近似（虚线）。Morse 参数取 $\tilde\nu_{\mathrm{e}} = 2991\,\mathrm{cm^{-1}}$、$\tilde D_{\mathrm{e}} = 37\,230\,\mathrm{cm^{-1}}$、$R_{\mathrm{e}} = 127.5\,\mathrm{pm}$，共有 25 个束缚振动能级，间隔随 $v$ 增大而减小；谐振子的能级（点线）等间隔，势能无限增大，不能解离。$\tilde D_0$ 与 $\tilde D_{\mathrm{e}}$ 相差零点能](./plots/morse-potential.py)

**例 16.1.1** $\ce{H^{35}Cl}$ 的光谱常数为 $\tilde\nu_{\mathrm{e}} = 2990.9\,\mathrm{cm^{-1}}$、$\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 52.8\,\mathrm{cm^{-1}}$，实验解离能 $D_0 = 4.432\,\mathrm{eV}$。求力常数、零点能、基频、第一泛频与势阱深度。

$\mu = 0.9796\,\mathrm{u}$，$k_{\mathrm{f}} = \mu(2\pi c\tilde\nu_{\mathrm{e}})^2 = 516\,\mathrm{N\,m^{-1}}$。零点能 $G(0) = \frac12\tilde\nu_{\mathrm{e}} - \frac14\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 1482\,\mathrm{cm^{-1}}$（$0.184\,\mathrm{eV}$）。基频 $G(1) - G(0) = \tilde\nu_{\mathrm{e}} - 2\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 2885\,\mathrm{cm^{-1}}$（实测 $2886\,\mathrm{cm^{-1}}$）；第一泛频 $G(2) - G(0) = 2\tilde\nu_{\mathrm{e}} - 6\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 5665\,\mathrm{cm^{-1}}$（实测 $5668\,\mathrm{cm^{-1}}$），比基频的两倍小 $107\,\mathrm{cm^{-1}}$。势阱深度 $D_{\mathrm{e}} = D_0 + G(0) = 4.616\,\mathrm{eV}$。若完全按 Morse 势由 $\tilde\nu_{\mathrm{e}}$ 与 $\tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$ 反推，$\tilde D_{\mathrm{e}} = \tilde\nu_{\mathrm{e}}^2/4\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 42\,300\,\mathrm{cm^{-1}}$（$5.25\,\mathrm{eV}$），比实际值大约 $14\%$：Morse 势描述势阱底部很好，在解离极限附近不够准确。

## 16.2. 双原子分子的振动跃迁选律

### 16.2.1. 总选律

用 $\varepsilon$ 标记电子态，暂不考虑转动。按 Born–Oppenheimer 近似，振动–电子态写成 $\vert\varepsilon, v\rangle = \psi_\varepsilon(\boldsymbol{r}; x)\,\chi_v(x)$。振动跃迁的跃迁偶极矩为

$$
\boldsymbol{p}_{v'v} = \langle\varepsilon, v'\vert\boldsymbol{p}\vert\varepsilon, v\rangle = \langle v'\vert\boldsymbol{p}_\varepsilon(x)\vert v\rangle,\qquad \boldsymbol{p}_\varepsilon(x) = \langle\varepsilon\vert\boldsymbol{p}\vert\varepsilon\rangle,
$$
先对电子坐标积分，$\boldsymbol{p}_\varepsilon(x)$ 是分子处于电子态 $\varepsilon$ 时的偶极矩，它随核间距变化。把它在平衡位置展开，

$$
\boldsymbol{p}_\varepsilon(x) = \boldsymbol{p}_0 + \Big(\frac{\mathrm{d}\boldsymbol{p}}{\mathrm{d}x}\Big)_0x + \frac12\Big(\frac{\mathrm{d}^2\boldsymbol{p}}{\mathrm{d}x^2}\Big)_0x^2 + \cdots,
$$
代入得

$$
\boldsymbol{p}_{v'v} = \boldsymbol{p}_0\langle v'\vert v\rangle + \Big(\frac{\mathrm{d}\boldsymbol{p}}{\mathrm{d}x}\Big)_0\langle v'\vert x\vert v\rangle + \frac12\Big(\frac{\mathrm{d}^2\boldsymbol{p}}{\mathrm{d}x^2}\Big)_0\langle v'\vert x^2\vert v\rangle + \cdots
$$
$v' \ne v$ 时第一项因振动态正交而为零：永久偶极矩本身不引起振动跃迁。$x$ 很小，只保留一阶项，跃迁偶极矩不为零的必要条件是 $(\mathrm{d}\boldsymbol{p}/\mathrm{d}x)_0 \ne \boldsymbol{0}$。所以双原子分子振动跃迁的总选律是：分子的偶极矩必须随（偏离平衡键长的）振动而变化。同核双原子分子的偶极矩恒为零，没有红外吸收；所有异核双原子分子都有。

### 16.2.2. 特定选律

保留一阶项，$\boldsymbol{p}_{v'v} = (\mathrm{d}\boldsymbol{p}/\mathrm{d}x)_0\langle v'\vert x\vert v\rangle$。用**升降算符**（[定义 2.4.1](/6.2.2#def-2.4.1)）把位移写成

$$
x = \Big(\frac{\hbar}{2\mu\omega}\Big)^{1/2}(\hat a + \hat a^\dagger),\qquad \hat a\vert v\rangle = v^{1/2}\vert v - 1\rangle,\qquad \hat a^\dagger\vert v\rangle = (v + 1)^{1/2}\vert v + 1\rangle,
$$
$x\vert v\rangle$ 只含 $\vert v \pm 1\rangle$，立即得到

$$
\boldsymbol{p}_{v+1,v} = (v + 1)^{1/2}\Big(\frac{\hbar}{2\mu\omega}\Big)^{1/2}\Big(\frac{\mathrm{d}\boldsymbol{p}}{\mathrm{d}x}\Big)_0,\qquad \boldsymbol{p}_{v-1,v} = v^{1/2}\Big(\frac{\hbar}{2\mu\omega}\Big)^{1/2}\Big(\frac{\mathrm{d}\boldsymbol{p}}{\mathrm{d}x}\Big)_0,
$$
其余为零。所以在谐振子近似下，异核双原子分子振动跃迁的特定选律是

$$
\Delta v = \pm1 .
$$
吸收强度正比于 $\lvert\boldsymbol{p}_{v'v}\rvert^2$，即正比于 $\lvert\mathrm{d}\boldsymbol{p}/\mathrm{d}x\rvert^2$：键的极性随伸缩变化越大，红外吸收越强。由式 (16.1)，所有 $v + 1 \leftarrow v$ 跃迁的波数都等于 $\tilde\nu$，谐振的异核双原子分子的振动光谱只有一条谱线。常温下 $hc\tilde\nu \gg k_{\mathrm{B}}T$（$\tilde\nu = 2000\,\mathrm{cm^{-1}}$ 时 $hc\tilde\nu/k_{\mathrm{B}}T \approx 10$），几乎所有分子都处于 $v = 0$，观测到的主要是 $1 \leftarrow 0$ 的**基频**。

**例 16.2.1** $\ce{^{12}C^{16}O}$ 的基频为 $2143\,\mathrm{cm^{-1}}$，$\ce{H^{35}Cl}$ 为 $2886\,\mathrm{cm^{-1}}$。按谐振子估计力常数：$\ce{CO}$ 的 $\mu = 6.856\,\mathrm{u}$，$k_{\mathrm{f}} = \mu(2\pi c\tilde\nu)^2 = 1855\,\mathrm{N\,m^{-1}}$；$\ce{HCl}$ 的 $\mu = 0.9796\,\mathrm{u}$，$k_{\mathrm{f}} = 481\,\mathrm{N\,m^{-1}}$。三键的力常数约为单键的四倍；而 $\ce{HCl}$ 的振动波数高，主要因为约化质量小。（用谐振波数 $\tilde\nu_{\mathrm{e}}$ 代替基频会得到略大的值，如例 16.1.1 中 $\ce{HCl}$ 的 $516\,\mathrm{N\,m^{-1}}$。）

:::

### 16.2.3. 非谐性与泛频

实际光谱比上面的结论丰富，原因是两种非谐性。

首先，按 Morse 能级 (16.2)，不同的 $\Delta v = +1$ 跃迁波数不同：

$$
\tilde\nu(v + 1 \leftarrow v) = \tilde\nu_{\mathrm{e}} - 2(v + 1)\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} + \cdots
$$
从 $v = 1$ 出发的跃迁（热带）略低于基频，温度升高时在基频的低波数一侧出现。

其次，$\Delta v = \pm2, \pm3, \dots$ 的跃迁也变得允许，强度随 $\lvert\Delta v\rvert$ 增大迅速减弱（大致每增加一级弱一个数量级）。

**定义 16.2.1** 偶极矩随位移的变化含有二次及更高次项（$(\mathrm{d}^2\boldsymbol{p}/\mathrm{d}x^2)_0 \ne \boldsymbol{0}$ 等），使 $\langle v'\vert x^2\vert v\rangle$ 等矩阵元贡献 $\Delta v = \pm2, \dots$ 的跃迁，称为**电非谐性**；势能含有三次及更高次项，使振动本征态不再是谐振子的本征态（混入了 $\vert v \pm 1\rangle$、$\vert v \pm 2\rangle$ 等成分），即使偶极矩只有线性项也允许 $\Delta v = \pm2, \dots$ 的跃迁，称为**机械非谐性**。

$2 \leftarrow 0$、$3 \leftarrow 0$ 跃迁称为第一、第二泛频（first / second overtone），也就是红外光谱中的**倍频**，位置略低于基频的整数倍（例 16.1.1）。$\ce{O-H}$、$\ce{C-H}$、$\ce{N-H}$ 伸缩振动的泛频与合频落在近红外区，是近红外光谱分析的基础（[6.4.11 §11.4.2](/6.4.11#sec-11.4.2)）。

## 16.3. 双原子分子的振动 Raman 光谱

振动 Raman 跃迁由诱导偶极矩 $\boldsymbol{p}_{\mathrm{ind}} = \boldsymbol\alpha\boldsymbol{E}$ 的非对角矩阵元决定（[6.2.15 §15.3.2](/6.2.15#sec-15.3.2)）：

$$
\langle\varepsilon, v'\vert\boldsymbol\alpha\boldsymbol{E}\vert\varepsilon, v\rangle = \langle\varepsilon, v'\vert\boldsymbol\alpha\vert\varepsilon, v\rangle\boldsymbol{E} .
$$
与转动 Raman 不同，振动不改变分子相对于电场的取向，可以把 $\boldsymbol{E}$ 提出矩阵元。同样先对电子坐标积分，$\boldsymbol\alpha_\varepsilon(x)$ 是电子态 $\varepsilon$ 的极化率，在平衡位置展开：

$$
\langle v'\vert\boldsymbol\alpha_\varepsilon(x)\vert v\rangle\boldsymbol{E} = \Big[\boldsymbol\alpha_0\langle v'\vert v\rangle + \Big(\frac{\mathrm{d}\boldsymbol\alpha}{\mathrm{d}x}\Big)_0\langle v'\vert x\vert v\rangle + \cdots\Big]\boldsymbol{E} .
$$
第一项在 $v' \ne v$ 时为零。于是：

- 总选律：极化率必须随振动而变化，$(\mathrm{d}\boldsymbol\alpha/\mathrm{d}x)_0 \ne 0$。键伸长时电子云更容易变形，所有双原子分子（包括同核双原子分子）都满足，都有振动 Raman 光谱。所以 $\ce{H2}$、$\ce{N2}$、$\ce{O2}$ 的振动频率只能用 Raman 光谱（或电子光谱）测定。
- 特定选律：矩阵元与红外吸收中的 $\langle v'\vert x\vert v\rangle$ 相同，也是 $\Delta v = \pm1$。

振动 Raman 跃迁也伴随转动跃迁，选律是 $\Delta J = 0, \pm2$（[6.2.15 §15.5.6](/6.2.15#sec-15.5.6)），分别给出 Q 支、S 支与 O 支；$\Delta J = 0$ 的 Q 支谱线几乎重叠在振动频率处，通常是 Raman 光谱中最强的谱线。

## 16.4. 振转光谱：P 支与 R 支

气相分子的振动跃迁总伴随着转动跃迁。高分辨的红外光谱中，一个振动谱带展开成许多转动谱线（[5.5.5 §5.3.3](/5.5.5#sec-5.3.3) 已给出入门）。振动–转动能级为

$$
S(v, J) = G(v) + \tilde B_vJ(J + 1),
$$
转动常量 $\tilde B_v$ 与振动态有关：振动激发后核间距的平均值增大，$\langle R^{-2}\rangle$ 减小，所以 $\tilde B_v = \tilde B_{\mathrm{e}} - \tilde\alpha_{\mathrm{e}}(v + \frac12)$ 随 $v$ 减小（$\tilde\alpha_{\mathrm{e}} > 0$ 为振转耦合常数）。

对 $^1\Sigma$ 电子态的双原子分子，振转跃迁的选律是 $\Delta v = \pm1$、$\Delta J = \pm1$：光子带有一个单位的角动量，振动跃迁本身不能提供角动量，转动量子数必须改变（$\ce{NO}$ 这样有电子轨道角动量的分子例外，还有 $\Delta J = 0$ 的 Q 支）。以 $\tilde\nu_0 = G(1) - G(0)$ 为带心，$J$ 为下能级的转动量子数：

- R 支（$\Delta J = +1$，$J + 1 \leftarrow J$，$J = 0, 1, 2, \dots$）：

  $$
  \tilde\nu_{\mathrm{R}}(J) = \tilde\nu_0 + (\tilde B_1 + \tilde B_0)(J + 1) + (\tilde B_1 - \tilde B_0)(J + 1)^2 ;
  $$
- P 支（$\Delta J = -1$，$J - 1 \leftarrow J$，$J = 1, 2, \dots$）：

  $$
  \tilde\nu_{\mathrm{P}}(J) = \tilde\nu_0 - (\tilde B_1 + \tilde B_0)J + (\tilde B_1 - \tilde B_0)J^2 .
  $$

若 $\tilde B_1 = \tilde B_0 = \tilde B$，谱线位于 $\tilde\nu_0 \pm 2\tilde Bm$（$m = 1, 2, \dots$），带心处缺一条线，两侧第一条谱线相距 $4\tilde B$。实际上 $\tilde B_1 < \tilde B_0$，二次项为负：R 支的谱线越来越密，P 支越来越疏。各谱线的强度正比于下能级的 Boltzmann 布居，两支各有一个强度极大值。由此可以从同一张谱图中分别求出两个振动态的转动常量：取同一个末态的 R 支与 P 支谱线相减，

$$
\tilde\nu_{\mathrm{R}}(J - 1) - \tilde\nu_{\mathrm{P}}(J + 1) = 4\tilde B_0\Big(J + \frac12\Big),\qquad \tilde\nu_{\mathrm{R}}(J) - \tilde\nu_{\mathrm{P}}(J) = 4\tilde B_1\Big(J + \frac12\Big),
$$
前者是下能级 $J - 1$ 与 $J + 1$ 的能量差，只含 $\tilde B_0$；后者是上能级的能量差，只含 $\tilde B_1$。这种方法称为组合差法。

![$300\,\mathrm{K}$ 时 $\ce{HCl}$ 基频带的振转光谱（按上面的公式与 Boltzmann 分布计算）：带心 $2886\,\mathrm{cm^{-1}}$ 处没有谱线（没有 Q 支），左侧为 P 支、右侧为 R 支；由于 $\tilde B_1 < \tilde B_0$，R 支逐渐变密、P 支逐渐变疏。每条谱线旁较弱的伴线来自 $\ce{H^{37}Cl}$（丰度约 $24\%$），约化质量稍大，谱线向低波数移动约 $2\,\mathrm{cm^{-1}}$](./plots/hcl-rovibrational.py)

## 16.5. 多原子分子的简正模式

### 16.5.1. 振动自由度

$N$ 个原子的分子有 $3N$ 个原子坐标（自由度）。其中 3 个是分子整体的平动；非线形分子有 3 个整体转动，线形分子只有 2 个（绕分子轴的转动不改变原子位置）。剩下的是振动自由度：

$$
\text{非线形分子：}3N - 6,\qquad \text{线形分子：}3N - 5 .
$$
例如 $\ce{H2O}$ 有 3 个振动自由度，$\ce{CO2}$ 有 4 个，$\ce{C6H6}$ 有 30 个。面对 $3N$ 个耦合在一起的坐标，需要解决两个问题：怎样系统地把振动与平动、转动分开，怎样用简洁的方式描述每一种振动。答案是简正模式，它们的对称性又由群论给出。

### 16.5.2. 简正坐标

设 $x_i$（$i = 1, \dots, 3N$）是各原子笛卡儿坐标偏离平衡位置的位移。势能在平衡构型处展开，取 $V_0 = 0$，平衡处一阶导数为零，略去三次以上的项：

$$
V = \frac12\sum_{i,j}k_{ij}x_ix_j,\qquad k_{ij} = \Big(\frac{\partial^2V}{\partial x_i\partial x_j}\Big)_0,
$$
$k_{ij}$ 称为广义力常数。引入质量加权坐标 $q_i = m_i^{1/2}x_i$（$m_i$ 是坐标 $x_i$ 所属原子的质量），经典动能化为 $\frac12\sum_im_i\dot x_i^2 = \frac12\sum_i\dot q_i^2$，总能量为

$$
E = \frac12\sum_i\dot q_i^2 + \frac12\sum_{i,j}K_{ij}q_iq_j,\qquad K_{ij} = \Big(\frac{\partial^2V}{\partial q_i\partial q_j}\Big)_0 = \frac{k_{ij}}{(m_im_j)^{1/2}} .
$$
动能已经是平方和，困难在于势能中 $i \ne j$ 的交叉项把各坐标耦合在一起。$K$ 是实对称矩阵，即质量加权的 **Hesse 矩阵**，可以用正交变换对角化（**谱定理**）；正交变换保持 $\sum_i\dot q_i^2$ 的形式不变，所以：

**定义 16.5.1（简正坐标）** 设 $L$ 是使质量加权 Hesse 矩阵对角化的正交矩阵，$L^{\mathsf T}KL = \operatorname{diag}(k_1, \dots, k_{3N})$。坐标 $Q_i = \sum_jL_{ji}q_j$ 称为**简正坐标**，用它们表示的能量没有交叉项：

$$
E = \frac12\sum_i\dot Q_i^2 + \frac12\sum_ik_iQ_i^2,\qquad k_i = \Big(\frac{\partial^2V}{\partial Q_i^2}\Big)_0 .
$$

每个简正坐标描述所有原子以同一频率、按确定的振幅比同步运动，即一个**简正模式**（[5.1.7](/5.1.7)）。平动与转动不改变势能，对应 $k_i = 0$ 的 5 或 6 个简正坐标，可以直接剔除；其余 $3N - 6$ 或 $3N - 5$ 个 $k_i > 0$ 的坐标就是分子的振动。所以求简正模式就是求质量加权 Hesse 矩阵的本征值与本征向量，这正是量子化学程序做"频率计算"的方法。简正坐标是哈密顿量的对称性所允许的独立运动，它们按分子点群的不可约表示变换（[6.2.11 §11.3.3](/6.2.11#sec-11.3.3)）。

### 16.5.3. 量子化与振动零点能

用简正坐标，振动哈密顿量分解为独立的项之和：

$$
\hat H = \sum_i\hat H_i,\qquad \hat H_i = -\frac{\hbar^2}{2}\frac{\partial^2}{\partial Q_i^2} + \frac12k_iQ_i^2,
$$
每个 $\hat H_i$ 都是质量为 1、力常数为 $k_i$ 的一维谐振子。于是

$$
E = \sum_i\Big(v_i + \frac12\Big)\hbar\omega_i,\qquad \omega_i = k_i^{1/2},\qquad v_i = 0, 1, 2, \dots
$$
振动波函数是各简正模式波函数之积，

$$
\Psi = \prod_i\chi_{v_i}(Q_i),\qquad \chi_{v_i}(Q_i) = N_{v_i}H_{v_i}(\beta_iQ_i)\,\mathrm{e}^{-\beta_i^2Q_i^2/2},\qquad \beta_i = \Big(\frac{\omega_i}{\hbar}\Big)^{1/2},
$$
$H_v$ 是 **Hermite 多项式**，$N_v$ 是归一化常数。振动态常简记为 $\vert v_1v_2\cdots\rangle$。振动基态 $\vert 0_10_2\cdots\rangle$ 有两个重要性质：

- 分子有振动零点能 $E_0 = \frac12\sum_i\hbar\omega_i$，它是分子的固有性质，是内能的一部分。大分子的振动零点能很可观：50 个原子的分子有 144 个振动模式，即使所有波数都只有 $300\,\mathrm{cm^{-1}}$，零点能也有约 $2.7\,\mathrm{eV}$（$260\,\mathrm{kJ\,mol^{-1}}$）。计算反应热与活化能时必须计入零点能的差（**动力学同位素效应**也源于此）。
- 因为 $H_0 = 1$，基态波函数是 Gauss 函数之积，$\Psi_0 = N\exp\big(-\frac12\sum_i\beta_i^2Q_i^2\big)$。指数中的二次型正比于振动势能（每个 $\beta_i^2Q_i^2 = 2\cdot\frac12k_iQ_i^2/\hbar\omega_i$），在所有对称操作下不变，所以振动基态属于分子点群的**全对称表示**。第一激发态 $\chi_1 \propto Q_i\,\mathrm{e}^{-\beta_i^2Q_i^2/2}$，与简正坐标 $Q_i$ 属于同一个不可约表示。这两点是下面用群论判断选律的出发点。

以上把势能截断到二次项，统称简谐近似。多原子分子同样有非谐效应：泛频、**合频**（两个模式同时激发）以及频率相近的能级之间的 **Fermi 共振**，见 [6.4.11 §11.1.6](/6.4.11#sec-11.1.6)。

### 16.5.4. 例：线形三原子分子的伸缩振动

考虑线形的 $\ce{BAB}$ 分子（如 $\ce{CO2}$，B 为 O、A 为 C），只看沿分子轴的位移，设 B–A 键的力常数为 $k_{\mathrm{f}}$、两个键之间没有相互作用。按原子 1（B）、2（A）、3（B）排列，势能 $V = \frac12k_{\mathrm{f}}[(x_2 - x_1)^2 + (x_3 - x_2)^2]$。对角化质量加权的 $3 \times 3$ Hesse 矩阵，得到一个 $k = 0$ 的平动和两个简正模式：

$$
\begin{aligned}
\text{对称伸缩：}\quad & Q_{\mathrm{s}} = \frac{1}{\sqrt2}(q_1 - q_3), & k_{\mathrm{s}} &= \frac{k_{\mathrm{f}}}{m_{\mathrm{B}}}, \\
\text{反对称伸缩：}\quad & Q_{\mathrm{a}} = \frac{1}{\sqrt{2m}}\big(m_{\mathrm{A}}^{1/2}q_1 - 2m_{\mathrm{B}}^{1/2}q_2 + m_{\mathrm{A}}^{1/2}q_3\big), & k_{\mathrm{a}} &= \frac{k_{\mathrm{f}}m}{m_{\mathrm{A}}m_{\mathrm{B}}},
\end{aligned}
$$
其中 $m = m_{\mathrm{A}} + 2m_{\mathrm{B}}$ 是分子的总质量。对称伸缩中中心原子不动，两端原子反向运动，频率只取决于 B 的质量；反对称伸缩中两端原子同向运动，中心原子反向运动、振幅是它们的 $2m_{\mathrm{B}}/m_{\mathrm{A}}$ 倍，使质心不动。原子的相对质量既决定简正模式的形状，也决定其有效质量与频率。

对 $\ce{CO2}$，模型给出 $\omega_{\mathrm{a}}/\omega_{\mathrm{s}} = (1 + 2m_{\mathrm{O}}/m_{\mathrm{C}})^{1/2} = 1.91$，而实测 $2349/1333 = 1.76$（$1333\,\mathrm{cm^{-1}}$ 是因 Fermi 共振分裂为 $1285$、$1388\,\mathrm{cm^{-1}}$ 的两条 Raman 线的平均值）。差别说明两个 C=O 键之间存在相互作用力常数；完整的力场要在 Hesse 矩阵中加入交叉项。$\ce{CO2}$ 另有一对垂直于分子轴的弯曲振动，二者简并，构成 $3N - 5 = 4$ 个振动模式。

![$\ce{CO2}$ 的四个简正模式（箭头表示原子位移的方向与相对大小；伸缩模式由线形链的质量加权 Hesse 矩阵数值求得）。对称伸缩只有 Raman 活性；反对称伸缩与两个简并的弯曲振动只有红外活性（16.6 节）](./plots/co2-normal-modes.py)

## 16.6. 多原子分子的红外与 Raman 活性

### 16.6.1. 选律

把偶极矩按简正坐标展开，$\boldsymbol{p} = \boldsymbol{p}_0 + \sum_i(\partial\boldsymbol{p}/\partial Q_i)_0Q_i + \cdots$，只保留一阶项。第 $i$ 个模式单独跃迁的跃迁偶极矩为

$$
\langle\cdots v_i'\cdots\vert\boldsymbol{p}\vert\cdots v_i\cdots\rangle = \Big(\frac{\partial\boldsymbol{p}}{\partial Q_i}\Big)_0\langle v_i'\vert Q_i\vert v_i\rangle .
$$
$Q_i$ 是一维谐振子的坐标，可以写成升降算符之和，所以 $\langle v_i'\vert Q_i\vert v_i\rangle$ 只在 $v_i' = v_i \pm 1$ 时不为零：在简谐近似下，每个简正模式的特定选律都是 $\Delta v_i = \pm1$，其他模式的量子数不变。极化率同样展开，$\langle v_i'\vert\boldsymbol\alpha\vert v_i\rangle\boldsymbol{E} = (\partial\boldsymbol\alpha/\partial Q_i)_0\boldsymbol{E}\langle v_i'\vert Q_i\vert v_i\rangle$，Raman 的特定选律也是 $\Delta v_i = \pm1$。

更重要的是总选律：一个简正模式能否在红外或 Raman 光谱中出现。

**定义 16.6.1（红外活性）** 若简正模式使分子的偶极矩发生变化，$(\partial\boldsymbol{p}/\partial Q_i)_0 \ne \boldsymbol{0}$，则该模式具有**红外活性**，能产生红外吸收（电偶极振动跃迁）。

**定义 16.6.2（Raman 活性）** 若简正模式使分子的极化率发生变化，$(\partial\boldsymbol\alpha/\partial Q_i)_0 \ne 0$（至少一个张量分量的导数不为零），则该模式具有 **Raman 活性**。

简单的分子可以直接判断红外活性。例如 $\ce{CO2}$ 的对称伸缩不改变偶极矩（始终为零），$(\partial\boldsymbol{p}/\partial Q_{\mathrm{s}})_0 = \boldsymbol{0}$，没有红外活性；反对称伸缩使偶极矩沿分子轴振荡，有红外活性。Raman 活性的直观判断则困难得多：极化率是张量，它是否随某个振动变化往往看不出来。群论给出了系统而简洁的判据。

### 16.6.2. 群论判据

判断活性不需要知道简正坐标的具体形式，只需要知道它属于哪个不可约表示。常温下各模式基本处于基态，所以只关心 $v_i = 0 \to 1$ 的基本跃迁，即**基频**。由 16.5.3 节，振动基态属于全对称表示，$\vert 1_i\rangle$ 与 $Q_i$ 属于同一个不可约表示 $\Gamma_i$。

- 红外：跃迁偶极矩 $\langle 1_i\vert\boldsymbol{p}\vert 0\rangle$ 的三个分量 $\langle 1_i\vert p_x\vert 0\rangle$ 等，被积函数的表示为 $\Gamma_i \otimes \Gamma(p_x) \otimes A_1$。由 [定理 11.4.4](/6.2.11#thm-11.4.4)，至少一个分量不为零要求 $\Gamma_i$ 与偶极矩的某个分量属于同一个不可约表示；偶极矩的分量与 $x$、$y$、$z$ 变换方式相同。
- Raman：$\langle 1_i\vert\boldsymbol\alpha\vert 0\rangle$ 不为零要求 $\Gamma_i$ 与极化率的某个分量属于同一个不可约表示；极化率张量的分量 $\alpha_{xx}, \alpha_{xy}, \dots$ 与二次函数 $x^2, xy, \dots$ 变换方式相同。

由此得到判据：

**定理 16.6.1** 在简谐近似下，简正模式的基频具有红外活性的必要条件是它与 $x$、$y$、$z$ 之一属于同一个不可约表示；具有 Raman 活性的必要条件是它与某个二次函数（$x^2$、$y^2$、$z^2$、$xy$、$yz$、$zx$ 或其组合）属于同一个不可约表示。

这两列信息都写在**特征标表**的右侧（[6.2.10 §10.3.3](/6.2.10#sec-10.3.3)）。完整的步骤是：

1. 以所有原子的 $3N$ 个位移坐标为基，求可约表示 $\Gamma_{3N}$ 的特征标（简便规则：$\chi_{3N}(R) =$ 不动原子数 $\times\ \chi_{xyz}(R)$，[6.2.11 §11.2.2](/6.2.11#sec-11.2.2)）；
2. 用**约化公式**把 $\Gamma_{3N}$ 分解为不可约表示的直和；
3. 扣除平动（与 $x, y, z$ 相同）与转动（与 $R_x, R_y, R_z$ 相同）的不可约表示，得到 $\Gamma_{\mathrm{vib}}$；
4. 对照特征标表，逐个判断红外与 Raman 活性。

偏振的信息也一并得到：与 $z$ 同属一个表示的模式只能被沿 $z$ 偏振的光激发。

### 16.6.3. 例子

**例 16.6.1** $\ce{H2O}$（$C_{2\mathrm{v}}$，分子在 $xz$ 平面内）。[例 11.2.4](/6.2.11#ex-11.2.4) 已求出 $\Gamma_{\mathrm{vib}} = 2A_1 + B_1$：对称伸缩 $\nu_1$（$a_1$，$3657\,\mathrm{cm^{-1}}$）、弯曲 $\nu_2$（$a_1$，$1595\,\mathrm{cm^{-1}}$）、不对称伸缩 $\nu_3$（$b_1$，$3756\,\mathrm{cm^{-1}}$）。$C_{2\mathrm{v}}$ 中 $z$ 属于 $A_1$、$x$ 属于 $B_1$，所以三个模式都有红外活性，$a_1$ 模式由 $z$ 偏振光激发，$b_1$ 模式由 $x$ 偏振光激发。$C_{2\mathrm{v}}$ 的四个不可约表示都有对应的二次函数（$A_1$：$x^2, y^2, z^2$；$A_2$：$xy$；$B_1$：$xz$；$B_2$：$yz$），所以三个模式也都有 Raman 活性。

**例 16.6.2** $\ce{CO2}$（$D_{\infty\mathrm{h}}$）。四个振动模式为 $\Gamma_{\mathrm{vib}} = \Sigma_{\mathrm{g}}^+ + \Sigma_{\mathrm{u}}^+ + \Pi_{\mathrm{u}}$：对称伸缩对所有操作都对称，属于 $\sigma_{\mathrm{g}}^+$；反对称伸缩在反演下变号、在含轴的镜面下不变，属于 $\sigma_{\mathrm{u}}^+$；两个弯曲振动分别在 $xz$、$yz$ 平面内，构成二维的 $\pi_{\mathrm{u}}$。在 $D_{\infty\mathrm{h}}$ 中 $z$ 属于 $\Sigma_{\mathrm{u}}^+$，$(x, y)$ 属于 $\Pi_{\mathrm{u}}$，二次函数 $x^2 + y^2$、$z^2$ 属于 $\Sigma_{\mathrm{g}}^+$，$(xz, yz)$ 属于 $\Pi_{\mathrm{g}}$，$(x^2 - y^2, xy)$ 属于 $\Delta_{\mathrm{g}}$。所以 $\sigma_{\mathrm{u}}^+$（$2349\,\mathrm{cm^{-1}}$，$z$ 偏振）与 $\pi_{\mathrm{u}}$（$667\,\mathrm{cm^{-1}}$，$x, y$ 偏振）有红外活性而无 Raman 活性；$\sigma_{\mathrm{g}}^+$ 只有 Raman 活性。这与直观判断一致：两个弯曲振动都使偶极矩垂直于分子轴振荡。

**例 16.6.3** $\ce{CH4}$（$T_{\mathrm{d}}$）。五个原子的位移给出

| $T_{\mathrm{d}}$ | $E$ | $8C_3$ | $3C_2$ | $6S_4$ | $6\sigma_{\mathrm{d}}$ |
|---|---|---|---|---|---|
| 不动原子数 | $5$ | $2$ | $1$ | $1$ | $3$ |
| $\chi_{xyz}$ | $3$ | $0$ | $-1$ | $-1$ | $1$ |
| $\Gamma_{3N}$ | $15$ | $0$ | $-1$ | $-1$ | $3$ |

$C_3$ 的特征标为零：$C_3$ 把 $x, y, z$ 变成它们的线性组合，对角元之和 $1 + 2\cos 120^\circ = 0$（与 [例 11.2.2](/6.2.11#ex-11.2.2) 中 $\ce{NH3}$ 的 N 原子 p 轨道相同）。约化（$h = 24$）：$a_{A_1} = \frac{1}{24}(15 - 3 - 6 + 18) = 1$，$a_{A_2} = 0$，$a_E = \frac{1}{24}(30 - 6) = 1$，$a_{T_1} = \frac{1}{24}(45 + 3 - 6 - 18) = 1$，$a_{T_2} = \frac{1}{24}(45 + 3 + 6 + 18) = 3$，即

$$
\Gamma_{3N} = A_1 + E + T_1 + 3T_2 .
$$
扣除平动 $T_2$ 与转动 $T_1$，$\Gamma_{\mathrm{vib}} = A_1 + E + 2T_2$，维数 $1 + 2 + 6 = 9 = 3N - 6$。在 $T_{\mathrm{d}}$ 中 $(x, y, z)$ 属于 $T_2$；二次函数 $x^2 + y^2 + z^2$ 属于 $A_1$，$(2z^2 - x^2 - y^2, x^2 - y^2)$ 属于 $E$，$(xy, yz, zx)$ 属于 $T_2$。所以只有两个 $t_2$ 模式有红外活性（$3019$、$1306\,\mathrm{cm^{-1}}$），四个模式（$a_1$ $2917$、$e$ $1534$、两个 $t_2$）都有 Raman 活性。

:::

### 16.6.4. 互斥规则

$\ce{H2O}$ 的三个模式同时具有红外与 Raman 活性，$\ce{CO2}$ 中有红外活性的模式都没有 Raman 活性，反之亦然。后者是一条普遍规律：

**定义 16.6.3（互斥规则）** 有反演中心的分子，其简正模式不能同时具有红外活性与 Raman 活性。这一规律称为**互斥规则**。

**证明** 分子有**反演中心**时，点群的每个不可约表示在反演下要么对称（g），要么反对称（u）。$x, y, z$ 在反演下变号，属于 u 表示；二次函数在反演下不变，属于 g 表示。由定理 16.6.1，有红外活性的模式必须是 u，有 Raman 活性的模式必须是 g，二者不能兼得。$\square$

互斥规则只限制有反演中心的分子；没有反演中心的分子（$\ce{H2O}$、$\ce{CH4}$）的模式可以同时有两种活性。有反演中心的分子还可能有两种活性都没有的模式（如乙烯的 $a_{\mathrm{u}}$ 扭曲振动）。比较红外与 Raman 光谱中是否有频率相同的谱带，是判断分子是否有反演中心的简便方法。

## 16.7. 红外光谱的特征峰

对复杂的、尤其是对称性低的分子，作完整的简正模式分析非常繁琐。实验发现，不同分子中相同的基团或化学键在红外光谱中出现在相同或相近的位置，所以可以用它们来鉴定局部结构。简正模式与分子轨道类似，原则上涉及所有原子的运动，是"离域"的；但当一个键的伸缩与其他运动的频率相差很大（例如 $\ce{X-H}$ 键，H 很轻；$\ce{C=O}$、$\ce{C#N}$，力常数很大）时，对应的简正模式几乎只是这个键的伸缩，可以看成简正模式的定域化近似。代表某个键或基团的强吸收峰称为该基团的特征峰，其位置即**基团频率**。

| 区域 | 波数 / $\mathrm{cm^{-1}}$ | 基团 | 振动方式 |
|---|---|---|---|
| $\ce{X-H}$ 伸缩区（$3700$–$2500$） | $3650$–$2500$ | $\ce{O-H}$（游离到强氢键、羧酸） | 伸缩 |
| | $3500$–$3300$ | $\ce{N-H}$ | 伸缩 |
| | $3300$–$2800$ | $\ce{C-H}$ | 伸缩 |
| 三键与累积双键区（$2500$–$2000$） | $2300$–$2100$ | $\ce{C#C}$、$\ce{C#N}$ | 伸缩 |
| | $2250$–$1950$ | $\ce{C=C=C}$、$\ce{N=C=O}$ 等 | 伸缩 |
| 双键区（$2000$–$1450$） | $1900$–$1630$ | $\ce{C=O}$、$\ce{C=N}$ | 伸缩 |
| | $1680$–$1450$ | $\ce{C=C}$（烯烃、芳环） | 伸缩 |
| 指纹区（$1500$–$600$） | $1500$–$1300$ | $\mathrm{C(sp^3)}$–H | 弯曲 |
| | $1300$–$1000$ | $\ce{C-O}$、$\ce{C-N}$ | 伸缩 |
| | $1000$–$600$ | $\mathrm{C(sp^2)}$–H | 面外弯曲 |

高波数一侧的谱带稀疏、易于辨认，称为官能团区。$1500\,\mathrm{cm^{-1}}$ 以下主要是**弯曲振动**和单键伸缩振动，它们彼此强烈耦合，谱带密集，对分子骨架和环境的细微变化非常敏感，即**指纹区**：两个化合物的指纹区完全一致，几乎可以断定是同一物质。特征频率的影响因素与谱图解析见 [6.4.11 §11.2](/6.4.11#sec-11.2)。

## 小结

- 双原子分子：简谐近似 $E_v = (v + \frac12)\hbar\omega$，$\omega = (k_{\mathrm{f}}/\mu)^{1/2}$；Morse 势（定义 16.1.1）给出 $E_v = (v + \frac12)\hbar\omega - (v + \frac12)^2\hbar\omega x_{\mathrm{e}}$，能级收敛、束缚态有限；$hc\tilde D_0 = hc\tilde D_{\mathrm{e}} - E_0$。
- 选律：

  | | 红外吸收 | 振动 Raman |
  |---|---|---|
  | 决定量 | $\langle v'\vert\boldsymbol{p}\vert v\rangle$ | $\langle v'\vert\boldsymbol\alpha\vert v\rangle\boldsymbol{E}$ |
  | 总选律 | $(\partial\boldsymbol{p}/\partial Q)_0 \ne \boldsymbol{0}$（定义 16.6.1） | $(\partial\boldsymbol\alpha/\partial Q)_0 \ne 0$（定义 16.6.2） |
  | 双原子分子 | 只有异核 | 全部 |
  | 特定选律 | $\Delta v = \pm1$ | $\Delta v = \pm1$ |
  | 群论判据（定理 16.6.1） | 与 $x, y, z$ 同表示 | 与二次函数同表示 |

- 电非谐性与机械非谐性（定义 16.2.1）使 $\Delta v = \pm2, \dots$ 的泛频出现。
- 振转光谱：$\Delta J = \pm1$，R 支 $\tilde\nu_0 + 2\tilde B(J + 1)$、P 支 $\tilde\nu_0 - 2\tilde BJ$，带心无谱线；$\tilde B_1 < \tilde B_0$ 使 R 支变密；组合差法分别求 $\tilde B_0$、$\tilde B_1$。
- 多原子分子：$3N - 6$（线形 $3N - 5$）个振动自由度；简正坐标（定义 16.5.1）是质量加权 Hesse 矩阵的本征向量，把振动分解为独立的谐振子，$E = \sum_i(v_i + \frac12)\hbar\omega_i$；零点能不可忽略；振动基态是全对称的，$\vert 1_i\rangle$ 与 $Q_i$ 同属一个不可约表示。
- 典型结果：$\ce{H2O}$ $2A_1 + B_1$，全部红外、Raman 活性；$\ce{CO2}$ $\Sigma_{\mathrm{g}}^+$（R）$+ \Sigma_{\mathrm{u}}^+ + \Pi_{\mathrm{u}}$（IR）；$\ce{CH4}$ $A_1 + E + 2T_2$，IR 2 条、Raman 4 条。互斥规则（定义 16.6.3）：有反演中心的分子，红外与 Raman 活性不兼得。
- 基团频率与指纹区把简正模式近似为定域的键振动，用于鉴定官能团。

## 思考题

1. $\ce{AuAg2}$ 是弯曲的三原子分子（$C_{2\mathrm{v}}$，Au 在顶点，分子在 $xz$ 平面内）。求振动模式的不可约表示，并判断各模式的红外与 Raman 活性。

   **答** $\Gamma_{3N}$ 的特征标：$E$：$9$；$C_2$：只有 Au 不动，$1 \times (-1) = -1$；$\sigma_{\mathrm{v}}(xz)$：三个原子都不动，$3 \times 1 = 3$；$\sigma_{\mathrm{v}}'(yz)$：只有 Au 不动，$1$。约化：$a_{A_1} = \frac14(9 - 1 + 3 + 1) = 3$，$a_{A_2} = \frac14(9 - 1 - 3 - 1) = 1$，$a_{B_1} = \frac14(9 + 1 + 3 - 1) = 3$，$a_{B_2} = \frac14(9 + 1 - 3 + 1) = 2$。扣除平动 $A_1 + B_1 + B_2$ 与转动 $A_2 + B_1 + B_2$，$\Gamma_{\mathrm{vib}} = 2A_1 + B_1$，与 $\ce{H2O}$ 相同。三个模式（两个 $a_1$、一个 $b_1$）都有红外活性，也都有 Raman 活性。

2. 判断 $\ce{SF6}$（$O_{\mathrm{h}}$）与平面 $\ce{BF3}$（$D_{3\mathrm{h}}$）中哪一个的振动光谱一定满足互斥规则。已知 $\ce{BF3}$ 的 $\Gamma_{\mathrm{vib}} = A_1' + A_2'' + 2E'$，$D_{3\mathrm{h}}$ 中 $(x, y)$ 属于 $E'$、$z$ 属于 $A_2''$，二次函数 $x^2 + y^2$、$z^2$ 属于 $A_1'$，$(x^2 - y^2, xy)$ 属于 $E'$。$\ce{BF3}$ 的各模式活性如何？

   **答** $\ce{SF6}$ 有反演中心，满足互斥规则；$\ce{BF3}$ 没有反演中心（$D_{3\mathrm{h}}$ 不含 $i$），不受限制。$\ce{BF3}$：$a_1'$（对称伸缩）只有 Raman 活性；$a_2''$（面外弯曲）只有红外活性（$z$ 偏振）；两个 $e'$ 模式（不对称伸缩与面内弯曲）既有红外活性也有 Raman 活性。所以 $\ce{BF3}$ 的两个 $e'$ 带在两种光谱中同时出现，这说明它没有反演中心。

3. 用升降算符证明：谐振子近似下 $\langle v'\vert x^2\vert v\rangle$ 只在 $v' = v, v \pm 2$ 时不为零，并说明电非谐性为什么首先产生 $\Delta v = \pm2$ 的泛频。

   **答** $x^2 = \frac{\hbar}{2\mu\omega}(\hat a + \hat a^\dagger)^2 = \frac{\hbar}{2\mu\omega}(\hat a^2 + \hat a^{\dagger2} + \hat a\hat a^\dagger + \hat a^\dagger\hat a)$。$\hat a^2$ 把 $\vert v\rangle$ 变为 $\vert v - 2\rangle$，$\hat a^{\dagger2}$ 变为 $\vert v + 2\rangle$，$\hat a\hat a^\dagger$ 与 $\hat a^\dagger\hat a$ 不改变 $v$，所以只有 $v' = v, v \pm 2$ 的矩阵元不为零。偶极矩展开中的二次项 $\frac12(\mathrm{d}^2\boldsymbol{p}/\mathrm{d}x^2)_0x^2$ 因此给出 $\Delta v = \pm2$ 的跃迁偶极矩（$\Delta v = 0$ 不是跃迁），其大小比一次项小一个 $x$ 的量级，所以第一泛频比基频弱得多；$x^3$ 项给出 $\Delta v = \pm3$，更弱。

4. $\ce{HCl}$ 振转光谱中 R(0) 在 $2906.25\,\mathrm{cm^{-1}}$，R(1) 在 $2925.90\,\mathrm{cm^{-1}}$，P(1) 在 $2865.10\,\mathrm{cm^{-1}}$，P(2) 在 $2843.62\,\mathrm{cm^{-1}}$。用组合差法求 $\tilde B_0$ 与 $\tilde B_1$。

   **答** 下能级：$\tilde\nu_{\mathrm{R}}(0) - \tilde\nu_{\mathrm{P}}(2) = 4\tilde B_0 \times \frac32 = 6\tilde B_0 = 62.63\,\mathrm{cm^{-1}}$，$\tilde B_0 = 10.44\,\mathrm{cm^{-1}}$。上能级：$\tilde\nu_{\mathrm{R}}(1) - \tilde\nu_{\mathrm{P}}(1) = 4\tilde B_1 \times \frac32 = 6\tilde B_1 = 60.80\,\mathrm{cm^{-1}}$，$\tilde B_1 = 10.13\,\mathrm{cm^{-1}}$。$\tilde B_1 < \tilde B_0$，振动激发使平均键长增大。
