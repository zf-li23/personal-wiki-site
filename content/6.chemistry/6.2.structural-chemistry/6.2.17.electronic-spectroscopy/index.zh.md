---
title: 电子光谱
description: 电子能级的光谱项与用群论判断电子跃迁选律（H₂、甲醛的 π*←n）；Franck–Condon 原理的半经典与量子表述、Franck–Condon 因子、位移谐振子与三种谱带形状、由谱带收敛求解离能；振动–电子耦合与振动允许的跃迁（甲醛、苯）；旋轨耦合与单重态–三重态跃迁；生色团；激发态的热衰变、荧光、磷光与热活化延迟荧光。
---

电子光谱来自分子的电子在不同电子态之间的跃迁，位于可见与紫外区。它是三类分子光谱中最复杂的：每个电子跃迁都伴随着振动与转动跃迁，谱图由许多振动谱带组成的带系构成；而对称性禁阻的跃迁又可以借助振动或自旋–轨道耦合"借"到强度。本章先用 [6.2.11](/6.2.11#sec-11.4.5) 的群论方法判断电子跃迁的选律，再用 **Franck–Condon 原理**解释伴随电子跃迁的振动结构，然后讨论振动允许与旋轨耦合允许的跃迁，最后介绍生色团与激发态的衰变途径。电子态的光谱项见 [6.2.8 §8.8](/6.2.8#sec-8.8)（双原子分子）与 [6.2.11 §11.4.3](/6.2.11#sec-11.4.3)（用直积推导），吸收的一般规律见 [6.2.15](/6.2.15)，振动的简正模式见 [6.2.16](/6.2.16)。紫外–可见光谱的仪器与应用见 [6.4.9](/6.4.9)，激发态的光化学见 [6.3.17 §17.2](/6.3.17#sec-17.2) 与 [6.5.31](/6.5.31)。

## 17.1. 电子能级与跃迁选律

### 17.1.1. 电子能级的标记

电子跃迁中电荷分布总要改变，跃迁偶极矩一般不会因分子本身的性质而全部消失，所以所有分子都有电子光谱，不需要考虑总选律。决定电子光谱的是电子能级与特定选律。分子的电子能级首先由**电子组态**决定；由于电子间的相互作用，一个组态分裂为能量不同的**光谱项**；计入**自旋–轨道耦合**，光谱项还会进一步分裂为光谱支项。所以电子能级用光谱项符号标记，选律也用光谱项来表述。为区分各个能级，光谱项前常加字母：X 表示基态；按能量由低到高，A、B、C…… 表示与基态**自旋多重度**相同的激发态，a、b、c…… 表示自旋多重度不同的激发态（这一命名多是历史形成的，不一定严格按能量排序）。

双原子分子的选律已在 [6.2.8 §8.9](/6.2.8#sec-8.9) 中给出：

- $\Delta S = 0$，$\Delta\Lambda = 0, \pm1$；
- $\Sigma^+ \leftrightarrow \Sigma^+$ 与 $\Sigma^- \leftrightarrow \Sigma^-$ 允许，$\Sigma^+ \leftrightarrow \Sigma^-$ 禁阻；
- 同核双原子分子 $\mathrm{u} \leftrightarrow \mathrm{g}$ 允许，$\mathrm{g} \leftrightarrow \mathrm{g}$、$\mathrm{u} \leftrightarrow \mathrm{u}$ 禁阻（**Laporte 规则**）。

$\Delta S = 0$ 来自电偶极算符与自旋无关；不计自旋–轨道耦合时，它对所有分子都成立。其余几条都是空间对称性的结果，可以统一地用群论得到。

### 17.1.2. 群论判断的一般流程

跃迁 $\mathrm{f} \leftarrow \mathrm{i}$ 允许的条件是**跃迁偶极矩** $\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ 不为零。由 [定理 11.4.4](/6.2.11#thm-11.4.4)，被积函数 $\Psi_{\mathrm{f}}^*\boldsymbol{p}\Psi_{\mathrm{i}}$ 的表示必须含有**全对称表示**，即 $\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ 必须含有偶极矩某个分量（与 $x$、$y$、$z$ 相同）的不可约表示。具体步骤：

1. 由电子组态写出两个电子态的光谱项（即它们的不可约表示）：闭壳层属于全对称表示；开壳层把所有未配对电子所占分子轨道的不可约表示作**直积表示**，再约化为不可约表示的直和。简并的单占据轨道（如 $\pi_{\mathrm{g}}^2$）要区分对称直积与反对称直积，分别与反对称的（单重态）、对称的（三重态）自旋函数组合（[6.2.11 §11.4.2](/6.2.11#sec-11.4.2)）。
2. 求 $\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ 并约化。若其中一个是全对称表示，直接看另一个即可。
3. 查**特征标表**：若第 2 步的直和含有 $x$、$y$ 或 $z$ 所属的不可约表示，跃迁允许，偏振方向就是该分量；否则禁阻。

**例 17.1.1** $\ce{H2}$（$D_{\infty\mathrm{h}}$）。基组态 $\sigma_{\mathrm{g}}^2$，光谱项 $\mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$。几个低激发组态：$\sigma_{\mathrm{g}}^1\sigma_{\mathrm{u}}^1$ 给出 $\Sigma_{\mathrm{g}}^+ \otimes \Sigma_{\mathrm{u}}^+ = \Sigma_{\mathrm{u}}^+$，即 $\mathrm{B}\,{}^1\Sigma_{\mathrm{u}}^+$ 与 $\mathrm{b}\,{}^3\Sigma_{\mathrm{u}}^+$；$\sigma_{\mathrm{g}}^1\pi_{\mathrm{u}}^1$ 给出 $\mathrm{C}\,{}^1\Pi_{\mathrm{u}}$（及对应的三重态）；双激发组态 $\sigma_{\mathrm{u}}^2$ 是闭壳层，给出 $^1\Sigma_{\mathrm{g}}^+$。$\Delta S = 0$ 排除 $\mathrm{b}\,{}^3\Sigma_{\mathrm{u}}^+ \leftarrow \mathrm{X}$。其余跃迁与全对称的基态作直积：

| 跃迁 | $\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ | 结论 |
|---|---|---|
| $\mathrm{B}\,{}^1\Sigma_{\mathrm{u}}^+ \leftarrow \mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$ | $\Sigma_{\mathrm{u}}^+ \ni z$ | 允许，平行于键轴偏振 |
| $\mathrm{C}\,{}^1\Pi_{\mathrm{u}} \leftarrow \mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$ | $\Pi_{\mathrm{u}} \ni (x, y)$ | 允许，垂直于键轴偏振 |
| $^1\Sigma_{\mathrm{g}}^+(\sigma_{\mathrm{u}}^2) \leftarrow \mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$ | $\Sigma_{\mathrm{g}}^+$ | 禁阻 |

结果与 17.1.1 节的双原子选律一致（$\mathrm{B} \leftarrow \mathrm{X}$ 与 $\mathrm{C} \leftarrow \mathrm{X}$ 就是远紫外的 Lyman 带与 Werner 带）。但这一流程不限于双原子分子，可以直接用于任何多原子分子。

**例 17.1.2** 甲醛中羰基的 $\pi^* \leftarrow \mathrm{n}$ 跃迁。$\ce{H2CO}$ 属于 $C_{2\mathrm{v}}$，取 $z$ 为 $C_2$ 轴、分子在 $xz$ 平面内（与 [例 11.2.4](/6.2.11#ex-11.2.4) 的 $\ce{H2O}$ 相同）。HOMO 是 $b_1$，基本上是 O 原子在分子平面内的 $2\mathrm{p}_x$ 轨道，不参与成键，记作 n（非键轨道）；LUMO 是 $b_2$，基本上是羰基垂直于分子平面的 $\pi$ 反键轨道，记作 $\pi^*$。所以 HOMO → LUMO 的单电子跃迁近似是羰基的局域 $\pi^* \leftarrow \mathrm{n}$ 跃迁。基态 $\cdots b_1^2b_2^0$ 为 $^1A_1$；激发态 $\cdots b_1^1b_2^1$ 的空间对称性为 $B_1 \otimes B_2 = A_2$，给出 $^1A_2$ 与 $^3A_2$。对单重态，$A_2 \otimes A_1 = A_2$，而 $C_{2\mathrm{v}}$ 中 $x$、$y$、$z$ 分别属于 $B_1$、$B_2$、$A_1$，所以 $^1A_2 \leftarrow {}^1A_1$ 是对称性禁阻的。实验上这一吸收带确实很弱（醛酮在 $280$–$300\,\mathrm{nm}$ 附近，摩尔吸收系数只有 $10$–$30\,\mathrm{L\,mol^{-1}\,cm^{-1}}$），它的强度来自与振动的耦合（17.3 节）。

:::

## 17.2. Franck–Condon 原理

### 17.2.1. 电子光谱的振动结构

电子能级的间隔比振动能级大得多，电子跃迁时总伴随振动跃迁，所以电子光谱由一系列振动谱带构成。同时计入电子能量与振动能量（Morse 形式，[6.2.16](/6.2.16#sec-16.1.2)），振动–电子能级的波数为

$$
\frac{E(\varepsilon, v)}{hc} = T_{\mathrm{e}}(\varepsilon) + \Big(v + \frac12\Big)\tilde\nu_{\mathrm{e}} - \Big(v + \frac12\Big)^2\tilde\nu_{\mathrm{e}}x_{\mathrm{e}},
$$
$T_{\mathrm{e}}$ 是电子态势能曲线极小点的能量（以波数表示），$\tilde\nu_{\mathrm{e}}$ 与 $x_{\mathrm{e}}$ 是该电子态的振动常数。下能级 $(\varepsilon'', v'')$ 到上能级 $(\varepsilon', v')$ 的谱线波数为

$$
\tilde\nu = \tilde\nu_{00} + a'v' - b'v'^2 - \big(a''v'' - b''v''^2\big),
\tag{17.1}
$$
其中 $a = \tilde\nu_{\mathrm{e}} - \tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$、$b = \tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$，带撇的属于上能级、带双撇的属于下能级（两个电子态的振动常数不同）；$\tilde\nu_{00}$ 是两个电子态振动基态之间的 $0$–$0$ 跃迁，

$$
\tilde\nu_{00} = \tilde\nu_{\mathrm{elec}} + \Big(\frac12\tilde\nu_{\mathrm{e}}' - \frac14\tilde\nu_{\mathrm{e}}'x_{\mathrm{e}}'\Big) - \Big(\frac12\tilde\nu_{\mathrm{e}}'' - \frac14\tilde\nu_{\mathrm{e}}''x_{\mathrm{e}}''\Big),
$$
包含了电子能级差 $\tilde\nu_{\mathrm{elec}} = T_{\mathrm{e}}' - T_{\mathrm{e}}''$ 与两个零点能之差。伴随电子跃迁的振动跃迁不受 $\Delta v = \pm1$ 的限制（那是同一电子态内的选律），$v'$ 可以取各种值，强度由 Franck–Condon 原理决定。由固定的 $v''$ 到一系列 $v'$ 的谱带组成一个带系（progression）；分子通常处于电子基态的振动基态，所以 $v'' = 0$ 的带系最强。

**例 17.2.1** $\ce{CO}$ 的 $\mathrm{A}\,{}^1\Pi \leftarrow \mathrm{X}\,{}^1\Sigma^+$ 吸收谱带拟合为

$$
\tilde\nu/\mathrm{cm^{-1}} = 64\,746.5 + 1498.36\,v' - 17.2505\,v'^2 - \big(2156.05\,v'' - 13.278\,v''^2\big) .
$$
与式 (17.1) 比较，$\tilde\nu_{\mathrm{e}}' = a' + b' = 1515.61\,\mathrm{cm^{-1}}$，$\tilde\nu_{\mathrm{e}}'' = a'' + b'' = 2169.33\,\mathrm{cm^{-1}}$。由 $k_{\mathrm{f}} = 4\pi^2c^2\tilde\nu_{\mathrm{e}}^2\mu$（$\mu = 6.856\,\mathrm{u}$）得基态 $k_{\mathrm{f}}'' = 1901\,\mathrm{N\,m^{-1}}$、激发态 $k_{\mathrm{f}}' = 928\,\mathrm{N\,m^{-1}}$：$5\sigma \to 2\pi^*$ 激发使电子进入反键轨道，化学键的力常数降到一半以下。进一步由 Morse 势的公式 $\tilde D_{\mathrm{e}} = \tilde\nu_{\mathrm{e}}^2/4\tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$ 还可以估计两个态的势阱深度。

:::

### 17.2.2. 半经典表述

**定义 17.2.1（Franck–Condon 原理）** 原子核的质量远大于电子，电子跃迁比核的运动快得多，因此电子跃迁时原子核的位置与动量来不及改变：跃迁在势能曲线图上是一条竖直线（**垂直跃迁**），其强度由跃迁前后核的运动状态（振动波函数）的相似程度决定。这一规律称为 **Franck–Condon 原理**。

以双原子分子为例。激发态通常有更多的反键成分，势能曲线整体向右偏移，平衡核间距 $R_{\mathrm{e}}' > R_{\mathrm{e}}''$，力常数也不同。经典地看，分子在基态的振动基态时核间距约为 $R_{\mathrm{e}}''$；电子跃迁中核间距不变，所以跃迁终止于竖直线与激发态势能曲线的交点。交点处核的动能为零，对应激发态某个振动能级的转折点；跃迁完成后，分子就以这个振幅在激发态上振动。

用量子力学的语言说，原子核的运动状态不变就是核的波函数尽量不变。基态的振动基态波函数是以 $R_{\mathrm{e}}''$ 为中心的 Gauss 函数；激发态中，与它重叠最大的是在 $R_{\mathrm{e}}''$ 正上方有一个大峰的振动波函数，而振动波函数的最大值恰好在经典转折点附近，所以量子的结果与经典的竖直跃迁一致。

![Franck–Condon 原理：电子基态（蓝）的振动基态波函数集中在 $R_{\mathrm{e}}''$ 附近；激发态（红）的平衡核间距更大，竖直跃迁到达的是在 $R_{\mathrm{e}}''$ 正上方有转折点的振动能级，那里激发态振动波函数的峰与基态的 Gauss 函数重叠最大（数值求解 Schrödinger 方程得到的波函数）](./plots/franck-condon-principle.py)

### 17.2.3. 量子表述：Franck–Condon 因子

电子–振动跃迁的偶极矩算符包含电子与原子核的贡献：

$$
\boldsymbol{p} = -e\sum_i\boldsymbol{r}_i + e\sum_IZ_I\boldsymbol{R}_I = \boldsymbol{p}_{\mathrm{e}} + \boldsymbol{p}_{\mathrm{N}} .
$$
按 Born–Oppenheimer 近似，$\vert\varepsilon v\rangle = \psi_\varepsilon(\boldsymbol{r}; \boldsymbol{R})\,\chi_{\varepsilon v}(\boldsymbol{R})$，于是

$$
\begin{aligned}
\langle\varepsilon'v'\vert\boldsymbol{p}\vert\varepsilon''v''\rangle
&= \int\chi_{\varepsilon'v'}^*\Big[\int\psi_{\varepsilon'}^*\,\boldsymbol{p}_{\mathrm{e}}\,\psi_{\varepsilon''}\,\mathrm{d}\tau_{\mathrm{e}}\Big]\chi_{\varepsilon''v''}\,\mathrm{d}\tau_{\mathrm{N}}
+ \int\chi_{\varepsilon'v'}^*\,\boldsymbol{p}_{\mathrm{N}}\Big[\int\psi_{\varepsilon'}^*\psi_{\varepsilon''}\,\mathrm{d}\tau_{\mathrm{e}}\Big]\chi_{\varepsilon''v''}\,\mathrm{d}\tau_{\mathrm{N}} .
\end{aligned}
$$
对给定的核坐标，不同电子态正交，第二项方括号为零。第一项方括号是核坐标 $\boldsymbol{R}$ 处的电子跃迁偶极矩 $\boldsymbol{p}_{\varepsilon'\varepsilon''}(\boldsymbol{R})$。振动波函数只在平衡构型附近不为零，在这一范围内可以近似认为 $\boldsymbol{p}_{\varepsilon'\varepsilon''}$ 与核坐标无关（Condon 近似），把它移到积分外：

$$
\langle\varepsilon'v'\vert\boldsymbol{p}\vert\varepsilon''v''\rangle \approx \boldsymbol{p}_{\varepsilon'\varepsilon''}\,S(v', v''),\qquad S(v', v'') = \int\chi_{\varepsilon'v'}^*(\boldsymbol{R})\,\chi_{\varepsilon''v''}(\boldsymbol{R})\,\mathrm{d}\tau_{\mathrm{N}},
\tag{17.2}
$$
$S(v', v'')$ 是两个电子态上振动波函数的**重叠积分**。注意 $\chi_{\varepsilon'v'}$ 与 $\chi_{\varepsilon''v''}$ 是两个不同势能曲线的本征函数，彼此并不正交。

**定义 17.2.2（Franck–Condon 因子）** 振动重叠积分的模方 $\lvert S(v', v'')\rvert^2$ 称为 **Franck–Condon 因子**。由式 (17.2)，电子跃迁中各个振动谱带的相对强度正比于 Franck–Condon 因子。

式 (17.2) 把电子跃迁的强度分成两部分：$\boldsymbol{p}_{\varepsilon'\varepsilon''}$ 决定整个电子跃迁是否允许、总强度多大，Franck–Condon 因子决定这一强度怎样分配给各个振动谱带。固定 $v''$ 时，$\{\chi_{\varepsilon'v'}\}$ 是激发态振动波函数的完备集（包括连续态），由**完备性关系**

$$
\sum_{v'}\lvert S(v', v'')\rvert^2 = 1,
$$
所以 Franck–Condon 因子只是重新分配强度，不改变整个电子吸收带的总强度。

### 17.2.4. 位移谐振子模型

设两个电子态的力常数相同，平衡核间距相差 $\Delta R$。两个振动基态都是归一化的 Gauss 函数（$\kappa = (\mu k_{\mathrm{f}}/\hbar^2)^{1/4}$）：

$$
\chi_0'' = \frac{\kappa^{1/2}}{\pi^{1/4}}\mathrm{e}^{-\kappa^2x^2/2},\qquad \chi_0' = \frac{\kappa^{1/2}}{\pi^{1/4}}\mathrm{e}^{-\kappa^2(x - \Delta R)^2/2} .
$$
配方后积分，

$$
S(0', 0'') = \frac{\kappa}{\pi^{1/2}}\int_{-\infty}^{\infty}\mathrm{e}^{-\kappa^2x^2/2 - \kappa^2(x - \Delta R)^2/2}\,\mathrm{d}x = \mathrm{e}^{-\kappa^2\Delta R^2/4},\qquad \lvert S(0', 0'')\rvert^2 = \mathrm{e}^{-\kappa^2\Delta R^2/2} .
$$
$\Delta R = 0$ 时 $0$–$0$ 带的 Franck–Condon 因子取最大值 1，其余谱带全部为零；$\Delta R$ 增大时它按 Gauss 函数迅速衰减，强度转移到 $v' > 0$ 的谱带。同样可以算出（用 [6.2.2](/6.2.2#sec-2.4.2) 的升降算符）一般的结果

$$
\lvert S(v', 0'')\rvert^2 = \mathrm{e}^{-s}\frac{s^{v'}}{v'!},\qquad s = \frac{\kappa^2\Delta R^2}{2},
$$
即 $v'$ 服从参数为 $s$ 的 **Poisson 分布**；$s$ 称为 Huang–Rhys 因子，它等于激发后在激发态上的振动弛豫能以振动量子 $\hbar\omega$ 为单位的值。强度最大的谱带在 $v' \approx s$ 处。

Franck–Condon 原理解释了 $v'' = 0$ 带系的三种典型强度分布：

- (a) $0$–$0$ 带最强，随 $v'$ 增大迅速减弱：上下两个态的平衡核间距相近（$s \ll 1$），例如电子从非键轨道激发、键长几乎不变的跃迁；
- (b) 强度随 $v'$ 先增后减，在某个 $v'$ 处有极大值：上能级的平衡核间距比下能级大（$s$ 为几），如 $\ce{I2}$ 的可见吸收带；
- (c) $0$–$0$ 带极弱，强度随 $v'$ 增大一直增加，直到谱带汇聚为连续谱：$\Delta R$ 更大，竖直跃迁直接到达激发态的解离极限以上。连续谱的起点对应激发态的解离极限，可以用来求解离能（$\ce{O2}$ 的 Schumann–Runge 带在 $175\,\mathrm{nm}$ 以下汇聚为连续谱）。

![$v'' = 0$ 带系的 Franck–Condon 因子（谐振的基态与 Morse 形式的激发态，数值计算）：(a) 平衡核间距几乎相同，$0$–$0$ 带最强；(b) 激发态平衡核间距较大，强度在中间的 $v'$ 处最大；(c) 位移更大，强度向解离极限集中，并延伸到解离极限以上的连续区（阴影为单位能量的强度）](./plots/franck-condon-progressions.py)

### 17.2.5. 由谱带收敛求解离能

**例 17.2.2** $\ce{I2}$ 的 $\mathrm{B} \leftarrow \mathrm{X}$ 吸收带系在 $\tilde\nu_{\mathrm{D}} = 20\,043\,\mathrm{cm^{-1}}$ 处汇聚为连续谱。B 态解离为一个基态 I 原子（$^2\mathrm{P}_{3/2}$）和一个激发态 I$^*$ 原子（$^2\mathrm{P}_{1/2}$），二者的能量差是 I 原子的自旋–轨道分裂 $\tilde E_{\mathrm{a}} = 7603\,\mathrm{cm^{-1}}$（$90.95\,\mathrm{kJ\,mol^{-1}}$）。求基态 $\ce{I2}$ 的解离能 $D_0$。

基态解离 $\ce{I2 -> I + I}$，B 态解离 $\ce{I2^* -> I + I^*}$，两条势能曲线解离极限的能量差就是 $\tilde E_{\mathrm{a}}$。从基态的振动基态出发，到 B 态的解离极限所需的能量为 $D_0 + E_{\mathrm{a}} = hc\tilde\nu_{\mathrm{D}}$，所以

$$
D_0 = hc(\tilde\nu_{\mathrm{D}} - \tilde E_{\mathrm{a}}) = hc \times 12\,440\,\mathrm{cm^{-1}} = 1.542\,\mathrm{eV} = 148.8\,\mathrm{kJ\,mol^{-1}} .
$$
注意必须知道解离产物的电子态：若误以为 B 态解离为两个基态原子，会把解离能高估 $91\,\mathrm{kJ\,mol^{-1}}$。

:::

## 17.3. 振动允许的跃迁

### 17.3.1. 振动–电子耦合与强度借用

电子跃迁改变了振动跃迁的选律；反过来，与振动的耦合也能改变电子跃迁的选律，使对称性禁阻的跃迁获得强度。

**定义 17.3.1（振动–电子耦合）** 电子哈密顿量随核的位移而变化，把电子运动与核的振动耦合起来，使电子态随振动混合，称为**振动–电子耦合**（Herzberg–Teller 耦合）。电子与振动同时改变的跃迁称为振动–电子跃迁（vibronic transition）。

把电子哈密顿量按简正坐标展开，保留一阶项：

$$
\hat H = \hat H^{(0)} + \sum_i\Big(\frac{\partial\hat H}{\partial Q_i}\Big)_0Q_i + \cdots,\qquad \hat H^{(0)}\psi_\varepsilon = E_\varepsilon\psi_\varepsilon,
$$
$\hat H^{(0)}$ 是平衡构型下的哈密顿量，一阶项 $\hat H^{(1)} = \sum_i(\partial\hat H/\partial Q_i)_0Q_i$ 作为微扰。考虑一个对称性禁阻的跃迁 $\varepsilon' \leftarrow \varepsilon''$，$\langle\varepsilon'\vert\boldsymbol{p}\vert\varepsilon''\rangle = \boldsymbol{0}$。设只有上能级受到扰动，由一阶**微扰理论**（[定理 3.1.2](/6.2.3#thm-3.1.2)），

$$
\psi = \psi_{\varepsilon'} + \sum_{\varepsilon \ne \varepsilon'}c_\varepsilon\psi_\varepsilon,\qquad c_\varepsilon = \frac{\langle\varepsilon\vert\hat H^{(1)}\vert\varepsilon'\rangle}{E_{\varepsilon'} - E_\varepsilon},
$$
上能级混入了其他电子态。跃迁偶极矩变为

$$
\boldsymbol{p}_{\varepsilon'\varepsilon''} = \langle\varepsilon'\vert\boldsymbol{p}\vert\varepsilon''\rangle + \sum_{\varepsilon \ne \varepsilon'}c_\varepsilon^*\langle\varepsilon\vert\boldsymbol{p}\vert\varepsilon''\rangle = \sum_{\varepsilon \ne \varepsilon'}c_\varepsilon^*\langle\varepsilon\vert\boldsymbol{p}\vert\varepsilon''\rangle .
$$
只要有一个电子态 $\varepsilon$ 同时满足 $c_\varepsilon \ne 0$ 与 $\langle\varepsilon\vert\boldsymbol{p}\vert\varepsilon''\rangle \ne \boldsymbol{0}$，原本禁阻的跃迁就从允许的 $\varepsilon \leftarrow \varepsilon''$ 跃迁中"借"到了强度。混入系数与能量差成反比，所以借来的强度主要来自能量接近的强吸收带，借到的强度一般只有它的 $10^{-3}$–$10^{-1}$。

关键是判断矩阵元 $\langle\varepsilon\vert(\partial\hat H/\partial Q_i)_0\vert\varepsilon'\rangle$ 是否为零。$\hat H$ 是全对称的，所以 $(\partial\hat H/\partial Q_i)_0Q_i$ 也是全对称的，$(\partial\hat H/\partial Q_i)_0$ 必须与简正坐标 $Q_i$ 属于同一个不可约表示 $\Gamma_i$。于是矩阵元不为零的必要条件是

$$
\Gamma_\varepsilon \otimes \Gamma_i \otimes \Gamma_{\varepsilon'} \ni \text{全对称表示} .
$$

微扰项中含有 $Q_i$，它在混合电子态的同时也改变振动态：更完整的写法是

$$
\Psi = \Psi_{\varepsilon'v'} + \sum_{(\varepsilon, v) \ne (\varepsilon', v')}c_{\varepsilon v}\Psi_{\varepsilon v},\qquad c_{\varepsilon v} = \frac{\sum_i\langle\varepsilon\vert(\partial\hat H/\partial Q_i)_0\vert\varepsilon'\rangle\langle v\vert Q_i\vert v'\rangle}{E_{\varepsilon'v'} - E_{\varepsilon v}} .
$$
$\langle v\vert Q_i\vert v'\rangle$ 只在 $v = v' \pm 1$ 时不为零：振动允许的跃迁中，电子激发总伴随着诱导模式 $Q_i$ 的振动量子数改变 1。所以"借用强度"最根本的理解是：对称性选律应当针对振动–电子态整体，而不仅是电子态。实用的判据是：若禁阻的电子跃迁 $\Gamma_{\varepsilon'} \leftarrow \Gamma_{\varepsilon''}$ 中，振动–电子态的对称性 $\Gamma_{\varepsilon'} \otimes \Gamma_i$ 与 $\Gamma_{\varepsilon''}$ 的直积含有 $x$、$y$ 或 $z$ 的表示，跃迁就可以由模式 $Q_i$ 诱导而振动允许。上下两个电子态都可以混入其他态，判断时两边都要考虑。

### 17.3.2. 例子

**例 17.3.1** 羰基的 $\pi^* \leftarrow \mathrm{n}$ 跃迁（接例 17.1.2）。把羰基看作局域的 $C_{2\mathrm{v}}$，从 $A_1$ 基态允许到达的是 $B_1$（$x$）、$B_2$（$y$）、$A_1$（$z$），不包括 $^1A_2$ 激发态。若激发的同时激发一个 $b_1$ 振动，振动–电子态的对称性为 $A_2 \otimes B_1 = B_2$，跃迁允许（$y$ 偏振）；激发一个 $b_2$ 振动，$A_2 \otimes B_2 = B_1$，也允许（$x$ 偏振）。所以 $\pi^* \leftarrow \mathrm{n}$ 跃迁可以通过振动–电子耦合发生，但很弱。甲醛中主要的诱导模式是 $\ce{CH2}$ 的面外摇摆振动（在本章的坐标取向下属于 $b_2$）。

**例 17.3.2** 苯的 HOMO → LUMO 跃迁（$D_{6\mathrm{h}}$）。苯的 $\pi$ 分子轨道依次为 $a_{2\mathrm{u}}$、$e_{1\mathrm{g}}$（HOMO）、$e_{2\mathrm{u}}$（LUMO）、$b_{2\mathrm{g}}$（[6.2.12](/6.2.12)）。基态全是闭壳层，光谱项为 $^1A_{1\mathrm{g}}$；激发组态 $a_{2\mathrm{u}}^2e_{1\mathrm{g}}^3e_{2\mathrm{u}}^1$ 的空间对称性为

$$
E_{1\mathrm{g}} \otimes E_{2\mathrm{u}} = B_{1\mathrm{u}} + B_{2\mathrm{u}} + E_{1\mathrm{u}},
$$
给出 $^1B_{1\mathrm{u}}$、$^1B_{2\mathrm{u}}$、$^1E_{1\mathrm{u}}$ 及对应的三个三重态。$\Delta S = 0$ 排除三重态。在 $D_{6\mathrm{h}}$ 中 $z$ 属于 $A_{2\mathrm{u}}$，$(x, y)$ 属于 $E_{1\mathrm{u}}$。与全对称的基态作直积：$^1E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ 允许（$x, y$ 偏振），$^1B_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ 与 $^1B_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ 禁阻。

苯的 30 个简正模式为 $2A_{1\mathrm{g}} + A_{2\mathrm{g}} + 2B_{2\mathrm{g}} + E_{1\mathrm{g}} + 4E_{2\mathrm{g}} + A_{2\mathrm{u}} + 2B_{1\mathrm{u}} + 2B_{2\mathrm{u}} + 3E_{1\mathrm{u}} + 2E_{2\mathrm{u}}$（维数和 $2 + 1 + 2 + 2 + 8 + 1 + 2 + 2 + 6 + 4 = 30$）。要使禁阻的 $B_{1\mathrm{u}}$、$B_{2\mathrm{u}}$ 与某个振动的直积成为 $A_{2\mathrm{u}}$ 或 $E_{1\mathrm{u}}$：

$$
B_{1\mathrm{u}} \otimes B_{2\mathrm{g}} = A_{2\mathrm{u}},\qquad B_{1\mathrm{u}} \otimes E_{2\mathrm{g}} = E_{1\mathrm{u}},\qquad B_{2\mathrm{u}} \otimes E_{2\mathrm{g}} = E_{1\mathrm{u}} .
$$
所以两个禁阻跃迁都能通过 $e_{2\mathrm{g}}$（或 $b_{2\mathrm{g}}$）振动获得强度。苯在 $260\,\mathrm{nm}$ 附近的弱吸收带就是 $^1B_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$：谱带的振动结构表明，它由一个 $e_{2\mathrm{g}}$ 面内环变形振动（基态 $606\,\mathrm{cm^{-1}}$，激发态约 $520\,\mathrm{cm^{-1}}$）诱导，$0$–$0$ 带本身几乎不出现，最强的谱带是 $0$–$0$ 位置加上一个 $e_{2\mathrm{g}}$ 振动量子，其上再叠加全对称的环呼吸振动的带系。

**例 17.3.3** 八面体配合物的 d–d 跃迁。$\ce{[Cr(CN)6]^3-}$ 等 $O_{\mathrm{h}}$ 配合物有反演中心，d 轨道都是 g，d–d 跃迁是 $\mathrm{g} \leftrightarrow \mathrm{g}$，被 Laporte 规则禁阻；而偶极算符是 u（$T_{1\mathrm{u}}$）。u 对称性的振动（$t_{1\mathrm{u}}$、$t_{2\mathrm{u}}$）瞬时破坏反演中心，使 d 轨道混入少量 p 轨道成分，$\mathrm{p} \leftarrow \mathrm{d}$ 跃迁是允许的，于是 d–d 跃迁借到微弱的强度（摩尔吸收系数通常只有 $1$–$100\,\mathrm{L\,mol^{-1}\,cm^{-1}}$，[6.2.13](/6.2.13)）。四面体配合物没有反演中心，d 与 p 可以直接混合，d–d 吸收强得多。

:::

## 17.4. 单重态–三重态跃迁

振动–电子耦合改变的是空间对称性的选律；**自旋–轨道耦合**则可以打破自旋选律 $\Delta S = 0$。在自旋–轨道耦合显著的分子（如含重原子的分子）中，可以观察到自旋多重度不同的态之间的跃迁，称为互组合谱带（intercombination band）。与振动耦合类似，需要考察自旋–轨道耦合作为微扰对自旋多重度不同的态的混合。其哈密顿量为

$$
\hat H_{\mathrm{so}} = \sum_i\xi_i\,\hat{\boldsymbol{l}}_i\cdot\hat{\boldsymbol{s}}_i,
$$
求和遍及所有电子。以两电子体系为例，把它改写为

$$
\hat H_{\mathrm{so}} = \frac12(\xi_1\hat{\boldsymbol{l}}_1 + \xi_2\hat{\boldsymbol{l}}_2)\cdot(\hat{\boldsymbol{s}}_1 + \hat{\boldsymbol{s}}_2) + \frac12(\xi_1\hat{\boldsymbol{l}}_1 - \xi_2\hat{\boldsymbol{l}}_2)\cdot(\hat{\boldsymbol{s}}_1 - \hat{\boldsymbol{s}}_2) .
$$
第一项中的总自旋 $\hat{\boldsymbol{S}} = \hat{\boldsymbol{s}}_1 + \hat{\boldsymbol{s}}_2$ 的各分量都与 $\hat S^2$ 对易，不能混合总自旋不同的态；第二项中 $\hat{\boldsymbol{s}}_1 - \hat{\boldsymbol{s}}_2$ 与 $\hat S^2$ 不对易，能混合单重态与三重态。以 $z$ 分量为例，作用在单重态 $\vert 0, 0\rangle = \frac{1}{\sqrt2}(\alpha_1\beta_2 - \beta_1\alpha_2)$ 上：

$$
(\hat s_{1z} - \hat s_{2z})\vert 0, 0\rangle = \frac{\hbar}{\sqrt2}(\alpha_1\beta_2 + \beta_1\alpha_2) = \hbar\vert 1, 0\rangle,
$$
所以 $\langle 1, 0\vert\hat H_{\mathrm{so}}\vert 0, 0\rangle = \frac12\hbar(\xi_1\hat l_{1z} - \xi_2\hat l_{2z})$，它仍是作用于空间波函数的算符；$x$、$y$ 分量用 **Pauli 矩阵**可以得到类似的结果，联系 $\vert 0, 0\rangle$ 与 $\vert 1, \pm1\rangle$。于是，单重态与三重态能否被混合，归结为轨道角动量算符 $\hat l_x, \hat l_y, \hat l_z$ 在两个空间波函数之间的矩阵元是否为零。轨道角动量的分量与转动 $R_x$、$R_y$、$R_z$ 变换方式相同，于是又可以用群论判断：

$$
\Gamma_{\varepsilon} \otimes \Gamma(R_{x,y,z}) \otimes \Gamma_{\varepsilon'} \ni \text{全对称表示} .
$$
$\xi$ 随核电荷迅速增大（类氢原子中 $\propto Z^4$），所以含重原子的分子（或溶剂中含重原子，即外部重原子效应）的单重态–三重态跃迁强得多。

**例 17.4.1** $C_{2\mathrm{v}}$ 分子的 $^3B_2 \leftarrow {}^1A_1$ 跃迁。$\Delta S \ne 0$，不计旋轨耦合时禁阻。$C_{2\mathrm{v}}$ 中 $R_x$、$R_y$、$R_z$ 分别属于 $B_2$、$B_1$、$A_2$。旋轨耦合使

- 基态 $^1A_1$ 混入空间对称性为 $A_1 \otimes \{B_2, B_1, A_2\}$ 的三重态，即 $^3B_2$、$^3B_1$、$^3A_2$；
- 激发态 $^3B_2$ 混入空间对称性为 $B_2 \otimes \{B_2, B_1, A_2\}$ 的单重态，即 $^1A_1$、$^1A_2$、$^1B_1$。

再看这些混入的成分能否与另一个态发生自旋允许的跃迁（$\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ 含 $A_1$、$B_1$ 或 $B_2$）：$^3B_2 \leftarrow {}^3A_2$（$B_1$，$x$ 偏振）与 $^3B_2 \leftarrow {}^3B_2$（$A_1$，$z$ 偏振）允许，$^3B_2 \leftarrow {}^3B_1$（$A_2$）禁阻；$^1B_1 \leftarrow {}^1A_1$（$x$）与 $^1A_1 \leftarrow {}^1A_1$（$z$）允许，$^1A_2 \leftarrow {}^1A_1$ 禁阻。所以 $^3B_2 \leftarrow {}^1A_1$ 可以通过旋轨耦合借到强度，偏振沿 $x$ 或 $z$。

**例 17.4.2** 苯的 $^3E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$（接例 17.3.2）。$D_{6\mathrm{h}}$ 中 $(R_x, R_y)$ 属于 $E_{1\mathrm{g}}$，$R_z$ 属于 $A_{2\mathrm{g}}$。基态 $^1A_{1\mathrm{g}}$ 可混入 $^3E_{1\mathrm{g}}$、$^3A_{2\mathrm{g}}$；激发态 $^3E_{1\mathrm{u}}$ 可混入的单重态为 $E_{1\mathrm{u}} \otimes E_{1\mathrm{g}} = A_{1\mathrm{u}} + A_{2\mathrm{u}} + E_{2\mathrm{u}}$ 与 $E_{1\mathrm{u}} \otimes A_{2\mathrm{g}} = E_{1\mathrm{u}}$，即 $^1A_{1\mathrm{u}}$、$^1A_{2\mathrm{u}}$、$^1E_{2\mathrm{u}}$、$^1E_{1\mathrm{u}}$。偶极矩属于 $A_{2\mathrm{u}}$（$z$）与 $E_{1\mathrm{u}}$（$x, y$）。单重态一侧：$^1A_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$（$z$）与 $^1E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$（$x, y$）允许；三重态一侧：$E_{1\mathrm{u}} \otimes E_{1\mathrm{g}}$ 含 $A_{2\mathrm{u}}$（$z$），$E_{1\mathrm{u}} \otimes A_{2\mathrm{g}} = E_{1\mathrm{u}}$（$x, y$），也允许。所以 $^3E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ 可以通过旋轨耦合发生。苯不含重原子，$\xi$ 小，这类互组合跃迁极弱。

:::

## 17.5. 生色团

与红外光谱中的特征峰类似，大分子的电子光谱通常按其中的**生色团**分析：吸收主要由分子中某个局部基团的电子跃迁决定，如羰基、$\ce{C=C}$ 双键、芳环，典型的跃迁类型是 $\pi^* \leftarrow \mathrm{n}$ 与 $\pi^* \leftarrow \pi$（[6.4.9 §9.2](/6.4.9#sec-9.2)）。

- 羰基的 $\pi^* \leftarrow \mathrm{n}$ 跃迁（约 $290\,\mathrm{nm}$）是振动允许的弱吸收（17.3 节）。电子从 O 原子的 n 轨道转移到 C 与 O 共有的 $\pi^*$ 轨道，激发态的偶极矩比基态小。在极性溶剂或能形成氢键的溶剂中，基态分子被定向排列的溶剂分子（以及与 n 电子的**氢键**）稳定；按 Franck–Condon 原理，电子跃迁时溶剂分子来不及重新排列，对激发态的稳定作用弱得多，所以跃迁能增大，吸收向高频移动（**蓝移**）。这常用来区分 $\pi^* \leftarrow \mathrm{n}$ 与 $\pi^* \leftarrow \pi$ 跃迁（后者在极性溶剂中一般**红移**）。
- $\ce{C=C}$ 的 $\pi^* \leftarrow \pi$ 跃迁是对称性允许的强吸收，乙烯约在 $165\,\mathrm{nm}$，烷基取代的烯烃移到 $175$–$190\,\mathrm{nm}$。跃迁把一个成键电子移到反键轨道，$\pi$ 键级降为零，激发态 $\pi^1\pi^{*1}$ 中 C–C 不再阻碍扭转；为减小反键作用，激发态的两个 $\ce{CH2}$ 平面转到互相垂直。这正是烯烃光致顺反异构化的基础（[6.5.31 §31.3.1](/6.5.31#sec-31.3.1)）。
- 苯环有三个紫外吸收带，都来自例 17.3.2 的 HOMO → LUMO 激发：

  | 位置 | 跃迁 | 性质 | 摩尔吸收系数 / $\mathrm{L\,mol^{-1}\,cm^{-1}}$ |
  |---|---|---|---|
  | $184\,\mathrm{nm}$ | $^1E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ | 对称性允许 | 约 $6\times10^4$ |
  | $204\,\mathrm{nm}$ | $^1B_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ | 禁阻，振动允许 | 约 $8\times10^3$ |
  | $254\,\mathrm{nm}$ | $^1B_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ | 禁阻，振动允许，有精细的振动结构 | 约 $200$ |

  同一组态还给出三重态，但苯不含重原子，互组合跃迁极弱。取代基降低分子的对称性，使禁阻带的强度增加、位置红移，这是**助色团**作用的一个来源。

## 17.6. 激发态的衰变

分子被激发到电子激发态后，多余的能量可以通过几种途径耗散：非辐射衰变（热耗散）与辐射衰变（荧光、磷光）。这些过程汇总在 **Jablonski 图**中（[6.3.17 §17.2.4](/6.3.17#sec-17.2.4)）。

### 17.6.1. 非辐射衰变

最常见的非辐射衰变是热衰变：激发态的能量经一系列非辐射跃迁，变为周围分子的热运动。能量从电子激发态的分子转移给近邻的溶剂分子，使后者发生振动跃迁，转移的效率取决于能量是否匹配。水的振动波数高（$1595$、$3657$、$3756\,\mathrm{cm^{-1}}$），其泛频与组合可以较好地匹配电子激发能，所以水中的激发态容易热衰变，寿命通常较短；二氯氧化硒（$\ce{SeOCl2}$）的最高振动波数只有 $995\,\mathrm{cm^{-1}}$，接受电子激发能的能力很差，其中的激发态寿命长得多。所以溶剂可以显著改变激发态的寿命。分子内的**振动弛豫**、电子态之间的**内转换**也属于非辐射过程。

### 17.6.2. 荧光

辐射衰变中能量以光子的形式释放，有**荧光**与**磷光**两种，都是自发发射。最明显的区别是：撤去激发光后荧光几乎立即消失（寿命一般为 $\mathrm{ns}$ 量级），磷光却能持续较长时间（$\mu\mathrm{s}$ 到 $\mathrm{s}$）。这源于两者机理的不同：荧光发生在自旋多重度相同的态之间，磷光的过程中自旋多重度改变。

荧光的机理是：

1. $^1\mathrm{A} \leftarrow {}^1\mathrm{X}$ 吸收，遵循 Franck–Condon 原理，到达 $^1\mathrm{A}$ 的一系列振动激发态；
2. 激发态分子与周围分子碰撞，振动弛豫到 $^1\mathrm{A}$ 的振动基态；电子激发能本身与溶剂的振动能量不匹配，不易以非辐射方式放出；
3. 在 $^1\mathrm{A}$ 的振动基态停留足够长的时间后，自发发射光子回到 $^1\mathrm{X}$ 的各个振动能级。这一步同样遵循 Franck–Condon 原理，所以荧光光谱反映的是电子基态的振动结构（各谱带的间隔是基态的振动波数）。

由此可知：振动弛豫把一部分激发能交给了环境，荧光比吸收的波长更长（向低波数移动，即 **Stokes 位移**）；荧光的发射几乎总是从最低激发单重态的振动基态开始（**Kasha 规则**），与激发波长无关；荧光光谱提供了基态势能曲线的信息；荧光强度随溶剂的变化可以用来研究分子间的能量转移。若两个态的势能曲线形状相近，吸收带与荧光带大致以 $0$–$0$ 带为中心镜像对称。

### 17.6.3. 磷光与热活化延迟荧光

磷光的机理是：

1. 同样先是 $^1\mathrm{A} \leftarrow {}^1\mathrm{X}$ 吸收；
2. $^1\mathrm{A}$ 振动弛豫的过程中，若附近有能量相近的三重态 $^3\mathrm{A}$，自旋–轨道耦合可以驱动**系间窜越**（ISC），这是改变自旋多重度的非辐射跃迁。旋轨耦合足够强（如分子含重原子）时，系间窜越可以很快。它也遵循 Franck–Condon 原理，到达 $^3\mathrm{A}$ 的振动激发态；
3. 分子在 $^3\mathrm{A}$ 上振动弛豫到振动基态。此时它既没有足够的能量回到 $^1\mathrm{A}$，回到 $^1\mathrm{X}$ 的跃迁又是自旋禁阻的。但系间窜越能够发生，说明旋轨耦合足以使 $^3\mathrm{A} \to {}^1\mathrm{X}$ 部分允许（17.4 节），体系于是缓慢地发射光子，这就是磷光。

如果 $^3\mathrm{A}$ 与 $^1\mathrm{A}$ 的能量差 $\Delta E_{\mathrm{ST}}$ 很小（与 $k_{\mathrm{B}}T$ 可比），$^3\mathrm{A}$ 的分子可以吸收热能，通过反向系间窜越（reverse ISC，RISC）回到 $^1\mathrm{A}$，再发射荧光。由于中间在三重态上停留了较长时间，这种荧光比普通荧光延迟出现，称为热活化延迟荧光（TADF）。在**有机发光二极管**中，电激发产生的激子 $75\%$ 是三重态；TADF 材料把它们转化为单重态再发光，不必使用含贵金属的磷光材料就能接近 $100\%$ 的内**量子产率**。设计 TADF 分子的关键是使 HOMO 与 LUMO 在空间上分离（给体–受体结构），以减小交换积分，从而减小 $\Delta E_{\mathrm{ST}}$。

![激发态衰变途径的 Jablonski 图：吸收到达 $\mathrm{S}_1$ 的振动激发态，振动弛豫到 $\mathrm{S}_1$ 的振动基态后，可以发射荧光、内转换回 $\mathrm{S}_0$，或系间窜越（ISC）到 $\mathrm{T}_1$；$\mathrm{T}_1$ 发射磷光或经 ISC 无辐射回到 $\mathrm{S}_0$；$\Delta E_{\mathrm{ST}}$ 小时，$\mathrm{T}_1$ 可经热活化的反向系间窜越（RISC）回到 $\mathrm{S}_1$，产生延迟荧光](./plots/jablonski.py)

## 小结

- 电子跃迁选律的核心：用群论判断 $\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ 是否为零。由组态得到光谱项 $\Gamma_{\mathrm{f}}$、$\Gamma_{\mathrm{i}}$，查表得 $\Gamma(x, y, z)$，看 $\Gamma_{\mathrm{f}} \otimes \Gamma(x, y, z) \otimes \Gamma_{\mathrm{i}}$ 是否含全对称表示；不计旋轨耦合时还要求 $\Delta S = 0$。
- Franck–Condon 原理（定义 17.2.1）：竖直跃迁；振动谱带的强度正比于 Franck–Condon 因子 $\lvert S(v', v'')\rvert^2$（定义 17.2.2），$\sum_{v'}\lvert S\rvert^2 = 1$；位移谐振子 $\lvert S(v', 0)\rvert^2 = \mathrm{e}^{-s}s^{v'}/v'!$。$\Delta R$ 由小到大，$v'' = 0$ 带系依次为 $0$–$0$ 最强、中间极大、汇聚为连续谱；谱带收敛给出解离能（注意解离产物的电子态）。
- 两种"借用强度"的机制：

  | | 振动允许的跃迁 | 单重态–三重态跃迁 |
  |---|---|---|
  | 被打破的选律 | 空间对称性 | $\Delta S = 0$ |
  | 微扰 | 振动–电子耦合 $(\partial\hat H/\partial Q_i)_0Q_i$（定义 17.3.1） | 自旋–轨道耦合 $\xi\,\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}$ |
  | 混合条件 | $(\partial\hat H/\partial Q_i)_0$ 与 $Q_i$ 同表示 | $\hat l_{x,y,z}$ 与 $R_{x,y,z}$ 同表示 |
  | 例 | 羰基 $\pi^* \leftarrow \mathrm{n}$；苯 $260\,\mathrm{nm}$ 带（$e_{2\mathrm{g}}$ 诱导）；八面体 d–d | 含重原子分子的磷光；$C_{2\mathrm{v}}$ 的 $^3B_2 \leftarrow {}^1A_1$ |

- 生色团：羰基 $\pi^* \leftarrow \mathrm{n}$（约 $290\,\mathrm{nm}$，弱，极性溶剂中蓝移）、$\ce{C=C}$ $\pi^* \leftarrow \pi$（强，激发态扭转）、苯的三个带（$^1E_{1\mathrm{u}}$、$^1B_{1\mathrm{u}}$、$^1B_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$）。
- 激发态的衰变：热衰变（能量匹配的溶剂振动加快它）；荧光（吸收 → 振动弛豫 → 发射，反映基态振动结构，Stokes 位移）；磷光（吸收 → ISC → 三重态振动弛豫 → 缓慢发射）；TADF（三重态经热活化的 RISC 回到单重态再发荧光）。

## 思考题

1. 用群论判断 $\ce{O2}$ 的 $\mathrm{B}\,{}^3\Sigma_{\mathrm{u}}^- \leftarrow \mathrm{X}\,{}^3\Sigma_{\mathrm{g}}^-$ 跃迁是否允许、沿什么方向偏振。（$D_{\infty\mathrm{h}}$ 中 $\Sigma_{\mathrm{g}}^- \otimes \Sigma_{\mathrm{u}}^- = \Sigma_{\mathrm{u}}^+$。）

   **答** $\Delta S = 0$。$\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}} = \Sigma_{\mathrm{u}}^- \otimes \Sigma_{\mathrm{g}}^- = \Sigma_{\mathrm{u}}^+$，正是 $z$ 所属的表示，所以跃迁允许，平行于键轴偏振。这就是 $175$–$200\,\mathrm{nm}$ 的 Schumann–Runge 带（与 [例 8.9.1](/6.2.8#ex-8.9.1) 的结论一致）。

2. 两个电子态的振动频率相同，基态 $v'' = 0$ 带系中 $0$–$0$ 带与 $1$–$0$ 带的强度相等。按位移谐振子模型，哪个谱带最强？$0$–$0$ 带占整个带系强度的多少？

   **答** $\lvert S(v', 0)\rvert^2 = \mathrm{e}^{-s}s^{v'}/v'!$，$0$–$0$ 与 $1$–$0$ 相等要求 $s = 1$。此时 $v' = 0$ 与 $v' = 1$ 两个谱带同为最强，各占 $\mathrm{e}^{-1} = 36.8\%$；$v' = 2$ 占 $18.4\%$，$v' = 3$ 占 $6.1\%$，依次减小。

3. 吡嗪（$D_{2\mathrm{h}}$）中 $\mathrm{n}\pi^*$ 单重态的空间对称性为 $B_{3\mathrm{u}}$（基态 $A_{\mathrm{g}}$）。在 $D_{2\mathrm{h}}$ 中 $x$、$y$、$z$ 分别属于 $B_{3\mathrm{u}}$、$B_{2\mathrm{u}}$、$B_{1\mathrm{u}}$。这一跃迁是否对称性允许？与甲醛的 $\pi^* \leftarrow \mathrm{n}$ 相比说明什么？

   **答** $B_{3\mathrm{u}} \otimes A_{\mathrm{g}} = B_{3\mathrm{u}}$，与 $x$ 同表示，所以吡嗪的 $^1B_{3\mathrm{u}} \leftarrow {}^1A_{\mathrm{g}}$ 是对称性允许的（$x$ 偏振，垂直于分子平面）。可见"$\pi^* \leftarrow \mathrm{n}$ 禁阻"不是普遍规律，而是取决于 n 与 $\pi^*$ 轨道在具体点群中的对称性；但由于 n 与 $\pi^*$ 轨道空间重叠小，即使对称性允许，$\pi^* \leftarrow \mathrm{n}$ 的强度也远小于 $\pi^* \leftarrow \pi$（吡嗪约 $320\,\mathrm{nm}$ 的 $\mathrm{n}\pi^*$ 带，摩尔吸收系数约 $10^3\,\mathrm{L\,mol^{-1}\,cm^{-1}}$）。

4. 为什么荧光光谱的振动结构反映电子基态，而吸收光谱的振动结构反映电子激发态？为什么含碘或溴的芳香化合物荧光弱而磷光强？

   **答** 吸收从基态的 $v'' = 0$ 出发，到达激发态不同的 $v'$，谱带间隔是激发态的振动能级间隔；荧光从激发态的 $v' = 0$ 出发（先振动弛豫），到达基态不同的 $v''$，谱带间隔是基态的振动能级间隔。碘、溴等重原子使自旋–轨道耦合常数大增（$\xi \propto Z^4$），$\mathrm{S}_1 \to \mathrm{T}_1$ 的系间窜越速率远大于荧光速率，单重态的布居大部分转入三重态（荧光量子产率下降）；同时 $\mathrm{T}_1 \to \mathrm{S}_0$ 的辐射跃迁也因旋轨耦合而变得较为允许，磷光增强（重原子效应）。
