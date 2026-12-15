---
title: 自编码器与生成模型
description: 自编码器（欠完备、稀疏、去噪；与 PCA 和掩码语言建模的联系）；变分自编码器（隐变量模型、证据下界、重参数化技巧、类别条件与条件 VAE）；生成对抗网络（极小极大博弈、最优判别器与 Jensen–Shannon 散度、DCGAN 与转置卷积）；训练不稳定、模式崩溃、非饱和损失、Lipschitz 约束、Wasserstein GAN 与梯度惩罚；条件、文生图与图像到图像的 GAN；扩散模型（DDPM、噪声预测目标、分数匹配、无分类器引导、潜在扩散）与流匹配，并与 VAE、GAN 比较。
source_hash: cb1975e98481
---

前面各章的网络都是为预测某个东西而训练的：一个标签、下一个**词元**、一个被遮住的词。本章转向学习数据自身结构的网络：先是为了压缩数据，然后是为了创造新的样本。自编码器学习一个编码，输入可以由它重构出来；加上适当的约束，编码就能抓住数据的变化因素，而同一思想配上被破坏的输入，正是 **BERT** 掩码预训练（[4.7.7](/4.7.7)）的基础。自编码器不能生成新数据，因为没有任何东西告诉我们哪些编码是有效的。变分自编码器修补了这一点：它把编码变成具有已知先验的**隐变量**，并通过最大化**证据下界**来训练模型，这正是 [3.5.6](/3.5.6) 中变分推断的目标。生成对抗网络则完全抛开似然：生成器学习欺骗判别器，判别器学习区分真实样本与生成样本，由此得到清晰的图像，代价是一个微妙的双人优化问题。本章的大部分篇幅围绕这两类模型及其条件版本展开。最后一节介绍扩散模型与流匹配：大约自 2021 年起，它们取代 GAN 成为生成图像、音频和视频的标准方法，也是下一章 [4.7.11](/4.7.11) 中多模态模型背后的图像与视频生成器。这里用到的概率工具，**极大似然估计**、**Kullback–Leibler 散度**和 **EM 算法**，来自 3.2–3.5，卷积构件则来自 [4.7.3](/4.7.3)。

## 10.1. 自编码器

### 10.1.1. 无标签的学习

有监督网络把预测与目标比较，误差定义损失。没有目标时，损失应当是什么？自编码器把输入本身当作目标：*编码器*把输入映成编码，*解码器*把编码映回输入空间，损失衡量重构误差。真正的产物是编码，即学到的表示；训练之后解码器常被丢弃。自编码器用于**表示学习**、降维、去噪，用作生成模型的组件，历史上还用于深层网络的逐层预训练。

**定义 10.1.1（自编码器）** **自编码器**由编码器 $c\colon \mathbb{R}^n \to \mathbb{R}^k$ 与解码器 $f\colon \mathbb{R}^k \to \mathbb{R}^n$ 组成，二者都是带参数的网络，训练目标是最小化平均重构损失

$$
\mathcal{L} = \frac{1}{m}\sum_{i=1}^m \ell\Bigl(\boldsymbol{v}^{(i)}, f\bigl(c(\boldsymbol{v}^{(i)})\bigr)\Bigr)
$$
其中 $\boldsymbol{v}^{(1)}, \dots, \boldsymbol{v}^{(m)}$ 为训练输入。向量 $c(\boldsymbol{v})$ 称为 $\boldsymbol{v}$ 的*编码*（隐表示）。

### 10.1.2. 编码器、解码器与损失

最简单的情形下，两个映射都是带非线性的单层，$c(\boldsymbol{v}) = \operatorname{sigmoid}(W_1\boldsymbol{v} + \boldsymbol{\theta})$，$f(\boldsymbol{c}) = \operatorname{sigmoid}(W_2\boldsymbol{c} + \boldsymbol{\eta})$，其中 $\operatorname{sigmoid}(t) = 1/(1 + \mathrm{e}^{-t})$ 逐元素作用（在 [4.7.2](/4.7.2) 中记作 $\sigma$；本章把 $\sigma$ 留给标准差）。权重可以是*绑定*的，$W_2 = W_1^{\mathsf T}$，这使参数数量减半，并起到**正则化**的作用；深层自编码器在两侧各堆叠多层，卷积自编码器在编码器中用卷积，在解码器中用**转置卷积**。

损失是输入在某个分布下的负对数似然，该分布的参数由解码器输出，与 [4.7.1](/4.7.1#sec-1.5.2) 中有监督输出的做法完全一样：

- 实值输入配 Gaussian 模型 $\boldsymbol{v} \sim \mathcal{N}(f(c(\boldsymbol{v})), \sigma^2 I)$，在相差一个常数的意义下给出平方误差 $\ell = \lVert\boldsymbol{v} - f(c(\boldsymbol{v}))\rVert^2$；
- 二值输入（或 $[0, 1]$ 中的强度）配独立的 Bernoulli 输出，给出二元**交叉熵** $\ell = -\sum_j \bigl(v_j\log f_j + (1 - v_j)\log(1 - f_j)\bigr)$。

### 10.1.3. 欠完备自编码器

自编码器逼近恒等映射，而若无约束，恒等映射很容易学到。

**例 10.1.1（平凡解）** 设单元是二值阈值单元，$c(\boldsymbol{v}) = \boldsymbol{1}[W_1\boldsymbol{v} + \boldsymbol{\theta} > 0]$ 逐元素取值，编码的单元数与输入相同。取 $W_1 = W_2 = I$，$\boldsymbol{\theta} = \boldsymbol{\eta} = -0.5\cdot\boldsymbol{1}$，就能精确重构每个二值输入：输入位为 $0$ 时预激活为 $-0.5$，编码为 $0$；输入位为 $1$ 时预激活为 $0.5$，编码为 $1$；解码器重复同样的一步。损失为零，却什么也没学到。

因此有用的自编码器必须限制编码。经典的限制是瓶颈 $k < n$：*欠完备*自编码器必须发现相关的输入特征，才能把输入挤过更少的单元。在线性情形，它重新发现了**主成分分析**（[3.4.5](/3.4.5)）。

**命题 10.1.1（线性自编码器与 PCA）** 设 $X \in \mathbb{R}^{n \times m}$ 的列是中心化的训练输入，考虑线性自编码器 $\hat X = W_2W_1X$，其中 $W_1 \in \mathbb{R}^{k \times n}$，$W_2 \in \mathbb{R}^{n \times k}$，$k < n$，用平方误差 $\lVert X - W_2W_1X\rVert_{\mathrm{F}}^2$ 训练。若 $U_k$ 由 $X$ 的前 $k$ 个左奇异向量（即前 $k$ 个主方向）组成，则 $W_1 = U_k^{\mathsf T}$，$W_2 = U_k$ 是全局极小点；当第 $k$ 与第 $k+1$ 个奇异值不同时，在每个全局极小点处 $W_2W_1X = U_kU_k^{\mathsf T}X$。

**证明** 重构 $W_2W_1X$ 的秩至多为 $k$。由 Eckart–Young 定理，在 Frobenius 范数下与 $X$ 最接近的秩不超过 $k$ 的矩阵是截断奇异值分解 $U_kU_k^{\mathsf T}X$，当 $s_k > s_{k+1}$ 时它唯一。取 $W_1 = U_k^{\mathsf T}$，$W_2 = U_k$ 即达到它。$\square$

因此线性自编码器学到的是主子空间，但不一定是它的标准正交基：任何 $W_1 = AU_k^{\mathsf T}$，$W_2 = U_kA^{-1}$（$A$ 可逆）都同样好。Baldi 与 Hornik（1989）还证明了它的损失除全局极小点外没有别的局部极小点。非线性的编码器与解码器可以学习弯曲的低维流形，这正是深层自编码器比 PCA 更强的原因。

### 10.1.4. 稀疏自编码器

瓶颈并不是唯一的限制。只要每个输入只激活其中很少几个单元，编码的单元数可以很多，甚至多于输入（*过完备*）：不同的输入于是使用不同的小特征集。

**定义 10.1.2（稀疏自编码器）** **稀疏自编码器**在重构损失之外加一个惩罚项，迫使对每个输入大多数编码单元不激活。常见的惩罚有编码的 $\ell_1$ 范数 $\lambda\sum_j \lvert c_j(\boldsymbol{v})\rvert$，它像 lasso 一样给出精确的零；对 sigmoid 单元，还有 KL 稀疏惩罚

$$
\Omega = \sum_{j=1}^k D_{\mathrm{KL}}(\rho \,\Vert\, \hat\rho_j) = \sum_{j=1}^k \Bigl(\rho\log\frac{\rho}{\hat\rho_j} + (1 - \rho)\log\frac{1 - \rho}{1 - \hat\rho_j}\Bigr),
$$
其中 $\hat\rho_j$ 是单元 $j$ 在训练集上的平均激活，目标值 $\rho$ 很小（如 $0.05$）。$\ell_2$ 惩罚 $\lambda\sum_j c_j^2$ 会收缩编码，却很少使之稀疏。

$\Omega$ 是均值分别为 $\rho$ 与 $\hat\rho_j$ 的两个 Bernoulli 分布之间的 KL 散度；当 $\hat\rho_j = \rho$ 时为零，当 $\hat\rho_j \to 0$ 或 $1$ 时无界增长。带一个隐层的稀疏自编码器在自然图像的 $10 \times 10$ 图像块上训练，学到的单元对不同位置和方向的边缘有响应：（在输入范数受限的条件下）使某个单元激活最大的输入，看起来像一条局部化的有方向的边缘，很像 V1 简单细胞的感受野，也像 **CNN**（[4.7.3](/4.7.3#sec-3.7.3)）第一层的滤波器。这与**稀疏编码**（Olshausen 与 Field 1996）的结果相同。

稀疏自编码器又作为可解释性工具回到了舞台。把过完备的、有数百万单元的稀疏自编码器用于**语言模型**的**残差流**激活，可以把每个激活向量分解为少数几个活跃的特征，其中许多对应可辨认的概念（一座城市、一种编程语言、一类程序缺陷）；自 2024 年起它们已在前沿模型上训练，并出现了 top-$k$ 稀疏自编码器这类变体，恰好保留最大的 $k$ 个编码单元。

### 10.1.5. 去噪自编码器

**定义 10.1.3（去噪自编码器）** **去噪自编码器**（Vincent 等 2008）用一个随机过程把每个输入 $\boldsymbol{v}$ 破坏成 $\tilde{\boldsymbol{v}}$，例如把随机一部分分量置零或加入 Gaussian 噪声，训练它由被破坏的输入重构干净的输入，即最小化 $\mathbb{E}\,\ell\bigl(\boldsymbol{v}, f(c(\tilde{\boldsymbol{v}}))\bigr)$。

现在恒等映射不再有用，因为输入不是目标。要消除破坏，网络必须学会数据各分量之间如何相互依赖，这会得到更稳健的特征。在 Gaussian 破坏很小时，最优重构会沿对数密度的梯度，把 $\tilde{\boldsymbol{v}}$ 推向数据密度更高的区域（Vincent 2011）；这一观察在 10.6.3 节作为扩散模型的基础再次出现。

**掩码语言建模**（[4.7.7](/4.7.7#sec-7.3.2)）就是文本上的去噪自编码器：BERT 选出 15% 的词元并加以破坏，其中 80% 的被选词元换成 `[MASK]`（占全部词元的 12%），10% 换成随机词元（1.5%），10% 保持不变（1.5%）；Transformer 编码器必须根据上下文恢复原词元（"I like deep [MASK] very much" → "learning"）。图像的掩码自编码器（He 等 2022）去掉图像 75% 的图像块，再用**视觉 Transformer**重构它们。"破坏再重构"已成为**自监督学习**的两种主要形式之一，另一种是**对比学习**。

### 10.1.6. 从自编码器到生成模型

把随机编码喂给训练好的解码器，能否生成新数据？对普通自编码器，答案是否定的。编码器把训练数据的编码放在 $\mathbb{R}^k$ 中某个未知而不规则的集合上，随机取的编码，甚至两个有效编码的中点，解码出来通常是一团乱码。要采样，就得知道编码的分布。

**定义 10.1.4（生成模型）** **生成模型**是拟合**数据生成分布** $p_{\mathrm{data}}$ 的样本得到的概率分布 $p_{\boldsymbol{\theta}}$，可以从中抽取新样本。若密度可以计算（精确地或通过一个界），它是*显式*的；若只由一个采样过程给出，例如 $\boldsymbol{x} = G(\boldsymbol{z})$（$\boldsymbol{z}$ 随机），它是*隐式*的。

自回归**语言模型**（[4.7.7](/4.7.7#sec-7.4.1)）是具有精确似然的显式生成模型。本章其余部分讲连续数据（如图像）的模型：变分自编码器（显式，似然有一个下界）、生成对抗网络（隐式）和扩散模型（显式，有一个界，用迭代过程采样）。

## 10.2. 变分自编码器

### 10.2.1. 隐变量模型

变分自编码器（VAE；Kingma 与 Welling 2014，Rezende、Mohamed 与 Wierstra 2014）和自编码器一样，用一个编码器和一个解码器来训练，但它的基础是一个概率图模型。我们希望从一个简单分布 $p(\boldsymbol{z})$ 中抽取隐向量 $\boldsymbol{z}$，经解码器网络 $f(\boldsymbol{z}; \boldsymbol{\theta})$ 映成大概率看起来像训练数据的东西。手写数字的隐向量可能编码着是哪个数字、倾斜度、笔画粗细和风格的其他方面，但我们不想手工决定它编码什么。

形式上，模型是边缘密度

$$
p_{\boldsymbol{\theta}}(\boldsymbol{x}) = \int p(\boldsymbol{z})\,p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})\,\mathrm{d}\boldsymbol{z},
\tag{10.1}
$$
其中解码器提供 $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})$ 的参数，例如 $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}) = \mathcal{N}\bigl(\boldsymbol{x}; f(\boldsymbol{z}; \boldsymbol{\theta}), \sigma^2 I\bigr)$，而 $\boldsymbol{\theta}$ 用极大似然拟合。这里有两个问题。

1. 如何选 $p(\boldsymbol{z})$？VAE 取标准正态 $p(\boldsymbol{z}) = \mathcal{N}(\boldsymbol{0}, I)$。这并不构成限制：$\mathbb{R}^k$ 上的任何分布，都是标准正态在某个足够复杂的映射下的像，解码器的前几层可以学到这个映射，把相互独立的 Gaussian 坐标变成数据所需的隐因素。
2. 如何处理积分？用**蒙特卡洛方法** $p_{\boldsymbol{\theta}}(\boldsymbol{x}) \approx \frac1N\sum_{i=1}^N p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}_i)$，其中 $\boldsymbol{z}_i \sim p(\boldsymbol{z})$，是没有希望的：对几乎所有的 $\boldsymbol{z}$，解码出的图像与给定的 $\boldsymbol{x}$ 毫不相干，$p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})$ 近似为零，因此需要天文数字的 $N$。

关键思想是只对那些可能产生 $\boldsymbol{x}$ 的 $\boldsymbol{z}$ 采样。第二个网络，即编码器，输出这类编码上的分布 $q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x})$，这与**重要性抽样**（[3.5.9](/3.5.9)）的精神一致。

### 10.2.2. 证据下界

真正的后验 $p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x}) = p(\boldsymbol{z})\,p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})/p_{\boldsymbol{\theta}}(\boldsymbol{x})$ 恰是可能产生 $\boldsymbol{x}$ 的编码的分布，但它的分母是难以处理的积分 (10.1)。编码器对它做近似，近似的好坏体现在下面的恒等式中。

**命题 10.2.1** 对每个分布 $q(\boldsymbol{z} \mid \boldsymbol{x})$，

$$
\log p_{\boldsymbol{\theta}}(\boldsymbol{x}) = D_{\mathrm{KL}}\bigl(q(\boldsymbol{z} \mid \boldsymbol{x}) \,\Vert\, p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x})\bigr) + \underbrace{\mathbb{E}_{q(\boldsymbol{z} \mid \boldsymbol{x})}\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})\bigr] - D_{\mathrm{KL}}\bigl(q(\boldsymbol{z} \mid \boldsymbol{x}) \,\Vert\, p(\boldsymbol{z})\bigr)}_{\mathrm{ELBO}(\boldsymbol{\theta}, q; \boldsymbol{x})}.
$$
由于第一项非负，ELBO 是对数似然（证据）的下界，当且仅当 $q(\boldsymbol{z} \mid \boldsymbol{x}) = p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x})$ 时取等号。

**证明** 把 $\log p_{\boldsymbol{\theta}}(\boldsymbol{x})$ 写成 $\log\frac{p(\boldsymbol{z})\,p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})}{p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x})}$（对每个 $\boldsymbol{z}$ 都成立），分子分母同乘 $q(\boldsymbol{z} \mid \boldsymbol{x})$，再对 $q$ 取期望：

$$
\log p_{\boldsymbol{\theta}}(\boldsymbol{x}) = \mathbb{E}_q\Bigl[\log\frac{q(\boldsymbol{z} \mid \boldsymbol{x})}{p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x})}\Bigr] + \mathbb{E}_q\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})\bigr] - \mathbb{E}_q\Bigl[\log\frac{q(\boldsymbol{z} \mid \boldsymbol{x})}{p(\boldsymbol{z})}\Bigr].
$$
第一个与最后一个期望是两个 KL 散度，而 KL 散度非负，仅当两分布相等时为零（[3.5.6](/3.5.6#sec-6.1.3)）。$\square$

这就是 EM 算法的证据下界，只是用分解 $\log p(\boldsymbol{x}, \boldsymbol{z}) = \log p(\boldsymbol{z}) + \log p(\boldsymbol{x} \mid \boldsymbol{z})$ 写出。EM 在 E 步把 $q$ 设为精确后验；VAE 做不到，所以对解码器和带参数的 $q$ 联合最大化 ELBO。对 $q$ 最大化会使间隙 $D_{\mathrm{KL}}(q \Vert p_{\boldsymbol{\theta}}(\boldsymbol{z} \mid \boldsymbol{x}))$ 最小，编码器于是成为后验的良好近似；对 $\boldsymbol{\theta}$ 最大化则提高似然。

**定义 10.2.1（变分自编码器）** **变分自编码器**是带先验 $p(\boldsymbol{z}) = \mathcal{N}(\boldsymbol{0}, I)$ 的隐变量模型 (10.1)，配一个给出 $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})$ 的解码器网络，以及一个给出变分后验 $q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}) = \mathcal{N}\bigl(\boldsymbol{\mu}_{\boldsymbol{\phi}}(\boldsymbol{x}), \operatorname{diag}(\boldsymbol{\sigma}_{\boldsymbol{\phi}}^2(\boldsymbol{x}))\bigr)$ 的编码器网络（推断网络）。二者通过对 $\boldsymbol{\theta}$ 与 $\boldsymbol{\phi}$ 做随机梯度上升，最大化 $\sum_i \mathrm{ELBO}(\boldsymbol{\theta}, q_{\boldsymbol{\phi}}; \boldsymbol{x}^{(i)})$ 来训练。

ELBO 的两项有我们熟悉的自编码器损失的含义。$\mathbb{E}_q[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z})]$ 是（负的）重构损失：编码 $\boldsymbol{x}$，抽取一个编码，解码并比较。$D_{\mathrm{KL}}(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}) \Vert p(\boldsymbol{z}))$ 是正则项，使每个编码分布都靠近先验，从而训练数据的编码充满先验质量所在的区域，从先验中随机抽取的编码也能解码成合理的数据。一个网络一次算出每个 $\boldsymbol{x}$ 的后验近似（*摊销*推断），而不像经典变分推断那样对每个数据点单独做优化。

### 10.2.3. 重参数化技巧

重构项是关于一个依赖于 $\boldsymbol{\phi}$ 的分布的期望，而采样不可微。VAE 把随机性移到一个固定的输入中。

**命题 10.2.2（重参数化）** 若 $\boldsymbol{z} = \boldsymbol{\mu}_{\boldsymbol{\phi}}(\boldsymbol{x}) + \boldsymbol{\sigma}_{\boldsymbol{\phi}}(\boldsymbol{x}) \odot \boldsymbol{\varepsilon}$，$\boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I)$，则 $\boldsymbol{z} \sim q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x})$，且对可微的 $g$，

$$
\nabla_{\boldsymbol{\phi}}\,\mathbb{E}_{q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x})}\bigl[g(\boldsymbol{z})\bigr] = \mathbb{E}_{\boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I)}\Bigl[\nabla_{\boldsymbol{\phi}}\, g\bigl(\boldsymbol{\mu}_{\boldsymbol{\phi}}(\boldsymbol{x}) + \boldsymbol{\sigma}_{\boldsymbol{\phi}}(\boldsymbol{x}) \odot \boldsymbol{\varepsilon}\bigr)\Bigr].
$$

**证明** 标准正态向量的仿射像仍是正态的，均值为 $\boldsymbol{\mu}$，协方差为 $\operatorname{diag}(\boldsymbol{\sigma}^2)$。$\boldsymbol{\varepsilon}$ 的分布不依赖于 $\boldsymbol{\phi}$，因此（在通常的可积条件下）梯度可以移到期望内部。$\square$

每个数据点取一个 $\boldsymbol{\varepsilon}$ 的样本，就得到梯度的无偏估计，反向传播经 $\boldsymbol{\mu}$ 与 $\boldsymbol{\sigma}$ 流入编码器。另一种做法是得分函数（**REINFORCE**）估计量 $\mathbb{E}_q[g(\boldsymbol{z})\nabla_{\boldsymbol{\phi}}\log q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x})]$，它对离散的 $\boldsymbol{z}$ 也适用，但方差要大得多。KL 项则完全不需要采样。

**命题 10.2.3** 对 $\mathbb{R}^k$ 上的 $q = \mathcal{N}(\boldsymbol{\mu}, \operatorname{diag}(\boldsymbol{\sigma}^2))$，

$$
D_{\mathrm{KL}}\bigl(q \,\Vert\, \mathcal{N}(\boldsymbol{0}, I)\bigr) = \frac12\sum_{j=1}^k\bigl(\mu_j^2 + \sigma_j^2 - \log\sigma_j^2 - 1\bigr).
$$

**证明** 两个分布都按坐标分解，因此散度是对 $j$ 的求和。在一维情形，$\log\frac{q(z)}{p(z)} = -\log\sigma_j - \frac{(z - \mu_j)^2}{2\sigma_j^2} + \frac{z^2}{2}$；它在 $q$ 下的期望为 $-\log\sigma_j - \frac12 + \frac12(\sigma_j^2 + \mu_j^2)$。$\square$

```mermaid
flowchart LR
    X["输入 x"] --> E["编码器 q_φ(z | x)"]
    E --> M["均值 μ"]
    E --> S["标准差 σ"]
    N["噪声 ε ~ N(0, I)"] --> Z["z = μ + σ ⊙ ε"]
    M --> Z
    S --> Z
    Z --> D["解码器 p_θ(x | z)"]
    D --> R["重构损失"]
    M --> K["到 N(0, I) 的 KL 损失"]
    S --> K
```

把各部分合起来，训练损失就是负 ELBO，即重构损失加 KL 项。下面是用 PyTorch 对二值化的 $28 \times 28$ 图像、Bernoulli 解码器写出的代码：

```python
import torch
import torch.nn as nn
import torch.nn.functional as F


class VAE(nn.Module):
    def __init__(self, d_in=784, d_hidden=400, d_latent=20):
        super().__init__()
        self.enc = nn.Sequential(nn.Linear(d_in, d_hidden), nn.ReLU())
        self.mu = nn.Linear(d_hidden, d_latent)
        self.logvar = nn.Linear(d_hidden, d_latent)  # predict log sigma^2 for stability
        self.dec = nn.Sequential(nn.Linear(d_latent, d_hidden), nn.ReLU(),
                                 nn.Linear(d_hidden, d_in))  # Bernoulli logits

    def forward(self, x):
        h = self.enc(x)
        mu, logvar = self.mu(h), self.logvar(h)
        eps = torch.randn_like(mu)
        z = mu + torch.exp(0.5 * logvar) * eps  # reparameterization
        return self.dec(z), mu, logvar


def negative_elbo(x, logits, mu, logvar):
    rec = F.binary_cross_entropy_with_logits(logits, x, reduction="sum")
    kl = 0.5 * torch.sum(mu.pow(2) + logvar.exp() - logvar - 1)
    return (rec + kl) / x.shape[0]  # average over the batch


# generation: decode draws from the prior
# x_new = torch.sigmoid(model.dec(torch.randn(64, 20)))
```

### 10.2.4. 生成、隐空间与局限

生成时，抽取 $\boldsymbol{z} \sim \mathcal{N}(\boldsymbol{0}, I)$ 再解码；编码器只在训练时需要。由于 KL 项把训练数据的编码压进一团光滑的区域，VAE 的隐空间是规则的：沿两个输入的编码之间的直线走，解码出的是逐渐的渐变，相邻的编码解码成相似的输出。这种光滑性使 VAE 适合用于表示学习，也适合充当其他模型工作所在的隐空间。

VAE 有三个众所周知的弱点。

- *样本模糊*。方差固定的 Gaussian 解码器使重构损失成为逐像素的平方误差。当一个编码与若干张清晰图像（边缘略有平移、纹理不同）都相容时，误差在它们的平均处最小，而平均是模糊的。逐像素的损失并不衡量一幅图像是否看起来真实，这促成了 10.3 节的对抗损失。
- 后验坍塌（posterior collapse）。解码器很强大（例如自回归解码器）时，模型可以不借助隐变量就解释数据：编码器的输出等于先验，KL 项为零，$\boldsymbol{z}$ 不携带任何信息。补救办法包括把 KL 项的权重从 0 退火到 1，以及对每个隐维度允许一个最小的 KL 量（"free bits"）。
- *松的界*。ELBO 比对数似然低出后验近似的误差，对角 Gaussian $q$ 无法消除它。

给 KL 项加权 $\beta > 1$ 就是 **β-VAE**，它以重构换取更独立的隐坐标，被当作通向解缠表示（disentangled representation）的一条途径来研究：在这种表示中，每个隐坐标只控制一个变化因素。VQ-VAE（van den Oord 等 2017）把连续的 Gaussian 编码换成离散编码构成的网格，每个编码是学到的码本中最近的一项，用直通梯度训练；再加上感知损失与对抗损失（VQGAN，Esser 等 2021），它成为自回归图像生成的标准图像分词器，它的连续版本则提供潜在扩散模型的隐空间（10.6.5 节）。

### 10.2.5. 类别条件与条件 VAE

VAE 对整个数据分布采样。要控制生成什么，就要往模型里加入条件。

*类别条件 VAE*（Kingma 等 2014 的 M2 模型）有两个隐变量：一个类别标签 $y \sim \mathrm{Cat}(\boldsymbol{\pi})$，$\mathbb{P}(y = i) = \pi_i$，控制内容（10 个数字中的哪一个）；一个连续的 $\boldsymbol{z} \sim \mathcal{N}(\boldsymbol{0}, I)$ 负责其余一切（风格）。解码器是 $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, y)$，有两个编码器：$q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y)$ 与分类器 $q_{\boldsymbol{\psi}}(y \mid \boldsymbol{x})$。有标签时损失为

$$
-\mathbb{E}_{q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y)}\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, y)\bigr] + D_{\mathrm{KL}}\bigl(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y) \,\Vert\, p(\boldsymbol{z})\bigr) - \alpha\log q_{\boldsymbol{\psi}}(y \mid \boldsymbol{x}),
$$
即负 ELBO 加分类损失；没有标签时，$y$ 也是隐变量，负 ELBO 变为

$$
-\mathbb{E}_{q_{\boldsymbol{\psi}}(y \mid \boldsymbol{x})}\Bigl[\mathbb{E}_{q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y)}\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, y)\bigr] - D_{\mathrm{KL}}\bigl(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, y) \,\Vert\, p(\boldsymbol{z})\bigr)\Bigr] + D_{\mathrm{KL}}\bigl(q_{\boldsymbol{\psi}}(y \mid \boldsymbol{x}) \,\Vert\, p(y)\bigr).
$$
用少量有标签和大量无标签的样本训练，就得到半监督分类器。由于内容与风格已分离，模型可以做风格迁移：编码一幅某个数字的图像得到它的 $\boldsymbol{z}$，再配合每个标签 $y$ 解码，就以同样的笔迹画出全部十个数字。

**定义 10.2.2（条件变分自编码器）** **条件变分自编码器**（CVAE；Sohn、Lee 与 Yan 2015）对观测到的条件 $C$ 建模 $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid C)$，用三个网络：*先验网络* $p_{\boldsymbol{\psi}}(\boldsymbol{z} \mid C) = \mathcal{N}(\boldsymbol{\mu}', \operatorname{diag}(\boldsymbol{\sigma}'^2))$、*识别网络* $q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, C) = \mathcal{N}(\boldsymbol{\mu}, \operatorname{diag}(\boldsymbol{\sigma}^2))$ 和解码器 $p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, C)$，通过最大化条件 ELBO

$$
\mathbb{E}_{q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, C)}\bigl[\log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid \boldsymbol{z}, C)\bigr] - D_{\mathrm{KL}}\bigl(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}, C) \,\Vert\, p_{\boldsymbol{\psi}}(\boldsymbol{z} \mid C)\bigr) \le \log p_{\boldsymbol{\theta}}(\boldsymbol{x} \mid C)
$$
来训练。推断时，$\boldsymbol{z}$ 从先验网络中抽取，并与 $C$ 一起解码。

两个对角 Gaussian 之间的 KL 散度有闭式，是命题 10.2.3 的推广。条件可以是任何能被编码的东西：人脸图像的视觉属性（年龄、表情、发色；Attribute2Image，Yan 等 2016），或者生成对话回复时的对话上下文与期望的句子功能（疑问、祈使、陈述；Ke 等 2018）。由于先验依赖于 $C$，同一条件下 $\boldsymbol{z}$ 的不同抽样给出多样的输出，这是确定性的条件网络做不到的。

## 10.3. 生成对抗网络

### 10.3.1. 学出来的损失

VAE 的解码器被训练成使输出在每个像素上都接近目标，而这并不试图使输出看起来真实：与目标只差一个错位像素的图像，和一幅模糊图像受到同样的惩罚，尽管前者逼真而后者不然。需要的是一个衡量真实感的损失。生成对抗网络（GAN；Goodfellow 等 2014）把这个损失学出来：第二个网络，即判别器，被训练去区分真实图像与生成图像，而生成器被训练去欺骗它。

### 10.3.2. 生成器与判别器

**定义 10.3.1（生成对抗网络）** **生成对抗网络**由*生成器* $G\colon \mathbb{R}^k \to \mathbb{R}^n$ 与*判别器* $D\colon \mathbb{R}^n \to (0, 1)$ 组成：生成器把噪声 $\boldsymbol{z} \sim p(\boldsymbol{z})$（通常是 $\mathcal{N}(\boldsymbol{0}, I)$）映成样本 $\tilde{\boldsymbol{x}} = G(\boldsymbol{z})$，其分布记作 $p_g$；判别器的输出 $D(\boldsymbol{x})$ 是 $\boldsymbol{x}$ 为真实样本的估计概率。二者在价值函数

$$
V(G, D) = \mathbb{E}_{\boldsymbol{x} \sim p_{\mathrm{data}}}\bigl[\log D(\boldsymbol{x})\bigr] + \mathbb{E}_{\boldsymbol{z} \sim p(\boldsymbol{z})}\Bigl[\log\bigl(1 - D(G(\boldsymbol{z}))\bigr)\Bigr]
\tag{10.2}
$$
上训练，构成双人零和博弈 $\min_G \max_D V(G, D)$。

判别器解的是一个二分类问题，真实数据标为 1，生成数据标为 0：对 $D$ 最大化 $V$，就是最小化它的二元交叉熵损失 $\mathcal{L}_D = -V$。这个分类器的训练数据来自数据集（正例）和当前的生成器（负例）。生成器最小化 $V$，其中只有第二项依赖于 $G$：当判别器认为它的样本很可能是真实的时，它就得到奖励。生成器从不直接看到数据；关于 $p_{\mathrm{data}}$ 的全部信息都通过 $D$ 的梯度传给它。二者轮流改进：更好的判别器迫使生成器变好，生成器变好又迫使判别器更好。

**算法 10.3.1（GAN 训练）** 初始化判别器参数 $\boldsymbol{\phi}$ 与生成器参数 $\boldsymbol{\theta}$。每次训练迭代中：

1. 重复 $k$ 次（常取 $k = 1$）：从数据中抽取 $m$ 个样本 $\boldsymbol{x}^{(1)}, \dots, \boldsymbol{x}^{(m)}$，从先验中抽取 $m$ 个噪声向量 $\boldsymbol{z}^{(1)}, \dots, \boldsymbol{z}^{(m)}$，令 $\tilde{\boldsymbol{x}}^{(i)} = G_{\boldsymbol{\theta}}(\boldsymbol{z}^{(i)})$，做梯度上升
   $$
   \tilde V = \frac1m\sum_{i=1}^m \log D_{\boldsymbol{\phi}}\bigl(\boldsymbol{x}^{(i)}\bigr) + \frac1m\sum_{i=1}^m \log\bigl(1 - D_{\boldsymbol{\phi}}(\tilde{\boldsymbol{x}}^{(i)})\bigr), \qquad \boldsymbol{\phi} \leftarrow \boldsymbol{\phi} + \eta\nabla_{\boldsymbol{\phi}}\tilde V;
   $$
2. 一次：抽取 $m$ 个新的噪声向量，做梯度下降
   $$
   \tilde V_G = \frac1m\sum_{i=1}^m \log\Bigl(1 - D_{\boldsymbol{\phi}}\bigl(G_{\boldsymbol{\theta}}(\boldsymbol{z}^{(i)})\bigr)\Bigr), \qquad \boldsymbol{\theta} \leftarrow \boldsymbol{\theta} - \eta\nabla_{\boldsymbol{\theta}}\tilde V_G.
   $$

实践中，朴素的梯度步被 **Adam** 取代，第 2 步使用 10.4.2 节的非饱和损失。

### 10.3.3. 极小极大博弈及其均衡

这个博弈有解吗？解处的生成器是什么？若一对 $(G^*, D^*)$ 满足：在对方策略不变时，任何一方改变策略都不能得益，它就是 **Nash 均衡**；在零和博弈中它是 $V$ 的鞍点。按照 Goodfellow 等的做法，我们在分布空间中分析这个博弈，仿佛 $G$ 能产生任意的 $p_g$，$D$ 可以是任意函数。

**命题 10.3.1（最优判别器）** 对固定的生成器，$V(G, D)$ 在

$$
D^*_G(\boldsymbol{x}) = \frac{p_{\mathrm{data}}(\boldsymbol{x})}{p_{\mathrm{data}}(\boldsymbol{x}) + p_g(\boldsymbol{x})}
$$
处最大。

**证明** 把两个期望都写成对 $\boldsymbol{x}$ 的积分（第二个经变量替换 $\boldsymbol{x} = G(\boldsymbol{z})$），

$$
V(G, D) = \int \Bigl(p_{\mathrm{data}}(\boldsymbol{x})\log D(\boldsymbol{x}) + p_g(\boldsymbol{x})\log\bigl(1 - D(\boldsymbol{x})\bigr)\Bigr)\,\mathrm{d}\boldsymbol{x},
$$
于是可以对每个 $\boldsymbol{x}$ 分别最大化被积函数。对 $a, b > 0$，函数 $h(D) = a\log D + b\log(1 - D)$ 在 $(0, 1)$ 上有 $h'(D) = a/D - b/(1 - D)$，仅在 $D = a/(a + b)$ 处为零，且 $h$ 是凹函数，因此这就是最大值点。在两个支撑集的并集之外，$D$ 的取值无关紧要。$\square$

最优判别器是真假样本出现频率相同时 $\boldsymbol{x}$ 为真的后验概率。在数据占优的地方它接近 1，在生成器放了过多质量的地方接近 0，在两个密度一致的地方等于 $\frac12$（见下图左）。

**定义 10.3.2（Jensen–Shannon 散度）** 分布 $p$ 与 $q$ 的 **Jensen–Shannon 散度**为

$$
\operatorname{JS}(p \,\Vert\, q) = \frac12 D_{\mathrm{KL}}\Bigl(p \,\Big\Vert\, \frac{p + q}{2}\Bigr) + \frac12 D_{\mathrm{KL}}\Bigl(q \,\Big\Vert\, \frac{p + q}{2}\Bigr).
$$
它是对称的，满足 $0 \le \operatorname{JS}(p \Vert q) \le \log 2$，恰在 $p = q$ 时为零，其平方根是一个度量。

与 KL 散度不同，对任意一对分布它都是有限的：$p$ 与 $q$ 各自与包含它的混合分布比较。当两个支撑集不相交时达到最大值 $\log 2$。

**定理 10.3.1（GAN 博弈的全局最优）** 取最优判别器时，

$$
C(G) = \max_D V(G, D) = -\log 4 + 2\operatorname{JS}(p_{\mathrm{data}} \,\Vert\, p_g).
$$
因此 $C(G)$ 的全局最小值为 $-\log 4$，当且仅当 $p_g = p_{\mathrm{data}}$ 时取到，此时 $D^* \equiv \frac12$。

**证明** 把 $D^*_G$ 代入 $V$，

$$
C(G) = \mathbb{E}_{p_{\mathrm{data}}}\Bigl[\log\frac{p_{\mathrm{data}}}{p_{\mathrm{data}} + p_g}\Bigr] + \mathbb{E}_{p_g}\Bigl[\log\frac{p_g}{p_{\mathrm{data}} + p_g}\Bigr].
$$
在两个分母中都把 $p_{\mathrm{data}} + p_g$ 写成 $2 \cdot \frac{p_{\mathrm{data}} + p_g}{2}$，每一项提出一个 $-\log 2$，剩下 $D_{\mathrm{KL}}(p_{\mathrm{data}} \Vert \frac{p_{\mathrm{data}} + p_g}{2}) + D_{\mathrm{KL}}(p_g \Vert \frac{p_{\mathrm{data}} + p_g}{2}) = 2\operatorname{JS}(p_{\mathrm{data}} \Vert p_g)$。这个散度非负，仅当 $p_g = p_{\mathrm{data}}$ 时为零。$\square$

所以理想化博弈的 Nash 均衡存在，在均衡处生成器复现数据分布，判别器至多只能瞎猜。Goodfellow 等进一步证明：若每次对 $p_g$ 做足够小的更新之后都允许 $D$ 达到最优，则生成器沿凸泛函 $C$ 下降，$p_g$ 收敛到 $p_{\mathrm{data}}$：在这些假设下，GAN 训练是在最小化 Jensen–Shannon 散度。这些假设与实际相差甚远。$G$ 与 $D$ 是参数有限的网络，$V$ 关于这些参数不是凸–凹的，判别器只更新几个梯度步而没有更新到最优；10.4 节中的训练问题都源于这一差距。

![最优判别器（左）在数据密度高于生成器的地方接近 1，在生成器放了过多质量的地方接近 0，在两者一致处为 1/2。右：对平移了 theta 的两个窄正态密度，只要几乎不重叠，Jensen-Shannon 散度就平坦地停在 log 2，因而对 theta 不提供梯度，而 Wasserstein-1 距离则线性增长](./plots/gan-divergences.py)

### 10.3.4. 深度卷积 GAN

最初的 GAN 在小图像上使用全连接网络。深度卷积 GAN（DCGAN；Radford、Metz 与 Chintala 2016）在两侧都使用卷积网络，使 GAN 能用于自然图像。判别器是以 sigmoid 结尾的普通 **CNN** 分类器。生成器则把这个结构反过来：把 100 维的 $\boldsymbol{z}$ 投影并重塑为 $4 \times 4 \times 1024$ 的张量，再经四层步幅为 2 的转置卷积，使空间尺寸逐层加倍、通道数逐层减半，直到生成 $64 \times 64 \times 3$ 的图像。从 $\boldsymbol{z}$ 到图像的映射是确定性的，全部随机性都在 $\boldsymbol{z}$ 中。

转置卷积（[4.7.3](/4.7.3#sec-3.3.4)）在保持卷积的局部性与权重共享的同时做上采样。它是矩阵为带步幅卷积的矩阵之转置的线性映射，可以这样计算：在输入元素之间插入 $s - 1$ 个零，补边，再以步幅 1 做卷积。沿一个维度，大小为 $n$ 的输入、核大小 $k$、步幅 $s$、填充 $p$ 给出的输出大小为

$$
n_{\mathrm{out}} = (n - 1)s - 2p + k,
$$
例如 $k = 3$，$s = 2$，$p = 1$ 时 $3 \to 5$，是相应带步幅卷积的尺寸映射之逆。当 $k$ 不能被 $s$ 整除时，核的重叠不均匀，可能留下棋盘格伪影，因此后来的许多生成器改用最近邻缩放再接普通卷积来上采样。

Radford 等给出了使训练稳定的架构准则：

| 组件 | 准则 |
|---|---|
| 下采样与上采样 | 判别器用带步幅卷积，生成器用分数步幅（转置）卷积，不用池化 |
| 归一化 | 两个网络都用**批归一化**（生成器的输出层和判别器的输入层除外） |
| 全连接层 | 去掉，只保留 $\boldsymbol{z}$ 的投影和最后的分类 |
| 激活函数 | 生成器用 **ReLU**，输出层用 $\tanh$；判别器用 LeakyReLU |

DCGAN 的样本比当时的 VAE 清晰得多。它的隐空间也是光滑的：对 $\lambda$ 从 0 到 1 解码 $\boldsymbol{z} = (1 - \lambda)\boldsymbol{z}_1 + \lambda\boldsymbol{z}_2$，会得到两幅生成图像之间的渐变（房间里多出一扇窗，一张脸转过去），平均后的隐向量还支持类似**词向量**的算术："微笑的女人" $-$ "中性表情的女人" $+$ "中性表情的男人"解码成微笑的男人。隐空间中的这类方向是用 GAN 编辑图像的基础。

## 10.4. 训练的困难与补救

### 10.4.1. 训练不稳定与模式崩溃

GAN 的训练出了名地脆弱。损失可能振荡而不收敛，生成器也可能在多步看似有进展之后突然退化，再也恢复不了。原因在于对双人博弈做梯度下降并不是最小化：每个玩家的更新都改变对方的目标，同时更新的梯度场可能绕着均衡点旋转，而不是指向它。

**例 10.4.1（双线性博弈）** 对 $\min_x\max_y V(x, y) = xy$，唯一的均衡是 $(0, 0)$。同时的梯度步 $x \leftarrow x - \eta y$，$y \leftarrow y + \eta x$ 每一步都把到原点的距离乘以 $\sqrt{1 + \eta^2} > 1$，因此无论学习率多大，迭代点都向外盘旋。交替更新（$y$ 对新的 $x$ 作出响应）则停留在一条闭轨道上，却永不收敛（见 10.4.2 节图的右图）。

第二种失败是模式崩溃（mode collapse）：生成器只产生几种样本，甚至只有一种，忽略数据的大部分模式。在排成圆周的八个 Gaussian 的混合分布上，理想的生成器会覆盖全部八个；实际中它常常只在一个模式附近产生样本，判别器学会拒绝这个模式，生成器便跳到另一个，如此在各模式之间循环，却始终不能同时覆盖它们。生成器的目标奖励看起来真实的样本，而不奖励多样的样本，单个样本里也没有任何东西告诉判别器生成器漏掉了模式。

许多补救办法是启发式的：小批量判别，让判别器在一个批内比较样本；展开式 GAN（Metz 等 2017），让生成器针对判别器向前看的若干步更新；给两个网络不同的学习率（双时间尺度更新规则）；以及用**指数移动平均**对生成器的权重做平均。上面的 DCGAN 准则也是同类技巧。它们不能可靠地推广到更深的网络与更大的图像，有些还很难解释，所以值得到梯度中去找根本的问题。

### 10.4.2. 梯度消失与非饱和损失

把判别器写成 $D(\boldsymbol{x}) = \operatorname{sigmoid}(v(\boldsymbol{x}))$，$v$ 为 logit。训练初期生成器很差，判别器有把握地拒绝它的样本，$D(G(\boldsymbol{z})) \to 0$，$v \to -\infty$。生成器损失 $\log(1 - D) = \log(1 - \operatorname{sigmoid}(v))$ 满足

$$
\frac{\mathrm{d}}{\mathrm{d}v}\log\bigl(1 - \operatorname{sigmoid}(v)\bigr) = -\operatorname{sigmoid}(v) \to 0 \qquad (v \to -\infty),
$$
所以由链式法则 $\frac{\partial\mathcal{L}_G}{\partial\boldsymbol{x}} = \frac{\partial\mathcal{L}_G}{\partial v}\frac{\partial v}{\partial\boldsymbol{x}}$，传到生成器的梯度消失了。判别器越好，生成器学到的越少：损失*饱和*了。Goodfellow 等早已提出让生成器改为最大化 $\log D(G(\boldsymbol{z}))$。

**定义 10.4.1（非饱和生成器损失）** 非饱和生成器损失（"log-$D$ 技巧"）为

$$
\mathcal{L}_G = \mathbb{E}_{\boldsymbol{z} \sim p(\boldsymbol{z})}\bigl[-\log D(G(\boldsymbol{z}))\bigr] = \mathbb{E}_{\boldsymbol{z}}\bigl[-\log\operatorname{sigmoid}(v(G(\boldsymbol{z})))\bigr],
$$
它对 logit 的导数 $-(1 - \operatorname{sigmoid}(v))$ 在 $v \to -\infty$ 时趋于 $-1$。

现在被有把握地拒绝的样本得到的梯度最大。不动点不变，因为两种损失都在推高 $D(G(\boldsymbol{z}))$，而这一改变使训练在起步时快得多；它是实践中的默认选择。代价是生成器不再最小化 Jensen–Shannon 散度。取最优判别器时，非饱和损失的期望梯度是 $D_{\mathrm{KL}}(p_g \Vert p_{\mathrm{data}}) - 2\operatorname{JS}(p_{\mathrm{data}} \Vert p_g)$ 的梯度（Arjovsky 与 Bottou 2017）。反向 KL 项对生成不合理的样本惩罚很重，对漏掉数据的模式却惩罚很轻，这是模式崩溃的一个来源。

![左：当判别器有把握地拒绝一个生成样本时，饱和的生成器损失 log(1 - D) 是平的，而非饱和损失 -log D 在那里很陡。中：它们对 logit 的导数的大小，分别为 D 与 1 - D。右：双线性博弈 V(x, y) = xy 从 (1, 0) 出发的梯度博弈：同时更新使迭代点盘旋着远离均衡，交替更新则绕着均衡转圈](./plots/gan-dynamics.py)

### 10.4.3. Lipschitz 约束与 Wasserstein GAN

非饱和损失治的是症状。更深的问题是：真实数据（如自然图像）集中在像素空间中接近低维流形的地方，输入维数低的生成器的样本也是如此。这样的两个集合一般不相交，存在完美的判别器，而无论生成器离得多近，Jensen–Shannon 散度都等于 $\log 2$：它不提供指向数据的梯度。过拟合的判别器还会变得尖锐，除个别样本或离群点附近的陡峭过渡外几乎是常数，它的梯度指向无信息的方向。需要的是一个光滑的评论器，其梯度在生成样本与真实样本之间平缓地变化，以及一个随两个分布靠近而连续减小的分布间距离。

光滑的函数就是斜率有界的函数。若对所有 $\boldsymbol{x}_1, \boldsymbol{x}_2$ 有 $\lvert f(\boldsymbol{x}_1) - f(\boldsymbol{x}_2)\rvert \le k\lVert\boldsymbol{x}_1 - \boldsymbol{x}_2\rVert$，就说函数 $f$ 满足常数为 $k$ 的 **Lipschitz 条件**（是 $k$-Lipschitz 的）；对可微的 $f$，这当且仅当处处有 $\lVert\nabla f(\boldsymbol{x})\rVert \le k$。$k$ 越小，函数越光滑。

**定义 10.4.2（Wasserstein 距离）** 具有有限一阶矩的分布 $p$ 与 $q$ 之间的 **Wasserstein 距离**（Wasserstein-1 距离，或推土机距离）为

$$
W_1(p, q) = \inf_{\gamma \in \Pi(p, q)} \mathbb{E}_{(\boldsymbol{x}, \boldsymbol{y}) \sim \gamma}\lVert\boldsymbol{x} - \boldsymbol{y}\rVert,
$$
其中 $\Pi(p, q)$ 是边缘分布为 $p$ 与 $q$ 的联合分布（耦合）的集合：它是把 $p$ 变成 $q$ 时质量必须移动的最小平均距离，即代价为 $\lVert\boldsymbol{x} - \boldsymbol{y}\rVert$ 的**最优传输**的成本。

**例 10.4.2** 对 $\mathbb{R}$ 上的点质量 $p = \delta_0$ 与 $q = \delta_\theta$，$W_1(p, q) = \lvert\theta\rvert$，而对每个 $\theta \ne 0$，$\operatorname{JS}(p \Vert q) = \log 2$，$D_{\mathrm{KL}}(p \Vert q) = \infty$。只有 Wasserstein 距离能告诉位于 $\theta$ 的生成器该往哪个方向移动；10.3.3 节图的右图对窄 Gaussian 显示了同样的结果。

**定理 10.4.1（Kantorovich–Rubinstein 对偶）** $W_1(p, q) = \sup_{\lVert f\rVert_{\mathrm{L}} \le 1} \bigl(\mathbb{E}_{\boldsymbol{x} \sim p}[f(\boldsymbol{x})] - \mathbb{E}_{\boldsymbol{x} \sim q}[f(\boldsymbol{x})]\bigr)$，上确界取遍所有 1-Lipschitz 函数 $f$。

证明属于最优传输理论，从略。对偶形式把这个距离变成一个网络可以玩的博弈。

**定义 10.4.3（Wasserstein GAN）** **Wasserstein GAN**（WGAN；Arjovsky、Chintala 与 Bottou 2017）把判别器换成不带 sigmoid 的*评论器* $f_{\boldsymbol{\phi}}\colon \mathbb{R}^n \to \mathbb{R}$，并约束它（近似地）为 1-Lipschitz 的，求解

$$
\min_G \max_{\lVert f\rVert_{\mathrm{L}} \le 1} \mathbb{E}_{\boldsymbol{x} \sim p_{\mathrm{data}}}\bigl[f(\boldsymbol{x})\bigr] - \mathbb{E}_{\boldsymbol{z} \sim p(\boldsymbol{z})}\bigl[f(G(\boldsymbol{z}))\bigr],
$$
使生成器最小化对 $W_1(p_{\mathrm{data}}, p_g)$ 的估计。

评论器的值是一条有意义的训练曲线：它随样本质量提高而下降，这与 GAN 的损失不同；评论器还可以训练到接近最优，而不会杀死生成器的梯度。最初的 WGAN 用粗暴的办法施加约束：每次更新后把每个权重裁剪到 $[-0.01, 0.01]$，这限制了评论器的容量，并使训练对裁剪范围敏感。后来出现了控制斜率的更好办法。

- *梯度惩罚*。对所有 $\boldsymbol{x}$ 检验 $\lVert\nabla f\rVert \le 1$ 是不可能的，所以只在要紧的地方检验。WGAN-GP（Gulrajani 等 2017）在评论器损失上加
  $$
  \lambda\,\mathbb{E}_{\hat{\boldsymbol{x}}}\Bigl[\bigl(\lVert\nabla_{\hat{\boldsymbol{x}}} f(\hat{\boldsymbol{x}})\rVert - 1\bigr)^2\Bigr], \qquad \hat{\boldsymbol{x}} = u\boldsymbol{x} + (1 - u)\tilde{\boldsymbol{x}}, \quad u \sim \mathrm{U}(0, 1),
  $$
  其中 $\lambda = 10$，惩罚加在真实样本 $\boldsymbol{x}$ 与生成样本 $\tilde{\boldsymbol{x}}$ 之间直线上的随机点处：最优评论器在最优传输方案移动质量所沿的直线上，梯度范数为 1；用作者的话说，只沿这样的直线施加约束"似乎已经足够，并且在实验中得到良好的性能"。惩罚是逐样本的，因此评论器不能用批归一化（改用层归一化）。变体有只惩罚超出部分 $\max(0, \lVert\nabla f\rVert - 1)^2$，或惩罚采样点上梯度范数的最大值（Lipschitz GAN，Zhou 等 2019），它们也可以加在普通 sigmoid 判别器的 logit $v$ 上。
- *谱归一化*（Miyato 等 2018）把每个权重矩阵除以对其最大奇异值的估计（每次更新做一步幂迭代），使每一层的 Lipschitz 常数以 1 为界，因而在激活函数为 1-Lipschitz 时整个网络也以 1 为界。它代价很小，成为 GAN 判别器的标准成分。
- *$R_1$ 惩罚*（Mescheder 等 2018），即只对真实数据加的 $\frac{\gamma}{2}\mathbb{E}_{\boldsymbol{x} \sim p_{\mathrm{data}}}\lVert\nabla_{\boldsymbol{x}} v(\boldsymbol{x})\rVert^2$，使判别器在数据流形上是平坦的；有了它，在简单的例子上训练局部收敛，而没有正则化的 GAN 会振荡。StyleGAN 使用它。

有了这些正则化手段，再加上渐进式增长与基于风格的生成器（ProGAN、StyleGAN；Karras 等 2018–2021），到 2019 年 GAN 已能生成 $1024 \times 1024$ 分辨率的逼真人脸。

比较生成模型需要衡量样本质量的指标。标准的指标是 Fréchet Inception 距离（Fréchet inception distance），简称 FID（Heusel 等 2017）：用预训练的 Inception-v3 网络嵌入真实图像与生成图像，对每一组 2048 维特征拟合一个 Gaussian，再计算两个 Gaussian 之间的平方 Wasserstein-2 距离，

$$
\operatorname{FID} = \lVert\boldsymbol{\mu}_r - \boldsymbol{\mu}_g\rVert^2 + \operatorname{tr}\bigl(\Sigma_r + \Sigma_g - 2(\Sigma_r\Sigma_g)^{1/2}\bigr).
$$
越低越好；样本更逼真或更多样时 FID 都会下降。它在样本量小时有偏，并依赖于某一个 ImageNet 分类器的特征，因此近来的工作还报告用自监督特征计算的距离、分开的精确率（质量）与召回率（覆盖）分数，以及人类偏好研究。

## 10.5. 条件生成

### 10.5.1. 条件 GAN

GAN 和 VAE 一样，对整个数据分布采样。条件 GAN（Mirza 与 Osindero 2014）则从训练对 $(\boldsymbol{c}, \boldsymbol{x})$ 学习 $p(\boldsymbol{x} \mid \boldsymbol{c})$，其中 $\boldsymbol{c}$ 可以是类别标签、文本或图像。

**定义 10.5.1（条件 GAN）** 在**条件生成对抗网络**中，两个网络都接收条件：生成器产生 $\tilde{\boldsymbol{x}} = G(\boldsymbol{z}, \boldsymbol{c})$，判别器给成对的数据打分 $D(\boldsymbol{c}, \boldsymbol{x})$，判断 $\boldsymbol{x}$ 是否为真实样本*且*与 $\boldsymbol{c}$ 匹配。真实的数据对 $(\boldsymbol{c}, \boldsymbol{x})$ 是正例；生成的数据对 $(\boldsymbol{c}, \tilde{\boldsymbol{x}})$ 是负例，不匹配的真实数据对 $(\boldsymbol{c}', \boldsymbol{x})$ 也是负例，其中 $\boldsymbol{c}'$ 是不属于 $\boldsymbol{x}$ 的条件。

没有不匹配的负例，判别器就可能只判断真实感，生成器便可以无视 $\boldsymbol{c}$ 而照样获胜。在类别条件模型中，条件通过与类别有关的归一化参数进入生成器，并通过投影，即类别嵌入与图像特征的内积，进入判别器。BigGAN（Brock、Donahue 与 Simonyan 2019）借助大批量与谱归一化，把这一设计扩展到 $512 \times 512$ 的 ImageNet，并提出了*截断技巧*：采样时从截断正态中抽取 $\boldsymbol{z}$，以多样性为代价提高保真度。

### 10.5.2. 文生图 GAN

取 $\boldsymbol{c}$ 为一个句子的嵌入，条件 GAN 就能由文本生成图像。Reed 等（2016）用匹配感知的判别器训练了第一个这样的模型，把配了错误描述的真实图像作为另一类负例，由"this small bird has a pink breast and crown"之类的描述生成 $64 \times 64$ 的鸟与花的图像。StackGAN（Zhang 等 2017；StackGAN++ 2019）分阶段生成：先由文本和噪声生成形状与颜色的粗略 $64 \times 64$ 图像，再由它和文本再次生成细化的 $256 \times 256$ 图像。GigaGAN（Kang 等 2023）把文生图 GAN 扩展到十亿参数，但那时这个领域已转向扩散模型（10.6 节），后者处理开放式文本提示要好得多。

### 10.5.3. 图像到图像的翻译

当条件本身是图像时，条件 GAN 可以在图像域之间翻译：边缘图到照片，白天到夜晚，分割图到街景。有成对的训练数据时，pix2pix（Isola 等 2017）在条件 GAN 损失之外加上到目标图像的 $\ell_1$ 距离，生成器是在镜像层之间带跳跃连接的编码器–解码器（即 *U-Net*），判别器对每个局部图像块判断真假。常常并没有成对的数据：有马的照片和斑马的照片，却没有同一匹马的两种形态。

**定义 10.5.2（CycleGAN）** **CycleGAN**（Zhu 等 2017）用两个生成器 $G\colon X \to Y$ 与 $F\colon Y \to X$ 和两个判别器，从不成对的样本在域 $X$ 与 $Y$ 之间翻译，其中 $D_Y$ 判断图像是否属于 $Y$，$D_X$ 判断是否属于 $X$。它优化两个对抗目标

$$
V(G, F, D_X, D_Y) = \mathbb{E}_{\boldsymbol{y} \sim p_Y}\bigl[\log D_Y(\boldsymbol{y})\bigr] + \mathbb{E}_{\boldsymbol{x} \sim p_X}\bigl[\log(1 - D_Y(G(\boldsymbol{x})))\bigr] + \mathbb{E}_{\boldsymbol{x} \sim p_X}\bigl[\log D_X(\boldsymbol{x})\bigr] + \mathbb{E}_{\boldsymbol{y} \sim p_Y}\bigl[\log(1 - D_X(F(\boldsymbol{y})))\bigr]
$$
以及循环一致性损失

$$
\mathcal{L}_{\mathrm{cyc}}(G, F) = \mathbb{E}_{\boldsymbol{x} \sim p_X}\bigl\lVert F(G(\boldsymbol{x})) - \boldsymbol{x}\bigr\rVert_1 + \mathbb{E}_{\boldsymbol{y} \sim p_Y}\bigl\lVert G(F(\boldsymbol{y})) - \boldsymbol{y}\bigr\rVert_1,
$$
后者乘以权重 $\lambda$（通常取 10），对 $G, F$ 最小化，对 $D_X, D_Y$ 最大化。

仅有对抗损失，只要求 $G(\boldsymbol{x})$ 看起来像 $Y$ 中的某幅图像，而不要求与 $\boldsymbol{x}$ 有关；把马翻译成斑马再翻译回来必须得到原来的马，这迫使 $G$ 保留内容，只改变与域相关的外观。（正式发表的模型为稳定起见，把对数似然形式的对抗项换成了最小二乘版本。）

### 10.5.4. 用于文本的 GAN

GAN 天然适合连续数据，用于文本则很别扭。文本生成器采样离散的词元，而采样不可微，判别器的梯度无法流回生成器。SeqGAN（Yu 等 2017）把生成器视为策略，把判别器的分数视为奖励，用 **REINFORCE** 训练它；也有人用 Gumbel-softmax 对离散样本做松弛。二者都比不上极大似然的**语言模型**：奖励稀疏，梯度估计噪声大。文本生成靠自回归 Transformer（[4.7.7](/4.7.7)，[4.7.9](/4.7.9)）完成，而用学出来的评判者改进生成器的想法，则以另一种形式保留下来，即基于人类反馈的强化学习中的奖励模型。

### 10.5.5. 似然训练与对抗训练

本章的两类模型代表了训练生成模型的两种方式。

| | 极大似然（**交叉熵**） | VAE | GAN |
|---|---|---|---|
| 训练类型 | 显式似然 | 显式似然 | 对抗 |
| 目标 | 精确的对数概率 | 它的下界（ELBO） | 没有显式的概率 |
| 对象 | 每个训练样本 | 每个输入的重构 | 无；生成器被训练去欺骗判别器 |
| 典型用途 | 分类、语言模型 | 表示学习、光滑的隐空间 | 清晰的图像；其他模型中的对抗损失 |

对抗训练已成为图像生成之外的一种思维方式：自编码器（VQGAN 与潜在扩散模型的自编码器）、超分辨率与语音合成模型中都加入了对抗损失，扩散模型也借助它蒸馏成一步或少数几步的生成器。

## 10.6. 扩散模型

### 10.6.1. 前向过程

GAN 给出清晰的样本，但训练不稳定且会丢掉模式；VAE 训练稳定且覆盖数据，但样本模糊。扩散模型（Sohl-Dickstein 等 2015；Ho、Jain 与 Abbeel 2020）通过另一种分解同时得到清晰与覆盖：破坏数据很容易，那就学习一小步一小步地撤销这种破坏。一个固定的*前向过程*在许多步中给数据样本加 Gaussian 噪声，直到只剩噪声；网络学习*反向过程*，把噪声变成数据。每一步反向过程都是一个小的去噪问题，而 10.1.5 节已经说明去噪是适定的任务。

**定义 10.6.1（扩散模型）** 数据 $\boldsymbol{x}_0 \sim p_{\mathrm{data}}$ 上的**扩散模型**（去噪扩散概率模型，DDPM）使用方差调度 $0 < \beta_1 < \dots < \beta_T < 1$ 与前向 **Markov 链**

$$
q(\boldsymbol{x}_t \mid \boldsymbol{x}_{t-1}) = \mathcal{N}\bigl(\boldsymbol{x}_t; \sqrt{1 - \beta_t}\,\boldsymbol{x}_{t-1}, \beta_tI\bigr), \qquad t = 1, \dots, T,
$$
并学习一条从 $p(\boldsymbol{x}_T) = \mathcal{N}(\boldsymbol{0}, I)$ 出发的反向 Markov 链，其转移为 Gaussian，$p_{\boldsymbol{\theta}}(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t) = \mathcal{N}\bigl(\boldsymbol{x}_{t-1}; \boldsymbol{\mu}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t), \sigma_t^2I\bigr)$，均值由网络计算。

记 $\alpha_t = 1 - \beta_t$，$\bar\alpha_t = \prod_{s=1}^t \alpha_s$。乘以 $\sqrt{1 - \beta_t}$ 的缩放使数据的方差不增长，从而这条链趋于标准正态。

**命题 10.6.1** 前向过程可以直接在任意一步采样：$q(\boldsymbol{x}_t \mid \boldsymbol{x}_0) = \mathcal{N}\bigl(\boldsymbol{x}_t; \sqrt{\bar\alpha_t}\,\boldsymbol{x}_0, (1 - \bar\alpha_t)I\bigr)$，即

$$
\boldsymbol{x}_t = \sqrt{\bar\alpha_t}\,\boldsymbol{x}_0 + \sqrt{1 - \bar\alpha_t}\,\boldsymbol{\varepsilon}, \qquad \boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I).
\tag{10.3}
$$

**证明** 对 $t$ 归纳；$t = 1$ 的情形就是定义。若 $\boldsymbol{x}_{t-1} = \sqrt{\bar\alpha_{t-1}}\,\boldsymbol{x}_0 + \sqrt{1 - \bar\alpha_{t-1}}\,\bar{\boldsymbol{\varepsilon}}$，则 $\boldsymbol{x}_t = \sqrt{\alpha_t}\,\boldsymbol{x}_{t-1} + \sqrt{1 - \alpha_t}\,\boldsymbol{\varepsilon}_t = \sqrt{\bar\alpha_t}\,\boldsymbol{x}_0 + \sqrt{\alpha_t(1 - \bar\alpha_{t-1})}\,\bar{\boldsymbol{\varepsilon}} + \sqrt{1 - \alpha_t}\,\boldsymbol{\varepsilon}_t$，其中 $\bar{\boldsymbol{\varepsilon}}, \boldsymbol{\varepsilon}_t$ 是独立的标准正态向量。两个噪声项之和是正态的，协方差为 $\bigl(\alpha_t - \bar\alpha_t + 1 - \alpha_t\bigr)I = (1 - \bar\alpha_t)I$。$\square$

按 Ho 等的调度，$\beta_t$ 在 $T = 1000$ 步中从 $10^{-4}$ 线性增加到 $0.02$，信号系数 $\sqrt{\bar\alpha_t}$ 在 $t = 100$ 时为 $0.95$，$t = 500$ 时为 $0.28$，$t = 1000$ 时为 $0.006$，因此 $\boldsymbol{x}_T$ 基本上是纯噪声（见下图上排）。后来的工作使用更均匀地破坏信息的调度（Nichol 与 Dhariwal 2021 的余弦调度），并用信噪比 $\bar\alpha_t/(1 - \bar\alpha_t)$ 来描述它们。

### 10.6.2. 反向过程与噪声预测目标

扩散模型是一个隐变量模型，隐变量 $\boldsymbol{x}_1, \dots, \boldsymbol{x}_T$ 与数据维数相同，编码器 $q$ 固定，解码器 $p_{\boldsymbol{\theta}}$ 由学习得到，是编码器无需训练的层次化 VAE。通过最大化 ELBO 来训练，对这条链，ELBO 分解为对各步的求和：

$$
-\log p_{\boldsymbol{\theta}}(\boldsymbol{x}_0) \le \mathbb{E}_q\Bigl[D_{\mathrm{KL}}\bigl(q(\boldsymbol{x}_T \mid \boldsymbol{x}_0) \,\Vert\, p(\boldsymbol{x}_T)\bigr) + \sum_{t=2}^T D_{\mathrm{KL}}\bigl(q(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t, \boldsymbol{x}_0) \,\Vert\, p_{\boldsymbol{\theta}}(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t)\bigr) - \log p_{\boldsymbol{\theta}}(\boldsymbol{x}_0 \mid \boldsymbol{x}_1)\Bigr].
$$
第一项没有参数。求和中的每一项，把学到的一步反向转移与给定干净样本时前向过程的反向一步（它是 Gaussian）作比较。

**命题 10.6.2** $q(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t, \boldsymbol{x}_0) = \mathcal{N}\bigl(\boldsymbol{x}_{t-1}; \tilde{\boldsymbol{\mu}}_t(\boldsymbol{x}_t, \boldsymbol{x}_0), \tilde\beta_tI\bigr)$，其中

$$
\tilde{\boldsymbol{\mu}}_t = \frac{\sqrt{\bar\alpha_{t-1}}\,\beta_t}{1 - \bar\alpha_t}\,\boldsymbol{x}_0 + \frac{\sqrt{\alpha_t}\,(1 - \bar\alpha_{t-1})}{1 - \bar\alpha_t}\,\boldsymbol{x}_t, \qquad \tilde\beta_t = \frac{1 - \bar\alpha_{t-1}}{1 - \bar\alpha_t}\,\beta_t.
$$
若 $\boldsymbol{x}_t$ 由 (10.3) 给出，则 $\tilde{\boldsymbol{\mu}}_t = \frac{1}{\sqrt{\alpha_t}}\bigl(\boldsymbol{x}_t - \frac{\beta_t}{\sqrt{1 - \bar\alpha_t}}\,\boldsymbol{\varepsilon}\bigr)$。

**证明** 由 Bayes 公式与 Markov 性，$q(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_t, \boldsymbol{x}_0) \propto q(\boldsymbol{x}_t \mid \boldsymbol{x}_{t-1})\,q(\boldsymbol{x}_{t-1} \mid \boldsymbol{x}_0)$，这是关于 $\boldsymbol{x}_{t-1}$ 的两个 Gaussian 密度之积，分别来自 $\mathcal{N}(\sqrt{\alpha_t}\boldsymbol{x}_{t-1}, \beta_tI)$ 与 $\mathcal{N}(\sqrt{\bar\alpha_{t-1}}\boldsymbol{x}_0, (1 - \bar\alpha_{t-1})I)$。配方后，精度为 $\frac{\alpha_t}{\beta_t} + \frac{1}{1 - \bar\alpha_{t-1}} = \frac{1 - \bar\alpha_t}{\beta_t(1 - \bar\alpha_{t-1})} = \tilde\beta_t^{-1}$，均值为 $\tilde\beta_t\bigl(\frac{\sqrt{\alpha_t}}{\beta_t}\boldsymbol{x}_t + \frac{\sqrt{\bar\alpha_{t-1}}}{1 - \bar\alpha_{t-1}}\boldsymbol{x}_0\bigr)$，即 $\tilde{\boldsymbol{\mu}}_t$。代入 $\boldsymbol{x}_0 = (\boldsymbol{x}_t - \sqrt{1 - \bar\alpha_t}\,\boldsymbol{\varepsilon})/\sqrt{\bar\alpha_t}$，$\boldsymbol{x}_t$ 的系数变为 $\frac{\beta_t + \alpha_t(1 - \bar\alpha_{t-1})}{\sqrt{\alpha_t}(1 - \bar\alpha_t)} = \frac{1}{\sqrt{\alpha_t}}$，$\boldsymbol{\varepsilon}$ 的系数变为 $-\frac{\beta_t}{\sqrt{\alpha_t}\sqrt{1 - \bar\alpha_t}}$。$\square$

这个命题提示我们把反向均值也参数化成同样的形式，用一个预测 $\boldsymbol{x}_t$ 中所含噪声的网络 $\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)$：

$$
\boldsymbol{\mu}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t) = \frac{1}{\sqrt{\alpha_t}}\Bigl(\boldsymbol{x}_t - \frac{\beta_t}{\sqrt{1 - \bar\alpha_t}}\,\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)\Bigr).
$$
相差一个与 $\boldsymbol{\theta}$ 无关的常数，从 $\mathcal{N}(\tilde{\boldsymbol{\mu}}_t, \tilde\beta_tI)$ 到 $\mathcal{N}(\boldsymbol{\mu}_{\boldsymbol{\theta}}, \sigma_t^2I)$ 的 KL 散度是 $\frac{1}{2\sigma_t^2}\lVert\tilde{\boldsymbol{\mu}}_t - \boldsymbol{\mu}_{\boldsymbol{\theta}}\rVert^2$，因此 ELBO 的每一项成为加权的噪声预测误差 $\frac{\beta_t^2}{2\sigma_t^2\alpha_t(1 - \bar\alpha_t)}\,\mathbb{E}\lVert\boldsymbol{\varepsilon} - \boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)\rVert^2$。Ho 等发现去掉这些权重得到的样本更好。

**定义 10.6.2（噪声预测目标）** 简化的 DDPM 目标为

$$
\mathcal{L}_{\mathrm{simple}}(\boldsymbol{\theta}) = \mathbb{E}_{t \sim \mathrm{U}\{1, \dots, T\},\ \boldsymbol{x}_0 \sim p_{\mathrm{data}},\ \boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I)}\Bigl\lVert\boldsymbol{\varepsilon} - \boldsymbol{\varepsilon}_{\boldsymbol{\theta}}\bigl(\sqrt{\bar\alpha_t}\,\boldsymbol{x}_0 + \sqrt{1 - \bar\alpha_t}\,\boldsymbol{\varepsilon}, t\bigr)\Bigr\rVert^2.
$$

训练是一个回归：随机取一幅图像、一个随机的步和随机的噪声，按 (10.3) 给图像加噪，让网络回答加进去的是什么噪声。它就是对各噪声水平采用另一种加权的 ELBO，这种加权更看重更难的、噪声更大的步；后来的分析表明，所有常见的扩散目标都是这样的加权 ELBO（Kingma 与 Gao 2023）。网络是带**残差连接**、**组归一化**、注意力层和 $t$ 的嵌入的 U-Net，或者是 Transformer（10.6.5 节），其输入与输出的形状与数据相同。采样沿学到的链反向运行：

**算法 10.6.1（DDPM 采样）** 抽取 $\boldsymbol{x}_T \sim \mathcal{N}(\boldsymbol{0}, I)$。对 $t = T, \dots, 1$：若 $t > 1$，抽取 $\boldsymbol{w} \sim \mathcal{N}(\boldsymbol{0}, I)$，否则令 $\boldsymbol{w} = \boldsymbol{0}$，并令

$$
\boldsymbol{x}_{t-1} = \frac{1}{\sqrt{\alpha_t}}\Bigl(\boldsymbol{x}_t - \frac{\beta_t}{\sqrt{1 - \bar\alpha_t}}\,\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)\Bigr) + \sigma_t\boldsymbol{w},
$$
其中 $\sigma_t^2 = \beta_t$ 或 $\tilde\beta_t$。返回 $\boldsymbol{x}_0$。

```python
import torch
import torch.nn.functional as F

T = 1000
betas = torch.linspace(1e-4, 0.02, T)
alphas = 1 - betas
abar = torch.cumprod(alphas, dim=0)


def training_loss(model, x0):
    """model(x_t, t) predicts the noise; steps are 0-based here."""
    t = torch.randint(0, T, (x0.shape[0],))
    eps = torch.randn_like(x0)
    a = abar[t].view(-1, *([1] * (x0.dim() - 1)))  # broadcast over data dims
    xt = a.sqrt() * x0 + (1 - a).sqrt() * eps
    return F.mse_loss(model(xt, t), eps)


@torch.no_grad()
def sample(model, shape):
    x = torch.randn(shape)
    for t in reversed(range(T)):
        tt = torch.full((shape[0],), t, dtype=torch.long)
        eps = model(x, tt)
        x = (x - betas[t] / (1 - abar[t]).sqrt() * eps) / alphas[t].sqrt()
        if t > 0:
            x = x + betas[t].sqrt() * torch.randn_like(x)
    return x
```

下图把算法 10.6.1 用于二维的八个 Gaussian 的混合分布，其中用精确的噪声预测器代替训练好的网络；对 Gaussian 混合，它可以写出闭式（见下面的命题 10.6.3）。

![线性调度、T = 1000 下八个 Gaussian 混合分布上的 DDPM。上：前向过程把数据变成标准正态噪声；各簇在 t = 100 时已经模糊，到 t = 250 时消失。下：用精确的噪声预测器从纯噪声做祖先采样；圆环在反向过程的后期才形成，各簇只在最后一百步中出现](./plots/diffusion-2d.py)

### 10.6.3. 分数匹配的观点

最优的噪声预测器计算的是什么？均方误差的最小点是一个**条件期望**，所以最优的 $\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t)$ 是 $\mathbb{E}[\boldsymbol{\varepsilon} \mid \boldsymbol{x}_t]$，它与带噪数据对数密度的梯度 $\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})$ 相联系，这一文献中把后者称为*分数*（score；不要与统计学中对参数求导的**得分函数**混淆）。

**命题 10.6.3（Tweedie 公式）** 设 $q_t$ 是 $\boldsymbol{x}_t = \sqrt{\bar\alpha_t}\,\boldsymbol{x}_0 + \sqrt{1 - \bar\alpha_t}\,\boldsymbol{\varepsilon}$ 的密度，则

$$
\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x}) = -\frac{\mathbb{E}[\boldsymbol{\varepsilon} \mid \boldsymbol{x}_t = \boldsymbol{x}]}{\sqrt{1 - \bar\alpha_t}}, \qquad \mathbb{E}[\boldsymbol{x}_0 \mid \boldsymbol{x}_t = \boldsymbol{x}] = \frac{\boldsymbol{x} + (1 - \bar\alpha_t)\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})}{\sqrt{\bar\alpha_t}}.
$$

**证明** 设 $\varphi$ 是 $\mathcal{N}(\sqrt{\bar\alpha_t}\boldsymbol{x}_0, (1 - \bar\alpha_t)I)$ 关于 $\boldsymbol{x}$ 的密度，则 $q_t(\boldsymbol{x}) = \int p_{\mathrm{data}}(\boldsymbol{x}_0)\,\varphi(\boldsymbol{x})\,\mathrm{d}\boldsymbol{x}_0$，且 $\nabla_{\boldsymbol{x}}\varphi = -\frac{\boldsymbol{x} - \sqrt{\bar\alpha_t}\boldsymbol{x}_0}{1 - \bar\alpha_t}\varphi$。在积分号下求导并除以 $q_t(\boldsymbol{x})$，

$$
\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x}) = -\frac{1}{1 - \bar\alpha_t}\int \bigl(\boldsymbol{x} - \sqrt{\bar\alpha_t}\boldsymbol{x}_0\bigr)\frac{p_{\mathrm{data}}(\boldsymbol{x}_0)\,\varphi(\boldsymbol{x})}{q_t(\boldsymbol{x})}\,\mathrm{d}\boldsymbol{x}_0 = -\frac{\mathbb{E}\bigl[\boldsymbol{x}_t - \sqrt{\bar\alpha_t}\boldsymbol{x}_0 \mid \boldsymbol{x}_t = \boldsymbol{x}\bigr]}{1 - \bar\alpha_t},
$$
因为那个分式正是给定 $\boldsymbol{x}_t = \boldsymbol{x}$ 时 $\boldsymbol{x}_0$ 的后验密度。分子是 $\sqrt{1 - \bar\alpha_t}\,\mathbb{E}[\boldsymbol{\varepsilon} \mid \boldsymbol{x}_t = \boldsymbol{x}]$。第二个公式对 (10.3) 取条件期望即得。$\square$

于是训练好的噪声预测器是分数的一个缩放估计，$\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}, t) \approx -\sqrt{1 - \bar\alpha_t}\,\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})$，训练它就是去噪分数匹配（denoising score matching）（Vincent 2011）：通过学习去噪来拟合被噪声扰动的分布的分数，恰是 10.1.5 节的去噪自编码器在多个噪声水平上的版本。Song 与 Ermon（2019）从分数的一侧得到了同样的模型，他们用 Langevin 动力学采样，即在递减的噪声水平上对 $\log q_t$ 做梯度上升再加噪声。

Song 等（2021）在连续时间中统一了这两种观点。随着步数增多，前向链成为由 **Brown 运动**驱动的随机微分方程 $\mathrm{d}\boldsymbol{x} = \boldsymbol{f}(\boldsymbol{x}, t)\,\mathrm{d}t + g(t)\,\mathrm{d}\boldsymbol{w}$，其逆时过程仍是扩散过程，$\mathrm{d}\boldsymbol{x} = \bigl(\boldsymbol{f} - g^2\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})\bigr)\mathrm{d}t + g\,\mathrm{d}\bar{\boldsymbol{w}}$，它只需要分数。此外，确定性的*概率流***常微分方程** $\frac{\mathrm{d}\boldsymbol{x}}{\mathrm{d}t} = \boldsymbol{f} - \frac12 g^2\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x})$ 在每个时刻有相同的边缘密度 $q_t$。用好的 ODE 求解器对它积分，只需 10–50 次网络求值而不是 1000 次就能生成样本（DDIM，Song、Meng 与 Ermon 2021，就是这样一种确定性采样器；DPM-Solver 是高阶的采样器），它把每个噪声向量映成唯一的图像，还允许精确计算似然。蒸馏（包括一致性模型与对抗蒸馏）把采样进一步减少到几步甚至一步。

### 10.6.4. 引导

条件扩散模型把条件 $\boldsymbol{c}$（一个类别，或通过**交叉注意力**输入的文本嵌入）输入网络，$\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t, \boldsymbol{c})$。这样训练出来的模型只是松散地遵循条件。引导使这种遵循更强。由 Bayes 公式，$\nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x} \mid \boldsymbol{c}) = \nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{x}) + \nabla_{\boldsymbol{x}}\log q_t(\boldsymbol{c} \mid \boldsymbol{x})$，*分类器引导*（Dhariwal 与 Nichol 2021）用一个在带噪图像上训练的分类器放大第二项。下面的技巧避免了单独训练分类器。

**定义 10.6.3（无分类器引导）** 在**无分类器引导**（Ho 与 Salimans 2022）中，一个网络同时被有条件和无条件地训练，做法是在随机 10–20% 的训练样本中把 $\boldsymbol{c}$ 换成空标记 $\varnothing$。采样时的噪声预测为

$$
\tilde{\boldsymbol{\varepsilon}}(\boldsymbol{x}_t, t, \boldsymbol{c}) = \boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t, \varnothing) + w\bigl(\boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t, \boldsymbol{c}) - \boldsymbol{\varepsilon}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t, \varnothing)\bigr)
$$
其中引导强度 $w \ge 0$。

用分数来说，引导后的预测是 $\nabla\log q_t(\boldsymbol{x}) + w\,\nabla\log q_t(\boldsymbol{c} \mid \boldsymbol{x})$，即 $q_t(\boldsymbol{x})\,q_t(\boldsymbol{c} \mid \boldsymbol{x})^w$ 的分数：$w = 0$ 忽略条件，$w = 1$ 是普通的条件采样，$w > 1$ 则使样本集中在条件明确的地方，以多样性为代价提高保真度与对提示的符合程度。（被倾斜的带噪密度并不恰是某一个被倾斜的数据分布加噪后的结果，所以这种解释只是近似的。）文生图模型通常取 $w$ 在 3 到 8 之间。无分类器引导使每一步的成本翻倍，但几乎所有条件扩散模型都在使用它；同样的"远离无条件或较弱预测"的外推还出现在其他场合，例如用负提示代替 $\varnothing$。

![八个 Gaussian 混合分布上的无分类器引导，其中条件选出右侧的三个分量（绿色圆圈）。无条件采样（w = 0）覆盖全部八个；w = 1 从条件分布采样；更大的 w 把样本从另一类的分量处拉开，并集中到中间的分量上，多样性降低](./plots/guidance.py)

### 10.6.5. 潜在扩散与扩散 Transformer

在像素空间做扩散代价很高：众多采样步中的每一步都要在全分辨率上运行大网络，而大部分容量花在了难以察觉的细节上。潜在扩散模型（latent diffusion）（Rombach 等 2022）把这两件事分开。一个自编码器只训练一次，用重构损失、感知损失、对抗损失和一个小的 KL 或向量量化惩罚，把图像每边压缩 8 倍（$512 \times 512 \times 3$ 的图像压成 $64 \times 64 \times 4$ 的隐变量），同时在感知上保持完好；扩散模型完全在隐空间中训练和采样，解码器再把最终的隐变量映成像素。最初的潜在扩散模型使用带交叉注意力层的 U-Net，这些层关注文本编码器的词元嵌入；Stable Diffusion（2022）是最著名的实例。

扩散 Transformer（DiT；Peebles 与 Xie 2023）用作用在隐变量图像块上的**视觉 Transformer** 取代 U-Net，时间步与条件通过自适应层归一化注入。与语言模型一样，它们随规模可预测地改进。2024 年以来的文生图系统（Stable Diffusion 3、FLUX 等）使用文本词元与图像词元共同相互关注的 Transformer，用下面的流匹配目标训练；视频生成器则把同一套方法用于由 3-D 自编码器得到的视频隐变量的时空图像块（Sora，2024；开源模型如 Wan，2025）。[4.7.11](/4.7.11) 的多模态模型就是以文本和图像为条件来驱动这些生成器的。

### 10.6.6. 流匹配

流匹配（Lipman 等 2023；Liu、Gong 与 Liu 2023，"整流流"；Albergo 与 Vanden-Eijnden 2023）通过更直接的途径得到同类的模型。不用加噪链与 ELBO，而是选定数据与噪声之间的路径，沿路径回归速度。

**定义 10.6.4（流匹配）** 在采用线性路径的（条件）**流匹配**中，数据样本 $\boldsymbol{x}_0$ 与噪声 $\boldsymbol{\varepsilon} \sim \mathcal{N}(\boldsymbol{0}, I)$ 由 $\boldsymbol{x}_t = (1 - t)\boldsymbol{x}_0 + t\boldsymbol{\varepsilon}$（$t \in [0, 1]$）连接，其速度为 $\boldsymbol{\varepsilon} - \boldsymbol{x}_0$。网络 $\boldsymbol{v}_{\boldsymbol{\theta}}(\boldsymbol{x}, t)$ 通过

$$
\mathcal{L}_{\mathrm{FM}}(\boldsymbol{\theta}) = \mathbb{E}_{t \sim \mathrm{U}(0, 1),\ \boldsymbol{x}_0,\ \boldsymbol{\varepsilon}}\bigl\lVert\boldsymbol{v}_{\boldsymbol{\theta}}(\boldsymbol{x}_t, t) - (\boldsymbol{\varepsilon} - \boldsymbol{x}_0)\bigr\rVert^2
$$
训练，样本则通过对 $\frac{\mathrm{d}\boldsymbol{x}}{\mathrm{d}t} = \boldsymbol{v}_{\boldsymbol{\theta}}(\boldsymbol{x}, t)$ 从 $t = 1$（$\boldsymbol{x}_1 \sim \mathcal{N}(\boldsymbol{0}, I)$）积分到 $t = 0$ 而生成。

每个回归目标 $\boldsymbol{\varepsilon} - \boldsymbol{x}_0$ 只属于一对样本，不同对的路径会交叉，所以没有哪个向量场能让每个样本都沿自己的直线运动。最小点是平均值 $\boldsymbol{v}^*(\boldsymbol{x}, t) = \mathbb{E}[\boldsymbol{\varepsilon} - \boldsymbol{x}_0 \mid \boldsymbol{x}_t = \boldsymbol{x}]$，而流匹配的核心结果是：这个平均后的场能正确地输运边缘分布：以速度 $\boldsymbol{v}^*$ 的 ODE 从 $t = 1$ 时的 $\mathcal{N}(\boldsymbol{0}, I)$ 出发，在每个 $t$ 处都具有 $\boldsymbol{x}_t$ 的分布，特别地在 $t = 0$ 处是 $p_{\mathrm{data}}$。（边缘密度与 $\boldsymbol{v}^*$ 满足连续性方程，因为每条条件路径都满足，而该方程是线性的。）

它与扩散的联系很紧密。路径 $\boldsymbol{x}_t$ 是一个前向加噪过程，信号系数为 $1 - t$，噪声系数为 $t$，而不是 $\sqrt{\bar\alpha_t}$ 与 $\sqrt{1 - \bar\alpha_t}$；按命题 10.6.3 的推理，最优速度是噪声预测与数据预测的线性组合，$\boldsymbol{v}^* = \mathbb{E}[\boldsymbol{\varepsilon} \mid \boldsymbol{x}_t] - \mathbb{E}[\boldsymbol{x}_0 \mid \boldsymbol{x}_t]$；这个 ODE 是一个概率流 ODE。变化的是参数化、对各噪声水平的加权以及路径。更直的路径需要更少的积分步，而"reflow"（在噪声与由它生成的样本所成的对上重新训练）把路径拉得更直。训练代码只有几行：

```python
def flow_matching_loss(model, x0):
    t = torch.rand(x0.shape[0]).view(-1, *([1] * (x0.dim() - 1)))
    eps = torch.randn_like(x0)
    xt = (1 - t) * x0 + t * eps
    return F.mse_loss(model(xt, t.flatten()), eps - x0)
```

### 10.6.7. 比较

| | VAE | GAN | 扩散与流匹配 | 自回归模型 |
|---|---|---|---|---|
| 训练目标 | ELBO（重构 + KL） | 对抗极小极大博弈 | 去噪或速度回归（加权 ELBO） | 精确的对数似然（交叉熵） |
| 似然 | 下界 | 无 | 下界，或经 ODE 得到精确值 | 精确 |
| 样本质量 | 图像模糊 | 清晰 | 清晰，当前最优 | 用离散词元时清晰 |
| 模式覆盖 | 好 | 易模式崩溃 | 好 | 好 |
| 采样成本 | 一次网络前向 | 一次网络前向 | 10–1000 次（蒸馏后更少） | 每个词元一次 |
| 训练稳定性 | 稳定 | 微妙 | 稳定 | 稳定 |
| 隐空间 | 低维、光滑 | 低维、光滑 | 与数据同维（或自编码器的隐空间） | 无 |
| 2026 年的主要用途 | 潜在扩散的自编码器、表示学习 | 自编码器与蒸馏中的对抗损失；快速的专用生成器 | 图像、视频、音频、分子与蛋白质结构 | 文本、代码；经离散词元的图像 |

没有哪一类模型样样俱全：高质量、模式覆盖和快速采样构成一个"三难困境"（Xiao 等 2022），GAN 擅长质量与速度，VAE 擅长覆盖与速度，扩散模型擅长质量与覆盖。当前的系统把它们结合起来：带对抗损失的类 VAE 自编码器定义隐空间，扩散或流模型在其中生成，而蒸馏（常常借助对抗损失）减少步数。

## 小结

- 自编码器经过一个编码来重构输入（定义 10.1.1）。需要某种约束以避免恒等映射（例 10.1.1）：瓶颈（线性自编码器学到主子空间，命题 10.1.1）、稀疏惩罚（定义 10.1.2；图像块上的边缘检测器，语言模型的可解释特征），或被破坏的输入（定义 10.1.3；掩码语言建模与掩码自编码器都是去噪自编码器）。
- 生成模型可以采样（定义 10.1.4）。普通自编码器不能，因为有效编码的分布未知。
- VAE 是带先验 $\mathcal{N}(\boldsymbol{0}, I)$ 的隐变量模型，由编码器近似后验（定义 10.2.1）。它最大化 ELBO，即 $\log p_{\boldsymbol{\theta}}(\boldsymbol{x})$ 减去 $q$ 到真后验的 KL 散度（命题 10.2.1）：重构项减去 $D_{\mathrm{KL}}(q_{\boldsymbol{\phi}}(\boldsymbol{z} \mid \boldsymbol{x}) \Vert p(\boldsymbol{z}))$，并借助重参数化 $\boldsymbol{z} = \boldsymbol{\mu} + \boldsymbol{\sigma} \odot \boldsymbol{\varepsilon}$（命题 10.2.2）和闭式的 Gaussian KL（命题 10.2.3）。它的隐空间光滑，样本模糊。类别条件 VAE 分离内容与风格；CVAE（定义 10.2.2）加入先验网络 $p(\boldsymbol{z} \mid C)$。
- GAN 在 $V(G, D)$ 上训练生成器与判别器（定义 10.3.1，算法 10.3.1）。最优判别器是 $p_{\mathrm{data}}/(p_{\mathrm{data}} + p_g)$（命题 10.3.1）；面对它，生成器最小化 $2\operatorname{JS}(p_{\mathrm{data}} \Vert p_g) - \log 4$，均衡为 $p_g = p_{\mathrm{data}}$（定理 10.3.1）。DCGAN 在判别器中用卷积，在生成器中用转置卷积。
- GAN 训练不稳定（例 10.4.1），且易模式崩溃。饱和损失使梯度消失，非饱和损失 $-\log D(G(\boldsymbol{z}))$（定义 10.4.1）解决了这一点，却不再最小化 JS。支撑集不相交时 JS 为常数；Wasserstein 距离（定义 10.4.2）及其关于 1-Lipschitz 评论器的对偶（定理 10.4.1）给出 WGAN（定义 10.4.3），Lipschitz 约束用梯度惩罚或谱归一化实现。FID 衡量样本质量。
- 条件 GAN 给两个网络都提供条件，并以不匹配的数据对为负例（定义 10.5.1）；它们能由标签和文本生成图像，也能翻译图像，数据不成对时用循环一致性（CycleGAN，定义 10.5.2）。文本是离散的，不用 GAN 生成。
- 扩散模型用固定的 Gaussian Markov 链给数据加噪，边缘分布有闭式（定义 10.6.1，命题 10.6.1），并通过预测所加的噪声来学习反向过程（定义 10.6.2，算法 10.6.1），这是重新加权的 ELBO。噪声预测器估计分数（Tweedie 公式，命题 10.6.3），这把扩散与去噪分数匹配、随机微分方程和快速的 ODE 采样器联系起来。无分类器引导（定义 10.6.3）以多样性换保真度；潜在扩散与扩散 Transformer 使模型高效且可扩展；流匹配（定义 10.6.4）回归数据与噪声之间直线路径的速度，是当前图像与视频生成器的目标。

## 思考题

1. 为什么 VAE 不能把编码器的方差缩到零而变成普通的自编码器，尽管确定性的编码会使重构更容易？

   **答** 命题 10.2.3 中的 KL 项含有 $-\frac12\log\sigma_j^2$，当 $\sigma_j \to 0$ 时它趋于 $+\infty$，所以确定性的编码代价无穷大。编码器必须在 $\boldsymbol{z}$ 中保留足够的噪声，才能靠近先验；于是相邻的编码必须解码成相似的输出，这正是隐空间光滑、先验可以被采样的原因。反过来，解码器不用的维度会被精确地推向先验（$\mu_j = 0$，$\sigma_j = 1$），在那里它们的 KL 代价消失。

2. 在取最优判别器的 GAN 博弈中，当 $p_g$ 与 $p_{\mathrm{data}}$ 的支撑集不相交时，计算 $C(G)$，并说明这对训练意味着什么。

   **答** 支撑集不相交时，在 $p_{\mathrm{data}}$ 的支撑集上 $D^* = 1$，在 $p_g$ 的支撑集上 $D^* = 0$，所以 $V$ 的两个对数项都为零，$C(G) = 0 = -\log 4 + 2\log 2$：Jensen–Shannon 散度取到最大值 $\log 2$。只要支撑集保持不相交，生成器把样本移得更靠近数据，这个值也不变，因此 $C(G)$ 对生成器的梯度为零。由于图像和生成样本都集中在低维流形附近，支撑集不相交是典型情形；这促成了 Wasserstein 距离，它随两个分布靠近而连续减小（例 10.4.2）。

3. 对 Ho 等的线性调度（$\beta_t$ 从 $10^{-4}$ 到 $0.02$，$T = 1000$），估计 $\bar\alpha_T$ 以及 $t = T$ 时剩余的信号振幅比例。若调度结束时 $\bar\alpha_T$ 明显大于零，会发生什么？

   **答** $\log\bar\alpha_T = \sum_t\log(1 - \beta_t) \approx -\sum_t\beta_t - \frac12\sum_t\beta_t^2 \approx -10.05 - 0.07 = -10.12$，因为 $\sum_t\beta_t = 1000 \cdot \frac{10^{-4} + 0.02}{2} = 10.05$，而 $\beta_t^2$ 的均值约为 $0.02^2/3$。所以 $\bar\alpha_T \approx 4 \times 10^{-5}$，信号振幅 $\sqrt{\bar\alpha_T} \approx 0.006$。若 $\bar\alpha_T$ 明显为正，则 $t = T$ 处的训练输入仍含有关于数据的信息（例如图像的平均亮度），而采样却从纯噪声出发；这种不匹配使模型无法生成例如非常暗或非常亮的图像，一些当前的模型因此重新缩放调度，使信噪比恰在 $t = T$ 处为零。

4. 证明：在分数层面上，尺度为 $w$ 的无分类器引导相当于从正比于 $q_t(\boldsymbol{x} \mid \boldsymbol{c})^w\,q_t(\boldsymbol{x})^{1 - w}$ 的密度采样，并解释为什么大的 $w$ 会降低多样性。

   **答** 由于 $\boldsymbol{\varepsilon} = -\sqrt{1 - \bar\alpha_t}\,\nabla\log q_t$，引导后的预测对应的分数是 $(1 - w)\nabla\log q_t(\boldsymbol{x}) + w\nabla\log q_t(\boldsymbol{x} \mid \boldsymbol{c}) = \nabla\log\bigl(q_t(\boldsymbol{x})^{1 - w}q_t(\boldsymbol{x} \mid \boldsymbol{c})^w\bigr)$，而由 Bayes 公式 $q_t(\boldsymbol{x})^{1 - w}q_t(\boldsymbol{x} \mid \boldsymbol{c})^w \propto q_t(\boldsymbol{x})\,q_t(\boldsymbol{c} \mid \boldsymbol{x})^w$。当 $w > 1$ 时，因子 $q_t(\boldsymbol{c} \mid \boldsymbol{x})^w$ 使分类器概率变尖：$\boldsymbol{c}$ 只是中等可能的区域，相对于 $\boldsymbol{c}$ 几乎确定的区域被压低，所以样本集中在该条件最典型的例子上（在引导图中，集中在离另一类最远的分量上），条件分布的多样性丧失了。
