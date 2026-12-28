---
title: 表面吸附的电子结构
---

固体表面是传感器、电极和多相催化剂的功能单元，而表面最重要的性质之一是它吸附分子的强弱。从电子结构看，表面吸附是两类迥然不同的体系之间的化学成键：一边是具有连续**能带**的周期性固体，一边是能级离散的分子。[6.3.20](/6.3.20) 从热力学和动力学描述了**吸附**现象（吸附等温式、物理吸附与化学吸附、吸附热），本章回答更基本的问题：分子为什么、以什么方式与表面成键，强弱由什么决定。20.1 先介绍分析周期性体系成键的两个工具；20.2 把分子间的**前线轨道**理论推广到分子–表面体系，指出金属的 **Fermi 能级**作为电子库带来的新特点，并以 CO 在 Ni(100) 上的吸附为例；20.3 建立过渡金属表面吸附的 d 能带理论，解释"为什么金最惰性"；20.4 讨论如何通过晶面、应变与合金调控 d 带中心。本章用到 [6.2.8](/6.2.8) 的轨道相互作用规则、[6.2.3](/6.2.3) 的二阶微扰，以及 [6.2.18](/6.2.18) 的晶面与吸附位点、[6.2.19](/6.2.19) 的能带与态密度；[6.2.21](/6.2.21) 在本章的基础上建立表面催化的线性关系与 Sabatier 分析。

## 20.1. 周期性体系成键的分析工具

分子的成键可以用分子轨道的系数和 Mulliken 布居分析（[6.2.12](/6.2.12)）来解读。周期性体系的晶体轨道（Bloch 函数）有无穷多个，按能量连成能带，所以要像**态密度**那样，把这些量对整个 Brillouin 区求和，画成能量的函数。

**定义 20.1.1** 把态密度中每个晶体轨道按原子轨道 $\chi_\mu$ 的 Mulliken 组分加权，

$$
\rho_\mu(E) = \sum_{n,\boldsymbol{k}} \Big(\sum_\nu c_{\mu n}^*(\boldsymbol{k})\, c_{\nu n}(\boldsymbol{k})\, S_{\mu\nu}(\boldsymbol{k})\Big)\, \delta\big(E - E_n(\boldsymbol{k})\big),
$$
称为 $\chi_\mu$ 的**投影态密度**，简称 PDOS。对一个原子或一组轨道求和，得到原子或片段的投影态密度；所有轨道的投影态密度之和就是总态密度。

投影态密度回答"某个能量范围内的电子主要来自哪个原子、哪种轨道"。把投影态密度积分到 Fermi 能级，就得到该轨道的电子布居。

**定义 20.1.2** 对原子轨道对 $\chi_\mu$（在原子 A 上）、$\chi_\nu$（在原子 B 上）定义

$$
\operatorname{COOP}_{\mu\nu}(E) = \sum_{n,\boldsymbol{k}} 2\operatorname{Re}\big[c_{\mu n}^*(\boldsymbol{k})\, c_{\nu n}(\boldsymbol{k})\big]\, S_{\mu\nu}(\boldsymbol{k})\, \delta\big(E - E_n(\boldsymbol{k})\big),
$$
称为**晶体轨道重叠布居**，简称 COOP。对 A、B 上的所有轨道对求和得到 A–B 键的 COOP；正值的能量区间对 A–B 成键，负值对 A–B 反键；积分到 Fermi 能级得到 A–B 的重叠布居，衡量键的强弱。

COOP 是 Mulliken 重叠布居在能带中的推广（Hoffmann 学派在扩展 Hückel 计算中引入）。现代的平面波 DFT 计算中常用以 Hamilton 矩阵元代替重叠矩阵元的晶体轨道 Hamilton 布居（COHP），二者的符号习惯相反：习惯上画 $-\mathrm{COHP}$，使成键为正。

## 20.2. 表面吸附的前线轨道理论

### 20.2.1. 两两轨道相互作用的四种类型

两个体系能否成键，可以通过它们的轨道两两之间的相互作用来判断。由二阶**微扰理论**（[6.2.3](/6.2.3)，或 [6.2.8](/6.2.8) 中两个轨道相互作用在能量差较大时的展开），轨道 $i$ 与 $j$ 混合后的能量改变为

$$
\Delta E \approx \frac{\lvert H_{ij}\rvert^2}{E_i^{(0)} - E_j^{(0)}},
$$
所以相互作用强的条件就是 [6.2.8](/6.2.8) 的成键三原则：能量相近、对称性匹配、重叠大（$\lvert H_{ij}\rvert$ 大致与**重叠积分**成正比）。按两个轨道的占据情况，相互作用分四种：

| 类型 | 占据 | 结果（两个分子之间） |
|---|---|---|
| ①、② | A 的占据轨道与 B 的空轨道，或反之 | 两电子进入成键轨道，净稳定：成键 |
| ③ | 两个占据轨道 | 成键与反键轨道都填满；反键升高多于成键降低（计入重叠时），净排斥 |
| ④ | 两个空轨道 | 没有电子，不带来实质性的相互作用 |

只有①、②对成键有贡献，而其中能量最接近的是一方的 HOMO 与另一方的 LUMO，这就是前线轨道理论判断反应性的依据。③是两个闭壳层分子之间的 **Pauli 排斥**的来源。

### 20.2.2. 分子–表面：Fermi 能级作为电子库

分子与金属表面相互作用时，金属一侧不是一组离散能级，而是填充到 Fermi 能级 $\varepsilon_{\mathrm{F}}$ 的连续能带。金属像一片电子的海洋（蓄水池）：少量电子的得失几乎不改变 $\varepsilon_{\mathrm{F}}$。这一点（可记为第⑤种作用：吸附形成的能级与金属 Fermi 海之间的电子交换）使③与④也可以贡献成键：

- ③：分子的占据轨道与金属的占据态相互作用，若反键组合被推到 $\varepsilon_{\mathrm{F}}$ 之上，它的电子就流入金属的 Fermi 海，剩下的是填满的成键组合，净结果是成键；
- ④：分子的空轨道与金属的空态相互作用，若成键组合落到 $\varepsilon_{\mathrm{F}}$ 之下，金属就向它注入电子，同样形成化学键。

![两轨道相互作用的四种情形：(a) 占据轨道与空轨道，净成键；(b) 两个占据轨道，成键与反键都填满，净排斥；(c) 同样的两个占据轨道，但在金属表面上反键组合高于 Fermi 能级，电子流入金属，净成键；(d) 两个空轨道在金属表面上，成键组合低于 Fermi 能级而被填充](./plots/four-interactions.py)

所以分子–表面成键的图像比分子–分子丰富：判断能否成键，不只要看轨道的占据，还要看相互作用形成的成键态与反键态相对于 $\varepsilon_{\mathrm{F}}$ 的位置。这正是 20.3 的 d 能带理论的出发点。

### 20.2.3. CO 在 Ni(100) 上的吸附

CO 在过渡金属表面上的吸附是表面化学最经典的例子。CO 的价层分子轨道（[6.2.8](/6.2.8)）中，HOMO $5\sigma$ 主要是 C 外侧的孤对电子，LUMO $2\pi^*$ 以 C 的 2p 为主。用分子模型 $\ce{NiH5-}$（一个 Ni 原子代表表面）可以看出两类主要相互作用：$5\sigma$ 向 Ni 的 $\mathrm{d}_{z^2}$ 给予电子（σ 配位），Ni 的 $\mathrm{d}_{xz}$、$\mathrm{d}_{yz}$ 向 $2\pi^*$ 反馈电子（**反馈 π 键**），与金属羰基配合物（[6.1.5](/6.1.5)）相同。这一图像称为 Blyholder 模型（Blyholder model），由 Blyholder 于 1964 年提出。

对 Ni(100)-c(2×2)-CO 的扩展 Hückel 计算（Sung 与 Hoffmann，1985）给出了更精细的结论：

| 轨道 | 吸附前 | 吸附后 | 相互作用 |
|---|---|---|---|
| 表面 Ni 的 $\mathrm{d}_{xz}, \mathrm{d}_{yz}$ | $3.81$ | $3.31$ | 与 $2\pi^*$：②型（d 的占据部分向空的 $2\pi^*$ 反馈） |
| CO 的 $2\pi^*$ | $0$ | $0.74$ | |
| 表面 Ni 的 $\mathrm{d}_{z^2}$ | $1.93$ | $1.43$ | 与 $5\sigma$：③型（两者都几乎填满） |
| CO 的 $5\sigma$ | $2$ | $1.62$ | |

（表中为电子布居。）从总态密度上看，金属部分的态密度在吸附前后变化不大（Fermi 海的缓冲），CO 的能级融入能带，难以直接分辨相互作用；投影态密度与 COOP 则清楚地显示：

1. $5\sigma$ 与几乎全满的 $\mathrm{d}_{z^2}$ 之间是③型作用。它们的反键组合被推到 $\varepsilon_{\mathrm{F}}$ 之上而部分变空，$5\sigma$ 与 $\mathrm{d}_{z^2}$ 都失去电子，这在分子模型中是没有的；
2. $2\pi^*$ 从 Ni 的 $\mathrm{d}_{xz}$、$\mathrm{d}_{yz}$ 得到 $0.74$ 个电子（②型，也可能包含 d 带空的部分与 $2\pi^*$ 的④型作用）；
3. Ni–C 的重叠布居为 $0.84$；C–O 的重叠布居从自由 CO 的 $1.21$ 降到 $1.04$，因为电子进入了 C–O 反键的 $2\pi^*$，又离开了略有 C–O 成键性质的 $5\sigma$。这与吸附后 C–O 伸缩振动频率降低的实验事实一致。

$5\sigma$ 与 $\mathrm{d}_{z^2}$ 失去的电子，一部分进入 $2\pi^*$，其余进入金属的 Fermi 能级附近。

### 20.2.4. 化学吸附是一种折衷

进入 Fermi 能级附近的电子填入的是金属中金属–金属反键性质的态（过渡金属的 Fermi 能级位于 d 带的上部），表面原子之间的键因此被削弱。也就是说，吸附分子与表面成键的代价是削弱表面原子之间（包括若干原子层）的键。表面成键是这两者的折衷，表面原子间键的削弱可以导致吸附诱导的表面重构。另一个例子是 $\ce{C2H2}$ 在 Pt(111) 上的化学吸附：计算显示，与乙炔成键的 Pt 原子之间的 Pt–Pt 重叠布居明显减小。

这一折衷也解释了化学吸附常有能垒。③型作用中同时存在成键与断键（分子内的键、表面原子间的键、闭壳层之间的 Pauli 排斥）的竞争，相当于两个势能面的竞争：

- 吸附质靠近表面时先感受到 Pauli 排斥，它随距离指数衰减（$\sim \mathrm{e}^{-\zeta r}/r$）；远处是 van der Waals 吸引，原子与平表面之间为 $-C_3/r^3$（区别于两个原子之间的 $-C_6/r^6$，因此物理吸附势与两原子间的 Lennard-Jones 12-6 势形式不同）；
- 化学成键的稳定化与重叠积分的平方成正比，$\sim -\mathrm{e}^{-\zeta r}$，并伴有近乎恒定的电子转移能。

两条势能曲线相交处若高于气相分子的能量，化学吸附就需要越过能垒，物理吸附态是化学吸附的前驱态。这正是 [6.3.20](/6.3.20#sec-20.2.3) 用 Lennard-Jones 势能图描述的**物理吸附**与**化学吸附**的关系。按两条曲线的相对位置有三种情形：先物理吸附、越过能垒转为化学吸附；只有物理吸附；只有（无活化的）化学吸附。原子力显微镜可以直接测量这种转变：用末端吸附 CO 的针尖测量它与 Cu(111) 上 Si、Cu、Fe 单个吸附原子之间的力，对 Si、Cu 只有物理吸附，对 Fe 则发生从物理吸附到化学吸附的转变；van der Waals 力的量级约 $10\,\mathrm{pN}$，化学键力约 $100\,\mathrm{pN}$。

### 20.2.5. 吸附位点的选择

同一分子在表面上可以吸附在顶位、桥位或穴位（[6.2.18](/6.2.18)），前线轨道分析也能说明位点的选择。

**例 20.2.1** 乙川基（ethylidyne，$\ce{CH3C}$≡）在 Pt(111) 上的吸附。C 的价层轨道中，指向表面的 $a_1$（σ 型）与一对简并的 $e$（π 型）参与成键。在顶位，$e$ 只与一个 Pt 原子的 $\mathrm{d}_{xz}$、$\mathrm{d}_{yz}$ 重叠，形成的 Pt–C 反键组合 $e - (xz, yz)$ 仍低于 $\varepsilon_{\mathrm{F}}$、被填充，Pt–C 重叠布居只有 $0.78$；在三重穴位，$e$ 同时与三个 Pt 原子重叠，重叠积分大，把反键组合推到 $\varepsilon_{\mathrm{F}}$ 之上，Pt–C 重叠布居达到 $1.60$。所以乙川基吸附在三重穴位，这与实验一致。

:::

CO 在过渡金属密堆积面上的位点判断则更微妙：σ 给予是方向性的，有利于顶位；$2\pi^*$ 的反馈在桥位、穴位能与更多金属原子重叠，有利于高配位位点。顶位与桥位、穴位的选择取决于 σ 与 π 两种作用的竞争，不同金属、不同覆盖度下结果不同（Pt(111) 上低覆盖度时以顶位为主），近似的电子结构计算常常给错，是检验理论方法的经典问题。

### 20.2.6. 对称性与能带

对称性（相位）匹配同样决定分子–表面相互作用的强弱，但要考虑能带：同一能带中不同 $\boldsymbol{k}$ 的晶体轨道在吸附位点周围的相位分布不同，吸附质轨道与它们的重叠也就不同。以一维链上顶位吸附的 σ 型孤对轨道 n 为例：

- 与 $\mathrm{d}_{z^2}$ 带：n 与正下方原子的 $\mathrm{d}_{z^2}$ 总有重叠；在带底（各原子的 $\mathrm{d}_{z^2}$ 同相）n 的尾部与邻近原子的轨道也同相重叠，相互作用最大；在带顶（相邻原子反相）邻近原子的贡献抵消一部分，相互作用最小；
- 与 $\mathrm{d}_{xz}$ 带：n 与正下方原子的 $\mathrm{d}_{xz}$ 重叠为零（对称性不匹配）；左右两个邻近原子的贡献在两个带边（$k = 0$ 时各原子轨道同号，$k = \pi/a$ 时逐个反号；两种情况下左右两个邻近原子的系数都相同）都因镜面对称而互相抵消，只有在带的中部（左右两个邻近原子的系数反号）不为零。

因此分析分子–表面相互作用时，要判断分子轨道与表面能带的哪个区域相互作用，而不是只看能带的平均能量。

### 20.2.7. Fermi 能级的作用

金属的 Fermi 能级相当于分子的 HOMO 能级，而且因为金属是电子库，它的作用比分子中的 HOMO 更显著。大致上，Fermi 能级越高（功函数越小），越多电子能进入 CO 的 $2\pi^*$ 与相应的成键组合，CO 吸附越强。金属表面上的化学反应也受 Fermi 能级影响，例如表面 $\mathrm{CH}_x$ 片段之间的 C–C 偶联在 Fermi 能级较低的表面上更容易发生：Fermi 能级降低使一部分对 C–C 为反键的表面态失去电子。

## 20.3. 表面吸附的 d 能带理论

### 20.3.1. 引子：为什么金最惰性

金是最"高贵"的金属。Hammer 与 Nørskov（1995）用 $\ce{H2}$ 在表面上的解离吸附表征表面活性：在 Ni、Pt 表面上 $\ce{H2}$ 几乎无能垒地解离，在 Cu 上需要越过能垒，在 Au 上能垒最高、解离吸附是吸热的。对一系列表面，解离能垒与解离吸附的反应能成正比（这是 [6.2.21](/6.2.21) 的 BEP 关系），所以只需考察终态，即 H 原子在表面上的吸附。表面活性（与原子、分子反应的能力）与体相的反应性（形成化合物、合金的倾向）的排序并不相同，下面只讨论前者。

从能级–能级的相互作用推广到能带–能带的相互作用，过渡金属表面与吸附质的相互作用分两部分：

- 吸附质与 sp 能带的作用很强，但 sp 带宽、半满，这部分作用随金属变化不大；
- 吸附质与 d 能带的作用决定了不同金属之间的差别。d 带窄，吸附质能级与 d 带作用后分裂为成键态与反键态：成键能量的降低与反键能量的升高都与 $\lvert H_{ij}\rvert^2$ 成正比，二者的差（反键升高多于成键降低）就是**Pauli 排斥**，文献中也称正交化代价（orthogonalization penalty）。

对 H 原子的吸附，H 1s 与 d 带作用形成的反键态在 Ni、Pt 上基本没有填充，在 Cu、Au 上基本填满。这与 d 带的填充程度有关：固体中 Ni、Pt 的 d 带未填满（约 $\mathrm{d}^9$），Cu、Au 的 d 带全满（$\mathrm{d}^{10}$），相应地反键态的位置相对 $\varepsilon_{\mathrm{F}}$ 一高一低。所以表面活性 Ni、Pt > Cu、Au，这是填充效应。

同为 $\mathrm{d}^{10}$ 的 Cu 与 Au 之间还要考虑耦合矩阵元。反键升高与成键降低之差与 $\lvert H_{ij}\rvert^2$ 成正比，对 H 1s 与金属 d 之间的作用记作 $V_{\mathrm{sd}}^2$。从 3d 到 5d，d 轨道更延展，与 H 1s 的 $V_{\mathrm{sd}}^2$ 更大。在反键态已填满的 Cu、Au 上，$V_{\mathrm{sd}}^2$ 越大排斥越强，所以 Au 比 Cu 更惰性；在反键态空着的 Ni、Pt 上，$V_{\mathrm{sd}}^2$ 增大则主要增强成键，Pt 与 Ni 的活性相近。Au 同时具有填满的 d 带与最大的耦合矩阵元，因此它的表面是所有金属中最惰性的。这一定性分析是 d 能带理论的雏形，下面把它定量化。

### 20.3.2. Newns–Anderson 模型

**定义 20.3.1（Newns–Anderson 模型）** 吸附质的一个价电子能级 $\lvert a\rangle$（能量 $\varepsilon_{\mathrm{a}}$）与金属的连续能带 $\{\lvert k\rangle\}$（能量 $\varepsilon_k$）通过矩阵元 $V_{ak}$ 耦合、忽略电子间相互作用的模型，其 Hamilton 量为

$$
\hat H = \varepsilon_{\mathrm{a}}\lvert a\rangle\langle a\rvert + \sum_k \varepsilon_k \lvert k\rangle\langle k\rvert + \sum_k \big(V_{ak}\lvert a\rangle\langle k\rvert + V_{ak}^*\lvert k\rangle\langle a\rvert\big).
$$

求解这一模型（用 Green 函数，推导从略）得到吸附质能级的投影态密度

$$
\rho_{\mathrm{a}}(E) = \frac{1}{\pi}\,\frac{\Delta(E)}{\big(E - \varepsilon_{\mathrm{a}} - \Lambda(E)\big)^2 + \Delta(E)^2},
\qquad
\Delta(E) = \pi\sum_k \lvert V_{ak}\rvert^2\,\delta(E - \varepsilon_k),
\tag{20.1}
$$
其中化学吸附函数 $\Delta(E)$ 是耦合强度加权的金属态密度，$\Lambda(E) = \frac{1}{\pi}\,\mathcal{P}\!\int \frac{\Delta(E')}{E - E'}\,\mathrm{d}E'$ 是它的 Hilbert 变换（$\mathcal{P}$ 表示主值积分），使能级移动。两个极限：

1. 宽带极限（带宽 $W_k \gg \lvert V_{ak}\rvert$，$\varepsilon_{\mathrm{a}}$ 处于能带中间）：$\Delta$ 近似为常数、$\Lambda \approx 0$，$\rho_{\mathrm{a}}(E)$ 是中心在 $\varepsilon_{\mathrm{a}}$、半宽为 $\Delta$ 的 Lorentz 分布，展宽 $\Delta \propto \lvert V_{ak}\rvert^2$。这就是 **Fermi 黄金规则**给出的能级寿命展宽：吸附质能级上的电子可以跃迁到金属的连续态中。
2. 窄带极限（$W_k \ll \lvert V_{ak}\rvert$）：能带近似为一个能级 $\varepsilon_k$，问题简化为分子–分子的两能级相互作用，形成分裂开的成键态与反键态；能级差较大时 $\Delta E \approx \lvert V_{ak}\rvert^2/(\varepsilon_{\mathrm{a}} - \varepsilon_k)$。

d 能带理论的基本近似是：过渡金属表面成键的规律只由 d 带决定。吸附质与 sp 带的作用接近第一种极限：各过渡金属的 sp 带都宽（离域）且半满，成键能量的降低大致相同，记作 $\Delta E_{\mathrm{s}}$。吸附质与 d 带的作用接近第二种极限：d 带窄（定域），形成成键态与反键态，这部分记作 $\Delta E_{\mathrm{d}}$，它随金属而变。

![Newns–Anderson 模型的数值解（半椭圆形 d 带加上宽 sp 带提供的常数展宽，能量以 Fermi 能级为零点，阴影为占据部分）：(a) 类似 CO 的 5σ 与 2π* 能级与 d 带作用，5σ 在 d 带下方形成成键态、在上方形成部分空着的反键态，2π* 与 d 带作用后有一部分落到 Fermi 能级之下而被填充；(b) 一个吸附质能级（εa = −5 eV）与中心不同的 d 带作用，d 带中心升高时反键态越过 Fermi 能级而变空；(c) d 带对吸附能的贡献（只计杂化能）随 d 带中心升高而增强，耦合矩阵元越大越显著](./plots/newns-anderson.py)

### 20.3.3. d 带中心与 d 带宽度

**定义 20.3.2** 以 $\varepsilon_{\mathrm{F}}$ 为能量零点，金属表面原子 d 带的投影态密度为 $\rho_{\mathrm{d}}(\varepsilon)$。称它的归一化一阶矩

$$
\varepsilon_{\mathrm{d}} = \frac{\int_{-\infty}^{\infty} \varepsilon\,\rho_{\mathrm{d}}(\varepsilon)\,\mathrm{d}\varepsilon}{\int_{-\infty}^{\infty} \rho_{\mathrm{d}}(\varepsilon)\,\mathrm{d}\varepsilon}
$$
为 **d 带中心**，称

$$
W_{\mathrm{d}} = \left(\frac{\int_{-\infty}^{\infty} \varepsilon^2\,\rho_{\mathrm{d}}(\varepsilon)\,\mathrm{d}\varepsilon}{\int_{-\infty}^{\infty} \rho_{\mathrm{d}}(\varepsilon)\,\mathrm{d}\varepsilon} - \varepsilon_{\mathrm{d}}^2\right)^{1/2}
$$
为 d 带宽度。

$W_{\mathrm{d}}^2$ 是归一化二阶矩减去一阶矩的平方，即以 $\varepsilon_{\mathrm{d}}$ 为中心的二阶中心矩（与方差的关系 $\operatorname{Var}(X) = \mathbb{E}[X^2] - (\mathbb{E}X)^2$ 相同）：$W_{\mathrm{d}}$ 描述 d 带围绕其中心的展宽。半宽为 $w$ 的半椭圆形 d 带的 $W_{\mathrm{d}} = w/2$。

几种金属密堆积表面的 d 带中心（DFT 计算，Ruban 等，1997）：

| 3d | $\varepsilon_{\mathrm{d}}/\mathrm{eV}$ | 4d | $\varepsilon_{\mathrm{d}}/\mathrm{eV}$ | 5d | $\varepsilon_{\mathrm{d}}/\mathrm{eV}$ |
|---|---|---|---|---|---|
| Ni | $-1.29$ | Pd | $-1.83$ | Pt | $-2.25$ |
| Cu | $-2.67$ | Ag | $-4.30$ | Au | $-3.56$ |

### 20.3.4. d 带中心与成键强度

用 Newns–Anderson 模型计算 O 2p 与 Pd d 带的作用：d 带用半椭圆近似，保持 d 带的占据分数（$f = 0.9$）与 $V_{\mathrm{pd}}$ 不变，只改变 $\varepsilon_{\mathrm{d}}$（$W_{\mathrm{d}}$ 随之改变）。结果是相互作用 $\Delta E$ 随 $\varepsilon_{\mathrm{d}}$ 升高而增强。这与分子–分子体系的预期正好相反：对两个离散能级，二阶微扰给出 $\Delta E \sim -(1-f)V_{\mathrm{pd}}^2/(\varepsilon_{\mathrm{d}} - \varepsilon_{\mathrm{p}})$，$\varepsilon_{\mathrm{d}}$ 升高、远离 $\varepsilon_{\mathrm{p}}$，作用应当减弱。原因在于表面成键的特点（20.2.2）：成键态主要由吸附质能级组成（定域），反键态主要由 d 带组成、形状与 d 带的态密度相似，位于 d 带上沿附近。$\varepsilon_{\mathrm{d}}$ 升高，把越来越多的反键态推到 $\varepsilon_{\mathrm{F}}$ 之上变空，成键增强。所以 d 带的占据分数 $f$ 不能完整描述吸附，$\varepsilon_{\mathrm{d}}$ 是更好的描述量。

同样的图像解释了 O 原子在过渡金属表面上的吸附规律：同一周期从左到右，d 带中心下降，反键态逐渐落到 $\varepsilon_{\mathrm{F}}$ 之下被填充，成键减弱。每个周期（3d、4d、5d）的 $\varepsilon_{\mathrm{d}}$ 都单调变化，与 O 吸附能的变化很好地关联。这一关联来自 $\varepsilon_{\mathrm{d}}$ 的位置与反键态位置之间的关联；反键态通常在 d 带上沿附近，所以 d 带宽度也有影响。Newns–Anderson 模型的计算表明，成键对 $W_{\mathrm{d}}$ 的依赖远小于对 $\varepsilon_{\mathrm{d}}$ 的依赖，但用近似的 d 带上沿 $\varepsilon_{\mathrm{d}} + W_{\mathrm{d}}/2$ 代替 $\varepsilon_{\mathrm{d}}$，与吸附能的线性关联确实更好。

### 20.3.5. 同族规律与 d 能带理论

$\varepsilon_{\mathrm{d}}$ 不能准确描述同族金属的规律。例如 O 的吸附强度为 Cu > Ag > Au，而 $\varepsilon_{\mathrm{d}}$ 的顺序是 Cu > Au > Ag。同族的规律来自 Pauli 排斥（正交化代价）：

$$
\Delta E_{\mathrm{d}}^{\mathrm{orth}} \propto V_{a\mathrm{d}}^2 ,
$$
从 3d 到 5d，$V_{a\mathrm{d}}^2$ 增大，排斥增强（与 20.3.1 中 Au 比 Cu 惰性的道理相同）。

**定义 20.3.3（d 能带理论）** 把过渡金属表面上的化学吸附能分解为

$$
\Delta E = \Delta E_{\mathrm{s}} + \Delta E_{\mathrm{d}}, \qquad \Delta E_{\mathrm{d}} = \Delta E_{\mathrm{d}}^{\mathrm{hyb}} + \Delta E_{\mathrm{d}}^{\mathrm{orth}},
\tag{20.2}
$$
认为 $\Delta E_{\mathrm{s}}$ 随金属变化不大、不同金属之间的差别只来自 $\Delta E_{\mathrm{d}}$，并用 d 带中心 $\varepsilon_{\mathrm{d}}$ 与耦合矩阵元 $V_{a\mathrm{d}}^2$ 描述 $\Delta E_{\mathrm{d}}$（杂化项 $\Delta E_{\mathrm{d}}^{\mathrm{hyb}}$ 主要由 $\varepsilon_{\mathrm{d}}$ 决定，正交化项 $\Delta E_{\mathrm{d}}^{\mathrm{orth}} \propto V_{a\mathrm{d}}^2$）的理论，称为 Hammer–Nørskov 的 **d 能带理论**。

### 20.3.6. 实验佐证

X 射线发射谱（XES）探测占据态，X 射线吸收谱（XAS）探测空态，二者投影到吸附原子上，可以直接看到吸附质–金属的成键态与反键态。以 N 原子吸附在 Ni(100) 与 Cu(100) 上为例：两种表面上都观察到成键态与反键态；Cu 的 $\varepsilon_{\mathrm{d}}$ 低于 Ni，反键态几乎全部填满，所以在探测空态的 XAS 中信号很弱。这佐证了 d 能带理论的定性化学图像。

## 20.4. d 带中心的调控

### 20.4.1. 二阶矩与配位

对同一吸附质在同一种过渡金属的一系列表面（在结构上引入微扰）上的吸附，$\varepsilon_{\mathrm{a}}$ 与 $V_{a\mathrm{d}}$ 近似不变，调控 $\varepsilon_{\mathrm{d}}$ 就能系统地调控吸附强度。这在多相催化剂设计中有重要意义（[6.2.21](/6.2.21)）。

这里 d 带的填充是固定的，$\varepsilon_{\mathrm{d}}$ 可以通过 $W_{\mathrm{d}}$ 来调控：对填充超过一半的 d 带（后过渡金属），若 d 带变窄而中心不动，$\varepsilon_{\mathrm{F}}$ 以下的态就会增多；为保持电子数不变（Fermi 能级由整块金属固定），d 带中心必须上移。所以 d 带变窄，$\varepsilon_{\mathrm{d}}$ 升高；d 带变宽，$\varepsilon_{\mathrm{d}}$ 降低。$W_{\mathrm{d}}$ 又由近邻配位决定：

**命题 20.4.1** 在**紧束缚模型**中取原子 $i$ 的在位能为零点，原子 $i$ 的局域态密度的二阶矩为

$$
\mu_2^{(i)} = \langle i\rvert \hat H^2 \lvert i\rangle = \sum_j \lvert H_{ij}\rvert^2 ;
$$
若原子 $i$ 有 $Z$ 个等价的近邻、与每个近邻的跃迁积分都是 $\beta$，则 $\mu_2^{(i)} = Z\beta^2$。

**证明** 插入完备性关系 $\sum_j \lvert j\rangle\langle j\rvert = 1$，得 $\langle i\rvert\hat H^2\lvert i\rangle = \sum_j \langle i\rvert\hat H\lvert j\rangle\langle j\rvert\hat H\lvert i\rangle = \sum_j\lvert H_{ij}\rvert^2$；在最近邻近似下只有 $Z$ 个近邻的 $H_{ij} = \beta$ 不为零（$H_{ii} = 0$）。另一方面，用 $\hat H$ 的本征态展开，$\langle i\rvert\hat H^2\lvert i\rangle = \sum_n E_n^2\lvert\langle i\vert n\rangle\rvert^2 = \int E^2\rho_i(E)\,\mathrm{d}E$，正是局域态密度的二阶矩。$\square$

对 d 带，以 d 带中心为零点即得

$$
W_{\mathrm{d}}^2 \propto Z\,V_{\mathrm{dd}}^2 ,
\tag{20.3}
$$
可以调控的因素有两个：近邻配位数 $Z$ 与近邻之间的耦合矩阵元 $V_{\mathrm{dd}}$。

### 20.4.2. 晶面调控

改变晶面就改变了表面原子的**配位数** $Z$（fcc 金属体相 $Z = 12$；(111) 面的表面原子 $Z = 9$，(100) 面 $Z = 8$，(110) 面最外层原子 $Z = 7$，台阶边缘与扭折处更低）。$Z$ 越小，$W_{\mathrm{d}}$ 越窄，$\varepsilon_{\mathrm{d}}$ 越高，吸附越强。这解释了为什么台阶、扭折等低配位位点通常吸附更强、活性更高。

**例 20.4.1** 由式 (20.3)，fcc(111) 表面原子的 d 带宽度约为体相的 $\sqrt{9/12} \approx 0.87$ 倍；(110) 面最外层原子约为 $\sqrt{7/12} \approx 0.76$ 倍。所以同一金属上吸附强度的顺序通常是 (111) < (100) < (110) < 台阶。

:::

### 20.4.3. 应变调控

应变直接改变近邻原子间的距离 $d$，而 $V_{\mathrm{dd}} \propto S_{\mathrm{dd}} \propto \mathrm{e}^{-\zeta d}$，所以

$$
\text{拉伸应变：}\ d\uparrow\ \Rightarrow\ V_{\mathrm{dd}}\downarrow\ \Rightarrow\ W_{\mathrm{d}}\downarrow\ \Rightarrow\ \varepsilon_{\mathrm{d}}\uparrow\ \Rightarrow\ \text{吸附增强};
$$
压缩应变的效果相反。例如在 Ru(0001) 上，拉伸应变使 O 与 CO 的吸附增强、CO 解离的能垒降低，压缩应变则相反（Mavrikakis、Hammer 与 Nørskov，1998）。应变也用来优化电催化剂：氧还原反应的关键中间体 *OH 在 Pt 上的吸附略强于最优值，对 Pt 施加压缩应变使 $\varepsilon_{\mathrm{d}}$ 下降、*OH 的吸附减弱，活性提高（[6.2.21](/6.2.21)）。

### 20.4.4. 近表面合金

在表面或次表面引入另一种金属，形成近表面合金（near-surface alloy），也能调控 $V_{\mathrm{dd}} \to W_{\mathrm{d}} \to \varepsilon_{\mathrm{d}}$，还能减少贵金属的用量，曾被广泛用于调控氧还原反应的催化剂。常见两类：

1. 次表面合金：例如在 Pt(111) 的次表面引入一层 3d 过渡金属原子（Fe、Co、Ni 等），表层仍是 Pt。表层 Pt 的 d 带因与次表面的 3d 原子耦合而展宽，$\varepsilon_{\mathrm{d}}$ 下降，H、O 的吸附减弱。
2. 覆盖层（overlayer）：在主体金属表面上沉积一个原子层的客体金属。例如 Pd 单层在不同主体金属上的 $\varepsilon_{\mathrm{d}}$ 随主体而变，实验测得的氢脱附电势也随之变化：$\varepsilon_{\mathrm{d}}$ 越低，H 的吸附越弱。

分析这些体系时要区分两种来源：几何效应（晶格失配带来的应变，改变近邻距离）与配体效应（不同金属近邻之间的电子耦合，改变 $V_{\mathrm{dd}}$ 与电荷分布）。二者常同时存在，都通过 $\varepsilon_{\mathrm{d}}$ 起作用。

## 小结

| 主题 | 要点 |
|---|---|
| 分析工具 | 投影态密度（定义 20.1.1）给出能带中各轨道的组分；COOP（定义 20.1.2）的正、负区分成键与反键，积分到 $\varepsilon_{\mathrm{F}}$ 得到重叠布居 |
| 四类作用 | 占据–空：成键；占据–占据：分子间净排斥；空–空：无作用 |
| 表面的特点 | 金属是电子库，Fermi 能级几乎不变：占据–占据作用的反键态高于 $\varepsilon_{\mathrm{F}}$ 时变空、空–空作用的成键态低于 $\varepsilon_{\mathrm{F}}$ 时被填充，二者都可以成键 |
| CO/Ni(100) | $5\sigma$–$\mathrm{d}_{z^2}$（③型）与 $2\pi^*$–$\mathrm{d}_{xz,yz}$（反馈）；C–O 键削弱；表面金属–金属键也被削弱（折衷），可导致重构与吸附能垒 |
| 位点与 Fermi 能级 | 重叠大的位点把反键态推到 $\varepsilon_{\mathrm{F}}$ 之上（例 20.2.1）；CO 的位点取决于 σ 与 π 的竞争；Fermi 能级越高，CO 吸附越强 |
| Newns–Anderson 模型 | 式 (20.1)；宽带极限为 Lorentz 展宽（$\propto V^2$），窄带极限为两能级成键与反键 |
| d 能带理论 | 式 (20.2)：$\Delta E_{\mathrm{s}}$ 近似不变；$\varepsilon_{\mathrm{d}}$ 越高，反键态越空，吸附越强（与分子–分子的趋势相反）；同族规律由 $V_{a\mathrm{d}}^2$ 的 Pauli 排斥决定；Au 最惰性：d 带全满且 $V^2$ 最大 |
| 调控 $\varepsilon_{\mathrm{d}}$ | $W_{\mathrm{d}}^2 \propto ZV_{\mathrm{dd}}^2$（命题 20.4.1）；配位数低、拉伸应变 → d 带窄 → $\varepsilon_{\mathrm{d}}$ 高 → 吸附强；近表面合金兼有几何效应与配体效应 |

## 思考题

1. 两个闭壳层分子之间为什么是净排斥？为什么同样的占据–占据作用在金属表面上可以成键？

   **答** 计入重叠积分 $S$ 时，两个能级相互作用形成的反键轨道的升高多于成键轨道的降低（[6.2.8](/6.2.8) 中 $E_\pm$ 的分母为 $1 \pm S$）。两个轨道都填满时，四个电子同时占据成键与反键轨道，净能量升高，这就是 Pauli 排斥。在金属表面上，若反键组合被推到 Fermi 能级之上，它的电子流入金属的 Fermi 海，而金属作为电子库的 Fermi 能级几乎不变；剩下填满的成键组合使体系净稳定，形成化学键。

2. CO 吸附在 Ni 表面后 C–O 伸缩振动频率降低，用本章的轨道分析解释。若在表面上预吸附碱金属（降低功函数），频率会怎样变化？

   **答** 吸附后 $2\pi^*$（C–O 反键）从金属的 $\mathrm{d}_{xz}$、$\mathrm{d}_{yz}$ 得到电子，$5\sigma$（略有 C–O 成键性质）失去电子，C–O 重叠布居从 $1.21$ 降到 $1.04$，键削弱、力常数减小，振动频率降低。碱金属使功函数降低，相当于提高 Fermi 能级，更多电子进入 $2\pi^*$，C–O 键进一步削弱，频率进一步降低，同时金属–C 键增强（20.2.7）。

3. 为什么用 d 带中心 $\varepsilon_{\mathrm{d}}$ 比用 d 带的填充分数 $f$ 更能描述过渡金属表面的吸附强度？$\varepsilon_{\mathrm{d}}$ 又不能解释什么？

   **答** 吸附质与 d 带作用形成的反键态位于 d 带上沿附近，它相对于 $\varepsilon_{\mathrm{F}}$ 的位置决定反键态有多少被填充；这个位置由 d 带相对于 $\varepsilon_{\mathrm{F}}$ 的能量决定，用 $\varepsilon_{\mathrm{d}}$ 描述最直接。$f$ 相同时 $\varepsilon_{\mathrm{d}}$ 仍可以不同（如晶面、应变改变 $W_{\mathrm{d}}$ 时），而 Newns–Anderson 的计算表明吸附强度随 $\varepsilon_{\mathrm{d}}$ 系统地变化。$\varepsilon_{\mathrm{d}}$ 不能解释同族金属的差别（O 的吸附 Cu > Ag > Au，而 $\varepsilon_{\mathrm{d}}$ 的顺序是 Cu > Au > Ag），这要用正交化项 $\Delta E_{\mathrm{d}}^{\mathrm{orth}} \propto V_{a\mathrm{d}}^2$ 来解释。

4. 预测：在 Au(111) 上外延生长一个原子层的 Pt（Pt 的晶格常数比 Au 小约 4%），表层 Pt 对 H 的吸附比 Pt(111) 强还是弱？说明理由与可能的复杂因素。

   **答** 外延的 Pt 层被迫采用 Au 较大的面内晶格常数，受到拉伸应变：近邻距离增大，$V_{\mathrm{dd}}$ 减小，$W_{\mathrm{d}}$ 变窄，$\varepsilon_{\mathrm{d}}$ 升高，按 d 能带理论 H 的吸附增强（几何效应）。复杂因素：Pt 与下面 Au 的电子耦合（配体效应）也会改变 $\varepsilon_{\mathrm{d}}$；单层 Pt 是否保持赝晶生长、是否与 Au 互混（Au 的表面能更低，倾向于偏析到表面）都会影响实际结果。

5. 用命题 20.4.1 估计：一个 fcc 金属纳米颗粒的顶角原子（$Z = 3$ 至 $6$，取 $Z = 6$）的 d 带宽度是体相的多少？据此判断小颗粒的活性。

   **答** $W_{\mathrm{d}} \propto \sqrt{Z}$，$\sqrt{6/12} \approx 0.71$，约为体相的七成。d 带变窄、$\varepsilon_{\mathrm{d}}$ 升高，顶角与边缘原子吸附更强。对吸附太弱的体系（如 Au），减小颗粒尺寸、增加低配位原子能提高活性，这是纳米金能催化 CO 氧化的原因之一；对吸附已经偏强的体系，低配位位点反而可能被中间体占据而失活（[6.2.21](/6.2.21) 的 Sabatier 分析）。
