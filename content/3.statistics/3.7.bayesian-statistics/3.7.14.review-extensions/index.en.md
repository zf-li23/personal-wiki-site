---
title: Review and Extensions
description: A map of the course (modeling, inference by analysis and simulation, asymptotics, model checking and comparison) and a pipeline for learning new algorithms; then extensions, namely auxiliary-variable methods and the slice sampler, Hamiltonian Monte Carlo, approximate Bayesian computation (rejection ABC, tolerances, summary statistics, ABC-MCMC, sequential ABC), and Bayesian nonparametric models built on the Dirichlet process (stick-breaking, the Chinese restaurant process, Dirichlet process mixtures and their Gibbs samplers).
---

This last chapter looks back and looks ahead. The first section is a compact map of the course: every Bayesian analysis of the previous thirteen chapters consists of the same three stages (writing down a model, computing the posterior, checking and comparing the model), and the map places each method in its stage with a link to the chapter that treats it. It also proposes a fixed sequence of questions for studying any new algorithm. The remaining sections apply that sequence to four extensions, each of which removes a limitation of the methods met so far. The **Metropolis–Hastings algorithm** and the **Gibbs sampler** of [3.7.10](/3.7.10) move by local random steps; *auxiliary variables* (§14.2) can simplify the moves or let the chain escape local modes, and *Hamiltonian Monte Carlo* (§14.3) uses the gradient of the log posterior to make long, directed moves. All these samplers need the likelihood; *approximate Bayesian computation* (§14.4) needs only the ability to simulate data from the model. Finally, all models so far had a fixed, finite number of parameters; *Bayesian nonparametric* models (§14.5) let the number of parameters grow with the data, here through the Dirichlet process and its use in clustering. The Markov chain theory behind all samplers is in [3.5.9](/3.5.9) and [3.7.11](/3.7.11) and is not repeated.

## 14.1. Course Review

### 14.1.1. The Basic Scheme

A Bayesian analysis rests on one formula, $p(\theta\mid y)\propto p(y\mid\theta)\,p(\theta)$: the prior and the sampling distribution go in, the posterior comes out, and every question is answered by the posterior or by predictions derived from it. The course has followed this scheme in three stages.

| Stage | Component | Methods | Chapter |
|---|---|---|---|
| Foundations | interpretations of probability, Bayes' rule, frequentist versus Bayesian paradigm | parameters as random variables; posterior summaries and intervals | [3.7.1](/3.7.1) |
| Modeling: sampling distribution | i.i.d. $y$, one parameter | binomial, Poisson, normal mean or variance | [3.7.1](/3.7.1), [3.7.2](/3.7.2) |
| | i.i.d. $y$, several parameters | nuisance parameters, multinomial–Dirichlet, normal and multivariate normal | [3.7.3](/3.7.3) |
| | $y$ from different sources (groups) | **exchangeability**, hierarchical models, partial pooling | [3.7.6](/3.7.6) |
| | pairs $(x,y)$ | linear regression, shrinkage priors, g-prior | [3.7.12](/3.7.12) |
| | grouped pairs $(x,y)$ | hierarchical linear models | [3.7.13](/3.7.13) |
| | reference | families of distributions, parametrizations, conjugate pairs | [3.7.4](/3.7.4) |
| Modeling: prior | informative, conjugate (prior as additional data) | **conjugate prior** | [3.7.1](/3.7.1), [3.7.2](/3.7.2) |
| | non-informative | flat, **Jeffreys' prior**, **reference prior**, pivotal quantities | [3.7.2](/3.7.2) |
| | weakly informative; priors on hyperparameters | **hyperprior**, half-Cauchy prior for scales | [3.7.6](/3.7.6), [3.7.10](/3.7.10) |
| Inference: analytic | closed-form posteriors and predictive distributions | conjugate updates, marginalization | [3.7.1](/3.7.1)–[3.7.3](/3.7.3) |
| Inference: simulation | direct i.i.d. draws | composition, **grid sampling** | [3.7.5](/3.7.5) |
| | i.i.d. draws from a proposal | **inverse transform sampling**, **rejection sampling**, **importance sampling** | [3.7.9](/3.7.9) |
| | Markov chain Monte Carlo | Metropolis–Hastings, Gibbs, convergence diagnostics | [3.7.10](/3.7.10), [3.7.11](/3.7.11) |
| | gradient-based MCMC; intractable likelihood | Hamiltonian Monte Carlo; approximate Bayesian computation | §14.3, §14.4 |
| Inference: auxiliary tool | large samples | **normal approximation**, consistency, Bernstein–von Mises | [3.7.5](/3.7.5) |
| Model checking | does the model fit? | **posterior predictive check**, test quantities, graphical checks | [3.7.7](/3.7.7) |
| Model comparison | prediction | AIC, DIC, WAIC, cross-validation | [3.7.8](/3.7.8) |
| | selection | BIC, Bayes factors | [3.7.8](/3.7.8), [3.7.12](/3.7.12) |

Two threads run across the stages. The *comparison with frequentist inference* appears in the foundations ([3.7.1](/3.7.1)), in the numerical agreement of non-informative Bayesian and classical answers for the normal and linear models ([3.7.3](/3.7.3), [3.7.12](/3.7.12)), and in asymptotics, where the posterior concentrates around the maximum likelihood estimate ([3.7.5](/3.7.5)). *Hierarchical thinking* (treating related parameters as draws from a common population, so that groups borrow strength from each other) runs from the rat tumors and eight schools of [3.7.6](/3.7.6) through **empirical Bayes** and the James–Stein estimator ([3.7.5](/3.7.5)) to the shrinkage priors and hierarchical regressions of [3.7.12](/3.7.12) and [3.7.13](/3.7.13); the Dirichlet process mixture of §14.5 is one more instance.

### 14.1.2. A Pipeline for Learning Algorithms

New methods keep appearing, and a fixed list of questions helps to understand each of them quickly. The first four concern the population level, where everything is a statement about probability distributions; the last two concern the sample level, where the algorithm meets finite data.

1. *Motivation*: which limitation of existing methods does the algorithm remove?
2. *Steps*: what exactly is computed, in which order?
3. *Intuition*: why should these steps produce what we want?
4. *Theoretical support*: under which conditions is the output correct (for a sampler: which distribution is stationary, does the chain converge)?
5. *Application*: how does it behave on illustrative examples?
6. *Discussion*: efficiency, tuning, the sample size or number of iterations needed, failure modes.

For the Metropolis–Hastings algorithm ([3.7.10](/3.7.10)), for instance, the motivation is the absence of a good global proposal, the steps are proposal and acceptance, the theoretical support is the **detailed balance condition** ([3.5.9](/3.5.9)), and the discussion concerns **optimal scaling** and the **effective sample size**. The extensions below are presented in this order.

## 14.2. Auxiliary Variables: Slice Sampling

### 14.2.1. Auxiliary-Variable Methods

The basic MCMC schemes of [3.7.10](/3.7.10) have two typical weaknesses: random-walk behavior, which makes convergence slow, and the *local-trap problem*, in which a chain stays for a long time near one mode of a multimodal posterior. A popular family of remedies are *auxiliary-variable methods*: we enlarge the parameter space by a variable $u$ that has no meaning in the model, construct a joint distribution $p(\theta,u\mid y)$ whose marginal in $\theta$ is the posterior, and run a Markov chain on $(\theta,u)$, keeping only the $\theta$ draws. A good choice of $u$ can make the full conditionals simple, or can connect modes that the original chain cannot cross.

Examples are simulated tempering and parallel tempering (**replica exchange**), in which the auxiliary variable is a temperature index: at high temperatures the flattened target $p(\theta\mid y)^{1/T}$ is easy to explore, and moves between temperatures carry the chain across low-probability regions; **simulated annealing**, the related optimization method, lowers the temperature deterministically. The **latent variables** of mixture models (§14.5) and the scale-mixture variables of the Bayesian lasso ([3.7.12](/3.7.12)) are auxiliary variables that make every full conditional a standard distribution. The simplest instance is the slice sampler.

### 14.2.2. The Slice Sampler

For a scalar parameter, write the posterior density as the length of a vertical segment:

$$
p(\theta\mid y)=\int_0^{p(\theta\mid y)}\mathrm{d}u .
$$
Hence $p(\theta\mid y)$ is the marginal density of $\theta$ when $(\theta,U)$ is uniformly distributed on the region under the graph of the density, $\{(\theta,u)\colon0<u<p(\theta\mid y)\}$. Sampling uniformly from this region and discarding $u$ therefore samples from the posterior, and a Gibbs sampler on the region has two uniform full conditionals.

**Algorithm 14.2.1 (Slice Sampler)** Given $\theta^{(t-1)}$:

1. draw $u^{(t)}\mid\theta^{(t-1)},y\sim\mathrm{U}\big(0,\,p(\theta^{(t-1)}\mid y)\big)$;
2. draw $\theta^{(t)}\mid u^{(t)},y$ uniformly from the *slice* $S(u^{(t)})=\{\theta\colon p(\theta\mid y)>u^{(t)}\}$.

The algorithm is a two-component **Gibbs sampler** for the uniform distribution on the region under the graph, so this uniform distribution is stationary ([3.7.10](/3.7.10), §10.4). Because only the region matters, the unnormalized posterior $q(\theta\mid y)$ can replace $p(\theta\mid y)$: the region under $q$ is a rescaled copy, with the same marginal for $\theta$. Slice sampling was developed by Neal (2003, *Annals of Statistics*), who also gave the practical procedures of §14.2.4. Its attraction is that it has no proposal scale to tune, adapts automatically to the local width of the density, and can make large moves whenever the slice is wide.

### 14.2.3. Example: The Exponential Distribution

**Example 14.2.1** Let $\theta\mid y\sim\mathrm{Exp}(1)$, $p(\theta\mid y)=\mathrm{e}^{-\theta}$ for $\theta>0$. For $0<u<1$,

$$
S(u)=\{\theta>0\colon\mathrm{e}^{-\theta}>u\}=(0,\,-\log u),
$$
so both steps are explicit: $u^{(t)}\sim\mathrm{U}(0,\mathrm{e}^{-\theta^{(t-1)}})$, then $\theta^{(t)}\sim\mathrm{U}(0,-\log u^{(t)})$. A small $u$ (likely when $\theta^{(t-1)}$ is near $0$) gives a long slice and permits a jump far into the tail; a draw in the tail gives a large $u$ relative to its density and a short slice that pulls the chain back.

![Slice sampler for the Exp(1) target. Left: one update; from the current θ a uniform height u under the density is drawn, and the next θ is uniform on the slice (0, -log u). Right: histogram of 5000 consecutive draws with the Exp(1) density.](./plots/slice_exponential.py)

### 14.2.4. Finding the Slice in Practice

Usually the slice cannot be computed: for a multimodal density it is a union of intervals whose endpoints solve nonlinear equations. Neal's procedures find an interval $I$ that contains (most of) the slice around the current point $\theta_0$ and then sample from $I\cap S(u)$, using only evaluations of the density.

- *Stepping out and shrinkage.* Place an interval of width $w$ at a uniformly random position around $\theta_0$. Extend it in steps of size $w$ on each side until both ends lie outside the slice (or a maximum number of steps is reached). Then draw $\theta_1$ uniformly from the interval; if $\theta_1$ is outside the slice, shrink the interval by moving the endpoint on the side of $\theta_1$ to $\theta_1$, and draw again until a point inside the slice is found.
- *Doubling.* Instead of stepping out, double the interval repeatedly, each time extending it on a randomly chosen side by its current length, until both ends lie outside the slice. This finds wide slices faster, but the resulting interval could not always have been produced from the new point; an additional acceptance test rejects such points, which is needed for reversibility.

In both procedures the shrinkage step guarantees that a point is found after finitely many density evaluations, and the update leaves the uniform distribution on the region invariant. When the slice consists of several intervals, the interval $I$ may cover only some of them in one update, but the chain can still move between modes over several iterations as long as the gaps are crossed with positive probability. For vectors, the scalar update is applied to one coordinate at a time, as in a Gibbs sampler.

## 14.3. Hamiltonian Monte Carlo

### 14.3.1. Motivation

The Gibbs sampler and **random walk Metropolis** explore the posterior by local, undirected steps. In high dimensions or along narrow, strongly correlated ridges such steps must be small to be accepted, and the chain covers a distance proportional only to the square root of the number of iterations. *Hamiltonian Monte Carlo* (HMC) borrows from the deterministic simulation of physical systems to guide the proposals: a particle moving on a surface whose height is $-\log p(\theta\mid y)$ slides down toward high-density regions and up the other side, travelling far in one proposal while keeping its total energy. The method was introduced by Duane, Kennedy, Pendleton and Roweth (1987) in lattice field theory under the name *hybrid Monte Carlo*, since it combines MCMC with deterministic simulation; Neal brought it into statistics.

HMC introduces a *momentum* variable $\phi_j$ for each parameter $\theta_j$ and samples from the joint density

$$
p(\theta,\phi\mid y)=p(\theta\mid y)\,p(\phi),\qquad\phi\sim\mathcal{N}_d(\boldsymbol{0},M),
$$
where the *mass matrix* $M$ is usually diagonal. The momentum is an auxiliary variable in the sense of §14.2: it is independent of $\theta$ and discarded at the end. In the physical picture, the negative log joint density is the total energy, the **Hamiltonian**

$$
H(\theta,\phi)=U(\theta)+K(\phi),\qquad U(\theta)=-\log p(\theta\mid y),\qquad K(\phi)=\tfrac12\phi^{\mathsf T}M^{-1}\phi,\tag{14.1}
$$
a potential energy plus a kinetic energy, and Hamilton's equations $\frac{\mathrm{d}\theta}{\mathrm{d}t}=M^{-1}\phi$, $\frac{\mathrm{d}\phi}{\mathrm{d}t}=\nabla_\theta\log p(\theta\mid y)$ move $(\theta,\phi)$ along a contour of $H$, that is, of $p(\theta,\phi\mid y)$.

### 14.3.2. The Algorithm

**Algorithm 14.3.1 (Hamiltonian Monte Carlo)** Given the current draw $\theta^{(t-1)}$, a step size $\varepsilon$, a number of steps $L$ and a mass matrix $M$:

1. draw a momentum $\phi^{(t-1)}\sim\mathcal{N}_d(\boldsymbol{0},M)$;
2. starting from $(\theta,\phi)=(\theta^{(t-1)},\phi^{(t-1)})$, make $L$ *leapfrog steps*, each consisting of
   $$
   \phi\leftarrow\phi+\tfrac12\varepsilon\,\nabla_\theta\log p(\theta\mid y),\qquad\theta\leftarrow\theta+\varepsilon M^{-1}\phi,\qquad\phi\leftarrow\phi+\tfrac12\varepsilon\,\nabla_\theta\log p(\theta\mid y),
   $$
   and call the result $(\theta^*,\phi^*)$;
3. accept $\theta^{(t)}=\theta^*$ with probability $\min\{1,r\}$, where
   $$
   r=\frac{p(\theta^*\mid y)\,p(\phi^*)}{p(\theta^{(t-1)}\mid y)\,p(\phi^{(t-1)})}=\exp\big(H(\theta^{(t-1)},\phi^{(t-1)})-H(\theta^*,\phi^*)\big);\tag{14.2}
   $$
   otherwise set $\theta^{(t)}=\theta^{(t-1)}$.

As in [3.7.10](/3.7.10), only the unnormalized posterior and its gradient are needed, and the computation is done on the log scale. In the leapfrog step the momentum is first pushed half a step by the gradient, which points uphill in density; the position then moves a full step in the direction of the momentum; and the momentum receives the second half of the push. Consecutive half-steps of the momentum merge, so $L$ leapfrog steps cost $L$ gradient evaluations.

### 14.3.3. Why It Works

The proposal of step 2 is deterministic given $(\theta^{(t-1)},\phi^{(t-1)})$, so the usual Metropolis–Hastings ratio with a proposal density does not apply directly. Two properties of the leapfrog map $\Psi$ make the simple ratio (14.2) correct.

**Proposition 14.3.1** The leapfrog map $\Psi\colon(\theta,\phi)\mapsto(\theta^*,\phi^*)$ (any number of steps) is

1. *volume-preserving*: its Jacobian determinant equals $1$;
2. *reversible*: if $\Psi(\theta,\phi)=(\theta^*,\phi^*)$, then $\Psi(\theta^*,-\phi^*)=(\theta,-\phi)$.

**Proof** Each of the three substeps is a shear: it changes one block of variables by an amount that depends only on the other block, $(\theta,\phi)\mapsto(\theta,\phi+g(\theta))$ or $(\theta,\phi)\mapsto(\theta+h(\phi),\phi)$. Its Jacobian matrix is block triangular with identity blocks on the diagonal, so its determinant is $1$, and compositions of such maps have determinant $1$. For reversibility, starting from $(\theta^*,-\phi^*)$ the first half-step of the momentum undoes the last half-step of the forward pass (with reversed sign), the position step undoes the forward position step, and so on; by induction, $L$ steps from $(\theta^*,-\phi^*)$ end at $(\theta,-\phi)$. $\square$

Consider the proposal "apply $\Psi$, then negate the momentum". By reversibility it is an involution (applying it twice returns the starting point), and by volume preservation it maps sets to sets of equal volume; a Metropolis–Hastings step with such a deterministic involutive proposal satisfies detailed balance with respect to $p(\theta,\phi\mid y)$ when it accepts with probability $\min\{1,p(\theta^*,-\phi^*\mid y)/p(\theta,\phi\mid y)\}$. Since $p(\phi)$ is symmetric, $p(\theta^*,-\phi^*\mid y)=p(\theta^*\mid y)p(\phi^*)$, which is (14.2); the momentum negation does not need to be carried out because the momentum is redrawn in step 1. Step 1 itself is a Gibbs update of $\phi$ from its conditional distribution. Both steps leave $p(\theta,\phi\mid y)$ invariant, and so its $\theta$-marginal, the posterior, is stationary.

The acceptance probability is high because exact Hamiltonian dynamics conserve $H$: along an exact trajectory $r=1$. The leapfrog integrator does not conserve $H$ exactly, but its energy error is of order $\varepsilon^2$ and, owing to the two properties above, does not drift systematically over long trajectories. The accept–reject step corrects for this discretization error, so the method is exact for any $\varepsilon$; only its efficiency depends on $\varepsilon$.

### 14.3.4. Tuning and Practice

The tuning parameters are $\varepsilon$, $L$ and $M$.

- *Mass matrix.* The momentum makes $\theta$ move with velocity $M^{-1}\phi\sim\mathcal{N}(\boldsymbol{0},M^{-1})$, so the moves are well scaled when $M^{-1}$ resembles the posterior covariance, $M\approx\operatorname{Var}(\theta\mid y)^{-1}$; a diagonal $M$ with the inverse posterior variances (estimated during warm-up) is the common choice. This is the analogue of matching the proposal covariance to the posterior in random walk Metropolis ([3.7.10](/3.7.10), §10.3).
- *Step size and number of steps.* A simple default is $\varepsilon L=1$ (for example $\varepsilon=0.1$, $L=10$), so that with $M$ scaled to the posterior a trajectory travels about one posterior standard deviation; $L$ is often randomized slightly to avoid periodic trajectories. A large $\varepsilon$ gives large energy errors and many rejections; a small one wastes gradient evaluations.
- *Acceptance rate.* Theory suggests that HMC is most efficient when its acceptance rate is about $65\%$ (compared with about $23\%$ for random walk Metropolis in high dimensions); $\varepsilon$ is adjusted during warm-up toward this rate.
- *Scaling with dimension.* To keep the acceptance rate fixed as the dimension $d$ grows, $\varepsilon$ must shrink only like $d^{-1/4}$, against $d^{-1/2}$ for the proposal scale of random walk Metropolis, which is the source of the advantage of HMC in high dimensions.

HMC needs continuous parameters and a differentiable log posterior; discrete parameters must be summed out or updated by other moves, and parameters with bounded support are transformed to the real line (with the Jacobian included in the target). Very different curvatures in different regions of the posterior, as in the funnel of a hierarchical model with small group-level variance, make a single step size unsuitable and are often removed by reparametrization. The No-U-Turn Sampler (NUTS) of Hoffman and Gelman (2014) chooses the trajectory length adaptively by stopping when the trajectory starts to turn back; it is the default sampler of Stan, whose output is read as in [3.7.11](/3.7.11) (§11.7).

**Example 14.3.1** For a bivariate normal target with unit variances and correlation $0.95$, compare HMC with $\varepsilon=0.15$, $L=12$, $M=I$, and random walk Metropolis with an isotropic normal proposal of standard deviation $0.35$, both started at $(-2,-2)$. Each HMC trajectory follows the long axis of the ellipse, so successive draws are nearly independent; the random walk proposal must be short to fit across the narrow axis and diffuses slowly along the long one.

![HMC and random walk Metropolis for a bivariate normal target with correlation 0.95. Left: 15 HMC iterations with their leapfrog trajectories (lines) and accepted points. Middle: 150 iterations of random walk Metropolis. Right: autocorrelation of θ1 for 5000 iterations of each chain; HMC is nearly uncorrelated after two lags, random walk Metropolis still has autocorrelation above 0.5 at lag 40.](./plots/hmc_vs_rwm.py)

Each HMC iteration here costs $12$ gradient evaluations, but even per gradient evaluation it is far more efficient than random walk Metropolis, and the gap grows with the dimension.

## 14.4. Approximate Bayesian Computation

### 14.4.1. Setting and Challenge

We observe a dataset $x^*$ and have a parametric model, deterministic or stochastic, given as a *data-generating process*: for each value of $\theta\in\mathbb{R}^d$ the system produces output $X\sim f(\cdot\mid\theta)$, and the likelihood is $f(x^*\mid\theta)$. The goals are *parameter inference* (how plausible each value of $\theta$ is as an explanation of the data) and *model selection* (ranking candidate models by their ability to explain the data).

The Bayesian framework combines the information in the data, through $f(x^*\mid\theta)$, with prior information $p(\theta)$. In many applications, however, the likelihood cannot be evaluated, or only at prohibitive cost, although simulating from the model is easy. Typically the model involves a high-dimensional latent structure $w$ and

$$
f(x\mid\theta)=\int f(x,w\mid\theta)\,\mathrm{d}w
$$
cannot be computed because of the dimension of $w$. In population genetics, for example, the data are DNA sequences sampled from a population, and $w$ is the unknown genealogy (a coalescent tree) of the sample together with the mutation events along it; integrating over all trees is practically impossible, while simulating a tree and sequences for given demographic parameters takes milliseconds. Every method of [3.7.9](/3.7.9)–[3.7.10](/3.7.10) needs the likelihood, at least up to a constant, in its acceptance ratio or weights, so none of them can be run. Methods of *likelihood-free inference* replace evaluation of the likelihood by simulation; the most widely used is *approximate Bayesian computation* (ABC).

### 14.4.2. The Exact Rejection Algorithm

Rubin (1984, *Annals of Statistics*) gave the frequentist intuition behind ABC: "Bayesian statistics and Monte Carlo methods are ideally suited to the task of passing many models over one dataset." Parameters drawn from the posterior are those that are likely to have generated the data. Rubin did not propose the algorithm for likelihood-free inference, but the following scheme, used by Tavaré, Balding, Griffiths and Donnelly (1997) for coalescent models, turns the intuition into an exact sampler when the data are discrete.

**Algorithm 14.4.1 (Exact Rejection ABC)** Given the observation $x^*$, repeat

1. draw $\theta\sim p(\theta)$ from the prior;
2. draw auxiliary data $z\sim f(z\mid\theta)$ from the simulator;

until $z=x^*$, and return $\theta$.

The accepted values are an i.i.d. sample from the posterior, since the density of an accepted $\theta$ is

$$
p(\theta\mid\text{accept})\propto\int p(\theta)f(z\mid\theta)\boldsymbol{1}\{z=x^*\}\,\mathrm{d}z=p(\theta)f(x^*\mid\theta)\propto p(\theta\mid x^*).
$$
This is **rejection sampling** ([3.7.9](/3.7.9)) with the prior as proposal, in which the accept–reject decision is made by simulation instead of by evaluating the likelihood. The acceptance probability is the marginal probability $p(x^*)=\int p(\theta)f(x^*\mid\theta)\,\mathrm{d}\theta$ of the observed data, which is tiny unless the data space is very small, and zero for continuous data. Two approximations make the idea practical.

### 14.4.3. Approximation by a Tolerance

When $x^*$ is continuous, the equality $z=x^*$ is replaced by a *tolerance* condition $d(z,x^*)\le\varepsilon$, where $d$ is a distance and $\varepsilon>0$ a threshold (Pritchard, Seielstad, Perez-Lezaun and Feldman, 1999).

**Algorithm 14.4.2 (Rejection ABC)** Input: the observation $x^*$, the number of particles $N$ and the threshold $\varepsilon$. For $i=1,\dots,N$: repeat drawing $\theta\sim p(\theta)$ and $z\sim f(\cdot\mid\theta)$ until $d(z,x^*)\le\varepsilon$; set $\theta^{(i)}=\theta$.

The output is no longer distributed according to the posterior, but according to $p(\theta\mid d(x^*,Z)\le\varepsilon)$. More precisely, with $A_{\varepsilon,x^*}=\{z\colon d(z,x^*)\le\varepsilon\}$, the algorithm samples from the joint distribution

$$
p_\varepsilon(\theta,z\mid x^*)=\frac{p(\theta)f(z\mid\theta)\boldsymbol{1}_{A_{\varepsilon,x^*}}(z)}{\int p(\theta)f(z\mid\theta)\boldsymbol{1}_{A_{\varepsilon,x^*}}(z)\,\mathrm{d}\theta\,\mathrm{d}z}\tag{14.3}
$$
and keeps its $\theta$-marginal, the *ABC posterior*

$$
p_\varepsilon(\theta\mid x^*)=\int p_\varepsilon(\theta,z\mid x^*)\,\mathrm{d}z\propto p(\theta)\,\mathbb{P}\big(d(Z,x^*)\le\varepsilon\mid\theta\big).
$$
The ABC likelihood $\mathbb{P}(d(Z,x^*)\le\varepsilon\mid\theta)$ is the likelihood of the event "the simulated data are close to the observed data". The basic idea of ABC is that a small enough threshold gives a good enough approximation, $p_\varepsilon(\theta\mid x^*)\approx p(\theta\mid x^*)$: as $\varepsilon\to0$ the ABC posterior converges to the posterior (for a continuous likelihood), whereas as $\varepsilon\to\infty$ every proposal is accepted and the output is the prior. A smaller $\varepsilon$ means a better approximation but a lower acceptance rate.

### 14.4.4. Approximation by Summary Statistics

If the data are high-dimensional, simulated datasets are almost never close to the observed one in every coordinate, so the acceptance rate is negligible for any useful $\varepsilon$: the **curse of dimensionality**. The remedy is to compare low-dimensional summary statistics $\eta\colon\mathcal{X}\to\mathbb{R}^k$, accepting when $d\big(\eta(z),\eta(x^*)\big)\le\varepsilon$. The algorithm is otherwise unchanged.

ABC with summaries therefore contains two levels of approximation:

1. the threshold: $p\big(\theta\mid\eta(x^*)\big)\approx p_\varepsilon\big(\theta\mid\eta(x^*)\big)$;
2. the summary statistic: $p(\theta\mid x^*)\approx p\big(\theta\mid\eta(x^*)\big)$, with equality for all priors if $\eta$ is a **sufficient statistic**, since then the likelihood depends on the data only through $\eta$. Only in that case is the algorithm with summaries equivalent, as $\varepsilon\to0$, to the algorithm with the full data.

In general there is a trade-off. If $k$ is small, the threshold error is small for a given computing budget but $p(\theta\mid x^*)$ may differ from $p\big(\theta\mid\eta(x^*)\big)$, because information is lost. If $k$ is large, $\eta$ retains more information but the curse of dimensionality returns and $p\big(\theta\mid\eta(x^*)\big)$ differs from $p_\varepsilon\big(\theta\mid\eta(x^*)\big)$. The ideal is a small $k$ with $\eta$ nearly as informative as a sufficient statistic, which is rarely available outside exponential families. Two widely used refinements are *regression adjustment* (Beaumont, Zhang and Balding, 2002), which regresses the accepted $\theta$ on $\eta(z)-\eta(x^*)$ and shifts each draw to $\eta(z)=\eta(x^*)$, and *semi-automatic summaries* (Fearnhead and Prangle, 2012), which use an estimate of $\mathbb{E}(\theta\mid x)$, fitted by regression on pilot simulations, as the summary statistic. For model selection, a model index is treated as one more parameter; summaries that are sufficient within each model need not be sufficient for the model index, so ABC Bayes factors require particular care.

### 14.4.5. ABC-MCMC

Rejection ABC proposes from the prior, which wastes most simulations when the posterior is much narrower than the prior. More efficient schemes move the proposals toward regions that have produced accepted simulations: Markov chain Monte Carlo ABC (Marjoram, Molitor, Plagnol and Tavaré, 2003) and sequential schemes (§14.4.6).

**Algorithm 14.4.3 (ABC-MCMC)** Obtain a starting point $(\theta^{(0)},z^{(0)})$ from the target (14.3), for example by rejection ABC. For $t=1,\dots,N$:

1. draw $\theta$ from a Markov kernel $q(\cdot\mid\theta^{(t-1)})$;
2. draw $z\sim f(\cdot\mid\theta)$ from the simulator;
3. draw $u\sim\mathrm{U}(0,1)$; if
   $$
   u\le\frac{p(\theta)\,q(\theta^{(t-1)}\mid\theta)}{p(\theta^{(t-1)})\,q(\theta\mid\theta^{(t-1)})}\quad\text{and}\quad d\big(\eta(z),\eta(x^*)\big)\le\varepsilon,
   $$
   set $(\theta^{(t)},z^{(t)})=(\theta,z)$; otherwise $(\theta^{(t)},z^{(t)})=(\theta^{(t-1)},z^{(t-1)})$.

**Proposition 14.4.1** The ABC-MCMC chain is a Metropolis–Hastings chain with stationary distribution $p_\varepsilon(\theta,z\mid x^*)$ of (14.3), and its acceptance probability does not involve the likelihood.

**Proof** The target is $p_\varepsilon(\theta,z\mid x^*)\propto p(\theta)f(z\mid\theta)\boldsymbol{1}_{A}(z)$, with $A=A_{\varepsilon,x^*}$ defined through the summaries, and the proposal from $(\theta^{(t-1)},z^{(t-1)})$ to $(\theta,z)$ has density $q(\theta\mid\theta^{(t-1)})f(z\mid\theta)$. The Metropolis–Hastings ratio ([3.7.10](/3.7.10), Eq. (10.1)) is

$$
\frac{p(\theta)f(z\mid\theta)\boldsymbol{1}_A(z)}{p(\theta^{(t-1)})f(z^{(t-1)}\mid\theta^{(t-1)})\boldsymbol{1}_A(z^{(t-1)})}\times\frac{q(\theta^{(t-1)}\mid\theta)f(z^{(t-1)}\mid\theta^{(t-1)})}{q(\theta\mid\theta^{(t-1)})f(z\mid\theta)}=\frac{p(\theta)\,q(\theta^{(t-1)}\mid\theta)}{p(\theta^{(t-1)})\,q(\theta\mid\theta^{(t-1)})}\boldsymbol{1}_A(z),
$$
because the simulator densities cancel and $\boldsymbol{1}_A(z^{(t-1)})=1$ for a chain started in $A$. Accepting with probability $\min\{1,\cdot\}$ of this ratio is exactly step 3. $\square$

The trick is that the intractable $f(z\mid\theta)$ appears both in the target and in the proposal and cancels. The price is that the chain is sticky: in regions where $\mathbb{P}(d\le\varepsilon\mid\theta)$ is small, almost all proposals are rejected and the chain stays put for long stretches.

**Example 14.4.1** Ten observations $x^*=(y_1,\dots,y_{10})$ are simulated from $\mathcal{N}(5,3^2)$; the target is inference on $(\mu,\sigma)$ (true values $5$ and $3$) with a flat prior on $\mu$ and on $\sigma>0$. ABC-MCMC uses the summary statistics $\eta(z)=\big(\bar z,\operatorname{sd}(z)\big)$, which are sufficient, the tolerances $0.1$ for the mean and $0.2$ for the standard deviation (that is, $\lvert\bar z-\bar y\rvert\le0.1$ and $\lvert\operatorname{sd}(z)-\operatorname{sd}(y)\rvert\le0.2$), and the random-walk kernel $q(\cdot\mid\theta^{(t-1)})=\mathcal{N}_2\big(\theta^{(t-1)},0.7^2I_2\big)$ for $\theta=(\mu,\sigma)$. In the simulated sample $\bar y=5.25$ and $\operatorname{sd}(y)=2.34$. Fewer than $1\%$ of the proposals are accepted; after $300\,000$ iterations the marginal ABC posteriors agree with the exact posterior (computed on a grid) in location, with posterior means $5.22$ and $2.66$ against the exact $5.25$ and $2.75$, but the histograms are ragged because the chain sticks.

![ABC-MCMC for ten observations from N(5, 3²) with summary statistics (mean, sd), tolerances 0.1 and 0.2 and a normal random-walk kernel with standard deviation 0.7. Left: traces of μ and σ (every 60th iteration) with the acceptance rate. Right: histograms of the ABC-MCMC draws and the exact marginal posteriors under the flat prior.](./plots/abc_normal.py)

### 14.4.6. Sequential ABC and Summary

Sequential Monte Carlo ABC (ABC-SMC; Sisson, Fan and Tanaka 2007, Beaumont et al. 2009, Toni et al. 2009, Del Moral, Doucet and Jasra 2012) propagates a population of $N$ weighted particles through a decreasing sequence of tolerances $\varepsilon_1>\varepsilon_2>\dots>\varepsilon_T$. At stage $s$, a particle is drawn from the previous population according to its weight, perturbed by a kernel $K_s$, and kept if its simulated data satisfy $d\le\varepsilon_s$; the new particles receive the **importance sampling** weights

$$
w_s^{(i)}\propto\frac{p(\theta_s^{(i)})}{\sum_jw_{s-1}^{(j)}K_s\big(\theta_s^{(i)}\mid\theta_{s-1}^{(j)}\big)},
$$
which correct for the fact that they were proposed from the previous population instead of the prior. Early stages with large tolerances locate the posterior cheaply, and later stages refine it; unlike ABC-MCMC, the particles do not get stuck.

In summary:

- *When to use ABC*: when the likelihood cannot be computed but it is possible to simulate from the model.
- *How*: the simple approach needs a simulator, a threshold, a distance and summary statistics (Algorithms 14.4.1 and 14.4.2); the result approximates $p\big(\theta\mid\eta(x^*)\big)$, which equals the posterior only for sufficient summaries and $\varepsilon\to0$.
- *Efficient approaches*: ABC-MCMC (Algorithm 14.4.3) and sequential ABC.

The basic references are Rubin (1984), Tavaré et al. (1997), Pritchard et al. (1999), Beaumont et al. (2002), Wilkinson and Tavaré (2009) and Fearnhead and Prangle (2012); reviews include Marin, Pudlo, Robert and Ryder (2012, *Statistics and Computing*), Lintusaari et al. (2017, *Systematic Biology*) and Beaumont (2019, *Annual Review of Statistics and Its Application*).

## 14.5. Bayesian Nonparametric Models

### 14.5.1. Parametric and Nonparametric Models

A *parametric model*, such as a **Gaussian mixture model** with $K$ components or a polynomial regression, assumes that all data can be represented with a fixed, finite number of parameters. A *nonparametric model*, such as a **kernel density estimation** of a density, has a number of parameters that grows with the sample size and may itself be random. *Bayesian nonparametric* models allow an infinite number of parameters a priori; a finite dataset uses only finitely many of them, and the others are integrated out. The model complexity thus adapts to the data, without a separate model selection step of the kind discussed in [3.7.8](/3.7.8). We develop the idea for clustering.

### 14.5.2. Bayesian Finite Mixture Models

Recall the conjugate pairs behind the construction: the beta prior for the binomial model, $\mathrm{Beta}(\alpha,\beta)\to\mathrm{Beta}(\alpha+y,\beta+n-y)$ ([3.7.1](/3.7.1)), and its generalization, the **Dirichlet distribution** prior for the multinomial model, $\mathrm{Dir}(\boldsymbol{\alpha})\to\mathrm{Dir}(\boldsymbol{\alpha}+\boldsymbol{y})$ ([3.7.3](/3.7.3), Definition 3.2.1).

Suppose $n$ observations $\boldsymbol{x}_1,\dots,\boldsymbol{x}_n\in\mathbb{R}^p$ come from $K$ clusters, generated as in **quadratic discriminant analysis**: a label $Y\sim\mathrm{Mult}(1,\boldsymbol{\pi})$ chooses cluster $l$ with probability $\pi_l$, and $\boldsymbol{X}\mid Y=l\sim\mathcal{N}_p(\boldsymbol{\mu}_l,\Sigma_l)$. In clustering, the labels are lost: only $\boldsymbol{X}_{n\times p}$ is observed, and we want to estimate $\boldsymbol{\pi}$ and $(\boldsymbol{\mu}_k,\Sigma_k)$, $1\le k\le K$, and the labels. The likelihood is that of a **finite mixture model** ([3.5.6](/3.5.6)),

$$
p(\boldsymbol{x}_1,\dots,\boldsymbol{x}_n\mid\boldsymbol{\pi},\boldsymbol{\mu},\Sigma)=\prod_{i=1}^n\sum_{k=1}^K\pi_k\,\mathcal{N}(\boldsymbol{x}_i\mid\boldsymbol{\mu}_k,\Sigma_k).\tag{14.4}
$$
Where [3.5.6](/3.5.6) maximizes (14.4) by the **EM algorithm**, the Bayesian approach puts priors on the parameters, preferably conjugate ones: $\boldsymbol{\mu}_k\mid\Sigma_k$ normal, $\Sigma_k$ inverse-Wishart (scaled inverse-$\chi^2$ for $p=1$) as in [3.7.3](/3.7.3), and $\boldsymbol{\pi}\sim\mathrm{Dir}(\alpha_1,\dots,\alpha_K)$, conjugate to the multinomial labels. With the labels $Z_i$ as auxiliary variables (§14.2.1), a Gibbs sampler alternates between $Z_i\mid\cdots$, proportional to $\pi_k\mathcal{N}(\boldsymbol{x}_i\mid\boldsymbol{\mu}_k,\Sigma_k)$, and conjugate updates of $\boldsymbol{\pi}$ and the cluster parameters; with a symmetric prior the posterior is invariant under permutations of the labels, the **label switching** problem of [3.7.5](/3.7.5).

Besides merging (aggregation, [3.7.3](/3.7.3), Proposition 3.2.1), the Dirichlet distribution has two further properties used below.

**Proposition 14.5.1 (Splitting and Renormalization)** Let $(\pi_1,\dots,\pi_K)\sim\mathrm{Dir}(\alpha_1,\dots,\alpha_K)$.

1. *Splitting.* If $(\tau_1,\dots,\tau_m)\sim\mathrm{Dir}(\alpha_1\beta_1,\dots,\alpha_1\beta_m)$ independently of $\boldsymbol{\pi}$, with $\beta_i>0$ and $\sum_{i=1}^m\beta_i=1$, then
   $$
   (\pi_1\tau_1,\dots,\pi_1\tau_m,\pi_2,\dots,\pi_K)\sim\mathrm{Dir}(\alpha_1\beta_1,\dots,\alpha_1\beta_m,\alpha_2,\dots,\alpha_K).
   $$
2. *Renormalization.* $\dfrac{(\pi_2,\dots,\pi_K)}{\sum_{k\ge2}\pi_k}\sim\mathrm{Dir}(\alpha_2,\dots,\alpha_K)$.

**Proof** Use the gamma representation of [3.7.3](/3.7.3) (Proposition 3.2.1). For splitting, take independent $G_{1i}\sim\Gamma(\alpha_1\beta_i,1)$, $i=1,\dots,m$, and $G_k\sim\Gamma(\alpha_k,1)$, $k\ge2$. Then $G_1=\sum_iG_{1i}\sim\Gamma(\alpha_1,1)$, and the normalized vector of all $m+K-1$ variables is $\mathrm{Dir}(\alpha_1\beta_1,\dots,\alpha_1\beta_m,\alpha_2,\dots,\alpha_K)$. Its first $m$ coordinates are $\pi_1\tau_i$ with $\pi_1=G_1/G$ and $\tau_i=G_{1i}/G_1$, where $(\tau_i)\sim\mathrm{Dir}(\alpha_1\beta_1,\dots,\alpha_1\beta_m)$ is independent of $G_1$ and of the $G_k$, hence of $\boldsymbol{\pi}$, by the same proposition. For renormalization, $(\pi_2,\dots,\pi_K)/\sum_{k\ge2}\pi_k=(G_2,\dots,G_K)/\sum_{k\ge2}G_k$. $\square$

### 14.5.3. The Dirichlet Process

How should $K$ be chosen? Instead of fixing it, we let the number of clusters be infinite a priori; a finite dataset then always uses a finite but random number of clusters. For simplicity take $p=1$ and the cluster variances known, so that a cluster is described by its mean. The likelihood becomes $\prod_{i=1}^n\sum_{k=1}^\infty\pi_k\mathcal{N}(x_i\mid\theta_k,\sigma^2)$, and we need something like a Dirichlet prior with infinitely many components.

Splitting suggests a construction. Start with two groups, $\boldsymbol{\pi}^{(2)}=(\pi_1^{(2)},\pi_2^{(2)})\sim\mathrm{Dir}(\frac\alpha2,\frac\alpha2)$. Split each group by independent $\tau_1,\tau_2\sim\mathrm{Beta}(\frac\alpha4,\frac\alpha4)$, that is, by the splitting rule with $\beta_1=\beta_2=\frac12$; then

$$
\boldsymbol{\pi}^{(4)}=\big(\tau_1\pi_1^{(2)},(1-\tau_1)\pi_1^{(2)},\tau_2\pi_2^{(2)},(1-\tau_2)\pi_2^{(2)}\big)\sim\mathrm{Dir}\big(\tfrac\alpha4,\tfrac\alpha4,\tfrac\alpha4,\tfrac\alpha4\big).
$$
Repeating gives $\boldsymbol{\pi}^{(K)}\sim\mathrm{Dir}(\frac\alpha K,\dots,\frac\alpha K)$ for $K=2^m$, a consistent sequence of ever finer partitions of the unit mass. Attach to the $K$ pieces locations $\theta_k\overset{\text{iid}}{\sim}H$, where $H$ is a distribution on a space $\Omega$ (for example a normal distribution on $\Omega=\mathbb{R}$), and form the discrete random distribution $G_K=\sum_{k=1}^K\pi_k^{(K)}\delta_{\theta_k}$, where $\delta_\theta$ is the point mass at $\theta$. As $K\to\infty$ every individual weight tends to $0$ in distribution, so the weight vector itself has no useful limit, but the random distribution $G_K$ converges in distribution to a random distribution $G=\sum_{k=1}^\infty\pi_k\delta_{\theta_k}$ with infinitely many atoms. Its law is the Dirichlet process, which is defined directly through its finite-dimensional marginals.

**Definition 14.5.1 (Dirichlet Process)** Let $H$ be a probability distribution on $\Omega$ and $\alpha>0$. A random probability distribution $G$ on $\Omega$ is a **Dirichlet process** with *concentration parameter* $\alpha$ and *base distribution* $H$, written $G\sim\mathrm{DP}(\alpha,H)$, if for every finite measurable partition $A_1,\dots,A_K$ of $\Omega$

$$
\big(G(A_1),\dots,G(A_K)\big)\sim\mathrm{Dir}\big(\alpha H(A_1),\dots,\alpha H(A_K)\big).\tag{14.5}
$$

Ferguson (1973) showed that such a process exists; the aggregation property of the Dirichlet distribution makes the marginals (14.5) consistent for nested partitions. From (14.5), $\mathbb{E}\,G(A)=H(A)$ and $\operatorname{Var}G(A)=\frac{H(A)(1-H(A))}{\alpha+1}$: $H$ is the mean of the process and $\alpha$ controls how tightly $G$ concentrates around $H$.

**Theorem 14.5.1 (Stick-Breaking Representation)** Let $\beta_k\overset{\text{iid}}{\sim}\mathrm{Beta}(1,\alpha)$ and $\theta_k\overset{\text{iid}}{\sim}H$, independently, $k=1,2,\dots$, and

$$
\pi_k=\beta_k\prod_{j=1}^{k-1}(1-\beta_j),\qquad G=\sum_{k=1}^\infty\pi_k\delta_{\theta_k}.
$$
Then $\sum_k\pi_k=1$ almost surely and $G\sim\mathrm{DP}(\alpha,H)$ (Sethuraman, 1994).

The weights describe breaking a stick of unit length: break off a fraction $\beta_1$, then a fraction $\beta_2$ of the remainder, and so on. For example, $\beta_1=0.4$, $\beta_2=0.5$, $\beta_3=0.8$ give $\pi_1=0.4$, $\pi_2=0.5\times0.6=0.3$, $\pi_3=0.8\times0.3=0.24$. The remaining length after $k$ breaks is $\prod_{j\le k}(1-\beta_j)$, with expectation $\big(\frac{\alpha}{1+\alpha}\big)^k\to0$, so the weights sum to one. The distribution of the weight sequence $(\pi_k)$ is called the GEM distribution (after Griffiths, Engen and McCloskey), $\boldsymbol{\pi}\sim\mathrm{GEM}(\alpha)$; the weights sorted in decreasing order follow the Poisson–Dirichlet distribution, which is the precise sense in which $\mathrm{Dir}(\frac\alpha K,\dots,\frac\alpha K)$ has a limit.

Three consequences follow. Draws from a Dirichlet process are discrete distributions, even when $H$ is continuous. The base distribution $H$ determines the locations of the atoms. The concentration $\alpha$ determines the distribution of the masses: since $\mathbb{E}\beta_k=\frac1{1+\alpha}$, a small $\alpha$ gives sparse distributions dominated by a few atoms, and a large $\alpha$ spreads the mass over many small atoms, so that $G$ resembles $H$.

![Draws G ~ DP(α, N(0, 1)) by stick-breaking for α = 1, 10, 100: each vertical line is an atom θk with height πk (atoms with weight below 0.0001 omitted); the dashed curve is the base density. Small α gives a few large atoms, large α many small atoms spread like the base distribution.](./plots/dp_draws.py)

### 14.5.4. Conjugacy and the Predictive Distribution

The Dirichlet process is conjugate to i.i.d. sampling. Let $\theta_1\mid G\sim G$ and let $A_1,\dots,A_K$ be a partition. Given that $\theta_1\in A_j$, the multinomial–Dirichlet update of [3.7.3](/3.7.3) gives

$$
\big(G(A_1),\dots,G(A_K)\big)\mid\theta_1\in A_j\sim\mathrm{Dir}\big(\alpha H(A_1),\dots,\alpha H(A_j)+1,\dots,\alpha H(A_K)\big).
$$
Since this holds for every partition, the posterior is again a Dirichlet process.

**Proposition 14.5.2 (Posterior Dirichlet Process)** If $G\sim\mathrm{DP}(\alpha,H)$ and $\theta_1,\dots,\theta_n\mid G\overset{\text{iid}}{\sim}G$, then

$$
G\mid\theta_1,\dots,\theta_n\sim\mathrm{DP}\Big(\alpha+n,\ \frac{\alpha H+\sum_{i=1}^n\delta_{\theta_i}}{\alpha+n}\Big).
$$

The posterior mean of $G$ is $\frac{\alpha}{\alpha+n}H+\frac{n}{\alpha+n}\hat F_n$, a weighted average of the prior guess $H$ and the **empirical distribution function** $\hat F_n$, with $\alpha$ playing the role of a prior sample size, exactly as for the beta–binomial model.

A Dirichlet process clusters observations, since draws from the discrete $G$ coincide with positive probability: it is possible that $\theta_1=\theta_2$. Let $Z_i$ denote the cluster of observation $i$. What is the probability that a new observation joins an existing cluster? The first observation starts a cluster and draws its parameter $\theta_1\sim H$. Split $\Omega$ into the singleton $\{\theta_1\}$ and its complement. If $H$ is continuous, $H(\{\theta_1\})=0$, so the prior of the masses $(\pi_1,\pi_*)=(G(\{\theta_1\}),1-\pi_1)$ is $\mathrm{Dir}(0,\alpha)$ (degenerate at $\pi_1=0$, as it should be before $\theta_1$ is observed) and, after observing $Z_1=1$, the posterior is $\mathrm{Dir}(1,\alpha)$. Integrating out $\pi_1$,

$$
\mathbb{P}(Z_2=k\mid Z_1=1)=\int\pi_k\,\mathrm{Dir}(\pi_1,\pi_*\mid1,\alpha)\,\mathrm{d}\pi_1=\mathbb{E}_{\mathrm{Dir}(1,\alpha)}\pi_k=\begin{cases}\frac{1}{1+\alpha},&k=1,\\[2pt]\frac{\alpha}{1+\alpha},&\text{new }k.\end{cases}
$$
In general, by the same argument with the partition into the observed atoms and the rest, we obtain the following.

**Proposition 14.5.3 (Predictive Distribution)** Let $m_k$ be the number of $Z_i=k$ among $Z_1,\dots,Z_n$ and $K$ the number of clusters observed so far. Then

$$
\mathbb{P}(Z_{n+1}=k\mid Z_1,\dots,Z_n)=\mathbb{E}_{\mathrm{Dir}(m_1,\dots,m_K,\alpha)}\pi_k=\begin{cases}\dfrac{m_k}{n+\alpha},&k\le K,\\[6pt]\dfrac{\alpha}{n+\alpha},&k=K+1\ \text{(new cluster)},\end{cases}\tag{14.6}
$$
and a new cluster receives a parameter $\theta_{K+1}\sim H$. Equivalently, $\theta_{n+1}\mid\theta_1,\dots,\theta_n\sim\frac{\alpha H+\sum_{i\le n}\delta_{\theta_i}}{\alpha+n}$ (the Blackwell–MacQueen urn).

The sequential scheme (14.6) is known as the *Chinese restaurant process*: customer $n+1$ sits at an occupied table with probability proportional to the number of customers already there, or at a new table with probability proportional to $\alpha$. Two properties are visible. Observations tend to join clusters that are already large (the *rich-get-richer* property). And there is always positive probability of a new cluster, so the number of clusters is not bounded in advance, which is what makes the model nonparametric. The expected number of clusters after $n$ observations is $\mathbb{E}K_n=\sum_{i=1}^n\frac{\alpha}{\alpha+i-1}\approx\alpha\log\big(1+\frac n\alpha\big)$, growing logarithmically. Although (14.6) is written sequentially, the resulting distribution of the partition does not depend on the order of the observations: the $Z_i$ are exchangeable, as **de Finetti's theorem** requires of a sample from the random distribution $G$.

![Number of occupied tables K_n in five simulated Chinese restaurant processes for each of α = 1, 5, 20 (thin lines, logarithmic n axis) with the expectation (dashed).](./plots/crp_tables.py)

### 14.5.5. The Dirichlet Process Mixture Model

**Definition 14.5.2 (Dirichlet Process Mixture)** The **Dirichlet process mixture** model for univariate data with known variance is

$$
X_i\mid\theta_i\sim\mathcal{N}(\theta_i,\sigma^2),\qquad\theta_1,\theta_2,\dots\mid G\overset{\text{iid}}{\sim}G,\qquad G\sim\mathrm{DP}(\alpha,H).
$$
Equivalently, by Theorem 14.5.1, with cluster labels $Z_i$ (an integer indicating which cluster $X_i$ belongs to, whose parameter is $\theta_{Z_i}$),

$$
X_i\mid Z_i,(\theta_j)_{j\ge1}\sim\mathcal{N}(\theta_{Z_i},\sigma^2),\qquad Z_i\mid\boldsymbol{\pi}\overset{\text{iid}}{\sim}\boldsymbol{\pi},\qquad\boldsymbol{\pi}\sim\mathrm{GEM}(\alpha),\qquad\theta_j\overset{\text{iid}}{\sim}H.
$$

It is the nonparametric generalization of the finite mixture with $\boldsymbol{\pi}=(\pi_1,\dots,\pi_K)\sim\mathrm{Dir}(\frac\alpha K,\dots,\frac\alpha K)$ in place of $\mathrm{GEM}(\alpha)$, and is its limit as $K\to\infty$. Unlike the finite mixture with a fixed $K$, the model needs no choice of the number of clusters: the posterior of the number of occupied clusters is part of the output.

### 14.5.6. Inference in the DP Mixture

The quantity of interest is the posterior of the partition, $p(Z_{1:n}\mid X_{1:n})$, together with the cluster parameters. Conjugacy suggests Gibbs sampling, but $G$ has infinitely many atoms; three strategies deal with this.

*Collapsed Gibbs sampler: integrate out $G$.* The observations are **exchangeable** under the model, so when updating any $Z_i$ we can reorder the data so that $i$ is the last observation and apply (14.6) to the other $n-1$ labels as a prior. Let $m_{k}^{-i}$ be the size of cluster $k$ without observation $i$, and $K$ the number of clusters among $\boldsymbol{z}_{-i}$. Then the full conditional of $Z_i$ is

$$
\mathbb{P}(Z_i=k\mid x_i,\boldsymbol{z}_{-i},\theta_{1:K})\propto\begin{cases}m_k^{-i}\,\mathcal{N}(x_i\mid\theta_k,\sigma^2),&k\le K,\\[2pt]\alpha\displaystyle\int_{\mathbb{R}}\mathcal{N}(x_i\mid\theta,\sigma^2)\,H(\mathrm{d}\theta),&k=K+1,\end{cases}\tag{14.7}
$$
followed by draws of the $\theta_k$ from their conditional posteriors given the members of each cluster (and $\theta_{K+1}$ from its posterior given $x_i$ alone when a new cluster is opened). With a conjugate base distribution, for example $H=\mathcal{N}(\mu_0,\tau_0^2)$, the integral is $\mathcal{N}(x_i\mid\mu_0,\sigma^2+\tau_0^2)$, and the cluster parameters can also be integrated out: in (14.7), $\mathcal{N}(x_i\mid\theta_k,\sigma^2)$ is replaced by the posterior predictive density of $x_i$ given the other members of cluster $k$ ([3.7.2](/3.7.2), §2.3.3), and only the labels are sampled. This is a **collapsed Gibbs sampler** ([3.7.10](/3.7.10)). Its limitations: it updates one data point at a time; if two true clusters have been merged into one, a single point is unlikely to break away, since it would have to form a new cluster on its own; and reaching the correct configuration may require passing through low-probability states, so mixing can be slow. Split–merge moves address this.

*Blocked Gibbs sampler: instantiate $G$.* The problem that $G$ is infinite-dimensional is solved by approximating it with a truncated stick-breaking process (Ishwaran and James, 2001),

$$
G_K=\sum_{k=1}^K\pi_k\delta_{\theta_k},\qquad\pi_k=\beta_k\prod_{j=1}^{k-1}(1-\beta_j),\qquad\beta_k\sim\mathrm{Beta}(1,\alpha),\ k=1,\dots,K-1,\qquad\beta_K=1,
$$
where $\beta_K=1$ makes the weights sum to one. Then all labels are updated jointly given the weights, $\mathbb{P}(Z_i=k\mid\cdots)\propto\pi_k\mathcal{N}(x_i\mid\theta_k,\sigma^2)$ independently over $i$; the stick fractions have conjugate conditionals $\beta_k\mid\boldsymbol{z}\sim\mathrm{Beta}\big(1+m_k,\ \alpha+\sum_{j>k}m_j\big)$; and the $\theta_k$ are updated from their conjugate conditionals (from $H$ for empty clusters). This is a **blocked Gibbs sampler** that moves many labels at once, at the cost of a truncation error, which is small when $K$ is large compared with $\alpha\log n$.

*Slice sampler: random truncation.* The fixed truncation introduces an error. Walker (2007) introduces instead a random truncation through auxiliary variables (§14.2) and recovers the full model by marginalizing over it. For each observation, add $U_i$ with joint density $p(z_i,u_i\mid\boldsymbol{\pi})=\boldsymbol{1}\{0<u_i<\pi_{z_i}\}$, whose marginal in $z_i$ is $\pi_{z_i}$. Given $u_i$,

$$
\mathbb{P}(Z_i=k\mid u_i,\cdots)\propto\boldsymbol{1}\{\pi_k>u_i\}\,\mathcal{N}(x_i\mid\theta_k,\sigma^2),
$$
and since $\sum_k\pi_k=1$, only finitely many $k$ satisfy $\pi_k>u_i$: the sampler needs to represent only the atoms with $\pi_k>\min_iu_i$, a finite but random number, yet it targets the exact model. The $U_i$ are updated as $U_i\mid z_i,\boldsymbol{\pi}\sim\mathrm{U}(0,\pi_{z_i})$.

**Example 14.5.1** Two hundred observations are drawn from the mixture $0.3\,\mathcal{N}(-4,1)+0.45\,\mathcal{N}(0,1)+0.25\,\mathcal{N}(3.5,1)$. We fit the DP mixture with $\sigma=1$, $H=\mathcal{N}(0,5^2)$ and $\alpha=1$ by the fully collapsed Gibbs sampler, starting with all points in one cluster, for $300$ sweeps. The posterior predictive density, the average over sweeps of $\sum_k\frac{m_k}{n+\alpha}p(\tilde x\mid\text{cluster }k)+\frac{\alpha}{n+\alpha}\mathcal{N}(\tilde x\mid0,1+5^2)$, recovers the three modes. The posterior of the number of occupied clusters, however, puts most of its mass on $4$ to $7$: besides the three large clusters the sampler keeps a few small clusters of one or two points. This is typical: the Dirichlet process mixture estimates the density well, but its number of clusters is not a consistent estimator of the number of mixture components, because the prior keeps creating small clusters (Miller and Harrison, 2013). For estimating the number of components, a mixture of finite mixtures with a prior on $K$ is the appropriate model.

![Dirichlet process mixture with σ = 1, H = N(0, 5²), α = 1, fitted by collapsed Gibbs sampling to 200 points from a three-component normal mixture. Left: histogram of the data, posterior predictive density and true density. Right: posterior distribution of the number of occupied clusters over sweeps 51-300.](./plots/dpm_gibbs.py)

## 14.6. Further Extensions

Bayesian statistics continues to grow in three directions, each a continuation of this course.

- *More realistic and diverse problems.* Bayesian models are built for new structures in data: clustering (§14.5), graphs and networks, for example block-structured graphs in Gaussian graphical models, or contrastive dimension reduction such as probabilistic contrastive principal component analysis, which seeks low-dimensional structure enriched in a target dataset relative to a background dataset.
- *More complex models*, in particular nonparametric ones. The Bayesian counterparts of standard nonparametric tools are:

  | Statistical problem | Frequentist approach | Bayesian approach |
  |---|---|---|
  | estimating a distribution function | empirical distribution function | Dirichlet process |
  | estimating a density | kernel density estimator | Dirichlet process mixture |
  | estimating a regression function | kernel smoother | Gaussian process |

- *More efficient simulation*, for example sequential Monte Carlo methods such as ABC-SMC (§14.4.6), gradient-based samplers (§14.3), and variational approximations ([3.5.6](/3.5.6)).

A related area is *Bayesian optimization*: optimizing an expensive black-box function (a physical experiment, the training of a large model) by placing a Gaussian process prior on the function and choosing each new evaluation point to maximize an acquisition criterion computed from the posterior; Garnett's monograph *Bayesian Optimization* (Cambridge University Press, 2023) is a thorough introduction.

## Summary

- *Course map* (§14.1.1): modeling (sampling distribution and prior, [3.7.1](/3.7.1)–[3.7.4](/3.7.4), [3.7.6](/3.7.6), [3.7.12](/3.7.12), [3.7.13](/3.7.13)), inference (analytic; simulation by direct, proposal-based and Markov chain methods, [3.7.5](/3.7.5), [3.7.9](/3.7.9)–[3.7.11](/3.7.11); asymptotics, [3.7.5](/3.7.5)), and model checking and comparison ([3.7.7](/3.7.7), [3.7.8](/3.7.8)). Learn a new algorithm by motivation, steps, intuition, theory, examples, discussion (§14.1.2).
- The extensions in the same format:

| Method | Motivation | Key step | Why it works | Practical issues |
|---|---|---|---|---|
| slice sampler (Algorithm 14.2.1) | no proposal to tune; local traps | $u\sim\mathrm{U}(0,p(\theta\mid y))$, $\theta$ uniform on the slice $\{p>u\}$ | Gibbs sampler for the uniform distribution under the density | finding the slice: stepping out, shrinkage, doubling |
| Hamiltonian Monte Carlo (Algorithm 14.3.1) | random walks are slow in high dimensions | momentum $\phi\sim\mathcal{N}(\boldsymbol{0},M)$, $L$ leapfrog steps, accept with $\exp(-\Delta H)$ | leapfrog is volume-preserving and reversible (Proposition 14.3.1); $H$ nearly conserved | needs gradients and continuous parameters; tune $\varepsilon$, $L$, $M\approx\operatorname{Var}(\theta\mid y)^{-1}$; target acceptance about $65\%$; NUTS |
| rejection ABC (Algorithms 14.4.1, 14.4.2) | likelihood intractable, simulation easy | draw $\theta\sim p(\theta)$, $z\sim f(\cdot\mid\theta)$, accept if $d(\eta(z),\eta(x^*))\le\varepsilon$ | exact for $z=x^*$; otherwise targets $p_\varepsilon(\theta\mid\eta(x^*))$ | two errors: tolerance and insufficient summaries; curse of dimensionality |
| ABC-MCMC (Algorithm 14.4.3), ABC-SMC | prior proposals waste simulations | Metropolis–Hastings on $(\theta,z)$; sequence of tolerances with importance weights | simulator density cancels (Proposition 14.4.1) | sticky chains; choice of tolerance schedule |
| Dirichlet process mixture (Definition 14.5.2) | the number of clusters is unknown | $G\sim\mathrm{DP}(\alpha,H)$ (Definition 14.5.1), stick-breaking (Theorem 14.5.1) | conjugacy (Proposition 14.5.2), predictive rule (14.6) | collapsed, blocked and slice Gibbs samplers; number of clusters is not consistent |

- **Dirichlet distribution**: aggregation, splitting and renormalization (Proposition 14.5.1) build the Dirichlet process from finite Dirichlet vectors.
- *Dirichlet process*: discrete draws; $H$ gives atom locations, $\alpha$ the spread of the masses; posterior $\mathrm{DP}\big(\alpha+n,\frac{\alpha H+\sum\delta_{\theta_i}}{\alpha+n}\big)$; Chinese restaurant process $\frac{m_k}{n+\alpha}$ versus $\frac{\alpha}{n+\alpha}$, rich-get-richer, $\mathbb{E}K_n\approx\alpha\log(1+n/\alpha)$.

## Questions

1. Write down the slice sampler for the standard normal target, $q(\theta)=\mathrm{e}^{-\theta^2/2}$ (unnormalized). What is the slice, and why is it unnecessary to know the normalizing constant?

   **Answer** Step 1: $u\sim\mathrm{U}(0,\mathrm{e}^{-\theta^2/2})$. Step 2: the slice is $\{\theta\colon\mathrm{e}^{-\theta^2/2}>u\}=\big(-\sqrt{-2\log u},\sqrt{-2\log u}\big)$, and $\theta$ is drawn uniformly from it. The joint distribution uniform on $\{(\theta,u)\colon0<u<q(\theta)\}$ has $\theta$-marginal proportional to $q(\theta)$ whatever the scale of $q$; multiplying $q$ by a constant only stretches the region vertically.

2. Consider one leapfrog step with $M=I$ for the one-dimensional target $\theta\sim\mathcal{N}(0,1)$, so $\nabla_\theta\log p=-\theta$. Write the step as a linear map, verify that its determinant is $1$, and compute the change in $H$ for $\varepsilon=0.1$ starting from $(\theta,\phi)=(1,0)$.

   **Answer** $\phi_{1/2}=\phi-\frac\varepsilon2\theta$, $\theta'=\theta+\varepsilon\phi_{1/2}=(1-\frac{\varepsilon^2}2)\theta+\varepsilon\phi$, $\phi'=\phi_{1/2}-\frac\varepsilon2\theta'=-\varepsilon(1-\frac{\varepsilon^2}4)\theta+(1-\frac{\varepsilon^2}2)\phi$. The matrix $\begin{bmatrix}1-\frac{\varepsilon^2}2&\varepsilon\\-\varepsilon(1-\frac{\varepsilon^2}4)&1-\frac{\varepsilon^2}2\end{bmatrix}$ has determinant $(1-\frac{\varepsilon^2}2)^2+\varepsilon^2(1-\frac{\varepsilon^2}4)=1$. From $(\theta,0)$ the new energy is $H'=\frac{\theta^2}{2}\big[(1-\frac{\varepsilon^2}2)^2+\varepsilon^2(1-\frac{\varepsilon^2}4)^2\big]$, so $H'-H=\theta^2\big(-\frac{\varepsilon^4}{8}+\frac{\varepsilon^6}{32}\big)$. For $\theta=1$, $\varepsilon=0.1$: $\theta'=0.995$, $\phi'=-0.09975$ and $H'-H=-1.25\times10^{-5}$, so by (14.2) the proposal is accepted with probability $\min\{1,\mathrm{e}^{1.25\times10^{-5}}\}=1$. The local energy error is tiny; over a whole trajectory the error stays of order $\varepsilon^2$ and does not accumulate.

3. A binomial experiment gives $y=7$ successes in $n=10$ trials; the prior is $\theta\sim\mathrm{U}(0,1)$. In exact rejection ABC (Algorithm 14.4.1), what is the probability that a proposal is accepted, and what is the distribution of the accepted values?

   **Answer** A proposal is accepted with probability $p(y=7)=\int_0^1\binom{10}{7}\theta^7(1-\theta)^3\,\mathrm{d}\theta=\binom{10}{7}\mathrm{B}(8,4)=\frac{1}{11}$: under the uniform prior the marginal distribution of $y$ is uniform on $\{0,\dots,10\}$. The accepted values are an i.i.d. sample from the posterior $\mathrm{Beta}(8,4)$. About $11N$ simulations are needed for $N$ draws; with $n=1000$ trials the cost would be about $1001N$, illustrating why exact matching becomes impractical.

4. In Example 14.4.1 the summaries $(\bar z,\operatorname{sd}(z))$ are sufficient. Explain what the ABC-MCMC output targets as the tolerances tend to $0$ and as they tend to infinity, and why using the full data vector $z$ with a Euclidean distance instead would be a poor choice.

   **Answer** As the tolerances tend to $0$, the target $p_\varepsilon(\theta\mid\eta(x^*))$ tends to $p(\theta\mid\eta(x^*))$, which equals $p(\theta\mid x^*)$ because $\eta$ is sufficient. As they tend to infinity, the indicator is always $1$ and the chain samples the prior (here improper, so the chain would drift). With the full vector, $d(z,x^*)\le\varepsilon$ requires all ten simulated values to be close to the observed ones in their given order; the probability of this is of order $\varepsilon^{10}$, so for any useful approximation essentially no proposal is accepted (the curse of dimensionality), although no information would be lost.

5. In the Chinese restaurant process with $\alpha=1$, find the probability that the first four customers all sit at the same table, and the expected number of occupied tables after four customers.

   **Answer** By (14.6), customers $2,3,4$ join the first table with probabilities $\frac{1}{1+\alpha},\frac{2}{2+\alpha},\frac{3}{3+\alpha}$, so the probability is $\frac12\cdot\frac23\cdot\frac34=\frac14$. Customer $i$ opens a new table with probability $\frac{\alpha}{\alpha+i-1}$, so $\mathbb{E}K_4=1+\frac12+\frac13+\frac14=\frac{25}{12}\approx2.08$.

6. Let $G\sim\mathrm{DP}(\alpha,H)$ and $\theta_1,\dots,\theta_n\mid G\overset{\text{iid}}{\sim}G$. Find $\mathbb{E}[G(A)\mid\theta_1,\dots,\theta_n]$ for a set $A$, and interpret the limits $\alpha\to0$ and $\alpha\to\infty$.

   **Answer** By Proposition 14.5.2, $G(A)\mid\theta_{1:n}\sim\mathrm{Beta}\big(\alpha H(A)+n_A,\ \alpha(1-H(A))+n-n_A\big)$ with $n_A=\#\{i\colon\theta_i\in A\}$, so $\mathbb{E}[G(A)\mid\theta_{1:n}]=\frac{\alpha H(A)+n_A}{\alpha+n}=\frac{\alpha}{\alpha+n}H(A)+\frac{n}{\alpha+n}\hat F_n(A)$. As $\alpha\to0$ the posterior mean is the empirical distribution (no prior information; the Bayesian bootstrap is closely related); as $\alpha\to\infty$ it is $H$, and the data are ignored.

7. In the blocked Gibbs sampler with truncation level $K$, derive the full conditional $\beta_k\mid\boldsymbol{z}\sim\mathrm{Beta}\big(1+m_k,\alpha+\sum_{j>k}m_j\big)$, where $m_k=\#\{i\colon z_i=k\}$.

   **Answer** Given the weights, $p(\boldsymbol{z}\mid\boldsymbol{\beta})=\prod_k\pi_k^{m_k}=\prod_k\beta_k^{m_k}\prod_{j<k}(1-\beta_j)^{m_k}$. Collecting the factors that contain $\beta_k$: $\beta_k^{m_k}$ from $\pi_k$, and $(1-\beta_k)^{m_j}$ from every $\pi_j$ with $j>k$. With the prior $\mathrm{Beta}(1,\alpha)$, density $\propto(1-\beta_k)^{\alpha-1}$, the conditional is $\propto\beta_k^{m_k}(1-\beta_k)^{\alpha-1+\sum_{j>k}m_j}$, which is $\mathrm{Beta}\big(1+m_k,\alpha+\sum_{j>k}m_j\big)$; the $\beta_k$ are conditionally independent given $\boldsymbol{z}$.
