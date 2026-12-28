---
title: The Helium Atom and Many-Electron Atoms
description: Perturbative and variational treatments of the helium ground state (effective nuclear charge 27/16), Coulomb and exchange integrals in excited states, the Fermi hole and the helium spectrum; the Pauli principle and Slater determinants; the independent-particle approximation, the central-field approximation, the screening model, the Hartree and Hartree–Fock self-consistent field methods, Koopmans' theorem and periodicity.
source_hash: b214348c03a5
---

The helium atom has only one electron more than hydrogen, yet the electron–electron repulsion $1/r_{12}$ means that the Schrödinger equation can no longer be separated, and from here on only approximate solutions are available. This chapter uses helium as the model for building the whole set of approximation schemes for many-electron atoms. We find the ground state with the perturbation theory and variational method of Chapter 3 ([6.2.3](/6.2.3)), which introduces the orbital approximation and the effective nuclear charge; the excited states lead to Coulomb integrals, exchange integrals, and the Fermi hole; and from the half of the states that are "missing" in the helium spectrum we infer another postulate of quantum mechanics, the Pauli principle, together with its mathematical expression, the Slater determinant. Finally, we extend these tools to general many-electron atoms: the independent-particle approximation, the central-field approximation, the screening model, and the self-consistent field method, and use them to understand electron configurations and periodicity (the qualitative picture is given in [6.1.2](/6.1.2)). The electron spin and the singlet and triplet states used here were introduced in the previous chapter ([6.2.4](/6.2.4#sec-4.4)); the extension of the Hartree–Fock method to molecules, and the quantum-chemical methods that go beyond it, are treated in [6.2.14](/6.2.14).

## 5.1. The Ground State of Helium

### 5.1.1. The Hamiltonian

With the nucleus at rest (the nuclear mass is much larger than the electron mass; the Born–Oppenheimer approximation of [6.2.7](/6.2.7) makes this point precise), the Hamiltonian for the electrons of the helium atom ($Z=2$) is

$$
\hat H=-\frac{\hbar^2}{2m_{\mathrm{e}}}\big(\nabla_1^2+\nabla_2^2\big)-\frac{2e^2}{4\pi\varepsilon_0r_1}-\frac{2e^2}{4\pi\varepsilon_0r_2}+\frac{e^2}{4\pi\varepsilon_0r_{12}},
$$
where $r_{12}=\lvert\boldsymbol{r}_1-\boldsymbol{r}_2\rvert$. In atomic units ([6.2.1](/6.2.1): $\hbar=e=m_{\mathrm{e}}=4\pi\varepsilon_0=1$, with length unit $a_0$ and energy unit $E_{\mathrm{h}}\approx27.211\,\mathrm{eV}$) the expression becomes much simpler:

$$
\hat H=-\frac12\nabla_1^2-\frac12\nabla_2^2-\frac{2}{r_1}-\frac{2}{r_2}+\frac{1}{r_{12}} .
\tag{5.1}
$$
In atomic units the ground-state energy of hydrogen is $-\frac12E_{\mathrm{h}}$, and the Rydberg constant corresponds to $\frac12E_{\mathrm{h}}$. Physical quantities appear to lose their dimensions (which can always be restored), so dimensional analysis can no longer be used to check formulas.

### 5.1.2. The Orbital Approximation and First-Order Perturbation Theory

The wavefunction $\Psi(\boldsymbol{r}_1,\boldsymbol{r}_2)$ (capital letters denote many-electron wavefunctions) depends on six coordinates, and an exact solution is practically impossible. The simplest approximation treats the electron repulsion $1/r_{12}$ as a perturbation, with the reference system

$$
\hat H^{(0)}=\hat h_1+\hat h_2,\qquad \hat h_i=-\frac12\nabla_i^2-\frac{2}{r_i},
$$
which is the sum of two independent hydrogen-like atoms ($Z=2$).

**Theorem 5.1.1** Suppose the Hamiltonian of a system is $\hat H=\hat H_1+\hat H_2+\cdots+\hat H_n$, where each $\hat H_i$ involves its own independent variables, and $\hat H_i\psi_i=E_i\psi_i$. Then

$$
\Psi=\psi_1\psi_2\cdots\psi_n,\qquad E=E_1+E_2+\cdots+E_n
$$
are an eigenfunction and the corresponding eigenvalue of $\hat H$.

**Proof** Since $\hat H_i$ acts only on $\psi_i$, we have $\hat H\Psi=\sum_i\psi_1\cdots(\hat H_i\psi_i)\cdots\psi_n=\sum_iE_i\Psi=E\Psi$. $\square$

The product form $\Psi=\psi_1\psi_2\cdots\psi_n$ is called the *Hartree product*.

**Definition 5.1.1** Approximating the true many-electron wavefunction by a product of one-electron wavefunctions (orbitals), $\Psi(\boldsymbol{r}_1,\dots,\boldsymbol{r}_N)=\prod_{i=1}^N\psi_i(\boldsymbol{r}_i)$, is called the **orbital approximation**.

If the electron repulsion is neglected, the helium wavefunction is simply the product of two hydrogen-like orbitals with $Z=2$, $\Psi^{(0)}=\psi_{n_1l_1m_{l1}}(\boldsymbol{r}_1)\psi_{n_2l_2m_{l2}}(\boldsymbol{r}_2)$, with energy $E^{(0)}=-2\big(\frac{1}{n_1^2}+\frac{1}{n_2^2}\big)$. For the $1\mathrm{s}^2$ ground state, $E^{(0)}=-4\,E_{\mathrm{h}}$. The first-order energy correction is the expectation value of the perturbation in the zeroth-order wavefunction.

**Definition 5.1.2** The integral

$$
J=\Big\langle\psi_a(1)\psi_b(2)\Big\vert\frac{1}{r_{12}}\Big\vert\psi_a(1)\psi_b(2)\Big\rangle=\int\frac{\lvert\psi_a(\boldsymbol{r}_1)\rvert^2\,\lvert\psi_b(\boldsymbol{r}_2)\rvert^2}{r_{12}}\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2
$$
is called the **Coulomb integral** between the orbitals $a$ and $b$.

Since $\lvert\psi_a(\boldsymbol{r}_1)\rvert^2$ and $\lvert\psi_b(\boldsymbol{r}_2)\rvert^2$ are the probability densities for finding electrons 1 and 2 at $\boldsymbol{r}_1$ and $\boldsymbol{r}_2$, the integrand is the classical electrostatic repulsion between the charge in the volume elements $\mathrm{d}\tau_1$ and $\mathrm{d}\tau_2$. Thus $J$ is the total repulsion energy between the electron clouds of the two orbitals, and it is always positive. For the hydrogen-like 1s orbital with nuclear charge $Z$ it can be evaluated analytically, $J_{1\mathrm{s}1\mathrm{s}}=\frac58Z$, which for helium is $\frac54E_{\mathrm{h}}$. The ground-state energy is therefore

$$
E\approx E^{(0)}+E^{(1)}=-4+\frac54=-\frac{11}{4}\,E_{\mathrm{h}}=-2.75\,E_{\mathrm{h}}\approx-74.8\,\mathrm{eV}.
$$
The experimental value is the negative of the sum of the first and second ionization energies of helium, $-(24.587+54.418)\,\mathrm{eV}=-79.005\,\mathrm{eV}=-2.9034\,E_{\mathrm{h}}$ (about $-7623\,\mathrm{kJ\,mol^{-1}}$). The idea is sound, but the error is about 5%: the perturbation $1/r_{12}$ is not small, and first-order perturbation theory is not reliable enough.

### 5.1.3. The Variational Method: Effective Nuclear Charge

One electron partly cancels the attraction of the nucleus for the other. We build this into the trial function: keep a product of 1s orbitals, but replace the nuclear charge by an adjustable parameter $\zeta$,

$$
\Psi=\phi_{1\mathrm{s}}(1)\phi_{1\mathrm{s}}(2)=\frac{\zeta^3}{\pi}\mathrm{e}^{-\zeta(r_1+r_2)} .
$$
This is the ground state of two hydrogen-like atoms with nuclear charge $\zeta$, so we rewrite Eq. (5.1) as

$$
\hat H=\Big(-\frac12\nabla_1^2-\frac{\zeta}{r_1}\Big)+\Big(-\frac12\nabla_2^2-\frac{\zeta}{r_2}\Big)+\frac{\zeta-2}{r_1}+\frac{\zeta-2}{r_2}+\frac{1}{r_{12}},
$$
and evaluate the variational energy $E(\zeta)=\langle\Psi\vert\hat H\vert\Psi\rangle$ (the **Rayleigh quotient**; $\Psi$ is normalized) term by term:

- each of the first two terms is the hydrogen-like ground-state energy for nuclear charge $\zeta$, $-\frac12\zeta^2$;
- by the virial theorem ([6.2.4](/6.2.4#thm-4.2.1)), the hydrogen-like ground state with nuclear charge $\zeta$ has $\langle-\zeta/r\rangle=2E=-\zeta^2$, so $\langle1/r_i\rangle=\zeta$, and the two middle terms together give $2(\zeta-2)\zeta$;
- the last term is the 1s–1s Coulomb integral for nuclear charge $\zeta$, $\frac58\zeta$.

Altogether,

$$
E(\zeta)=-\zeta^2+2\zeta(\zeta-2)+\frac58\zeta=\zeta^2-\frac{27}{8}\zeta .
\tag{5.2}
$$
By the variational principle ([6.2.3](/6.2.3)), $E(\zeta)$ is an upper bound to the true ground-state energy. Setting $\mathrm{d}E/\mathrm{d}\zeta=0$ gives the optimal parameter

$$
\zeta=\frac{27}{16}=1.6875,\qquad E=-\Big(\frac{27}{16}\Big)^2\approx-2.848\,E_{\mathrm{h}}\approx-77.49\,\mathrm{eV}.
$$
This is closer to experiment than first-order perturbation theory ($-2.75\,E_{\mathrm{h}}$). The result $\zeta<Z$ has a clear physical meaning: the nuclear charge felt by each electron is screened by the other electron by $\frac{5}{16}$. Thus $\zeta$ is the **effective nuclear charge**, an idea that §5.5 extends to all many-electron atoms.

![Variational energy of helium, $E(\zeta)=\zeta^2-\frac{27}{8}\zeta$ (atomic units). The point $\zeta=Z=2$ reproduces the first-order perturbation result; the minimum is at $\zeta=27/16$; the dashed line is the exact nonrelativistic energy, $-2.9037\,E_{\mathrm{h}}$, above which all trial energies lie](./plots/helium-variation.py)

## 5.2. Excited States of Helium

The excited states reveal new physics. In the first excited state the two electrons occupy different orbitals $a$ and $b$ (for example 1s and 2s), and the orbital approximation gives two functions,

$$
a(1)b(2)\qquad\text{and}\qquad b(1)a(2),
$$
which are degenerate in the reference system $\hat H^{(0)}$, both with energy $E_a+E_b$. Using these two orthonormal functions as a basis for a linear variation calculation (the Ritz method, [6.2.3](/6.2.3)), the matrix elements are

$$
\begin{aligned}
H_{11}&=\Big\langle a(1)b(2)\Big\vert\hat h_1+\hat h_2+\frac{1}{r_{12}}\Big\vert a(1)b(2)\Big\rangle=E_a+E_b+J=H_{22},\\
H_{12}&=\Big\langle a(1)b(2)\Big\vert\hat h_1+\hat h_2+\frac{1}{r_{12}}\Big\vert b(1)a(2)\Big\rangle=\Big\langle a(1)b(2)\Big\vert\frac{1}{r_{12}}\Big\vert b(1)a(2)\Big\rangle=H_{21},
\end{aligned}
$$
where the one-electron operators do not contribute to $H_{12}$ because $a$ and $b$ are orthogonal.

**Definition 5.2.1** The integral

$$
K=\Big\langle a(1)b(2)\Big\vert\frac{1}{r_{12}}\Big\vert b(1)a(2)\Big\rangle=\int\frac{\psi_a^*(\boldsymbol{r}_1)\psi_b^*(\boldsymbol{r}_2)\,\psi_b(\boldsymbol{r}_1)\psi_a(\boldsymbol{r}_2)}{r_{12}}\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2
$$
is called the **exchange integral** between the orbitals $a$ and $b$.

Like the Coulomb integral, the exchange integral is positive. The secular determinant

$$
\begin{vmatrix}E_a+E_b+J-E&K\\K&E_a+E_b+J-E\end{vmatrix}=0
$$
gives

$$
E_\pm=E_a+E_b+J\pm K,\qquad
\Psi_\pm(1,2)=\frac{1}{\sqrt2}\big[a(1)b(2)\pm b(1)a(2)\big].
\tag{5.3}
$$
The electron repulsion lifts the degeneracy of the reference system, and the energies of the two linear combinations differ by $2K$. On exchanging the two electrons, $\Psi_+$ is symmetric and $\Psi_-$ antisymmetric:

$$
\Psi_\pm(2,1)=\pm\Psi_\pm(1,2).
$$
This symmetry is of the utmost importance.

The exchange integral has no classical analogue and should be regarded as a quantum-mechanical correction to the Coulomb integral. We can understand it by examining the probability that the two electrons come close together. At $\boldsymbol{r}_1=\boldsymbol{r}_2$ we have $\Psi_-=0$, so the probability of finding both electrons at the same point vanishes; $\Psi_+$, by contrast, not only does not vanish but gives a higher probability than the simple product.

**Definition 5.2.2** In a spatial wavefunction that is antisymmetric under exchange, the region in which the probability density $\lvert\Psi\rvert^2$ tends to zero as the two electrons approach each other ($\boldsymbol{r}_1\approx\boldsymbol{r}_2$) is called the **Fermi hole**.

The Fermi hole is a purely quantum-mechanical effect arising from the exchange symmetry of the wavefunction and is unrelated to the electrons' charge: even "uncharged electrons" would have a Fermi hole. Because of it, the electrons in $\Psi_-$ tend to avoid each other and the repulsion energy drops from $J$ to $J-K$, whereas the electrons in $\Psi_+$ tend to approach each other and the repulsion energy rises to $J+K$.

![Two-particle probability density for two particles in a one-dimensional box occupying the $n=1$ ($a$) and $n=2$ ($b$) orbitals. Left and middle: distributions of $\lvert\Psi_+\rvert^2$ and $\lvert\Psi_-\rvert^2$ over $(x_1,x_2)$, with the dashed line $x_1=x_2$; $\Psi_-$ vanishes on the diagonal. Right: probability density of the interparticle separation; at small separations $\Psi_-$ is depleted (the Fermi hole), while $\Psi_+$ is largest there](./plots/fermi-hole.py)

## 5.3. The Helium Spectrum

So far we know that the ground state $1\mathrm{s}^2$ has only one spatial function, with energy $2E_{1\mathrm{s}}+J$ (both perturbation and variational results have this form), and that an excited configuration $a^1b^1$ has two states $\Psi_\pm$ separated in energy by $2K$, a splitting that should be visible in the spectrum. Exciting both electrons at once requires more than the ionization energy, so we need only consider singly excited configurations $1\mathrm{s}^1n l^1$: $1\mathrm{s}^12\mathrm{s}^1$ gives S states, $1\mathrm{s}^12\mathrm{p}^1$ gives P states, and so on.

We must also consider the selection rules. The **transition dipole moment** between $\Psi_+$ and $\Psi_-$ is

$$
\boldsymbol{p}_{+-}=-e\int\Psi_+^*(\boldsymbol{r}_1,\boldsymbol{r}_2)\,(\boldsymbol{r}_1+\boldsymbol{r}_2)\,\Psi_-(\boldsymbol{r}_1,\boldsymbol{r}_2)\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2 .
$$
The two-electron electric dipole operator $-e(\boldsymbol{r}_1+\boldsymbol{r}_2)$ is symmetric under exchange, so the integrand is antisymmetric. The value of the integral cannot depend on how the integration variables are named (interchanging $\boldsymbol{r}_1$ and $\boldsymbol{r}_2$ leaves the integral unchanged), so it must be zero: electric-dipole transitions can occur only between states whose spatial wavefunctions have the same exchange symmetry.

Now add spin. The total spin of two electrons is $S=1$ (triplet, symmetric under exchange) or $S=0$ (singlet, antisymmetric under exchange) ([6.2.4](/6.2.4#sec-4.4.3)). The electric dipole operator does not involve spin, so judging from the spatial part and the selection rules alone, both $\Psi_+$ and $\Psi_-$ should occur with singlet and triplet spin states, that is, each excited configuration should have four kinds of state: $\Psi_+$ singlet, $\Psi_+$ triplet, $\Psi_-$ singlet, and $\Psi_-$ triplet.

The experimental spectrum indeed separates into two sets of states with no transitions between them: *parahelium*, containing only singlet states, and *orthohelium*, containing only triplet states. Historically they were taken to be two different kinds of helium. Analysis shows, however, that

$$
\text{every }\Psi_+\text{ is a singlet and every }\Psi_-\text{ is a triplet.}
$$
Half of the expected states do not exist. For example, $1\mathrm{s}^12\mathrm{p}^1$ has only $^1\mathrm{P}$ ($\Psi_+$) and $^3\mathrm{P}$ ($\Psi_-$), and the triplet lies lower ($E_-=E_a+E_b+J-K$); the spatial function of the ground state $1\mathrm{s}^2$ is symmetric, so it can only be a singlet, $^1\mathrm{S}$. No transitions occur between the two sets of states, which is the selection rule $\Delta S=0$.

![The lowest energy levels of helium (experimental values, with the ground state as zero; broken vertical axis). Singlet states (parahelium) on the left, triplet states (orthohelium) on the right; within a given configuration each triplet lies below the singlet, the difference being $2K$. Arrows mark allowed transitions, which occur only between states of the same multiplicity](./plots/helium-levels.py)

## 5.4. The Pauli Principle and Identical Particles

### 5.4.1. The Pauli Principle

To explain the states missing from the helium spectrum we must introduce a completely new fundamental law of nature. We write out all combinations of spatial and spin parts for $1\mathrm{s}^1n\mathrm{p}^1$:

| Spatial part | $\chi_{0,0}$ (antisymmetric) | $\chi_{1,M_S}$ (symmetric, $M_S=1,0,-1$) |
|---|---|---|
| $\Psi_+$ (symmetric) | $\Psi_+\chi_{0,0}$: observed | $\Psi_+\chi_{1,M_S}$: does not exist |
| $\Psi_-$ (antisymmetric) | $\Psi_-\chi_{0,0}$: does not exist | $\Psi_-\chi_{1,M_S}$: observed |

The observed states have a common feature: their total wavefunctions, including spin, are all antisymmetric under exchange.

**Theorem 5.4.1 (Pauli Principle)** The total wavefunction of a many-electron system, including spin, must be antisymmetric under the exchange of all coordinates (spatial and spin) of any two electrons. More generally, for **identical particles**:

- on exchanging any pair of identical **fermions**, the total wavefunction changes sign, $\Psi(1,2)=-\Psi(2,1)$;
- on exchanging any pair of identical **bosons**, the total wavefunction is unchanged, $\Psi(1,2)=\Psi(2,1)$.

In nonrelativistic quantum mechanics the Pauli principle is an additional postulate (the extra assumption for many-particle systems mentioned in Chapter 1, [6.2.1](/6.2.1)). It has a deeper origin: the spin–statistics theorem of relativistic quantum field theory shows that requiring the energy to be bounded below and causality to hold forces particles with half-integer spin to be antisymmetric and particles with integer spin to be symmetric. For chemistry it is a concise and elegant summary of experimental facts such as the helium spectrum; it profoundly affects the structure and properties of matter, and no violation of it has ever been found.

**Corollary 5.4.1 (Pauli Exclusion Principle)** Two electrons cannot be in the same state (occupy the same spin orbital).

**Proof** Suppose the two electrons have the same spin, say $\alpha(1)\alpha(2)$. The spin function is symmetric, so by Theorem 5.4.1 the spatial function must be antisymmetric, $\frac{1}{\sqrt2}[a(1)b(2)-b(1)a(2)]$. If $a=b$ it vanishes everywhere, and no such state exists. $\square$

Hence two electrons occupying the same spatial orbital must be paired, with opposite spins. Strictly speaking, "opposite spins" does not mean that the spin function is $\alpha(1)\beta(2)$ or $\beta(1)\alpha(2)$ but the antisymmetric singlet $\chi_{0,0}$. This is the origin of the **Pauli exclusion principle** of [5.5.4](/5.5.4#sec-4.3.2): it is the consequence of the Pauli principle within the orbital approximation.

### 5.4.2. Slater Determinants

The total wavefunction of the helium ground state is the product of a symmetric spatial function and the singlet:

$$
\Psi(1,2)=\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\psi_{1\mathrm{s}}(\boldsymbol{r}_2)\cdot\frac{1}{\sqrt2}\big[\alpha(1)\beta(2)-\beta(1)\alpha(2)\big]
=\frac{1}{\sqrt2}\begin{vmatrix}\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\alpha(1)&\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\beta(1)\\\psi_{1\mathrm{s}}(\boldsymbol{r}_2)\alpha(2)&\psi_{1\mathrm{s}}(\boldsymbol{r}_2)\beta(2)\end{vmatrix}.
$$
It can be written more concisely with the spin orbitals ([6.2.4](/6.2.4#def-4.4.1)) $\psi_{1\mathrm{s}}^\alpha(1)=\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\alpha(1)$ and $\psi_{1\mathrm{s}}^\beta(1)=\psi_{1\mathrm{s}}(\boldsymbol{r}_1)\beta(1)$. The **determinant** expresses the antisymmetry neatly: exchanging electrons 1 and 2 exchanges two rows of the determinant, so it changes sign; if the two electrons occupy the same spin orbital, two columns are identical and the determinant vanishes, in agreement with the Pauli exclusion principle.

**Definition 5.4.1** The $N$-electron wavefunction built from $N$ orthonormal spin orbitals $\psi_1,\dots,\psi_N$,

$$
\Psi(1,2,\dots,N)=\frac{1}{\sqrt{N!}}\begin{vmatrix}
\psi_1(1)&\psi_1(2)&\cdots&\psi_1(N)\\
\psi_2(1)&\psi_2(2)&\cdots&\psi_2(N)\\
\vdots&\vdots&&\vdots\\
\psi_N(1)&\psi_N(2)&\cdots&\psi_N(N)
\end{vmatrix}
$$
is called a **Slater determinant**. It is often abbreviated by writing only the diagonal elements, $\Psi=\frac{1}{\sqrt{N!}}\det\lvert\psi_1(1)\psi_2(2)\cdots\psi_N(N)\rvert$.

Here each row belongs to one spin orbital and each column to one electron (the transposed form is equivalent). A Slater determinant is antisymmetric under the exchange of any pair of electrons and vanishes if any two spin orbitals are the same. It is the orbital-approximation wavefunction that satisfies the Pauli principle.

**Example 5.4.1** Write the Slater determinant for the ground configuration $1\mathrm{s}^22\mathrm{s}^1$ of the Li atom.

The three electrons occupy the spin orbitals $\psi_{1\mathrm{s}}^\alpha$, $\psi_{1\mathrm{s}}^\beta$, and $\psi_{2\mathrm{s}}^\alpha$ (we could equally take $\psi_{2\mathrm{s}}^\beta$; the two are degenerate):

$$
\Psi(1,2,3)=\frac{1}{\sqrt{3!}}\begin{vmatrix}
\psi_{1\mathrm{s}}^\alpha(1)&\psi_{1\mathrm{s}}^\alpha(2)&\psi_{1\mathrm{s}}^\alpha(3)\\
\psi_{1\mathrm{s}}^\beta(1)&\psi_{1\mathrm{s}}^\beta(2)&\psi_{1\mathrm{s}}^\beta(3)\\
\psi_{2\mathrm{s}}^\alpha(1)&\psi_{2\mathrm{s}}^\alpha(2)&\psi_{2\mathrm{s}}^\alpha(3)
\end{vmatrix}
=\frac{1}{\sqrt6}\det\big\lvert\psi_{1\mathrm{s}}^\alpha(1)\,\psi_{1\mathrm{s}}^\beta(2)\,\psi_{2\mathrm{s}}^\alpha(3)\big\rvert .
$$
The third electron cannot also enter 1s (two rows would be identical), so it must go into 2s: this is where the second period of the periodic table begins.

:::

If the spin state of two electrons is a symmetric triplet, the spatial function is necessarily antisymmetric and the electrons avoid each other (the Fermi hole). Electrons with parallel spins therefore tend to keep apart, an effect called *spin correlation*. Its direct consequence is that the triplet state arising from a configuration lies lower in energy than the singlet. The reason is not a direct interaction between the spins but that the Pauli principle, through spin correlation, changes the spatial distribution of the electrons and thereby reduces the Coulomb repulsion. This is the physical basis of **Hund's rule** (§5.6, [6.2.6](/6.2.6#sec-6.3)).

## 5.5. Approximations for Many-Electron Atoms

### 5.5.1. The Hamiltonian of a Many-Electron Atom

In atomic units, the electronic Hamiltonian of an $N$-electron atom with nuclear charge $Z$ is

$$
\hat H=\sum_{i=1}^N\Big(-\frac12\nabla_i^2-\frac{Z}{r_i}\Big)+\frac12\sum_{i=1}^N\sum_{j\ne i}\frac{1}{r_{ij}}=\sum_{i=1}^N\hat h_i+\sum_{i<j}\frac{1}{r_{ij}} .
\tag{5.4}
$$
Here $\hat h_i$ contains the kinetic energy of electron $i$ and its attraction to the nucleus; it involves the coordinates of only one electron and is called a one-electron operator. The term $1/r_{ij}$ depends only on the relative coordinates of two electrons and is called a two-electron operator (the nuclear mass is taken to be infinite, so the electron mass $m_{\mathrm{e}}$ is used directly). The tools we have are the hydrogen-like atomic orbitals for nuclear charge $Z$ (with spin added as $1\mathrm{s}\alpha$, $2\mathrm{p}\beta$, and so on) and Slater determinants that satisfy the Pauli principle. But we still have to answer: does the orbital approximation hold for many-electron atoms? If so, how are the orbitals found? And how do the electrons occupy them?

### 5.5.2. The Independent-Particle Approximation

The two-electron operators prevent $\hat H$ from being written as a sum of one-electron operators, so Theorem 5.1.1 cannot be applied directly. We therefore introduce the following approximation.

**Definition 5.5.1** Treating each electron of a many-electron system as moving independently in an effective average potential due to the nucleus and the other electrons is called the **independent-particle approximation**. The average potential felt by electron $i$ is the statistical average, over the states of the other electrons, of their instantaneous interaction with it:

$$
V_i(\boldsymbol{r}_i)=\Big\langle\sum_{j\ne i}\frac{1}{r_{ij}}\Big\rangle_{j},
$$
where the subscript $j$ means averaging over the coordinates of electrons $j$, leaving a function of $\boldsymbol{r}_i$ only.

The independent-particle approximation is also called the mean-field approximation. Then $\hat H\approx\sum_i[\hat h_i+V_i(\boldsymbol{r}_i)]$ is a sum of one-electron operators, the orbital approximation applies, and we obtain the one-electron Schrödinger equation

$$
\big[\hat h_i+V_i(\boldsymbol{r}_i)\big]\psi_i(\boldsymbol{r}_i)=\varepsilon_i\psi_i(\boldsymbol{r}_i).
\tag{5.5}
$$
Its solutions $\psi_i$ are the wavefunctions of a single electron moving in the average potential, that is, (atomic) orbitals, and the eigenvalues $\varepsilon_i$ are called orbital energies. The total energy is not simply the sum of the orbital energies: each $\varepsilon_i$ includes the repulsion between that electron and all the others, so in the sum every pair repulsion is counted twice and must be subtracted once,

$$
E=\sum_i\varepsilon_i-\frac12\sum_i\langle V_i\rangle .
$$
The total wavefunction is written as a Slater determinant of these spin orbitals. The remaining questions are the explicit form of $V_i$, how to solve Eq. (5.5), and which orbitals the $N$ electrons occupy.

### 5.5.3. The Central-Field Approximation

**Definition 5.5.2** Assuming that the average effect of the other electrons on electron $i$ is a spherically symmetric potential centered on the nucleus, $V_i(\boldsymbol{r}_i)\approx V_i(r_i)$, is called the **central-field approximation**.

The one-electron equation

$$
\Big[-\frac12\nabla_i^2-\frac{Z}{r_i}+V_i(r_i)\Big]\psi_i=\varepsilon_i\psi_i
$$
is then still a central-force problem. After separation of variables the angular part is exactly that of the hydrogen-like atom ([6.2.4](/6.2.4#sec-4.1.2)), and the radial equation merely acquires the extra term $V_i(r_i)$. The orbitals of a many-electron atom are therefore still $\psi=R_{nl}(r)Y_l^{m_l}(\theta,\varphi)$, labeled by $n,l,m_l$, and the shapes of s, p, d, and f orbitals are unchanged. But $V_i(r)$ is no longer a $1/r$ potential, so the energy depends on $l$ as well as on $n$ and is written $E_{nl}$: for a given $n$, the larger $l$ is, the higher $E_{nl}$.

### 5.5.4. The Screening Model

To obtain $R_{nl}$ and $E_{nl}$ explicitly we need the form of $V_i(r)$. In 1930 Slater proposed a screening model: the total effect of the repulsion of the other electrons on electron $i$ is equivalent to a spherically symmetric electrostatic field centered on the nucleus, that is, it cancels part of the nuclear charge. The repulsion of electron $j$ on electron $i$ is approximated by

$$
V_j(r_i)=\frac{\sigma_j}{r_i},
$$
equivalent to placing a charge $-\sigma_j$ at the nucleus, and the total **shielding constant** is $\sigma=\sum_{j\ne i}\sigma_j$. The one-electron equation takes the hydrogen-like form

$$
\Big(-\frac12\nabla_i^2-\frac{Z-\sigma}{r_i}\Big)\psi_i=\varepsilon_i\psi_i,\qquad
\varepsilon_i=-\frac{Z_{\mathrm{eff}}^2}{2n^2},\quad Z_{\mathrm{eff}}=Z-\sigma ,
$$
where $Z_{\mathrm{eff}}$ is the **effective nuclear charge** (the value $\zeta=27/16$ for helium is one example). Since $\sigma$ depends on both $n$ and $l$, so does the orbital energy. An empirical recipe for estimating $\sigma$ is **Slater's rules** ([6.1.2](/6.1.2#sec-2.3.1)). The influence of $n$ and $l$ can be understood from two effects:

1. **Shielding effect**: the farther an electron is from the nucleus, the more it is shielded by inner electrons, the smaller $Z_{\mathrm{eff}}$, and the higher the energy. For a given $l$, $\langle r\rangle$ increases with $n$ ([6.2.4](/6.2.4#sec-4.2.3)), so $E_{1\mathrm{s}}<E_{2\mathrm{s}}<E_{3\mathrm{s}}<\cdots$. But if one considered $\langle r\rangle$ alone, for a given $n$ a larger $l$ means a smaller $\langle r\rangle$ and should give a lower energy, contrary to fact.
2. **Penetration effect**: the radial distribution function has $n-l$ peaks. For a given $n$, the smaller $l$ is, the more peaks there are, and the innermost peak penetrates deeper, closer to the nucleus. This peak is small but almost unshielded, so its potential energy is very low. Hence for a given $n$, $E_{n\mathrm{s}}<E_{n\mathrm{p}}<E_{n\mathrm{d}}<E_{n\mathrm{f}}$.

When $n$ and $l$ vary together, Xu Guangxian summarized the following approximate rules from spectroscopic data:

- for the outer electrons of atoms, the larger $n+0.7l$, the higher the energy;
- for the outer electrons of ions, the larger $n+0.4l$, the higher the energy;
- for the deeper inner electrons of atoms or ions, the energy is determined essentially by $n$.

Orbitals with the same integer part of $n+0.7l$ are grouped into one energy-level group, with the grouping and order

$$
\lvert1\mathrm{s}\rvert\;2\mathrm{s},2\mathrm{p}\;\vert\;3\mathrm{s},3\mathrm{p}\;\vert\;4\mathrm{s},3\mathrm{d},4\mathrm{p}\;\vert\;5\mathrm{s},4\mathrm{d},5\mathrm{p}\;\vert\;6\mathrm{s},4\mathrm{f},5\mathrm{d},6\mathrm{p}\;\vert\;7\mathrm{s},5\mathrm{f},6\mathrm{d},\dots
$$
(for example, $3\mathrm{d}$ has $3+1.4=4.4$ and belongs to the same group as 4s and 4p), and each group corresponds to a period of the periodic table. The rule is crude but very useful. Orbital energies are, however, also affected by electron occupancy, spin arrangement (electron correlation), and relativistic effects; for instance, in transition-metal ions 3d lies below 4s ([6.1.2](/6.1.2#sec-2.3.1)).

## 5.6. The Self-Consistent Field Method

### 5.6.1. The Hartree Method

The screening model represents the average potential by empirical parameters. In 1928 Hartree proposed computing the average potential directly from the orbitals: the charge distribution of electron $j$ is $\lvert\psi_j\rvert^2$, and its average repulsion on an electron at $\boldsymbol{r}_i$ gives

$$
V_i(\boldsymbol{r}_i)=\sum_{j\ne i}\int\frac{\lvert\psi_j(\boldsymbol{r}_j)\rvert^2}{r_{ij}}\,\mathrm{d}\tau_j .
$$
Substitution into Eq. (5.5) yields the Hartree equations

$$
\Big[-\frac12\nabla_i^2-\frac{Z}{r_i}+\sum_{j\ne i}\int\frac{\lvert\psi_j\rvert^2}{r_{ij}}\,\mathrm{d}\tau_j\Big]\psi_i(\boldsymbol{r}_i)=\varepsilon_i\psi_i(\boldsymbol{r}_i),\qquad i=1,\dots,N .
$$
The potential in these equations depends on the orbitals being sought, so they can only be solved iteratively.

**Algorithm 5.6.1 (Self-Consistent Field Iteration)**

1. Make an initial guess $\psi_j^{(0)}$ for the $N$ normalized orbitals (for example, hydrogen-like orbitals) and compute the average potential $V_i$ from them;
2. solve the one-electron equations to obtain a new set of orbitals $\psi_j^{(1)}$;
3. recompute $V_i$ with the new orbitals, solve again, and repeat (iterate);
4. until the new orbitals (or energy) differ from those at the start of the cycle by less than a set threshold (convergence), at which point the potential generated by the orbitals is consistent with the orbitals themselves.

:::

A potential satisfying this condition is called a self-consistent field, and this way of solving the equations is the *self-consistent field method* (SCF).

### 5.6.2. The Hartree–Fock Method

The Hartree product does not satisfy the Pauli principle. Fock and Slater used a Slater determinant as the total wavefunction instead, which leads to the Hartree–Fock (HF) equations, whose solutions are called HF orbitals; this approach is the *Hartree–Fock method*. Take two electrons as an example, with spin orbitals $\phi_1\eta_1$ and $\phi_2\eta_2$ ($\phi$ is the spatial part and $\eta$ the spin part),

$$
\Psi(1,2)=\frac{1}{\sqrt2}\big[\phi_1(1)\eta_1(1)\,\phi_2(2)\eta_2(2)-\phi_1(2)\eta_1(2)\,\phi_2(1)\eta_2(1)\big].
$$
The average repulsion of the two electrons, $\bar V=\langle\Psi\vert1/r_{12}\vert\Psi\rangle$, expands into four terms. Since $1/r_{12}$ does not involve spin, the spin parts can be integrated separately; the two "direct terms" differ only in the electron labels and are equal, as are the two "cross terms", so

$$
\bar V=\int\frac{\lvert\phi_1(1)\rvert^2\lvert\phi_2(2)\rvert^2}{r_{12}}\,\mathrm{d}\tau
-\langle\eta_1\vert\eta_2\rangle^2\int\frac{\phi_1^*(1)\phi_2^*(2)\,\phi_1(2)\phi_2(1)}{r_{12}}\,\mathrm{d}\tau
=J_{12}-\delta_{\eta_1\eta_2}K_{12}.
$$
The first term is the Coulomb integral. In the second, if the two spins differ the spin functions are orthogonal and the term vanishes; it survives, as the exchange integral, only when the two electrons have the same spin. Hence:

- the exchange integral occurs only between electrons with parallel spins; it reduces the repulsion between them and stabilizes the system, which is the spin correlation of §5.4.2;
- because of spin correlation, electrons in degenerate orbitals occupy different orbitals with parallel spins as far as possible, which is the origin of Hund's rule.

For $N$ electrons, label the occupied spin orbitals by $i,j$, with $\phi_i$ the spatial part:

$$
J_{ij}=\int\frac{\lvert\phi_i(1)\rvert^2\lvert\phi_j(2)\rvert^2}{r_{12}}\,\mathrm{d}\tau_1\mathrm{d}\tau_2,\qquad
K_{ij}=\int\frac{\phi_i^*(1)\phi_j^*(2)\,\phi_i(2)\phi_j(1)}{r_{12}}\,\mathrm{d}\tau_1\mathrm{d}\tau_2,\qquad
h_i=\int\phi_i^*\Big(-\frac12\nabla^2-\frac Zr\Big)\phi_i\,\mathrm{d}\tau .
$$
The energy of a single Slater determinant is

$$
E=\sum_ih_i+\sum_{i<j}\big(J_{ij}-\delta_{ij}^{\uparrow\uparrow}K_{ij}\big),
\tag{5.6}
$$
where $\delta_{ij}^{\uparrow\uparrow}$ equals 1 if the spin orbitals $i$ and $j$ have the same spin and 0 otherwise. The number of $J$ terms equals the number of electron pairs, and the number of nonzero $K$ terms equals the number of pairs with equal spin. The orbital energy of an HF orbital is

$$
\varepsilon_i=h_i+\sum_{j\ne i}\big(J_{ij}-\delta_{ij}^{\uparrow\uparrow}K_{ij}\big),
$$
that is, the electron's kinetic energy and nuclear attraction plus its average repulsion with all the other electrons. Summing the $\varepsilon_i$ counts each pair repulsion twice, so

$$
E=\sum_i\varepsilon_i-\sum_{i<j}\big(J_{ij}-\delta_{ij}^{\uparrow\uparrow}K_{ij}\big).
\tag{5.7}
$$

**Example 5.6.1** Write the total energy of the ground states of Li ($1\mathrm{s}^22\mathrm{s}^1$) and C ($1\mathrm{s}^22\mathrm{s}^22\mathrm{p}^2$, with the two 2p electrons in different p orbitals with parallel spins).

The three spin orbitals of Li are $1\mathrm{s}\alpha$, $1\mathrm{s}\beta$, and $2\mathrm{s}\alpha$, and the electron pairs are $(1\mathrm{s}\alpha,1\mathrm{s}\beta)$, $(1\mathrm{s}\alpha,2\mathrm{s}\alpha)$, and $(1\mathrm{s}\beta,2\mathrm{s}\alpha)$, of which only the second has equal spins:

$$
E_{\mathrm{Li}}=2h_{1\mathrm{s}}+h_{2\mathrm{s}}+J_{1\mathrm{s}1\mathrm{s}}+2J_{1\mathrm{s}2\mathrm{s}}-K_{1\mathrm{s}2\mathrm{s}} .
$$
C has 6 electrons and 15 pairs. Counting them by type ($J_{2\mathrm{p}2\mathrm{p}}$ and $K_{2\mathrm{p}2\mathrm{p}}$ denote integrals between two different 2p orbitals):

$$
\begin{aligned}
E_{\mathrm{C}}={}&2h_{1\mathrm{s}}+2h_{2\mathrm{s}}+2h_{2\mathrm{p}}
+J_{1\mathrm{s}1\mathrm{s}}+4J_{1\mathrm{s}2\mathrm{s}}+4J_{1\mathrm{s}2\mathrm{p}}+J_{2\mathrm{s}2\mathrm{s}}+4J_{2\mathrm{s}2\mathrm{p}}+J_{2\mathrm{p}2\mathrm{p}}\\
&-2K_{1\mathrm{s}2\mathrm{s}}-2K_{1\mathrm{s}2\mathrm{p}}-2K_{2\mathrm{s}2\mathrm{p}}-K_{2\mathrm{p}2\mathrm{p}} .
\end{aligned}
$$
For instance, both 2p electrons are $\alpha$; each has the same spin as $1\mathrm{s}\alpha$ and $2\mathrm{s}\alpha$, giving $2K_{1\mathrm{s}2\mathrm{p}}$ and $2K_{2\mathrm{s}2\mathrm{p}}$, and there is one $K_{2\mathrm{p}2\mathrm{p}}$ between the two of them.

:::

These expressions can be evaluated only after the HF orbitals have been found. The HF equations are likewise solved by the self-consistent field method: starting from initial orbitals, we compute the matrix of the operator in the HF equations (the Fock matrix) in this basis, diagonalize it to obtain new orbitals, compute a new Fock matrix, and iterate to convergence.

### 5.6.3. Koopmans' Theorem and Electron Correlation

HF orbital energies have a direct physical meaning.

**Theorem 5.6.1 (Koopmans' Theorem)** If the electron in spin orbital $k$ is removed from the HF determinant of an $N$-electron system while all other orbitals are kept unchanged, the energy of the resulting $(N-1)$-electron system differs from that of the original by $-\varepsilon_k$. The negative of the energy of an occupied orbital is therefore approximately equal to the ionization energy for removing an electron from it: $I_k\approx-\varepsilon_k$.

**Proof** By Eq. (5.6), removing electron $k$ eliminates precisely $h_k$ and all pairs containing $k$, $\sum_{j\ne k}(J_{kj}-\delta_{kj}^{\uparrow\uparrow}K_{kj})$; their sum is $\varepsilon_k$. $\square$

"The other orbitals are unchanged" neglects the redistribution of the electrons after ionization (orbital relaxation, which makes the true ionization energy smaller), while the HF method itself neglects the electron correlation described below (which makes the true ionization energy larger). The two errors partly cancel, so Koopmans' theorem gives rather good estimates for the highest occupied orbital. For example, the 2p orbital energy of Ne is about $-0.850\,E_{\mathrm{h}}=-23.1\,\mathrm{eV}$, and the experimental first ionization energy is $21.6\,\mathrm{eV}$. Ionization energies measured by photoelectron spectroscopy can therefore be compared with orbital energies ([6.4](/6.4)).

The HF method contains no empirical parameters and is an ab initio, or first-principles, method. But it rests on the independent-particle approximation, in which each electron feels only the average field of the others: electrons with parallel spins already avoid each other because of antisymmetry (the Fermi hole), but electrons with opposite spins do not show any instantaneous mutual avoidance. The part of the electron–electron interaction missing from HF is called *electron correlation*, and the corresponding energy difference $E_{\text{exact}}-E_{\mathrm{HF}}$ is the correlation energy. The HF-limit energy of helium is $-2.8617\,E_{\mathrm{h}}$ and the exact (nonrelativistic) energy is $-2.9037\,E_{\mathrm{h}}$, so the correlation energy is about $-0.042\,E_{\mathrm{h}}\approx-1.1\,\mathrm{eV}$, only 1.4% of the total energy but of the same order of magnitude as chemical reaction energies. Computing electron correlation requires more advanced methods ([6.2.14](/6.2.14)).

## 5.7. Electron Configurations and Periodicity

Once the self-consistent field method has given the atomic orbitals and their energy order, the **electron configuration** of the ground state of an atom is determined by three rules ([6.1.2](/6.1.2#sec-2.3.2)):

- **Pauli exclusion principle**: an atomic orbital holds at most two electrons, with opposite spins (Corollary 5.4.1);
- **aufbau principle** (lowest energy): subject to the Pauli principle, electrons occupy the lowest-energy orbitals available, so that the energy of the whole atom is a minimum;
- **Hund's rule**: in degenerate orbitals, electrons occupy different orbitals as far as possible, with parallel spins (a consequence of the exchange integral, §5.6.2).

The Pauli exclusion principle cannot be violated and takes precedence, followed by the aufbau principle and Hund's rule. In 1869 Mendeleev discovered that the properties of the elements vary periodically with atomic weight, which we can now understand from quantum mechanics: the order in which orbitals are filled is the structure of the periodic table, the energy-level groups correspond to periods, and the type of orbital filled last corresponds to the s, p, d, and f blocks. The periodicity of several properties can be explained semi-quantitatively with the screening model (data and discussion in [6.1.2](/6.1.2#sec-2.4)):

- Atomic radius: by Eq. (4.7), $\langle r\rangle\propto n^2/Z_{\mathrm{eff}}$ for an outer orbital. Across a period $n$ is constant and each additional electron in the same shell adds only about 0.35 of screening, so $Z_{\mathrm{eff}}$ increases and the radius decreases; down a group $n$ increases and the radius increases.
- **Ionization energy**: approximately $-\varepsilon\approx Z_{\mathrm{eff}}^2/(2n^2)$ for the outermost electron. It generally rises across a period as $Z_{\mathrm{eff}}$ increases and falls down a group as $n$ increases; the noble gases are maxima and the alkali metals minima. Filled and half-filled subshells (such as $n\mathrm{p}^3$ in N and P, and $n\mathrm{s}^2$ in Be and Mg) have higher ionization energies than the following element, owing to exchange stabilization and differences in penetration.
- **Electron affinity**: understood much like the ionization energy, but limited by whether the added electron can enter a low-energy orbital: it is largest for the halogens and very small or even negative for the noble gases and elements with $n\mathrm{s}^2$ or $n\mathrm{p}^3$ configurations.

## Summary

- Three approximations for the helium ground state (atomic units; experimental value $-2.9034\,E_{\mathrm{h}}$):

  | Method | Wavefunction | Energy / $E_{\mathrm{h}}$ |
  |---|---|---|
  | Zeroth order (no repulsion) | $1\mathrm{s}(1)1\mathrm{s}(2)$, $Z=2$ | $-4$ |
  | First-order perturbation | as above, $E=2E_{1\mathrm{s}}+J$, $J=\frac58Z$ | $-2.75$ |
  | Variational (Eq. (5.2)) | nuclear charge $\zeta=27/16$ | $-2.848$ |
  | Hartree–Fock limit | optimal 1s orbital | $-2.862$ |

- Excited configuration $a^1b^1$: $E_\pm=E_a+E_b+J\pm K$ (Eq. (5.3)). The Coulomb integral $J$ (Definition 5.1.2) is the classical repulsion between electron clouds, while the exchange integral $K$ (Definition 5.2.1) has no classical counterpart; the spatially antisymmetric $\Psi_-$ has a Fermi hole (Definition 5.2.2) and lies lower.
- Helium spectrum: $\Psi_+$ combines only with the singlet and $\Psi_-$ only with the triplet, which is summarized by the Pauli principle (Theorem 5.4.1): the total wavefunction of fermions is antisymmetric under exchange; its corollary is the Pauli exclusion principle (Corollary 5.4.1). The orbital-approximation wavefunction that satisfies it is the Slater determinant (Definition 5.4.1).
- Hierarchy of approximations for many-electron atoms: orbital approximation (Definition 5.1.1) → independent-particle approximation (Definition 5.5.1) → central-field approximation (Definition 5.5.2; orbitals remain $R_{nl}Y_l^{m_l}$ with energies $E_{nl}$) → screening model ($Z_{\mathrm{eff}}=Z-\sigma$; shielding, penetration, the $n+0.7l$ rule) or self-consistent field method (Algorithm 5.6.1).
- HF energy: $E=\sum_ih_i+\sum_{i<j}(J_{ij}-\delta^{\uparrow\uparrow}_{ij}K_{ij})=\sum_i\varepsilon_i-\sum_{i<j}(J_{ij}-\delta^{\uparrow\uparrow}_{ij}K_{ij})$; exchange integrals occur only between electrons with parallel spins and are the origin of Hund's rule; $I_k\approx-\varepsilon_k$ (Koopmans' theorem, Theorem 5.6.1); what HF misses is electron correlation.
- Electron configurations: the Pauli exclusion principle > the aufbau principle and Hund's rule; periodicity is explained by the competition between $n$ and $Z_{\mathrm{eff}}$.

## Questions

1. Write all wavefunctions for the first excited configuration $1\mathrm{s}^12\mathrm{s}^1$ of He that satisfy the Pauli principle, and express the one with $M_S=1$ as a Slater determinant.

   **Answer** Singlet $^1\mathrm{S}$: $\Psi_+\chi_{0,0}=\frac{1}{\sqrt2}[1\mathrm{s}(1)2\mathrm{s}(2)+2\mathrm{s}(1)1\mathrm{s}(2)]\cdot\frac{1}{\sqrt2}[\alpha(1)\beta(2)-\beta(1)\alpha(2)]$, with energy $E_{1\mathrm{s}}+E_{2\mathrm{s}}+J+K$; triplet $^3\mathrm{S}$: $\Psi_-\chi_{1,M_S}$ ($M_S=1,0,-1$), with energy $E_{1\mathrm{s}}+E_{2\mathrm{s}}+J-K$. The $M_S=1$ state $\Psi_-\alpha(1)\alpha(2)$ is a single Slater determinant:

   $$
   \frac{1}{\sqrt2}\begin{vmatrix}1\mathrm{s}(1)\alpha(1)&1\mathrm{s}(2)\alpha(2)\\2\mathrm{s}(1)\alpha(1)&2\mathrm{s}(2)\alpha(2)\end{vmatrix}.
   $$
   The $M_S=0$ singlet and triplet states, however, are not single determinants but the difference and sum (each times $1/\sqrt2$) of $\det\lvert1\mathrm{s}^\alpha2\mathrm{s}^\beta\rvert$ and $\det\lvert1\mathrm{s}^\beta2\mathrm{s}^\alpha\rvert$.

2. Write the total energy of the ground state of the B atom ($1\mathrm{s}^22\mathrm{s}^22\mathrm{p}^1$).

   **Answer** There are 5 electrons and 10 pairs; take the 2p electron to be $\alpha$, the same spin as $1\mathrm{s}\alpha$ and $2\mathrm{s}\alpha$:

   $$
   E_{\mathrm{B}}=2h_{1\mathrm{s}}+2h_{2\mathrm{s}}+h_{2\mathrm{p}}+J_{1\mathrm{s}1\mathrm{s}}+4J_{1\mathrm{s}2\mathrm{s}}+2J_{1\mathrm{s}2\mathrm{p}}+J_{2\mathrm{s}2\mathrm{s}}+2J_{2\mathrm{s}2\mathrm{p}}-2K_{1\mathrm{s}2\mathrm{s}}-K_{1\mathrm{s}2\mathrm{p}}-K_{2\mathrm{s}2\mathrm{p}} .
   $$
   Check: there are $1+4+2+1+2=10$ $J$ terms, equal to the number of pairs; the pairs with equal spin are $(1\mathrm{s}\alpha,2\mathrm{s}\alpha)$, $(1\mathrm{s}\beta,2\mathrm{s}\beta)$, $(1\mathrm{s}\alpha,2\mathrm{p}\alpha)$, and $(2\mathrm{s}\alpha,2\mathrm{p}\alpha)$, giving 4 $K$ terms.

3. In the variational calculation for helium, if the effective nuclear charge $\zeta$ is interpreted as "screening", what is the screening constant? Compare it with the estimate from Slater's rules (a contribution of 0.30 from the other 1s electron).

   **Answer** $\sigma=2-\frac{27}{16}=\frac{5}{16}=0.3125$, very close to the value 0.30 of Slater's rules. The empirical parameters of Slater's rules were in fact fitted with reference to variational results of this kind.

4. Why can the $^3\mathrm{P}$ state of He $1\mathrm{s}^12\mathrm{p}^1$ not return to the ground state by an electric-dipole transition, while the $^1\mathrm{P}$ state can?

   **Answer** The spatial function of the ground state $1\mathrm{s}^2\ {}^1\mathrm{S}$ is symmetric and its spin state is a singlet. The spatial function $\Psi_+$ of $^1\mathrm{P}$ is also symmetric, so the transition dipole moment can be nonzero and strong ultraviolet radiation of about $58.4\,\mathrm{nm}$ is emitted. The spatial function $\Psi_-$ of $^3\mathrm{P}$ is antisymmetric, and its transition dipole moment with $\Psi_+$ is identically zero (equivalently, $\Delta S\ne0$). Triplet states such as $1\mathrm{s}2\mathrm{s}\ {}^3\mathrm{S}$ are therefore very long-lived ($1\mathrm{s}2\mathrm{s}\ {}^3\mathrm{S}_1$ is one of the longest-lived excited atomic states known) and can be deactivated only through very weak spin–orbit coupling or by collisions.

5. (Open-ended) Why is Koopmans' theorem usually a poor estimate of electron affinities (the $(N+1)$-electron system)?

   **Answer** Outline: when the electron affinity is estimated from HF virtual orbital energies, the errors from orbital relaxation and electron correlation no longer cancel. Relaxation after adding the electron lowers the energy, and the increase in correlation energy also stabilizes the $(N+1)$-electron system; both act in the same direction and make the true electron affinity larger than the estimate $-\varepsilon_{\text{LUMO}}$. Moreover, virtual orbitals are only a mathematical by-product and, with a finite basis set, do not represent a real state of an added electron. Koopmans estimates of electron affinities are therefore often too small and may even have the wrong sign.
