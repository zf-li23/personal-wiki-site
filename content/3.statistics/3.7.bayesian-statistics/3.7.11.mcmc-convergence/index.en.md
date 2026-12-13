---
title: "MCMC Convergence: Theory and Practice"
description: Why Metropolis–Hastings and Gibbs samplers produce draws from the posterior; stationary distributions and the ways a Markov chain can fail to converge; irreducibility, aperiodicity, recurrence and the ergodic theorem; the AR(1) process; detailed balance and the convergence theorem for MCMC; starting values and burn-in; mixing and stationarity, potential scale reduction and its pitfalls, the Geweke diagnostic, the Markov chain central limit theorem and effective sample size; a practical workflow, debugging with fake data, and reading the output of RStan.
---

[3.7.10](/3.7.10) constructed the Metropolis–Hastings algorithm and the Gibbs sampler and showed that the posterior $p(\theta\mid y)$ is a stationary distribution of each of them. Two questions remain, and they are the subject of this chapter. The theoretical one: why does a chain started at an arbitrary point actually *reach* the posterior, so that its states can be used as posterior draws? The practical one: since the theory only promises convergence as the number of iterations tends to infinity, where should the chain start, how much of it should be discarded, and how long should it run? A study of an algorithm usually proceeds in this order: motivation, the steps of the algorithm, intuition, theoretical support at the level of the probability model, illustrative examples at the level of the sample, and a discussion of efficiency and sample size. [3.7.10](/3.7.10) covered the first three; here we supply the last three.

The basic material on **Markov chains** is in [3.5.9](/3.5.9): the definitions of the **transition matrix**, the **stationary distribution**, **irreducible** and **aperiodic** chains, **recurrent** and **positive recurrent** states, the **detailed balance condition** and the **basic limit theorem** ([Theorem 9.3.3](/3.5.9#thm-9.3.3)). We do not repeat them, but we look closely at what goes wrong when one of the conditions fails, add the role of return times and the ergodic theorem for infinite state spaces, and then apply the theory to MCMC. The practical part builds on the convergence assessment of [3.7.10](/3.7.10) (§10.6), where split-$\hat R$, the effective sample size and the Monte Carlo standard error are defined. Throughout, $\theta^{(t)}$ is the state of the chain after $t$ iterations and $\pi^{(t)}$ its distribution.

## 11.1. Markov Chains and Their Long-Run Behavior

### 11.1.1. Transition Matrices and Stationary Distributions

A discrete-time, time-homogeneous **Markov chain** is a sequence $\theta^{(0)},\theta^{(1)},\dots$ of random variables with

$$
p\big(\theta^{(t)}\mid\theta^{(t-1)},\dots,\theta^{(0)}\big)=p\big(\theta^{(t)}\mid\theta^{(t-1)}\big),
$$
where the right-hand side, the *transition distribution*, does not depend on $t$ ([Definition 9.3.1](/3.5.9#def-9.3.1)). The *state space* is the support of the chain. On a finite or countable state space the transition distribution is a **transition matrix** $P$ whose entry $P_{ij}$ is the probability of moving from state $i$ to state $j$ in one step; each row of $P$ sums to $1$.

**Example 11.1.1 (Correlated Coin Flips)** On the state space $\{0,1\}$, coding tail and head, let

$$
P=\begin{bmatrix}1-p&p\\q&1-q\end{bmatrix},
$$
where $p$ is the probability of switching from $0$ to $1$ and $q$ that of switching from $1$ to $0$. For $p=q=\frac12$ the flips are independent; for small $p$ and $q$ the coin tends to repeat its last result.

**Example 11.1.2 (Random Walk on the Integers)** On the state space $\mathbb{Z}=\{\dots,-1,0,1,\dots\}$ let

$$
P_{ij}=\begin{cases}1/3,&j\in\{i-1,i,i+1\},\\0,&\text{otherwise}.\end{cases}
$$
At each step the chain moves one unit down, stays, or moves one unit up, each with probability $\frac13$. Its transition matrix is infinite.

:::

Let $\pi^{(t)}$ be the row vector with entries $\pi^{(t)}_i=\mathbb{P}(\theta^{(t)}=i)$. By the **law of total probability**, $\pi^{(t)}=\pi^{(t-1)}P$, and hence

$$
\pi^{(t)}=\pi^{(0)}P^t,
$$
so the initial distribution $\pi^{(0)}$ and $P$ determine the distribution of the chain at every time. A **stationary distribution** is a distribution $\pi$ with $\pi=\pi P$ ([Definition 9.3.2](/3.5.9#def-9.3.2)); it is also called the invariant or equilibrium distribution, because a chain started from $\pi$ keeps the distribution $\pi$ forever. For MCMC three questions about a given $P$ matter:

1. Does a stationary distribution $\pi$ exist?
2. Is it unique?
3. If it is unique, does $\pi^{(t)}\to\pi$ for every initial distribution $\pi^{(0)}$? In this case $\pi$ is also the limiting distribution of the chain.

An MCMC algorithm is built so that the posterior answers the first question; the theory of this section is about the second and the third.

### 11.1.2. Three Ways to Fail

Each of the three questions can have the answer "no". The following small chains show how, and each points to one of the conditions of §11.2.

**Example 11.1.3 (A Chain That Never Moves)** Let $P=\begin{bmatrix}1&0\\0&1\end{bmatrix}$. Then $\pi P=\pi$ for every distribution $\pi$: a stationary distribution exists but is not unique. The chain stays where it starts, and the long-run distribution is the initial one.

**Example 11.1.4 (A Reducible Chain)** On $\{0,1,2,3\}$ let

$$
P=\begin{bmatrix}0.5&0.5&0&0\\0.5&0.5&0&0\\0&0&0.5&0.5\\0&0&0.5&0.5\end{bmatrix}.
$$
The chain never passes between $\{0,1\}$ and $\{2,3\}$. Every $\pi=\big(\frac a2,\frac a2,\frac{1-a}2,\frac{1-a}2\big)$ with $a\in[0,1]$ is stationary, and where the chain spends its time depends on where it starts.

**Example 11.1.5 (An Alternating Coin)** Let $P=\begin{bmatrix}0&1\\1&0\end{bmatrix}$. The equation $\pi=\pi P$ forces $\pi_0=\pi_1$, so $\pi=\big(\frac12,\frac12\big)$ is the unique stationary distribution. But the chain jumps back and forth deterministically, and

$$
\pi^{(t)}=\begin{cases}\pi^{(0)},&t\text{ even},\\\big(\pi^{(0)}_1,\pi^{(0)}_0\big),&t\text{ odd},\end{cases}
$$
so $\lim_{t\to\infty}\pi^{(t)}$ does not exist unless $\pi^{(0)}=\pi$. The stationary distribution is unique, but it is not the limiting distribution.

:::

A fourth failure, possible only on infinite state spaces, is that no stationary distribution exists at all; the random walk of Example 11.1.2 will turn out to be such a chain (Example 11.2.4).

## 11.2. Conditions for Convergence

### 11.2.1. Irreducibility

The chains of Examples 11.1.3 and 11.1.4 have several stationary distributions because part of the state space cannot be reached from another part. A chain is **irreducible** if every state can be reached from every other ([Definition 9.3.3](/3.5.9#def-9.3.3)): for all $i$ and $j$ there is $t_{ij}\ge0$ with

$$
\mathbb{P}\big(\theta^{(t_{ij})}=j\mid\theta^{(0)}=i\big)>0;
$$
otherwise it is reducible. Irreducibility removes non-uniqueness, at least on a finite state space.

**Theorem 11.2.1** A Markov chain on a finite state space that is irreducible has a unique stationary distribution $\pi$, and $\pi_i>0$ for every state $i$.

**Proof** Let $P'=\frac12(I+P)$, the "lazy" chain that first tosses a fair coin and stays put on heads. Since $\pi P'=\frac12(\pi+\pi P)$, the chains $P$ and $P'$ have the same stationary distributions. The lazy chain is irreducible (it has the same possible moves as $P$) and aperiodic (it can stay at every state, $P'_{ii}\ge\frac12$), and a finite irreducible chain is positive recurrent. By [Theorem 9.3.3](/3.5.9#thm-9.3.3), $P'$, and therefore $P$, has exactly one stationary distribution. If $\pi_j=0$ for some $j$, choose $i$ with $\pi_i>0$ and $t$ with $(P^t)_{ij}>0$; then $\pi_j=(\pi P^t)_j\ge\pi_i(P^t)_{ij}>0$, a contradiction. $\square$

The chain of Example 11.1.5 is irreducible and finite, so its stationary distribution is unique, as we found; yet it does not converge. Irreducibility answers the second question, not the third.

### 11.2.2. Aperiodicity

The alternating coin can return to a state only at even times. The *period* of a state $i$ is

$$
k_i=\gcd\big\{t\ge1\colon\mathbb{P}\big(\theta^{(t)}=i\mid\theta^{(0)}=i\big)>0\big\},
$$
and $i$ is aperiodic if $k_i=1$; a chain is **aperiodic** if every state is ([Definition 9.3.4](/3.5.9#def-9.3.4)). All states of an irreducible chain have the same period ([Theorem 9.3.2](/3.5.9#thm-9.3.2)), so for an irreducible chain it suffices to check one state: if one state is aperiodic, the chain is.

**Example 11.2.1 (A Periodic Chain)** On $\{0,1,2,3\}$ let

$$
P=\begin{bmatrix}0&1&0&0\\0&0&1&0\\0&0&0&1\\1&0&0&0\end{bmatrix}.
$$
The chain cycles $0\to1\to2\to3\to0$, returns to each state exactly at the times $4,8,12,\dots$, and every state has period $4$. The uniform distribution is the unique stationary distribution (Theorem 11.2.1), but from $\theta^{(0)}=0$ the distribution $\pi^{(t)}$ is a point mass that moves around the cycle and never converges.

**Example 11.2.2 (An Aperiodic Chain Without Self-Loop)** Let

$$
P=\begin{bmatrix}0&1\\\frac12&\frac12\end{bmatrix}.
$$
State $0$ cannot be revisited in one step, $\mathbb{P}(\theta^{(1)}=0\mid\theta^{(0)}=0)=0$, but

$$
\mathbb{P}\big(\theta^{(2)}=0\mid\theta^{(0)}=0\big)=\tfrac12,\quad\mathbb{P}\big(\theta^{(3)}=0\mid\theta^{(0)}=0\big)=\tfrac12\cdot\tfrac12=\tfrac14,\quad\mathbb{P}\big(\theta^{(4)}=0\mid\theta^{(0)}=0\big)=\tfrac12\cdot\tfrac12+\tfrac12\cdot\tfrac12\cdot\tfrac12=\tfrac38,
$$
where the last probability adds the paths $0\to1\to0\to1\to0$ and $0\to1\to1\to1\to0$. In general the return probability is positive for every $t\ge2$, so $k_0=\gcd\{2,3,4,\dots\}=1$ and state $0$ is aperiodic. State $1$ is trivially aperiodic, since $P_{11}=\frac12>0$. Hence the chain is aperiodic; solving $\pi_0=\frac12\pi_1$, $\pi_0+\pi_1=1$ gives the stationary distribution $\pi=\big(\frac13,\frac23\big)$.

:::

For a finite state space the basic limit theorem ([Theorem 9.3.3](/3.5.9#thm-9.3.3)) now answers all three questions: *a finite, irreducible and aperiodic chain has a unique stationary distribution $\pi$, and $\pi^{(t)}\to\pi$ for every $\pi^{(0)}$.*

**Example 11.2.3 (Correlated Coin Flips, Continued)** The chain of Example 11.1.1 is irreducible and aperiodic when $0<p,q<1$, so it has a unique stationary distribution and converges to it. From $\pi=\pi P$ and $\pi_0+\pi_1=1$,

$$
\pi_0=\pi_0(1-p)+\pi_1q\ \Longrightarrow\ \frac pq=\frac{\pi_1}{\pi_0}=\frac{\pi_1}{1-\pi_1}\ \Longrightarrow\ \pi=\Big(\frac{q}{p+q},\frac{p}{p+q}\Big).
$$
This is the chain of [Example 9.3.2](/3.5.9#ex-9.3.2) with $a=p$, $b=q$, where $P^t$ was computed explicitly: $\pi^{(t)}-\pi$ shrinks by the factor $1-p-q$ in each step. The boundary cases show the failures of §11.1.2: $p=q=0$ is Example 11.1.3, $p=q=1$ is Example 11.1.5, and $p=0<q$ makes state $0$ absorbing, so the chain is reducible.

### 11.2.3. Recurrence

On an infinite state space irreducibility and aperiodicity are not enough.

**Example 11.2.4 (Random Walk on the Integers, Continued)** The chain of Example 11.1.2 is irreducible, since

$$
\mathbb{P}\big(\theta^{(\lvert j-i\rvert)}=j\mid\theta^{(0)}=i\big)=3^{-\lvert j-i\rvert}>0,
$$
and aperiodic, since $\mathbb{P}(\theta^{(t)}=i\mid\theta^{(t-1)}=i)=\frac13>0$. But it has no stationary distribution. A stationary $\pi$ would satisfy

$$
\pi_i=\tfrac13\pi_{i-1}+\tfrac13\pi_i+\tfrac13\pi_{i+1},\quad\text{that is,}\quad2\pi_i=\pi_{i-1}+\pi_{i+1}\quad\text{for all }i\in\mathbb{Z},
$$
together with $\pi_i\ge0$ and $\sum_{i=-\infty}^\infty\pi_i=1$. The recursion says that $\pi_{i+1}-\pi_i=\pi_i-\pi_{i-1}$: the increments are constant, so $\pi_i=\pi_0+i(\pi_1-\pi_0)$ for all $i\in\mathbb{Z}$. If $\pi_1>\pi_0$ then $\pi_i<0$ for large negative $i$, and if $\pi_1<\pi_0$ then $\pi_i<0$ for large positive $i$; so $\pi_1=\pi_0$ and $\pi$ is constant. A constant sequence sums to $\infty$ if it is positive and to $0$ if it is zero; neither is a distribution. The chain does not settle down anywhere: $\operatorname{Var}(\theta^{(t)}\mid\theta^{(0)})=\frac{2t}3$ grows without bound, and the probability of any fixed state tends to $0$.

:::

The relevant property is how soon the chain comes back.

**Definition 11.2.1 (First Return Time)** The **first return time** to state $i$ is

$$
T_i=\inf\big\{t\ge1\colon\theta^{(t)}=i\big\}\quad\text{for a chain started at }\theta^{(0)}=i,
$$
with $\inf\varnothing=\infty$.

:::

In terms of $T_i$, the classification of [Definition 9.3.5](/3.5.9#def-9.3.5) reads: state $i$ is **recurrent** if $\mathbb{P}(T_i<\infty)=1$ and **transient** otherwise; a recurrent state is **positive recurrent** if $\mathbb{E}T_i<\infty$ and **null recurrent** if $\mathbb{E}T_i=\infty$. A chain is positive recurrent if all its states are.

**Lemma 11.2.1** In an irreducible Markov chain all states are of the same type: if one state is positive recurrent (null recurrent, transient), then all states are.

**Lemma 11.2.2** Let the chain be irreducible and aperiodic. Then for every state $i$ and every initial distribution,

$$
\lim_{t\to\infty}\pi^{(t)}_i=\frac{1}{\mathbb{E}T_i},
$$
with $1/\infty=0$.

:::

Lemma 11.2.2 is the renewal theorem for Markov chains: the chain returns to $i$ on average once every $\mathbb{E}T_i$ steps, so in the long run it is at $i$ a fraction $1/\mathbb{E}T_i$ of the time. Without irreducibility the limit can depend on the starting point (in Example 11.1.4 the chain started at $2$ never visits $0$); for a chain started at $i$ itself, aperiodicity of $i$ suffices. For the chain of Example 11.2.2, $\mathbb{E}T_0=3$ (one step to $1$, then a geometric number of steps with mean $2$ to leave $1$), in agreement with $\pi_0=\frac13$. The random walk on $\mathbb{Z}$ is recurrent (a symmetric random walk in one dimension returns with probability $1$) but null recurrent, which is why $\pi^{(t)}_i\to0$.

### 11.2.4. The Ergodic Theorem

The following theorem collects the answers to the three questions for irreducible, aperiodic chains on a countable state space. Part 1 is the basic limit theorem with the identification of $\pi$ by return times; parts 2 and 3 are useful because they only require a solution of $\pi=\pi P$, which is often easy to find.

**Theorem 11.2.2 (Ergodic Theorem)** Let the Markov chain on a countable state space be irreducible and aperiodic.

1. If the chain is positive recurrent, then there is a unique $\pi$ with $\pi=\pi P$ and $\sum_i\pi_i=1$, it is given by $\pi_i=1/\mathbb{E}T_i$, and $\lim_{t\to\infty}\pi^{(t)}=\pi$ for every initial distribution.
2. If there is a vector $\pi$ with positive entries such that $\pi=\pi P$ and $\sum_i\pi_i=1$, then $\pi$ is the stationary distribution, the chain is positive recurrent, and $\lim_{t\to\infty}\pi^{(t)}=\pi$.
3. If there is a vector $\pi$ with positive entries such that $\pi=\pi P$ and $\sum_i\pi_i=\infty$, then no stationary distribution exists, and $\lim_{t\to\infty}\pi^{(t)}_i=0$ for all $i$.

**Proof** Part 1 combines [Theorem 9.3.3](/3.5.9#thm-9.3.3) with Lemma 11.2.2. For part 2, suppose the chain were not positive recurrent. By Lemma 11.2.1, $\mathbb{E}T_i=\infty$ for all $i$, and by Lemma 11.2.2 (applied to the chain started at $j$) $\mathbb{P}(\theta^{(t)}=i\mid\theta^{(0)}=j)\to0$ for all $i,j$. Then, by dominated convergence,

$$
\pi_i=\sum_j\pi_j\,\mathbb{P}\big(\theta^{(t)}=i\mid\theta^{(0)}=j\big)\to0,
$$
contradicting $\pi_i>0$. So the chain is positive recurrent, and part 1 applies. For part 3, if a stationary distribution existed, the chain would be positive recurrent by part 2. For an irreducible recurrent chain the solution of $\pi=\pi P$ with non-negative entries is unique up to a constant factor (a standard result on invariant measures), so the given $\pi$ would be a multiple of the stationary distribution and would have a finite sum. Hence no stationary distribution exists, the chain is not positive recurrent, and Lemma 11.2.2 gives $\pi^{(t)}_i\to0$. $\square$

For the random walk of Example 11.2.4, $\pi_i=1$ for all $i$ solves $\pi=\pi P$ and has an infinite sum, so part 3 gives both conclusions at once. A chain that is irreducible, aperiodic and positive recurrent is called **ergodic**. Its second fundamental property, the law of large numbers along a single path, $\frac1T\sum_{t=1}^Th(\theta^{(t)})\to\mathbb{E}_\pi h$ almost surely from every starting state, is stated in [3.5.9](/3.5.9) (§9.3.3); for MCMC it is the property that justifies averaging the draws.

The theory extends to continuous state spaces, where the role of $\pi_i$ is played by probabilities of sets, $\pi(A)=\mathbb{P}(\theta\in A)$. Irreducibility becomes *$\pi$-irreducibility*: from every starting point, every set $A$ with $\pi(A)>0$ is reached with positive probability in some number of steps. Aperiodicity means that the state space cannot be split into $d\ge2$ sets that the chain visits cyclically. Recurrence is replaced by *Harris recurrence*, which requires that such sets be visited infinitely often with probability $1$ from every starting point. Convergence $\pi^{(t)}\to\pi$ is then measured in total variation distance, $\sup_A\lvert\pi^{(t)}(A)-\pi(A)\rvert\to0$ (Meyn and Tweedie, 2009).

### 11.2.5. Example: The AR(1) Process

**Example 11.2.5 (Autoregressive Process)** Let the transition distribution be

$$
\theta^{(t)}\mid\theta^{(t-1)}\sim\mathcal{N}\big(\mu+\rho(\theta^{(t-1)}-\mu),\sigma^2\big),\quad\text{equivalently}\quad\theta^{(t)}=\mu+\rho(\theta^{(t-1)}-\mu)+\varepsilon_t,\quad\varepsilon_t\overset{\text{iid}}{\sim}\mathcal{N}(0,\sigma^2),
$$
with $\lvert\rho\rvert<1$. This is the *first-order autoregressive process*, or AR(1) process. It is a Markov chain on $\mathbb{R}$, and:

- it is $\pi$-irreducible: from any point, every interval is reached in one step with positive probability, since the normal transition density is positive everywhere;
- it is aperiodic: for the same reason it cannot cycle between disjoint sets;
- it is positive (Harris) recurrent, as the stationary distribution found below confirms.

So it has a unique stationary distribution and converges to it. To find it, note that if $\theta^{(t-1)}$ is normal then so is $\theta^{(t)}$, and look for a stationary $\mathcal{N}(m,v)$. Taking expectations and variances in the recursion,

$$
m=\mu+\rho(m-\mu),\qquad v=\rho^2v+\sigma^2,
$$
so $m=\mu$ and $v=\sigma^2/(1-\rho^2)$. Checking: if $\theta^{(t-1)}\sim\mathcal{N}\big(\mu,\sigma^2/(1-\rho^2)\big)$, then $\mathbb{E}\theta^{(t)}=\mu$ and

$$
\operatorname{Var}\theta^{(t)}=\rho^2\frac{\sigma^2}{1-\rho^2}+\sigma^2=\frac{\sigma^2}{1-\rho^2},
$$
so $\mathcal{N}\big(\mu,\sigma^2/(1-\rho^2)\big)$ is the stationary distribution. (Alternatively, part 2 of the ergodic theorem, in its continuous form, can be applied: a stationary density has been exhibited.) Iterating the recursion gives the distribution at every time,

$$
\theta^{(t)}\mid\theta^{(0)}\sim\mathcal{N}\Big(\mu+\rho^t\big(\theta^{(0)}-\mu\big),\ \frac{\sigma^2(1-\rho^{2t})}{1-\rho^2}\Big),
$$
which converges to the stationary distribution geometrically, at the rate $\lvert\rho\rvert^t$ for the mean. For $\rho$ close to $1$ the convergence is slow, and successive states are strongly correlated, $\operatorname{Corr}(\theta^{(t)},\theta^{(t+k)})=\rho^k$ in stationarity. The conditions are needed: for $\rho=1$ the chain is a Gaussian random walk, null recurrent like Example 11.2.4, and for $\lvert\rho\rvert>1$ it diverges. In stationarity the pair $(\theta^{(t-1)},\theta^{(t)})$ is bivariate normal with equal marginals, hence exchangeable, so the AR(1) chain is a **reversible Markov chain** (Question 3).

:::

The AR(1) process is the standard model of a well-behaved MCMC chain: the Gibbs sampler for a bivariate normal is exactly an AR(1) process in each coordinate (Example 10.6.1), and the examples of §11.4 and §11.5 use it to show the effect of starting values and autocorrelation.

## 11.3. Why MCMC Works

### 11.3.1. Constructing a Chain with a Given Stationary Distribution

The goal of **Markov chain Monte Carlo** is to sample from $p(\theta\mid y)$, where $\theta$ may be a vector. The basic idea is to construct a transition kernel $K(\theta^{(t-1)},\theta^{(t)})$ on the state space $S$ whose stationary distribution is $\pi(\theta)=p(\theta\mid y)$, and then:

1. start from an arbitrary point $\theta^{(0)}\in S$;
2. travel through $S$ under the guidance of $K$: for $t=1,\dots,T$, draw $\theta^{(t)}$ from $K(\theta^{(t-1)},\cdot)$, obtaining $\theta^{(1)},\dots,\theta^{(T)}$;
3. when $T$ is large enough, the distribution of the chain is close to $p(\theta\mid y)$.

The key challenge is the construction of a suitable kernel, and the key tool is the **detailed balance condition**. For a continuous state space write $K(\theta,\phi)=p(\phi\mid\theta)$ for the transition density from $\theta$ to $\phi$.

**Proposition 11.3.1** If a transition kernel satisfies the detailed balance condition with respect to $\pi$,

$$
\pi(\theta)\,p(\phi\mid\theta)=\pi(\phi)\,p(\theta\mid\phi)\quad\text{for all }\theta,\phi
$$
(on a discrete state space, $\pi_iP_{ij}=\pi_jP_{ji}$ for all $i,j\in S$), then $\pi$ is a stationary distribution of the kernel.

**Proof** Integrating over $\theta$,

$$
\int\pi(\theta)\,p(\phi\mid\theta)\,\mathrm{d}\theta=\int\pi(\phi)\,p(\theta\mid\phi)\,\mathrm{d}\theta=\pi(\phi)\int p(\theta\mid\phi)\,\mathrm{d}\theta=\pi(\phi):
$$
if $\theta^{(t-1)}\sim\pi$, then $\theta^{(t)}$ has density $\pi$. $\square$

This is the continuous form of [Theorem 9.3.1](/3.5.9#thm-9.3.1). Detailed balance gives an easy way to check that a kernel is useful: it involves only pairs of points, not the integral equation $\pi=\pi K$. The Metropolis–Hastings kernel satisfies it by construction, including the point mass for rejections ([Theorem 10.1.1](/3.7.10#thm-10.1.1)), and each step of the Gibbs sampler is a Metropolis–Hastings step that is always accepted ([Proposition 10.4.2](/3.7.10#prop-10.4.2)). A systematic-scan Gibbs sweep, a Metropolis-within-Gibbs sweep or any other composition of such steps need not satisfy detailed balance as a whole, but it still leaves $\pi$ invariant, because each step does ([Proposition 10.5.1](/3.7.10#prop-10.5.1)).

### 11.3.2. Convergence of MCMC

Gibbs sampling, Metropolis–Hastings and Metropolis-within-Gibbs therefore have, by construction, the posterior as an invariant distribution. By the ergodic theorem, what remains is irreducibility and aperiodicity. Positive recurrence does not have to be checked separately, because an invariant *probability* distribution is already known.

**Proposition 11.3.2** Let an irreducible, aperiodic Markov chain on a countable state space have a stationary distribution $\pi$. Then $\pi_i>0$ for all $i$, the chain is positive recurrent, $\pi$ is its only stationary distribution, and $\pi^{(t)}\to\pi$ for every initial distribution.

**Proof** As in the proof of Theorem 11.2.1, $\pi_j\ge\pi_i\,\mathbb{P}(\theta^{(t)}=j\mid\theta^{(0)}=i)>0$ for suitable $i$ and $t$, so $\pi$ has positive entries. Part 2 of Theorem 11.2.2 gives the rest. $\square$

The same holds on general state spaces (Tierney, 1994), which gives the theoretical guarantee for MCMC.

**Theorem 11.3.1 (Convergence of MCMC)** Let $K$ be the transition kernel of a Metropolis–Hastings, Gibbs or Metropolis-within-Gibbs sampler with invariant distribution $\pi=p(\theta\mid y)$, and suppose that the chain is $\pi$-irreducible and aperiodic. Then:

1. $\pi$ is the unique stationary distribution of the chain;
2. for $\pi$-almost every starting value, $\sup_A\big\lvert\mathbb{P}(\theta^{(t)}\in A)-\pi(A)\big\rvert\to0$ as $t\to\infty$; for a Metropolis–Hastings chain (which is then Harris recurrent) this holds for every starting value;
3. for every function $h$ with $\mathbb{E}_\pi\lvert h(\theta)\rvert<\infty$, $\frac1T\sum_{t=1}^Th(\theta^{(t)})\to\mathbb{E}\big(h(\theta)\mid y\big)$ almost surely (for every starting value in the Harris recurrent case).

:::

In most applications irreducibility and aperiodicity are easy to verify. A Metropolis–Hastings chain whose proposal density $g(\theta^*\mid\theta)$ is positive wherever the posterior is positive (for example, a normal random walk) is $\pi$-irreducible, and it is aperiodic as soon as rejections happen with positive probability. A Gibbs sampler is $\pi$-irreducible and aperiodic under mild regularity conditions, roughly that the posterior density be lower semicontinuous with a connected support and locally bounded marginals (Roberts and Smith, 1994). The conditions can fail, however:

**Example 11.3.1 (A Periodic Metropolis Chain)** Let the target be uniform on $\{0,1\}$ and propose the other state, $g(1\mid0)=g(0\mid1)=1$. The proposal is symmetric and the target constant, so $r=1$ and every proposal is accepted: the chain is the alternating coin of Example 11.1.5. It satisfies detailed balance with respect to the uniform distribution, which is its unique stationary distribution, but it is periodic and $\pi^{(t)}$ never converges. Any proposal that keeps the current state with positive probability repairs it. The ergodic averages still converge in this case (they do not need aperiodicity), but the draws $\theta^{(t)}$ themselves are not approximately distributed according to the target.

**Example 11.3.2 (A Reducible Gibbs Sampler)** For the uniform distribution on the union of the squares $(0,1)^2$ and $(2,3)^2$, every full conditional of a point in one square is concentrated on that square, so the Gibbs sampler never leaves the square where it starts ([3.7.10](/3.7.10), Question 8). Both uniform distributions on a single square are stationary, and the chain is not $\pi$-irreducible. Posterior distributions with well-separated modes behave almost like this: the chain is irreducible in theory, but crossing between modes is so rare that it does not happen in any feasible run.

:::

A third failure has no counterpart in the samplers' code: the posterior may be improper. The full conditionals can all be proper distributions, so that a Gibbs sampler runs without error, while their joint "posterior" has infinite mass. Then there is no stationary distribution, and by part 3 of the ergodic theorem the chain drifts away, typically toward the region where the improper posterior has its infinite mass (Example 11.6.1).

### 11.3.3. Rates of Convergence

Theorem 11.3.1 says nothing about how fast the chain converges. The strongest useful notion is the following.

**Definition 11.3.1 (Geometric Ergodicity)** A chain with stationary distribution $\pi$ is **geometrically ergodic** if there are a constant $r<1$ and a function $M(\theta)<\infty$ such that

$$
\sup_A\big\lvert\mathbb{P}\big(\theta^{(t)}\in A\mid\theta^{(0)}=\theta\big)-\pi(A)\big\rvert\le M(\theta)\,r^t\quad\text{for all }\theta\text{ and }t;
$$
it is *uniformly ergodic* if $M$ can be taken bounded.

:::

The AR(1) chain is geometrically ergodic with $r=\lvert\rho\rvert$, and its constant $M(\theta)$ grows with the distance of $\theta$ from $\mu$. The independence sampler with bounded weights $w\le M$ is uniformly ergodic with $r=1-1/M$ ([Theorem 10.2.1](/3.7.10#thm-10.2.1)), and with unbounded weights it is not even geometrically ergodic. Geometric ergodicity matters mainly because it guarantees a central limit theorem for the ergodic averages (Theorem 11.5.1). But bounds such as $M(\theta)r^t$ can rarely be computed for a realistic posterior, and when they can, they are usually far too pessimistic to tell us how long to run the chain. The practical questions are therefore answered empirically, from the simulated chains themselves.

## 11.4. Starting Values

An MCMC algorithm with transition kernel $K$ constructed to sample from $p(\theta\mid y)$ has two steps: start with some initial value $\theta^{(0)}$, and for $t=1,\dots,T$ apply the kernel to obtain $\theta^{(1)},\dots,\theta^{(T)}$. The practical issues are what to use for $\theta^{(0)}$ and how large $T$ must be. This section treats the first question.

### 11.4.1. Distance from the Stationary Distribution

For an ergodic chain with stationary distribution $p(\theta\mid y)$, the theory guarantees $\theta^{(t)}\xrightarrow{d}p(\theta\mid y)$ from any starting point. Yet if the starting value is very improbable, $p(\theta^{(0)}\mid y)\ll p(\hat\theta_{\mathrm{MAP}}\mid y)$, where $\hat\theta_{\mathrm{MAP}}$ is the posterior mode, the convergence can take a long time.

**Example 11.4.1 (Starting an AR(1) Chain Far Out)** Take the AR(1) process of Example 11.2.5 with $\mu=0$, $\rho=0.99$ and $\sigma^2=1-0.99^2$,

$$
\theta^{(t)}=0.99\,\theta^{(t-1)}+\varepsilon_t,\qquad\varepsilon_t\overset{\text{iid}}{\sim}\mathcal{N}\big(0,1-0.99^2\big),
$$
whose stationary distribution is $\mathcal{N}(0,1)$; think of it as a sampler for the posterior $p(\theta\mid y)=\mathcal{N}(0,1)$. If $\theta^{(0)}\sim p(\theta\mid y)$, then $\theta^{(t)}\sim p(\theta\mid y)$ for all $t$: the chain is stationary from the start. If instead $\theta^{(0)}=100$, a value $100$ posterior standard deviations from the mode, then $\mathbb{E}(\theta^{(t)}\mid\theta^{(0)})=100\cdot0.99^t$, which falls below $2$ only for $t>\log(0.02)/\log(0.99)=389.2$. The first $390$ or so iterations are not draws from anything resembling the posterior; included in an average, they would bias the estimate of the posterior mean (by about $100/(1-0.99)/T=10^4/T$ for a run of length $T$, before any burn-in is discarded).

![AR(1) chain with ρ = 0.99 and stationary distribution N(0, 1); the horizontal lines mark ±2. Left: started from a draw of the stationary distribution, the chain is stationary at once, although strongly autocorrelated. Right: started at θ₀ = 100, it approaches the stationary distribution along the curve 100 · 0.99^t (dashed) and enters the band ±2 only after about 390 iterations (dotted line).](./plots/ar1_start.py)

:::

The left panel also shows the second practical problem: even a chain that is stationary from the start wanders slowly when $\rho$ is close to $1$, and in $1000$ iterations it visits the tails of $\mathcal{N}(0,1)$ only in a few long excursions. That is the question of §11.5.

### 11.4.2. Choosing Starting Values

Geyer's advice is short: *any point you don't mind having in a sample is a good starting point*. Common methods for finding good starting values are:

- **burn-in**: start anywhere and throw away the first iterations, as in Example 11.4.1;
- start at the **maximum likelihood estimator**, $\arg\max_\theta p(y\mid\theta)$;
- start at the **maximum a posteriori estimate**, $\arg\max_\theta p(\theta\mid y)$, found by numerical optimization ([3.5.4](/3.5.4));
- use multiple starting points (say $5$ to $10$), dispersed over the plausible range of the posterior.

The methods serve different purposes. Starting at the mode puts the chain at once in a region of high posterior density and makes a long burn-in unnecessary, which is Geyer's argument for running one long chain from a good point. But a chain started at the mode cannot reveal that it has not explored the posterior: if all chains start at the same point, their agreement says nothing. Diagnostics such as $\hat R$ compare chains that started from *overdispersed* values, more spread out than the posterior, and conclude convergence only when the chains have forgotten their different starting points. For a model with several modes, dispersed starting values are also the only practical way to discover them. Overdispersion is relative to the posterior, which is unknown before the run; a rough idea of its location and scale can come from a mode and the curvature there (a normal approximation, [3.7.5](/3.7.5)), or from a preliminary run (§11.6.1). Modern software chooses random starting values: Stan, for example, draws them uniformly from $(-2,2)$ on an unconstrained scale (positive parameters are first log-transformed), which is dispersed for parameters of order $1$.

## 11.5. How Long to Run the Chain

The question splits into two: how many iterations to discard as burn-in, and how many to keep after "convergence".

### 11.5.1. Mixing and Stationarity

A good set of simulations has two properties. It is *stationary*: the distribution of the draws no longer changes along the chain, which a chain that is still drifting from its starting point or wandering slowly from one region to another does not achieve. And it is *mixing*: several chains, started from dispersed values, cover the same region and are indistinguishable from each other. Neither property implies the other.

![Four situations in convergence assessment. (a) Random walk Metropolis chains for a standard bivariate normal target, started at the four corners (squares), after 1000 iterations: they have mixed. (b) The same chains after 50 iterations: each is still close to its start. (c) Two chains for a bimodal target, each stationary within one mode but never crossing to the other: stationary, not mixed. (d) Two chains started in the left tail of N(0, 1) with very small steps: they overlap but drift together toward the center, so they are not stationary; R-hat without splitting is 1.11, split-R-hat 1.71.](./plots/mixing_stationarity.py)

Panels (a) and (b) differ only in the number of iterations: (b) shows that the burn-in is not over. In (c) each chain on its own looks perfect, and only the comparison of chains reveals the problem. In (d) the chains overlap, so a comparison of chain means alone is not very sensitive, but within each chain the first half differs from the second. This is why the chains are split in half before the potential scale reduction is computed ([3.7.10](/3.7.10), §10.6.1): splitting turns a within-chain trend into a between-sequence difference. Besides **trace plots** of the draws, *cumulative mean plots*, the running average $\frac1t\sum_{s\le t}h(\theta^{(s)})$ against $t$ for each chain, are useful: they should settle down and agree across chains.

### 11.5.2. Potential Scale Reduction in Practice

The Gelman–Rubin diagnostic starts $m$ independent chains from values that are well dispersed relative to $p(\theta\mid y)$ and computes, for each scalar estimand $\psi$, the between-chain and within-chain variances $B$ and $W$, the estimate $\widehat{\operatorname{var}}^+(\psi\mid y)=\frac{n-1}nW+\frac1nB$ of the marginal posterior variance, and the **potential scale reduction factor** $\hat R_\psi=\sqrt{\widehat{\operatorname{var}}^+(\psi\mid y)/W}$; the definitions and the reason why $\hat R\ge1$ approximately are in [Definition 10.6.1](/3.7.10#def-10.6.1) and [Proposition 10.6.1](/3.7.10#prop-10.6.1). If all $\hat R_\psi$ are close to $1$, there is no evidence of non-convergence. What counts as "close" has become stricter over time: Gelman and Rubin (1992) suggested values below about $1.2$, Gelman et al. (2013) use $1.1$, and the rank-normalized split-$\hat R$ of Vehtari et al. (2021) is used with the threshold $1.01$. Two caveats apply to all versions.

1. A small $\hat R$ does not imply convergence. If the starting points are not dispersed enough, all chains may miss an important part of the parameter space. This happens in particular when the posterior is multimodal and no chain starts in the basin of one of the modes.
2. $\hat R$ works best for quantities that are approximately normal, because it is based on means and variances. Looking at transformed quantities can therefore be better for examining convergence: log-transform positive quantities and logit-transform quantities on $(0,1)$. Rank normalization (replacing the draws by normal scores of their ranks before computing $\hat R$) achieves the same effect automatically and also works for heavy-tailed posteriors, for which means and variances may not exist.

![Random walk Metropolis for the equal mixture of N(−4, 1) and N(4, 1), four chains of 2000 iterations; the dotted line marks the end of the burn-in. Left: all chains started near the left mode; they agree perfectly, split-R-hat is 1.01, and the estimated mean is −3.92 instead of 0. Right: dispersed starting values reveal the two modes, split-R-hat is 4.48.](./plots/bimodal_rhat.py)

The left panel is the first caveat in its simplest form. The sampler is well tuned for each mode but almost never crosses the region of low density between them, so a run that never visits the right mode looks converged by every within-mode criterion. Dispersed starts (right) do not repair the sampler, but they reveal the problem; the estimated mean $-0.01$ is correct only because two chains happen to sit in each mode, and the chains say nothing about the relative weights of the modes. The remedy is a better sampler (for a mixture model, one that moves between components) or a reparametrization.

In R, the package coda (Output Analysis and Diagnostics for MCMC) provides functions for summarizing and plotting the output of MCMC simulations and for diagnostic tests of convergence to the stationary distribution. For chains stored as an `mcmc.list`:

```r
library(coda)
chains <- mcmc.list(lapply(1:4, function(k) mcmc(run_sampler(start = starts[k, ]))))
gelman.diag(chains)   # point estimate and upper confidence limit of R-hat for each parameter
gelman.plot(chains)   # R-hat computed on growing initial segments of the chains
```

The function `run_sampler` stands for any sampler that returns a matrix of draws. `gelman.diag` reports, for each parameter, a point estimate of $\hat R$ with an upper confidence limit, and a multivariate version for all parameters jointly. By default (`autoburnin = TRUE`) it discards the first half of each chain; it does not split the chains, and it applies a small correction for the sampling variability of the variance estimates. The values are therefore close to, but not identical with, the split-$\hat R$ of [3.7.10](/3.7.10). `gelman.plot` shows how $\hat R$ evolves as more iterations are included, which helps to choose the burn-in.

### 11.5.3. The Geweke Diagnostic

A diagnostic that needs only a single chain compares the mean of its first part with the mean of its last part.

**Definition 11.5.1 (Geweke Diagnostic)** Let $\psi_1,\dots,\psi_n$ be the values of a scalar estimand along one chain, and let $A$ be the first $n_A$ iterations and $B$ the last $n_B$ (by default $10\%$ and $50\%$ of the chain). The **Geweke diagnostic** is

$$
Z=\frac{\bar\psi_A-\bar\psi_B}{\sqrt{\hat S_A(0)/n_A+\hat S_B(0)/n_B}},
$$
where $\bar\psi_A$, $\bar\psi_B$ are the means of the two segments and $\hat S_A(0)$, $\hat S_B(0)$ are estimates of the spectral density at frequency zero of each segment, so that $\hat S(0)/n$ estimates the variance of a segment mean under autocorrelation (in the notation of [Proposition 10.6.2](/3.7.10#prop-10.6.2), $S(0)=\sigma^2\tau$).

:::

If the chain is stationary and the two segments are far enough apart to be nearly independent, $Z$ is approximately $\mathcal{N}(0,1)$ (Geweke, 1992); values of $\lvert Z\rvert$ beyond $2$ indicate that the beginning and the end of the chain are not drawn from the same distribution. In that case it may be useful to discard the first iterations and see whether the rest of the chain has converged. The coda functions are `geweke.diag`, which computes $Z$, and `geweke.plot`, which recomputes it after discarding successively larger numbers of iterations from the beginning of the chain.

![Geweke Z-scores for AR(1) chains θ_t = ρ θ_{t−1} + ε_t with ε_t ~ N(0, 1), θ₀ = 0 and 1000 iterations, after discarding the first k iterations for 20 values of k between 0 and 500; the dashed lines mark ±1.96. For ρ = 0 the scores scatter around 0; for ρ = 0.9 and especially ρ = 0.99 runs of values beyond ±2 appear.](./plots/geweke_ar1.py)

The chains in the figure are all started at the center of their stationary distribution $\mathcal{N}(0,1/(1-\rho^2))$, so there is no burn-in problem in the sense of §11.4. The large $Z$-scores for $\rho=0.99$ reflect slow mixing instead: with integrated autocorrelation time $\tau=(1+\rho)/(1-\rho)=199$, a chain of $1000$ iterations contains only about five independent pieces of information, and its first and last segments really do differ. The plot also shows how to read such a diagnostic. With $20$ correlated tests, an occasional value beyond $\pm2$ is expected even for a stationary chain; a systematic pattern, such as a run of large values that disappears once enough initial iterations are discarded, is what indicates a burn-in problem. The Geweke diagnostic can detect non-stationarity within a chain, but like any single-chain method it cannot detect a mode that the chain never visited.

### 11.5.4. Monte Carlo Error and Effective Sample Size

After convergence, the chain is used to approximate posterior expectations,

$$
\mathbb{E}\big(h(\theta)\mid y\big)=\int_\Theta h(\theta)\,p(\theta\mid y)\,\mathrm{d}\theta\quad\text{by}\quad\hat h_T=\frac1T\sum_{t=1}^Th\big(\theta^{(t)}\big),
$$
where $\theta^{(t)}$ is the $t$-th iteration of the MCMC sampler. Under the conditions of Theorem 11.3.1, $\hat h_T\to\mathbb{E}(h(\theta)\mid y)$ almost surely, the Markov chain analog of the **strong law of large numbers**. Under stronger conditions the error is approximately normal.

**Theorem 11.5.1 (Markov Chain Central Limit Theorem)** Let the chain be geometrically ergodic with stationary distribution $p(\theta\mid y)$, and let $\mathbb{E}\big(\lvert h(\theta)\rvert^{2+\delta}\mid y\big)<\infty$ for some $\delta>0$ (for a reversible chain, $\mathbb{E}(h(\theta)^2\mid y)<\infty$ suffices). Then

$$
\sqrt T\big(\hat h_T-\mathbb{E}(h(\theta)\mid y)\big)\xrightarrow{d}\mathcal{N}(0,\sigma_h^2),\qquad\sigma_h^2=\operatorname{Var}\big(h(\theta)\mid y\big)\Big[1+2\sum_{k=1}^\infty\rho_k\Big],
$$
where $\rho_k$ is the lag-$k$ autocorrelation of the sequence $h(\theta^{(t)})$ in stationarity, and the series converges.

:::

Informally, $\hat h_T\overset{\cdot}{\sim}\mathcal{N}\big(\mathbb{E}(h(\theta)\mid y),\sigma_h^2/T\big)$. Compared with $T$ independent draws, the variance is inflated by the factor $1+2\sum_k\rho_k$, the **integrated autocorrelation time**, and $T$ correlated draws are worth

$$
n_{\mathrm{eff}}=\frac{T}{1+2\sum_{k=1}^\infty\rho_k}
$$
independent ones. This is the **effective sample size**: the number of independent draws that would give the same precision. Its estimation from several chains, with the truncation of the sum of estimated autocorrelations, and the resulting **Monte Carlo standard error** $\sqrt{\widehat{\operatorname{var}}^+/\hat n_{\mathrm{eff}}}$ are given in [Definition 10.6.2](/3.7.10#def-10.6.2). The variance formula is [Proposition 10.6.2](/3.7.10#prop-10.6.2); the theorem adds that the error is asymptotically normal, so that $\hat h_T\pm2\,\mathrm{MCSE}$ is an approximate $95\%$ interval for the posterior expectation. The conditions matter: for the independence sampler with unbounded weights (Example 10.2.2) the chain is not geometrically ergodic, and a central limit theorem with this variance need not hold even though the averages converge.

**Example 11.5.1 (Effective Sample Size of AR(1) Chains)** For the AR(1) process $\theta^{(t)}\mid\theta^{(t-1)}\sim\mathcal{N}\big(\mu+\rho(\theta^{(t-1)}-\mu),\sigma^2\big)$ the autocorrelations are $\rho_k=\rho^k$, so

$$
1+2\sum_{k=1}^\infty\rho^k=\frac{1+\rho}{1-\rho},\qquad n_{\mathrm{eff}}=T\,\frac{1-\rho}{1+\rho}.
$$
For $T=1000$ this gives $n_{\mathrm{eff}}=1000$ for $\rho=0$, $52.6$ for $\rho=0.9$ and $5.0$ for $\rho=0.99$. The function `effectiveSize` of coda estimates $n_{\mathrm{eff}}$ from a single chain, with the spectral density at frequency zero estimated from a fitted autoregressive model:

```r
library(plyr)
rwalk <- function(n, theta0, rho) {   # AR(1) chain with N(0, 1) innovations
  x <- numeric(n); prev <- theta0
  for (t in 1:n) { prev <- rho * prev + rnorm(1); x[t] <- prev }
  x
}
d <- ddply(data.frame(rho = c(0, .9, .99)), .(rho),
           function(x) data.frame(x = rwalk(1000, 0, x$rho)))
ddply(d, .(rho), summarize, effective_size = round(coda::effectiveSize(x)))
```

One run gave:

```text
   rho effective_size
1 0.00           1000
2 0.90             49
3 0.99             11
```

The estimates for $\rho=0$ and $\rho=0.9$ are close to the exact values. For $\rho=0.99$ the estimate is twice the exact value: a run of $1000$ iterations, only five autocorrelation times long, contains too little information to estimate its own autocorrelation. An effective sample size that is a small fraction of the number of iterations is itself unreliable, and the chain should be run longer.

:::

How many effective draws are needed? Gelman et al. (2013) recommend a total of about $100$ to $2000$ effective draws, and Vehtari et al. (2021) at least about $400$ before $\hat R$ and the Monte Carlo standard errors are trusted ([3.7.10](/3.7.10), §10.6.3). But the answer depends on what is to be estimated. A posterior mean needs relatively few, since its Monte Carlo error only has to be small compared with the posterior standard deviation: with $n_{\mathrm{eff}}=100$ the MCSE is a tenth of it. Probabilities of rare events need many more. The estimate of a tail probability $p$ is the mean of the indicator $\boldsymbol{1}\{\theta\in A\}$, with variance $p(1-p)$, so its relative Monte Carlo error is

$$
\frac{\mathrm{MCSE}}{p}=\sqrt{\frac{1-p}{p\,n_{\mathrm{eff}}}},
$$
and a relative error of $10\%$ for $p=0.01$ requires $n_{\mathrm{eff}}=0.99/(0.01\cdot0.01)=9900$, where the effective sample size is that of the indicator, which is usually smaller than that of $\theta$ itself.

## 11.6. A Practical Workflow

### 11.6.1. Recommended Steps

Putting the pieces together gives the following routine:

1. Run one long chain and keep it running; it gives a first impression of the location and scale of the posterior and of the mixing of the sampler.
2. Run multiple chains, following Gelman et al. (2013):
   - start them from values that are dispersed relative to the posterior learned from the long chain (for example, centered at its mean with two or three times its standard deviation);
   - monitor the potential scale reduction factor until it is below $1.1$ (with modern rank-normalized split-$\hat R$, below $1.01$) for all quantities of interest;
   - monitor trace plots and cumulative mean plots;
   - discard the burn-in; the conventional first half of each chain is a safe default, though often more than necessary;
   - run until the effective sample size is around $2000$, or larger if tail quantities are of interest.
3. Use all retained draws from all chains for posterior inference, and report Monte Carlo standard errors.

If things are not going well, check the **identifiability** of the parameters: a parameter that the likelihood cannot determine (for example, two parameters entering only through their sum) gives a posterior that is flat or ridge-shaped in some direction, which no sampler explores efficiently, and with a flat prior it may give an improper posterior. Otherwise construct a better sampler. The lessons of Example 10.6.2 apply: transform to unconstrained and roughly normal parameters, integrate out what can be integrated analytically, and update strongly dependent parameters jointly. Besides coda, the R package MCMCpack provides ready-made samplers for many standard models.

### 11.6.2. Debugging

Errors in MCMC code rarely announce themselves: a wrong sampler still produces a chain, and its chains may even agree. Some useful debugging ideas:

- build up from simple models that have already been debugged;
- when adding a new parameter, first fix it at a reasonable value, then let it vary;
- simulate fake data, repeating the following steps: draw "true parameters" from the prior distribution (which must therefore be a **proper prior**), simulate data from the model with these parameters, obtain draws from the posterior distribution given the simulated data, and compare the distribution of the posterior draws with the "true parameters".

In the last check, if the sampler is correct, the true parameter behaves like one more draw from the posterior: its rank among the posterior draws is uniformly distributed over repetitions, and nominal $50\%$ and $95\%$ posterior intervals contain it in $50\%$ and $95\%$ of the repetitions. Systematic deviations point to an error in the sampler or in the model code. This procedure (Cook, Gelman and Rubin, 2006), in its refined form based on ranks, is called *simulation-based calibration* (Talts et al., 2018).

Common problems are a conceptual flaw in part of the model, and a prior that is too vague. A vague prior may give an improper posterior, which can be detected by looking for draws that make no substantive sense, such as an implausibly large or small variance parameter that keeps drifting.

**Example 11.6.1 (An Improper Posterior in a Hierarchical Model)** In the normal **hierarchical model** for the eight schools ([3.7.6](/3.7.6), §6.6.3), the prior $p(\mu,\tau)\propto1/\tau$, uniform on $\log\tau$, gives an improper posterior: near $\tau=0$ the posterior behaves like $c/\tau$, whose integral diverges. Yet every full conditional is a proper distribution (normal for the school effects and for $\mu$, scaled inverse-$\chi^2$ for $\tau^2$), so a Gibbs sampler runs without complaint. Its output shows the problem: $\tau$ drifts toward $0$, with ever longer stretches at tiny values, the school effects collapse onto $\mu$, and the running means never settle. No stationary distribution exists, and by part 3 of the ergodic theorem the chain cannot converge. The remedy is a different prior (uniform on $\tau$, or a half-Cauchy prior), not a longer run.

## 11.7. Software Output: An RStan Example

Specialized software implements the samplers and diagnostics of this and the previous chapter. Stan, with its R interface RStan, translates a model description into a sampler based on Hamiltonian Monte Carlo (by default the No-U-Turn Sampler, NUTS), which uses the gradient of the log posterior to make long moves with high acceptance probability; this sampler is not treated in detail here, but its output is read in the same way as that of any MCMC run.

**Example 11.7.1 (Normal Model in Stan)** Let $Y_i\overset{\text{iid}}{\sim}\mathcal{N}(\mu,\sigma^2)$ with the prior $p(\mu,\sigma)\propto\frac{1}{1+\sigma^2}\boldsymbol{1}\{\sigma>0\}$, a flat prior on $\mu$ and a half-Cauchy prior on $\sigma$ (the model of Example 10.3.3). In Stan:

```r
library(rstan)
model <- "
data {
  int<lower=1> n;
  real y[n];
}
parameters {
  real mu;
  real<lower=0> sigma;
}
model {
  sigma ~ cauchy(0, 1);
  y ~ normal(mu, sigma);
}
"
y <- rnorm(10)
m <- stan_model(model_code = model)
r <- sampling(m, list(n = length(y), y = y))
r
library(plyr)
laply(extract(r, c("mu", "sigma")), function(x) length(unique(x)) / length(x))
```

(Since Stan 2.33 the data declaration is written `array[n] real y;`.) No statement for `mu` means a flat prior, and the constraint `<lower=0>` turns the Cauchy statement for `sigma` into a half-Cauchy prior. The defaults of `sampling` are `chains = 4`, `iter = 2000` (of which the first half, `warmup = 1000`, is discarded), `thin = 1`, `pars` (the parameters whose draws are saved; by default all) and `init = "random"`. The output of one run was:

```text
Warning: There were 1 divergent transitions after warmup. Increasing adapt_delta above 0.8 may help.
Warning: Examine the pairs() plot to diagnose sampling problems

Inference for Stan model: 6c86a547f723283854dd490525d54ee4.
4 chains, each with iter=2000; warmup=1000; thin=1;
post-warmup draws per chain=1000, total post-warmup draws=4000.

       mean se_mean   sd  2.5%   25%   50%   75% 97.5% n_eff Rhat
mu    -0.30    0.01 0.38 -1.06 -0.55 -0.30 -0.05  0.45  2415    1
sigma  1.15    0.01 0.29  0.74  0.95  1.10  1.29  1.85  1701    1
lp__  -6.89    0.03 1.12 -9.93 -7.29 -6.56 -6.13 -5.83  1528    1

Samples were drawn using NUTS(diag_e).
For each parameter, n_eff is a crude measure of effective sample size,
and Rhat is the potential scale reduction factor on split chains (at
convergence, Rhat=1).

[1] 0.85025 0.85025
```

:::

The table is read column by column:

| Column | Meaning |
|---|---|
| `mean`, `sd` | posterior mean and standard deviation, estimated from the $4000$ retained draws |
| `se_mean` | Monte Carlo standard error of the posterior mean, $\mathrm{sd}/\sqrt{n_{\mathrm{eff}}}$: for `mu`, $0.38/\sqrt{2415}=0.008$ |
| `2.5%` … `97.5%` | posterior quantiles; `2.5%` and `97.5%` give the $95\%$ central posterior interval, $(-1.06,0.45)$ for $\mu$ |
| `n_eff` | effective sample size; here about $40\%$ to $60\%$ of the $4000$ draws, far more efficient than a random walk sampler |
| `Rhat` | split-$\hat R$, rounded to $1$: no evidence of non-convergence |
| `lp__` | the log posterior density up to a constant, evaluated on the unconstrained scale (for $\log\sigma$, including the Jacobian of the transformation); it is monitored like a parameter |

The posterior standard deviation of $\mu$, $0.38$, is close to $\hat\sigma/\sqrt n=1.15/\sqrt{10}=0.36$, as expected for a flat prior on $\mu$. The last line computes the proportion of distinct values among the draws of each parameter. For a random walk Metropolis sampler this is the acceptance rate ([3.7.10](/3.7.10), §10.3.3); for NUTS it is only the proportion of iterations in which the state changed, which is the same for both parameters because they move together. NUTS has no single accept/reject step, and its own acceptance statistic (`accept_stat__` in `get_sampler_params(r)`), whose average is tuned during warm-up toward `adapt_delta = 0.8`, is a different quantity. The warning about a divergent transition is specific to Hamiltonian Monte Carlo: a trajectory became numerically unstable, which typically happens in regions of high curvature that the sampler then explores poorly. A single divergence in $4000$ iterations of this simple model is probably harmless, but divergences should always be examined, for example with the suggested `pairs()` plot, and removed by increasing `adapt_delta` or by reparametrization before the results are trusted. Since `y <- rnorm(10)` is drawn without a fixed seed, a new run gives different data and different numbers. Current versions of Stan report the rank-normalized split-$\hat R$ and separate effective sample sizes for the center of the distribution and for its tails (`ess_bulk`, `ess_tail`), following Vehtari et al. (2021); the interpretation is the same.

## Summary

| Question | Condition | Failure when it is missing | Result |
|---|---|---|---|
| Is there a stationary distribution? | positive recurrence (on a finite state space automatic for irreducible chains) | random walk on $\mathbb{Z}$ (Example 11.2.4); improper posterior (Example 11.6.1) | Theorem 11.2.2, parts 2 and 3 |
| Is it unique? | irreducibility | identity matrix, reducible chain (Examples 11.1.3, 11.1.4); reducible Gibbs sampler (Example 11.3.2) | Theorem 11.2.1 |
| Is it the limit from every start? | aperiodicity | alternating coin, cycle (Examples 11.1.5, 11.2.1, 11.3.1) | Theorem 11.2.2, part 1; [Theorem 9.3.3](/3.5.9#thm-9.3.3) |

- Theory: An irreducible, aperiodic, positive recurrent (ergodic) chain has a unique stationary distribution $\pi$ with $\pi_i=1/\mathbb{E}T_i$ (Lemma 11.2.2), converges to it from every start, and its time averages converge to $\pi$-expectations (Theorem 11.2.2). MCMC samplers satisfy detailed balance or are compositions of steps that do (Proposition 11.3.1), so the posterior is invariant by construction; an invariant probability makes positive recurrence automatic (Proposition 11.3.2), and only irreducibility and aperiodicity remain to be checked (Theorem 11.3.1). The AR(1) process (Example 11.2.5) is the model case: stationary distribution $\mathcal{N}(\mu,\sigma^2/(1-\rho^2))$, geometric convergence at rate $\lvert\rho\rvert$, autocorrelations $\rho^k$.
- Starting values: Any point one would not mind having in the sample is a good start; far-out starts need burn-in (Example 11.4.1: about $390$ iterations from $100$ standard deviations with $\rho=0.99$). Starting at the MLE or the posterior mode shortens burn-in; several overdispersed starts are needed for diagnostics and to find multiple modes.
- Burn-in and convergence: We need both mixing and stationarity. Monitor split-$\hat R$ (below $1.1$, nowadays $1.01$), trace plots and cumulative means; a small $\hat R$ does not prove convergence (missed modes), and transformations or rank normalization make it more reliable. The Geweke diagnostic (Definition 11.5.1) compares the beginning and the end of one chain.
- After convergence: By the Markov chain central limit theorem (Theorem 11.5.1), the Monte Carlo error is $\sqrt{\operatorname{Var}(h\mid y)/n_{\mathrm{eff}}}$ with $n_{\mathrm{eff}}=T/(1+2\sum_k\rho_k)$; for AR(1) chains $n_{\mathrm{eff}}=T(1-\rho)/(1+\rho)$ (Example 11.5.1). Aim for a few hundred to $2000$ effective draws, many more for tail probabilities.
- Workflow and software: A long pilot chain, then several dispersed chains, diagnostics, burn-in, inference from all retained draws; check identifiability, improve the sampler, and debug with fake-data simulation. Software output such as that of RStan (Example 11.7.1) reports posterior summaries together with `se_mean`, `n_eff` and `Rhat`, which should be read before the summaries.

## Questions

1. Let $P=\begin{bmatrix}0&1&0\\\frac12&0&\frac12\\0&1&0\end{bmatrix}$ on $\{0,1,2\}$. Is the chain irreducible? What is its period? Find the stationary distribution and the mean return times. Does $\pi^{(t)}$ converge for $\theta^{(0)}=0$? What changes for the lazy chain $\frac12(I+P)$?

   **Answer** Every state can be reached from every other ($0\to1\to2\to1\to0$), so the chain is irreducible. From $0$ or $2$ the chain always moves to $1$, and from $1$ always to $0$ or $2$, so it alternates between $\{1\}$ and $\{0,2\}$; returns are possible only at even times, and every state has period $2$. Solving $\pi=\pi P$: $\pi_0=\frac12\pi_1$, $\pi_2=\frac12\pi_1$, so $\pi=\big(\frac14,\frac12,\frac14\big)$, unique by Theorem 11.2.1. By Lemma 11.2.2 applied to the lazy chain, or by Theorem 11.2.2, the mean return times are $1/\pi_i$: $4$, $2$ and $4$. Directly: let $h$ be the expected time to reach $0$ from $1$; with probability $\frac12$ the next step goes to $0$, and with probability $\frac12$ it goes to $2$, from where the chain returns to $1$ after one more step, so $h=1+\frac12(1+h)$ and $h=3$. Hence $\mathbb{E}T_0=1+h=4$. From $\theta^{(0)}=0$, $\pi^{(t)}=(0,1,0)$ for odd $t$ and $\big(\frac12,0,\frac12\big)$ for even $t\ge2$, so there is no limit. The lazy chain has the same stationary distribution, is aperiodic, and converges to $\big(\frac14,\frac12,\frac14\big)$ from every start.
2. For the AR(1) chain $\theta^{(t)}=\rho\,\theta^{(t-1)}+\varepsilon_t$, $\varepsilon_t\sim\mathcal{N}(0,1-\rho^2)$, started at $\theta^{(0)}=10$ (ten stationary standard deviations), how many iterations are needed until the conditional mean is within $0.1$ of the stationary mean, for $\rho=0.5$, $0.9$ and $0.99$? Is the variance then also close to its stationary value?

   **Answer** The stationary distribution is $\mathcal{N}(0,1)$ and $\theta^{(t)}\mid\theta^{(0)}\sim\mathcal{N}\big(10\rho^t,1-\rho^{2t}\big)$ (Example 11.2.5). We need $10\rho^t<0.1$, that is, $t>\log(0.01)/\log\rho$: $t\ge7$ for $\rho=0.5$, $t\ge44$ for $\rho=0.9$ and $t\ge459$ for $\rho=0.99$. At these times $\rho^{2t}<10^{-4}$, so the variance $1-\rho^{2t}$ is already within $10^{-4}$ of $1$: the mean, which starts far away, is the slow part. The burn-in grows like $1/(1-\rho)$, the same order as the integrated autocorrelation time $(1+\rho)/(1-\rho)$.
3. Show that the AR(1) kernel $p(\phi\mid\theta)=\mathcal{N}\big(\phi;\mu+\rho(\theta-\mu),\sigma^2\big)$ satisfies detailed balance with respect to $\pi=\mathcal{N}\big(\mu,\sigma^2/(1-\rho^2)\big)$.

   **Answer** Write $a=\theta-\mu$, $b=\phi-\mu$. Up to a constant, $\log\big(\pi(\theta)p(\phi\mid\theta)\big)$ equals

   $$
   -\frac{(1-\rho^2)a^2}{2\sigma^2}-\frac{(b-\rho a)^2}{2\sigma^2}=-\frac{a^2-2\rho ab+b^2}{2\sigma^2},
   $$
   which is symmetric in $a$ and $b$. Hence $\pi(\theta)p(\phi\mid\theta)=\pi(\phi)p(\theta\mid\phi)$, and by Proposition 11.3.1 the normal distribution is stationary, in agreement with Example 11.2.5. The joint density of $(\theta^{(t-1)},\theta^{(t)})$ in stationarity is bivariate normal with correlation $\rho$.
4. Consider the chain on $\{0,1,2,\dots\}$ with $P_{i,i+1}=p$ for all $i$, $P_{i,i-1}=1-p$ for $i\ge1$ and $P_{00}=1-p$, where $0<p<1$. For which $p$ does it have a stationary distribution? What does Theorem 11.2.2 say in the other cases?

   **Answer** The chain is irreducible, and aperiodic because $P_{00}>0$. Try detailed balance: $\pi_ip=\pi_{i+1}(1-p)$ gives $\pi_i=\pi_0r^i$ with $r=p/(1-p)$; at state $0$ the balance $\pi_0=\pi_0(1-p)+\pi_1(1-p)$ also holds, so $\pi=\pi P$. For $p<\frac12$, $r<1$ and normalizing gives the geometric distribution $\pi_i=(1-r)r^i$; by part 2 of Theorem 11.2.2 the chain is positive recurrent and converges to it. For $p\ge\frac12$, $r\ge1$ and $\sum_i\pi_0r^i=\infty$: by part 3 no stationary distribution exists and $\pi^{(t)}_i\to0$ for every $i$. (For $p=\frac12$ the chain is null recurrent, for $p>\frac12$ transient: it drifts to infinity.)
5. In the left panel of the figure for the bimodal target in §11.5.2, all four chains give split-$\hat R=1.01$. Explain why $\hat R$ cannot detect the problem, and describe two things that would.

   **Answer** $\hat R$ compares the variance between and within the chains that were run; if all chains explore the same mode, they agree with each other and are stationary within that mode, so $B\approx W/n$ and $\hat R\approx1$. The diagnostic measures agreement, not coverage of the posterior. Starting values dispersed widely enough to fall into both basins reveal the second mode (right panel, $\hat R=4.48$); so would knowledge of the posterior's structure, for example a search for local modes by optimization from many starting points, or comparing the unnormalized posterior density at the modes found. Correct inference then requires a sampler that moves between the modes, since chains stuck in different modes give the right mean only by accident and say nothing about the weights of the modes.
6. An AR(1)-like sampler has $\rho=0.9$ for the parameter of interest. How many iterations are needed for an effective sample size of $2000$? How large an effective sample size is needed to estimate a tail probability of about $0.05$ with a relative Monte Carlo error of $5\%$?

   **Answer** By Example 11.5.1, $n_{\mathrm{eff}}=T(1-\rho)/(1+\rho)=T/19$, so $T=38\,000$ iterations. For the tail probability, the relative error $\sqrt{(1-p)/(p\,n_{\mathrm{eff}})}=0.05$ gives $n_{\mathrm{eff}}=\frac{0.95}{0.05\cdot0.0025}=7600$, effective in the sense of the indicator $\boldsymbol{1}\{\theta\in A\}$, whose autocorrelation is generally different from (and often larger than) that of $\theta$.
7. Why does the Geweke diagnostic signal a problem for the AR(1) chain with $\rho=0.99$ in §11.5.3, although it was started at the center of its stationary distribution? What would you do?

   **Answer** There is no burn-in problem: started at the stationary mean, the chain is already approximately stationary. But its integrated autocorrelation time is $(1+\rho)/(1-\rho)=199$, so $1000$ iterations correspond to an effective sample size of about $5$. Over a few hundred iterations the chain wanders slowly through $\mathcal{N}(0,50)$, the means of the first $10\%$ and the last $50\%$ really differ, and the spectral density estimates from short segments are themselves unreliable. Discarding more iterations does not help, since the problem is not the start. The chain must be run much longer (tens of thousands of iterations for a few hundred effective draws) or, for a real sampler, replaced by one with lower autocorrelation.
8. In the RStan output of Example 11.7.1, verify `se_mean` for `sigma` and `lp__`. What is an approximate $95\%$ interval for the posterior mean of $\sigma$ that accounts for Monte Carlo error only? Why is the posterior distribution of $\sigma$ skewed to the right?

   **Answer** $\mathrm{se\_mean}=\mathrm{sd}/\sqrt{n_{\mathrm{eff}}}$: for `sigma`, $0.29/\sqrt{1701}=0.0070$, printed as $0.01$; for `lp__`, $1.12/\sqrt{1528}=0.029$, printed as $0.03$. The posterior mean of $\sigma$ is therefore known to within $1.15\pm2\cdot0.007=(1.136,1.164)$ as far as simulation error is concerned; this is the precision of the Monte Carlo estimate, not a posterior interval for $\sigma$, which is $(0.74,1.85)$. With $n=10$ observations the posterior of a scale parameter is skewed: $\sigma^2\mid y$ is approximately a scaled inverse-$\chi^2$ distribution with $n-1=9$ degrees of freedom, which has a long right tail. Accordingly the mean $1.15$ exceeds the median $1.10$, and the interval $(0.74,1.85)$ extends farther above the median than below it.
