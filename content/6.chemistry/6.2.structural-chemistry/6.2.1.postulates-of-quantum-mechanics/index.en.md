---
title: Basic Concepts and Postulates of Quantum Mechanics
description: A brief review from blackbody radiation to matter waves; the statistical interpretation, normalization, and well-behavedness of wave functions; linear operators, three properties of Hermitian operators, operators and expectation values of observables, atomic units and the stability of the hydrogen atom, commutators and the Robertson uncertainty relation; Dirac notation and the completeness relation; the five postulates of quantum mechanics.
source_hash: 27cf53257947
---

Structural chemistry uses quantum mechanics to answer the basic questions of chemistry: why atoms are stable, why chemical bonds form, and why molecules have definite shapes and spectra. This chapter establishes that language. Section 1.1 briefly reviews the birth of quantum theory; the physics is treated in detail in [5.5.1](/5.5.1), [5.5.2](/5.5.2), and [5.5.4](/5.5.4) of quantum physics. Section 1.2 covers the wave function. Section 1.3 is the core of the chapter: it represents observables by operators, from which follow measurement, expectation values, and the uncertainty relations. Section 1.4 introduces the Dirac notation used throughout quantum chemistry, and Section 1.5 distills the preceding material into five postulates. Mathematically we need the **inner product space**, the **Hermitian operator**, and the **spectral theorem** of linear algebra ([2.1.12](/2.1.12), [2.1.13](/2.1.13)): the state space of quantum mechanics is an inner product space (usually infinite-dimensional), and observables are Hermitian operators on it. The next chapter, [6.2.2](/6.2.2), uses these tools to solve model problems of translation, vibration, and rotation, and [6.2.3](/6.2.3) treats approximation methods for problems that cannot be solved exactly.

## 1.1. The Birth of Quantum Mechanics

At the beginning of the twentieth century, classical mechanics, thermodynamics, and electromagnetism could explain almost all known phenomena, but two "clouds" remained: the "ultraviolet catastrophe" of blackbody radiation and the null result of the ether-drift experiments. The former led to quantum mechanics and the latter to special relativity. Between 1900 and 1924, a series of experiments was explained by postulating, one case at a time, that certain physical quantities must be quantized. This patchwork modification of classical mechanics is called the old quantum theory.

### 1.1.1. Blackbody Radiation and the Quantization of Energy

The spectral distribution of **black body** radiation does not depend on the material, so it poses a universal theoretical problem. Classical theory regards the electromagnetic field in a cavity as a collection of standing-wave oscillators; the number of oscillators with frequencies between $\nu$ and $\nu+\mathrm{d}\nu$ (counting both polarizations) is $8\pi L^3\nu^2\,\mathrm{d}\nu/c^3$. Assigning each oscillator the average energy $k_{\mathrm{B}}T$ required by the **equipartition theorem** gives the Rayleigh–Jeans formula

$$
\rho(\lambda,T)=\frac{8\pi k_{\mathrm{B}}T}{\lambda^4},
$$
which agrees with experiment at long wavelengths but diverges as $\lambda\to0$ (the ultraviolet catastrophe). Wien's empirical formula $\rho=a\lambda^{-5}\mathrm{e}^{-b/\lambda T}$, on the other hand, is correct only at short wavelengths.

In 1900 Planck assumed that the energy of an oscillator of frequency $\nu$ can only be an integer multiple of $h\nu$, $\varepsilon_n=nh\nu$ ($n=0,1,2,\dots$); this is the **energy quantum** hypothesis. The oscillators occupy these levels according to the **Boltzmann distribution**. Writing $\beta=1/k_{\mathrm{B}}T$ and the sum over states $S=\sum_n\mathrm{e}^{-\beta nh\nu}=(1-\mathrm{e}^{-\beta h\nu})^{-1}$, the average energy is

$$
\langle\varepsilon\rangle=\frac{\sum_n nh\nu\,\mathrm{e}^{-\beta nh\nu}}{S}=-\frac{\mathrm{d}\ln S}{\mathrm{d}\beta}=\frac{h\nu}{\mathrm{e}^{h\nu/k_{\mathrm{B}}T}-1}.
$$
The sum in the numerator looks awkward, but the trick of differentiating with respect to $\beta$ turns it into the derivative of a geometric series. Replacing $k_{\mathrm{B}}T$ by $\langle\varepsilon\rangle$ yields **Planck's law** of radiation,

$$
\rho(\lambda,T)=\frac{8\pi hc}{\lambda^5}\,\frac{1}{\mathrm{e}^{hc/\lambda k_{\mathrm{B}}T}-1}.
$$
A new hypothesis must remain compatible with the successful parts of the old theory. When $k_{\mathrm{B}}T\gg h\nu$, $\langle\varepsilon\rangle\approx k_{\mathrm{B}}T$ and Planck's law reduces to the Rayleigh–Jeans formula. As $\lambda\to0$, the 1 in the denominator can be neglected, giving Wien's formula with the constants $a=8\pi hc$ and $b=hc/k_{\mathrm{B}}$. The experimental laws and the classical derivation are discussed in [5.5.1 Section 1.1](/5.5.1#sec-1.1). In 1907 Einstein applied the same quantization of oscillators to the vibrations of atoms in a crystal, explaining the drop in the heat capacity of solids at low temperature; the resulting **Einstein function** appears in [6.3.11](/6.3.11#sec-11.6.1).

### 1.1.2. The Photoelectric Effect and Photons

In the classical picture of an electromagnetic wave, the kinetic energy of photoelectrons should increase with the light intensity. Experiment shows instead that only light of frequency above a threshold $\nu_0$ ejects electrons, that the maximum kinetic energy of the photoelectrons increases linearly with frequency, and that the intensity determines only the size of the photocurrent. In 1905 Einstein proposed that light consists of **photons**, with energy and momentum

$$
E=h\nu,\qquad p=\frac{h\nu}{c}=\frac{h}{\lambda}.
$$
An electron absorbs one photon, overcomes the work function $W_0$, and escapes, with $\tfrac12m_{\mathrm{e}}v_{\max}^2=h\nu-W_0$ (the **photoelectric equation**). **Compton scattering** further confirmed that photons carry momentum; see [5.5.1 Sections 1.2–1.4](/5.5.1#sec-1.2).

### 1.1.3. The Spectrum of the Hydrogen Atom and Bohr's Theory

The spectral lines of hydrogen obey Rydberg's empirical formula $1/\lambda=R_\infty(1/n^2-1/n'^2)$ ($n'>n$). In 1913 Bohr postulated that the electron can move only in certain discrete circular orbits without radiating (stationary states), that its orbital angular momentum is an integer multiple of $\hbar=h/2\pi$, $L=n\hbar$, and that a transition between two stationary states is accompanied by absorption or emission of a photon with $h\nu=\lvert E_i-E_j\rvert$. Force balance for circular motion together with angular momentum quantization gives

$$
r_n=\frac{4\pi\varepsilon_0\hbar^2}{m_{\mathrm{e}}e^2}\,n^2,\qquad E_n=-\frac{m_{\mathrm{e}}e^4}{8\varepsilon_0^2h^2}\,\frac{1}{n^2},
$$
from which the Rydberg formula follows and the **Rydberg constant** can be computed (the **Bohr model**; see [5.5.4 Section 4.1.3](/5.5.4#sec-4.1.3)). In 1916 Sommerfeld added the radial quantization condition $\oint p_r\,\mathrm{d}q_r=n_rh$, which admits elliptical orbits described by two quantum numbers $n$ and $l$, and used a relativistic correction to compute the fine structure of the hydrogen spectrum. The agreement with experiment was to a considerable degree fortuitous; the correct explanation had to await the Dirac equation ([6.2.6](/6.2.6)). The old quantum theory could not handle many-electron atoms, nor could it say why quantities must be quantized.

### 1.1.4. Wave–Particle Duality

Interference and diffraction show that light is a wave, while the photoelectric effect and Compton scattering show that it consists of particles. Planck's constant $h$ connects the particle quantities ($E$, $p$) with the wave quantities ($\nu$, $\lambda$) through $E=h\nu$ and $p=h/\lambda$; this is **wave–particle duality**. In 1924 de Broglie proposed that material particles likewise have wave properties,

$$
\lambda=\frac{h}{p}=\frac{h}{mv}
$$
(**matter waves**), which electron diffraction experiments confirmed in 1927 ([5.5.2 Section 2.1](/5.5.2#sec-2.1)). Matter waves reveal the essence of quantization: a wave confined to a finite region can only take discrete standing-wave patterns, so quantization arises from the wave nature of microscopic particles.

**Example 1.1.1** The electron in a hydrogen atom moves at about $2.19\times10^6\,\mathrm{m\,s^{-1}}$. Its **de Broglie wavelength** $\lambda=h/m_{\mathrm{e}}v=3.32\times10^{-10}\,\mathrm{m}$ is even larger than the **Bohr radius** $a_0=5.29\times10^{-11}\,\mathrm{m}$, so quantum effects cannot be neglected. A table-tennis ball ($2.7\,\mathrm{g}$) moving at $20\,\mathrm{m\,s^{-1}}$ has a wavelength of $1.2\times10^{-32}\,\mathrm{m}$, far smaller than the ball itself, so quantum effects in macroscopic objects can be ignored entirely.

## 1.2. The Wave Function

### 1.2.1. The Wave Function and Its Statistical Interpretation

The matter wave that describes the state of a system is called its **wave function** and is denoted $\Psi(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots,t)$; its arguments are the coordinates of all particles and the time. When the potential energy does not depend explicitly on time, a time-independent stationary-state wave function $\psi(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots)$ can be separated off (Section 1.5.4).

In 1926 Born proposed that if a particle has wave function $\psi$, the probability of finding it in the volume element $\mathrm{d}\tau$ at $\boldsymbol{r}$ is proportional to $\lvert\psi(\boldsymbol{r})\rvert^2\,\mathrm{d}\tau$; $\lvert\psi\rvert^2$ is called the probability density (the **Born interpretation**). For a many-particle system, the joint probability that particle 1 is at $\boldsymbol{r}_1$, particle 2 at $\boldsymbol{r}_2$, and so on, is proportional to

$$
\lvert\psi(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots)\rvert^2\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2\cdots .
$$
A wave function therefore carries dimensions that depend on the number of particles and on the representation used: in the position representation, a single-particle wave function has dimension $\mathsf{L}^{-3/2}$.

The wave function itself is a probability amplitude with no direct physical meaning, but its phase does matter: when two wave functions are superposed, the phase decides whether the interference is constructive or destructive, and both the ordering of orbital energies and the interactions between orbitals (bonding and antibonding, [6.2.7](/6.2.7)) are determined by phase.

### 1.2.2. Normalization

The probability of finding the particle somewhere in space is 1, so we may require

$$
\int\lvert\psi\rvert^2\,\mathrm{d}\tau=1,
$$
the normalization condition; for a many-particle system the integral runs over the coordinates of all particles. A $\psi$ obtained by solving the Schrödinger equation is generally not normalized; we simply multiply it by the normalization constant

$$
N=\Big(\int\lvert\psi\rvert^2\,\mathrm{d}\tau\Big)^{-1/2}.
$$
Taking $N$ to be a positive real number is only a choice: multiplying by any phase factor $\mathrm{e}^{\mathrm{i}\alpha}$ changes no observable. Normalization is not a condition a wave function must satisfy (the plane wave of a free particle cannot be normalized, see [6.2.2](/6.2.2)), but wave functions are usually normalized so that $\lvert\psi\rvert^2$ can be read directly as a probability density.

### 1.2.3. The Schrödinger Equation

In 1926 Schrödinger proposed the equation that determines the wave function (the **Schrödinger equation**):

$$
\mathrm{i}\hbar\frac{\partial\Psi}{\partial t}=\Big[-\sum_j\frac{\hbar^2}{2m_j}\nabla_j^2+V(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots,t)\Big]\Psi,
\tag{1.1}
$$
where $\nabla_j^2=\partial^2/\partial x_j^2+\partial^2/\partial y_j^2+\partial^2/\partial z_j^2$ is the **Laplacian** with respect to the coordinates of particle $j$, and the sum runs over all particles. When $V$ does not depend on time, **separation of variables** gives the **time-independent Schrödinger equation**

$$
\Big[-\sum_j\frac{\hbar^2}{2m_j}\nabla_j^2+V(\boldsymbol{r}_1,\boldsymbol{r}_2,\dots)\Big]\psi=E\psi,
\tag{1.2}
$$
where the two terms in brackets correspond to the kinetic and potential energies and $E$ is the total energy (Section 1.3.3). The Schrödinger equation is a postulate of quantum mechanics: it cannot be derived from more basic principles, but we can check that it is compatible with the de Broglie relation. For a one-dimensional free particle ($V=0$), the equation $-\frac{\hbar^2}{2m}\psi''=E\psi$ has the solution $\psi=\sin(2\pi x/\lambda)$; substitution gives $E=h^2/2m\lambda^2$, and comparison with $E=p^2/2m$ yields $p=h/\lambda$.

### 1.2.4. Well-Behaved Wave Functions

The statistical interpretation and the form of the Schrödinger equation imply that an acceptable (well-behaved) wave function satisfies the following conditions:

| Condition | Meaning | Origin |
|---|---|---|
| Finite (square-integrable) | It may not be infinite over a finite region; divergence at a single point is allowed as long as $\int\lvert\psi\rvert^2\,\mathrm{d}\tau$ is finite | Probabilities are finite |
| Single-valued | It has only one value at each point in space | The probability density is unique |
| Continuous | $\psi$ is continuous and its first derivative exists | The equation contains second derivatives |
| Continuous first derivative | The second derivative exists | As above; may fail where the potential jumps to infinity (such as the walls of a box), as long as the sum of kinetic and potential energy is defined |

These conditions are the origin of the quantization of bound-state energies: in [6.2.2](/6.2.2) the energy levels of a particle in a box follow from continuity at the boundaries, and the quantization of angular momentum of a rigid rotor follows from single-valuedness and finiteness.

## 1.3. Operators and Observables

### 1.3.1. Linear Operators and Eigenvalue Equations

**Definition 1.3.1** An operation $\hat\Omega u=v$ that turns one function $u(x)$ into another function $v(x)$ is called an **operator**. If for every constant $a$ and all functions $f$ and $g$

$$
\hat\Omega(af)=a\hat\Omega f,\qquad\hat\Omega(f+g)=\hat\Omega f+\hat\Omega g,
$$
then $\hat\Omega$ is called a **linear operator**.

Both $\mathrm{d}/\mathrm{d}x$ and multiplication by a function $V(x)$ are linear operators; taking the square root is not. All operators in quantum mechanics are linear operators, that is, **linear transformations** on a function space, which guarantees that a superposition of wave functions is again an allowed state (the **superposition principle of quantum states**).

**Definition 1.3.2** If an operator acting on a function $\omega$ gives a constant multiple of $\omega$,

$$
\hat\Omega\omega=\lambda\omega,
$$
then $\omega$ is called an **eigenfunction** of $\hat\Omega$ (representing an eigenstate) and $\lambda$ the corresponding **eigenvalue**; the equation is the eigenvalue equation of $\hat\Omega$.

For example, $\mathrm{e}^{ax}$ is an eigenfunction of $\mathrm{d}/\mathrm{d}x$ with eigenvalue $a$, while $\mathrm{e}^{ax^2}$ is not. The time-independent Schrödinger equation (1.2) is the eigenvalue equation of the energy operator.

### 1.3.2. Hermitian Operators

**Definition 1.3.3** An operator $\hat\Omega$ is called a **Hermitian operator** if for any two (well-behaved) functions $f_m$ and $f_n$

$$
\int f_m^*\,\hat\Omega f_n\,\mathrm{d}\tau=\int(\hat\Omega f_m)^*f_n\,\mathrm{d}\tau=\Big(\int f_n^*\,\hat\Omega f_m\,\mathrm{d}\tau\Big)^*,
$$
where $^*$ denotes complex conjugation.

In terms of the inner product of square-integrable functions, $\langle f,g\rangle=\int f^*g\,\mathrm{d}\tau$, this reads $\langle f,\hat\Omega g\rangle=\langle\hat\Omega f,g\rangle$: this is exactly what it means to be a **Hermitian operator** on this inner product space in the sense of linear algebra ([2.1.13](/2.1.13)), and the three properties below generalize those of Hermitian matrices to function spaces.

The integral $S_{mn}=\int f_m^*f_n\,\mathrm{d}\tau$ is called the overlap integral of $f_m$ and $f_n$. Two functions are orthogonal when $S_{mn}=0$; a set of functions satisfying $S_{mn}=\delta_{mn}$ (the Kronecker delta) is orthonormal.

**Theorem 1.3.1 (Properties of Hermitian Operators)** Let $\hat\Omega$ be a Hermitian operator. Then

1. its eigenvalues are all real;
2. eigenfunctions belonging to different eigenvalues are orthogonal;
3. its eigenfunctions form a complete set: any (well-behaved) function $g$ can be expanded as a linear combination $g=\sum_ic_i\omega_i$ of eigenfunctions, where $\hat\Omega\omega_i=\lambda_i\omega_i$.

**Proof** (1) Let $\hat\Omega\omega=\lambda\omega$. On the one hand, $\int\omega^*\hat\Omega\omega\,\mathrm{d}\tau=\lambda\int\omega^*\omega\,\mathrm{d}\tau$; on the other hand, by Hermiticity it equals $\int(\hat\Omega\omega)^*\omega\,\mathrm{d}\tau=\lambda^*\int\omega^*\omega\,\mathrm{d}\tau$. Since $\int\lvert\omega\rvert^2\,\mathrm{d}\tau>0$, we have $\lambda=\lambda^*$.

(2) Let $\hat\Omega\omega_1=\lambda_1\omega_1$ and $\hat\Omega\omega_2=\lambda_2\omega_2$ with $\lambda_1\ne\lambda_2$. Similarly, $\int\omega_1^*\hat\Omega\omega_2\,\mathrm{d}\tau$ equals $\lambda_2\int\omega_1^*\omega_2\,\mathrm{d}\tau$ on the one hand and $\int(\hat\Omega\omega_1)^*\omega_2\,\mathrm{d}\tau=\lambda_1\int\omega_1^*\omega_2\,\mathrm{d}\tau$ on the other (using (1), $\lambda_1$ is real). Subtracting gives $(\lambda_2-\lambda_1)\int\omega_1^*\omega_2\,\mathrm{d}\tau=0$, so $\int\omega_1^*\omega_2\,\mathrm{d}\tau=0$.

(3) In a finite-dimensional space this is the **spectral theorem** for Hermitian operators ([2.1.12](/2.1.12#sec-12.10)); the infinite-dimensional case requires functional analysis, and we accept it here as an assumption. $\square$

Several eigenfunctions with the same eigenvalue (the degenerate case) need not be orthogonal, but the Gram–Schmidt procedure can always recombine them into an orthonormal set within the subspace they span. We therefore always assume that the eigenfunctions form a complete orthonormal set. Completeness is the mathematical basis of the **superposition principle of quantum states**.

**Example 1.3.1** The line segment $g(x)=ax$ ($-L/2\le x\le L/2$) can be expanded in eigenfunctions of $\mathrm{d}^2/\mathrm{d}x^2$. Since $g$ is odd, only sine terms are needed:

$$
g(x)=\frac{aL}{\pi}\sum_{n=1}^\infty\frac{(-1)^{n+1}}{n}\sin\frac{2n\pi x}{L};
$$
this is a **Fourier series**.

### 1.3.3. Operators for Observables

In quantum mechanics each *observable* is represented by a Hermitian operator, and all these operators can be built from the position and momentum operators: write the classical expression for the observable as a function $\Omega=f(x,p_x)$ of coordinate and momentum, then replace $x$ and $p_x$ by operators,

$$
\text{classical: }\Omega=f(x,p_x)\quad\longrightarrow\quad\text{quantum: }\hat\Omega=f(\hat x,\hat p_x).
$$
In the position representation,

$$
\hat xg=x\cdot g,\qquad\hat p_xg=\frac{\hbar}{\mathrm{i}}\frac{\mathrm{d}g}{\mathrm{d}x}=-\mathrm{i}\hbar\frac{\mathrm{d}g}{\mathrm{d}x},
\tag{1.3}
$$
and these two forms are themselves postulates of quantum mechanics (Section 1.5.2). From them we obtain the most commonly used operators:

| Observable | Classical expression | Operator |
|---|---|---|
| Kinetic energy (3D) | $T=\dfrac{p^2}{2m}$ | $\hat T=-\dfrac{\hbar^2}{2m}\nabla^2$ |
| Potential energy | $V(\boldsymbol{r})$ | multiplication by $V(\boldsymbol{r})$ |
| Total energy | $T+V$ | $\hat H=\hat T+\hat V$ |
| Angular momentum | $\boldsymbol{L}=\boldsymbol{r}\times\boldsymbol{p}$ | $\hat L_z=-\mathrm{i}\hbar\Big(x\dfrac{\partial}{\partial y}-y\dfrac{\partial}{\partial x}\Big)$, etc. |

The total energy operator is the **Hamiltonian**, see [5.5.3](/5.5.3#sec-3.1.2). The time-dependent Schrödinger equation (1.1) can be written $\mathrm{i}\hbar\,\partial\Psi/\partial t=\hat H\Psi$, and the stationary-state equation (1.2) is simply $\hat H\psi=E\psi$.

**Example 1.3.2** The potential energy of an electron interacting with a nucleus of atomic number $Z$ is $V=-Ze^2/4\pi\varepsilon_0r$, and its operator is multiplication by this function. The complete Hamiltonian of the hydrogen atom (nucleus and electron) is

$$
\hat H=-\frac{\hbar^2}{2m_{\mathrm{e}}}\nabla_{\mathrm{e}}^2-\frac{\hbar^2}{2m_{\mathrm{p}}}\nabla_{\mathrm{p}}^2-\frac{e^2}{4\pi\varepsilon_0r},
$$
in which the nuclear kinetic energy term must not be omitted. Because the nucleus is much heavier than the electron, once it is clamped (the Born–Oppenheimer approximation, [6.2.7](/6.2.7)) the electronic Hamiltonian is $\hat H=-\frac{\hbar^2}{2m_{\mathrm{e}}}\nabla^2-\frac{e^2}{4\pi\varepsilon_0r}$.

### 1.3.4. Expectation Values and Measurement

**Definition 1.3.4** When a system is in the state $\psi$, the **expectation value** of the observable $\Omega$ is

$$
\langle\Omega\rangle=\frac{\int\psi^*\hat\Omega\psi\,\mathrm{d}\tau}{\int\psi^*\psi\,\mathrm{d}\tau},
$$
with the denominator equal to 1 if $\psi$ is normalized.

Quantum mechanics postulates that the average of measurements of an observable equals its expectation value. The "average" here does not mean repeated measurements on one and the same system, but one measurement on each of a large number of identical systems in the same state (an ensemble). The reason lies in the full statement of the measurement postulate (Section 1.5.3):

- expand $\psi$ in the orthonormal eigenfunctions of $\hat\Omega$, $\psi=\sum_ic_i\omega_i$ (completeness);
- a single measurement can only yield some eigenvalue $\lambda_i$, with probability $\lvert c_i\rvert^2$;
- after the measurement the system collapses into the eigenstate $\omega_i$ of the measured eigenvalue, so an immediately repeated measurement gives the same $\lambda_i$.

Substituting the expansion into the expectation value and using the orthonormality of the eigenfunctions,

$$
\langle\Omega\rangle=\sum_{i,j}c_i^*c_j\int\omega_i^*\hat\Omega\omega_j\,\mathrm{d}\tau=\sum_{i,j}c_i^*c_j\lambda_j\delta_{ij}=\sum_i\lvert c_i\rvert^2\lambda_i,
$$
the average of the eigenvalues weighted by the probabilities $\lvert c_i\rvert^2$, which is exactly the ensemble average. If $\psi$ is itself an eigenfunction of $\hat\Omega$, every measurement gives the same eigenvalue and $\langle\Omega\rangle=\lambda$.

**Example 1.3.3** A particle in a one-dimensional box ([6.2.2](/6.2.2); eigenfunctions $\psi_n=\sqrt{2/L}\sin(n\pi x/L)$, $E_n=n^2h^2/8mL^2$) is in the state $\psi(x)=C[\sin(\pi x/L)+\mathrm{i}\sin(2\pi x/L)]$. Find the probabilities of the energy values and the average energy.

Normalization: $\int_0^L\lvert\psi\rvert^2\,\mathrm{d}x=C^2(L/2+L/2)=C^2L=1$, so $C=1/\sqrt L$. Then $\psi=\frac{1}{\sqrt2}\psi_1+\frac{\mathrm{i}}{\sqrt2}\psi_2$, with expansion coefficients $c_1=1/\sqrt2$, $c_2=\mathrm{i}/\sqrt2$, and the rest zero (read off immediately from orthogonality). The probabilities of measuring $E_1=h^2/8mL^2$ and $E_2=h^2/2mL^2$ are each $\lvert c_1\rvert^2=\lvert c_2\rvert^2=1/2$, and the average energy is

$$
\langle E\rangle=\tfrac12E_1+\tfrac12E_2=\frac{5h^2}{16mL^2},
$$
the same result as direct evaluation of $\int_0^L\psi^*\hat H\psi\,\mathrm{d}x$. Note that both methods require normalization first.

### 1.3.5. Atomic Units and the Stability of the Hydrogen Atom

**Definition 1.3.5 (Atomic Units)** The system of units in which the reduced Planck constant $\hbar$, the elementary charge $e$, the electron mass $m_{\mathrm{e}}$, and $4\pi\varepsilon_0$ are all equal to 1 is called **atomic units**, abbreviated a.u.

In atomic units the kinetic and potential energy operators of the electron in hydrogen become $\hat T=-\tfrac12\nabla^2$ and $\hat V=-1/r$, and all constants disappear from the formulas. The units of length and energy derived from these four quantities are exactly the characteristic scales of the atom (values from CODATA 2022; $e$ is exact):

| Quantity | Atomic unit | SI value |
|---|---|---|
| Angular momentum | $\hbar$ | $1.054\,571\,8\times10^{-34}\,\mathrm{J\,s}$ |
| Charge | $e$ | $1.602\,176\,634\times10^{-19}\,\mathrm{C}$ |
| Mass | $m_{\mathrm{e}}$ | $9.109\,383\,7\times10^{-31}\,\mathrm{kg}$ |
| Permittivity | $4\pi\varepsilon_0$ | $1.112\,650\times10^{-10}\,\mathrm{F\,m^{-1}}$ |
| Length | Bohr radius $a_0=4\pi\varepsilon_0\hbar^2/m_{\mathrm{e}}e^2$ | $5.291\,772\times10^{-11}\,\mathrm{m}$ |
| Energy | Hartree energy $E_{\mathrm{h}}=\hbar^2/m_{\mathrm{e}}a_0^2$ | $4.359\,745\times10^{-18}\,\mathrm{J}=27.211\,39\,\mathrm{eV}$ |
| Time | $\hbar/E_{\mathrm{h}}$ | $2.418\,884\times10^{-17}\,\mathrm{s}$ |

With operators and expectation values we can give a qualitative answer to a basic chemical question: why is the hydrogen atom stable? Classically, the state of lowest energy is $p=0$, $r=0$, and the electron would fall into the nucleus. In quantum mechanics the ground-state energy is the minimum of $\langle E\rangle=\langle\hat T\rangle+\langle\hat V\rangle$:

- The potential energy is $\langle\hat V\rangle=-\langle r^{-1}\rangle$. Defining a mean radius $\bar R=\langle r^{-1}\rangle^{-1}$ gives $\langle\hat V\rangle=-1/\bar R$: the more concentrated the wave function, the lower the potential energy. With potential energy alone, the electron would again collapse onto the nucleus.
- The kinetic energy is $\langle\hat T\rangle=-\tfrac12\int\psi^*\nabla^2\psi\,\mathrm{d}\tau=\tfrac12\int\lvert\nabla\psi\rvert^2\,\mathrm{d}\tau$ (integration by parts, with vanishing boundary term), so $\langle\hat T\rangle\ge0$, and the steeper the wave function, the larger the kinetic energy. With kinetic energy alone, the electron would spread out to infinity.

Taking $\psi=(\pi\bar R^3)^{-1/2}\mathrm{e}^{-r/\bar R}$ as an example, one finds $\langle\hat T\rangle=1/2\bar R^2$, so

$$
\langle E\rangle(\bar R)=\frac{1}{2\bar R^2}-\frac{1}{\bar R},
$$
which has its minimum $-\tfrac12E_{\mathrm{h}}=-13.6\,\mathrm{eV}$ at $\bar R=1$ (that is, $a_0$), exactly the ground-state energy of hydrogen.

![Expectation energy of the hydrogen atom in atomic units as a function of the mean radius: the kinetic energy 1/(2R²) keeps the electron from falling into the nucleus, the potential energy −1/R keeps it from escaping, and their sum has its minimum −1/2 Eh at R = a₀](./plots/hydrogen-stability.py)

Thus the kinetic energy in quantum mechanics is the key to preventing the electron from collapsing onto the nucleus: atoms can exist stably, and so give rise to a rich chemical world, because kinetic and potential energy balance each other. This balance is closely tied to the uncertainty relations (Section 1.3.8): the smaller the region to which the electron is confined, the more uncertain its momentum and hence the larger its kinetic energy.

### 1.3.6. Commutators

When several operators act successively on a function, the result generally depends on the order. For example, $\hat x\hat p_x(x^2)=x\cdot(-2\mathrm{i}\hbar x)=-2\mathrm{i}\hbar x^2$, whereas $\hat p_x\hat x(x^2)=-\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}x^3=-3\mathrm{i}\hbar x^2$.

**Definition 1.3.6** The **commutator** of two operators is

$$
[\hat A,\hat B]=\hat A\hat B-\hat B\hat A.
$$
If $[\hat A,\hat B]=0$, then $\hat A$ and $\hat B$ are said to commute.

**Theorem 1.3.2** The position and momentum operators satisfy

$$
[\hat x,\hat p_x]=\mathrm{i}\hbar.
\tag{1.4}
$$

**Proof** For any function $f$,

$$
[\hat x,\hat p_x]f=x\Big(-\mathrm{i}\hbar\frac{\partial f}{\partial x}\Big)+\mathrm{i}\hbar\frac{\partial}{\partial x}(xf)=-\mathrm{i}\hbar x\frac{\partial f}{\partial x}+\mathrm{i}\hbar f+\mathrm{i}\hbar x\frac{\partial f}{\partial x}=\mathrm{i}\hbar f,
$$
and canceling $f$ gives the result. $\square$

Consequently $[\hat p_x,\hat x]=-\mathrm{i}\hbar$, while $[\hat y,\hat p_x]=[\hat z,\hat p_x]=0$. Equation (1.4) is one of the foundations of all quantum mechanics. Non-commuting operators correspond to the non-commutativity of matrix multiplication, and on this Heisenberg built the matrix formulation of quantum mechanics (Section 1.4).

### 1.3.7. Simultaneous Observables

When we label the states of a system by the eigenvalues (quantum numbers) of observables, a key question arises: with the eigenvalues of at most how many observables can a state be labeled simultaneously? For example, ignoring spin, the states of a hydrogen-like atom are labeled by the three quantum numbers $n$, $l$, and $m_l$ ([6.2.4](/6.2.4)). Why three?

**Theorem 1.3.3** Two observables $A$ and $B$ can simultaneously have definite values (both eigenvalues can be measured at once) if and only if their operators commute; commuting operators share a set of common eigenfunctions.

**Proof** (Non-degenerate case, "commuting ⇒ common eigenfunctions".) Let $[\hat A,\hat B]=0$ and $\hat A\psi=a\psi$. Then

$$
\hat A(\hat B\psi)=\hat B\hat A\psi=a(\hat B\psi),
$$
so $\hat B\psi$ is also an eigenfunction of $\hat A$ with eigenvalue $a$. If $a$ is non-degenerate, $\hat B\psi$ can only be a multiple of $\psi$, $\hat B\psi=b\psi$, so $\psi$ is also an eigenfunction of $\hat B$. If $a$ is degenerate, $\hat B$ maps the eigenspace of $a$ into itself, and diagonalizing $\hat B$ (which is Hermitian) in this finite-dimensional subspace again yields common eigenfunctions. Conversely, if $\hat A$ and $\hat B$ have a complete set of common eigenfunctions $\{\psi_k\}$, then $[\hat A,\hat B]\psi_k=(a_kb_k-b_ka_k)\psi_k=0$, and completeness gives $[\hat A,\hat B]=0$. $\square$

Observables that can simultaneously have definite values are called simultaneous observables; the largest set of mutually commuting observables determines how many quantum numbers are needed to label a state. A pair of observables that do not commute is called complementary, and the two cannot simultaneously have definite values. By Eq. (1.4), $x$ and $p_x$ are complementary, as are $y$ and $p_y$ and $z$ and $p_z$, while $x$ and $p_y$ commute. Classical mechanics can characterize the state of a system with arbitrarily many observables; quantum mechanics can use only a set of simultaneous ones.

### 1.3.8. Uncertainty Relations

Complementary observables cannot be measured precisely at the same time, but the precision of one can be sacrificed to improve that of the other. In 1927 Heisenberg proposed the **Heisenberg uncertainty relation** for position and momentum, $\Delta x\,\Delta p_x\ge\hbar/2$ ([Theorem 2.3.1 of 5.5.2](/5.5.2#thm-2.3.1)), and in 1929 Robertson gave the general form valid for any pair of observables. The uncertainty of an observable is measured by its root-mean-square deviation (standard deviation):

$$
\Delta A=\big\langle(\hat A-\langle A\rangle)^2\big\rangle^{1/2}=\big(\langle A^2\rangle-\langle A\rangle^2\big)^{1/2},
$$
where the second equality follows from $\langle(\hat A-\langle A\rangle)^2\rangle=\langle A^2\rangle-2\langle A\rangle^2+\langle A\rangle^2$.

**Theorem 1.3.4 (Robertson Uncertainty Relation)** For any normalized state and any two observables $A$ and $B$,

$$
\Delta A\,\Delta B\ge\frac12\big\lvert\langle[\hat A,\hat B]\rangle\big\rvert.
\tag{1.5}
$$

**Proof** The commutator of two Hermitian operators is anti-Hermitian and can be written $[\hat A,\hat B]=\mathrm{i}\hat C$ with $\hat C$ Hermitian (for example, $\hat C=\hbar$ when $A=x$ and $B=p_x$). Define the deviation operators $\delta\hat A=\hat A-\langle A\rangle$ and $\delta\hat B=\hat B-\langle B\rangle$, which are also Hermitian; expectation values are real constants and commute with every operator, so $[\delta\hat A,\delta\hat B]=[\hat A,\hat B]=\mathrm{i}\hat C$. For any real $\alpha$,

$$
I(\alpha)=\int\big\lvert(\alpha\,\delta\hat A-\mathrm{i}\,\delta\hat B)\psi\big\rvert^2\,\mathrm{d}\tau\ge0 .
$$
Using the Hermiticity of $\delta\hat A$ and $\delta\hat B$ to move the left factor to the right,

$$
I=\int\psi^*(\alpha\,\delta\hat A+\mathrm{i}\,\delta\hat B)(\alpha\,\delta\hat A-\mathrm{i}\,\delta\hat B)\psi\,\mathrm{d}\tau=\alpha^2\langle(\delta A)^2\rangle+\langle(\delta B)^2\rangle-\mathrm{i}\alpha\langle[\delta\hat A,\delta\hat B]\rangle=\alpha^2\langle(\delta A)^2\rangle+\langle(\delta B)^2\rangle+\alpha\langle C\rangle .
$$
This quadratic in $\alpha$ is non-negative for all real $\alpha$, so its discriminant is non-positive: $\langle C\rangle^2\le4\langle(\delta A)^2\rangle\langle(\delta B)^2\rangle=4(\Delta A)^2(\Delta B)^2$. Taking the square root and substituting $\langle C\rangle=\langle[\hat A,\hat B]\rangle/\mathrm{i}$ gives (1.5). $\square$

According to (1.5), when two operators commute the lower bound is zero and both can be measured precisely at the same time; when they do not commute the lower bound is positive, and if $A$ is measured precisely ($\Delta A=0$), $B$ is completely uncertain. For $x$ and $p_x$, $\lvert\langle[\hat x,\hat p_x]\rangle\rvert=\hbar$, which recovers $\Delta x\,\Delta p_x\ge\hbar/2$.

**Example 1.3.4** Verify that the ground state $\psi_1=\sqrt{2/L}\sin(\pi x/L)$ of a particle in a one-dimensional box satisfies the uncertainty relation. Evaluating each term:

$$
\langle x\rangle=\frac L2,\quad\langle x^2\rangle=\Big(\frac13-\frac{1}{2\pi^2}\Big)L^2,\quad\langle p_x\rangle=0,\quad\langle p_x^2\rangle=\frac{\pi^2\hbar^2}{L^2},
$$
so $\Delta x=L\big(\frac{1}{12}-\frac{1}{2\pi^2}\big)^{1/2}$, $\Delta p_x=\pi\hbar/L$, and

$$
\Delta x\,\Delta p_x=\hbar\Big(\frac{\pi^2}{12}-\frac12\Big)^{1/2}\approx0.568\,\hbar>\frac{\hbar}{2}.
$$
For the ground state $\psi_1(x)\psi_1(y)\psi_1(z)$ of a three-dimensional box, the integrals over $y$ and $z$ only contribute the normalization factor 1, so the result is the same.

The relation between energy and time is often written $\Delta E\,\Delta t\ge\hbar/2$, but it is not a special case of (1.5): in quantum mechanics time is a parameter, not an observable, and has no operator. Its meaning is that a state with lifetime $\tau$ has an energy uncertainty of order $\hbar/\tau$. An exponentially decaying state gives a Lorentzian line shape with full width at half maximum $\Gamma=\hbar/\tau$; this is the lifetime broadening of spectral lines ([6.2.15](/6.2.15)).

## 1.4. Dirac Notation

The formulas of quantum chemistry are full of integrals such as $\int f_m^*\hat\Omega f_n\,\mathrm{d}\tau$. The notation Dirac introduced writes them compactly and without reference to the particular coordinates (representation) used to express the wave functions.

**Definition 1.4.1 (Dirac Notation)** In **Dirac notation** (also called bra–ket notation):

- a ket $\lvert\psi\rangle$ represents an abstract state, a vector in the state space (a Hilbert space, that is, a complete **inner product space**), which may be pictured as a column vector;
- a bra $\langle\psi\rvert$ is the conjugate transpose of the corresponding ket, pictured as a row vector;
- the inner product $\langle\phi\vert\psi\rangle$ is the projection of $\lvert\psi\rangle$ onto $\lvert\phi\rangle$ and satisfies $\langle\phi\vert\psi\rangle=\langle\psi\vert\phi\rangle^*$;
- the matrix element $\langle m\vert\hat\Omega\vert n\rangle$ is the inner product of $\lvert m\rangle$ with $\hat\Omega\lvert n\rangle$.

A wave function consists of the components of a state in some representation. Choosing position as the representation, the eigenstates $\lvert x\rangle$ of the position operator play the role of "unit vectors in infinitely many dimensions",

$$
\psi(x)=\langle x\vert\psi\rangle,\qquad\psi^*(x)=\langle\psi\vert x\rangle;
$$
momentum can equally be chosen as the representation, $\psi(p_x)=\langle p_x\vert\psi\rangle$, which is the Fourier transform of $\psi(x)$.

### 1.4.1. The Completeness Relation and Inner Products

**Definition 1.4.2** A set of orthonormal eigenstates $\{\lvert n\rangle\}$ is complete if and only if

$$
\sum_n\lvert n\rangle\langle n\rvert=\hat 1,
$$
which is called the **completeness relation**; $\hat 1$ is the identity operator. For continuous eigenvalues the sum is replaced by an integral; for the position eigenstates, for example, $\int\lvert x\rangle\langle x\rvert\,\mathrm{d}x=\hat 1$.

Inserting the identity into an inner product turns the abstract inner product into an integral:

$$
\langle\phi\vert\psi\rangle=\langle\phi\vert\hat 1\vert\psi\rangle=\int\langle\phi\vert x\rangle\langle x\vert\psi\rangle\,\mathrm{d}x=\int\phi^*(x)\psi(x)\,\mathrm{d}x .
$$
The overlap integral is thus an inner product, $S_{mn}=\langle m\vert n\rangle$, and orthonormality is written $\langle m\vert n\rangle=\delta_{mn}$. Eigenstates of continuous eigenvalues cannot be normalized to 1; instead they are normalized to the **Dirac delta function**: $\langle x\vert x'\rangle=\delta(x-x')$ and $\langle p_x\vert p_x'\rangle=\delta(p_x-p_x')$. The delta function satisfies $\int\delta(x-x')f(x')\,\mathrm{d}x'=f(x)$.

Inserting the completeness relation also gives the expansion in eigenstates:

$$
\lvert\psi\rangle=\hat 1\lvert\psi\rangle=\sum_i\lvert\omega_i\rangle\langle\omega_i\vert\psi\rangle,
$$
and the expansion coefficients are the projections $c_i=\langle\omega_i\vert\psi\rangle$.

### 1.4.2. Matrix Representation of Operators

In the position representation, the matrix elements of the position and momentum operators are (a postulate, Section 1.5.2)

$$
\langle x\vert\hat x\vert x'\rangle=x\,\delta(x-x'),\qquad\langle x\vert\hat p_x\vert x'\rangle=-\mathrm{i}\hbar\frac{\mathrm{d}}{\mathrm{d}x}\delta(x-x').
$$
The operator and the state it acts on must be expressed in the same representation. Inserting the completeness relation twice,

$$
\langle x\vert\hat x\vert\psi\rangle=\iint\langle x\vert x'\rangle\langle x'\vert\hat x\vert x''\rangle\langle x''\vert\psi\rangle\,\mathrm{d}x'\,\mathrm{d}x''=x\,\psi(x),\qquad\langle x\vert\hat p_x\vert\psi\rangle=-\mathrm{i}\hbar\frac{\mathrm{d}\psi}{\mathrm{d}x},
$$
which is exactly Eq. (1.3). In the momentum representation the roles are reversed: $\langle p_x\vert\hat x\vert\psi\rangle=\mathrm{i}\hbar\,\mathrm{d}\psi(p_x)/\mathrm{d}p_x$ and $\langle p_x\vert\hat p_x\vert\psi\rangle=p_x\psi(p_x)$. The derivation uses the position representation of the momentum eigenstates, $\langle x\vert p_x\rangle=(2\pi\hbar)^{-1/2}\mathrm{e}^{\mathrm{i}p_xx/\hbar}$. Likewise, the matrix elements of any operator $\hat\Omega=f(\hat x,\hat p_x)$ are

$$
\Omega_{mn}=\langle m\vert\hat\Omega\vert n\rangle=\int f_m^*(x)\,f\Big(x,-\mathrm{i}\hbar\frac{\mathrm{d}}{\mathrm{d}x}\Big)f_n(x)\,\mathrm{d}x,
$$
so the integral $\int f_m^*\hat\Omega f_n\,\mathrm{d}\tau$ and the matrix element $\langle m\vert\hat\Omega\vert n\rangle$ are the same thing: once a basis is chosen, an operator is a matrix.

In the orthonormal eigenstates $\{\lvert\omega_i\rangle\}$ of the operator itself, the matrix elements are $\langle\omega_i\vert\hat\Omega\vert\omega_j\rangle=\omega_i\delta_{ij}$: the matrix is diagonal, and the operator can be written

$$
\hat\Omega=\sum_i\omega_i\lvert\omega_i\rangle\langle\omega_i\rvert,
$$
which is the spectral decomposition given by the **spectral theorem** (verify it by acting on $\lvert\omega_j\rangle$). The expectation value then reads

$$
\langle\psi\vert\hat\Omega\vert\psi\rangle=\sum_i\omega_i\langle\psi\vert\omega_i\rangle\langle\omega_i\vert\psi\rangle=\sum_i\omega_i\lvert\langle\omega_i\vert\psi\rangle\rvert^2,
$$
in agreement with $\sum_i\lvert c_i\rvert^2\lambda_i$ of Section 1.3.4. Multiplication of operators corresponds to matrix multiplication: inserting $\sum_k\lvert k\rangle\langle k\rvert=\hat 1$,

$$
(AB)_{ij}=\langle i\vert\hat A\hat B\vert j\rangle=\sum_k\langle i\vert\hat A\vert k\rangle\langle k\vert\hat B\vert j\rangle=\sum_kA_{ik}B_{kj}.
$$

## 1.5. The Postulates of Quantum Mechanics

The material of the preceding sections can be summarized in five postulates. They cannot be derived from more basic principles; their correctness is tested by the whole body of experimental results.

**Definition 1.5.1 (Postulates of Quantum Mechanics)** Nonrelativistic quantum mechanics rests on the following five postulates:

1. State: the state of a system is completely described by a state vector $\lvert\Psi(t)\rangle$; the wave function $\Psi(\boldsymbol{r},t)=\langle\boldsymbol{r}\vert\Psi(t)\rangle$ consists of its components in the position representation.
2. Observables: every observable corresponds to a Hermitian operator. The basic position operators $\hat q$ and momentum operators $\hat p_q$ ($q=x,y,z$) satisfy $[\hat q,\hat p_{q'}]=\mathrm{i}\hbar\,\delta_{qq'}$, $[\hat q,\hat q']=0$, and $[\hat p_q,\hat p_{q'}]=0$; in the position representation $\langle x\vert\hat x\vert x'\rangle=x\,\delta(x-x')$ and $\langle x\vert\hat p_x\vert x'\rangle=-\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}\delta(x-x')$.
3. Measurement: expand the normalized state in the eigenstates of the observable $\Omega$, $\lvert\psi\rangle=\sum_i\langle\omega_i\vert\psi\rangle\lvert\omega_i\rangle$. A single measurement yields some eigenvalue $\omega_i$ with probability $P(\omega_i)=\lvert\langle\omega_i\vert\psi\rangle\rvert^2$, after which the system collapses to $\lvert\omega_i\rangle$.
4. Time evolution: the state obeys the time-dependent Schrödinger equation $\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}t}\lvert\Psi(t)\rangle=\hat H\lvert\Psi(t)\rangle$.
5. Identical particles: upon exchange of any two particles in a system of identical particles, the state is either symmetric (bosons) or antisymmetric (fermions).

### 1.5.1. State

"Completely describes" means that the state contains information on all observable properties of the system in that state. Besides position, the wave function may depend on other variables, such as the spin of an electron ([6.2.4](/6.2.4)). When time evolution is not of interest, we write only the time-independent $\psi(\boldsymbol{r})$. States are usually labeled by a set of quantum numbers, such as the levels $n=1,2,\dots$ of a particle in a one-dimensional box or the atomic orbitals $1\mathrm{s}$, $2\mathrm{p}_x$, and so on.

### 1.5.2. Observables

Representing observables by Hermitian operators guarantees that the measured values (eigenvalues) are real. The commutation relations and the explicit forms of the operators are postulates; they are the foundation for constructing the operator of any observable as $\hat\Omega=f(\hat q,\hat p_q)$ (Section 1.3.3).

### 1.5.3. Measurement

An equivalent statement of the third postulate is that one measurement on each of a large number of identical systems in the same state gives an average equal to the expectation value, $\langle\psi\vert\hat\Omega\vert\psi\rangle=\sum_i\omega_i\lvert\langle\omega_i\vert\psi\rangle\rvert^2$. Combined with the second postulate, computing an expectation value in the position representation amounts to substituting $x\to x$ and $p_x\to-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$ into the integral.

The **Born interpretation** is a consequence of the third postulate and need not be listed as a separate one: for the observable "position", expand the state in the eigenstates of $\hat x$,

$$
\lvert\psi\rangle=\int\lvert x\rangle\langle x\vert\psi\rangle\,\mathrm{d}x;
$$
the probability density of obtaining $x$ (finding the particle at $x$) is $\lvert\langle x\vert\psi\rangle\rvert^2=\lvert\psi(x)\rvert^2$.

### 1.5.4. Time Evolution and Stationary States

When the potential energy in $\hat H=\hat T+\hat V$ does not vary with time, the Schrödinger equation separates into a spatial and a temporal part. Taking one dimension as an example, let $\Psi(x,t)=\psi(x)\theta(t)$, substitute, and divide both sides by $\psi\theta$:

$$
\mathrm{i}\hbar\frac{1}{\theta}\frac{\mathrm{d}\theta}{\mathrm{d}t}=-\frac{\hbar^2}{2m}\frac{1}{\psi}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2}+V(x).
$$
The left side is a function of $t$ only and the right side of $x$ only, so both must equal the same constant $E$. The time equation $\mathrm{i}\hbar\,\mathrm{d}\theta/\mathrm{d}t=E\theta$ has the solution $\theta=\mathrm{e}^{-\mathrm{i}Et/\hbar}$ (the constant factor is absorbed into the normalization of $\psi$), and the spatial equation is the stationary-state equation $\hat H\psi=E\psi$. Hence

$$
\Psi(\boldsymbol{r},t)=\psi(\boldsymbol{r})\,\mathrm{e}^{-\mathrm{i}Et/\hbar}.
\tag{1.6}
$$
The phase factor $\mathrm{e}^{-\mathrm{i}Et/\hbar}=\cos(Et/\hbar)-\mathrm{i}\sin(Et/\hbar)$ oscillates with frequency $E/h$ ($1\to-\mathrm{i}\to-1\to\mathrm{i}\to1\to\cdots$) but does not affect the probability density: $\lvert\Psi\rvert^2=\psi^*\mathrm{e}^{\mathrm{i}Et/\hbar}\psi\,\mathrm{e}^{-\mathrm{i}Et/\hbar}=\lvert\psi\rvert^2$. Such a state is therefore called a **stationary state**. A general state is a superposition of stationary states, $\Psi=\sum_nc_n\psi_n\mathrm{e}^{-\mathrm{i}E_nt/\hbar}$, whose probability density contains cross terms oscillating with frequencies $(E_m-E_n)/h$; this is the origin of spectroscopic transitions ([6.2.3](/6.2.3)).

### 1.5.5. Identical Particles

**Identical particles** have exactly the same intrinsic properties and cannot be distinguished ([5.5.4 Section 4.3](/5.5.4#sec-4.3)). Let the exchange operator $\hat P_{ij}$ interchange all the coordinates of particles $i$ and $j$. All observables are unchanged by the exchange; in particular, for any position $\lvert\langle x\vert\hat P_{ij}\Psi\rangle\rvert^2=\lvert\langle x\vert\Psi\rangle\rvert^2$, so $\hat P_{ij}\lvert\Psi\rangle=\mathrm{e}^{\mathrm{i}\phi}\lvert\Psi\rangle$. Exchanging twice restores the original state, $\hat P_{ij}^2\lvert\Psi\rangle=\mathrm{e}^{2\mathrm{i}\phi}\lvert\Psi\rangle=\lvert\Psi\rangle$, so $\mathrm{e}^{\mathrm{i}\phi}=\pm1$:

| Exchange symmetry | Particle | Spin | Examples |
|---|---|---|---|
| $\hat P_{ij}\lvert\Psi\rangle=+\lvert\Psi\rangle$ | **boson** | integer | photon, $^4\mathrm{He}$ atom |
| $\hat P_{ij}\lvert\Psi\rangle=-\lvert\Psi\rangle$ | **fermion** | half-integer | electron, proton |

In nonrelativistic quantum mechanics this correspondence between spin and exchange symmetry is an experimental fact (in relativistic quantum field theory it is the spin–statistics theorem). From the fifth postulate follows one of the most crucial principles of quantum chemistry, the **Pauli exclusion principle**: two or more identical fermions cannot occupy the same quantum state. In [6.2.5](/6.2.5) it appears as the Slater determinant form of many-electron wave functions, and it determines the electron configurations of atoms and the periodic law.

## Summary

| Topic | Key content |
|---|---|
| Birth of quantum theory | Blackbody radiation $\varepsilon_n=nh\nu$; photon $E=h\nu$, $p=h/\lambda$; Bohr quantization of angular momentum $L=n\hbar$; de Broglie relation $\lambda=h/p$: quantization arises from wave nature |
| Wave function | $\lvert\psi\rvert^2$ is a probability density; normalization $\int\lvert\psi\rvert^2\,\mathrm{d}\tau=1$; well behaved: finite, single-valued, continuous (with continuous first derivative) |
| Operators | Linear operators and the eigenvalue equation $\hat\Omega\omega=\lambda\omega$; Hermitian operators have real eigenvalues and orthogonal, complete eigenfunctions (Theorem 1.3.1) |
| Observables | $\hat\Omega=f(\hat x,\hat p_x)$, $\hat p_x=-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$; $\hat H=-\sum_j\frac{\hbar^2}{2m_j}\nabla_j^2+V$ |
| Measurement | A single measurement gives an eigenvalue $\lambda_i$ with probability $\lvert c_i\rvert^2$, followed by collapse; $\langle\Omega\rangle=\int\psi^*\hat\Omega\psi\,\mathrm{d}\tau=\sum_i\lvert c_i\rvert^2\lambda_i$ |
| Atomic units | $\hbar=e=m_{\mathrm{e}}=4\pi\varepsilon_0=1$, length $a_0$, energy $E_{\mathrm{h}}$; atoms are stable through the balance of kinetic and potential energy |
| Commutation and uncertainty | $[\hat x,\hat p_x]=\mathrm{i}\hbar$ (Theorem 1.3.2); commuting ⇔ common eigenfunctions (Theorem 1.3.3); $\Delta A\,\Delta B\ge\frac12\lvert\langle[\hat A,\hat B]\rangle\rvert$ (Theorem 1.3.4) |
| Dirac notation | $\psi(x)=\langle x\vert\psi\rangle$; $\sum_n\lvert n\rangle\langle n\rvert=\hat 1$; $\langle m\vert\hat\Omega\vert n\rangle=\int f_m^*\hat\Omega f_n\,\mathrm{d}\tau$; $\hat\Omega=\sum_i\omega_i\lvert\omega_i\rangle\langle\omega_i\rvert$ |
| Postulates | State, observables, measurement, time evolution (stationary states $\psi\,\mathrm{e}^{-\mathrm{i}Et/\hbar}$), identical particles (bosons and fermions); see Definition 1.5.1 |

## Questions

1. Derive the displacement law $\lambda_{\mathrm{peak}}T=\text{const}$ from Wien's formula $\rho(\lambda,T)=a\lambda^{-5}\mathrm{e}^{-b/\lambda T}$, and evaluate the constant using $b=hc/k_{\mathrm{B}}$ from Planck's law.

   **Answer** Setting $\partial\rho/\partial\lambda=0$, $a\mathrm{e}^{-b/\lambda T}\lambda^{-7}(-5\lambda+b/T)=0$, gives $\lambda_{\mathrm{peak}}T=b/5=hc/5k_{\mathrm{B}}=2.88\times10^{-3}\,\mathrm{m\,K}$. Maximizing the full Planck law requires solving $x=5(1-\mathrm{e}^{-x})$ ($x=hc/\lambda k_{\mathrm{B}}T$), which gives $x=4.965$ and $\lambda_{\mathrm{peak}}T=2.898\times10^{-3}\,\mathrm{m\,K}$, in agreement with experiment; Wien's formula is already quite accurate near the peak.

2. Prove that the expectation value of the kinetic energy is $\langle\hat T\rangle=\frac{\hbar^2}{2m}\int\lvert\nabla\psi\rvert^2\,\mathrm{d}\tau\ge0$, and for $\psi=(\pi\bar R^3)^{-1/2}\mathrm{e}^{-r/\bar R}$ compute $\langle\hat T\rangle=\hbar^2/2m\bar R^2$ and $\langle r^{-1}\rangle=1/\bar R$.

   **Answer** By Green's first identity, $\int\psi^*\nabla^2\psi\,\mathrm{d}\tau=\oint\psi^*\nabla\psi\cdot\mathrm{d}\boldsymbol{S}-\int\nabla\psi^*\cdot\nabla\psi\,\mathrm{d}\tau$; for a square-integrable bound state the surface integral at infinity vanishes, so $\langle\hat T\rangle=-\frac{\hbar^2}{2m}\int\psi^*\nabla^2\psi\,\mathrm{d}\tau=\frac{\hbar^2}{2m}\int\lvert\nabla\psi\rvert^2\,\mathrm{d}\tau\ge0$. For the given function, $\lvert\nabla\psi\rvert^2=\psi^2/\bar R^2$, so $\langle\hat T\rangle=\hbar^2/2m\bar R^2$; and $\langle r^{-1}\rangle=\frac{4\pi}{\pi\bar R^3}\int_0^\infty r\,\mathrm{e}^{-2r/\bar R}\,\mathrm{d}r=\frac{4}{\bar R^3}\cdot\frac{\bar R^2}{4}=\frac{1}{\bar R}$.

3. Prove that the product $\hat A\hat B$ of two Hermitian operators is Hermitian if and only if $[\hat A,\hat B]=0$, and show that $\mathrm{i}[\hat A,\hat B]$ is always Hermitian.

   **Answer** The Hermitian adjoint satisfies $(\hat A\hat B)^\dagger=\hat B^\dagger\hat A^\dagger=\hat B\hat A$, so $\hat A\hat B$ is Hermitian $\Leftrightarrow\hat A\hat B=\hat B\hat A$. Also $[\hat A,\hat B]^\dagger=[\hat B,\hat A]=-[\hat A,\hat B]$, so the commutator is anti-Hermitian, and after multiplying by $\mathrm{i}$, $(\mathrm{i}[\hat A,\hat B])^\dagger=-\mathrm{i}\cdot(-[\hat A,\hat B])=\mathrm{i}[\hat A,\hat B]$, which is Hermitian. This is why $\hat C$ in the proof of Theorem 1.3.4 is Hermitian.

4. Compute $[\hat x,\hat p_x^2]$ and $[\hat H,\hat x]$, where $\hat H=\hat p_x^2/2m+V(\hat x)$.

   **Answer** $[\hat x,\hat p_x^2]=\hat p_x[\hat x,\hat p_x]+[\hat x,\hat p_x]\hat p_x=2\mathrm{i}\hbar\,\hat p_x$. Since $V(\hat x)$ commutes with $\hat x$, $[\hat H,\hat x]=-\frac{1}{2m}[\hat x,\hat p_x^2]=-\frac{\mathrm{i}\hbar}{m}\hat p_x$. It follows that $\frac{\mathrm{d}}{\mathrm{d}t}\langle x\rangle=\frac{\mathrm{i}}{\hbar}\langle[\hat H,\hat x]\rangle=\langle p_x\rangle/m$: the expectation values obey the classical relation (Ehrenfest's theorem).

5. In Dirac notation, if $\{\lvert n\rangle\}$ is orthonormal and complete, prove that $\sum_n\lvert\langle n\vert\psi\rangle\rvert^2=\langle\psi\vert\psi\rangle$ and explain its physical meaning.

   **Answer** $\sum_n\lvert\langle n\vert\psi\rangle\rvert^2=\sum_n\langle\psi\vert n\rangle\langle n\vert\psi\rangle=\langle\psi\vert\big(\sum_n\lvert n\rangle\langle n\rvert\big)\vert\psi\rangle=\langle\psi\vert\psi\rangle$. When $\lvert\psi\rangle$ is normalized the right side is 1: the probabilities of obtaining the various eigenvalues add up to 1, so the measurement postulate is self-consistent. This is Parseval's identity in the state space.
