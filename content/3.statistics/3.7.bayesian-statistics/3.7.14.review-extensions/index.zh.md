---
title: 回顾与拓展
description: 课程地图（建模、解析与模拟推断、渐近理论、模型检验与比较）以及学习新算法的流程；然后是几项拓展：辅助变量方法与切片抽样、哈密顿蒙特卡洛、近似贝叶斯计算（拒绝 ABC、容忍度、摘要统计量、ABC-MCMC、序贯 ABC），以及建立在 Dirichlet 过程之上的贝叶斯非参数模型（折棍构造、中餐馆过程、Dirichlet 过程混合模型及其 Gibbs 抽样器）。
source_hash: 00aef544c5cc
---

最后一章既回顾全课，也向前展望。第一节是一张简明的课程地图：前面十三章的每一个贝叶斯分析都由同样的三个阶段组成（写出模型、计算后验、检验和比较模型），地图把每种方法放进它所属的阶段，并链接到讲述它的章节。这一节还提出一套固定的提问顺序，用来学习任何新算法。其余各节把这套顺序用于四项拓展，每一项都消除前述方法的一个局限。[3.7.10](/3.7.10) 的 **Metropolis–Hastings 算法**与 **Gibbs 抽样**靠局部的随机步移动；辅助变量（§14.2）可以简化移动，或让链逃离局部众数；哈密顿蒙特卡洛（Hamiltonian Monte Carlo）方法（§14.3）利用对数后验的梯度做长距离、有方向的移动。所有这些抽样器都需要似然；近似贝叶斯计算（approximate Bayesian computation）方法（§14.4）只要求能从模型中模拟数据。最后，此前的模型都只有固定的有限个参数；贝叶斯非参数（Bayesian nonparametrics）模型（§14.5）允许参数个数随数据增长，这里通过 Dirichlet 过程及其在聚类中的应用来实现。全部抽样器背后的 Markov 链理论见 [3.5.9](/3.5.9) 和 [3.7.11](/3.7.11)，此处不再重复。

## 14.1. 课程回顾

### 14.1.1. 基本框架

贝叶斯分析建立在一个公式之上：$p(\theta\mid y)\propto p(y\mid\theta)\,p(\theta)$。输入先验和抽样分布，输出后验，每个问题都由后验或由它导出的预测来回答。课程按这一框架分三个阶段展开。

| 阶段 | 组成部分 | 方法 | 章节 |
|---|---|---|---|
| 基础 | 概率的解释、Bayes 公式、频率学派与贝叶斯学派的范式 | 把参数视为随机变量；后验摘要与区间 | [3.7.1](/3.7.1) |
| 建模：抽样分布 | 独立同分布的 $y$，单个参数 | 二项、Poisson、正态均值或方差 | [3.7.1](/3.7.1), [3.7.2](/3.7.2) |
| | 独立同分布的 $y$，多个参数 | 冗余参数、多项–Dirichlet、正态与多元正态 | [3.7.3](/3.7.3) |
| | 来自不同来源（组）的 $y$ | **可交换性**、层次模型、部分合并 | [3.7.6](/3.7.6) |
| | 数据对 $(x,y)$ | 线性回归、收缩先验、g 先验 | [3.7.12](/3.7.12) |
| | 分组的数据对 $(x,y)$ | 层次线性模型 | [3.7.13](/3.7.13) |
| | 参考资料 | 分布族、参数化、共轭对 | [3.7.4](/3.7.4) |
| 建模：先验 | 有信息、共轭（先验即额外的数据） | **共轭先验** | [3.7.1](/3.7.1), [3.7.2](/3.7.2) |
| | 无信息 | 平坦先验、**Jeffreys 先验**、**参考先验**、枢轴量 | [3.7.2](/3.7.2) |
| | 弱信息；超参数上的先验 | **超先验**、尺度参数的半 Cauchy 先验 | [3.7.6](/3.7.6), [3.7.10](/3.7.10) |
| 推断：解析 | 闭式的后验与预测分布 | 共轭更新、边缘化 | [3.7.1](/3.7.1)–[3.7.3](/3.7.3) |
| 推断：模拟 | 直接抽取独立同分布样本 | 组合抽样、**格点抽样** | [3.7.5](/3.7.5) |
| | 经提议分布抽取独立同分布样本 | **逆变换法**、**拒绝抽样**、**重要性抽样** | [3.7.9](/3.7.9) |
| | Markov 链 Monte Carlo | Metropolis–Hastings、Gibbs、收敛诊断 | [3.7.10](/3.7.10), [3.7.11](/3.7.11) |
| | 基于梯度的 MCMC；似然难以处理 | 哈密顿蒙特卡洛；近似贝叶斯计算 | §14.3, §14.4 |
| 推断：辅助工具 | 大样本 | **正态近似**、相合性、Bernstein–von Mises | [3.7.5](/3.7.5) |
| 模型检验 | 模型拟合得好吗？ | **后验预测检验**、检验量、图形检查 | [3.7.7](/3.7.7) |
| 模型比较 | 预测 | AIC、DIC、WAIC、交叉验证 | [3.7.8](/3.7.8) |
| | 选择 | BIC、贝叶斯因子 | [3.7.8](/3.7.8), [3.7.12](/3.7.12) |

有两条线索贯穿各个阶段。其一是与频率学派推断的比较：它出现在基础部分（[3.7.1](/3.7.1)），出现在正态模型和线性模型中无信息贝叶斯答案与经典答案的数值一致性（[3.7.3](/3.7.3)、[3.7.12](/3.7.12)）中，也出现在渐近理论中，那里后验集中在最大似然估计附近（[3.7.5](/3.7.5)）。其二是层次化的思想（把相关的参数看作来自同一总体的抽样，使各组相互借力）：它从 [3.7.6](/3.7.6) 的老鼠肿瘤和八所学校，经由**经验 Bayes** 与 James–Stein 估计量（[3.7.5](/3.7.5)），一直延伸到 [3.7.12](/3.7.12) 和 [3.7.13](/3.7.13) 的收缩先验与层次回归；§14.5 的 Dirichlet 过程混合模型是又一个例子。

### 14.1.2. 学习算法的流程

新方法不断出现，一套固定的问题有助于快速理解每一种方法。前四个问题属于总体层面，那里的一切都是关于概率分布的陈述；后两个问题属于样本层面，算法在那里面对有限的数据。

1. 动机：该算法消除了现有方法的哪个局限？
2. 步骤：究竟计算什么、按什么顺序计算？
3. 直觉：为什么这些步骤能得到我们想要的结果？
4. 理论支撑：在什么条件下输出是正确的（对抽样器而言：哪个分布是平稳分布，链是否收敛）？
5. 应用：它在示例问题上表现如何？
6. 讨论：效率、调参、所需的样本量或迭代次数、失效情形。

例如对 Metropolis–Hastings 算法（[3.7.10](/3.7.10)），动机是缺乏好的全局提议，步骤是提议与接受，理论支撑是**细致平衡条件**（[3.5.9](/3.5.9)），讨论则涉及**最优尺度**和**有效样本量**。下面的几项拓展按这一顺序介绍。

## 14.2. 辅助变量：切片抽样

### 14.2.1. 辅助变量方法

[3.7.10](/3.7.10) 的基本 MCMC 方案有两个典型弱点：一是随机游走行为，它使收敛缓慢；二是局部陷阱问题，即链长时间停留在多峰后验的某个众数附近。一类常用的补救办法是辅助变量方法（auxiliary-variable methods）：用一个在模型中没有实际含义的变量 $u$ 扩大参数空间，构造一个联合分布 $p(\theta,u\mid y)$，使其关于 $\theta$ 的边缘分布恰为后验，然后在 $(\theta,u)$ 上运行 Markov 链，只保留 $\theta$ 的抽样。$u$ 选得好，可以使各个全条件分布变得简单，或者把原链无法跨越的众数连接起来。

这方面的例子有模拟回火和并行回火（**复制交换**），其中辅助变量是温度指标：高温下压平了的目标 $p(\theta\mid y)^{1/T}$ 容易探索，温度之间的移动把链带过低概率区域；相关的优化方法**模拟退火**则确定性地降低温度。混合模型（§14.5）的**隐变量**，以及贝叶斯 Lasso（[3.7.12](/3.7.12)）的尺度混合变量，都是辅助变量，它们使每个全条件分布成为标准分布。最简单的例子是切片抽样。

### 14.2.2. 切片抽样器

对标量参数，把后验密度写成一条竖直线段的长度：

$$
p(\theta\mid y)=\int_0^{p(\theta\mid y)}\mathrm{d}u .
$$
于是，当 $(\theta,U)$ 在密度图像下方的区域 $\{(\theta,u)\colon0<u<p(\theta\mid y)\}$ 上均匀分布时，$p(\theta\mid y)$ 就是 $\theta$ 的边缘密度。因此，从这一区域均匀抽样再丢弃 $u$，就是从后验中抽样；而该区域上的 Gibbs 抽样有两个均匀的全条件分布。

**算法 14.2.1（切片抽样）** 给定 $\theta^{(t-1)}$：

1. 抽取 $u^{(t)}\mid\theta^{(t-1)},y\sim\mathrm{U}\big(0,\,p(\theta^{(t-1)}\mid y)\big)$；
2. 从切片（slice）$S(u^{(t)})=\{\theta\colon p(\theta\mid y)>u^{(t)}\}$ 上均匀抽取 $\theta^{(t)}\mid u^{(t)},y$。

该算法是针对图像下方区域上均匀分布的两分量 **Gibbs 抽样**，因此这个均匀分布是平稳的（[3.7.10](/3.7.10)，§10.4）。由于只有区域本身起作用，未归一化后验 $q(\theta\mid y)$ 可以代替 $p(\theta\mid y)$：$q$ 下方的区域是按比例缩放的副本，$\theta$ 的边缘分布相同。切片抽样由 Neal（2003，*Annals of Statistics*）系统发展，他还给出了 §14.2.4 的实用步骤。它的吸引力在于没有需要调节的提议尺度，能自动适应密度的局部宽度，并且只要切片宽就能做大幅移动。

### 14.2.3. 例：指数分布

**例 14.2.1** 设 $\theta\mid y\sim\mathrm{Exp}(1)$，即对 $\theta>0$ 有 $p(\theta\mid y)=\mathrm{e}^{-\theta}$。对 $0<u<1$，

$$
S(u)=\{\theta>0\colon\mathrm{e}^{-\theta}>u\}=(0,\,-\log u),
$$
所以两步都有显式表达：$u^{(t)}\sim\mathrm{U}(0,\mathrm{e}^{-\theta^{(t-1)}})$，然后 $\theta^{(t)}\sim\mathrm{U}(0,-\log u^{(t)})$。较小的 $u$（当 $\theta^{(t-1)}$ 接近 $0$ 时很可能出现）给出长切片，允许向尾部远跳；尾部的抽样点相对于其密度给出较大的 $u$ 和短切片，把链拉回来。

![Exp(1) 目标的切片抽样。左：一次更新；从当前的 θ 在密度下方均匀抽取高度 u，下一个 θ 在切片 (0, -log u) 上均匀分布。右：5000 个连续抽样的直方图与 Exp(1) 密度。](./plots/slice_exponential.py)

### 14.2.4. 实践中如何找到切片

通常切片无法算出：对多峰密度，它是若干区间的并，区间端点是非线性方程的解。Neal 的步骤只用密度的函数值，先找出一个包含当前点 $\theta_0$ 周围（大部分）切片的区间 $I$，再从 $I\cap S(u)$ 中抽样。

- 逐步外扩与收缩（stepping out and shrinkage）。在 $\theta_0$ 周围以均匀随机的位置放置一个宽度为 $w$ 的区间。在两侧以步长 $w$ 向外扩展，直到两端都落在切片之外（或达到最大步数）。然后从区间中均匀抽取 $\theta_1$；若 $\theta_1$ 在切片之外，就把位于 $\theta_1$ 一侧的端点移到 $\theta_1$ 以收缩区间，再次抽取，直到找到切片内的点。
- 倍增（doubling）。不逐步外扩，而是反复把区间长度加倍，每次在随机选定的一侧扩展当前长度，直到两端都落在切片之外。这样能更快找到宽的切片，但从新点出发未必总能生成同一个区间；需要额外的接受检验来拒绝这样的点，以保证可逆性。

两种步骤中，收缩都保证经过有限次密度计算后找到一个点，且该更新使区域上的均匀分布保持不变。当切片由若干区间组成时，区间 $I$ 在一次更新中可能只覆盖其中一部分，但只要各缺口以正概率被跨越，链仍能经过多次迭代在众数之间移动。对向量参数，像 Gibbs 抽样那样每次对一个坐标做标量更新。

## 14.3. 哈密顿蒙特卡洛

### 14.3.1. 动机

Gibbs 抽样和**随机游走 Metropolis 算法**靠局部的、无方向的步子探索后验。在高维情形或沿着狭窄、强相关的山脊，步子必须很小才能被接受，链走过的距离只与迭代次数的平方根成正比。哈密顿蒙特卡洛（HMC）借助物理系统的确定性模拟来引导提议：一个粒子在高度为 $-\log p(\theta\mid y)$ 的曲面上运动，滑向高密度区域，再爬上另一侧，在总能量守恒的同时一次提议就走很远。该方法由 Duane、Kennedy、Pendleton 与 Roweth（1987）在格点场论中提出，名为混合蒙特卡洛（hybrid Monte Carlo），因为它结合了 MCMC 与确定性模拟；Neal 把它引入了统计学。

HMC 为每个参数 $\theta_j$ 引入一个动量变量 $\phi_j$，并从联合密度

$$
p(\theta,\phi\mid y)=p(\theta\mid y)\,p(\phi),\qquad\phi\sim\mathcal{N}_d(\boldsymbol{0},M),
$$
中抽样，其中质量矩阵（mass matrix）$M$ 通常取对角阵。动量是 §14.2 意义下的辅助变量：它与 $\theta$ 独立，最后丢弃。在物理图像中，负对数联合密度就是总能量，即**哈密顿量**

$$
H(\theta,\phi)=U(\theta)+K(\phi),\qquad U(\theta)=-\log p(\theta\mid y),\qquad K(\phi)=\tfrac12\phi^{\mathsf T}M^{-1}\phi,\tag{14.1}
$$
它是势能与动能之和；Hamilton 方程 $\frac{\mathrm{d}\theta}{\mathrm{d}t}=M^{-1}\phi$、$\frac{\mathrm{d}\phi}{\mathrm{d}t}=\nabla_\theta\log p(\theta\mid y)$ 使 $(\theta,\phi)$ 沿 $H$ 的等值线运动，也就是沿 $p(\theta,\phi\mid y)$ 的等值线运动。

### 14.3.2. 算法

**算法 14.3.1（哈密顿蒙特卡洛）** 给定当前抽样 $\theta^{(t-1)}$、步长 $\varepsilon$、步数 $L$ 和质量矩阵 $M$：

1. 抽取动量 $\phi^{(t-1)}\sim\mathcal{N}_d(\boldsymbol{0},M)$；
2. 从 $(\theta,\phi)=(\theta^{(t-1)},\phi^{(t-1)})$ 出发，做 $L$ 步蛙跳积分（leapfrog integrator），每一步由
   $$
   \phi\leftarrow\phi+\tfrac12\varepsilon\,\nabla_\theta\log p(\theta\mid y),\qquad\theta\leftarrow\theta+\varepsilon M^{-1}\phi,\qquad\phi\leftarrow\phi+\tfrac12\varepsilon\,\nabla_\theta\log p(\theta\mid y),
   $$
   组成，结果记为 $(\theta^*,\phi^*)$；
3. 以概率 $\min\{1,r\}$ 接受 $\theta^{(t)}=\theta^*$，其中
   $$
   r=\frac{p(\theta^*\mid y)\,p(\phi^*)}{p(\theta^{(t-1)}\mid y)\,p(\phi^{(t-1)})}=\exp\big(H(\theta^{(t-1)},\phi^{(t-1)})-H(\theta^*,\phi^*)\big);\tag{14.2}
   $$
   否则令 $\theta^{(t)}=\theta^{(t-1)}$。

与 [3.7.10](/3.7.10) 一样，只需要未归一化后验及其梯度，计算在对数尺度上进行。在蛙跳步中，动量先被梯度（指向密度上升方向）推半步；然后位置沿动量方向走一整步；最后动量再接受后半步推动。相邻的两个动量半步可以合并，因此 $L$ 个蛙跳步只需 $L$ 次梯度计算。

### 14.3.3. 为什么有效

给定 $(\theta^{(t-1)},\phi^{(t-1)})$ 时，第 2 步的提议是确定性的，因此带提议密度的通常 Metropolis–Hastings 比值不能直接套用。蛙跳映射 $\Psi$ 的两个性质使简单的比值 (14.2) 成立。

**命题 14.3.1** 蛙跳映射 $\Psi\colon(\theta,\phi)\mapsto(\theta^*,\phi^*)$（任意步数）满足

1. 保体积：其 Jacobi 行列式等于 $1$；
2. 可逆：若 $\Psi(\theta,\phi)=(\theta^*,\phi^*)$，则 $\Psi(\theta^*,-\phi^*)=(\theta,-\phi)$。

**证明** 三个子步中的每一个都是剪切变换：它改变一组变量，改变量只依赖另一组变量，即 $(\theta,\phi)\mapsto(\theta,\phi+g(\theta))$ 或 $(\theta,\phi)\mapsto(\theta+h(\phi),\phi)$。其 Jacobi 矩阵是对角块为单位阵的分块三角阵，行列式为 $1$，这类映射的复合行列式仍为 $1$。对可逆性，从 $(\theta^*,-\phi^*)$ 出发时，动量的第一个半步抵消正向过程的最后一个半步（符号相反），位置步抵消正向的位置步，依此类推；由归纳法，从 $(\theta^*,-\phi^*)$ 出发的 $L$ 步终止于 $(\theta,-\phi)$。$\square$

考虑提议"施加 $\Psi$，再将动量取反"。由可逆性，它是一个对合（施加两次回到起点）；由保体积性，它把集合映到体积相同的集合。带这种确定性对合提议的 Metropolis–Hastings 步，当以概率 $\min\{1,p(\theta^*,-\phi^*\mid y)/p(\theta,\phi\mid y)\}$ 接受时，关于 $p(\theta,\phi\mid y)$ 满足细致平衡。由于 $p(\phi)$ 对称，$p(\theta^*,-\phi^*\mid y)=p(\theta^*\mid y)p(\phi^*)$，这就是 (14.2)；动量取反不必实际执行，因为动量在第 1 步会重新抽取。第 1 步本身是对 $\phi$ 按其条件分布做的 Gibbs 更新。两步都使 $p(\theta,\phi\mid y)$ 保持不变，因此它的 $\theta$ 边缘分布即后验是平稳分布。

接受概率很高，因为精确的哈密顿动力学保持 $H$ 守恒：沿精确轨迹 $r=1$。蛙跳积分器并不精确保持 $H$，但其能量误差为 $\varepsilon^2$ 阶，并且由于上述两个性质，在长轨迹上不会系统性漂移。接受–拒绝步骤校正这一离散化误差，所以该方法对任意 $\varepsilon$ 都是精确的；$\varepsilon$ 只影响效率。

### 14.3.4. 调参与实践

需要调节的参数是 $\varepsilon$、$L$ 和 $M$。

- 质量矩阵。动量使 $\theta$ 以速度 $M^{-1}\phi\sim\mathcal{N}(\boldsymbol{0},M^{-1})$ 运动，所以当 $M^{-1}$ 接近后验协方差，即 $M\approx\operatorname{Var}(\theta\mid y)^{-1}$ 时，移动的尺度是合适的；常见做法是取对角的 $M$，对角元为后验方差的倒数（在预热阶段估计）。这类似于在随机游走 Metropolis 算法中使提议协方差与后验相匹配（[3.7.10](/3.7.10)，§10.3）。
- 步长与步数。一个简单的默认值是 $\varepsilon L=1$（例如 $\varepsilon=0.1$，$L=10$），这样当 $M$ 按后验定尺度时，一条轨迹大约走过一个后验标准差；通常对 $L$ 稍作随机化以避免周期性轨迹。$\varepsilon$ 过大会导致能量误差大、拒绝多；过小则浪费梯度计算。
- 接受率。理论表明，当接受率约为 $65\%$ 时 HMC 效率最高（高维随机游走 Metropolis 约为 $23\%$）；预热阶段调节 $\varepsilon$ 使接受率趋向这一数值。
- 随维数的变化。要使维数 $d$ 增大时接受率保持不变，$\varepsilon$ 只需按 $d^{-1/4}$ 缩小，而随机游走 Metropolis 的提议尺度要按 $d^{-1/2}$ 缩小，这正是 HMC 在高维情形占优的来源。

HMC 要求参数连续且对数后验可微；离散参数须求和消去或用其他方式更新，有界支撑的参数要变换到实直线上（目标密度中要计入 Jacobi 行列式）。如果后验不同区域的曲率差别很大，例如组间方差很小的层次模型中的漏斗形状，单一步长就不合适，常通过重参数化来消除。Hoffman 与 Gelman（2014）的 No-U-Turn 采样器（NUTS）在轨迹开始掉头时停止，从而自适应地选择轨迹长度；它是 Stan 的默认采样器，其输出按 [3.7.11](/3.7.11)（§11.7）的方式解读。

**例 14.3.1** 目标为单位方差、相关系数 $0.95$ 的二元正态分布，比较 $\varepsilon=0.15$、$L=12$、$M=I$ 的 HMC 与各向同性正态提议标准差为 $0.35$ 的随机游走 Metropolis 算法，两者都从 $(-2,-2)$ 出发。每条 HMC 轨迹沿椭圆长轴行进，所以相继抽样几乎独立；随机游走的提议必须很短才能适应狭窄的短轴方向，沿长轴只能缓慢扩散。

![HMC 与随机游走 Metropolis 算法用于相关系数 0.95 的二元正态目标。左：15 次 HMC 迭代及其蛙跳轨迹（线）和被接受的点。中：随机游走 Metropolis 的 150 次迭代。右：两条链各 5000 次迭代中 θ1 的自相关；HMC 在两步滞后之后几乎不相关，随机游走 Metropolis 在滞后 40 时自相关仍高于 0.5。](./plots/hmc_vs_rwm.py)

这里每次 HMC 迭代要做 $12$ 次梯度计算，但即使按每次梯度计算比较，它也远比随机游走 Metropolis 高效，而且差距随维数增大而扩大。

## 14.4. 近似贝叶斯计算

### 14.4.1. 问题设定与困难

我们观测到数据集 $x^*$，并有一个确定性或随机性的参数模型，它以数据生成过程的形式给出：对每个 $\theta\in\mathbb{R}^d$，系统产生输出 $X\sim f(\cdot\mid\theta)$，似然为 $f(x^*\mid\theta)$。目标是参数推断（每个 $\theta$ 值作为数据的解释有多可信）和模型选择（按解释数据的能力给候选模型排序）。

贝叶斯框架把数据中经由 $f(x^*\mid\theta)$ 传递的信息与先验信息 $p(\theta)$ 结合起来。然而在许多应用中，似然无法计算，或代价高得无法承受，但从模型中模拟却很容易。典型情形是模型含有高维的潜在结构 $w$，而

$$
f(x\mid\theta)=\int f(x,w\mid\theta)\,\mathrm{d}w
$$
由于 $w$ 的维数而无法计算。例如在群体遗传学中，数据是从群体中抽样得到的 DNA 序列，$w$ 是样本的未知系谱（一棵**溯祖**树）以及树上的突变事件；对所有树积分实际上不可能，而给定群体历史参数模拟一棵树和序列只需几毫秒。[3.7.9](/3.7.9)–[3.7.10](/3.7.10) 的每种方法在接受比或权重中都需要似然（至多相差一个常数），因此都无法运行。无似然推断（likelihood-free inference）方法用模拟代替似然的计算；其中应用最广的是近似贝叶斯计算（ABC）。

### 14.4.2. 精确拒绝算法

Rubin（1984，*Annals of Statistics*）给出了 ABC 背后的频率学派直觉："贝叶斯统计与 Monte Carlo 方法非常适合于让许多模型经受同一个数据集的检验。"从后验中抽出的参数是那些很可能生成了该数据的参数。Rubin 并未把它作为无似然推断算法提出，但下面的方案（Tavaré、Balding、Griffiths 与 Donnelly 于 1997 年用于溯祖模型）在数据离散时把这一直觉变成了精确的抽样器。

**算法 14.4.1（精确拒绝 ABC）** 给定观测 $x^*$，重复

1. 从先验抽取 $\theta\sim p(\theta)$；
2. 由模拟器抽取辅助数据 $z\sim f(z\mid\theta)$；

直到 $z=x^*$，返回 $\theta$。

接受的值是后验的独立同分布样本，因为被接受的 $\theta$ 的密度为

$$
p(\theta\mid\text{accept})\propto\int p(\theta)f(z\mid\theta)\boldsymbol{1}\{z=x^*\}\,\mathrm{d}z=p(\theta)f(x^*\mid\theta)\propto p(\theta\mid x^*).
$$
这就是以先验为提议分布的**拒绝抽样**（[3.7.9](/3.7.9)），只是接受与否靠模拟而不是靠计算似然来决定。接受概率是观测数据的边际概率 $p(x^*)=\int p(\theta)f(x^*\mid\theta)\,\mathrm{d}\theta$，除非数据空间很小，否则它极小，对连续数据则为零。下面两种近似使这一想法变得实用。

### 14.4.3. 用容忍度近似

当 $x^*$ 连续时，把等式 $z=x^*$ 换成容忍度（tolerance）条件 $d(z,x^*)\le\varepsilon$，其中 $d$ 是距离，$\varepsilon>0$ 是阈值（Pritchard、Seielstad、Perez-Lezaun 与 Feldman，1999）。

**算法 14.4.2（拒绝 ABC）** 输入：观测 $x^*$、粒子数 $N$ 和阈值 $\varepsilon$。对 $i=1,\dots,N$：反复抽取 $\theta\sim p(\theta)$ 和 $z\sim f(\cdot\mid\theta)$，直到 $d(z,x^*)\le\varepsilon$；令 $\theta^{(i)}=\theta$。

此时输出不再服从后验分布，而服从 $p(\theta\mid d(x^*,Z)\le\varepsilon)$。更确切地说，记 $A_{\varepsilon,x^*}=\{z\colon d(z,x^*)\le\varepsilon\}$，算法从联合分布

$$
p_\varepsilon(\theta,z\mid x^*)=\frac{p(\theta)f(z\mid\theta)\boldsymbol{1}_{A_{\varepsilon,x^*}}(z)}{\int p(\theta)f(z\mid\theta)\boldsymbol{1}_{A_{\varepsilon,x^*}}(z)\,\mathrm{d}\theta\,\mathrm{d}z}\tag{14.3}
$$
中抽样，并保留其 $\theta$ 边缘分布，即 ABC 后验（ABC posterior）

$$
p_\varepsilon(\theta\mid x^*)=\int p_\varepsilon(\theta,z\mid x^*)\,\mathrm{d}z\propto p(\theta)\,\mathbb{P}\big(d(Z,x^*)\le\varepsilon\mid\theta\big).
$$
ABC 似然 $\mathbb{P}(d(Z,x^*)\le\varepsilon\mid\theta)$ 是事件"模拟数据与观测数据接近"的似然。ABC 的基本想法是：阈值足够小时近似足够好，即 $p_\varepsilon(\theta\mid x^*)\approx p(\theta\mid x^*)$。当 $\varepsilon\to0$ 时，ABC 后验收敛到后验（对连续似然）；而当 $\varepsilon\to\infty$ 时，每个提议都被接受，输出就是先验。$\varepsilon$ 越小，近似越好，但接受率越低。

### 14.4.4. 用摘要统计量近似

如果数据是高维的，模拟数据集几乎不可能在每个坐标上都接近观测数据，对任何有用的 $\varepsilon$ 接受率都微乎其微：这就是**维数灾难**。补救办法是比较低维的摘要统计量 $\eta\colon\mathcal{X}\to\mathbb{R}^k$，当 $d\big(\eta(z),\eta(x^*)\big)\le\varepsilon$ 时接受。算法其余部分不变。

因此，带摘要统计量的 ABC 含有两层近似：

1. 阈值：$p\big(\theta\mid\eta(x^*)\big)\approx p_\varepsilon\big(\theta\mid\eta(x^*)\big)$；
2. 摘要统计量：$p(\theta\mid x^*)\approx p\big(\theta\mid\eta(x^*)\big)$；若 $\eta$ 是**充分统计量**，则对所有先验都取等号，因为此时似然只通过 $\eta$ 依赖数据。只有在这种情形下，带摘要的算法当 $\varepsilon\to0$ 时才等价于使用全部数据的算法。

一般而言需要权衡。$k$ 较小时，在给定计算预算下阈值误差小，但由于信息丢失，$p(\theta\mid x^*)$ 可能与 $p\big(\theta\mid\eta(x^*)\big)$ 不同。$k$ 较大时，$\eta$ 保留的信息更多，但维数灾难卷土重来，$p\big(\theta\mid\eta(x^*)\big)$ 与 $p_\varepsilon\big(\theta\mid\eta(x^*)\big)$ 相差较大。理想情形是 $k$ 小而 $\eta$ 几乎像充分统计量一样有信息，但在指数族之外很少能做到。两种广泛使用的改进是回归调整（Beaumont、Zhang 与 Balding，2002），即把接受的 $\theta$ 对 $\eta(z)-\eta(x^*)$ 做回归，并把每个抽样平移到 $\eta(z)=\eta(x^*)$ 处；以及半自动摘要（Fearnhead 与 Prangle，2012），即以试点模拟上回归拟合出的 $\mathbb{E}(\theta\mid x)$ 估计作为摘要统计量。对模型选择，把模型指标当作又一个参数；在各模型内部充分的摘要，对模型指标未必充分，所以 ABC 贝叶斯因子需要格外谨慎。

### 14.4.5. ABC-MCMC

拒绝 ABC 从先验提议，当后验远比先验集中时，大部分模拟都被浪费。更高效的方案把提议移向已经产生过接受模拟的区域：Markov 链蒙特卡洛 ABC（Marjoram、Molitor、Plagnol 与 Tavaré，2003）和序贯方案（§14.4.6）。

**算法 14.4.3（ABC-MCMC）** 从目标分布 (14.3) 取起点 $(\theta^{(0)},z^{(0)})$，例如用拒绝 ABC 得到。对 $t=1,\dots,N$：

1. 从 Markov 核 $q(\cdot\mid\theta^{(t-1)})$ 抽取 $\theta$；
2. 由模拟器抽取 $z\sim f(\cdot\mid\theta)$；
3. 抽取 $u\sim\mathrm{U}(0,1)$；若
   $$
   u\le\frac{p(\theta)\,q(\theta^{(t-1)}\mid\theta)}{p(\theta^{(t-1)})\,q(\theta\mid\theta^{(t-1)})}\quad\text{且}\quad d\big(\eta(z),\eta(x^*)\big)\le\varepsilon,
   $$
   则令 $(\theta^{(t)},z^{(t)})=(\theta,z)$；否则 $(\theta^{(t)},z^{(t)})=(\theta^{(t-1)},z^{(t-1)})$。

**命题 14.4.1** ABC-MCMC 链是平稳分布为 (14.3) 中 $p_\varepsilon(\theta,z\mid x^*)$ 的 Metropolis–Hastings 链，且其接受概率不涉及似然。

**证明** 目标为 $p_\varepsilon(\theta,z\mid x^*)\propto p(\theta)f(z\mid\theta)\boldsymbol{1}_{A}(z)$，其中 $A=A_{\varepsilon,x^*}$ 通过摘要统计量定义；从 $(\theta^{(t-1)},z^{(t-1)})$ 到 $(\theta,z)$ 的提议密度为 $q(\theta\mid\theta^{(t-1)})f(z\mid\theta)$。Metropolis–Hastings 比值（[3.7.10](/3.7.10)，式 (10.1)）为

$$
\frac{p(\theta)f(z\mid\theta)\boldsymbol{1}_A(z)}{p(\theta^{(t-1)})f(z^{(t-1)}\mid\theta^{(t-1)})\boldsymbol{1}_A(z^{(t-1)})}\times\frac{q(\theta^{(t-1)}\mid\theta)f(z^{(t-1)}\mid\theta^{(t-1)})}{q(\theta\mid\theta^{(t-1)})f(z\mid\theta)}=\frac{p(\theta)\,q(\theta^{(t-1)}\mid\theta)}{p(\theta^{(t-1)})\,q(\theta\mid\theta^{(t-1)})}\boldsymbol{1}_A(z),
$$
因为模拟器密度相消，而从 $A$ 中起步的链满足 $\boldsymbol{1}_A(z^{(t-1)})=1$。以该比值的 $\min\{1,\cdot\}$ 为概率接受，正是第 3 步。$\square$

诀窍在于难以处理的 $f(z\mid\theta)$ 同时出现在目标和提议中，从而相消。代价是链会发生黏滞：在 $\mathbb{P}(d\le\varepsilon\mid\theta)$ 很小的区域，几乎所有提议都被拒绝，链长时间停在原地。

**例 14.4.1** 从 $\mathcal{N}(5,3^2)$ 模拟十个观测 $x^*=(y_1,\dots,y_{10})$；目标是在 $\mu$ 和 $\sigma>0$ 取平坦先验下对 $(\mu,\sigma)$（真值 $5$ 和 $3$）做推断。ABC-MCMC 使用充分的摘要统计量 $\eta(z)=\big(\bar z,\operatorname{sd}(z)\big)$，均值的容忍度取 $0.1$，标准差的容忍度取 $0.2$（即 $\lvert\bar z-\bar y\rvert\le0.1$ 且 $\lvert\operatorname{sd}(z)-\operatorname{sd}(y)\rvert\le0.2$），对 $\theta=(\mu,\sigma)$ 使用随机游走核 $q(\cdot\mid\theta^{(t-1)})=\mathcal{N}_2\big(\theta^{(t-1)},0.7^2I_2\big)$。模拟样本中 $\bar y=5.25$，$\operatorname{sd}(y)=2.34$。被接受的提议不到 $1\%$；经过 $300\,000$ 次迭代，边缘 ABC 后验在位置上与精确后验（在格点上计算）一致，后验均值为 $5.22$ 和 $2.66$，精确值为 $5.25$ 和 $2.75$，但由于链的黏滞，直方图参差不齐。

![对来自 N(5, 3²) 的十个观测做 ABC-MCMC：摘要统计量为 (均值, 标准差)，容忍度 0.1 和 0.2，标准差 0.7 的正态随机游走核。左：μ 和 σ 的轨迹（每 60 次迭代取一点）与接受率。右：ABC-MCMC 抽样的直方图与平坦先验下的精确边缘后验。](./plots/abc_normal.py)

### 14.4.6. 序贯 ABC 与小结

序贯 Monte Carlo ABC（ABC-SMC；Sisson、Fan 与 Tanaka 2007，Beaumont 等 2009，Toni 等 2009，Del Moral、Doucet 与 Jasra 2012）让一群 $N$ 个带权粒子经过递减的容忍度序列 $\varepsilon_1>\varepsilon_2>\dots>\varepsilon_T$。在阶段 $s$，按权重从上一群体中抽取一个粒子，用核 $K_s$ 扰动，若其模拟数据满足 $d\le\varepsilon_s$ 则保留；新粒子赋予**重要性抽样**权重

$$
w_s^{(i)}\propto\frac{p(\theta_s^{(i)})}{\sum_jw_{s-1}^{(j)}K_s\big(\theta_s^{(i)}\mid\theta_{s-1}^{(j)}\big)},
$$
以校正它们是从上一群体而非先验中提议的这一事实。容忍度大的早期阶段以低代价定位后验，后期阶段加以细化；与 ABC-MCMC 不同，粒子不会卡住。

总结如下：

- 何时使用 ABC：似然无法计算但可以从模型中模拟。
- 怎样做：最简单的做法需要模拟器、阈值、距离和摘要统计量（算法 14.4.1 与 14.4.2）；结果近似 $p\big(\theta\mid\eta(x^*)\big)$，只有当摘要充分且 $\varepsilon\to0$ 时它才等于后验。
- 高效做法：ABC-MCMC（算法 14.4.3）和序贯 ABC。

基本文献有 Rubin（1984）、Tavaré 等（1997）、Pritchard 等（1999）、Beaumont 等（2002）、Wilkinson 与 Tavaré（2009）以及 Fearnhead 与 Prangle（2012）；综述有 Marin、Pudlo、Robert 与 Ryder（2012，*Statistics and Computing*）、Lintusaari 等（2017，*Systematic Biology*）和 Beaumont（2019，*Annual Review of Statistics and Its Application*）。

## 14.5. 贝叶斯非参数模型

### 14.5.1. 参数模型与非参数模型

参数模型（parametric model），例如有 $K$ 个分量的**高斯混合模型**或多项式回归，假定全部数据可以用固定的有限个参数表示。非参数模型（nonparametric model），例如密度的**核密度估计**，参数个数随样本量增长，甚至本身可以是随机的。贝叶斯非参数模型在先验上允许无穷多个参数；有限的数据集只用到其中有限个，其余的被积分消去。于是模型复杂度随数据自适应，不需要 [3.7.8](/3.7.8) 中讨论的那种单独的模型选择步骤。下面以聚类为例展开这一思想。

### 14.5.2. 贝叶斯有限混合模型

回忆构造中用到的共轭对：二项模型的 Beta 先验 $\mathrm{Beta}(\alpha,\beta)\to\mathrm{Beta}(\alpha+y,\beta+n-y)$（[3.7.1](/3.7.1)），以及它的推广：多项模型的 **Dirichlet 分布**先验 $\mathrm{Dir}(\boldsymbol{\alpha})\to\mathrm{Dir}(\boldsymbol{\alpha}+\boldsymbol{y})$（[3.7.3](/3.7.3)，定义 3.2.1）。

设 $n$ 个观测 $\boldsymbol{x}_1,\dots,\boldsymbol{x}_n\in\mathbb{R}^p$ 来自 $K$ 个类，生成方式与**二次判别分析**相同：标签 $Y\sim\mathrm{Mult}(1,\boldsymbol{\pi})$ 以概率 $\pi_l$ 选中第 $l$ 类，且 $\boldsymbol{X}\mid Y=l\sim\mathcal{N}_p(\boldsymbol{\mu}_l,\Sigma_l)$。在聚类问题中标签丢失了：只观测到 $\boldsymbol{X}_{n\times p}$，我们要估计 $\boldsymbol{\pi}$ 与 $(\boldsymbol{\mu}_k,\Sigma_k)$（$1\le k\le K$）以及各标签。其似然是**有限混合模型**（[3.5.6](/3.5.6)）的似然：

$$
p(\boldsymbol{x}_1,\dots,\boldsymbol{x}_n\mid\boldsymbol{\pi},\boldsymbol{\mu},\Sigma)=\prod_{i=1}^n\sum_{k=1}^K\pi_k\,\mathcal{N}(\boldsymbol{x}_i\mid\boldsymbol{\mu}_k,\Sigma_k).\tag{14.4}
$$
[3.5.6](/3.5.6) 用 **EM 算法**最大化 (14.4)，而贝叶斯方法给参数赋先验，最好取共轭先验：如 [3.7.3](/3.7.3) 那样，$\boldsymbol{\mu}_k\mid\Sigma_k$ 取正态，$\Sigma_k$ 取逆 Wishart（$p=1$ 时为缩放逆 $\chi^2$），并取与多项标签共轭的 $\boldsymbol{\pi}\sim\mathrm{Dir}(\alpha_1,\dots,\alpha_K)$。把标签 $Z_i$ 作为辅助变量（§14.2.1），Gibbs 抽样交替更新 $Z_i\mid\cdots$（与 $\pi_k\mathcal{N}(\boldsymbol{x}_i\mid\boldsymbol{\mu}_k,\Sigma_k)$ 成正比）以及 $\boldsymbol{\pi}$ 和各类参数的共轭更新；在对称先验下后验对标签置换不变，即 [3.7.5](/3.7.5) 的**标签交换**问题。

除合并（聚合性，[3.7.3](/3.7.3)，命题 3.2.1）外，Dirichlet 分布还有下面用到的两个性质。

**命题 14.5.1（分裂与重新归一化）** 设 $(\pi_1,\dots,\pi_K)\sim\mathrm{Dir}(\alpha_1,\dots,\alpha_K)$。

1. 分裂。若 $(\tau_1,\dots,\tau_m)\sim\mathrm{Dir}(\alpha_1\beta_1,\dots,\alpha_1\beta_m)$ 与 $\boldsymbol{\pi}$ 独立，其中 $\beta_i>0$ 且 $\sum_{i=1}^m\beta_i=1$，则
   $$
   (\pi_1\tau_1,\dots,\pi_1\tau_m,\pi_2,\dots,\pi_K)\sim\mathrm{Dir}(\alpha_1\beta_1,\dots,\alpha_1\beta_m,\alpha_2,\dots,\alpha_K).
   $$
2. 重新归一化。$\dfrac{(\pi_2,\dots,\pi_K)}{\sum_{k\ge2}\pi_k}\sim\mathrm{Dir}(\alpha_2,\dots,\alpha_K)$。

**证明** 利用 [3.7.3](/3.7.3) 的 Gamma 表示（命题 3.2.1）。对分裂性质，取独立的 $G_{1i}\sim\Gamma(\alpha_1\beta_i,1)$（$i=1,\dots,m$）和 $G_k\sim\Gamma(\alpha_k,1)$（$k\ge2$）。则 $G_1=\sum_iG_{1i}\sim\Gamma(\alpha_1,1)$，全部 $m+K-1$ 个变量归一化后的向量服从 $\mathrm{Dir}(\alpha_1\beta_1,\dots,\alpha_1\beta_m,\alpha_2,\dots,\alpha_K)$。它的前 $m$ 个坐标是 $\pi_1\tau_i$，其中 $\pi_1=G_1/G$，$\tau_i=G_{1i}/G_1$；由同一命题，$(\tau_i)\sim\mathrm{Dir}(\alpha_1\beta_1,\dots,\alpha_1\beta_m)$ 与 $G_1$ 及各 $G_k$ 独立，从而与 $\boldsymbol{\pi}$ 独立。对重新归一化，$(\pi_2,\dots,\pi_K)/\sum_{k\ge2}\pi_k=(G_2,\dots,G_K)/\sum_{k\ge2}G_k$。$\square$

### 14.5.3. Dirichlet 过程

$K$ 应该如何选取？我们不固定它，而是让类的个数在先验上为无穷；这样有限的数据集总是只用到有限个但个数随机的类。为简单起见取 $p=1$ 且类内方差已知，于是一个类由其均值描述。似然变为 $\prod_{i=1}^n\sum_{k=1}^\infty\pi_k\mathcal{N}(x_i\mid\theta_k,\sigma^2)$，我们需要一个类似于有无穷多个分量的 Dirichlet 先验的东西。

分裂性质启发了一种构造。先分两组，$\boldsymbol{\pi}^{(2)}=(\pi_1^{(2)},\pi_2^{(2)})\sim\mathrm{Dir}(\frac\alpha2,\frac\alpha2)$。用独立的 $\tau_1,\tau_2\sim\mathrm{Beta}(\frac\alpha4,\frac\alpha4)$ 分裂每一组，即取 $\beta_1=\beta_2=\frac12$ 应用分裂规则；则

$$
\boldsymbol{\pi}^{(4)}=\big(\tau_1\pi_1^{(2)},(1-\tau_1)\pi_1^{(2)},\tau_2\pi_2^{(2)},(1-\tau_2)\pi_2^{(2)}\big)\sim\mathrm{Dir}\big(\tfrac\alpha4,\tfrac\alpha4,\tfrac\alpha4,\tfrac\alpha4\big).
$$
如此反复，对 $K=2^m$ 得 $\boldsymbol{\pi}^{(K)}\sim\mathrm{Dir}(\frac\alpha K,\dots,\frac\alpha K)$，这是对单位质量越来越细的一列相容划分。给 $K$ 个部分配上位置 $\theta_k\overset{\text{iid}}{\sim}H$，其中 $H$ 是空间 $\Omega$ 上的分布（例如 $\Omega=\mathbb{R}$ 上的正态分布），构造离散随机分布 $G_K=\sum_{k=1}^K\pi_k^{(K)}\delta_{\theta_k}$，这里 $\delta_\theta$ 是 $\theta$ 处的单点质量。当 $K\to\infty$ 时，每个单独的权重依分布趋于 $0$，所以权重向量本身没有有用的极限；但随机分布 $G_K$ 依分布收敛到一个有无穷多个原子的随机分布 $G=\sum_{k=1}^\infty\pi_k\delta_{\theta_k}$。它的分布律就是 Dirichlet 过程，可直接通过有限维边缘分布来定义。

**定义 14.5.1（Dirichlet 过程）** 设 $H$ 是 $\Omega$ 上的概率分布，$\alpha>0$。若 $\Omega$ 上的随机概率分布 $G$ 对 $\Omega$ 的每个有限可测划分 $A_1,\dots,A_K$ 都满足

$$
\big(G(A_1),\dots,G(A_K)\big)\sim\mathrm{Dir}\big(\alpha H(A_1),\dots,\alpha H(A_K)\big),\tag{14.5}
$$
则称 $G$ 为**集中参数**为 $\alpha$、**基分布**为 $H$ 的 **Dirichlet 过程**，记作 $G\sim\mathrm{DP}(\alpha,H)$。

Ferguson（1973）证明了这样的过程存在；Dirichlet 分布的聚合性使边缘分布 (14.5) 对嵌套划分相容。由 (14.5)，$\mathbb{E}\,G(A)=H(A)$，$\operatorname{Var}G(A)=\frac{H(A)(1-H(A))}{\alpha+1}$：$H$ 是过程的均值，$\alpha$ 控制 $G$ 围绕 $H$ 的集中程度。

**定理 14.5.1（折棍构造）** 设 $\beta_k\overset{\text{iid}}{\sim}\mathrm{Beta}(1,\alpha)$、$\theta_k\overset{\text{iid}}{\sim}H$，两者相互独立，$k=1,2,\dots$，并令

$$
\pi_k=\beta_k\prod_{j=1}^{k-1}(1-\beta_j),\qquad G=\sum_{k=1}^\infty\pi_k\delta_{\theta_k}.
$$
则几乎必然 $\sum_k\pi_k=1$，且 $G\sim\mathrm{DP}(\alpha,H)$（Sethuraman，1994）。

这些权重描述了折一根单位长度棍子的过程：折下比例 $\beta_1$，再从剩余部分折下比例 $\beta_2$，依此类推。例如 $\beta_1=0.4$、$\beta_2=0.5$、$\beta_3=0.8$ 给出 $\pi_1=0.4$，$\pi_2=0.5\times0.6=0.3$，$\pi_3=0.8\times0.3=0.24$。折 $k$ 次后的剩余长度为 $\prod_{j\le k}(1-\beta_j)$，其期望 $\big(\frac{\alpha}{1+\alpha}\big)^k\to0$，所以权重之和为一。权重序列 $(\pi_k)$ 的分布称为 GEM 分布（以 Griffiths、Engen 与 McCloskey 命名），记 $\boldsymbol{\pi}\sim\mathrm{GEM}(\alpha)$；按降序排列的权重服从 Poisson–Dirichlet 分布，这正是 $\mathrm{Dir}(\frac\alpha K,\dots,\frac\alpha K)$ 具有极限的确切含义。

由此得到三个推论。第一，即使 $H$ 连续，Dirichlet 过程的抽样也是离散分布。第二，基分布 $H$ 决定原子的位置。第三，集中参数 $\alpha$ 决定质量的分布：由于 $\mathbb{E}\beta_k=\frac1{1+\alpha}$，小的 $\alpha$ 给出由少数原子主导的稀疏分布，大的 $\alpha$ 把质量分散到许多小原子上，使 $G$ 接近 $H$。

![用折棍构造对 α = 1、10、100 抽取 G ~ DP(α, N(0, 1))：每条竖线是一个位于 θk、高度为 πk 的原子（权重低于 0.0001 的原子略去）；虚线是基密度。小的 α 给出少数大原子，大的 α 给出许多按基分布铺开的小原子。](./plots/dp_draws.py)

### 14.5.4. 共轭性与预测分布

Dirichlet 过程对独立同分布抽样是共轭的。设 $\theta_1\mid G\sim G$，$A_1,\dots,A_K$ 是一个划分。给定 $\theta_1\in A_j$，由 [3.7.3](/3.7.3) 的多项–Dirichlet 更新得

$$
\big(G(A_1),\dots,G(A_K)\big)\mid\theta_1\in A_j\sim\mathrm{Dir}\big(\alpha H(A_1),\dots,\alpha H(A_j)+1,\dots,\alpha H(A_K)\big).
$$
由于这对每个划分都成立，后验仍是 Dirichlet 过程。

**命题 14.5.2（后验 Dirichlet 过程）** 若 $G\sim\mathrm{DP}(\alpha,H)$ 且 $\theta_1,\dots,\theta_n\mid G\overset{\text{iid}}{\sim}G$，则

$$
G\mid\theta_1,\dots,\theta_n\sim\mathrm{DP}\Big(\alpha+n,\ \frac{\alpha H+\sum_{i=1}^n\delta_{\theta_i}}{\alpha+n}\Big).
$$

$G$ 的后验均值为 $\frac{\alpha}{\alpha+n}H+\frac{n}{\alpha+n}\hat F_n$，是先验猜测 $H$ 与**经验分布函数** $\hat F_n$ 的加权平均，$\alpha$ 起先验样本量的作用，与 Beta–二项模型完全一样。

Dirichlet 过程使观测聚类，因为来自离散分布 $G$ 的抽样以正概率重合：$\theta_1=\theta_2$ 是可能的。设 $Z_i$ 表示观测 $i$ 所属的类。新观测加入某个已有类的概率是多少？第一个观测开启一个类，并抽取它的参数 $\theta_1\sim H$。把 $\Omega$ 划分为单点集 $\{\theta_1\}$ 及其补集。若 $H$ 连续，则 $H(\{\theta_1\})=0$，所以质量 $(\pi_1,\pi_*)=(G(\{\theta_1\}),1-\pi_1)$ 的先验为 $\mathrm{Dir}(0,\alpha)$（退化于 $\pi_1=0$，在观测到 $\theta_1$ 之前理应如此），观测到 $Z_1=1$ 之后，后验为 $\mathrm{Dir}(1,\alpha)$。对 $\pi_1$ 积分，

$$
\mathbb{P}(Z_2=k\mid Z_1=1)=\int\pi_k\,\mathrm{Dir}(\pi_1,\pi_*\mid1,\alpha)\,\mathrm{d}\pi_1=\mathbb{E}_{\mathrm{Dir}(1,\alpha)}\pi_k=\begin{cases}\frac{1}{1+\alpha},&k=1,\\[2pt]\frac{\alpha}{1+\alpha},&\text{新的 }k.\end{cases}
$$
一般地，对由已观测原子与其余部分构成的划分作同样的论证，可得如下结论。

**命题 14.5.3（预测分布）** 设 $m_k$ 为 $Z_1,\dots,Z_n$ 中满足 $Z_i=k$ 的个数，$K$ 为目前观测到的类数。则

$$
\mathbb{P}(Z_{n+1}=k\mid Z_1,\dots,Z_n)=\mathbb{E}_{\mathrm{Dir}(m_1,\dots,m_K,\alpha)}\pi_k=\begin{cases}\dfrac{m_k}{n+\alpha},&k\le K,\\[6pt]\dfrac{\alpha}{n+\alpha},&k=K+1\ \text{（新类）},\end{cases}\tag{14.6}
$$
且新类得到参数 $\theta_{K+1}\sim H$。等价地，$\theta_{n+1}\mid\theta_1,\dots,\theta_n\sim\frac{\alpha H+\sum_{i\le n}\delta_{\theta_i}}{\alpha+n}$（Blackwell–MacQueen 瓮模型）。

序贯方案 (14.6) 称为中餐馆过程（Chinese restaurant process）：第 $n+1$ 位顾客以正比于桌上已有人数的概率坐到某张有人的桌子，或以正比于 $\alpha$ 的概率坐到一张新桌子。由此可见两个性质。观测倾向于加入已经很大的类（"富者愈富"）。同时开新类的概率总是正的，所以类数事先没有上界，这正是该模型非参数性的来源。$n$ 个观测后类数的期望为 $\mathbb{E}K_n=\sum_{i=1}^n\frac{\alpha}{\alpha+i-1}\approx\alpha\log\big(1+\frac n\alpha\big)$，按对数增长。虽然 (14.6) 写成序贯形式，所得划分的分布并不依赖观测的顺序：$Z_i$ 是可交换的，这正如 **de Finetti 定理**对来自随机分布 $G$ 的样本所要求的那样。

![对 α = 1、5、20 各模拟五个中餐馆过程得到的有人桌数 K_n（细线，n 轴取对数）及其期望（虚线）。](./plots/crp_tables.py)

### 14.5.5. Dirichlet 过程混合模型

**定义 14.5.2（Dirichlet 过程混合模型）** 方差已知的一元数据的 **Dirichlet 过程混合模型**为

$$
X_i\mid\theta_i\sim\mathcal{N}(\theta_i,\sigma^2),\qquad\theta_1,\theta_2,\dots\mid G\overset{\text{iid}}{\sim}G,\qquad G\sim\mathrm{DP}(\alpha,H).
$$
由定理 14.5.1，等价地引入类标签 $Z_i$（整数，表示 $X_i$ 属于哪一类，该类参数为 $\theta_{Z_i}$）：

$$
X_i\mid Z_i,(\theta_j)_{j\ge1}\sim\mathcal{N}(\theta_{Z_i},\sigma^2),\qquad Z_i\mid\boldsymbol{\pi}\overset{\text{iid}}{\sim}\boldsymbol{\pi},\qquad\boldsymbol{\pi}\sim\mathrm{GEM}(\alpha),\qquad\theta_j\overset{\text{iid}}{\sim}H.
$$

它是有限混合模型的非参数推广：有限混合用 $\boldsymbol{\pi}=(\pi_1,\dots,\pi_K)\sim\mathrm{Dir}(\frac\alpha K,\dots,\frac\alpha K)$ 代替 $\mathrm{GEM}(\alpha)$，而本模型是它当 $K\to\infty$ 时的极限。与 $K$ 固定的有限混合不同，该模型不需要选择类数：已占用类数的后验是输出的一部分。

### 14.5.6. DP 混合模型的推断

感兴趣的量是划分的后验 $p(Z_{1:n}\mid X_{1:n})$ 以及各类参数。共轭性提示使用 Gibbs 抽样，但 $G$ 有无穷多个原子；有三种策略处理这一点。

折叠 Gibbs 抽样：把 $G$ 积分消去。 在该模型下观测具有**可交换性**，因此在更新任一 $Z_i$ 时，可以重排数据使 $i$ 成为最后一个观测，并以对其余 $n-1$ 个标签应用 (14.6) 作为先验。设 $m_{k}^{-i}$ 为去掉观测 $i$ 后类 $k$ 的大小，$K$ 为 $\boldsymbol{z}_{-i}$ 中的类数。则 $Z_i$ 的全条件分布为

$$
\mathbb{P}(Z_i=k\mid x_i,\boldsymbol{z}_{-i},\theta_{1:K})\propto\begin{cases}m_k^{-i}\,\mathcal{N}(x_i\mid\theta_k,\sigma^2),&k\le K,\\[2pt]\alpha\displaystyle\int_{\mathbb{R}}\mathcal{N}(x_i\mid\theta,\sigma^2)\,H(\mathrm{d}\theta),&k=K+1,\end{cases}\tag{14.7}
$$
然后按各类成员给定下的条件后验抽取各 $\theta_k$（当开启新类时，$\theta_{K+1}$ 由仅给定 $x_i$ 的后验抽取）。当基分布共轭时，例如 $H=\mathcal{N}(\mu_0,\tau_0^2)$，该积分为 $\mathcal{N}(x_i\mid\mu_0,\sigma^2+\tau_0^2)$，各类参数也可以积分消去：在 (14.7) 中用 $x_i$ 在给定类 $k$ 其余成员下的后验预测密度（[3.7.2](/3.7.2)，§2.3.3）代替 $\mathcal{N}(x_i\mid\theta_k,\sigma^2)$，只对标签抽样。这是一个**折叠 Gibbs 抽样**（[3.7.10](/3.7.10)）。它的局限在于：每次只更新一个数据点；如果两个真实的类被合并成一个，单个点不大可能脱离出去，因为它得独自组成新类；而要达到正确的配置可能需要经过低概率状态，所以混合可能很慢。分裂–合并移动针对的就是这一问题。

分块 Gibbs 抽样：把 $G$ 实例化。 为解决 $G$ 是无穷维的问题，用截断的折棍过程来近似它（Ishwaran 与 James，2001）：

$$
G_K=\sum_{k=1}^K\pi_k\delta_{\theta_k},\qquad\pi_k=\beta_k\prod_{j=1}^{k-1}(1-\beta_j),\qquad\beta_k\sim\mathrm{Beta}(1,\alpha),\ k=1,\dots,K-1,\qquad\beta_K=1,
$$
其中 $\beta_K=1$ 使权重之和为一。随后给定权重联合更新所有标签，对各 $i$ 独立地有 $\mathbb{P}(Z_i=k\mid\cdots)\propto\pi_k\mathcal{N}(x_i\mid\theta_k,\sigma^2)$；折断比例具有共轭的条件分布 $\beta_k\mid\boldsymbol{z}\sim\mathrm{Beta}\big(1+m_k,\ \alpha+\sum_{j>k}m_j\big)$；各 $\theta_k$ 由其共轭条件分布更新（空类从 $H$ 抽取）。这是一个一次移动许多标签的**分块 Gibbs 抽样**，代价是截断误差，当 $K$ 相对 $\alpha\log n$ 很大时误差很小。

切片抽样器：随机截断。 固定截断会引入误差。Walker（2007）改为通过辅助变量（§14.2）引入随机截断，再对其边缘化即恢复完整模型。对每个观测添加 $U_i$，联合密度为 $p(z_i,u_i\mid\boldsymbol{\pi})=\boldsymbol{1}\{0<u_i<\pi_{z_i}\}$，它关于 $z_i$ 的边缘为 $\pi_{z_i}$。给定 $u_i$，

$$
\mathbb{P}(Z_i=k\mid u_i,\cdots)\propto\boldsymbol{1}\{\pi_k>u_i\}\,\mathcal{N}(x_i\mid\theta_k,\sigma^2),
$$
由于 $\sum_k\pi_k=1$，只有有限个 $k$ 满足 $\pi_k>u_i$：抽样器只需表示 $\pi_k>\min_iu_i$ 的那些原子，个数有限但随机，而目标仍是精确的模型。$U_i$ 按 $U_i\mid z_i,\boldsymbol{\pi}\sim\mathrm{U}(0,\pi_{z_i})$ 更新。

**例 14.5.1** 从混合分布 $0.3\,\mathcal{N}(-4,1)+0.45\,\mathcal{N}(0,1)+0.25\,\mathcal{N}(3.5,1)$ 抽取两百个观测。取 $\sigma=1$、$H=\mathcal{N}(0,5^2)$、$\alpha=1$，用完全折叠的 Gibbs 抽样拟合 DP 混合模型，起始时所有点归为一类，共 $300$ 轮。后验预测密度，即对各轮的 $\sum_k\frac{m_k}{n+\alpha}p(\tilde x\mid\text{cluster }k)+\frac{\alpha}{n+\alpha}\mathcal{N}(\tilde x\mid0,1+5^2)$ 取平均，恢复出三个众数。然而已占用类数的后验大部分质量落在 $4$ 到 $7$ 上：除三个大类外，抽样器还保留了若干只有一两个点的小类。这是典型现象：Dirichlet 过程混合模型能很好地估计密度，但它的类数并不是混合分量个数的相合估计，因为先验不断产生小类（Miller 与 Harrison，2013）。要估计分量个数，合适的模型是对 $K$ 加先验的有限混合的混合（mixture of finite mixtures）。

![用折叠 Gibbs 抽样对来自三分量正态混合的 200 个点拟合 σ = 1、H = N(0, 5²)、α = 1 的 Dirichlet 过程混合模型。左：数据直方图、后验预测密度与真实密度。右：第 51–300 轮中已占用类数的后验分布。](./plots/dpm_gibbs.py)

## 14.6. 进一步的拓展

贝叶斯统计仍在三个方向上继续发展，每个方向都是本课程的延续。

- 更现实、更多样的问题。针对数据中的新结构建立贝叶斯模型：聚类（§14.5）；图与网络，例如 Gauss 图模型中的块结构图；或对比降维，如概率对比主成分分析，它寻找相对于背景数据集在目标数据集中富集的低维结构。
- 更复杂的模型，尤其是非参数模型。标准非参数工具的贝叶斯对应物如下：

  | 统计问题 | 频率学派方法 | 贝叶斯方法 |
  |---|---|---|
  | 估计分布函数 | 经验分布函数 | Dirichlet 过程 |
  | 估计密度 | 核密度估计量 | Dirichlet 过程混合模型 |
  | 估计回归函数 | 核光滑 | Gauss 过程 |

- 更高效的模拟，例如 ABC-SMC（§14.4.6）这样的序贯 Monte Carlo 方法、基于梯度的抽样器（§14.3）和变分近似（[3.5.6](/3.5.6)）。

一个相关领域是贝叶斯优化（Bayesian optimization）：优化代价高昂的黑箱函数（一次物理实验、一个大模型的训练），办法是给该函数赋 Gauss 过程先验，并按由后验算出的采集准则最大化来选取每个新的求值点；Garnett 的专著 *Bayesian Optimization*（Cambridge University Press，2023）是一部详尽的入门读物。

## 小结

- 课程地图（§14.1.1）：建模（抽样分布与先验，[3.7.1](/3.7.1)–[3.7.4](/3.7.4)、[3.7.6](/3.7.6)、[3.7.12](/3.7.12)、[3.7.13](/3.7.13)），推断（解析方法；直接抽样、基于提议分布和 Markov 链方法的模拟，[3.7.5](/3.7.5)、[3.7.9](/3.7.9)–[3.7.11](/3.7.11)；渐近理论，[3.7.5](/3.7.5)），以及模型检验与比较（[3.7.7](/3.7.7)、[3.7.8](/3.7.8)）。学习新算法按动机、步骤、直觉、理论、例子、讨论进行（§14.1.2）。
- 按同一格式整理各项拓展：

| 方法 | 动机 | 关键步骤 | 为什么有效 | 实践问题 |
|---|---|---|---|---|
| 切片抽样（算法 14.2.1） | 无需调节提议；局部陷阱 | $u\sim\mathrm{U}(0,p(\theta\mid y))$，$\theta$ 在切片 $\{p>u\}$ 上均匀 | 针对密度下方均匀分布的 Gibbs 抽样 | 寻找切片：逐步外扩、收缩、倍增 |
| 哈密顿蒙特卡洛（算法 14.3.1） | 高维下随机游走缓慢 | 动量 $\phi\sim\mathcal{N}(\boldsymbol{0},M)$，$L$ 个蛙跳步，按 $\exp(-\Delta H)$ 接受 | 蛙跳保体积且可逆（命题 14.3.1）；$H$ 近似守恒 | 需要梯度和连续参数；调节 $\varepsilon$、$L$、$M\approx\operatorname{Var}(\theta\mid y)^{-1}$；目标接受率约 $65\%$；NUTS |
| 拒绝 ABC（算法 14.4.1、14.4.2） | 似然难以处理而模拟容易 | 抽取 $\theta\sim p(\theta)$、$z\sim f(\cdot\mid\theta)$，当 $d(\eta(z),\eta(x^*))\le\varepsilon$ 时接受 | $z=x^*$ 时精确；否则目标为 $p_\varepsilon(\theta\mid\eta(x^*))$ | 两类误差：容忍度与摘要不充分；维数灾难 |
| ABC-MCMC（算法 14.4.3）、ABC-SMC | 从先验提议浪费模拟 | 对 $(\theta,z)$ 做 Metropolis–Hastings；带重要性权重的容忍度序列 | 模拟器密度相消（命题 14.4.1） | 链黏滞；容忍度方案的选择 |
| Dirichlet 过程混合模型（定义 14.5.2） | 类数未知 | $G\sim\mathrm{DP}(\alpha,H)$（定义 14.5.1），折棍构造（定理 14.5.1） | 共轭性（命题 14.5.2）、预测规则 (14.6) | 折叠、分块与切片 Gibbs 抽样器；类数不相合 |

- **Dirichlet 分布**：聚合、分裂与重新归一化（命题 14.5.1）由有限维 Dirichlet 向量构造出 Dirichlet 过程。
- Dirichlet 过程：抽样是离散的；$H$ 给出原子位置，$\alpha$ 给出质量的分散程度；后验为 $\mathrm{DP}\big(\alpha+n,\frac{\alpha H+\sum\delta_{\theta_i}}{\alpha+n}\big)$；中餐馆过程中加入旧桌与开新桌的概率为 $\frac{m_k}{n+\alpha}$ 与 $\frac{\alpha}{n+\alpha}$，富者愈富，$\mathbb{E}K_n\approx\alpha\log(1+n/\alpha)$。

## 思考题

1. 写出标准正态目标 $q(\theta)=\mathrm{e}^{-\theta^2/2}$（未归一化）的切片抽样器。切片是什么？为什么不需要知道归一化常数？

   **答** 第 1 步：$u\sim\mathrm{U}(0,\mathrm{e}^{-\theta^2/2})$。第 2 步：切片为 $\{\theta\colon\mathrm{e}^{-\theta^2/2}>u\}=\big(-\sqrt{-2\log u},\sqrt{-2\log u}\big)$，从中均匀抽取 $\theta$。不论 $q$ 的尺度如何，$\{(\theta,u)\colon0<u<q(\theta)\}$ 上均匀分布的 $\theta$ 边缘分布都与 $q(\theta)$ 成正比；把 $q$ 乘以常数只是在竖直方向拉伸区域。

2. 对一维目标 $\theta\sim\mathcal{N}(0,1)$（于是 $\nabla_\theta\log p=-\theta$），考虑 $M=I$ 的一个蛙跳步。把该步写成线性映射，验证其行列式为 $1$，并计算从 $(\theta,\phi)=(1,0)$ 出发、$\varepsilon=0.1$ 时 $H$ 的变化量。

   **答** $\phi_{1/2}=\phi-\frac\varepsilon2\theta$，$\theta'=\theta+\varepsilon\phi_{1/2}=(1-\frac{\varepsilon^2}2)\theta+\varepsilon\phi$，$\phi'=\phi_{1/2}-\frac\varepsilon2\theta'=-\varepsilon(1-\frac{\varepsilon^2}4)\theta+(1-\frac{\varepsilon^2}2)\phi$。矩阵 $\begin{bmatrix}1-\frac{\varepsilon^2}2&\varepsilon\\-\varepsilon(1-\frac{\varepsilon^2}4)&1-\frac{\varepsilon^2}2\end{bmatrix}$ 的行列式为 $(1-\frac{\varepsilon^2}2)^2+\varepsilon^2(1-\frac{\varepsilon^2}4)=1$。从 $(\theta,0)$ 出发，新能量为 $H'=\frac{\theta^2}{2}\big[(1-\frac{\varepsilon^2}2)^2+\varepsilon^2(1-\frac{\varepsilon^2}4)^2\big]$，所以 $H'-H=\theta^2\big(-\frac{\varepsilon^4}{8}+\frac{\varepsilon^6}{32}\big)$。对 $\theta=1$、$\varepsilon=0.1$：$\theta'=0.995$，$\phi'=-0.09975$，$H'-H=-1.25\times10^{-5}$，由 (14.2)，提议以概率 $\min\{1,\mathrm{e}^{1.25\times10^{-5}}\}=1$ 被接受。局部能量误差很小；在整条轨迹上误差保持为 $\varepsilon^2$ 阶，不会累积。

3. 某二项试验在 $n=10$ 次试验中得到 $y=7$ 次成功；先验为 $\theta\sim\mathrm{U}(0,1)$。在精确拒绝 ABC（算法 14.4.1）中，一个提议被接受的概率是多少？接受值服从什么分布？

   **答** 提议被接受的概率为 $p(y=7)=\int_0^1\binom{10}{7}\theta^7(1-\theta)^3\,\mathrm{d}\theta=\binom{10}{7}\mathrm{B}(8,4)=\frac{1}{11}$：在均匀先验下，$y$ 的边缘分布是 $\{0,\dots,10\}$ 上的均匀分布。接受值是后验 $\mathrm{Beta}(8,4)$ 的独立同分布样本。得到 $N$ 个抽样约需 $11N$ 次模拟；若 $n=1000$ 次试验，代价约为 $1001N$，这说明了为什么精确匹配会变得不实际。

4. 例 14.4.1 中摘要统计量 $(\bar z,\operatorname{sd}(z))$ 是充分的。说明当容忍度趋于 $0$ 和趋于无穷时 ABC-MCMC 输出的目标分别是什么，以及为什么改用完整数据向量 $z$ 配欧氏距离是糟糕的选择。

   **答** 当容忍度趋于 $0$ 时，目标 $p_\varepsilon(\theta\mid\eta(x^*))$ 趋于 $p(\theta\mid\eta(x^*))$，而由于 $\eta$ 充分，它等于 $p(\theta\mid x^*)$。当容忍度趋于无穷时，示性函数恒为 $1$，链从先验抽样（这里先验是反常的，链会漂移）。若用完整向量，$d(z,x^*)\le\varepsilon$ 要求十个模拟值都按给定顺序接近观测值；其概率为 $\varepsilon^{10}$ 阶，所以对任何有用的近似，实际上没有提议被接受（维数灾难），尽管不损失信息。

5. 在 $\alpha=1$ 的中餐馆过程中，求前四位顾客全部坐在同一张桌子的概率，以及四位顾客之后有人桌数的期望。

   **答** 由 (14.6)，第 $2,3,4$ 位顾客加入第一张桌子的概率分别为 $\frac{1}{1+\alpha},\frac{2}{2+\alpha},\frac{3}{3+\alpha}$，所以所求概率为 $\frac12\cdot\frac23\cdot\frac34=\frac14$。顾客 $i$ 开新桌的概率为 $\frac{\alpha}{\alpha+i-1}$，故 $\mathbb{E}K_4=1+\frac12+\frac13+\frac14=\frac{25}{12}\approx2.08$。

6. 设 $G\sim\mathrm{DP}(\alpha,H)$，$\theta_1,\dots,\theta_n\mid G\overset{\text{iid}}{\sim}G$。对集合 $A$ 求 $\mathbb{E}[G(A)\mid\theta_1,\dots,\theta_n]$，并解释 $\alpha\to0$ 与 $\alpha\to\infty$ 时的极限。

   **答** 由命题 14.5.2，$G(A)\mid\theta_{1:n}\sim\mathrm{Beta}\big(\alpha H(A)+n_A,\ \alpha(1-H(A))+n-n_A\big)$，其中 $n_A=\#\{i\colon\theta_i\in A\}$，故 $\mathbb{E}[G(A)\mid\theta_{1:n}]=\frac{\alpha H(A)+n_A}{\alpha+n}=\frac{\alpha}{\alpha+n}H(A)+\frac{n}{\alpha+n}\hat F_n(A)$。当 $\alpha\to0$ 时后验均值是经验分布（没有先验信息；与 Bayesian bootstrap 密切相关）；当 $\alpha\to\infty$ 时它就是 $H$，数据被忽略。

7. 在截断水平为 $K$ 的分块 Gibbs 抽样中，推导全条件分布 $\beta_k\mid\boldsymbol{z}\sim\mathrm{Beta}\big(1+m_k,\alpha+\sum_{j>k}m_j\big)$，其中 $m_k=\#\{i\colon z_i=k\}$。

   **答** 给定权重时，$p(\boldsymbol{z}\mid\boldsymbol{\beta})=\prod_k\pi_k^{m_k}=\prod_k\beta_k^{m_k}\prod_{j<k}(1-\beta_j)^{m_k}$。收集含 $\beta_k$ 的因子：来自 $\pi_k$ 的 $\beta_k^{m_k}$，以及来自每个 $j>k$ 的 $\pi_j$ 的 $(1-\beta_k)^{m_j}$。先验 $\mathrm{Beta}(1,\alpha)$ 的密度 $\propto(1-\beta_k)^{\alpha-1}$，故条件分布 $\propto\beta_k^{m_k}(1-\beta_k)^{\alpha-1+\sum_{j>k}m_j}$，即 $\mathrm{Beta}\big(1+m_k,\alpha+\sum_{j>k}m_j\big)$；给定 $\boldsymbol{z}$ 时各 $\beta_k$ 条件独立。
