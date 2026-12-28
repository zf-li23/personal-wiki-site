---
title: Quantum Models of Translation, Vibration and Rotation
description: "Exactly solvable models: the free particle in one dimension and momentum eigenstates; the particle in one- and three-dimensional boxes, the node theorem, zero-point energy, degeneracy, and the correspondence principle; reduced mass and the ladder-operator solution of the harmonic oscillator; two-body reduction of the rigid rotor, spherical harmonics, and the quantization of angular momentum."
source_hash: d2af86e23db7
---

Molecular motion can be decomposed into translation of the center of mass, vibration of interatomic distances, and rotation of the molecule as a whole. This chapter uses the language of [6.2.1](/6.2.1) to solve the simplest models of these motions: the free particle and the particle in a box (translation), the harmonic oscillator (vibration), and the rigid rotor (rotation). These models can be solved exactly, and they recur throughout the subject. The particle in a box gives the basic picture of zero-point energy, nodes, and degeneracy, and is applied to conjugated molecules and to the translational partition function; the harmonic oscillator underlies molecular vibrational spectroscopy ([6.2.16](/6.2.16)) and the vibrational partition function; the eigenfunctions of the rigid rotor, the spherical harmonics, become the angular parts of the hydrogen atomic orbitals in [6.2.4](/6.2.4). Direct solutions of the infinite square well and the harmonic oscillator are given in [5.5.3](/5.5.3) of quantum physics; here we emphasize the general features, the ladder-operator method, and angular momentum.

## 2.1. The Free Particle in One Dimension

A particle whose potential energy vanishes everywhere is the simplest system. Its Hamiltonian and time-independent Schrödinger equation are

$$
\hat H=-\frac{\hbar^2}{2m}\frac{\mathrm{d}^2}{\mathrm{d}x^2},\qquad-\frac{\hbar^2}{2m}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2}=E\psi .
$$
The general solution is

$$
\psi=A\,\mathrm{e}^{\mathrm{i}kx}+B\,\mathrm{e}^{-\mathrm{i}kx}\quad(\text{or }C\cos kx+D\sin kx),\qquad k=\Big(\frac{2mE}{\hbar^2}\Big)^{1/2}\ge0,
$$
where $k$ is called the (angular) wave number and the coefficients are fixed by the initial conditions. Acting with the momentum operator $\hat p_x=-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$, we find $\hat p_x\psi=k\hbar\psi$ when $B=0$ and $\hat p_x\psi=-k\hbar\psi$ when $A=0$. The two components of the general solution are therefore momentum eigenstates of equal magnitude and opposite direction, and $A$ and $B$ reflect the direction of motion. From $p=k\hbar$ it follows that $\lambda=2\pi/k=h/p$, the de Broglie relation.

Since $\hat p_x$ commutes with $\hat H=\hat p_x^2/2m$, the two have common eigenfunctions ([Theorem 1.3.3](/6.2.1#thm-1.3.3)), so the physically more transparent momentum eigenstates can serve as the stationary states of a free particle: momentum and kinetic energy can be measured precisely at the same time. The momentum eigenvalues are continuous and the eigenfunctions are normalized to the **Dirac delta function**, $\langle p\vert p'\rangle=\delta(p-p')$:

$$
\psi_p(x)=\langle x\vert p\rangle=\frac{1}{\sqrt{2\pi\hbar}}\,\mathrm{e}^{\mathrm{i}px/\hbar},\qquad E=\frac{p^2}{2m}=\frac{k^2\hbar^2}{2m}.
$$
$\lvert\psi_p\rvert^2$ is the same everywhere: a particle of perfectly definite momentum has a completely uncertain position, in agreement with the uncertainty relation. The state with $p=0$ is a constant: the particle is at rest and uniformly distributed over the whole line. The energy of a free particle is continuous, not quantized. When does quantization arise? The next section shows that it does when the particle is bound.

## 2.2. The Particle in a One-Dimensional Box

### 2.2.1. The Model and Its Solution

The particle in a one-dimensional box, that is, the **infinite square well**, is confined by infinitely high barriers to a region of length $L$:

$$
V(x)=\begin{cases}0,&0\le x\le L,\\ \infty,&x<0\text{ or }x>L.\end{cases}
$$
The particle cannot enter the region outside the well, so $\psi=0$ there; inside the well it is a free particle, $\psi=C\cos kx+D\sin kx$. The wave function is continuous at the boundaries: $\psi(0)=C=0$ and $\psi(L)=D\sin kL=0$, so $k=n\pi/L$. Normalization, $D^2\int_0^L\sin^2(n\pi x/L)\,\mathrm{d}x=D^2L/2=1$, then gives

$$
\psi_n(x)=\sqrt{\frac2L}\sin\frac{n\pi x}{L},\qquad E_n=\frac{\hbar^2k^2}{2m}=\frac{n^2h^2}{8mL^2},\qquad n=1,2,\dots
\tag{2.1}
$$
where $n$ is the quantum number labeling the states. Energy quantization comes from the boundary conditions imposed in solving the Schrödinger equation: a wave confined to a finite region can only be a standing wave. (The version with the origin at the center of the well, and numerical solution, are treated in [5.5.3 Section 3.2](/5.5.3#sec-3.2).)

![Eigenfunctions (left, dots mark nodes) and probability densities (right) of a particle in a one-dimensional box for n = 1–4, each drawn at its own energy level. In low-energy states the particle concentrates in the middle of the box; in high-energy states the distribution tends to uniformity](./plots/box-wavefunctions.py)

### 2.2.2. Nodes

A point where the wave function passes through zero is called a node. $\psi_n$ has $n-1$ nodes inside the box. The more nodes, the greater the curvature of the wave function, the larger the kinetic energy, and the higher the energy of the system. This rule (the node theorem) holds generally for one-dimensional bound states: the $n$th eigenfunction in order of energy has exactly $n-1$ nodes. It is obeyed by the harmonic oscillator (Section 2.4), the radial functions of atomic orbitals ([6.2.4](/6.2.4)), and π molecular orbitals ([6.2.12](/6.2.12)).

The eigenfunctions of the particle in a box are not eigenfunctions of momentum: $\sin(n\pi x/L)=(\mathrm{e}^{\mathrm{i}n\pi x/L}-\mathrm{e}^{-\mathrm{i}n\pi x/L})/2\mathrm{i}$ is an equal superposition of two traveling waves with momenta $\pm n\pi\hbar/L$, reflected back and forth between the walls. Hence $\langle p_x\rangle=0$, whereas $\langle p_x^2\rangle=(n\pi\hbar/L)^2=2mE_n$.

### 2.2.3. Zero-Point Energy and the Correspondence Principle

From (2.1):

- $n$ cannot be 0, since $\psi=0$ would mean the particle is found nowhere. The energy therefore has a minimum $E_1=h^2/8mL^2>0$, the **zero-point energy**, a purely quantum effect. It is related to the uncertainty relation: a particle confined to a region $\Delta x\le L$ cannot have $\Delta p_x=0$; since $\langle p_x\rangle=0$, $\langle p_x^2\rangle=(\Delta p_x)^2>0$ and the kinetic energy must be positive.
- The level spacing is $E_{n+1}-E_n=(2n+1)h^2/8mL^2$. For macroscopic systems, with $h$ tiny and $m$ and $L$ large, both the zero-point energy and the spacing tend to zero, the energy becomes continuous, and classical mechanics is recovered.
- In states of low quantum number the particle concentrates in the middle of the box; as the quantum number grows, the probability density oscillates more rapidly and on average tends to the uniform distribution of a classical particle. Classical behavior gradually emerges as the quantum number increases: this is the **correspondence principle**.

### 2.2.4. Chemical Application: Conjugated Molecules

The π electrons of a conjugated polyene are delocalized along the carbon chain and can be roughly regarded as free electrons in a one-dimensional box (the free-electron molecular orbital model). A polyene with $N$ π electrons ($N$ even) has, by the Pauli principle, two electrons in each level, so the highest occupied level is $n=N/2$ and the lowest-energy absorption corresponds to $N/2\to N/2+1$:

$$
\Delta E=\frac{h^2}{8m_{\mathrm{e}}L^2}\Big[\Big(\frac N2+1\Big)^2-\Big(\frac N2\Big)^2\Big]=\frac{h^2(N+1)}{8m_{\mathrm{e}}L^2}.
$$

**Example 2.2.1** For butadiene, $N=4$. Taking the box length $L=578\,\mathrm{pm}$ (three C–C bond lengths plus half a bond length at each end) gives $\lambda=hc/\Delta E=8m_{\mathrm{e}}cL^2/h(N+1)\approx220\,\mathrm{nm}$, close to the experimental $217\,\mathrm{nm}$. The model accounts for the trend that longer conjugated chains absorb at longer wavelengths; quantitatively it ignores bond-length alternation and electron–electron interaction, and the errors for long polyenes are large. A Hückel treatment is given in [6.2.12](/6.2.12).

Whether this absorption is allowed depends on the selection rules of the transition: [6.2.3](/6.2.3) proves that a charged particle in a box can only jump between levels with $n$ of opposite parity (one odd, one even), and $N/2\to N/2+1$ satisfies exactly this condition.

## 2.3. The Particle in a Three-Dimensional Box

The particle is confined to a rectangular box $0\le x\le L_x$, $0\le y\le L_y$, $0\le z\le L_z$, with $\psi=0$ outside. Inside,

$$
-\frac{\hbar^2}{2m}\Big(\frac{\partial^2}{\partial x^2}+\frac{\partial^2}{\partial y^2}+\frac{\partial^2}{\partial z^2}\Big)\Psi=E\Psi .
$$
We use **separation of variables**, setting $\Psi=\psi_x(x)\psi_y(y)\psi_z(z)$, substituting, and dividing by $\Psi$. The three terms on the left depend only on $x$, $y$, and $z$, respectively; their sum is a constant, so each must itself be constant, $E=E_x+E_y+E_z$, and the equation separates into three independent one-dimensional boxes. Hence

$$
\Psi_{n_xn_yn_z}=\sqrt{\frac{8}{L_xL_yL_z}}\sin\frac{n_x\pi x}{L_x}\sin\frac{n_y\pi y}{L_y}\sin\frac{n_z\pi z}{L_z},\qquad E_{n_xn_yn_z}=\frac{h^2}{8m}\Big(\frac{n_x^2}{L_x^2}+\frac{n_y^2}{L_y^2}+\frac{n_z^2}{L_z^2}\Big),
$$
where $n_x,n_y,n_z=1,2,\dots$ are called translational quantum numbers. The three-dimensional box also has a zero-point energy, which is negligible for a macroscopic container. This spectrum is the starting point for calculating the translational partition function of a gas ([6.3.11 Section 11.2](/6.3.11#sec-11.2)).

In a cubic box ($L_x=L_y=L_z=L$), $E=\frac{h^2}{8mL^2}(n_x^2+n_y^2+n_z^2)$, and different states may have the same energy, for example $E_{211}=E_{121}=E_{112}=6h^2/8mL^2$: this level has a threefold **degeneracy** (its degeneracy is 3). Degeneracy usually originates in symmetry: the three directions of a cube are equivalent, and exchanging quantum numbers does not change the energy. Stretching the box along one direction lowers the symmetry and lifts the degeneracy. There are also a few "accidental degeneracies" unrelated to geometric symmetry; for example, $(5,1,1)$ and $(3,3,3)$ both have $n_x^2+n_y^2+n_z^2=27$.

![Energy levels and degeneracies g of a particle in a cubic box (in units of h²/8mL²); each short line represents a state, with the quantum number combinations listed on the right](./plots/cubic-box-levels.py)

## 2.4. The Harmonic Oscillator

### 2.4.1. The Model and Reduced Mass

A particle of mass $\mu$ subject to a Hookean force $F=-k_{\mathrm{f}}(x-x_0)$ has potential energy $V=\frac12k_{\mathrm{f}}(x-x_0)^2$, where $k_{\mathrm{f}}$ is the force constant. Taking the equilibrium position as the origin, the stationary-state equation is

$$
\Big[-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2}+\frac12k_{\mathrm{f}}x^2\Big]\psi=E\psi .
\tag{2.2}
$$
Vibrations in molecules and solids can all be approximated near equilibrium as harmonic oscillators. Take a diatomic molecule, in which two atoms $m_1$ and $m_2$ are joined by a "spring" of force constant $k_{\mathrm{f}}$:

$$
\hat H=-\frac{\hbar^2}{2m_1}\frac{\partial^2}{\partial x_1^2}-\frac{\hbar^2}{2m_2}\frac{\partial^2}{\partial x_2^2}+\frac12k_{\mathrm{f}}(x_1-x_2-x_0)^2 .
$$
As in the classical two-body problem ([5.1.4 Section 4.11](/5.1.4#sec-4.11)), we introduce the total mass $M=m_1+m_2$, the **reduced mass** $\mu=m_1m_2/(m_1+m_2)$, the center-of-mass coordinate $X=(m_1x_1+m_2x_2)/M$, and the relative coordinate $x=x_1-x_2$. The Hamiltonian then splits into two parts:

$$
\hat H=\underbrace{-\frac{\hbar^2}{2M}\frac{\partial^2}{\partial X^2}}_{\hat H_M}\;\underbrace{-\frac{\hbar^2}{2\mu}\frac{\partial^2}{\partial x^2}+\frac12k_{\mathrm{f}}(x-x_0)^2}_{\hat H_\mu},
$$
where $\hat H_M$ is the free translation of the center of mass, of mass $M$, and $\hat H_\mu$ is a harmonic oscillator of mass $\mu$. If $m_1\gg m_2$, then $\mu\approx m_2$: the vibration of HCl is essentially the motion of the H atom relative to Cl. The vibrations of polyatomic molecules can be decomposed into a set of independent one-dimensional harmonic oscillators by means of **normal modes** ([6.2.16](/6.2.16)).

### 2.4.2. The Ladder-Operator Method

Equation (2.2) can be solved directly by power series ([5.5.3 Section 3.4](/5.5.3#sec-3.4)). Here we present an algebraic method that uses only commutation relations and applies equally to problems such as angular momentum. Let

$$
\omega=\Big(\frac{k_{\mathrm{f}}}{\mu}\Big)^{1/2},\qquad y=\Big(\frac{\mu\omega}{\hbar}\Big)^{1/2}x,
$$
so that (2.2) becomes $\frac12\hbar\omega\big(-\frac{\mathrm{d}^2}{\mathrm{d}y^2}+y^2\big)\psi=E\psi$.

**Definition 2.4.1 (Ladder Operators)** The operators

$$
\hat a=\frac{1}{\sqrt2}\Big(y+\frac{\mathrm{d}}{\mathrm{d}y}\Big)=\frac{1}{\sqrt{2\hbar\mu\omega}}(\mu\omega\hat x+\mathrm{i}\hat p_x),\qquad\hat a^\dagger=\frac{1}{\sqrt2}\Big(y-\frac{\mathrm{d}}{\mathrm{d}y}\Big)=\frac{1}{\sqrt{2\hbar\mu\omega}}(\mu\omega\hat x-\mathrm{i}\hat p_x)
$$
are called the lowering (annihilation) operator and the raising (creation) operator, respectively; together they are the **ladder operators**.

$\hat a$ and $\hat a^\dagger$ are Hermitian conjugates of each other, and neither is itself Hermitian. From $[\hat x,\hat p_x]=\mathrm{i}\hbar$ one obtains

$$
[\hat a,\hat a^\dagger]=1,\qquad\hat H=\hbar\omega\Big(\hat a^\dagger\hat a+\frac12\Big)=\hbar\omega\Big(\hat a\hat a^\dagger-\frac12\Big).
$$
Let $\hat H\psi_E=E\psi_E$. Using the commutation relation,

$$
\hat H(\hat a\psi_E)=\hbar\omega\Big(\hat a\hat a^\dagger\hat a-\hat a+\frac12\hat a\Big)\psi_E=\hat a(\hat H-\hbar\omega)\psi_E=(E-\hbar\omega)\,\hat a\psi_E,
$$
and similarly $\hat H(\hat a^\dagger\psi_E)=(E+\hbar\omega)\,\hat a^\dagger\psi_E$. Each application of $\hat a$ thus lowers the energy by $\hbar\omega$, and each application of $\hat a^\dagger$ raises it by $\hbar\omega$: the energy levels form an equally spaced ladder.

The energy is bounded from below: $\langle\hat H\rangle=\hbar\omega(\langle\hat a\psi\vert\hat a\psi\rangle+\frac12)\ge\frac12\hbar\omega$. The ladder therefore has a lowest rung $\psi_0$ that cannot be lowered further, so it must satisfy

$$
\hat a\psi_0=0\quad\Longrightarrow\quad\hat H\psi_0=\hbar\omega\Big(\hat a^\dagger\hat a+\frac12\Big)\psi_0=\frac12\hbar\omega\,\psi_0 .
$$
Repeated application of $\hat a^\dagger$ to $\psi_0$ generates all the energy levels

$$
E_v=\Big(v+\frac12\Big)\hbar\omega,\qquad v=0,1,2,\dots
\tag{2.3}
$$
where $v$ is the vibrational quantum number (spectroscopic convention writes $v$; this wiki does not use $n$, to avoid confusion with other quantum numbers). The eigenfunctions also follow algebraically: $\hat a\psi_0=\frac{1}{\sqrt2}(y+\frac{\mathrm{d}}{\mathrm{d}y})\psi_0=0$ is a first-order equation whose solution is the Gaussian $\psi_0=N_0\mathrm{e}^{-y^2/2}$; successive application of the raising operator then gives

$$
\psi_1\propto\hat a^\dagger\psi_0\propto y\,\mathrm{e}^{-y^2/2},\qquad\psi_2\propto\hat a^\dagger\psi_1\propto(2y^2-1)\,\mathrm{e}^{-y^2/2},\qquad\dots
$$
In general,

$$
\psi_v(x)=N_vH_v(y)\,\mathrm{e}^{-y^2/2},\qquad N_v=\Big(\frac{1}{2^vv!}\Big)^{1/2}\Big(\frac{\mu\omega}{\pi\hbar}\Big)^{1/4},
$$
where $H_v(z)=(-1)^v\mathrm{e}^{z^2}\frac{\mathrm{d}^v}{\mathrm{d}z^v}\mathrm{e}^{-z^2}$ are the **Hermite polynomials** ($H_0=1$, $H_1=2z$, $H_2=4z^2-2$), one of the classical families of orthogonal polynomials. After normalization, the ladder operators act as

$$
\hat a\lvert v\rangle=\sqrt v\,\lvert v-1\rangle,\qquad\hat a^\dagger\lvert v\rangle=\sqrt{v+1}\,\lvert v+1\rangle,\qquad\hat a^\dagger\hat a\lvert v\rangle=v\lvert v\rangle .
$$

**Example 2.4.1** Use the ladder operators to calculate $\Delta x\,\Delta p_x$ in the state $\lvert v\rangle$. Inverting Definition 2.4.1,

$$
\hat x=\Big(\frac{\hbar}{2\mu\omega}\Big)^{1/2}(\hat a+\hat a^\dagger),\qquad\hat p_x=-\mathrm{i}\Big(\frac{\hbar\mu\omega}{2}\Big)^{1/2}(\hat a-\hat a^\dagger).
$$
Since $\hat a$ and $\hat a^\dagger$ change $v$, $\langle v\vert\hat x\vert v\rangle=\langle v\vert\hat p_x\vert v\rangle=0$; and $\langle v\vert(\hat a+\hat a^\dagger)^2\vert v\rangle=\langle v\vert\hat a\hat a^\dagger+\hat a^\dagger\hat a\vert v\rangle=2v+1$. Hence $\langle x^2\rangle=\frac{\hbar}{2\mu\omega}(2v+1)$, $\langle p_x^2\rangle=\frac{\hbar\mu\omega}{2}(2v+1)$, and

$$
\Delta x\,\Delta p_x=\Big(v+\frac12\Big)\hbar\ge\frac{\hbar}{2},
$$
with the lower bound attained exactly in the ground state: the Gaussian is a minimum-uncertainty state. We also obtain $\langle T\rangle=\langle V\rangle=\frac12E_v$.

### 2.4.3. Features of the Energy Levels and Eigenfunctions

![Eigenfunctions of the harmonic oscillator (left, drawn at their energy levels; the shading marks the parts in the classically forbidden region V > E) and the probability of finding the particle beyond the classical turning points as a function of v (right)](./plots/harmonic-oscillator.py)

- The energy is quantized and the levels are equally spaced, $E_{v+1}-E_v=\hbar\omega$. This is precisely the oscillator spectrum $nh\nu$ that Planck assumed to explain blackbody radiation, only with an added zero-point energy ([6.2.1 Section 1.1.1](/6.2.1#sec-1.1.1)).
- There is a **zero-point energy** $E_0=\frac12\hbar\omega$, again originating in the uncertainty relation (Example 2.4.1). It keeps molecules vibrating even at $0\,\mathrm{K}$ and is the source of isotope effects and zero-point vibrational corrections.
- The eigenfunctions satisfy the node theorem: $\psi_v$ has $v$ nodes, and is even for even $v$ and odd for odd $v$.
- At small $v$ the particle is most likely found near equilibrium, the opposite of a classical oscillator (which lingers longest near the turning points); as $v\to\infty$ the probability density tends to the classical distribution (correspondence principle).
- The particle has some probability of being found in the classically forbidden region $V>E$: classically this would mean negative kinetic energy, but quantum mechanics allows it, a manifestation of the **tunnel effect**. In the ground state this probability is $\operatorname{erfc}(1)\approx0.157$, and it decreases slowly as $v$ increases.
- In the macroscopic limit $\mu\to\infty$, $\omega\to0$ and both zero-point energy and level spacing vanish; the larger $k_{\mathrm{f}}$ (the stronger the binding), the larger the spacing; as $k_{\mathrm{f}}\to0$ the potential no longer binds the particle and quantization disappears.

The potential energy of real molecules deviates from a parabola at large amplitudes: the levels become more closely spaced as $v$ increases and finally become continuous at the dissociation energy. This is described by the **Morse potential** ([6.2.16](/6.2.16)).

## 2.5. The Rigid Rotor

### 2.5.1. Reduction of the Two-Body Problem

**Definition 2.5.1 (Rigid Rotor)** The model in which two point masses $m_1$ and $m_2$ move while keeping their separation $a$ fixed is called the **rigid rotor**; it is the simplest model of the rotation of a diatomic molecule.

The Hamiltonian of the two-body problem is

$$
\hat H=-\frac{\hbar^2}{2m_1}\nabla_1^2-\frac{\hbar^2}{2m_2}\nabla_2^2+V(\lvert\boldsymbol{r}_1-\boldsymbol{r}_2\rvert).
$$
As in Section 2.4.1, we introduce the center-of-mass coordinate $\boldsymbol{R}=(m_1\boldsymbol{r}_1+m_2\boldsymbol{r}_2)/M$ and the relative coordinate $\boldsymbol{r}=\boldsymbol{r}_1-\boldsymbol{r}_2$:

$$
\hat H=-\frac{\hbar^2}{2M}\nabla_{\boldsymbol{R}}^2-\frac{\hbar^2}{2\mu}\nabla_{\boldsymbol{r}}^2+V(r).
$$
Separating variables with $\Psi=\psi_{\mathrm{cm}}(\boldsymbol{R})\psi(\boldsymbol{r})$ gives the free translation of the center of mass, $-\frac{\hbar^2}{2M}\nabla_{\boldsymbol{R}}^2\psi_{\mathrm{cm}}=E_{\mathrm{cm}}\psi_{\mathrm{cm}}$, and the relative motion $-\frac{\hbar^2}{2\mu}\nabla_{\boldsymbol{r}}^2\psi=E\psi$, with $E_{\mathrm{tot}}=E_{\mathrm{cm}}+E$. For the rigid rotor $V=0$, but there is the constraint $r\equiv a$, so the relative motion is not free translation but rotation on a sphere of radius $a$. The same reduction turns the hydrogen atom in [6.2.4](/6.2.4) into a single particle of reduced mass $\mu$ moving in the Coulomb field of the nucleus.

### 2.5.2. Separation of Variables in Spherical Coordinates

In **spherical coordinates** ($x=r\sin\theta\cos\phi$, $y=r\sin\theta\sin\phi$, $z=r\cos\theta$; $0\le\theta\le\pi$, $0\le\phi<2\pi$; volume element $\mathrm{d}\tau=r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\phi$) the **Laplacian** is

$$
\nabla^2=\frac{1}{r}\frac{\partial^2}{\partial r^2}r+\frac{1}{r^2}\Lambda^2,\qquad\Lambda^2=\frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\sin\theta\frac{\partial}{\partial\theta}+\frac{1}{\sin^2\theta}\frac{\partial^2}{\partial\phi^2},
$$
where $\Lambda^2$ is its angular part, the Laplacian on the unit sphere (written $\Delta_S$ in [2.5.5](/2.5.5#sec-5.1)), also called the legendrian in the chemical literature. When $r\equiv a$, $\psi$ depends only on $\theta$ and $\phi$, the radial derivative term vanishes, and the equation becomes

$$
-\frac{\hbar^2}{2I}\Lambda^2\psi=E\psi,\qquad I=\mu a^2,
$$
where $I$ is the **moment of inertia**. (In mechanics the moment of inertia is written $J$; in molecular spectroscopy and chemistry $J$ is reserved for the rotational quantum number and the moment of inertia is written $I$, as throughout this course.)

Set $\psi(\theta,\phi)=\Theta(\theta)\Phi(\phi)$, substitute, and multiply both sides by $-2I\sin^2\theta/\hbar^2\Theta\Phi$. Rearranging gives

$$
\frac{\sin\theta}{\Theta}\frac{\mathrm{d}}{\mathrm{d}\theta}\Big(\sin\theta\frac{\mathrm{d}\Theta}{\mathrm{d}\theta}\Big)+\frac{2IE}{\hbar^2}\sin^2\theta=-\frac{1}{\Phi}\frac{\mathrm{d}^2\Phi}{\mathrm{d}\phi^2}.
$$
The left side depends only on $\theta$ and the right side only on $\phi$, so both equal the same constant, which we write $M_J^2$.

The $\phi$ equation $\Phi''=-M_J^2\Phi$ has solutions $\mathrm{e}^{\pm\mathrm{i}M_J\phi}$. The wave function must be single-valued, $\Phi(\phi+2\pi)=\Phi(\phi)$, so $\mathrm{e}^{2\pi\mathrm{i}M_J}=1$ and

$$
\Phi_{M_J}(\phi)=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{\mathrm{i}M_J\phi},\qquad M_J=0,\pm1,\pm2,\dots
$$
Both the real and imaginary parts of $\Phi$ vary with $\phi$, but the probability density $\lvert\Phi\rvert^2=1/2\pi$ is uniform.

Under the substitution $z=\cos\theta$, $P(z)=\Theta(\theta)$, the $\theta$ equation becomes the associated Legendre equation

$$
\frac{\mathrm{d}}{\mathrm{d}z}\Big[(1-z^2)\frac{\mathrm{d}P}{\mathrm{d}z}\Big]+\Big[\frac{2IE}{\hbar^2}-\frac{M_J^2}{1-z^2}\Big]P=0 .
$$
It has solutions bounded at $z=\pm1$ (the two poles) if and only if $2IE/\hbar^2=J(J+1)$, $J=0,1,2,\dots$, with $\lvert M_J\rvert\le J$; the solutions are the **associated Legendre functions** $P_J^{\lvert M_J\rvert}(z)$ ([2.5.5 Section 5.4.2](/2.5.5#sec-5.4.2)). Here quantization comes from the finiteness of the wave function.

### 2.5.3. Eigenfunctions and Energy Levels

The eigenfunctions of the rigid rotor are the **spherical harmonics**

$$
\psi_{JM_J}=Y_J^{M_J}(\theta,\phi)=\Theta_{JM_J}(\theta)\Phi_{M_J}(\phi),\qquad\Theta_{JM_J}=\Big[\frac{2J+1}{2}\,\frac{(J-\lvert M_J\rvert)!}{(J+\lvert M_J\rvert)!}\Big]^{1/2}P_J^{\lvert M_J\rvert}(\cos\theta)
$$
(phase factors follow different conventions, which do not affect physical results), which satisfy $\Lambda^2Y_J^{M_J}=-J(J+1)Y_J^{M_J}$. The energy levels are

$$
E_J=J(J+1)\frac{\hbar^2}{2I},\qquad J=0,1,2,\dots,\qquad M_J=J,J-1,\dots,-J .
\tag{2.4}
$$
$J$ is called the rotational quantum number.

![Energy levels, degeneracies, and spacings of adjacent levels of the rigid rotor (left); the probability densities |Y_J^M|² of the spherical harmonics drawn as polar surfaces (right), the vertical line being the z axis](./plots/rigid-rotor.py)

- The energy depends only on $J$, not on $M_J$: each level has a $(2J+1)$-fold **degeneracy**, corresponding to the $2J+1$ orientations of the angular momentum (Section 2.5.4).
- There is no zero-point energy: $E_0=0$, and the ground state $Y_0^0=1/\sqrt{4\pi}$ is a constant with no kinetic energy, much like a free particle with $p=0$. This does not contradict the uncertainty relation: the angle $\phi$ is completely uncertain while $L_z=0$ is completely definite; $\phi$ is a periodic variable with a bounded range, so $\Delta x\,\Delta p_x\ge\hbar/2$ cannot simply be applied.
- The spacing of adjacent levels is $E_{J+1}-E_J=2(J+1)\hbar^2/2I=(J+1)\hbar^2/I$, increasing linearly with $J$; the lines of the rotational spectrum are therefore approximately equally spaced ([6.2.15](/6.2.15); for an introduction see [5.5.5 Section 5.3.2](/5.5.5#sec-5.3.2)).
- For macroscopic bodies $I$ is very large and the spacing tends to zero, recovering classical continuous rotation.

### 2.5.4. Quantization of Angular Momentum

The energy of a classical rigid rotor is $E=L^2/2I$, where $\boldsymbol{L}$ is the **angular momentum**. Comparison with (2.4) shows that the magnitude of the angular momentum is quantized:

$$
\lvert\boldsymbol{L}\rvert=\sqrt{J(J+1)}\,\hbar .
$$
Indeed $\hat L^2=-\hbar^2\Lambda^2$, and the spherical harmonics are its eigenfunctions, $\hat L^2Y_J^{M_J}=J(J+1)\hbar^2Y_J^{M_J}$. From $\hat{\boldsymbol{L}}=\hat{\boldsymbol{r}}\times\hat{\boldsymbol{p}}$, the $z$ component is

$$
\hat L_z=\hat x\hat p_y-\hat y\hat p_x=-\mathrm{i}\hbar\Big(x\frac{\partial}{\partial y}-y\frac{\partial}{\partial x}\Big)=-\mathrm{i}\hbar\frac{\partial}{\partial\phi},
$$
so that $\hat L_zY_J^{M_J}=M_J\hbar\,Y_J^{M_J}$: the $z$ component of the angular momentum is also quantized and is determined by $M_J$.

$\hat L_x$, $\hat L_y$, and $\hat L_z$ do not commute pairwise ($[\hat L_x,\hat L_y]=\mathrm{i}\hbar\hat L_z$ and its cyclic permutations), but each commutes with $\hat L^2$. By [Theorem 1.3.3](/6.2.1#thm-1.3.3), only the magnitude of the angular momentum and one component can be determined at the same time; this direction is usually set by an external magnetic field and taken as the $z$ axis, so $M_J$ is also called the magnetic quantum number. In atoms the same quantum numbers are written $l$ and $m_l$, the **azimuthal quantum number** and the **magnetic quantum number** ([6.2.4](/6.2.4)).

This restriction on the components of angular momentum is **space quantization**: in the vector model, an angular momentum vector of length $\sqrt{J(J+1)}\hbar$ can take only $2J+1$ orientations, with the angle to the $z$ axis satisfying

$$
\cos\theta=\frac{M_J}{\sqrt{J(J+1)}},
$$
while the azimuth of the vector about the $z$ axis is undetermined, so that it can be pictured as spread over a cone. Since $\lvert M_J\rvert<\sqrt{J(J+1)}$, the angular momentum can never point exactly along the $z$ axis. In classical physics, by contrast, a component of angular momentum can vary continuously.

The probability density $\lvert Y_J^{M_J}\rvert^2$ of a spherical harmonic is independent of $\phi$. The larger $\lvert M_J\rvert$, the more the probability concentrates near the equatorial plane and the more the motion resembles classical rotation in the $xy$ plane, with the angular momentum vector closer to the $z$ axis. $Y_J^{M_J}$ has $J-\lvert M_J\rvert$ nodal surfaces in the $\theta$ direction (cones or the $xy$ plane); adding the $\lvert M_J\rvert$ nodal planes containing the $z$ axis in the real combinations $\cos M_J\phi$ and $\sin M_J\phi$ gives $J$ angular nodal surfaces in all. For example, the node of $Y_1^0\propto\cos\theta$ is the $xy$ plane, and $Y_1^{\pm1}\propto\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi}$ vanishes on the $z$ axis. When $J$ is large and $\lvert M_J\rvert=J$, the probability is concentrated in a narrow band near the equator, close to classical planar rotation (correspondence principle).

## Summary

| Model | Eigenfunctions | Energy levels | Key points |
|---|---|---|---|
| Free particle in 1D | $\psi_p=(2\pi\hbar)^{-1/2}\mathrm{e}^{\mathrm{i}px/\hbar}$ | $E=p^2/2m$, continuous | Momentum eigenstates, $\delta$-function normalization |
| Particle in a 1D box | $\sqrt{2/L}\sin(n\pi x/L)$ | $\dfrac{n^2h^2}{8mL^2}$, $n=1,2,\dots$ | Boundary conditions → quantization; $n-1$ nodes; zero-point energy; correspondence principle |
| Particle in a 3D box | product of three 1D solutions | $\dfrac{h^2}{8m}\Big(\dfrac{n_x^2}{L_x^2}+\dfrac{n_y^2}{L_y^2}+\dfrac{n_z^2}{L_z^2}\Big)$ | Separation of variables; degeneracy in a cube arises from symmetry |
| Harmonic oscillator | $N_vH_v(y)\mathrm{e}^{-y^2/2}$ | $(v+\frac12)\hbar\omega$, $\omega=\sqrt{k_{\mathrm{f}}/\mu}$ | Reduced mass; ladder operators $[\hat a,\hat a^\dagger]=1$; equal spacing; zero-point energy; tunneling |
| Rigid rotor | $Y_J^{M_J}(\theta,\phi)$ | $J(J+1)\dfrac{\hbar^2}{2I}$, $I=\mu a^2$ | $(2J+1)$-fold degeneracy; no zero-point energy; $\lvert\boldsymbol{L}\rvert=\sqrt{J(J+1)}\hbar$, $L_z=M_J\hbar$, space quantization |

Common features: confinement (boundary conditions, single-valuedness, finiteness) leads to quantization; energy increases with the number of nodes; there is a zero-point energy except for free rotation; and classical mechanics is recovered as quantum numbers grow or systems become macroscopic.

## Questions

1. A particle in a one-dimensional box is in the ground state. Find the probability of finding it in $0\le x\le L/4$ and compare with the classical uniform distribution.

   **Answer** $P=\frac2L\int_0^{L/4}\sin^2\frac{\pi x}{L}\,\mathrm{d}x=\frac14-\frac{1}{2\pi}\approx0.091$, smaller than the classical value $0.25$: in the ground state the particle concentrates in the middle of the box.

2. In a cubic box of side $L$, what is the degeneracy of the level with energy $14h^2/8mL^2$? How does this level split if the box is stretched along $z$ to $L_z=1.1L$?

   **Answer** $n_x^2+n_y^2+n_z^2=14$ is satisfied only by permutations of $\{1,2,3\}$, so the degeneracy is $3!=6$. After stretching, the energy $\frac{h^2}{8mL^2}\big(n_x^2+n_y^2+n_z^2/1.21\big)$ is unchanged only under interchange of $x$ and $y$, so the 6 states split into 3 doubly degenerate groups: for $n_z=1,2,3$ the energies are $13+1/1.21\approx13.83$, $10+4/1.21\approx13.31$, and $5+9/1.21\approx12.44$ (in units of $h^2/8mL^2$). Lowering the symmetry partially lifts the degeneracy.

3. The vibrational wavenumber of $\mathrm{H^{35}Cl}$ is $2991\,\mathrm{cm^{-1}}$ (harmonic approximation). Find the force constant $k_{\mathrm{f}}$ and the zero-point energy, and estimate the vibrational wavenumber of $\mathrm{D^{35}Cl}$. (Take the atomic masses to be $1.008$, $2.014$, and $34.97\,\mathrm{u}$.)

   **Answer** $\omega=2\pi c\tilde\nu$; $\mu(\mathrm{HCl})=\frac{1.008\times34.97}{35.98}\,\mathrm{u}=0.9797\,\mathrm{u}=1.627\times10^{-27}\,\mathrm{kg}$; $k_{\mathrm{f}}=\mu\omega^2=\mu(2\pi c\tilde\nu)^2=1.627\times10^{-27}\times(5.634\times10^{14}\,\mathrm{s^{-1}})^2\approx516\,\mathrm{N\,m^{-1}}$. The zero-point energy is $\frac12hc\tilde\nu=2.97\times10^{-20}\,\mathrm{J}$, that is, $17.9\,\mathrm{kJ\,mol^{-1}}$. The force constant is determined by the electronic structure and is unchanged by isotopic substitution, so $\tilde\nu\propto\mu^{-1/2}$: $\mu(\mathrm{DCl})=\frac{2.014\times34.97}{36.98}=1.904\,\mathrm{u}$ and $\tilde\nu(\mathrm{DCl})\approx2991\times(0.9797/1.904)^{1/2}\approx2145\,\mathrm{cm^{-1}}$ (experimentally about $2091\,\mathrm{cm^{-1}}$; the difference is due to anharmonicity, see [6.2.16](/6.2.16)).

4. Use the ladder operators to prove that $\langle v\vert\hat x\vert v'\rangle$ is nonzero only when $v'=v\pm1$. What does this imply for the infrared absorption of a harmonic oscillator?

   **Answer** $\hat x\propto\hat a+\hat a^\dagger$, and $\hat x\lvert v'\rangle\propto\sqrt{v'}\lvert v'-1\rangle+\sqrt{v'+1}\lvert v'+1\rangle$, whose inner product with $\langle v\rvert$ is nonzero only if $v=v'\pm1$. The dipole moment of a molecule is expanded linearly in $x$ about equilibrium, and the transition dipole moment is proportional to $\langle v\vert\hat x\vert v'\rangle$ ([6.2.3](/6.2.3)). A harmonic oscillator can therefore only undergo $\Delta v=\pm1$ transitions, and the dipole moment must change with the vibration. This is the origin of the selection rules of vibrational spectroscopy ([6.2.16](/6.2.16)).

5. Write down the three spherical harmonics with $J=1$, form three real functions from them, and explain their relation to the p orbitals.

   **Answer** $Y_1^0=\sqrt{3/4\pi}\cos\theta$ and $Y_1^{\pm1}=\mp\sqrt{3/8\pi}\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi}$ (Condon–Shortley phase). The combinations $\frac{1}{\sqrt2}(Y_1^{-1}-Y_1^1)=\sqrt{3/4\pi}\sin\theta\cos\phi\propto x/r$, $\frac{\mathrm{i}}{\sqrt2}(Y_1^{-1}+Y_1^1)=\sqrt{3/4\pi}\sin\theta\sin\phi\propto y/r$, and $Y_1^0\propto z/r$ are exactly the angular parts of the $\mathrm{p}_x$, $\mathrm{p}_y$, and $\mathrm{p}_z$ orbitals ([6.2.4](/6.2.4)). The real combinations are still eigenfunctions of $\hat L^2$ (linear combinations of the same $J$), but $\mathrm{p}_x$ and $\mathrm{p}_y$ are no longer eigenfunctions of $\hat L_z$.

6. The ground state of the rigid rotor has no zero-point energy, whereas the particle in a box and the harmonic oscillator do. Explain the difference from the point of view of boundary conditions.

   **Answer** In the particle in a box and the harmonic oscillator, the particle is confined to a finite region (by the walls or the well), and the wave function must decay to zero on both sides, so it must bend at least once and the kinetic energy is positive. The motion of a rigid rotor on a sphere has no boundary, and the periodicity condition admits the constant wave function $Y_0^0$, whose gradient and hence kinetic energy vanish. The $\Delta\phi$ in the uncertainty relation is at most bounded, so it cannot force $L_z$ to be uncertain.
