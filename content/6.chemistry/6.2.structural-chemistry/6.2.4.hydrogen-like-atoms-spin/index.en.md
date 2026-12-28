---
title: Hydrogen-like Atoms and Electron Spin
description: Solution of the Schrödinger equation of hydrogen-like atoms by separation of variables, quantum numbers and degeneracy, the virial theorem and expectation values of the radius; complex and real forms of atomic orbitals, radial distribution functions, the quantum primogenic effect; electron spin, the Pauli matrices, and the singlet and triplet states of two electrons.
source_hash: 7f67a771b2b9
---

An atom or ion with nuclear charge $Z$ and only one electron (H, $\ce{He+}$, $\ce{Li^2+}$, …) is called a *hydrogen-like atom*, or one-electron atom. It has no electron–electron interaction and is the only atom that can be solved exactly: its solutions provide all the concepts of atomic orbitals, quantum numbers, and energy levels, and are the starting point for the approximate treatment of many-electron atoms ([6.2.5](/6.2.5)) and molecules ([6.2.7](/6.2.7)). [5.5.4](/5.5.4#sec-4.1.4) has already derived the energy levels of hydrogen from the point of view of physics. Rather than repeating the whole calculation, this chapter builds on the rigid rotor model of Chapter 2 ([6.2.2](/6.2.2)) and supplies what chemistry needs: properties of the solutions and the virial theorem, the various representations of atomic orbitals and their real forms, radial distribution functions, the operator description of electron spin, and the coupling of the spin states of two electrons. The last leads directly to the Pauli principle of the next chapter.

## 4.1. Solving the Schrödinger Equation

### 4.1.1. Separating the Center-of-Mass Motion

The **Hamiltonian operator** of a hydrogen-like atom contains the kinetic energies of the electron and the nucleus and the Coulomb attraction between them:

$$
\hat H=-\frac{\hbar^2}{2m_{\mathrm{e}}}\nabla_{\mathrm{e}}^2-\frac{\hbar^2}{2m_{\mathrm{N}}}\nabla_{\mathrm{N}}^2-\frac{Ze^2}{4\pi\varepsilon_0 r},\qquad r=\lvert\boldsymbol{r}_{\mathrm{e}}-\boldsymbol{r}_{\mathrm{N}}\rvert .
$$
This is a two-body problem. As for the rigid rotor, we introduce the total mass $M=m_{\mathrm{N}}+m_{\mathrm{e}}$, the **reduced mass** $\mu=m_{\mathrm{N}}m_{\mathrm{e}}/M$, the coordinate $\boldsymbol{R}=(m_{\mathrm{N}}\boldsymbol{r}_{\mathrm{N}}+m_{\mathrm{e}}\boldsymbol{r}_{\mathrm{e}})/M$ of the **center of mass**, and the relative coordinate $\boldsymbol{r}=\boldsymbol{r}_{\mathrm{e}}-\boldsymbol{r}_{\mathrm{N}}$, so that the Hamiltonian becomes

$$
\hat H=-\frac{\hbar^2}{2M}\nabla_{\boldsymbol{R}}^2-\frac{\hbar^2}{2\mu}\nabla_{\boldsymbol{r}}^2-\frac{Ze^2}{4\pi\varepsilon_0 r}.
$$
The two sets of variables are independent, and **separation of variables** gives two one-particle equations: the free translation of the atom as a whole, $-\frac{\hbar^2}{2M}\nabla_{\boldsymbol{R}}^2\psi_M=E_M\psi_M$, and the motion of a particle of mass $\mu$ in a central Coulomb field,

$$
\Big(-\frac{\hbar^2}{2\mu}\nabla^2-\frac{Ze^2}{4\pi\varepsilon_0 r}\Big)\psi=E\psi .
\tag{4.1}
$$
Even for the lightest atom, hydrogen, the proton mass satisfies $m_{\mathrm{p}}\approx1836\,m_{\mathrm{e}}$, so $\boldsymbol{R}\approx\boldsymbol{r}_{\mathrm{N}}$ and $\mu\approx m_{\mathrm{e}}$: Eq. (4.1) can be viewed as the motion of an electron around a nucleus at rest at the origin, and is often simply called the Schrödinger equation of the electron.

### 4.1.2. The Angular Equation

In spherical coordinates $\nabla^2=\frac{1}{r}\frac{\partial^2}{\partial r^2}r+\frac{1}{r^2}\Lambda^2$, where $\Lambda^2$ is the Legendre operator containing only $\theta$ and $\varphi$ ($\hat L^2=-\hbar^2\Lambda^2$). Set $\psi(r,\theta,\varphi)=R(r)Y(\theta,\varphi)$, substitute into Eq. (4.1), and multiply both sides by $r^2/(RY)$. The left side contains only $r$ and the right side only $\theta$ and $\varphi$, so both must equal the same constant, written $l(l+1)$:

$$
\Lambda^2 Y=-l(l+1)Y,\qquad
\frac{1}{r}\frac{\mathrm{d}^2(rR)}{\mathrm{d}r^2}+\frac{2\mu}{\hbar^2}\Big(E+\frac{Ze^2}{4\pi\varepsilon_0 r}\Big)R-\frac{l(l+1)}{r^2}R=0 .
$$
The angular equation is independent of the potential and is exactly the equation already solved for the rigid rotor ([6.2.2](/6.2.2)); its solutions are the **spherical harmonics**

$$
Y_l^{m_l}(\theta,\varphi)=\Theta_{l m_l}(\theta)\,\Phi_{m_l}(\varphi),\qquad
\Phi_{m_l}=\frac{1}{\sqrt{2\pi}}\mathrm{e}^{\mathrm{i}m_l\varphi},\qquad
\Theta_{l m_l}\propto P_l^{\lvert m_l\rvert}(\cos\theta),
$$
where $l=0,1,2,\dots$ is the **azimuthal quantum number**, $m_l=0,\pm1,\dots,\pm l$ is the **magnetic quantum number**, and $P_l^{\lvert m_l\rvert}$ are the **associated Legendre functions**. The angular part is therefore the same for a particle in any central force field; different potentials change only the radial part.

### 4.1.3. The Radial Equation and Energy Levels

Setting $u(r)=rR(r)$ turns the radial equation into the form of a one-dimensional Schrödinger equation,

$$
-\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2u}{\mathrm{d}r^2}+V_{\mathrm{eff}}(r)\,u=Eu,\qquad
V_{\mathrm{eff}}(r)=-\frac{Ze^2}{4\pi\varepsilon_0 r}+\frac{l(l+1)\hbar^2}{2\mu r^2}.
\tag{4.2}
$$
$V_{\mathrm{eff}}$ is the **effective potential**: the first term is the Coulomb attraction, and the second is the rotational energy, equivalent to a centrifugal repulsion. The competition between them gives the qualitative behavior of the solutions near the origin:

- for $l>0$, centrifugal repulsion ($\propto1/r^2$) overwhelms Coulomb attraction ($\propto1/r$) as $r\to0$, the electron is pushed away from the nucleus, and $R(r)\to0$;
- for $l=0$ there is no centrifugal term, and $R(0)$ need not vanish: s electrons have a nonzero probability density at the nucleus.

![Effective potential $V_{\mathrm{eff}}(r)$ of the hydrogen atom ($Z = 1$) in atomic units; the horizontal lines are the levels $E_n = -1/(2n^2)$. For $l > 0$ the centrifugal term creates a repulsive barrier near the nucleus, and the larger $l$, the shallower and farther out the well](./plots/effective-potential.py)

For bound states with $E<0$, $R$ is required to be finite at the origin and to vanish at infinity. The normalized radial functions are

$$
R_{nl}(r)=\sqrt{\Big(\frac{2Z}{na}\Big)^3\frac{(n-l-1)!}{2n\,(n+l)!}}\;\rho^l\,\mathrm{e}^{-\rho/2}\,L_{n-l-1}^{(2l+1)}(\rho),\qquad
\rho=\frac{2Zr}{na},\quad a=\frac{4\pi\varepsilon_0\hbar^2}{\mu e^2},
\tag{4.3}
$$
where $L_{k}^{(\alpha)}$ is the associated (generalized) Laguerre polynomial of degree $k$ (older literature writes $L_{n+l}^{2l+1}$, with a correspondingly different normalization constant). $L_{n-l-1}^{(2l+1)}$ has $n-l-1$ positive real roots, so $R_{nl}$ has $n-l-1$ **radial nodes**; the factor $\rho^l$ reflects the asymptotic analysis above.

With $\mu$ replaced by $m_{\mathrm{e}}$, $a$ becomes the **Bohr radius**

$$
a_0=\frac{4\pi\varepsilon_0\hbar^2}{m_{\mathrm{e}}e^2}\approx52.92\,\mathrm{pm}.
$$
The energy eigenvalues obtained in the solution are

$$
E_n=-\frac{Z^2\mu e^4}{32\pi^2\varepsilon_0^2\hbar^2}\frac{1}{n^2}\approx-\frac{Z^2}{2n^2}\frac{e^2}{4\pi\varepsilon_0a_0}=-\frac{Z^2}{2n^2}E_{\mathrm{h}},\qquad n=1,2,\dots
\tag{4.4}
$$
$n$ is the **principal quantum number**, which restricts $l=0,1,\dots,n-1$. $E_{\mathrm{h}}=e^2/(4\pi\varepsilon_0a_0)\approx27.211\,\mathrm{eV}$ is the Hartree energy, the unit of energy in atomic units ([6.2.1](/6.2.1)), so in atomic units $E_n=-Z^2/(2n^2)$ and the ground-state energy of hydrogen is $-\frac12E_{\mathrm{h}}\approx-13.6\,\mathrm{eV}$. The levels of hydrogen-like atoms have the following features:

- they depend only on $n$, not on $l$ or $m_l$;
- the ground-state energy is finite ($n=1$), that is, there is a **zero-point energy** and the atom does not collapse;
- the level spacing decreases as $n$ increases, and as $n\to\infty$ the levels converge to the ionization limit $E=0$.

## 4.2. Properties of the Solutions

### 4.2.1. Quantum Numbers and Degeneracy

The electronic eigenfunctions of a hydrogen-like atom are

$$
\psi_{nlm_l}(r,\theta,\varphi)=R_{nl}(r)\,Y_l^{m_l}(\theta,\varphi),
$$
with the radial part determined by $n$ and $l$ and the angular part by $l$ and $m_l$. They satisfy the orthonormality relations

$$
\int_0^\infty R_{nl}R_{n'l}\,r^2\,\mathrm{d}r=\delta_{nn'}\ (\text{same }l),\qquad
\langle Y_l^{m_l}\vert Y_{l'}^{m_l'}\rangle=\delta_{ll'}\delta_{m_lm_l'},\qquad
\langle\psi_{nlm_l}\vert\psi_{n'l'm_l'}\rangle=\delta_{nn'}\delta_{ll'}\delta_{m_lm_l'} .
$$
Note that radial functions are mutually orthogonal only for the same $l$; orthogonality between different $l$ is guaranteed by the angular part. The meaning of the three quantum numbers ([5.5.4](/5.5.4#def-4.1.1)):

| Quantum number | Values | Determines |
|---|---|---|
| **principal quantum number** $n$ | $1,2,3,\dots$ | energy level $E_n=-\frac{Z^2}{2n^2}E_{\mathrm{h}}\approx-13.6\,\mathrm{eV}\cdot Z^2/n^2$ |
| **azimuthal quantum number** $l$ | $0,1,\dots,n-1$ | magnitude of the orbital angular momentum $\lvert\boldsymbol{L}\rvert=\sqrt{l(l+1)}\,\hbar$ |
| **magnetic quantum number** $m_l$ | $0,\pm1,\dots,\pm l$ | $z$ component of the orbital angular momentum $L_z=m_l\hbar$ |

Equation (4.4) gives the line formula of hydrogen ($Z=1$),

$$
\tilde\nu=\frac{E_{n_2}-E_{n_1}}{hc}=R_\infty\Big(\frac{1}{n_1^2}-\frac{1}{n_2^2}\Big),\qquad R_\infty=\frac{E_{\mathrm{h}}}{2hc}\approx1.0974\times10^{7}\,\mathrm{m^{-1}},
$$
whose form and coefficient agree with the empirical Rydberg formula (restoring the true reduced mass in place of $\mu\approx m_{\mathrm{e}}$ gives the hydrogen value $R_{\mathrm{H}}=R_\infty\mu/m_{\mathrm{e}}$). The **Rydberg constant** thereby acquires a microscopic explanation.

Each wave function has $l$ angular nodal surfaces (**nodal planes** or nodal cones) and $n-l-1$ **radial nodes**, $n-1$ nodes in all. Since the energy depends only on $n$ (a peculiarity of the $1/r$ potential, see Section 4.2.3), the **degeneracy** of the level $E_n$ is

$$
g_n=\sum_{l=0}^{n-1}(2l+1)=n^2 .
$$
Including electron spin (Section 4.4) multiplies this by 2.

### 4.2.2. The Virial Theorem

The position and momentum operators do not commute, so $\psi_{nlm_l}$ is not an eigenfunction of the kinetic or potential energy operator, but their expectation values can be found. Using $\langle 1/r\rangle$ (Section 4.2.3),

$$
\langle V\rangle=-\frac{Ze^2}{4\pi\varepsilon_0}\Big\langle\frac1r\Big\rangle=-\frac{Z^2}{n^2}\frac{e^2}{4\pi\varepsilon_0a_0},\qquad
\langle T\rangle=E_n-\langle V\rangle=\frac{Z^2}{2n^2}\frac{e^2}{4\pi\varepsilon_0a_0}=-\frac12\langle V\rangle .
$$
This relation between kinetic and potential energy corresponds to the virial theorem of classical mechanics.

**Theorem 4.2.1 (Virial Theorem)** For an isolated system of $N$ particles whose motion remains in a finite region, with force $\boldsymbol{F}_i$ on and position vector $\boldsymbol{r}_i$ of each particle, the time average $\bar T$ of the total kinetic energy satisfies

$$
\bar T=-\frac12\overline{\sum_i\boldsymbol{F}_i\cdot\boldsymbol{r}_i}.
$$
If $\boldsymbol{F}_i=-\partial V/\partial\boldsymbol{r}_i$ and the potential energy $V$ is a homogeneous function of degree $k$ in the coordinates, then

$$
2\bar T=k\,\bar V .
\tag{4.5}
$$

**Proof** Consider $G=\sum_i\boldsymbol{p}_i\cdot\boldsymbol{r}_i$. Since $\dot{\boldsymbol{p}}_i=\boldsymbol{F}_i$,

$$
\frac{\mathrm{d}G}{\mathrm{d}t}=\sum_i\big(\dot{\boldsymbol{p}}_i\cdot\boldsymbol{r}_i+\boldsymbol{p}_i\cdot\dot{\boldsymbol{r}}_i\big)=\sum_i\boldsymbol{F}_i\cdot\boldsymbol{r}_i+\sum_i m_iv_i^2=\sum_i\boldsymbol{F}_i\cdot\boldsymbol{r}_i+2T .
$$
Averaging over a time interval $\tau$, the left side is $[G(\tau)-G(0)]/\tau$. For bounded motion $G$ is bounded, so as $\tau\to\infty$ the left side tends to zero, giving $2\bar T+\overline{\sum_i\boldsymbol{F}_i\cdot\boldsymbol{r}_i}=0$. If $V$ is homogeneous of degree $k$, Euler's theorem on homogeneous functions gives $\sum_i\boldsymbol{r}_i\cdot\partial V/\partial\boldsymbol{r}_i=kV$, so $2\bar T=k\bar V$. $\square$

Quantum mechanics has exactly the same result, with the time average replaced by the expectation value in a stationary state: for an energy eigenstate $\psi$, every operator $\hat G$ satisfies $\langle\psi\vert[\hat H,\hat G]\vert\psi\rangle=(E-E)\langle\psi\vert\hat G\vert\psi\rangle=0$. Taking $\hat G=\sum_i\boldsymbol{r}_i\cdot(-\mathrm{i}\hbar\nabla_i)$ and evaluating the commutator ([6.2.1](/6.2.1)) gives $[\hat H,\hat G]=-\mathrm{i}\hbar\,\big(2\hat T-\sum_i\boldsymbol{r}_i\cdot\nabla_iV\big)$, whence $2\langle T\rangle=\langle\sum_i\boldsymbol{r}_i\cdot\nabla_iV\rangle=k\langle V\rangle$.

For the Coulomb potential $V\propto r^{-1}$, $k=-1$, so

$$
2\langle T\rangle=-\langle V\rangle,\qquad E=\langle T\rangle+\langle V\rangle=\tfrac12\langle V\rangle=-\langle T\rangle .
\tag{4.6}
$$
This relation holds for the exact stationary states of any system with only Coulomb interactions, including many-electron atoms and molecules (at their equilibrium nuclear configurations); [6.2.7](/6.2.7) uses it again in discussing the origin of the chemical bond. The harmonic oscillator, $V\propto x^2$, has $k=2$, giving $\langle T\rangle=\langle V\rangle$.

### 4.2.3. Expectation Values of the Radius

The radial extent of an atomic orbital can be measured by the expectation value of $r$:

$$
\langle r\rangle_{nl}=\frac{n^2a_0}{Z}\Big[1+\frac12\Big(1-\frac{l(l+1)}{n^2}\Big)\Big]=\frac{a_0}{2Z}\big[3n^2-l(l+1)\big].
\tag{4.7}
$$
It is determined mainly by $n^2$; for a given $n$, the larger $l$, the smaller the mean radius (for example $\langle r\rangle_{2\mathrm{s}}=6a_0/Z$ and $\langle r\rangle_{2\mathrm{p}}=5a_0/Z$). This seems to contradict the centrifugal repulsion brought by angular momentum. The reason is that the number of radial nodes, $n-l-1$, decreases as $l$ increases: a function with fewer nodes need not "spread" outward, and the orbital contracts instead.

The expectation value of $1/r$ depends only on $n$:

$$
\Big\langle\frac1r\Big\rangle_{nl}=\frac{Z}{n^2a_0}.
\tag{4.8}
$$
This is consistent with the $n^2$-fold degeneracy of the levels: since $V\propto1/r$, states of the same $n$ have the same expectation value of the potential energy, and then by the virial theorem $\langle T\rangle=-\frac12\langle V\rangle$, so the total energy also depends only on $n$.

## 4.3. Atomic Orbitals

### 4.3.1. Representing Atomic Orbitals

The one-electron wave functions $\psi_{nlm_l}$ of a hydrogen-like atom are called **atomic orbitals**; the approximate one-electron wave functions of many-electron atoms ([6.2.5](/6.2.5)) keep the name. Orbitals with azimuthal quantum number $l=0,1,2,3,\dots$ are denoted s, p, d, f, … (from the names of spectral series in early spectroscopy: sharp, principal, diffuse, fundamental). $\psi$ is a function in three-dimensional space, and there are several common ways of representing it:

- grayscale (dot density) plots, in which the density of dots represents $\lvert\psi\rvert^2$: the **electron cloud** picture;
- boundary surface plots, in which a surface is chosen that encloses a fixed total probability of finding the electron (say 90%), and isosurface plots, which take surfaces of constant $\lvert\psi\rvert$; both make the shape of the orbital visible, with the surface colored by the sign of $\psi$;
- contour plots, in which points of equal $\psi$ or $\lvert\psi\rvert^2$ on a chosen cross section are joined by lines, or the values are shown by continuous color.

Since $\psi_{nlm_l}=R_{nl}Y_l^{m_l}$, the radial and angular distributions are often plotted separately. [6.1.2](/6.1.2#sec-2.2.4) gives contour plots of hydrogen orbitals in the $xz$ plane and angular distribution surfaces of p and d orbitals; below we add the radial distribution functions and the f orbitals.

### 4.3.2. Radial Distribution Functions

The radial distribution can be shown by plotting $R_{nl}(r)$ or $\lvert R_{nl}(r)\rvert^2$ against $r$; both clearly display the $n-l-1$ radial nodes. More commonly used is the probability of finding the electron in the spherical shell between $r$ and $r+\mathrm{d}r$:

$$
P(r)\,\mathrm{d}r=\int_0^\pi\!\!\int_0^{2\pi}\lvert R_{nl}(r)\rvert^2\lvert Y_l^{m_l}\rvert^2 r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi\;\mathrm{d}r=\lvert R_{nl}(r)\rvert^2r^2\,\mathrm{d}r ,
$$
and $P(r)=r^2R_{nl}^2$ is the **radial probability density**, or radial distribution function ([5.5.4](/5.5.4#def-4.1.2)). It differs essentially from $\lvert R_{nl}\rvert^2$: the extra $r^2$ is the area factor of the shell. The radial distribution function has $n-l-1$ zeros (nodes) and $n-l$ maxima, whose positions and heights vary with $n$ and $l$; this is the basis for discussing shielding and penetration in many-electron atoms ([6.2.5](/6.2.5)).

![Radial functions $R_{nl}(r)$ (top) and radial distribution functions $r^2R_{nl}^2$ (bottom) of the hydrogen atom for $n = 1, 2, 3$. $R_{nl}$ with $l = 0$ is nonzero at the nucleus, and with $l > 0$ it vanishes; dashed lines mark the mean radius $\langle r\rangle_{nl}$, which for a given $n$ lies farther in as $l$ increases](./plots/radial-functions.py)

**Example 4.3.1 (Most Probable Radius of the 1s Orbital)** Taking $\mu\approx m_{\mathrm{e}}$, the radial distribution function of the 1s orbital is

$$
P(r)=4\Big(\frac{Z}{a_0}\Big)^3r^2\,\mathrm{e}^{-2Zr/a_0}.
$$
It has a single maximum. Setting $\mathrm{d}P/\mathrm{d}r=0$ gives $2r-2Zr^2/a_0=0$, so the most probable radius is $r_{\max}=a_0/Z$. For hydrogen $r_{\max}=a_0$: the Bohr radius is the most probable radius of the electron cloud in the ground state, while the mean radius $\langle r\rangle=\frac32a_0$ is somewhat larger. Note that $\lvert R\rvert^2$ of an s orbital is largest at the nucleus, but the radial distribution function vanishes there.

### 4.3.3. The Quantum Primogenic Effect

Since the number of radial nodes is $n-l-1$, the orbitals in which each angular momentum first appears (the largest $l=n-1$ allowed for each $n$), namely 1s, 2p, 3d, and 4f, have no radial node.

**Definition 4.3.1** Orbitals with $l=n-1$, such as 1s, 2p, 3d, and 4f, have no radial node and need not be orthogonal to any inner orbital of the same angular momentum. They are therefore relatively contracted and close to the nucleus, and the resulting characteristic structural and chemical properties are called the **quantum primogenic effect**.

For example, the 2p orbital has no radial node, and its mean radius is very close to that of 2s (in real atoms their radial distributions almost overlap). Second-period elements therefore form $\mathrm{sp}^n$ hybrids readily, and organic chemistry is correspondingly rich; from the third period on, the radial distributions of $n\mathrm{p}$ and $n\mathrm{s}$ differ more, and hybridization is less effective. The contraction of 3d and 4f likewise explains many peculiarities of the first transition series and of the lanthanides (for instance, 4f electrons hardly take part in bonding). For a systematic discussion, see Z. L. Wang et al., *Chem. Eur. J.* 2020, 26, 15558.

### 4.3.4. Angular Distributions: s, p, d, and f Orbitals

The angular part $Y_l^{m_l}$ determines the shape and orientation of an orbital; the directions in which orbitals extend in space, and their phases, are very important in discussing chemical bonds and reactions. Angular distributions are drawn in two ways. In the angular plot of the wave function, a segment of length $\lvert Y\rvert$ is drawn from the origin in each direction $(\theta,\varphi)$, and the sign of $Y$ is marked on the surface formed by the endpoints. The angular plot of the electron cloud uses $\lvert Y\rvert^2$ as the length; the surface is "thinner" and has no sign.

s orbitals ($l=0$) are spherically symmetric. An s electron has no orbital angular momentum, and its probability density does not vanish at the nucleus (though its radial distribution function does). Classically, an electron without angular momentum would fall into the nucleus under the Coulomb attraction. In quantum mechanics the s state is stable because of the competition between kinetic and potential energy in the wave function: to drive the potential energy toward $-\infty$, the wave function would have to shrink to $\delta(\boldsymbol{r})$, but then its curvature, and with it the kinetic energy, would become infinite; to drive the kinetic energy to zero, the wave function would have to spread flat over all space, which is very unfavorable for the potential energy. The 1s orbital is the optimal compromise between the two, and its energy is the zero-point energy of the hydrogen atom.

The complex forms of the p orbitals ($l=1$) are eigenfunctions of $L_z$ and are suited to describing atoms and linear molecules:

$$
\mathrm{p}_0=\sqrt{\frac{3}{4\pi}}R_{n1}\cos\theta,\qquad
\mathrm{p}_{\pm1}=\mp\sqrt{\frac{3}{8\pi}}R_{n1}\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\varphi}.
$$
The two complex functions with $m_l$ and $-m_l$ are degenerate, and their linear combinations are still eigenfunctions of the same level. Combining them into **real atomic orbitals**, which extend along the $x$, $y$, and $z$ axes, suits nonlinear molecules:

$$
\mathrm{p}_x=\frac{1}{\sqrt2}(\mathrm{p}_{-1}-\mathrm{p}_{+1})=\sqrt{\frac{3}{4\pi}}R_{n1}\frac{x}{r},\qquad
\mathrm{p}_y=\frac{\mathrm{i}}{\sqrt2}(\mathrm{p}_{-1}+\mathrm{p}_{+1})=\sqrt{\frac{3}{4\pi}}R_{n1}\frac{y}{r},\qquad
\mathrm{p}_z=\mathrm{p}_0=\sqrt{\frac{3}{4\pi}}R_{n1}\frac{z}{r}.
$$
The real orbitals are no longer eigenfunctions of $\hat L_z$ (they are equal-weight superpositions of $m_l=\pm1$), but they remain eigenfunctions of $\hat H$ and $\hat L^2$.

The complex forms of the d orbitals ($l=2$) are rotationally symmetric about the $z$ axis ($\lvert Y\rvert$ is independent of $\varphi$). Chemists more often use the real forms obtained by combining $\mathrm{d}_{\pm m}$:

$$
\begin{aligned}
\mathrm{d}_{z^2}&=\sqrt{\frac{5}{16\pi}}R_{n2}\frac{3z^2-r^2}{r^2},&
\mathrm{d}_{x^2-y^2}&=\sqrt{\frac{15}{16\pi}}R_{n2}\frac{x^2-y^2}{r^2},\\
\mathrm{d}_{xy}&=\sqrt{\frac{15}{4\pi}}R_{n2}\frac{xy}{r^2},&
\mathrm{d}_{yz}&=\sqrt{\frac{15}{4\pi}}R_{n2}\frac{yz}{r^2},\qquad
\mathrm{d}_{zx}=\sqrt{\frac{15}{4\pi}}R_{n2}\frac{zx}{r^2}.
\end{aligned}
$$
Here $\mathrm{d}_{z^2}=\mathrm{d}_0$ is already real, and the other four are obtained as sums and differences of $\mathrm{d}_{\pm2}$ and $\mathrm{d}_{\pm1}$. The subscripts of the orbitals are the Cartesian expressions of the angular parts, which is what later lets us determine orbital symmetry ([6.2.10](/6.2.10)) and crystal field splitting ([6.2.13](/6.2.13)).

The seven real functions of the f orbitals ($l=3$) can be combined in several common ways. The general set is

$$
\begin{gathered}
\mathrm{f}_{z^3}\propto\frac{z(5z^2-3r^2)}{r^3},\quad
\mathrm{f}_{xz^2}\propto\frac{x(5z^2-r^2)}{r^3},\quad
\mathrm{f}_{yz^2}\propto\frac{y(5z^2-r^2)}{r^3},\quad
\mathrm{f}_{xyz}\propto\frac{xyz}{r^3},\\
\mathrm{f}_{z(x^2-y^2)}\propto\frac{z(x^2-y^2)}{r^3},\quad
\mathrm{f}_{x(x^2-3y^2)}\propto\frac{x(x^2-3y^2)}{r^3},\quad
\mathrm{f}_{y(3x^2-y^2)}\propto\frac{y(3x^2-y^2)}{r^3},
\end{gathered}
$$
where the first three correspond to $m_l=0,\pm1$, the middle two to $\pm2$, and the last two to $\pm3$. Complexes in cubic fields often use another, "cubic set"; the two sets are related by a linear transformation.

![Angular distribution surfaces $\lvert Y(\theta, \varphi)\rvert$ of the seven real f orbitals (general set), colored by the sign of $Y$ (red positive, blue negative). Each f orbital has 3 angular nodal surfaces (planes or cones)](./plots/f-orbitals-3d.py)

## 4.4. Electron Spin

### 4.4.1. The Discovery of Spin

In the **Stern–Gerlach experiment** of 1922, a beam of neutral silver atoms split into two after passing through an inhomogeneous magnetic field ([5.5.4](/5.5.4#sec-4.2.2)). A magnetic moment is inversely proportional to the mass of the particle, and that of a nucleus is about three orders of magnitude smaller than that of the electron, so the splitting comes from the magnetic moment of the electron and reflects the space quantization of angular momentum. The difficulty is the splitting into two beams: if it came from orbital angular momentum, one would need $2l+1=2$, that is, $l=\frac12$, but the orbital quantum number can only be an integer.

In 1925 Uhlenbeck and Goudsmit proposed that the electron has an intrinsic angular momentum, **electron spin**: the magnitude of the spin angular momentum is determined by the **spin quantum number** $s=\frac12$, its $z$ component by the **spin magnetic quantum number** $m_s=\pm\frac12$, and the magnetic moment produced by the spin interacts with magnetic fields ([6.2.6](/6.2.6)). This hypothesis explains the Stern–Gerlach experiment perfectly. Spin is an intrinsic property of the electron: although angular momentum theory describes it completely, it cannot be understood as a small charged sphere rotating about its own axis. As [6.2.6](/6.2.6) shows, the ratio of the spin magnetic moment to the spin angular momentum differs from that of classical orbital motion.

The wave function that describes an electron completely therefore contains a spatial part and a spin part.

**Definition 4.4.1** The product of the spatial and spin wave functions of a single electron,

$$
\psi_{nlm_lm_s}(x,y,z,\omega)=\psi_{nlm_l}(x,y,z)\,\chi_{m_s}(\omega),
$$
is called a **spin orbital**, where $\omega$ denotes the spin coordinate. A spin orbital of a hydrogen-like atom is specified by the four quantum numbers $n,l,m_l,m_s$.

Spin behaves exactly like orbital angular momentum: the spin operator $\hat{\boldsymbol{S}}=(\hat S_x,\hat S_y,\hat S_z)$ satisfies the angular momentum commutation relations $[\hat S_x,\hat S_y]=\mathrm{i}\hbar\hat S_z$ (and cyclic permutations), and

$$
\hat{\boldsymbol{S}}^2\chi_{m_s}=s(s+1)\hbar^2\chi_{m_s},\qquad \hat S_z\chi_{m_s}=m_s\hbar\chi_{m_s}.
$$
The spin angular momentum of a single electron therefore has magnitude $\sqrt{s(s+1)}\,\hbar=\frac{\sqrt3}{2}\hbar$ and $z$ component $S_z=\pm\frac12\hbar$.

### 4.4.2. Matrix Representation of Spin Operators

Spin has only two states, so the spin operators can be represented by $2\times2$ matrices.

**Definition 4.4.2 (Pauli Matrices)** The matrices

$$
\sigma_x=\begin{bmatrix}0&1\\1&0\end{bmatrix},\qquad
\sigma_y=\begin{bmatrix}0&-\mathrm{i}\\\mathrm{i}&0\end{bmatrix},\qquad
\sigma_z=\begin{bmatrix}1&0\\0&-1\end{bmatrix}
$$
are called the **Pauli matrices**. The spin operator of a single electron is $\hat{\boldsymbol{S}}=\frac{\hbar}{2}(\sigma_x,\sigma_y,\sigma_z)$.

The representation used here is that of the two eigenstates of $\hat S_z$, spin up and spin down, written $\alpha$ and $\beta$ (or $\uparrow$, $\downarrow$):

$$
\Big\vert m_s=\tfrac12\Big\rangle=\vert\alpha\rangle=\begin{bmatrix}1\\0\end{bmatrix},\qquad
\Big\vert m_s=-\tfrac12\Big\rangle=\vert\beta\rangle=\begin{bmatrix}0\\1\end{bmatrix},
$$
which are orthonormal: $\langle\alpha\vert\alpha\rangle=\langle\beta\vert\beta\rangle=1$ and $\langle\alpha\vert\beta\rangle=0$. Direct matrix multiplication gives

$$
\sigma_x\alpha=\beta,\quad\sigma_y\alpha=\mathrm{i}\beta,\quad\sigma_z\alpha=\alpha;\qquad
\sigma_x\beta=\alpha,\quad\sigma_y\beta=-\mathrm{i}\alpha,\quad\sigma_z\beta=-\beta .
\tag{4.9}
$$
Hence $\hat S_z\alpha=\frac\hbar2\alpha$ and $\hat S_z\beta=-\frac\hbar2\beta$. Since the square of each Pauli matrix is the identity,

$$
\hat{\boldsymbol{S}}^2=\frac{\hbar^2}{4}(\sigma_x^2+\sigma_y^2+\sigma_z^2)=\frac{3\hbar^2}{4}\begin{bmatrix}1&0\\0&1\end{bmatrix},
$$
which gives $s(s+1)\hbar^2=\frac34\hbar^2$ on any spin state, consistent with the properties of angular momentum.

### 4.4.3. Spin of a Two-Electron System: Singlet and Triplet States

The total spin operator of two electrons is $\hat{\boldsymbol{S}}=\hat{\boldsymbol{S}}_1+\hat{\boldsymbol{S}}_2$ with $\hat S_z=\hat S_{1z}+\hat S_{2z}$, the subscripts labeling the electrons. Each operator acts only on the spin function of its own electron. Each of the two electrons has the two states $\alpha$ and $\beta$, giving four product functions:

$$
\alpha(1)\alpha(2),\qquad\beta(1)\beta(2),\qquad\alpha(1)\beta(2),\qquad\beta(1)\alpha(2).
$$
All are eigenfunctions of $\hat S_z$, with eigenvalues $\hbar$, $-\hbar$, $0$, and $0$, respectively; for example,

$$
\hat S_z\,\alpha(1)\alpha(2)=\big[\hat S_{1z}\alpha(1)\big]\alpha(2)+\alpha(1)\big[\hat S_{2z}\alpha(2)\big]=\hbar\,\alpha(1)\alpha(2).
$$
Now consider $\hat{\boldsymbol{S}}^2=\hat{\boldsymbol{S}}_1^2+\hat{\boldsymbol{S}}_2^2+2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2$. Each of the first two terms gives $\frac34\hbar^2$, and the cross term is

$$
2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2=\frac{\hbar^2}{2}\big(\sigma_{1x}\sigma_{2x}+\sigma_{1y}\sigma_{2y}+\sigma_{1z}\sigma_{2z}\big).
$$
Evaluating term by term with Eq. (4.9):

$$
\begin{aligned}
2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2\,\alpha(1)\alpha(2)&=\frac{\hbar^2}{2}\big[\beta\beta+(\mathrm{i}\beta)(\mathrm{i}\beta)+\alpha\alpha\big]=\frac{\hbar^2}{2}\alpha(1)\alpha(2),\\
2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2\,\alpha(1)\beta(2)&=\frac{\hbar^2}{2}\big[\beta\alpha+(\mathrm{i}\beta)(-\mathrm{i}\alpha)-\alpha\beta\big]=\frac{\hbar^2}{2}\big[2\beta(1)\alpha(2)-\alpha(1)\beta(2)\big],
\end{aligned}
$$
(electron labels are omitted inside the brackets; the first factor belongs to electron 1). Hence $\hat{\boldsymbol{S}}^2\alpha(1)\alpha(2)=(\frac34+\frac34+\frac12)\hbar^2\alpha(1)\alpha(2)=2\hbar^2\alpha(1)\alpha(2)$, and likewise $\hat{\boldsymbol{S}}^2\beta(1)\beta(2)=2\hbar^2\beta(1)\beta(2)$: these correspond to $S(S+1)=2$, that is, $S=1$ and $M_S=\pm1$. But $\alpha(1)\beta(2)$ and $\beta(1)\alpha(2)$ are not eigenfunctions of $\hat{\boldsymbol{S}}^2$, because the cross term turns one into the other. The expression above suggests taking their symmetric and antisymmetric combinations:

$$
2\hat{\boldsymbol{S}}_1\cdot\hat{\boldsymbol{S}}_2\,\frac{\alpha\beta\pm\beta\alpha}{\sqrt2}=\frac{\hbar^2}{2}\cdot\frac{(2\beta\alpha-\alpha\beta)\pm(2\alpha\beta-\beta\alpha)}{\sqrt2}
=\begin{cases}\dfrac{\hbar^2}{2}\,\dfrac{\alpha\beta+\beta\alpha}{\sqrt2},\\[2ex]-\dfrac{3\hbar^2}{2}\,\dfrac{\alpha\beta-\beta\alpha}{\sqrt2}.\end{cases}
$$
The symmetric combination thus has $\hat{\boldsymbol{S}}^2$ eigenvalue $(\frac32+\frac12)\hbar^2=2\hbar^2$ ($S=1$), and the antisymmetric combination $(\frac32-\frac32)\hbar^2=0$ ($S=0$); both have $M_S=0$.

**Definition 4.4.3** The eigenstates of the total spin of a two-electron system fall into two classes. The three states with total spin $S=1$,

$$
\chi_{1,1}=\alpha(1)\alpha(2),\qquad
\chi_{1,0}=\frac{1}{\sqrt2}\big[\alpha(1)\beta(2)+\beta(1)\alpha(2)\big],\qquad
\chi_{1,-1}=\beta(1)\beta(2)
$$
($M_S=1,0,-1$), are called **triplet states**; all are symmetric under exchange of the two electrons. The state with total spin $S=0$,

$$
\chi_{0,0}=\frac{1}{\sqrt2}\big[\alpha(1)\beta(2)-\beta(1)\alpha(2)\big],
$$
is called the **singlet state**; it is antisymmetric under exchange of the two electrons.

The singlet and triplet states form a complete orthonormal basis of two-electron spin states. The "multiplicity" $2S+1$ equals the number of values $M_S$ can take, which is the origin of the left superscript of term symbols ([6.2.6](/6.2.6)). Equivalently, one can write the $4\times4$ matrix of $\hat{\boldsymbol{S}}^2$ in the representation of the four product functions and diagonalize it to obtain the same result (Question 4). Note that $\alpha(1)\beta(2)$ does not represent a definite state of "two electrons with opposite spins": a spin-paired electron pair is in the antisymmetric singlet state $\chi_{0,0}$, and the triplet state $\chi_{1,0}$, although it has $M_S=0$, is a state of "parallel spins" (total spin $S=1$). The next chapter shows that the exchange symmetry of the spin state determines, through the Pauli principle, the symmetry of the spatial wave function and hence the energy.

## Summary

- The Schrödinger equation of a hydrogen-like atom separates into center-of-mass translation and relative motion. Separating variables in the central field, the angular part is a spherical harmonic (as for the rigid rotor) and the radial part is governed by the effective potential (4.2), with solution (4.3).
- Results of the solution:

  | Item | Result |
  |---|---|
  | Wave function | $\psi_{nlm_l}=R_{nl}(r)Y_l^{m_l}(\theta,\varphi)$ |
  | Energy levels | $E_n=-\frac{Z^2}{2n^2}E_{\mathrm{h}}$ ($\mu\approx m_{\mathrm{e}}$), degeneracy $n^2$ |
  | Quantum numbers | $n=1,2,\dots$; $l=0,\dots,n-1$; $m_l=0,\pm1,\dots,\pm l$ |
  | Nodes | $l$ angular, $n-l-1$ radial, $n-1$ in all |
  | Expectation values | $\langle r\rangle=\frac{a_0}{2Z}[3n^2-l(l+1)]$, $\langle1/r\rangle=Z/(n^2a_0)$ |
  | Virial theorem | Coulomb systems $2\langle T\rangle=-\langle V\rangle$, $E=-\langle T\rangle$ (Theorem 4.2.1) |

- The radial distribution function $P(r)=r^2R_{nl}^2$ has $n-l$ maxima; the most probable radius of the hydrogen 1s orbital is $a_0$ (Example 4.3.1). Orbitals with $l=n-1$ have no radial node and are relatively contracted, giving rise to the quantum primogenic effect (Definition 4.3.1).
- Complex orbitals are eigenfunctions of $\hat L_z$ and suit atoms and linear molecules; real orbitals ($\mathrm{p}_x$, $\mathrm{d}_{xy}$, …) are combinations of $\pm m_l$, with subscripts giving the Cartesian form of the angular part.
- The electron has spin $s=\frac12$, $m_s=\pm\frac12$; a spin orbital is the product of a spatial orbital and a spin function (Definition 4.4.1); the spin operator is $\hat{\boldsymbol{S}}=\frac\hbar2\boldsymbol{\sigma}$ (Definition 4.4.2).
- Two-electron spin states: triplet states ($S=1$, symmetric under exchange) and the singlet state ($S=0$, antisymmetric under exchange) (Definition 4.4.3).

## Questions

1. Verify in atomic units that the ground state of the hydrogen atom satisfies the uncertainty relation $\Delta x\,\Delta p_x\ge\frac12$.

   **Answer** The ground state $\psi_{100}=\pi^{-1/2}\mathrm{e}^{-r}$ is spherically symmetric, so $\langle x\rangle=0$ and $\langle x^2\rangle=\frac13\langle r^2\rangle=\frac13\int_0^\infty4r^4\mathrm{e}^{-2r}\,\mathrm{d}r=\frac13\cdot3=1$, hence $\Delta x=1$. Since $\hat p_x\psi_{100}=-\mathrm{i}\,\partial_x\psi_{100}=\mathrm{i}\frac{x}{r}\psi_{100}$, the integrand is odd and $\langle p_x\rangle=0$. By spherical symmetry $\langle p_x^2\rangle=\frac13\langle p^2\rangle=\frac23\langle T\rangle$, and by the virial theorem $\langle T\rangle=-E=\frac12$, so $\langle p_x^2\rangle=\frac13$ and $\Delta p_x=1/\sqrt3$. Therefore $\Delta x\,\Delta p_x=1/\sqrt3\approx0.577>\frac12$.

2. For a given $n$, why does $\langle r\rangle$ decrease as $l$ increases while $\langle1/r\rangle$ is independent of $l$? Is there a contradiction?

   **Answer** There is none. $\langle r\rangle$ decreases with increasing $l$ according to Eq. (4.7), because there are fewer radial nodes and the radial distribution is concentrated into a single peak; orbitals of small $l$ have an outer peak reaching farther out as well as inner peaks close to the nucleus. $\langle1/r\rangle$ is more sensitive to small $r$, and the contribution of the inner peaks exactly compensates that of the outer peak, so the result depends only on $n$. This is the necessary consequence of the fact that in a Coulomb potential the energy depends only on $n$ (virial theorem). The two expectation values measure different "moments" of the distribution.

3. Find the eigenvalues and eigenstates of $\sigma_x$ and explain what they mean for measurement.

   **Answer** $\det(\sigma_x-\lambda I)=\lambda^2-1=0$ gives $\lambda=\pm1$, that is, $\hat S_x=\pm\frac\hbar2$. Substituting back into the eigenvalue equation gives $b=\pm a$; after normalization, $\vert\uparrow\rangle_x=\frac{1}{\sqrt2}(\alpha+\beta)$ and $\vert\downarrow\rangle_x=\frac{1}{\sqrt2}(\alpha-\beta)$. Similarly, the eigenstates of $\sigma_y$ are $\frac{1}{\sqrt2}(\alpha\pm\mathrm{i}\beta)$. An electron with a definite $x$ component of spin therefore yields $\pm\frac\hbar2$ with 50% probability each when the $z$ component is measured, and vice versa: $\hat S_x$ and $\hat S_z$ do not commute, so a spin state can be labeled only by the total spin and the component along one direction.

4. With $\alpha\alpha,\ \alpha\beta,\ \beta\alpha,\ \beta\beta$ as a basis, write the matrix of $\hat{\boldsymbol{S}}^2$ for a two-electron system and find its eigenvalues and eigenvectors.

   **Answer** From the calculation of Section 4.4.3, $\hat{\boldsymbol{S}}^2/\hbar^2$ multiplies $\alpha\alpha$ and $\beta\beta$ by 2, takes $\alpha\beta$ to $\alpha\beta+\beta\alpha$, and takes $\beta\alpha$ to $\alpha\beta+\beta\alpha$. The matrix is

   $$
   \hat{\boldsymbol{S}}^2=\hbar^2\begin{bmatrix}2&0&0&0\\0&1&1&0\\0&1&1&0\\0&0&0&2\end{bmatrix}.
   $$
   The middle $2\times2$ block $\begin{bmatrix}1&1\\1&1\end{bmatrix}$ has eigenvalues 2 and 0, with eigenvectors $\frac{1}{\sqrt2}(1,1)$ and $\frac{1}{\sqrt2}(1,-1)$. So the eigenvalue $2\hbar^2$ is threefold degenerate ($\alpha\alpha$, $\frac{1}{\sqrt2}(\alpha\beta+\beta\alpha)$, $\beta\beta$: the triplet states), and there is one eigenvalue 0 ($\frac{1}{\sqrt2}(\alpha\beta-\beta\alpha)$: the singlet state).

5. Using the radial distribution function, compare the most probable radius and the ionization energy of the 1s electron of $\ce{He+}$ with those of H.

   **Answer** The most probable radius of a hydrogen-like 1s orbital is $a_0/Z$; for $\ce{He+}$, with $Z=2$, it is $a_0/2\approx26\,\mathrm{pm}$, half that of hydrogen. The ionization energy is $Z^2\times13.6\,\mathrm{eV}=54.4\,\mathrm{eV}$, four times that of hydrogen. Increasing the nuclear charge contracts the orbital as $1/Z$ and lowers the energy as $Z^2$.
