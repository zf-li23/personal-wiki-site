---
title: 晶体场与配位场理论
description: 用群论推导 d 轨道在八面体、四面体与平面正方形场中的分裂；分裂能的影响因素与光谱化学序列；电子成对能、晶体场稳定化能与高低自旋；八面体配合物的 σ 与 π 配位场分子轨道；Tanabe–Sugano 图；Jahn–Teller 效应。
---

过渡金属配合物的颜色、磁性、结构畸变与热力学稳定性，大多由中心金属未充满的 d 壳层决定。[6.1.5](/6.1.5#sec-5.5) 用晶体场理论给出了定性的图像：配体使原本五重简并的 d 轨道分裂，分裂能与电子成对能的竞争决定高自旋或低自旋。本章在此基础上补上两层理论。第一层是对称性：d 轨道怎样分裂，完全由配合物的点群决定，可以用 [6.2.10](/6.2.10)–[6.2.11](/6.2.11) 的特征标与约化公式直接推出。第二层是分子轨道：配位场理论把配体轨道与金属轨道一起组成分子轨道，相当于三维的 [Hückel 方法](/6.2.12#sec-12.4)，它说明了分裂能的来源，并解释了光谱化学序列的顺序。最后两节讨论电子相关很强的中间区域（Tanabe–Sugano 图）与简并电子态的几何不稳定性（Jahn–Teller 效应）。

## 13.1. 晶体场理论

### 13.1.1. 基本思想

**晶体场理论**由 Bethe 与 Van Vleck 在 20 世纪 30 年代提出，后来广泛用于过渡金属配合物。它有三个要点：

- 中心金属与配体之间的相互作用看作类似离子晶体中正负离子之间的静电作用，配体当作点电荷或点偶极，它们产生的电场称为晶体场；
- 中心原子价层的 d 轨道在非球形对称的晶体场中发生能级分裂；
- d 壳层未充满时，d 轨道的分裂与 d 电子的重新排布给配合物带来额外的稳定化能，决定了配合物的稳定性与性质。

d 轨道怎样分裂，不需要具体计算静电势就能由对称性确定：配合物的势场在其点群下不变，由 [6.2.11](/6.2.11) 定理 11.1.1，五个 d 轨道构成点群的一个五维表示，它约化为几个不可约表示，每个不可约表示对应一组简并的能级。只有各组之间能量的高低与间隔需要物理模型。

### 13.1.2. 八面体场

$O_{\mathrm{h}}$ 的特征标表中，二次函数 $(z^2, x^2 - y^2)$ 属于 $E_{\mathrm{g}}$，$(xy, yz, zx)$ 属于 $T_{2\mathrm{g}}$，所以 d 轨道分裂为两组：

$$
\Gamma_{\mathrm{d}} = E_{\mathrm{g}} + T_{2\mathrm{g}}, \qquad e_{\mathrm{g}}:\ (\mathrm{d}_{z^2}, \mathrm{d}_{x^2-y^2}), \qquad t_{2\mathrm{g}}:\ (\mathrm{d}_{xy}, \mathrm{d}_{yz}, \mathrm{d}_{zx}).
$$
不查表也能得到这个结果。角动量为 $l$ 的轨道在绕任意轴转角 $\varphi$ 的旋转下，特征标为

$$
\chi_l(\varphi) = \sum_{m=-l}^{l}\mathrm{e}^{\mathrm{i}m\varphi} = \frac{\sin\big((l + \frac12)\varphi\big)}{\sin(\varphi/2)} ,
$$
$l = 2$ 时 $\chi(E) = 5$，$\chi(C_3) = -1$，$\chi(C_2) = 1$，$\chi(C_4) = -1$。在纯旋转子群 $O$ 中约化，得 $E + T_2$；d 轨道对反演对称（$\chi(i) = 5$），在 $O_{\mathrm{h}}$ 中带下标 g。同样的方法表明，八面体场中 s 轨道属于 $A_{1\mathrm{g}}$、p 轨道属于 $T_{1\mathrm{u}}$，都不分裂；f 轨道分裂为 $A_{2\mathrm{u}} + T_{1\mathrm{u}} + T_{2\mathrm{u}}$。

哪一组能量更高要看轨道与配体的相对位置。六个配体位于 $\pm x$、$\pm y$、$\pm z$ 轴上：$e_{\mathrm{g}}$ 的两个轨道的瓣正对配体，电子受到的排斥大，能量升高；$t_{2\mathrm{g}}$ 的三个轨道的瓣指向配体之间，排斥较小，能量较低。两组的能量差就是八面体场的**晶体场分裂能** $\Delta_{\mathrm{o}}$（下标 o 指八面体）。

分裂来自配合物内部的相互作用，以球形场中 d 能级的能量为零点，分裂前后的总能量（按简并度加权的平均能量）不变，这称为重心规则：

$$
E(e_{\mathrm{g}}) - E(t_{2\mathrm{g}}) = \Delta_{\mathrm{o}}, \qquad 2E(e_{\mathrm{g}}) + 3E(t_{2\mathrm{g}}) = 0 ,
$$
解得 $E(e_{\mathrm{g}}) = +0.6\Delta_{\mathrm{o}}$，$E(t_{2\mathrm{g}}) = -0.4\Delta_{\mathrm{o}}$。

### 13.1.3. 四面体场

$T_{\mathrm{d}}$ 中 $(z^2, x^2 - y^2)$ 属于 $E$，$(xy, yz, zx)$ 属于 $T_2$，d 轨道同样分裂为两组。与八面体相反，四个配体位于立方体互不相邻的四个顶点：$e$ 轨道的瓣指向立方体的面心，离配体较远；$t_2$ 轨道的瓣指向立方体的棱心，离配体较近，所以 $t_2$ 较高。没有任何 d 轨道正对配体，配体数也只有 4 个，因此四面体场的分裂能 $\Delta_{\mathrm{t}}$ 比 $\Delta_{\mathrm{o}}$ 小得多。在点电荷模型中，配体相同、金属–配体距离相同时

$$
\Delta_{\mathrm{t}} = \tfrac49\Delta_{\mathrm{o}} \approx 0.44\Delta_{\mathrm{o}}, \qquad E(t_2) = +0.4\Delta_{\mathrm{t}}, \quad E(e) = -0.6\Delta_{\mathrm{t}} .
$$
四面体没有对称中心，不可约表示不带 g、u 下标。

### 13.1.4. 平面正方形场及其他构型

$D_{4\mathrm{h}}$ 中五个 d 轨道分属四个不可约表示：$a_{1\mathrm{g}}$（$\mathrm{d}_{z^2}$）、$b_{1\mathrm{g}}$（$\mathrm{d}_{x^2-y^2}$）、$b_{2\mathrm{g}}$（$\mathrm{d}_{xy}$）与二重简并的 $e_{\mathrm{g}}$（$\mathrm{d}_{xz}, \mathrm{d}_{yz}$）。这也可以从八面体出发理解：把 $z$ 轴上的两个配体逐渐拉远，对称性由 $O_{\mathrm{h}}$ 降到 $D_{4\mathrm{h}}$，$O_{\mathrm{h}}$ 的不可约表示按对应关系分解，

$$
e_{\mathrm{g}} \to a_{1\mathrm{g}} + b_{1\mathrm{g}}, \qquad t_{2\mathrm{g}} \to b_{2\mathrm{g}} + e_{\mathrm{g}} ,
$$
配体完全移走时就是平面正方形。能量次序：$\mathrm{d}_{x^2-y^2}$ 正对四个配体，最高；$\mathrm{d}_{xy}$ 在配体平面内但错开配体，次之；$\mathrm{d}_{z^2}$ 主体垂直于配体平面，只有环带在平面内，再次之；$\mathrm{d}_{xz}, \mathrm{d}_{yz}$ 都伸出平面，最低。点电荷模型给出（单位 $\Delta_{\mathrm{o}}$，配体与键长与八面体相同）

| 轨道 | $\mathrm{d}_{x^2-y^2}$ | $\mathrm{d}_{xy}$ | $\mathrm{d}_{z^2}$ | $\mathrm{d}_{xz}, \mathrm{d}_{yz}$ |
|---|---|---|---|---|
| $E/\Delta_{\mathrm{o}}$ | $1.228$ | $0.228$ | $-0.428$ | $-0.514$ |

最高与最低之差 $\Delta_{\mathrm{sp}} \approx 1.74\Delta_{\mathrm{o}}$（下标 sp 指平面正方形，square planar），所以 $\Delta_{\mathrm{t}} < \Delta_{\mathrm{o}} < \Delta_{\mathrm{sp}}$。$\mathrm{d}^8$ 离子（$\ce{Ni^2+}$、$\ce{Pd^2+}$、$\ce{Pt^2+}$、$\ce{Au^3+}$）与强场配体形成平面正方形配合物，正是因为 8 个电子可以全部填入下面四个轨道而空出很高的 $\mathrm{d}_{x^2-y^2}$。

![d 轨道在八面体（$O_{\mathrm{h}}$）、四面体（$T_{\mathrm{d}}$）与平面正方形（$D_{4\mathrm{h}}$）晶体场中的分裂（点电荷模型，能量以 $\Delta_{\mathrm{o}}$ 为单位，零点为球形场中的 d 能级；配体与金属–配体距离相同）](./plots/d-splitting.py)

其他构型（三角双锥、四方锥、三棱柱等）的分裂方式同样可以先由点群确定分组，再由轨道与配体的相对位置定性排序。

## 13.2. 分裂能与光谱化学序列

分裂能由中心离子与配体共同决定，通常由配合物的 d–d 吸收光谱测得（[6.1.5](/6.1.5#sec-5.5.7)），以波数为单位。

中心离子的影响有两条规律：

- 同一元素、相同配体，氧化态越高，$\Delta$ 越大。例如 $[\ce{Fe(H2O)6}]^{3+}$ 的 $\Delta_{\mathrm{o}} \approx 14\,000\,\mathrm{cm^{-1}}$，$[\ce{Fe(H2O)6}]^{2+}$ 约 $10\,400\,\mathrm{cm^{-1}}$。电荷越高，配体被拉得越近，对 d 轨道的作用越强。
- 同族、相同配体与氧化态，$\Delta$ 按 $3\mathrm{d} < 4\mathrm{d} < 5\mathrm{d}$ 增大，每下一个周期约增大 30%–50%。例如 $[\ce{Co(NH3)6}]^{3+}$、$[\ce{Rh(NH3)6}]^{3+}$、$[\ce{Ir(NH3)6}]^{3+}$ 的 $\Delta_{\mathrm{o}}$ 约为 $22\,900$、$34\,100$、$40\,000\,\mathrm{cm^{-1}}$。4d、5d 轨道更伸展，与配体的相互作用更强。因此 4d、5d 金属的配合物几乎都是低自旋的。

配体的影响由**光谱化学序列**概括。对同一中心离子，$\Delta$ 随配体增大的顺序大致为

$$
\ce{I-} < \ce{Br-} < \ce{S^2-} < \ce{SCN-} < \ce{Cl-} < \ce{NO3-} < \ce{N3-} < \ce{F-} < \ce{OH-} < \ce{C2O4^2-} < \ce{H2O} < \ce{NCS-} < \ce{CH3CN} < \mathrm{py} < \ce{NH3} < \mathrm{en} < \mathrm{bipy} < \mathrm{phen} < \ce{NO2-} < \ce{PPh3} < \ce{CN-} < \ce{CO}
$$
（$\ce{SCN-}$ 以 S 配位，$\ce{NCS-}$ 以 N 配位；$\ce{NO2-}$ 以 N 配位；py 为吡啶，en 为乙二胺，bipy 为 2,2′-联吡啶，phen 为 1,10-菲咯啉。）这个顺序几乎与中心离子无关。若只看配位原子，大致有 $\mathrm{I} < \mathrm{Br} < \mathrm{Cl} < \mathrm{S} < \mathrm{F} < \mathrm{O} < \mathrm{N} < \mathrm{C}$。纯静电的晶体场模型无法解释这一顺序：带负电的卤素离子分裂能反而最小，中性的 CO 最大。13.4.2 节将用配体的 π 轨道说明原因。

## 13.3. 高自旋与低自旋

按光谱化学序列可以粗略判断电子组态：CO、$\ce{CN-}$ 等强场配体使 $\Delta$ 很大，d 电子尽量成对填入低能的 $t_{2\mathrm{g}}$，形成**低自旋配合物**；卤素离子等弱场配体使 $\Delta$ 较小，电子按 Hund 规则分占各轨道，形成**高自旋配合物**。定量的判断还要考虑**电子成对能** $P$：两个电子挤进同一轨道，Coulomb 排斥增大，而且与自旋平行地分占两个轨道相比，损失了交换积分带来的稳定化（[6.2.5](/6.2.5) 5.6.2 节），所以成对使能量升高 $P > 0$。

组态的能量用**晶体场稳定化能**比较。这里采用计入成对能的写法：

$$
\mathrm{CFSE} = E_{\mathrm{LF}} - E_{\mathrm{IF}} ,
$$
$E_{\mathrm{LF}}$ 与 $E_{\mathrm{IF}}$ 分别是同一电子组态在配位场与球形场（各 d 轨道简并、电子按 Hund 规则排布）中的能量，由轨道能 $-0.4\Delta_{\mathrm{o}}$、$+0.6\Delta_{\mathrm{o}}$ 与成对数乘 $P$ 组成。

**例 13.3.1** 八面体 $\mathrm{d}^7$ 配合物。高自旋 $t_{2\mathrm{g}}^5e_{\mathrm{g}}^2$ 有 2 对成对电子，与球形场中相同：

$$
E_{\mathrm{LF}} = 5(-0.4\Delta_{\mathrm{o}}) + 2(0.6\Delta_{\mathrm{o}}) + 2P = -0.8\Delta_{\mathrm{o}} + 2P, \qquad \mathrm{CFSE}_{\mathrm{hs}} = -0.8\Delta_{\mathrm{o}} .
$$
低自旋 $t_{2\mathrm{g}}^6e_{\mathrm{g}}^1$ 有 3 对：

$$
E_{\mathrm{LF}} = 6(-0.4\Delta_{\mathrm{o}}) + 0.6\Delta_{\mathrm{o}} + 3P = -1.8\Delta_{\mathrm{o}} + 3P, \qquad \mathrm{CFSE}_{\mathrm{ls}} = -1.8\Delta_{\mathrm{o}} + P .
$$
$\mathrm{CFSE}_{\mathrm{hs}} - \mathrm{CFSE}_{\mathrm{ls}} = \Delta_{\mathrm{o}} - P$：$\Delta_{\mathrm{o}} > P$（强场）时低自旋，$\Delta_{\mathrm{o}} < P$（弱场）时高自旋。$\mathrm{d}^4$–$\mathrm{d}^7$ 都有同样的判据。

:::

**例 13.3.2** $\ce{Fe^2+}$（$\mathrm{d}^6$），取 [6.1.5](/6.1.5#sec-5.5.5) 中自由离子的数据 $P \approx 17\,600\,\mathrm{cm^{-1}}$。高自旋 $t_{2\mathrm{g}}^4e_{\mathrm{g}}^2$ 只有 1 对，与球形场相同，$\mathrm{CFSE}_{\mathrm{hs}} = 4(-0.4\Delta) + 2(0.6\Delta) = -0.4\Delta$；低自旋 $t_{2\mathrm{g}}^6$ 有 3 对，$\mathrm{CFSE}_{\mathrm{ls}} = -2.4\Delta + 2P$。

- $[\ce{Fe(H2O)6}]^{2+}$，$\Delta_{\mathrm{o}} \approx 10\,400\,\mathrm{cm^{-1}}$：$\mathrm{CFSE}_{\mathrm{hs}} = -4\,160\,\mathrm{cm^{-1}}$，$\mathrm{CFSE}_{\mathrm{ls}} = +10\,240\,\mathrm{cm^{-1}}$，高自旋（顺磁，4 个未成对电子）。
- $[\ce{Fe(CN)6}]^{4-}$，$\Delta_{\mathrm{o}} \approx 33\,000\,\mathrm{cm^{-1}}$：$\mathrm{CFSE}_{\mathrm{hs}} = -13\,200\,\mathrm{cm^{-1}}$，$\mathrm{CFSE}_{\mathrm{ls}} = -44\,000\,\mathrm{cm^{-1}}$，低自旋（抗磁）。

:::

同理，$[\ce{CoF6}]^{3-}$（弱场 $\ce{F-}$，$\Delta < P$）是高自旋的顺磁配合物，$[\ce{Co(CN)6}]^{3-}$（强场 $\ce{CN-}$，$\Delta > P$）是低自旋的抗磁配合物。由于 $\Delta_{\mathrm{t}} \approx 0.44\Delta_{\mathrm{o}}$，四面体配合物几乎总是高自旋的。成对能对同一离子大致不变，$\Delta$ 则随配体变化，所以知道了 $\Delta$ 与 $P$ 就能定量判断组态，进而理解配合物的磁性（**有效磁矩**）、结构畸变（13.6 节）、热力学稳定性（如水合焓的双峰曲线）与颜色。

晶体场理论把配体看作点电荷，完全不考虑配体的轨道。下面的配位场理论弥补了这一点。

## 13.4. 配位场理论

### 13.4.1. σ 配位场

[Hückel 方法](/6.2.12#sec-12.4)的成功在于：分子的对称性决定轨道的组成，节点数决定能级次序，少数几个参数就能表示能级。过渡金属配合物有相同的特点。

**定义 13.4.1（配位场理论）** 把中心金属的价轨道（$n\mathrm{s}$、$n\mathrm{p}$、$(n-1)\mathrm{d}$）与配体的价轨道一起作为基组，按对称性组成配合物的分子轨道，以 d 轨道为主的分子轨道之间的能量差（配位场分裂能 $\Delta$）为核心参数来描述配合物的结构、光谱、磁性与热力学性质的理论，称为**配位场理论**（LFT）。

考虑八面体配合物 $\ce{ML6}$。配体 $i$ 提供一个沿 M–L 键方向、指向金属的 σ 型轨道 $\lambda_i^\sigma$（如孤对所在的 s、p 或杂化轨道）；配体编号为 1、2 在 $\pm x$，3、4 在 $\pm y$，5、6 在 $\pm z$。六个 σ 轨道的特征标为

| $O_{\mathrm{h}}$ | $E$ | $8C_3$ | $6C_2$ | $6C_4$ | $3C_2$ | $i$ | $6S_4$ | $8S_6$ | $3\sigma_{\mathrm{h}}$ | $6\sigma_{\mathrm{d}}$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $\Gamma_\sigma$ | $6$ | $0$ | $0$ | $2$ | $2$ | $0$ | $0$ | $0$ | $4$ | $2$ |

约化得 $\Gamma_\sigma = A_{1\mathrm{g}} + E_{\mathrm{g}} + T_{1\mathrm{u}}$。由投影算符得到配体 SALC：

$$
\begin{aligned}
a_{1\mathrm{g}}&:\ \tfrac{1}{\sqrt6}(\lambda_1 + \lambda_2 + \lambda_3 + \lambda_4 + \lambda_5 + \lambda_6),\\
e_{\mathrm{g}}&:\ \tfrac{1}{\sqrt{12}}(2\lambda_5 + 2\lambda_6 - \lambda_1 - \lambda_2 - \lambda_3 - \lambda_4), \quad \tfrac12(\lambda_1 + \lambda_2 - \lambda_3 - \lambda_4),\\
t_{1\mathrm{u}}&:\ \tfrac{1}{\sqrt2}(\lambda_1 - \lambda_2), \quad \tfrac{1}{\sqrt2}(\lambda_3 - \lambda_4), \quad \tfrac{1}{\sqrt2}(\lambda_5 - \lambda_6)
\end{aligned}
$$
（上标 σ 从略）。金属一侧，$n\mathrm{s}$ 属于 $A_{1\mathrm{g}}$，$n\mathrm{p}$ 属于 $T_{1\mathrm{u}}$，$(n-1)\mathrm{d}$ 属于 $E_{\mathrm{g}} + T_{2\mathrm{g}}$。对称性相同的轨道组合：

$$
\psi(a_{1\mathrm{g}}) = c_1\phi_{\mathrm{s}} + c_2\psi_\lambda(a_{1\mathrm{g}}), \quad \psi(t_{1\mathrm{u}}) = c_1\phi_{\mathrm{p}} + c_2\psi_\lambda(t_{1\mathrm{u}}), \quad \psi(e_{\mathrm{g}}) = c_1\phi_{\mathrm{d}}(e_{\mathrm{g}}) + c_2\psi_\lambda(e_{\mathrm{g}}),
$$
各给出一组成键与一组反键轨道；配体中没有 $T_{2\mathrm{g}}$ 的 σ 组合，$t_{2\mathrm{g}}$ 是金属上的非键轨道。配体的 σ 轨道（孤对）能量比金属价轨道低，所以 $a_{1\mathrm{g}}$、$t_{1\mathrm{u}}$、$e_{\mathrm{g}}$ 成键轨道以配体成分为主，反键轨道以金属成分为主。

![八面体配合物的配位场分子轨道能级图（示意）。左：只有 σ 相互作用，$t_{2\mathrm{g}}$ 为金属的非键轨道，$\Delta_{\mathrm{o}}$ 是 $t_{2\mathrm{g}}$ 与反键 $e_{\mathrm{g}}^*$ 之差；中：配体为 π 给体（占据的低能 π 轨道），$t_{2\mathrm{g}}$ 变为反键性，$\Delta_{\mathrm{o}}$ 减小；右：配体为 π 受体（空的高能 π\* 轨道），$t_{2\mathrm{g}}$ 变为成键性，$\Delta_{\mathrm{o}}$ 增大](./plots/ligand-field-mo.py)

六个配体提供 12 个 σ 电子，正好填满 6 个成键轨道（$a_{1\mathrm{g}} + e_{\mathrm{g}} + t_{1\mathrm{u}}$）；金属的 $n$ 个 d 电子填入非键的 $t_{2\mathrm{g}}$ 与反键的 $e_{\mathrm{g}}^*$。配位场分裂能定义为

$$
\Delta_{\mathrm{o}} = E(e_{\mathrm{g}}^*) - E(t_{2\mathrm{g}}) .
$$
$e_{\mathrm{g}}^*$ 与 $t_{2\mathrm{g}}$ 都以金属 d 轨道为主，所以配位场理论的 $\Delta$ 与晶体场理论的 $\Delta$ 实质相同，晶体场理论关于高低自旋、CFSE 的全部结论都可以沿用；不同的是，配位场理论指出 $e_{\mathrm{g}}$ 能量升高的主要原因不是静电排斥，而是它与配体 σ 轨道形成了反键组合。$\Delta$ 大时为强场，电子优先填入 $t_{2\mathrm{g}}$，低自旋；$\Delta$ 小时为弱场，高自旋占优。

### 13.4.2. π 配位场与光谱化学序列

配体还可能有垂直于 M–L 键的 π 型轨道 $\lambda_i^\pi$（每个配体两个，共 12 个）。它们的特征标在 $E$ 下为 12、在 $3C_2$（$C_4^2$）下为 $-4$，其余都为 0，约化得

$$
\Gamma_\pi = T_{1\mathrm{g}} + T_{2\mathrm{g}} + T_{1\mathrm{u}} + T_{2\mathrm{u}} .
$$
其中 $T_{2\mathrm{g}}$ 组合可以与金属原本非键的 $t_{2\mathrm{g}}$ 相互作用（$T_{1\mathrm{u}}$ 组合也可与金属 $n\mathrm{p}$ 作用，但影响较小，$T_{1\mathrm{g}}$、$T_{2\mathrm{u}}$ 保持非键）。按两个能量不同的轨道相互作用的一般规律（[6.2.8](/6.2.8)），有两种情形：

- π 给体配体（π-donor ligand），如 $\ce{Cl-}$、$\ce{Br-}$、$\ce{I-}$、$\ce{OH-}$、$\ce{O^2-}$：$\lambda^\pi$ 是占据的、能量较低的轨道。它与金属 $t_{2\mathrm{g}}$ 作用后，成键组合以配体为主、由配体的电子填满；以金属为主的 $t_{2\mathrm{g}}$ 变为反键性，能量升高，$\Delta_{\mathrm{o}}$ 减小。
- π 受体配体（π-acceptor ligand），如 CO、$\ce{CN-}$、$\ce{PR3}$、bipy、phen：$\lambda^\pi$ 是空的、能量较高的 $\pi^*$ 轨道。以金属为主的 $t_{2\mathrm{g}}$ 变为成键性，能量降低，$\Delta_{\mathrm{o}}$ 增大；金属 d 电子部分转移到配体的 $\pi^*$，即**反馈 π 键**。

这就解释了光谱化学序列：π 给体（卤素离子、$\ce{OH-}$）$<$ 弱 π 给体（$\ce{H2O}$）$<$ 只有 σ 作用（$\ce{NH3}$、en）$<$ π 受体（bipy、$\ce{CN-}$、CO）。CO 是最强的场配体，并不是因为它带电或偶极大，而是因为金属–CO 之间的 π 反馈使 $t_{2\mathrm{g}}$ 显著降低。

## 13.5. Tanabe–Sugano 图

前面一直用单电子轨道的组态（如 $t_{2\mathrm{g}}^me_{\mathrm{g}}^{m'}$）描述配合物。这在 $\Delta$ 很大或很小的极限下是好的近似，但在两者之间，d 电子之间的排斥与配位场分裂同样重要，同一组态内的电子相关很强，必须考虑多电子态。

在弱场极限下，配位场是对自由离子的微扰，从自由离子的光谱项出发，看它们在点群 $O_{\mathrm{h}}$ 中怎样分裂。以 $\mathrm{d}^2$ 为例，自由离子的**光谱项**为 $^3\mathrm{F}$、$^1\mathrm{D}$、$^3\mathrm{P}$、$^1\mathrm{G}$、$^1\mathrm{S}$。用 Racah 参数 $B$、$C$ 表示，它们的能量为 $^3\mathrm{F}$：$-8B$，$^1\mathrm{D}$：$-3B + 2C$，$^3\mathrm{P}$：$7B$，$^1\mathrm{G}$：$4B + 2C$，$^1\mathrm{S}$：$14B + 7C$（只差一个公共常数）；$C \approx 4B$ 时次序为 $^3\mathrm{F} < {}^1\mathrm{D} < {}^3\mathrm{P} < {}^1\mathrm{G} < {}^1\mathrm{S}$，基态 $^3\mathrm{F}$ 符合 **Hund 规则**。按 13.1.2 节的方法（$L$ 与 $l$ 有相同的旋转特征标），

$$
{}^3\mathrm{F} \to {}^3A_{2\mathrm{g}} + {}^3T_{1\mathrm{g}} + {}^3T_{2\mathrm{g}}, \qquad {}^3\mathrm{P} \to {}^3T_{1\mathrm{g}} .
$$

在强场极限下，先填单电子轨道，再考虑电子排斥。$\mathrm{d}^2$ 的三重态组态为

$$
t_{2\mathrm{g}}^2:\ {}^3T_{1\mathrm{g}}; \qquad t_{2\mathrm{g}}^1e_{\mathrm{g}}^1:\ {}^3T_{1\mathrm{g}} + {}^3T_{2\mathrm{g}}; \qquad e_{\mathrm{g}}^2:\ {}^3A_{2\mathrm{g}} ,
$$
能量（相对于球形场）分别为 $-8Dq$、$+2Dq$、$+12Dq$（$10Dq = \Delta_{\mathrm{o}}$）。

把两个极限中对称性相同的态连接起来，就得到中间区域各电子态的能量随 $\Delta_{\mathrm{o}}$ 的变化。对称性相同的两个态不会相交（非交叉规则），而是相互混合、彼此排斥：两个 $^3T_{1\mathrm{g}}$（来自 $^3\mathrm{F}$ 与 $^3\mathrm{P}$）的能量由久期行列式

$$
\begin{vmatrix} -8B - 6Dq - E & 4Dq \\ 4Dq & 7B - E \end{vmatrix} = 0
$$
给出，$Dq \to 0$ 时回到 $^3\mathrm{F}$、$^3\mathrm{P}$，$Dq \to \infty$ 时回到 $-8Dq$、$+2Dq$。

**定义 13.5.1（Tanabe–Sugano 图）** 以 $\Delta_{\mathrm{o}}/B$ 为横坐标、以各电子态相对于基态的能量 $E/B$ 为纵坐标（$C/B$ 取定值），画出 $\mathrm{d}^n$ 离子在八面体场中全部光谱项能量的图称为 **Tanabe–Sugano 图**。

![$\mathrm{d}^2$ 离子在八面体场中三重态的 Tanabe–Sugano 图（由配位场矩阵计算，纵坐标是相对于基态 $^3T_{1\mathrm{g}}(\mathrm{F})$ 的能量）。左端是自由离子的 $^3\mathrm{F}$ 与 $^3\mathrm{P}$，右端趋于强场组态 $t_{2\mathrm{g}}^2$、$t_{2\mathrm{g}}^1e_{\mathrm{g}}^1$、$e_{\mathrm{g}}^2$；两条 $^3T_{1\mathrm{g}}$ 曲线相互排斥而不相交。单重态从略](./plots/tanabe-sugano-d2.py)

以基态为零点使图便于读光谱：竖直线 $\Delta_{\mathrm{o}}/B = $ 常数与各曲线的交点就是自旋允许或禁阻的跃迁能量。对 $\mathrm{d}^2$ 的八面体配合物（如 $[\ce{V(H2O)6}]^{3+}$），预期有两个较强的自旋允许吸收带 $^3T_{2\mathrm{g}} \leftarrow {}^3T_{1\mathrm{g}}$ 与 $^3T_{1\mathrm{g}}(\mathrm{P}) \leftarrow {}^3T_{1\mathrm{g}}$，$^3A_{2\mathrm{g}} \leftarrow {}^3T_{1\mathrm{g}}$ 在强场图像中对应两个电子同时跃迁，很弱。由两个谱带的位置与比值，可以从图中同时读出 $\Delta_{\mathrm{o}}$ 与 $B$。$B$ 比自由离子小，说明配合物中 d 电子云扩展、电子间排斥减弱（电子云扩展效应），这也是金属–配体键有共价成分的证据。d–d 跃迁是宇称禁阻的（Laporte 规则，[6.2.17](/6.2.17)），因而强度很弱，配合物的颜色多较浅。

$\mathrm{d}^4$–$\mathrm{d}^7$ 的 Tanabe–Sugano 图中，基态在某个 $\Delta_{\mathrm{o}}/B$ 处由高自旋态变为低自旋态，图上表现为一条竖直的分界线；$\Delta$ 接近这一值的配合物可能在温度、压力或光照下发生自旋交叉。常用的 $\mathrm{d}^2$–$\mathrm{d}^8$ 图可以在无机化学教材与手册中查到，作为分析配合物光谱的工具。

## 13.6. Jahn–Teller 效应

实验发现一些六配位配合物不是正八面体，而是沿某个轴拉长或压缩的畸变八面体，例如 $\ce{Cu^2+}$（$\mathrm{d}^9$）配合物几乎都是拉长的。Jahn 与 Teller 在 1937 年证明了一个一般的定理：

**定理 13.6.1（Jahn–Teller 定理）** 处于轨道简并电子态（不计 Kramers 简并）的非线形分子，总存在某种使简并消除的核位移，使体系能量降低；因此这样的构型不稳定，会自发畸变到对称性较低、简并消除的构型。

这种自发畸变称为 Jahn–Teller 畸变（**Jahn–Teller 效应**）。在八面体配合物中，d 轨道分裂为简并的 $t_{2\mathrm{g}}$ 与 $e_{\mathrm{g}}$ 两组；若某组轨道被不均匀地占据，电子态就是简并的，可能发生 Jahn–Teller 畸变。

**例 13.6.1** 高自旋 $\mathrm{d}^4$（如 $\ce{Cr^2+}$、$\ce{Mn^3+}$），组态 $t_{2\mathrm{g}}^3e_{\mathrm{g}}^1$：一个电子可以在两个简并的 $e_{\mathrm{g}}$ 轨道中任选一个，电子态二重简并。沿 $z$ 轴拉长时对称性降为 $D_{4\mathrm{h}}$，$z$ 方向的配体远离，$e_{\mathrm{g}}$ 分裂为较低的 $\mathrm{d}_{z^2}$（降低 $\delta_1/2$）与较高的 $\mathrm{d}_{x^2-y^2}$（升高 $\delta_1/2$），$t_{2\mathrm{g}}$ 分裂为较低的 $\mathrm{d}_{xz}, \mathrm{d}_{yz}$（各降低 $\delta_2/3$）与较高的 $\mathrm{d}_{xy}$（升高 $2\delta_2/3$），分裂都服从重心规则。$e_{\mathrm{g}}$ 电子进入 $\mathrm{d}_{z^2}$，能量降低 $\delta_1/2$；$t_{2\mathrm{g}}^3$ 的三个电子各占一个轨道，$2(-\delta_2/3) + 2\delta_2/3 = 0$，净变化为零。所以拉长使总能量降低 $\delta_1/2$。沿 $z$ 轴压缩时次序反过来，电子进入 $\mathrm{d}_{x^2-y^2}$，能量同样降低 $\delta_1/2$。

:::

![高自旋 $\mathrm{d}^4$ 八面体配合物的 Jahn–Teller 畸变：中间为正八面体，左为沿 $z$ 轴压缩，右为沿 $z$ 轴拉长（能级间隔为示意，各组分裂均满足重心规则）。两种畸变都使唯一的 $e_{\mathrm{g}}$ 电子进入能量降低的轨道](./plots/jahn-teller.py)

由此可见：

- Jahn–Teller 定理只说明畸变必然发生，不能确定是拉长还是压缩；实际上拉长远比压缩常见，这来自非谐效应以及金属 $4\mathrm{s}$ 与 $3\mathrm{d}_{z^2}$ 的混合等更高阶的因素。
- $e_{\mathrm{g}}$ 轨道正对配体，不均匀占据（高自旋 $\mathrm{d}^4$、低自旋 $\mathrm{d}^7$、$\mathrm{d}^9$）引起强的 Jahn–Teller 畸变，轴向与赤道键长之差可达数十 pm（$[\ce{Cu(H2O)6}]^{2+}$ 中约 $40\,\mathrm{pm}$）；$t_{2\mathrm{g}}$ 轨道指向配体之间，不均匀占据（如 $\mathrm{d}^1$、$\mathrm{d}^2$、低自旋 $\mathrm{d}^5$）只引起很弱的畸变，常被热运动或自旋–轨道耦合掩盖。
- $\mathrm{d}^3$、高自旋 $\mathrm{d}^5$、低自旋 $\mathrm{d}^6$、$\mathrm{d}^8$ 的电子态非简并，没有 Jahn–Teller 畸变。
- 平面正方形可以看作拉长到极限的 Jahn–Teller 畸变，这是 $\ce{Cu^2+}$ 常见四配位平面构型的原因之一。

Jahn–Teller 效应不限于配合物：[6.2.12](/6.2.12) 思考题 6 中平面正方形环丁二烯畸变为长方形，以及 $\ce{CH4+}$ 由 $T_{\mathrm{d}}$ 畸变（$\ce{CH4}$ 的光电子能谱中 $1t_2$ 电离带因此加宽、分裂），都是同一定理的例子。

## 小结

- 对称性决定分组，物理模型决定次序与间隔：

  | 构型 | 点群 | d 轨道分组（由低到高） | 分裂能（点电荷模型） |
  |---|---|---|---|
  | 八面体 | $O_{\mathrm{h}}$ | $t_{2\mathrm{g}}$（$-0.4\Delta_{\mathrm{o}}$），$e_{\mathrm{g}}$（$+0.6\Delta_{\mathrm{o}}$） | $\Delta_{\mathrm{o}}$ |
  | 四面体 | $T_{\mathrm{d}}$ | $e$（$-0.6\Delta_{\mathrm{t}}$），$t_2$（$+0.4\Delta_{\mathrm{t}}$） | $\Delta_{\mathrm{t}} = \frac49\Delta_{\mathrm{o}}$ |
  | 平面正方形 | $D_{4\mathrm{h}}$ | $e_{\mathrm{g}}$，$a_{1\mathrm{g}}$，$b_{2\mathrm{g}}$，$b_{1\mathrm{g}}$ | $\Delta_{\mathrm{sp}} \approx 1.74\Delta_{\mathrm{o}}$ |

- $\Delta$ 随中心离子氧化态升高、周期下移（$3\mathrm{d} < 4\mathrm{d} < 5\mathrm{d}$）而增大；随配体按光谱化学序列增大。
- 高低自旋由 $\Delta$ 与 $P$ 的竞争决定，计入成对能的 $\mathrm{CFSE} = E_{\mathrm{LF}} - E_{\mathrm{IF}}$；八面体 $\mathrm{d}^4$–$\mathrm{d}^7$ 中 $\Delta_{\mathrm{o}} > P$ 时低自旋；四面体几乎总是高自旋。
- 配位场理论（定义 13.4.1）：配体 σ 轨道 $\Gamma_\sigma = A_{1\mathrm{g}} + E_{\mathrm{g}} + T_{1\mathrm{u}}$ 与金属 $\mathrm{s}$、$\mathrm{p}$、$e_{\mathrm{g}}$ 成键，$t_{2\mathrm{g}}$ 非键，$\Delta_{\mathrm{o}} = E(e_{\mathrm{g}}^*) - E(t_{2\mathrm{g}})$；配体 π 轨道 $\Gamma_\pi = T_{1\mathrm{g}} + T_{2\mathrm{g}} + T_{1\mathrm{u}} + T_{2\mathrm{u}}$ 中的 $T_{2\mathrm{g}}$ 与金属 $t_{2\mathrm{g}}$ 作用：π 给体使 $\Delta$ 减小，π 受体使 $\Delta$ 增大，这解释了光谱化学序列。
- Tanabe–Sugano 图（定义 13.5.1）：连接弱场（自由离子光谱项的分裂）与强场（$t_{2\mathrm{g}}^me_{\mathrm{g}}^{m'}$ 组态）的多电子态能量，同对称性的态不相交；用于由 d–d 光谱求 $\Delta_{\mathrm{o}}$ 与 $B$。
- Jahn–Teller 定理（定理 13.6.1）：轨道简并的非线形分子自发畸变；$e_{\mathrm{g}}$ 不均匀占据（高自旋 $\mathrm{d}^4$、低自旋 $\mathrm{d}^7$、$\mathrm{d}^9$）畸变强，拉长与压缩都降低能量。

## 思考题

1. 用 13.1.2 节的旋转特征标公式，求 f 轨道（$l = 3$）在八面体场中的分裂。

   **答** $\chi_3(\varphi) = \sin(7\varphi/2)/\sin(\varphi/2)$：$E$ 下 7，$C_3$（$\varphi = 2\pi/3$）下 $\sin(7\pi/3)/\sin(\pi/3) = 1$，$C_2$ 下 $\sin(7\pi/2)/1 = -1$，$C_4$ 下 $\sin(7\pi/4)/\sin(\pi/4) = -1$，$C_4^2$ 下 $-1$。在 $O$ 中约化（$h = 24$；$O$ 的特征标表依次为 $E, 8C_3, 6C_2, 6C_4, 3C_4^2$）：$a_{A_1} = \frac{1}{24}(7 + 8 - 6 - 6 - 3) = 0$，$a_{A_2} = \frac{1}{24}(7 + 8 + 6 + 6 - 3) = 1$，$a_E = \frac{1}{24}(14 - 8 + 0 + 0 - 6) = 0$，$a_{T_1} = \frac{1}{24}(21 + 0 + 6 - 6 + 3) = 1$，$a_{T_2} = \frac{1}{24}(21 + 0 - 6 + 6 + 3) = 1$。f 轨道对反演反对称，所以分裂为 $A_{2\mathrm{u}} + T_{1\mathrm{u}} + T_{2\mathrm{u}}$。

2. 计算八面体 $\mathrm{d}^1$–$\mathrm{d}^{10}$ 高自旋组态的 CFSE（只计轨道能部分，以 $\Delta_{\mathrm{o}}$ 为单位），并据此解释第一过渡系 $\ce{M^2+}$ 水合焓随 d 电子数变化的"双峰"曲线。

   **答** 高自旋时成对数与球形场相同，CFSE 只有轨道能部分：$\mathrm{d}^0$–$\mathrm{d}^{10}$ 依次为 $0, -0.4, -0.8, -1.2, -0.6, 0, -0.4, -0.8, -1.2, -0.6, 0$。$\ce{H2O}$ 是弱场配体，$\ce{M(H2O)6^2+}$ 都是高自旋的。若没有晶体场效应，水合焓的绝对值应随离子半径减小而平滑增大（连接 $\mathrm{d}^0$、$\mathrm{d}^5$、$\mathrm{d}^{10}$ 的光滑曲线）；CFSE 在 $\mathrm{d}^3$ 与 $\mathrm{d}^8$ 处最大，使实际曲线在这两处向上（更负的水合焓）偏离，形成两个峰。

3. 为什么四面体配合物几乎都是高自旋的？$\ce{[NiCl4]^2-}$（四面体）与 $\ce{[Ni(CN)4]^2-}$ 的磁性有何不同？

   **答** $\Delta_{\mathrm{t}} \approx 0.44\Delta_{\mathrm{o}}$，很难超过成对能 $P$。$\ce{[NiCl4]^2-}$ 是四面体，$\mathrm{d}^8$ 组态 $e^4t_2^4$ 有 2 个未成对电子，顺磁；$\ce{[Ni(CN)4]^2-}$ 中 $\ce{CN-}$ 是强场 π 受体配体，配合物为平面正方形，8 个 d 电子填满下面四个轨道（$\mathrm{d}_{xz}, \mathrm{d}_{yz}, \mathrm{d}_{z^2}, \mathrm{d}_{xy}$），$\mathrm{d}_{x^2-y^2}$ 全空，抗磁。

4. 用配位场理论说明 $[\ce{CrF6}]^{3-}$ 与 $[\ce{Cr(CO)6}]$（$\mathrm{Cr^0}$）的 $\Delta_{\mathrm{o}}$ 大小，并说明为什么 $[\ce{Cr(CO)6}]$ 满足 18 电子规则时特别稳定。

   **答** $\ce{F-}$ 是 σ 给体兼 π 给体，π 作用使 $t_{2\mathrm{g}}$ 升高，$\Delta_{\mathrm{o}}$ 较小（约 $15\,000\,\mathrm{cm^{-1}}$ 量级）；CO 是强的 π 受体，$t_{2\mathrm{g}}$ 与 CO 的 $\pi^*$ 形成成键组合而降低，$\Delta_{\mathrm{o}}$ 很大。$[\ce{Cr(CO)6}]$ 中 Cr 的 6 个价电子加 6 个 CO 提供的 12 个 σ 电子共 18 个，正好填满 6 个 σ 成键轨道与 3 个成键性的 $t_{2\mathrm{g}}$，而 $e_{\mathrm{g}}^*$ 等反键轨道全空，HOMO–LUMO 能隙大，这是 18 电子规则的分子轨道解释。

5. 在 $\mathrm{d}^2$ 的 $^3T_{1\mathrm{g}}$ 久期行列式中令 $B = 0$，验证本征值就是强场组态 $t_{2\mathrm{g}}^2$ 与 $t_{2\mathrm{g}}^1e_{\mathrm{g}}^1$ 的能量；令 $Dq = 0$ 验证回到自由离子的光谱项。

   **答** $B = 0$：$\begin{vmatrix} -6Dq - E & 4Dq \\ 4Dq & -E \end{vmatrix} = E^2 + 6DqE - 16Dq^2 = 0$，$E = -8Dq$ 或 $2Dq$，正是 $2 \times (-4Dq)$ 与 $-4Dq + 6Dq$。$Dq = 0$：矩阵为对角的 $\operatorname{diag}(-8B, 7B)$，即 $^3\mathrm{F}$ 与 $^3\mathrm{P}$ 的能量。

6. 哪些八面体 $\mathrm{d}^n$ 组态预期有强的 Jahn–Teller 畸变？为什么 $[\ce{Cu(H2O)6}]^{2+}$ 的 d–d 吸收带很宽且不对称？

   **答** $e_{\mathrm{g}}$ 不均匀占据的组态：高自旋 $\mathrm{d}^4$（$t_{2\mathrm{g}}^3e_{\mathrm{g}}^1$）、低自旋 $\mathrm{d}^7$（$t_{2\mathrm{g}}^6e_{\mathrm{g}}^1$）与 $\mathrm{d}^9$（$t_{2\mathrm{g}}^6e_{\mathrm{g}}^3$）。$[\ce{Cu(H2O)6}]^{2+}$ 是 $\mathrm{d}^9$，发生拉长的 Jahn–Teller 畸变，$e_{\mathrm{g}}$ 与 $t_{2\mathrm{g}}$ 各自进一步分裂，原本单一的 $e_{\mathrm{g}} \leftarrow t_{2\mathrm{g}}$ 跃迁变成几个能量相近的跃迁重叠在一起；加上畸变方向在三个轴之间的动态变换，谱带宽而不对称。
