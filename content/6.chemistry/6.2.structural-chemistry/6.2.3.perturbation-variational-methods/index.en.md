---
title: "Approximation Methods: Perturbation Theory and the Variational Method"
description: Order-by-order equations of time-independent nondegenerate perturbation theory, first- and second-order energy corrections, the first-order wave function correction, and the closure approximation; time-dependent perturbation theory, the transition dipole moment, and electric-dipole selection rules; the variational principle, parameter variation, the Ritz linear variation method, the secular equation, and the secular determinant.
source_hash: ed7ab86184b3
---

The models of [6.2.2](/6.2.2) can all be solved exactly, but as soon as a system contains more than two interacting particles (the helium atom, for example), the Schrödinger equation no longer has an analytical solution, and the vast majority of problems in quantum chemistry can only be solved approximately. This chapter introduces the two basic families of approximation methods. Perturbation theory starts from a reference system that has already been solved, treats the difference between it and the real system as a small correction, and computes that correction order by order; its time-dependent form gives the transition probabilities for the interaction of light with molecules, and hence the selection rules of spectroscopy. The variational method instead regards the energy expectation value as a functional of a trial wave function and seeks, within a chosen functional form, the solution of lowest energy; its linear form (the Ritz method) leads to the secular equation, the starting point of molecular orbital theory and of almost all computational methods in quantum chemistry. [6.2.5](/6.2.5) treats the helium atom with both methods, [6.2.7](/6.2.7) and [6.2.12](/6.2.12) treat molecules with the linear variation method, and [6.2.14](/6.2.14) introduces the modern quantum chemical methods built on them.

## 3.1. Time-Independent Nondegenerate Perturbation Theory

### 3.1.1. The Expansion and the Order-by-Order Equations

If the Hamiltonian $\hat H$ of the real system differs only slightly from the $\hat H^{(0)}$ of some reference system, all of whose eigenfunctions and eigenvalues are known, then $\hat H$ can be solved approximately by *perturbation theory*. For example, an anharmonic oscillator can take the harmonic oscillator as its reference, and an atom or molecule in a weak external field can take the field-free atom or molecule. The eigenvalue equation of the reference system is written

$$
\hat H^{(0)}\lvert n\rangle=E_n^{(0)}\lvert n\rangle,\qquad n=0,1,2,\dots,
$$
where $\{\lvert n\rangle\}$, also denoted $\psi_n^{(0)}$, is a complete orthonormal set. We now find the corrections to the state $\lvert0\rangle$; the label 0 is just a symbol, which need not denote the ground state and may be replaced by any state. Throughout this section we assume that $E_0^{(0)}$ is nondegenerate.

Notation: the superscript $(k)$ denotes the order of the perturbation and the subscript the state. The zeroth-order $E_n^{(0)}$ and $\psi_n^{(0)}$ are known, and the quantities of order $k>0$ are to be found. Write the Hamiltonian of the real system as

$$
\hat H=\hat H^{(0)}+\lambda\hat H^{(1)}+\lambda^2\hat H^{(2)}+\cdots,
$$
where the parameter $\lambda$ keeps track of the order: powers of $\lambda$ identify the terms of each order, and at the end of the derivation we set $\lambda=1$. The unknown eigenfunction and eigenvalue are expanded correspondingly:

$$
\psi_0=\psi_0^{(0)}+\lambda\psi_0^{(1)}+\lambda^2\psi_0^{(2)}+\cdots,\qquad E_0=E_0^{(0)}+\lambda E_0^{(1)}+\lambda^2E_0^{(2)}+\cdots,
$$
where $E_0^{(1)}$ and $E_0^{(2)}$ are the first- and second-order energy corrections. Substituting into $\hat H\psi_0=E_0\psi_0$ and collecting powers of $\lambda$: since $\lambda$ can be arbitrarily small, the coefficient of each power must vanish separately, which gives the order-by-order equations

$$
\begin{aligned}
\lambda^0:&\quad\hat H^{(0)}\psi_0^{(0)}=E_0^{(0)}\psi_0^{(0)},\\
\lambda^1:&\quad\big(\hat H^{(0)}-E_0^{(0)}\big)\psi_0^{(1)}=\big(E_0^{(1)}-\hat H^{(1)}\big)\psi_0^{(0)},\\
\lambda^2:&\quad\big(\hat H^{(0)}-E_0^{(0)}\big)\psi_0^{(2)}=\big(E_0^{(2)}-\hat H^{(2)}\big)\psi_0^{(0)}+\big(E_0^{(1)}-\hat H^{(1)}\big)\psi_0^{(1)}.
\end{aligned}
$$
The zeroth-order equation is the known reference system. In the equation of each order, the left side contains the unknown wave function of that order, while the right side involves only lower-order quantities and the energy correction of the current order.

### 3.1.2. The First-Order Energy Correction

**Theorem 3.1.1** The first-order energy correction equals the expectation value of the first-order perturbation in the reference state:

$$
E_0^{(1)}=\langle0\vert\hat H^{(1)}\vert0\rangle\equiv H_{00}^{(1)}.
\tag{3.1}
$$

**Proof** Expand the first-order correction in the complete set of the reference system, $\psi_0^{(1)}=\sum_nc_n\lvert n\rangle$, and substitute into the first-order equation:

$$
\sum_nc_n\big(E_n^{(0)}-E_0^{(0)}\big)\lvert n\rangle=\big(E_0^{(1)}-\hat H^{(1)}\big)\lvert0\rangle .
\tag{3.2}
$$
Multiply both sides on the left by $\langle0\rvert$. On the left, the $n=0$ term vanishes because $E_0^{(0)}-E_0^{(0)}=0$, and the $n\ne0$ terms vanish because $\langle0\vert n\rangle=0$; the right side is $E_0^{(1)}-\langle0\vert\hat H^{(1)}\vert0\rangle$. $\square$

A helpful analogy: pressing lightly on a point of a vibrating string changes its frequency, with no effect if one presses at a node and the largest effect at an antinode. The first-order correction is the average of the perturbation weighted by the probability density $\lvert\psi_0^{(0)}\rvert^2$ of the unperturbed state. If $H_{mm}^{(1)}=0$, the state $\lvert m\rangle$ has no first-order energy correction.

**Example 3.1.1** A small step of width $a$ and height $\varepsilon$ is introduced in the middle of a one-dimensional box of length $L$:

$$
\hat H^{(1)}=\begin{cases}\varepsilon,&\frac12(L-a)\le x\le\frac12(L+a),\\0,&\text{otherwise}.\end{cases}
$$
Find the first-order correction to the $n$th energy level.

From (3.1) and $\psi_n=\sqrt{2/L}\sin(n\pi x/L)$,

$$
E_n^{(1)}=\frac{2\varepsilon}{L}\int_{(L-a)/2}^{(L+a)/2}\sin^2\frac{n\pi x}{L}\,\mathrm{d}x=\varepsilon\Big[\frac aL-\frac{(-1)^n}{n\pi}\sin\frac{n\pi a}{L}\Big].
$$
For $a=L/10$: $E_1^{(1)}=0.1984\,\varepsilon$ and $E_2^{(1)}=0.0065\,\varepsilon$. The step lies right around the node of the $n=2$ state and hardly affects it, whereas the $n=1$ state is maximal at the center and is affected most. The figure below compares the first- and second-order results with the numerically exact solution: the higher the step, the poorer the first-order approximation, while the second-order correction (Section 3.1.4) lowers the energy of $n=1$ and agrees with the exact solution up to $\varepsilon$ of several $E_1$.

![Energy shift ΔEₙ/ε caused by a step potential in the middle of a box as a function of the step height: solid lines are the exact results from diagonalization on 160 particle-in-a-box eigenfunctions, dashed lines the first-order correction, and dotted lines the result including the second-order correction](./plots/step-perturbation.py)

### 3.1.3. The First-Order Correction to the Wave Function

**Theorem 3.1.2** In the absence of degeneracy, the first-order correction to the wave function is

$$
\psi_0^{(1)}=\sum_{k\ne0}\frac{H_{k0}^{(1)}}{E_0^{(0)}-E_k^{(0)}}\,\psi_k^{(0)},\qquad H_{k0}^{(1)}=\langle k\vert\hat H^{(1)}\vert0\rangle .
\tag{3.3}
$$

**Proof** Multiply both sides of (3.2) on the left by $\langle k\rvert$ ($k\ne0$). By orthogonality, only $c_k\big(E_k^{(0)}-E_0^{(0)}\big)$ survives on the left, and the right side is $-\langle k\vert\hat H^{(1)}\vert0\rangle$. In the nondegenerate case $E_k^{(0)}\ne E_0^{(0)}$, so we may divide. The coefficient $c_0$ is not determined by the first-order equation; choosing $c_0=0$ keeps $\psi_0^{(0)}+\psi_0^{(1)}$ normalized to first order. $\square$

The perturbed wave function is obtained by mixing other reference states into the reference state. This mixing is often vividly described as "virtual transitions induced by the perturbation from the reference state to other states", but this is only a metaphor: we are merely describing the distortion of a state by a linear combination of reference states. From (3.3):

- states $\lvert k\rangle$ with $H_{k0}^{(1)}=0$ do not take part in the mixing (usually a requirement of symmetry, see [6.2.11](/6.2.11));
- for comparable matrix elements, states closer in energy to $E_0^{(0)}$ are mixed in more strongly.

If $E_0^{(0)}$ is degenerate, a denominator in (3.3) vanishes and nondegenerate theory breaks down. One must then first diagonalize $\hat H^{(1)}$ within the degenerate subspace to choose suitable zeroth-order wave functions (degenerate perturbation theory); the Stark effect and similar problems are handled in this way ([6.2.6](/6.2.6)).

### 3.1.4. The Second-Order Energy Correction

**Theorem 3.1.3** The second-order energy correction is

$$
E_0^{(2)}=H_{00}^{(2)}+\sum_{n\ne0}\frac{H_{0n}^{(1)}H_{n0}^{(1)}}{E_0^{(0)}-E_n^{(0)}}=H_{00}^{(2)}+\sum_{n\ne0}\frac{\big\lvert H_{0n}^{(1)}\big\rvert^2}{E_0^{(0)}-E_n^{(0)}}.
\tag{3.4}
$$

**Proof** Expand $\psi_0^{(2)}=\sum_nb_n\lvert n\rangle$ and substitute it, together with $\psi_0^{(1)}=\sum_nc_n\lvert n\rangle$, into the second-order equation:

$$
\sum_nb_n\big(E_n^{(0)}-E_0^{(0)}\big)\lvert n\rangle=\big(E_0^{(2)}-\hat H^{(2)}\big)\lvert0\rangle+\sum_nc_n\big(E_0^{(1)}-\hat H^{(1)}\big)\lvert n\rangle .
$$
Multiply on the left by $\langle0\rvert$. The left side vanishes (for the same reason as in Theorem 3.1.1). The first term on the right is $E_0^{(2)}-H_{00}^{(2)}$; in the sum, the $n=0$ term is $c_0\big(E_0^{(1)}-H_{00}^{(1)}\big)=0$ and the $n\ne0$ terms give $-\sum_{n\ne0}c_nH_{0n}^{(1)}$. Hence $E_0^{(2)}=H_{00}^{(2)}+\sum_{n\ne0}c_nH_{0n}^{(1)}$, and substituting the $c_n$ of (3.3) gives the result. The last step uses the Hermiticity of $\hat H^{(1)}$, $H_{n0}^{(1)}=H_{0n}^{(1)*}$. $\square$

- The first term is the average of the second-order perturbation in the reference state, analogous to the first-order correction; many problems have no second-order perturbation, and the term is zero.
- The second term can be understood as the average of the first-order perturbation in the first-order distorted wave function (first order × first order = second order).
- For many systems the first-order correction $H_{00}^{(1)}$ vanishes (for instance, an atom without a dipole moment in an electric field), so the second-order correction must be computed.
- If $\lvert0\rangle$ is the ground state, then all $E_n^{(0)}>E_0^{(0)}$ and the second term is negative: without a second-order perturbation, the second-order correction always lowers the energy of the ground state. The polarization energy of an atom in an electric field and the dispersion interaction between molecules are second-order effects of this kind.

### 3.1.5. The Closure Approximation

The sum in (3.4) requires information on all excited states. If the excited states are concentrated roughly in an energy range $\Delta E$ above $\lvert0\rangle$, all the denominators $E_n^{(0)}-E_0^{(0)}$ can be replaced by the average value $\Delta E$:

$$
E_0^{(2)}\approx H_{00}^{(2)}-\frac{1}{\Delta E}\sum_{n\ne0}H_{0n}^{(1)}H_{n0}^{(1)} .
$$
The sum lacks the $n=0$ term; adding and subtracting it turns the sum into a matrix product, and the completeness relation $\sum_n\lvert n\rangle\langle n\rvert=\hat1$ then gives

$$
\sum_{n\ne0}H_{0n}^{(1)}H_{n0}^{(1)}=\sum_n\langle0\vert\hat H^{(1)}\vert n\rangle\langle n\vert\hat H^{(1)}\vert0\rangle-\big(H_{00}^{(1)}\big)^2=\langle0\vert(\hat H^{(1)})^2\vert0\rangle-\langle0\vert\hat H^{(1)}\vert0\rangle^2\equiv\varepsilon^2,
$$
so that

$$
E_0^{(2)}\approx H_{00}^{(2)}-\frac{\varepsilon^2}{\Delta E}.
\tag{3.5}
$$
Now only integrals over the reference ground state are needed, and all information about excited states is absorbed into the single parameter $\Delta E$. Because the sum is "closed" into one term, this is called the *closure approximation*. $\varepsilon^2$ is the variance of $\hat H^{(1)}$ in the reference state.

The closure approximation is usually rather crude, because real excitation energies are widely spread (the levels of the particle in a box and of the rigid rotor, for example, grow quadratically with the quantum number). For the polarization of atoms and molecules and for intermolecular dispersion, however, it gives reasonable estimates (as in the London dispersion formula, where the ionization energy replaces $\Delta E$). Conversely, (3.5) can be taken as the definition of $\Delta E$, $\Delta E=\varepsilon^2\big/\sum_{n\ne0}\lvert H_{0n}^{(1)}\rvert^2/(E_n^{(0)}-E_0^{(0)})$; the closure approximation is then exact, but the calculation is no simpler, and only the meaning of $\Delta E$ has been made precise.

## 3.2. Time-Dependent Perturbation Theory and Spectroscopic Selection Rules

Translational, rotational, vibrational, and electronic motion of a molecule can jump from one level to another by absorbing or emitting light, producing spectra. The frequencies of the lines are determined by the level differences, while their intensities are determined by the transition probabilities. Transitions of zero probability do not appear; the rules that decide which transitions can occur are the **selection rules**, which can be derived from time-dependent perturbation theory.

### 3.2.1. Time-Dependent Perturbation Theory

Let the stationary states of the reference system satisfy $\hat H^{(0)}\psi_n=E_n\psi_n$, and let the system be subject to a time-dependent perturbation $\hat H^{(1)}(t)$. Expand the solution of the time-dependent Schrödinger equation in stationary states ([6.2.1 Section 1.5.4](/6.2.1#sec-1.5.4)):

$$
\Psi(t)=\sum_na_n(t)\,\psi_n\,\mathrm{e}^{-\mathrm{i}E_nt/\hbar},
$$
where $\lvert a_n(t)\rvert^2$ is the probability of being in $\psi_n$ at time $t$. Substituting into $\mathrm{i}\hbar\,\partial\Psi/\partial t=(\hat H^{(0)}+\hat H^{(1)})\Psi$, the $\hat H^{(0)}$ terms cancel against the left side; multiplying on the left by $\psi_{\mathrm{f}}^*\mathrm{e}^{\mathrm{i}E_{\mathrm{f}}t/\hbar}$ and integrating gives

$$
\mathrm{i}\hbar\frac{\mathrm{d}a_{\mathrm{f}}}{\mathrm{d}t}=\sum_na_n(t)\,\langle\mathrm{f}\vert\hat H^{(1)}(t)\vert n\rangle\,\mathrm{e}^{\mathrm{i}\omega_{\mathrm{f}n}t},\qquad\omega_{\mathrm{f}n}=\frac{E_{\mathrm{f}}-E_n}{\hbar}.
$$
This is still exact. Suppose the system starts in the initial state $\psi_{\mathrm{i}}$ ($a_{\mathrm{i}}(0)=1$, all others zero) and the perturbation is weak. Replacing the $a_n$ on the right by their zeroth-order values gives the first-order approximation

$$
a_{\mathrm{f}}(t)=\frac{1}{\mathrm{i}\hbar}\int_0^t\langle\mathrm{f}\vert\hat H^{(1)}(t')\vert\mathrm{i}\rangle\,\mathrm{e}^{\mathrm{i}\omega_{\mathrm{fi}}t'}\,\mathrm{d}t' .
\tag{3.6}
$$
The transition amplitude is proportional to the matrix element of the perturbation between the initial and final states: if the matrix element vanishes, there is no transition to first order.

### 3.2.2. The Transition Dipole Moment and Selection Rules

Light is an electromagnetic wave. The wavelength of visible and ultraviolet light (hundreds of nm) is far larger than the size of a molecule, so the electric field can be taken as uniform over the molecule, $\boldsymbol{E}(t)=\boldsymbol{E}_0\cos\omega t$, and its interaction with the molecule is mainly the electric dipole interaction:

$$
\hat H^{(1)}(t)=-\boldsymbol{p}\cdot\boldsymbol{E}(t),\qquad\boldsymbol{p}=\sum_jq_j\boldsymbol{r}_j,
$$
where $\boldsymbol{p}$ is the **electric dipole moment** operator of the system, the sum running over all charged particles (the chemical literature often writes the dipole moment as $\boldsymbol\mu$; this wiki follows the convention for physical quantity symbols and writes $\boldsymbol{p}$). Substituting into (3.6), the matrix element that appears is the following quantity.

**Definition 3.2.1 (Transition Dipole Moment)** The **transition dipole moment** between the initial state $\psi_{\mathrm{i}}$ and the final state $\psi_{\mathrm{f}}$ is the matrix element of the dipole moment operator,

$$
\boldsymbol{p}_{\mathrm{fi}}=\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle=\int\psi_{\mathrm{f}}^*\,\boldsymbol{p}\,\psi_{\mathrm{i}}\,\mathrm{d}\tau,
$$
with components $p_{x,\mathrm{fi}}=\langle\mathrm{f}\vert p_x\vert\mathrm{i}\rangle$ and so on.

Substitute $\cos\omega t'=\frac12(\mathrm{e}^{\mathrm{i}\omega t'}+\mathrm{e}^{-\mathrm{i}\omega t'})$ into (3.6) and integrate. In absorption $E_{\mathrm{f}}>E_{\mathrm{i}}$, and near resonance $\omega\approx\omega_{\mathrm{fi}}$ the term $\mathrm{e}^{\mathrm{i}(\omega_{\mathrm{fi}}-\omega)t'}$ dominates (the other term corresponds to stimulated emission with $E_{\mathrm{f}}<E_{\mathrm{i}}$), so

$$
\lvert a_{\mathrm{f}}(t)\rvert^2=\frac{\lvert\boldsymbol{p}_{\mathrm{fi}}\cdot\boldsymbol{E}_0\rvert^2}{4\hbar^2}\,\frac{\sin^2(\Delta t/2)}{(\Delta/2)^2},\qquad\Delta=\omega_{\mathrm{fi}}-\omega .
$$
For long $t$, $\sin^2(\Delta t/2)/(\Delta/2)^2$ is a sharp peak of area $2\pi t$ concentrated near $\Delta=0$ and tends to $2\pi t\,\delta(\Delta)$, so the transition probability grows linearly with time.

**Theorem 3.2.1 (Fermi's Golden Rule)** To first order in time-dependent perturbation theory, the rate of the $\mathrm{i}\to\mathrm{f}$ transition induced by a uniform electric field $\boldsymbol{E}_0\cos\omega t$ of frequency $\omega$ is

$$
W_{\mathrm{i}\to\mathrm{f}}=\frac{\pi}{2\hbar^2}\,\lvert\boldsymbol{p}_{\mathrm{fi}}\cdot\boldsymbol{E}_0\rvert^2\,\delta(\omega-\omega_{\mathrm{fi}}).
$$

Real spectral lines have a finite width, and the $\delta$ function is replaced by a normalized line shape function ([7.6.11](/7.6.11#sec-11.1.3)). For randomly oriented samples (gases, solutions), the orientational average of $\lvert\boldsymbol{p}_{\mathrm{fi}}\cdot\boldsymbol{E}_0\rvert^2$ is $\frac13\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2E_0^2$, so

$$
W\propto\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2=\lvert p_{x,\mathrm{fi}}\rvert^2+\lvert p_{y,\mathrm{fi}}\rvert^2+\lvert p_{z,\mathrm{fi}}\rvert^2 .
\tag{3.7}
$$
The three components of the transition dipole moment must not all vanish, or the transition does not occur. The condition that they are not all zero is the selection rule for electric dipole transitions: transitions satisfying it are allowed, the others forbidden. Physically, the light field mixes a little $\psi_{\mathrm{f}}$ into $\psi_{\mathrm{i}}$, and the charge distribution of the superposition oscillates at frequency $\omega_{\mathrm{fi}}$ with amplitude $\boldsymbol{p}_{\mathrm{fi}}$. A molecule can exchange energy with light only if its charge distribution can oscillate in this way. The same matrix element also determines the **Einstein coefficients** of stimulated and spontaneous emission ([5.5.5 Section 5.2.2](/5.5.5#sec-5.2.2), [6.2.15](/6.2.15)).

**Example 3.2.1** A particle of charge $q$ is in a one-dimensional box. Find the selection rule for its $n_1\to n_2$ transitions under light.

In one dimension the dipole moment operator is $p=qx$, and the transition dipole moment is

$$
p_{n_2n_1}=q\langle n_2\vert x\vert n_1\rangle=\frac{2q}{L}\int_0^L\sin\frac{n_2\pi x}{L}\,x\,\sin\frac{n_1\pi x}{L}\,\mathrm{d}x=\begin{cases}-\dfrac{8qL}{\pi^2}\,\dfrac{n_1n_2}{(n_1^2-n_2^2)^2},&n_1+n_2\text{ odd},\\[2mm]0,&n_1+n_2\text{ even}\ (n_1\ne n_2).\end{cases}
$$
The selection rule is therefore that $\Delta n=n_2-n_1$ be odd: one of $n_1$ and $n_2$ is odd and the other even. Symmetry shows why: relative to the center of the box, $\psi_n$ has parity $(-1)^{n+1}$, and $x-L/2$ is an odd function (the constant $L/2$ contributes nothing by orthogonality); the integrand is even, and the integral nonzero, only if the two states have opposite parity. The $\Delta n=1$ transition is the strongest, and those with $\Delta n=3,5,\dots$ weaken rapidly (the ratio of the transition dipole moments for $1\to2$ and $1\to4$ is about $12.5:1$). Using group theory to decide whether an integral vanishes is the subject of [6.2.11](/6.2.11).

### 3.2.3. Other Transition Mechanisms

- The selection rules above apply only to electric dipole transitions. Light and matter can also induce transitions through magnetic dipole and electric quadrupole interactions, which are usually weaker than electric dipole transitions by several orders of magnitude and show up only when the latter are forbidden (ESR and NMR, for instance, are magnetic dipole transitions).
- Photons can also scatter inelastically off molecules, which is **Raman scattering**. The selection rules for Raman transitions depend on the ability of a molecule to develop an induced dipole moment $\boldsymbol{p}_{\mathrm{ind}}=\boldsymbol\alpha\boldsymbol{E}$ in the electric field of light, that is, on the matrix elements of the **polarizability** tensor $\boldsymbol\alpha$ between the two states; see [6.2.15](/6.2.15) and [6.2.16](/6.2.16).

## 3.3. The Variational Method

### 3.3.1. The Variational Principle

The variational method addresses the following problem: when $\hat H$ is known but its eigenfunctions and eigenvalues cannot be solved for, we guess a *trial function* $\psi_{\mathrm{trial}}$ to approximate an eigenfunction and use its energy expectation value to approximate the eigenvalue. Which guess is better?

The energy expectation value of the trial function,

$$
\mathcal{E}[\psi_{\mathrm{trial}}]=\frac{\int\psi_{\mathrm{trial}}^*\hat H\psi_{\mathrm{trial}}\,\mathrm{d}\tau}{\int\psi_{\mathrm{trial}}^*\psi_{\mathrm{trial}}\,\mathrm{d}\tau}=\frac{\langle\psi_{\mathrm{trial}}\vert\hat H\vert\psi_{\mathrm{trial}}\rangle}{\langle\psi_{\mathrm{trial}}\vert\psi_{\mathrm{trial}}\rangle},
$$
is the **Rayleigh quotient** of $\hat H$ (often called the Rayleigh ratio in the chemical literature), the generalization to function space of $\boldsymbol{x}^{\mathsf H}A\boldsymbol{x}/\boldsymbol{x}^{\mathsf H}\boldsymbol{x}$ in finite dimensions ([2.1.7 Section 7.2](/2.1.7#sec-7.2)).

**Theorem 3.3.1 (Variational Principle)** Let $E_0$ be the lowest eigenvalue of $\hat H$ (the ground-state energy). Then for any (well-behaved) trial function,

$$
\mathcal{E}[\psi_{\mathrm{trial}}]\ge E_0,
$$
with equality if and only if $\psi_{\mathrm{trial}}$ is a ground-state eigenfunction.

**Proof** The eigenfunctions $\{\psi_n\}$ of $\hat H$ ($\hat H\psi_n=E_n\psi_n$) form a complete orthonormal set. Although they are unknown, the trial function can always be expanded as $\psi_{\mathrm{trial}}=\sum_nc_n\psi_n$. Then

$$
\langle\psi_{\mathrm{trial}}\vert\hat H-E_0\vert\psi_{\mathrm{trial}}\rangle=\sum_{n,n'}c_n^*c_{n'}\langle\psi_n\vert\hat H-E_0\vert\psi_{n'}\rangle=\sum_{n,n'}c_n^*c_{n'}(E_{n'}-E_0)\delta_{nn'}=\sum_n\lvert c_n\rvert^2(E_n-E_0)\ge0,
$$
because $\lvert c_n\rvert^2\ge0$ and $E_n\ge E_0$. Hence $\langle\psi_{\mathrm{trial}}\vert\hat H\vert\psi_{\mathrm{trial}}\rangle\ge E_0\langle\psi_{\mathrm{trial}}\vert\psi_{\mathrm{trial}}\rangle$. Equality requires $c_n=0$ for every $n$ with $E_n>E_0$, that is, $\psi_{\mathrm{trial}}$ is a ground state. $\square$

The variational principle shows the direction in which to improve a trial function: the smaller the Rayleigh quotient, the closer the trial function is to the ground state. In practice one first chooses a functional form containing several adjustable parameters and finds the parameters that minimize the Rayleigh quotient (all first derivatives zero, matrix of second derivatives positive definite). This gives the best approximate wave function of that form and is called the *variational method*. The energy obtained is always an upper bound to the true ground-state energy.

### 3.3.2. Parameter Variation

**Example 3.3.1** Estimate the ground-state energy of hydrogen with the trial functions $\psi=\mathrm{e}^{-\zeta r}$ and $\psi=\mathrm{e}^{-\alpha r^2}$ (atomic units, $\hat H=-\frac12\nabla^2-\frac1r$).

For $\mathrm{e}^{-\zeta r}$ one finds $\langle\hat T\rangle=\zeta^2/2$ and $\langle\hat V\rangle=-\zeta$ (as in [6.2.1 Section 1.3.5](/6.2.1#sec-1.3.5), with $\zeta=1/\bar R$), so $\mathcal{E}(\zeta)=\zeta^2/2-\zeta$, with minimum $-\frac12E_{\mathrm{h}}$ at $\zeta=1$, exactly the true value: the form of the trial function includes the true ground state.

For the Gaussian $\mathrm{e}^{-\alpha r^2}$, $\langle\hat T\rangle=3\alpha/2$ and $\langle\hat V\rangle=-2(2\alpha/\pi)^{1/2}$, so

$$
\mathcal{E}(\alpha)=\frac32\alpha-2\Big(\frac{2\alpha}{\pi}\Big)^{1/2},\qquad\frac{\mathrm{d}\mathcal{E}}{\mathrm{d}\alpha}=0\ \Rightarrow\ \alpha=\frac{8}{9\pi},\qquad\mathcal{E}_{\min}=-\frac{4}{3\pi}E_{\mathrm{h}}=-0.4244\,E_{\mathrm{h}},
$$
about 15% above the exact value, consistent with the variational principle. A Gaussian has no cusp at the nucleus and decays too fast far away, so a single Gaussian is a poor atomic orbital. Its integrals are easy to evaluate, however, and quantum chemistry approximates Slater-type functions by combinations of several Gaussians ([6.2.14](/6.2.14)).

![Variational energy of the hydrogen atom: the Slater-type trial function e^(−ζr) (left) gives the exact energy at ζ = 1; the lowest energy −4/3π ≈ −0.424 Eh of the Gaussian trial function e^(−αr²) (right) lies above the exact value −0.5 Eh (dashed line)](./plots/variational-hydrogen.py)

**Example 3.3.2** Estimate the ground-state energy of a particle in a one-dimensional box with $\psi=x(L-x)$ ($0\le x\le L$, which satisfies the boundary condition of vanishing at the walls).

$\int_0^L\psi^2\,\mathrm{d}x=L^5/30$ and $\int_0^L\psi\Big(-\frac{\hbar^2}{2m}\psi''\Big)\mathrm{d}x=\frac{\hbar^2}{m}\int_0^Lx(L-x)\,\mathrm{d}x=\frac{\hbar^2L^3}{6m}$, so

$$
\mathcal{E}=\frac{5\hbar^2}{mL^2}=\frac{10}{\pi^2}\cdot\frac{h^2}{8mL^2}=1.0132\,E_1,
$$
only 1.3% above the exact $E_1$. The error in the energy is far smaller than that in the wave function, a general feature of the variational method: if $\psi_{\mathrm{trial}}=\psi_0+\delta$, the Rayleigh quotient is stationary at $\psi_0$, and the energy error is second order in $\delta$.

### 3.3.3. The Linear Variation Method

Ritz proposed a practical scheme: write the trial function as a linear combination of a given set of basis functions $\{\phi_i\}$ (a basis set) and treat the combination coefficients $c_i$ as variational parameters,

$$
\psi_{\mathrm{trial}}=\sum_ic_i\phi_i,\qquad\mathcal{E}=\frac{\sum_{i,j}c_i^*c_jH_{ij}}{\sum_{i,j}c_i^*c_jS_{ij}},\qquad H_{ij}=\langle\phi_i\vert\hat H\vert\phi_j\rangle,\quad S_{ij}=\langle\phi_i\vert\phi_j\rangle .
$$
The basis functions need not be orthogonal, nor eigenfunctions of any operator. Treating $c_i$ and $c_i^*$ as independent variables and setting $\partial\mathcal{E}/\partial c_i^*=0$,

$$
\frac{\partial\mathcal{E}}{\partial c_i^*}=\frac{\sum_jc_jH_{ij}}{\sum_{i,j}c_i^*c_jS_{ij}}-\frac{\sum_{i,j}c_i^*c_jH_{ij}}{\big(\sum_{i,j}c_i^*c_jS_{ij}\big)^2}\sum_jc_jS_{ij}=\frac{\sum_jc_j(H_{ij}-\mathcal{E}S_{ij})}{\sum_{i,j}c_i^*c_jS_{ij}}=0,
$$
where the second equality uses the definition of $\mathcal{E}$. This gives the system of linear equations

$$
\sum_jc_j(H_{ij}-\mathcal{E}S_{ij})=0\quad(i=1,2,\dots),\qquad\text{that is,}\quad H\boldsymbol{c}=\mathcal{E}S\boldsymbol{c},
\tag{3.8}
$$
called the *secular equation*. It has a nontrivial solution only if the determinant of the coefficients vanishes,

$$
\det(H_{ij}-\mathcal{E}S_{ij})=0,
\tag{3.9}
$$
which is called the secular determinant. $N$ basis functions give $N$ roots $\mathcal{E}_1\le\mathcal{E}_2\le\cdots\le\mathcal{E}_N$, and substituting each root back into (3.8) gives a set of coefficients. The lowest root and its coefficients are the best approximation to the ground state that this basis can provide. The procedure is called the *linear variation method*, or Rayleigh–Ritz method.

Equation (3.8) is a generalized eigenvalue problem for matrices; for an orthonormal basis it reduces to the ordinary eigenvalue problem $H\boldsymbol{c}=\mathcal{E}\boldsymbol{c}$. It is the same thing as the extremal characterization of the Rayleigh quotient in linear algebra ([Theorem 7.2.1 of 2.1.7](/2.1.7#thm-7.2.1)). The larger the basis set, the better the result, and with a complete basis the linear variation method is exact.

A few further points about the linear variation method:

- The $k$th root of the secular equation is not lower than the true $k$th eigenvalue (the Hylleraas–Undheim–MacDonald theorem) and decreases monotonically as the basis is enlarged. Higher roots are therefore upper bounds to excited-state energies. Alternatively, one can construct trial functions orthogonal to the ground state, for which the variational principle gives an upper bound to the first excited state, and so on.
- The variational method can also be extended to give both upper and lower bounds to the energy (such as the Temple lower bound), but this requires integrals like $\langle\hat H^2\rangle$, which are much harder to evaluate.
- Variational optimization of the energy does not guarantee accuracy of other properties. The energy error is second order in the wave function error, but the errors in other expectation values, such as the dipole moment, are generally first order.

**Example 3.3.3** Extending Example 3.3.2, take the basis functions $\phi_1=x(L-x)$ and $\phi_2=x^2(L-x)^2$ (both symmetric about the center of the box) and solve the $2\times2$ secular equation: the lowest root is $1.000\,015\,E_1$, and the error falls from 1.3% to $1.5\times10^{-5}$. Adding $\phi_3=x(L-x)(L-2x)$, which is antisymmetric about the center, gives vanishing $H_{ij}$ and $S_{ij}$ with $\phi_1$ and $\phi_2$, so the secular determinant is block diagonal: functions of different symmetry do not mix. $\phi_3$ alone gives $\mathcal{E}=4.2555\,E_1$, an upper bound to the first excited state $E_2=4E_1$.

The linear variation method is the workhorse of quantum chemistry: [6.2.5](/6.2.5) uses it for excited states of helium, [6.2.7](/6.2.7) obtains molecular orbitals with atomic orbitals as basis functions (LCAO), and the Hückel method of [6.2.12](/6.2.12) makes further approximations to the secular determinant.

## Summary

| Method | Central formula | Key points |
|---|---|---|
| First-order energy correction | $E_0^{(1)}=H_{00}^{(1)}$ (Theorem 3.1.1) | Average of the perturbation weighted by the unperturbed probability density |
| First-order wave function correction | $\psi_0^{(1)}=\sum_{k\ne0}\dfrac{H_{k0}^{(1)}}{E_0^{(0)}-E_k^{(0)}}\psi_k^{(0)}$ (Theorem 3.1.2) | Mixes in other reference states; closer energies and larger matrix elements mix more; requires nondegeneracy |
| Second-order energy correction | $E_0^{(2)}=H_{00}^{(2)}+\sum_{n\ne0}\dfrac{\lvert H_{0n}^{(1)}\rvert^2}{E_0^{(0)}-E_n^{(0)}}$ (Theorem 3.1.3) | Negative for the ground state |
| Closure approximation | $E_0^{(2)}\approx H_{00}^{(2)}-\varepsilon^2/\Delta E$ | $\varepsilon^2$ is the variance of $\hat H^{(1)}$ in the reference state |
| Time-dependent perturbation | $a_{\mathrm{f}}=\frac{1}{\mathrm{i}\hbar}\int_0^t\langle\mathrm{f}\vert\hat H^{(1)}\vert\mathrm{i}\rangle\mathrm{e}^{\mathrm{i}\omega_{\mathrm{fi}}t'}\mathrm{d}t'$ | Transition rate $\propto\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$ (Theorem 3.2.1) |
| Selection rules | The three components of $\boldsymbol{p}_{\mathrm{fi}}=\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ do not all vanish | Particle in a box: $\Delta n$ odd |
| Variational principle | $\mathcal{E}=\dfrac{\langle\psi\vert\hat H\vert\psi\rangle}{\langle\psi\vert\psi\rangle}\ge E_0$ (Theorem 3.3.1) | Upper bound to the ground-state energy; energy error is second order |
| Linear variation method | $\sum_jc_j(H_{ij}-\mathcal{E}S_{ij})=0$, $\det(H_{ij}-\mathcal{E}S_{ij})=0$ | Generalized eigenvalue problem $H\boldsymbol{c}=\mathcal{E}S\boldsymbol{c}$; higher roots bound excited states from above |

## Questions

1. A harmonic oscillator is perturbed by $\hat H^{(1)}=bx^3$ or $\hat H^{(1)}=cx^4$. Which has a first-order energy correction? Find the first-order correction of $cx^4$ for the state $\lvert v\rangle$.

   **Answer** $\psi_v^2$ is even and $x^3$ is odd, so $\langle v\vert x^3\vert v\rangle=0$: the cubic term has no first-order correction (it first contributes in second order, lowering the levels). Using $\hat x=(\hbar/2\mu\omega)^{1/2}(\hat a+\hat a^\dagger)$, $\langle v\vert(\hat a+\hat a^\dagger)^4\vert v\rangle=6v^2+6v+3$, so $E_v^{(1)}=3c\Big(\dfrac{\hbar}{2\mu\omega}\Big)^2(2v^2+2v+1)$.

2. A particle in a box is subjected to a uniform electric field $\mathcal{F}$, $\hat H^{(1)}=-q\mathcal{F}x$. Find the first-order correction to each level and explain why the second-order correction is needed to obtain the polarization effect.

   **Answer** $E_n^{(1)}=-q\mathcal{F}\langle n\vert x\vert n\rangle=-q\mathcal{F}L/2$, the same for all levels; it merely shifts the zero of energy and corresponds to the potential energy of a particle located, on average, at the center of the box. The distortion of the state (the charge distribution moving to one side) appears in the first-order wave function correction, which mixes in states with $\langle k\vert x\vert n\rangle\ne0$, that is, states of opposite parity (Example 3.2.1). The resulting energy change (a lowering for the ground state) is the second-order correction $E_n^{(2)}=q^2\mathcal{F}^2\sum_{k\ne n}\lvert\langle k\vert x\vert n\rangle\rvert^2/(E_n-E_k)$, proportional to $\mathcal{F}^2$, whose coefficient gives the polarizability.

3. Using $Y_1^0\propto\cos\theta$ and the recurrence relation of spherical harmonics $\cos\theta\,Y_J^M=A_{JM}Y_{J+1}^M+B_{JM}Y_{J-1}^M$, derive the selection rules for rotational transitions of a rigid rotor (a linear molecule with a permanent dipole moment $p_0$).

   **Answer** The dipole moment lies along the molecular axis: $p_z=p_0\cos\theta$ and $p_x\pm\mathrm{i}p_y=p_0\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi}$. $\langle J'M'\vert\cos\theta\vert JM\rangle=A_{JM}\delta_{J',J+1}\delta_{M'M}+B_{JM}\delta_{J',J-1}\delta_{M'M}$, so $p_z$ gives $\Delta J=\pm1$, $\Delta M=0$; $\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi}$ likewise changes $J$ by $\pm1$ and gives $\Delta M=\pm1$. The selection rule is therefore that the molecule must have a permanent dipole moment ($p_0\ne0$) and $\Delta J=\pm1$. $\Delta J=0$ is forbidden because $Y_J^M$ has parity $(-1)^J$ while $\cos\theta$ has odd parity, so the integrand of $\langle JM'\vert\cos\theta\vert JM\rangle$ is odd. The selection rule $\Delta J=0,\pm1$ ($0\not\leftrightarrow0$) for total angular momentum in atomic spectra allows $\Delta J=0$ because there the parity change is supplied by the orbital part ([6.2.6](/6.2.6)); the two must not be confused. For rotational spectra see [6.2.15](/6.2.15).

4. Treat a problem with two basis functions $\phi_1$, $\phi_2$ by the linear variation method, with $H_{11}=H_{22}=\alpha$, $H_{12}=H_{21}=\beta<0$, $S_{11}=S_{22}=1$, $S_{12}=S_{21}=S$. Find the two energies and the corresponding normalized wave functions.

   **Answer** The secular determinant $\begin{vmatrix}\alpha-\mathcal{E}&\beta-\mathcal{E}S\\\beta-\mathcal{E}S&\alpha-\mathcal{E}\end{vmatrix}=0$ gives $\alpha-\mathcal{E}=\pm(\beta-\mathcal{E}S)$, that is, $\mathcal{E}_\pm=\dfrac{\alpha\pm\beta}{1\pm S}$. $\mathcal{E}_+$ corresponds to $c_1=c_2$, $\psi_+=(\phi_1+\phi_2)/\sqrt{2(1+S)}$; $\mathcal{E}_-$ to $c_1=-c_2$, $\psi_-=(\phi_1-\phi_2)/\sqrt{2(1-S)}$. For $\beta<0$, $\psi_+$ has the lower energy. These are the bonding and antibonding orbitals of $\mathrm{H_2^+}$ in [6.2.7](/6.2.7).

5. A student treats a hydrogen-like ion (nuclear charge $Z$) with the trial function $\psi=\mathrm{e}^{-\zeta r}$ and obtains $\mathcal{E}(\zeta)=\zeta^2/2-Z\zeta$. He regards $\mathcal{E}=-Z^2/2$ at $\zeta=Z$ as an "upper bound", while another student obtains $-0.6Z^2$ with a more elaborate trial function. Who is wrong?

   **Answer** The exact ground-state energy of a hydrogen-like ion is $-Z^2/2\,E_{\mathrm{h}}$, and $\zeta=Z$ gives the exact solution. By the variational principle, the Rayleigh quotient of no trial function can lie below $-Z^2/2$, so $-0.6Z^2$ must be wrong (an integral was miscomputed, or the trial function is not well behaved or not square-integrable, and so on). The variational principle provides a powerful check on approximate calculations: a variational result below the true ground-state energy must be in error.
