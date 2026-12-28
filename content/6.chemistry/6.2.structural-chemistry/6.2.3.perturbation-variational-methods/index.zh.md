---
title: 近似方法：微扰理论与变分法
description: 定态非简并微扰理论的逐级方程、能量的一阶与二阶修正、波函数的一阶修正与闭合近似；含时微扰理论、跃迁偶极矩与电偶极选择定则；变分原理、参数变分与 Ritz 线性变分法、久期方程与久期行列式。
---

[6.2.2](/6.2.2) 的模型都能精确求解，但只要体系中有两个以上相互作用的粒子（例如氦原子），Schrödinger 方程就不再有解析解，量子化学中的绝大多数问题都只能近似求解。本章介绍两类基本的近似方法。微扰理论从一个已经解出的参考体系出发，把真实体系与它的差别当作小的修正逐级计算；它的含时形式给出光与分子相互作用的跃迁概率，从而给出光谱的选择定则。变分法则把能量的期望值作为试探波函数的泛函，在给定的函数形式中寻找使能量最低的解，它的线性形式（Ritz 方法）导出久期方程，是分子轨道理论与几乎全部量子化学计算方法的出发点。[6.2.5](/6.2.5) 将用这两种方法处理氦原子，[6.2.7](/6.2.7) 与 [6.2.12](/6.2.12) 用线性变分法处理分子，[6.2.14](/6.2.14) 介绍以它们为基础的现代量子化学方法。

## 3.1. 定态非简并微扰理论

### 3.1.1. 展开与逐级方程

若真实体系的哈密顿量 $\hat H$ 与某个参考体系的 $\hat H^{(0)}$ 相差很小，而 $\hat H^{(0)}$ 的全部本征函数与本征值都已求得，就可以用微扰理论（perturbation theory）近似求解 $\hat H$。例如非谐振子可以取谐振子为参考体系，弱外场中的原子、分子可以取无外场时的原子、分子为参考体系。参考体系的本征方程记为

$$
\hat H^{(0)}\lvert n\rangle=E_n^{(0)}\lvert n\rangle,\qquad n=0,1,2,\dots,
$$
$\{\lvert n\rangle\}$ 是正交归一的完备集，也记作 $\psi_n^{(0)}$。下面求态 $\lvert0\rangle$ 的修正；标号 0 只是一个记号，不一定指基态，可以换成任意一个态。本节假定 $E_0^{(0)}$ 非简并。

记号约定：上标 $(k)$ 表示微扰的阶数，下标表示态。零阶的 $E_n^{(0)}$、$\psi_n^{(0)}$ 已知，$k>0$ 阶的量待求。把真实体系的哈密顿量写成

$$
\hat H=\hat H^{(0)}+\lambda\hat H^{(1)}+\lambda^2\hat H^{(2)}+\cdots,
$$
参数 $\lambda$ 标记阶数：通过 $\lambda$ 的幂可以识别各阶的项，完成推导后令 $\lambda=1$。相应地展开待求的本征函数与本征值：

$$
\psi_0=\psi_0^{(0)}+\lambda\psi_0^{(1)}+\lambda^2\psi_0^{(2)}+\cdots,\qquad E_0=E_0^{(0)}+\lambda E_0^{(1)}+\lambda^2E_0^{(2)}+\cdots,
$$
$E_0^{(1)}$、$E_0^{(2)}$ 分别称为能量的一阶修正与二阶修正。代入 $\hat H\psi_0=E_0\psi_0$ 并按 $\lambda$ 的幂合并。$\lambda$ 可以任意小，各次幂的系数必须分别为零，得到逐级方程：

$$
\begin{aligned}
\lambda^0:&\quad\hat H^{(0)}\psi_0^{(0)}=E_0^{(0)}\psi_0^{(0)},\\
\lambda^1:&\quad\big(\hat H^{(0)}-E_0^{(0)}\big)\psi_0^{(1)}=\big(E_0^{(1)}-\hat H^{(1)}\big)\psi_0^{(0)},\\
\lambda^2:&\quad\big(\hat H^{(0)}-E_0^{(0)}\big)\psi_0^{(2)}=\big(E_0^{(2)}-\hat H^{(2)}\big)\psi_0^{(0)}+\big(E_0^{(1)}-\hat H^{(1)}\big)\psi_0^{(1)}.
\end{aligned}
$$
零阶方程就是已知的参考体系。每一阶方程中，左边是本阶的未知波函数，右边只含更低阶的量与本阶的能量修正。

### 3.1.2. 能量的一阶修正

**定理 3.1.1** 能量的一阶修正等于一阶微扰在参考态中的期望值：

$$
E_0^{(1)}=\langle0\vert\hat H^{(1)}\vert0\rangle\equiv H_{00}^{(1)}.
\tag{3.1}
$$

**证明** 用参考体系的完备集展开一阶修正，$\psi_0^{(1)}=\sum_nc_n\lvert n\rangle$，代入一阶方程：

$$
\sum_nc_n\big(E_n^{(0)}-E_0^{(0)}\big)\lvert n\rangle=\big(E_0^{(1)}-\hat H^{(1)}\big)\lvert0\rangle .
\tag{3.2}
$$
两边左乘 $\langle0\rvert$。左边 $n=0$ 的项因 $E_0^{(0)}-E_0^{(0)}=0$ 为零，$n\ne0$ 的项因 $\langle0\vert n\rangle=0$ 为零；右边为 $E_0^{(1)}-\langle0\vert\hat H^{(1)}\vert0\rangle$。$\square$

一个形象的比喻：在振动的琴弦上轻压一点会改变它的频率，压在节点上没有影响，压在波腹上影响最大。一阶修正就是微扰按无微扰态的概率密度 $\lvert\psi_0^{(0)}\rvert^2$ 加权的平均值。若 $H_{mm}^{(1)}=0$，态 $\lvert m\rangle$ 没有一阶的能量修正。

**例 3.1.1** 在长为 $L$ 的一维箱中央引入一个宽 $a$、高 $\varepsilon$ 的小台阶：

$$
\hat H^{(1)}=\begin{cases}\varepsilon,&\frac12(L-a)\le x\le\frac12(L+a),\\0,&\text{其他}.\end{cases}
$$
求第 $n$ 个能级的一阶修正。

由 (3.1) 与 $\psi_n=\sqrt{2/L}\sin(n\pi x/L)$，

$$
E_n^{(1)}=\frac{2\varepsilon}{L}\int_{(L-a)/2}^{(L+a)/2}\sin^2\frac{n\pi x}{L}\,\mathrm{d}x=\varepsilon\Big[\frac aL-\frac{(-1)^n}{n\pi}\sin\frac{n\pi a}{L}\Big].
$$
取 $a=L/10$：$E_1^{(1)}=0.1984\,\varepsilon$，$E_2^{(1)}=0.0065\,\varepsilon$。台阶正好位于 $n=2$ 态的节点附近，对它几乎没有影响；而 $n=1$ 态在中央取极大，受影响最大。下图把一阶、二阶结果与数值精确解比较：台阶越高，一阶近似越差，二阶修正（§3.1.4）使 $n=1$ 的能量下降，在 $\varepsilon$ 达到几个 $E_1$ 之前都与精确解吻合。

![箱中央台阶势引起的能量移动 ΔEₙ/ε 随台阶高度的变化：实线为在 160 个箱中粒子本征函数上对角化的精确结果，虚线为一阶修正，点线为加上二阶修正的结果](./plots/step-perturbation.py)

### 3.1.3. 波函数的一阶修正

**定理 3.1.2** 不计简并时，波函数的一阶修正为

$$
\psi_0^{(1)}=\sum_{k\ne0}\frac{H_{k0}^{(1)}}{E_0^{(0)}-E_k^{(0)}}\,\psi_k^{(0)},\qquad H_{k0}^{(1)}=\langle k\vert\hat H^{(1)}\vert0\rangle .
\tag{3.3}
$$

**证明** 把 (3.2) 两边左乘 $\langle k\rvert$（$k\ne0$），左边由正交性只剩 $c_k\big(E_k^{(0)}-E_0^{(0)}\big)$，右边为 $-\langle k\vert\hat H^{(1)}\vert0\rangle$。非简并时 $E_k^{(0)}\ne E_0^{(0)}$，可以相除。系数 $c_0$ 不由一阶方程决定，取 $c_0=0$ 可使 $\psi_0^{(0)}+\psi_0^{(1)}$ 在一阶精度内保持归一化。$\square$

微扰后的波函数是在参考态中混入其他参考态得到的。这种混合常被形象地说成"微扰诱导参考态向其他态的虚跃迁"，但这只是比喻，实际上只是用参考态的线性组合来描述态的变形。由 (3.3)：

- $H_{k0}^{(1)}=0$ 的态 $\lvert k\rangle$ 不参与混合（通常是对称性的要求，见 [6.2.11](/6.2.11)）；
- 矩阵元相近时，能量与 $E_0^{(0)}$ 越接近的态混入越多。

若 $E_0^{(0)}$ 简并，(3.3) 的分母为零，非简并理论失效。这时要先在简并子空间中把 $\hat H^{(1)}$ 对角化，选出合适的零阶波函数（简并微扰理论），Stark 效应等问题就是这样处理的（[6.2.6](/6.2.6)）。

### 3.1.4. 能量的二阶修正

**定理 3.1.3** 能量的二阶修正为

$$
E_0^{(2)}=H_{00}^{(2)}+\sum_{n\ne0}\frac{H_{0n}^{(1)}H_{n0}^{(1)}}{E_0^{(0)}-E_n^{(0)}}=H_{00}^{(2)}+\sum_{n\ne0}\frac{\big\lvert H_{0n}^{(1)}\big\rvert^2}{E_0^{(0)}-E_n^{(0)}}.
\tag{3.4}
$$

**证明** 展开 $\psi_0^{(2)}=\sum_nb_n\lvert n\rangle$，与 $\psi_0^{(1)}=\sum_nc_n\lvert n\rangle$ 一起代入二阶方程，

$$
\sum_nb_n\big(E_n^{(0)}-E_0^{(0)}\big)\lvert n\rangle=\big(E_0^{(2)}-\hat H^{(2)}\big)\lvert0\rangle+\sum_nc_n\big(E_0^{(1)}-\hat H^{(1)}\big)\lvert n\rangle .
$$
左乘 $\langle0\rvert$，左边为零（理由同定理 3.1.1）。右边第一项为 $E_0^{(2)}-H_{00}^{(2)}$；求和中 $n=0$ 的项为 $c_0\big(E_0^{(1)}-H_{00}^{(1)}\big)=0$，$n\ne0$ 的项为 $-\sum_{n\ne0}c_nH_{0n}^{(1)}$。于是 $E_0^{(2)}=H_{00}^{(2)}+\sum_{n\ne0}c_nH_{0n}^{(1)}$，代入 (3.3) 的 $c_n$ 即得。最后一步用了 $\hat H^{(1)}$ 的厄米性，$H_{n0}^{(1)}=H_{0n}^{(1)*}$。$\square$

- 第一项是二阶微扰在参考态中的平均值，与一阶修正类似；许多问题中没有二阶微扰，这一项为零。
- 第二项可以理解为一阶微扰在一阶畸变后的波函数中的平均值（一阶 × 一阶 = 二阶）。
- 不少体系的一阶修正 $H_{00}^{(1)}=0$（例如电场中无偶极矩的原子），必须计算二阶修正。
- 若 $\lvert0\rangle$ 是基态，则所有 $E_n^{(0)}>E_0^{(0)}$，第二项为负：没有二阶微扰时，二阶修正总是降低基态的能量。原子在电场中的极化能、分子间的色散作用都是这样的二阶效应。

### 3.1.5. 闭合近似

(3.4) 的求和需要全部激发态的信息。若激发态大致集中在比 $\lvert0\rangle$ 高 $\Delta E$ 的一个能量范围内，可以把所有分母 $E_n^{(0)}-E_0^{(0)}$ 都换成平均值 $\Delta E$：

$$
E_0^{(2)}\approx H_{00}^{(2)}-\frac{1}{\Delta E}\sum_{n\ne0}H_{0n}^{(1)}H_{n0}^{(1)} .
$$
求和缺了 $n=0$ 项，补上再减去，就成了矩阵乘积，再用完备性关系 $\sum_n\lvert n\rangle\langle n\rvert=\hat1$：

$$
\sum_{n\ne0}H_{0n}^{(1)}H_{n0}^{(1)}=\sum_n\langle0\vert\hat H^{(1)}\vert n\rangle\langle n\vert\hat H^{(1)}\vert0\rangle-\big(H_{00}^{(1)}\big)^2=\langle0\vert(\hat H^{(1)})^2\vert0\rangle-\langle0\vert\hat H^{(1)}\vert0\rangle^2\equiv\varepsilon^2,
$$
于是

$$
E_0^{(2)}\approx H_{00}^{(2)}-\frac{\varepsilon^2}{\Delta E}.
\tag{3.5}
$$
现在只需参考基态中的积分，激发态的信息全部归入一个参数 $\Delta E$。求和被"闭合"成一项，所以称为闭合近似（closure approximation）。$\varepsilon^2$ 是 $\hat H^{(1)}$ 在参考态中的方差。

闭合近似通常相当粗糙，因为真实的激发能分布很宽，例如箱中粒子与刚性转子的能级随量子数平方增长；但对原子与分子的极化、分子间色散作用，它给出了合理的估计（如 London 色散公式中以电离能代替 $\Delta E$）。反过来也可以把 (3.5) 当作 $\Delta E$ 的定义，$\Delta E=\varepsilon^2\big/\sum_{n\ne0}\lvert H_{0n}^{(1)}\rvert^2/(E_n^{(0)}-E_0^{(0)})$，此时闭合近似是严格的，但并没有简化计算，只是明确了 $\Delta E$ 的含义。

## 3.2. 含时微扰与光谱选择定则

分子的平动、转动、振动与电子运动可以通过吸收或发射光从一个能级跃迁到另一个能级，形成光谱。谱线的频率由能级差决定；谱线的强度由跃迁概率决定，概率为零的跃迁不出现，决定哪些跃迁能发生的规则就是**选择定则**。选择定则可以用含时微扰理论推出。

### 3.2.1. 含时微扰理论

设参考体系的定态为 $\hat H^{(0)}\psi_n=E_n\psi_n$，体系受到随时间变化的微扰 $\hat H^{(1)}(t)$。把含时 Schrödinger 方程的解按定态展开（[6.2.1 §1.5.4](/6.2.1#sec-1.5.4)），

$$
\Psi(t)=\sum_na_n(t)\,\psi_n\,\mathrm{e}^{-\mathrm{i}E_nt/\hbar},
$$
$\lvert a_n(t)\rvert^2$ 是 $t$ 时刻处于 $\psi_n$ 的概率。代入 $\mathrm{i}\hbar\,\partial\Psi/\partial t=(\hat H^{(0)}+\hat H^{(1)})\Psi$，$\hat H^{(0)}$ 的项与左边相消；左乘 $\psi_{\mathrm{f}}^*\mathrm{e}^{\mathrm{i}E_{\mathrm{f}}t/\hbar}$ 并积分，

$$
\mathrm{i}\hbar\frac{\mathrm{d}a_{\mathrm{f}}}{\mathrm{d}t}=\sum_na_n(t)\,\langle\mathrm{f}\vert\hat H^{(1)}(t)\vert n\rangle\,\mathrm{e}^{\mathrm{i}\omega_{\mathrm{f}n}t},\qquad\omega_{\mathrm{f}n}=\frac{E_{\mathrm{f}}-E_n}{\hbar}.
$$
这还是精确的。设体系开始处于初态 $\psi_{\mathrm{i}}$（$a_{\mathrm{i}}(0)=1$，其余为零），微扰很弱，右边的 $a_n$ 用零阶值代替，得到一阶近似

$$
a_{\mathrm{f}}(t)=\frac{1}{\mathrm{i}\hbar}\int_0^t\langle\mathrm{f}\vert\hat H^{(1)}(t')\vert\mathrm{i}\rangle\,\mathrm{e}^{\mathrm{i}\omega_{\mathrm{fi}}t'}\,\mathrm{d}t' .
\tag{3.6}
$$
跃迁的幅度正比于微扰在初态与末态之间的矩阵元：矩阵元为零，一阶近似下就没有跃迁。

### 3.2.2. 跃迁偶极矩与选择定则

光是电磁波。可见光与紫外光的波长（数百 nm）远大于分子的尺度，分子范围内的电场可以看作均匀的 $\boldsymbol{E}(t)=\boldsymbol{E}_0\cos\omega t$，它与分子的相互作用主要是电偶极作用：

$$
\hat H^{(1)}(t)=-\boldsymbol{p}\cdot\boldsymbol{E}(t),\qquad\boldsymbol{p}=\sum_jq_j\boldsymbol{r}_j,
$$
$\boldsymbol{p}$ 是体系的**电偶极矩**算符，求和遍及所有带电粒子（化学文献常把偶极矩记作 $\boldsymbol\mu$，本站按物理量符号的约定写 $\boldsymbol{p}$）。代入 (3.6)，矩阵元中出现的是下面这个量。

**定义 3.2.1（跃迁偶极矩）** 初态 $\psi_{\mathrm{i}}$ 与末态 $\psi_{\mathrm{f}}$ 之间的**跃迁偶极矩**是偶极矩算符的矩阵元

$$
\boldsymbol{p}_{\mathrm{fi}}=\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle=\int\psi_{\mathrm{f}}^*\,\boldsymbol{p}\,\psi_{\mathrm{i}}\,\mathrm{d}\tau,
$$
它的三个分量为 $p_{x,\mathrm{fi}}=\langle\mathrm{f}\vert p_x\vert\mathrm{i}\rangle$ 等。

把 $\cos\omega t'=\frac12(\mathrm{e}^{\mathrm{i}\omega t'}+\mathrm{e}^{-\mathrm{i}\omega t'})$ 代入 (3.6) 积分。吸收时 $E_{\mathrm{f}}>E_{\mathrm{i}}$，在共振 $\omega\approx\omega_{\mathrm{fi}}$ 附近起主要作用的是 $\mathrm{e}^{\mathrm{i}(\omega_{\mathrm{fi}}-\omega)t'}$ 项（另一项对应 $E_{\mathrm{f}}<E_{\mathrm{i}}$ 的受激发射），于是

$$
\lvert a_{\mathrm{f}}(t)\rvert^2=\frac{\lvert\boldsymbol{p}_{\mathrm{fi}}\cdot\boldsymbol{E}_0\rvert^2}{4\hbar^2}\,\frac{\sin^2(\Delta t/2)}{(\Delta/2)^2},\qquad\Delta=\omega_{\mathrm{fi}}-\omega .
$$
$t$ 较长时，$\sin^2(\Delta t/2)/(\Delta/2)^2$ 是集中在 $\Delta=0$ 附近、面积为 $2\pi t$ 的尖峰，趋于 $2\pi t\,\delta(\Delta)$，跃迁概率随时间线性增长。

**定理 3.2.1（Fermi 黄金规则）** 在一阶含时微扰理论中，频率为 $\omega$ 的均匀电场 $\boldsymbol{E}_0\cos\omega t$ 引起 $\mathrm{i}\to\mathrm{f}$ 跃迁的速率为

$$
W_{\mathrm{i}\to\mathrm{f}}=\frac{\pi}{2\hbar^2}\,\lvert\boldsymbol{p}_{\mathrm{fi}}\cdot\boldsymbol{E}_0\rvert^2\,\delta(\omega-\omega_{\mathrm{fi}}).
$$

真实的谱线有一定宽度，$\delta$ 函数换成归一化的线形函数（[7.6.11](/7.6.11#sec-11.1.3)）。对取向随机的样品（气体、溶液），$\lvert\boldsymbol{p}_{\mathrm{fi}}\cdot\boldsymbol{E}_0\rvert^2$ 的取向平均为 $\frac13\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2E_0^2$，所以

$$
W\propto\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2=\lvert p_{x,\mathrm{fi}}\rvert^2+\lvert p_{y,\mathrm{fi}}\rvert^2+\lvert p_{z,\mathrm{fi}}\rvert^2 .
\tag{3.7}
$$
跃迁偶极矩的三个分量不能同时为零，否则跃迁不发生。它们不全为零的条件就是电偶极跃迁的选择定则：满足的跃迁是允许的，否则是禁阻的。从物理上看，光场把少量 $\psi_{\mathrm{f}}$ 混入 $\psi_{\mathrm{i}}$，叠加态的电荷分布以频率 $\omega_{\mathrm{fi}}$ 振荡，振荡偶极的振幅就是 $\boldsymbol{p}_{\mathrm{fi}}$；只有电荷分布能这样振荡，分子才能与光交换能量。同一个矩阵元也决定受激发射与自发发射的 **Einstein 系数**（[5.5.5 §5.2.2](/5.5.5#sec-5.2.2)、[6.2.15](/6.2.15)）。

**例 3.2.1** 一维箱中有一个电荷为 $q$ 的粒子，求它在光作用下 $n_1\to n_2$ 跃迁的选择定则。

一维时偶极矩算符为 $p=qx$，跃迁偶极矩

$$
p_{n_2n_1}=q\langle n_2\vert x\vert n_1\rangle=\frac{2q}{L}\int_0^L\sin\frac{n_2\pi x}{L}\,x\,\sin\frac{n_1\pi x}{L}\,\mathrm{d}x=\begin{cases}-\dfrac{8qL}{\pi^2}\,\dfrac{n_1n_2}{(n_1^2-n_2^2)^2},&n_1+n_2\text{ 为奇数},\\[2mm]0,&n_1+n_2\text{ 为偶数}\ (n_1\ne n_2).\end{cases}
$$
所以选择定则是 $\Delta n=n_2-n_1$ 为奇数：$n_1$ 与 $n_2$ 必须一奇一偶。这可以用对称性看出：相对于箱的中心，$\psi_n$ 的奇偶性为 $(-1)^{n+1}$，而 $x-L/2$ 是奇函数（常数 $L/2$ 由正交性不贡献），被积函数只有在两个态奇偶性相反时才是偶函数，积分才不为零。$\Delta n=1$ 的跃迁最强，$\Delta n=3,5,\dots$ 迅速变弱（$1\to2$ 与 $1\to4$ 的跃迁偶极矩之比约为 $12.5:1$）。用群论判断积分是否为零是 [6.2.11](/6.2.11) 的主题。

### 3.2.3. 其他跃迁机制

- 上面的选择定则只针对电偶极跃迁。光与物质还可以通过磁偶极作用与电四极作用引起跃迁，它们的强度通常比电偶极跃迁弱几个数量级，在电偶极禁阻时才显现（例如 ESR 与 NMR 是磁偶极跃迁）。
- 光子与分子还可以发生非弹性散射，即 **Raman 散射**。Raman 跃迁的选择定则取决于分子在光的电场中产生感生偶极矩 $\boldsymbol{p}_{\mathrm{ind}}=\boldsymbol\alpha\boldsymbol{E}$ 的能力，即分子的**极化率**张量 $\boldsymbol\alpha$ 在两个态之间的矩阵元，见 [6.2.15](/6.2.15) 与 [6.2.16](/6.2.16)。

## 3.3. 变分法

### 3.3.1. 变分原理

变分法要解决的问题是：已知 $\hat H$ 但解不出它的本征函数与本征值时，猜一个试探函数（trial function）$\psi_{\mathrm{trial}}$ 来近似本征函数，用它的能量期望值近似本征值。怎样的猜测更好？

试探函数的能量期望值

$$
\mathcal{E}[\psi_{\mathrm{trial}}]=\frac{\int\psi_{\mathrm{trial}}^*\hat H\psi_{\mathrm{trial}}\,\mathrm{d}\tau}{\int\psi_{\mathrm{trial}}^*\psi_{\mathrm{trial}}\,\mathrm{d}\tau}=\frac{\langle\psi_{\mathrm{trial}}\vert\hat H\vert\psi_{\mathrm{trial}}\rangle}{\langle\psi_{\mathrm{trial}}\vert\psi_{\mathrm{trial}}\rangle}
$$
就是 $\hat H$ 的 **Rayleigh 商**（化学文献常称 Rayleigh 比），它是有限维中 $\boldsymbol{x}^{\mathsf H}A\boldsymbol{x}/\boldsymbol{x}^{\mathsf H}\boldsymbol{x}$ 在函数空间中的推广（[2.1.7 §7.2](/2.1.7#sec-7.2)）。

**定理 3.3.1（变分原理）** 设 $E_0$ 是 $\hat H$ 的最低本征值（基态能量），则对任意（品优的）试探函数，

$$
\mathcal{E}[\psi_{\mathrm{trial}}]\ge E_0,
$$
等号当且仅当 $\psi_{\mathrm{trial}}$ 是基态本征函数时成立。

**证明** $\hat H$ 的本征函数 $\{\psi_n\}$（$\hat H\psi_n=E_n\psi_n$）构成正交归一的完备集，它们虽然未知，但试探函数总可以展开为 $\psi_{\mathrm{trial}}=\sum_nc_n\psi_n$。于是

$$
\langle\psi_{\mathrm{trial}}\vert\hat H-E_0\vert\psi_{\mathrm{trial}}\rangle=\sum_{n,n'}c_n^*c_{n'}\langle\psi_n\vert\hat H-E_0\vert\psi_{n'}\rangle=\sum_{n,n'}c_n^*c_{n'}(E_{n'}-E_0)\delta_{nn'}=\sum_n\lvert c_n\rvert^2(E_n-E_0)\ge0,
$$
因为 $\lvert c_n\rvert^2\ge0$、$E_n\ge E_0$。故 $\langle\psi_{\mathrm{trial}}\vert\hat H\vert\psi_{\mathrm{trial}}\rangle\ge E_0\langle\psi_{\mathrm{trial}}\vert\psi_{\mathrm{trial}}\rangle$。等号要求 $E_n>E_0$ 的所有 $c_n=0$，即 $\psi_{\mathrm{trial}}$ 是基态。$\square$

变分原理指出了改进试探函数的方向：Rayleigh 商越小，试探函数就越接近基态。实际计算中先选定一个含若干可调参数的函数形式，求使 Rayleigh 商最小的参数（各一阶导数为零、二阶导数矩阵正定），就得到这种形式下的最优近似波函数，这就是变分法（variational method）。所得能量总是真实基态能量的上界。

### 3.3.2. 参数变分

**例 3.3.1** 用试探函数 $\psi=\mathrm{e}^{-\zeta r}$ 与 $\psi=\mathrm{e}^{-\alpha r^2}$ 分别估计氢原子的基态能量（原子单位，$\hat H=-\frac12\nabla^2-\frac1r$）。

对 $\mathrm{e}^{-\zeta r}$，计算 $\langle\hat T\rangle=\zeta^2/2$、$\langle\hat V\rangle=-\zeta$（与 [6.2.1 §1.3.5](/6.2.1#sec-1.3.5) 相同，$\zeta=1/\bar R$），$\mathcal{E}(\zeta)=\zeta^2/2-\zeta$，在 $\zeta=1$ 处取最小值 $-\frac12E_{\mathrm{h}}$，恰为精确值：试探函数的形式包含了真实的基态。

对 Gauss 函数 $\mathrm{e}^{-\alpha r^2}$，$\langle\hat T\rangle=3\alpha/2$，$\langle\hat V\rangle=-2(2\alpha/\pi)^{1/2}$，

$$
\mathcal{E}(\alpha)=\frac32\alpha-2\Big(\frac{2\alpha}{\pi}\Big)^{1/2},\qquad\frac{\mathrm{d}\mathcal{E}}{\mathrm{d}\alpha}=0\ \Rightarrow\ \alpha=\frac{8}{9\pi},\qquad\mathcal{E}_{\min}=-\frac{4}{3\pi}E_{\mathrm{h}}=-0.4244\,E_{\mathrm{h}},
$$
比精确值高约 15%，与变分原理一致。Gauss 函数在核处没有尖点、在远处衰减太快，单个 Gauss 函数是很差的原子轨道；但它们的积分容易计算，量子化学中用多个 Gauss 函数的组合来逼近 Slater 型函数（[6.2.14](/6.2.14)）。

![氢原子的变分能量：Slater 型试探函数 e^(−ζr)（左）在 ζ = 1 处给出精确能量；Gauss 型试探函数 e^(−αr²)（右）的最低能量 −4/3π ≈ −0.424 Eh 高于精确值 −0.5 Eh（虚线）](./plots/variational-hydrogen.py)

**例 3.3.2** 用 $\psi=x(L-x)$（$0\le x\le L$，满足箱壁处为零的边界条件）估计一维箱中粒子的基态能量。

$\int_0^L\psi^2\,\mathrm{d}x=L^5/30$，$\int_0^L\psi\Big(-\frac{\hbar^2}{2m}\psi''\Big)\mathrm{d}x=\frac{\hbar^2}{m}\int_0^Lx(L-x)\,\mathrm{d}x=\frac{\hbar^2L^3}{6m}$，故

$$
\mathcal{E}=\frac{5\hbar^2}{mL^2}=\frac{10}{\pi^2}\cdot\frac{h^2}{8mL^2}=1.0132\,E_1,
$$
只比精确的 $E_1$ 高 1.3%。能量的误差远小于波函数的误差，这是变分法的普遍特点：若 $\psi_{\mathrm{trial}}=\psi_0+\delta$，Rayleigh 商在 $\psi_0$ 处取驻值，能量误差是 $\delta$ 的二阶小量。

### 3.3.3. 线性变分法

Ritz 提出了一种实用的方案：把试探函数写成一组给定的基函数 $\{\phi_i\}$（基组）的线性组合，把组合系数 $c_i$ 作为变分参数，

$$
\psi_{\mathrm{trial}}=\sum_ic_i\phi_i,\qquad\mathcal{E}=\frac{\sum_{i,j}c_i^*c_jH_{ij}}{\sum_{i,j}c_i^*c_jS_{ij}},\qquad H_{ij}=\langle\phi_i\vert\hat H\vert\phi_j\rangle,\quad S_{ij}=\langle\phi_i\vert\phi_j\rangle .
$$
基函数不必正交，也不必是任何算符的本征函数。把 $c_i$ 与 $c_i^*$ 看作独立变量，令 $\partial\mathcal{E}/\partial c_i^*=0$：

$$
\frac{\partial\mathcal{E}}{\partial c_i^*}=\frac{\sum_jc_jH_{ij}}{\sum_{i,j}c_i^*c_jS_{ij}}-\frac{\sum_{i,j}c_i^*c_jH_{ij}}{\big(\sum_{i,j}c_i^*c_jS_{ij}\big)^2}\sum_jc_jS_{ij}=\frac{\sum_jc_j(H_{ij}-\mathcal{E}S_{ij})}{\sum_{i,j}c_i^*c_jS_{ij}}=0,
$$
第二个等号用了 $\mathcal{E}$ 的定义。于是得到线性方程组

$$
\sum_jc_j(H_{ij}-\mathcal{E}S_{ij})=0\quad(i=1,2,\dots),\qquad\text{即}\quad H\boldsymbol{c}=\mathcal{E}S\boldsymbol{c},
\tag{3.8}
$$
称为久期方程（secular equation）。它有非零解的条件是系数行列式为零：

$$
\det(H_{ij}-\mathcal{E}S_{ij})=0,
\tag{3.9}
$$
称为久期行列式。$N$ 个基函数给出 $N$ 个根 $\mathcal{E}_1\le\mathcal{E}_2\le\cdots\le\mathcal{E}_N$，每个根代回 (3.8) 得到一组系数。最低根及其系数就是这组基函数所能给出的最优基态近似。这种方法称为线性变分法（linear variation method），又称 Rayleigh–Ritz 方法。

(3.8) 是矩阵的广义特征值问题，基函数正交归一时化为普通特征值问题 $H\boldsymbol{c}=\mathcal{E}\boldsymbol{c}$；它与线性代数中 Rayleigh 商的极值刻画（[2.1.7 定理 7.2.1](/2.1.7#thm-7.2.1)）是同一件事。基组越大，结果越好；基组完备时线性变分给出精确解。

关于线性变分法还有几点：

- 久期方程的第 $k$ 个根不低于真实的第 $k$ 个本征值（Hylleraas–Undheim–MacDonald 定理），并且随基组扩大单调下降。所以较高的根是激发态能量的上界。另一个做法是构造与基态正交的试探函数，由变分原理得到第一激发态的上界，依此类推。
- 变分法也可以推广为同时给出能量的上界与下界（如 Temple 下界），但需要 $\langle\hat H^2\rangle$ 这样的积分，计算困难得多。
- 能量的变分最优不保证其他性质也准确。能量误差是波函数误差的二阶小量，偶极矩等其他期望值的误差却一般是一阶的。

**例 3.3.3** 在例 3.3.2 的基础上，取基函数 $\phi_1=x(L-x)$、$\phi_2=x^2(L-x)^2$（都关于箱中心对称），解 $2\times2$ 的久期方程，最低根为 $1.000\,015\,E_1$，误差从 1.3% 降到 $1.5\times10^{-5}$。再加入关于中心反对称的 $\phi_3=x(L-x)(L-2x)$，它与 $\phi_1$、$\phi_2$ 的 $H_{ij}$、$S_{ij}$ 都为零，久期行列式分块，对称性不同的函数不混合；$\phi_3$ 单独给出 $\mathcal{E}=4.2555\,E_1$，是第一激发态 $E_2=4E_1$ 的上界。

线性变分法是量子化学的主力：[6.2.5](/6.2.5) 用它处理氦原子的激发态，[6.2.7](/6.2.7) 用原子轨道作基函数得到分子轨道（LCAO），[6.2.12](/6.2.12) 的 Hückel 方法则是对久期行列式作进一步近似。

## 小结

| 方法 | 核心公式 | 要点 |
|---|---|---|
| 一阶能量修正 | $E_0^{(1)}=H_{00}^{(1)}$（定理 3.1.1） | 微扰按无微扰态的概率密度加权平均 |
| 一阶波函数修正 | $\psi_0^{(1)}=\sum_{k\ne0}\dfrac{H_{k0}^{(1)}}{E_0^{(0)}-E_k^{(0)}}\psi_k^{(0)}$（定理 3.1.2） | 混入其他参考态；能量越近、矩阵元越大，混入越多；要求非简并 |
| 二阶能量修正 | $E_0^{(2)}=H_{00}^{(2)}+\sum_{n\ne0}\dfrac{\lvert H_{0n}^{(1)}\rvert^2}{E_0^{(0)}-E_n^{(0)}}$（定理 3.1.3） | 基态的二阶修正为负 |
| 闭合近似 | $E_0^{(2)}\approx H_{00}^{(2)}-\varepsilon^2/\Delta E$ | $\varepsilon^2$ 是 $\hat H^{(1)}$ 在参考态中的方差 |
| 含时微扰 | $a_{\mathrm{f}}=\frac{1}{\mathrm{i}\hbar}\int_0^t\langle\mathrm{f}\vert\hat H^{(1)}\vert\mathrm{i}\rangle\mathrm{e}^{\mathrm{i}\omega_{\mathrm{fi}}t'}\mathrm{d}t'$ | 跃迁速率 $\propto\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$（定理 3.2.1） |
| 选择定则 | $\boldsymbol{p}_{\mathrm{fi}}=\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ 的三个分量不全为零 | 箱中粒子：$\Delta n$ 为奇数 |
| 变分原理 | $\mathcal{E}=\dfrac{\langle\psi\vert\hat H\vert\psi\rangle}{\langle\psi\vert\psi\rangle}\ge E_0$（定理 3.3.1） | 给出基态能量的上界；能量误差为二阶小量 |
| 线性变分法 | $\sum_jc_j(H_{ij}-\mathcal{E}S_{ij})=0$，$\det(H_{ij}-\mathcal{E}S_{ij})=0$ | 广义特征值问题 $H\boldsymbol{c}=\mathcal{E}S\boldsymbol{c}$；高阶根是激发态的上界 |

## 思考题

1. 谐振子受到微扰 $\hat H^{(1)}=bx^3$ 与 $\hat H^{(1)}=cx^4$。哪一个有一阶能量修正？求 $cx^4$ 对 $\lvert v\rangle$ 态的一阶修正。

   **答** $\psi_v^2$ 是偶函数，$x^3$ 是奇函数，$\langle v\vert x^3\vert v\rangle=0$，立方项没有一阶修正（要到二阶才贡献，且使能级下降）。用 $\hat x=(\hbar/2\mu\omega)^{1/2}(\hat a+\hat a^\dagger)$，$\langle v\vert(\hat a+\hat a^\dagger)^4\vert v\rangle=6v^2+6v+3$，所以 $E_v^{(1)}=3c\Big(\dfrac{\hbar}{2\mu\omega}\Big)^2(2v^2+2v+1)$。

2. 箱中粒子受到均匀电场 $\mathcal{F}$ 的作用，$\hat H^{(1)}=-q\mathcal{F}x$。求各能级的一阶修正，并说明为什么必须计算二阶修正才能得到极化效应。

   **答** $E_n^{(1)}=-q\mathcal{F}\langle n\vert x\vert n\rangle=-q\mathcal{F}L/2$，对所有能级相同，只是整体平移能量零点，相当于粒子平均位于箱中心处的势能。态的变形（电荷分布向一侧移动）出现在一阶波函数修正中，混入的是 $\langle k\vert x\vert n\rangle\ne0$ 的态，即奇偶性相反的态（例 3.2.1）。由此引起的能量变化（对基态是降低）是二阶修正 $E_n^{(2)}=q^2\mathcal{F}^2\sum_{k\ne n}\lvert\langle k\vert x\vert n\rangle\rvert^2/(E_n-E_k)$，正比于 $\mathcal{F}^2$，系数给出极化率。

3. 用 $Y_1^0\propto\cos\theta$ 与球面调和函数的递推关系 $\cos\theta\,Y_J^M=A_{JM}Y_{J+1}^M+B_{JM}Y_{J-1}^M$，推出刚性转子（具有永久偶极矩 $p_0$ 的线形分子）转动跃迁的选择定则。

   **答** 偶极矩沿分子轴，$p_z=p_0\cos\theta$，$p_x\pm\mathrm{i}p_y=p_0\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi}$。$\langle J'M'\vert\cos\theta\vert JM\rangle=A_{JM}\delta_{J',J+1}\delta_{M'M}+B_{JM}\delta_{J',J-1}\delta_{M'M}$，故 $p_z$ 给出 $\Delta J=\pm1$、$\Delta M=0$；$\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi}$ 同样把 $J$ 改变 $\pm1$ 并使 $\Delta M=\pm1$。所以选择定则是：分子必须有永久偶极矩（$p_0\ne0$），且 $\Delta J=\pm1$。$\Delta J=0$ 被禁阻，因为 $Y_J^M$ 的宇称为 $(-1)^J$，而 $\cos\theta$ 是奇宇称，$\langle JM'\vert\cos\theta\vert JM\rangle$ 的被积函数为奇函数。原子光谱中总角动量的选择定则 $\Delta J=0,\pm1$（$0\not\leftrightarrow0$）允许 $\Delta J=0$，是因为那里的宇称变化由轨道部分承担（[6.2.6](/6.2.6)），二者不可混淆。具体的转动光谱见 [6.2.15](/6.2.15)。

4. 用线性变分法处理两个基函数 $\phi_1$、$\phi_2$ 的问题，设 $H_{11}=H_{22}=\alpha$，$H_{12}=H_{21}=\beta<0$，$S_{11}=S_{22}=1$，$S_{12}=S_{21}=S$。求两个能量与相应的归一化波函数。

   **答** 久期行列式 $\begin{vmatrix}\alpha-\mathcal{E}&\beta-\mathcal{E}S\\\beta-\mathcal{E}S&\alpha-\mathcal{E}\end{vmatrix}=0$ 给出 $\alpha-\mathcal{E}=\pm(\beta-\mathcal{E}S)$，即 $\mathcal{E}_\pm=\dfrac{\alpha\pm\beta}{1\pm S}$。$\mathcal{E}_+$ 对应 $c_1=c_2$，$\psi_+=(\phi_1+\phi_2)/\sqrt{2(1+S)}$；$\mathcal{E}_-$ 对应 $c_1=-c_2$，$\psi_-=(\phi_1-\phi_2)/\sqrt{2(1-S)}$。$\beta<0$ 时 $\psi_+$ 能量较低。这就是 [6.2.7](/6.2.7) 中 $\mathrm{H_2^+}$ 的成键与反键轨道。

5. 某同学用试探函数 $\psi=\mathrm{e}^{-\zeta r}$ 处理类氢离子（核电荷 $Z$），得到 $\mathcal{E}(\zeta)=\zeta^2/2-Z\zeta$。他认为 $\zeta=Z$ 时 $\mathcal{E}=-Z^2/2$ 是"上界"，而另一位同学用更复杂的试探函数得到 $-0.6Z^2$。谁错了？

   **答** 类氢离子的精确基态能量就是 $-Z^2/2\,E_{\mathrm{h}}$，$\zeta=Z$ 给出的是精确解。由变分原理，任何试探函数的 Rayleigh 商都不能低于 $-Z^2/2$，所以 $-0.6Z^2$ 一定有错（积分算错，或试探函数不满足品优条件、不平方可积等）。变分原理提供了检验近似计算的一个有力判据：低于真实基态能量的变分结果必然有误。
