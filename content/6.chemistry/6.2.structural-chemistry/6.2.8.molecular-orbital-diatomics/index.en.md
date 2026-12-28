---
title: Molecular Orbital Theory and Diatomic Molecules
source_hash: 785f23dddb0a
---

At about the same time as valence bond theory, Hund and Mulliken proposed **molecular orbital theory**: once atoms have formed a molecule, the electrons no longer belong to the atomic orbitals of particular atoms but to **molecular orbitals** spread over the whole molecule. Molecular orbitals are mutually orthogonal and convenient for numerical work, and with the development of computers, molecular orbital theory became the mainstream of quantum chemistry. In this chapter we first solve $\ce{H2+}$ approximately by the **linear combination of atomic orbitals** (LCAO), which introduces the overlap integral, the resonance integral, and bonding and antibonding orbitals (8.1); we then treat $\ce{H2}$ in the independent-particle approximation (8.2), see how the simplest molecular orbital wavefunction fails at dissociation, and how configuration interaction corrects it and unifies the method with valence bond theory (8.3). Next we distill from the interaction of two orbitals three principles for forming molecular orbitals (8.4), discuss the symmetry classification of molecular orbitals (8.5), and use them to study homonuclear (8.6) and heteronuclear (8.7) diatomic molecules of the second period. Finally we give the term symbols of diatomic molecules (8.8) and their selection rules (8.9).

This chapter follows [6.2.7](/6.2.7) (the BO approximation, the exact solution of $\ce{H2+}$, valence bond theory). [6.1.3](/6.1.3) gave the qualitative picture of molecular orbital theory, the energy-level diagrams of second-period molecules, and the **bond order**; here we add the derivations and quantitative results. The tools are the linear variation method and secular equations of [6.2.3](/6.2.3), the Slater determinants and orbital approximation of [6.2.5](/6.2.5), and the microstate-table method for atomic term symbols of [6.2.6](/6.2.6). The symmetry labels of molecular orbitals are made rigorous with group theory in [6.2.9](/6.2.9)–[6.2.11](/6.2.11); molecular orbitals of polyatomic molecules are treated in [6.2.12](/6.2.12), and self-consistent field calculations in [6.2.14](/6.2.14).

## 8.1. Linear Combination of Atomic Orbitals: The Hydrogen Molecular Ion

### 8.1.1. The LCAO-MO Method

The exact solution of $\ce{H2+}$ ([6.2.7](/6.2.7)) is mathematically complicated. We turn to an approximation with a chemical picture: the electron is shared by the two protons A and B and should be distributed near both, so we write the molecular orbital approximately as a linear combination of the two atomic orbitals $\chi_{\mathrm{A}}$ and $\chi_{\mathrm{B}}$,

$$
\psi = c_{\mathrm{A}}\chi_{\mathrm{A}} + c_{\mathrm{B}}\chi_{\mathrm{B}} .
$$
This is the linear combination of atomic orbitals (LCAO), and the approximate molecular orbitals built from it are called LCAO-MOs. For a general molecule,

$$
\psi = \sum_i c_i\chi_i,
$$
and the set of atomic orbitals $\{\chi_i\}$ used is called the basis set (usually normalized real functions). With a finite basis this is only an approximation, and the larger the basis set, the closer it comes to the exact molecular orbitals ([6.2.14](/6.2.14)). The coefficients are fixed by the linear variation method ([6.2.3](/6.2.3)) and satisfy the secular equations

$$
\sum_i c_i\left(H_{ij} - ES_{ij}\right) = 0, \qquad H_{ij} = \langle\chi_i|\hat{H}|\chi_j\rangle, \quad S_{ij} = \langle\chi_i|\chi_j\rangle,
\tag{8.1}
$$
which have a nonzero solution only if the secular determinant vanishes, $\det(H - ES) = 0$. This is a generalized eigenvalue problem, with $H$ and $S$ symmetric matrices and $S$ positive definite. The procedure is: compute the matrix elements $H_{ij}$ and $S_{ij}$; solve the secular determinant for the molecular orbital energies $E$; then substitute each $E$ back into Eq. (8.1) and, with the normalization condition, find the coefficients $c_i$.

### 8.1.2. Overlap and Resonance Integrals

For $\ce{H2+}$ we take the simplest basis: normalized 1s orbitals of the two hydrogen atoms (atomic units),

$$
\chi_{\mathrm{A}} = \frac{1}{\sqrt{\pi}}\,\mathrm{e}^{-r_{\mathrm{A}}}, \qquad \chi_{\mathrm{B}} = \frac{1}{\sqrt{\pi}}\,\mathrm{e}^{-r_{\mathrm{B}}} .
$$
The secular determinant is

$$
\begin{vmatrix} H_{\mathrm{AA}} - ES_{\mathrm{AA}} & H_{\mathrm{AB}} - ES_{\mathrm{AB}} \\ H_{\mathrm{AB}} - ES_{\mathrm{AB}} & H_{\mathrm{BB}} - ES_{\mathrm{BB}} \end{vmatrix} = 0 .
$$

**Definition 8.1.1** Let $\chi_{\mathrm{A}}$ and $\chi_{\mathrm{B}}$ be normalized real atomic orbitals on two atoms and $\hat{H}$ the one-electron Hamiltonian of the molecule. The integral

$$
S = S_{\mathrm{AB}} = \int\chi_{\mathrm{A}}\chi_{\mathrm{B}}\,\mathrm{d}\tau
$$
is called the **overlap integral** of the two atomic orbitals; the off-diagonal matrix element $\beta = H_{\mathrm{AB}} = \langle\chi_{\mathrm{A}}|\hat{H}|\chi_{\mathrm{B}}\rangle$ is called the **resonance integral** (also the coupling matrix element); and the diagonal element $\alpha = H_{\mathrm{AA}} = \langle\chi_{\mathrm{A}}|\hat{H}|\chi_{\mathrm{A}}\rangle$ is the orbital matrix element, often called the Coulomb integral (the name is shared with the two-electron Coulomb integral of [6.2.5](/6.2.5), but the meaning differs).

The overlap integral measures the extent to which two orbitals coincide in space: $\lvert S\rvert \le 1$, with $S = 1$ when the two nuclei coincide and $S = 0$ at infinite separation. For two H 1s orbitals $S_{\mathrm{AA}} = S_{\mathrm{BB}} = 1$ and ($R$ in units of $a_0$)

$$
S = \left(1 + R + \frac{R^2}{3}\right)\mathrm{e}^{-R} .
$$
By symmetry $H_{\mathrm{AA}} = H_{\mathrm{BB}} = \alpha$. Since $\chi_{\mathrm{A}}$ is an eigenfunction of hydrogen atom A, $\left(-\frac{1}{2}\nabla^2 - \frac{1}{r_{\mathrm{A}}}\right)\chi_{\mathrm{A}} = E_{1\mathrm{s}}\chi_{\mathrm{A}}$ ($E_{1\mathrm{s}} = -\frac{1}{2}\,E_{\mathrm{h}}$), and with the electronic Hamiltonian $\hat{H} = -\frac{1}{2}\nabla^2 - \frac{1}{r_{\mathrm{A}}} - \frac{1}{r_{\mathrm{B}}}$ (without the internuclear repulsion for now):

- the orbital matrix element is

  $$
  \alpha = E_{1\mathrm{s}} - j', \qquad j' = \int\frac{\chi_{\mathrm{A}}^2}{r_{\mathrm{B}}}\,\mathrm{d}\tau = \frac{1}{R}\left[1 - (1 + R)\,\mathrm{e}^{-2R}\right] > 0 .
  $$
  Here $-j'$ is the Coulomb attraction between the electron density $\chi_{\mathrm{A}}^2$ of atom A and nucleus B, so $\alpha < E_{1\mathrm{s}} < 0$;
- the resonance integral is

  $$
  \beta = E_{1\mathrm{s}}S - k', \qquad k' = \int\frac{\chi_{\mathrm{A}}\chi_{\mathrm{B}}}{r_{\mathrm{B}}}\,\mathrm{d}\tau = (1 + R)\,\mathrm{e}^{-R} > 0 .
  $$
  Here $-k'$ is the Coulomb interaction between the overlap charge density $\chi_{\mathrm{A}}\chi_{\mathrm{B}}$ and nucleus B (or A), and $\beta < 0$.

### 8.1.3. Bonding and Antibonding Orbitals

Substituting $S_{\mathrm{AA}} = S_{\mathrm{BB}} = 1$, $S_{\mathrm{AB}} = S$, $H_{\mathrm{AA}} = H_{\mathrm{BB}} = \alpha$, and $H_{\mathrm{AB}} = \beta$, the secular determinant reduces to $(\alpha - E)^2 = (\beta - ES)^2$, that is, $\alpha - E = \pm(\beta - ES)$, giving two energy levels,

$$
E_+ = \frac{\alpha + \beta}{1 + S}, \qquad E_- = \frac{\alpha - \beta}{1 - S} .
\tag{8.2}
$$
Back-substitution into the secular equations gives $c_{\mathrm{A}} = \pm c_{\mathrm{B}}$, and after normalization

$$
\psi_+ = \frac{\chi_{\mathrm{A}} + \chi_{\mathrm{B}}}{\sqrt{2 + 2S}}, \qquad \psi_- = \frac{\chi_{\mathrm{A}} - \chi_{\mathrm{B}}}{\sqrt{2 - 2S}} .
$$
Inserting the expressions for $\alpha$ and $\beta$,

$$
E_\pm = E_{1\mathrm{s}} - j' \mp \frac{k' - j'S}{1 \pm S} .
$$
One can verify that $k' - j'S > 0$, so

$$
E_+ < \alpha = E_{1\mathrm{s}} - j' < E_- .
$$
Relative to the atomic orbital, an electron in $\psi_+$ lowers the energy of the molecule and one in $\psi_-$ raises it; thus $\psi_+$ is a **bonding orbital** and $\psi_-$ an **antibonding orbital**.

This energy-level diagram has an important asymmetry: the energy by which the antibonding orbital rises, $\frac{k' - j'S}{1 - S}$, is larger than the energy by which the bonding orbital falls, $\frac{k' - j'S}{1 + S}$. If both the bonding and antibonding orbitals are filled (as in the $\sigma_{1\mathrm{s}}^2\sigma_{1\mathrm{s}}^{*2}$ of $\ce{He2}$), the net effect is repulsion. This repulsion between two closed-shell systems approaching each other is called *Pauli repulsion*, the source of short-range intermolecular repulsion and of steric hindrance.

$\psi_+$ and $\psi_-$ can also be distinguished by an important kind of symmetry.

**Definition 8.1.2 (Parity)** Let a molecule have a center of symmetry, take it as the origin, and apply the inversion $\boldsymbol{r} \to -\boldsymbol{r}$. A one-electron wavefunction satisfying $\psi(-\boldsymbol{r}) = \psi(\boldsymbol{r})$ is said to have even **parity**, denoted g (*gerade*); one satisfying $\psi(-\boldsymbol{r}) = -\psi(\boldsymbol{r})$ has odd parity, denoted u (*ungerade*).

A homonuclear diatomic molecule has the midpoint of the line joining the nuclei as center of symmetry, and inversion turns $\chi_{\mathrm{A}}$ into $\chi_{\mathrm{B}}$. So $\psi_+$ is g and $\psi_-$ is u, denoted $\sigma_{\mathrm{g}}$ and $\sigma_{\mathrm{u}}$, corresponding to the exact $1\sigma_{\mathrm{g}}$ and $1\sigma_{\mathrm{u}}$ ([6.2.7](/6.2.7)). Heteronuclear diatomic molecules have no center of symmetry and no parity label.

### 8.1.4. Comparison with the Exact Solution

Adding the internuclear repulsion back to the total energy,

$$
E_\pm = E_{1\mathrm{s}} - j' \mp \frac{k' - j'S}{1 \pm S} + \frac{1}{R},
$$
and the potential energy curves can be plotted with the analytic expressions for $j'$, $k'$, and $S$.

![Potential energy curves of H₂⁺: the simplest LCAO (two H 1s orbitals) compared with the exact solution (dashed lines, LCAO; solid lines, exact)](./plots/h2plus-lcao.py)

The simplest LCAO-MO is qualitatively correct: $\psi_+$ has a minimum and $\psi_-$ is repulsive. Quantitatively there are substantial errors: $R_{\mathrm{e}} = 2.49\,a_0 = 132\,\mathrm{pm}$ and $D_{\mathrm{e}} = 1.76\,\mathrm{eV}$, whereas the exact values are $106\,\mathrm{pm}$ and $2.79\,\mathrm{eV}$. The accuracy of LCAO-MO can be improved systematically:

- treat the exponent of the atomic orbital as a variational parameter ($\chi \propto \mathrm{e}^{-\zeta r}$); the optimum $\zeta = 1.24$ gives $R_{\mathrm{e}} = 2.00\,a_0$ and $D_{\mathrm{e}} = 2.35\,\mathrm{eV}$. The fact that $\zeta > 1$ shows that the orbital contracts near the nuclei on bonding (see the discussion of the driving force of bonding in [6.2.7](/6.2.7));
- use a larger basis set, with more atomic orbitals such as 1s, 2s, and 2p. Adding 2p orbitals describes the polarization of the electron cloud toward the bonding region, and the results converge to the exact solution as the basis grows.

## 8.2. The Independent-Particle Approximation: The Hydrogen Molecule

### 8.2.1. The Molecular Orbital Approximation and Slater Determinants

The interaction between electrons is the main difficulty of many-electron systems. The most basic treatment is the independent-particle approximation of [6.2.5](/6.2.5): each electron moves independently in the average field of the nuclei and the other electrons, and the many-electron wavefunction is represented by a product of orbitals (after antisymmetrization, a Slater determinant). For molecules these orbitals are molecular orbitals, and this is called the molecular orbital approximation.

Take $\ce{H2}$ as an example. In the ground state both electrons should occupy the lowest molecular orbital. With the two H 1s orbitals again as basis, the secular determinant has the same form as for $\ce{H2+}$ (only the values of $\alpha$ and $\beta$ differ, in the self-consistent field sense), and the lowest molecular orbital is still $\psi_+ = \sigma_{\mathrm{g}}$. To avoid confusion with the integrals $\alpha$ and $\beta$, this chapter writes the spin functions as ${\uparrow}$ and ${\downarrow}$. The wavefunction of the ground configuration $1\sigma_{\mathrm{g}}^2$ is a Slater determinant:

$$
\Psi_1(1, 2) = \frac{1}{\sqrt{2}}\begin{vmatrix} \psi_+(1){\uparrow}(1) & \psi_+(2){\uparrow}(2) \\ \psi_+(1){\downarrow}(1) & \psi_+(2){\downarrow}(2) \end{vmatrix}
= \psi_+(1)\psi_+(2)\cdot\frac{{\uparrow}(1){\downarrow}(2) - {\downarrow}(1){\uparrow}(2)}{\sqrt{2}},
$$
abbreviated $\lvert\psi_+\bar\psi_+\rvert$ (the overbar denotes ${\downarrow}$ spin). The spatial part is symmetric and the spin part is a singlet. In general, the molecular orbital approximation to the wavefunction of an $N$-electron molecule is

$$
\Psi(1, 2, \dots, N) = \frac{1}{\sqrt{N!}}\det\left[\phi_1(1)\phi_2(2)\cdots\phi_N(N)\right],
$$
where the $\phi_k$ are spin orbitals (molecular orbital × spin function).

### 8.2.2. The Energy and Two-Electron Integrals

Let $h_{++} = \langle\psi_+|\hat{h}|\psi_+\rangle$ be the matrix element of the one-electron operator $\hat{h}$ (kinetic energy and attraction to the two nuclei); it is the energy $\frac{\alpha + \beta}{1 + S}$ of the bonding orbital of $\ce{H2+}$ (without internuclear repulsion). The expectation value of the Hamiltonian $\hat{h}(1) + \hat{h}(2) + 1/r_{12}$ is

$$
E = 2h_{++} + J_{++}, \qquad J_{++} = \left\langle\psi_+(1)\psi_+(2)\right|\frac{1}{r_{12}}\left|\psi_+(1)\psi_+(2)\right\rangle .
$$
Expanding $\psi_+$ in atomic orbitals, $J_{++}$ becomes four two-electron integrals (the $\chi$ are all real):

| Integral | Definition | Physical meaning |
|---|---|---|
| $m$ | $\int\chi_{\mathrm{A}}(1)^2\frac{1}{r_{12}}\chi_{\mathrm{A}}(2)^2\,\mathrm{d}\tau_1\mathrm{d}\tau_2$ | repulsion between two electron densities on the same atom A ($= \frac{5}{8}$) |
| $j$ | $\int\chi_{\mathrm{A}}(1)^2\frac{1}{r_{12}}\chi_{\mathrm{B}}(2)^2\,\mathrm{d}\tau_1\mathrm{d}\tau_2$ | repulsion between electron densities on A and on B |
| $k$ | $\int\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(1)\frac{1}{r_{12}}\chi_{\mathrm{A}}(2)\chi_{\mathrm{B}}(2)\,\mathrm{d}\tau_1\mathrm{d}\tau_2$ | repulsion between two overlap densities |
| $l$ | $\int\chi_{\mathrm{A}}(1)^2\frac{1}{r_{12}}\chi_{\mathrm{A}}(2)\chi_{\mathrm{B}}(2)\,\mathrm{d}\tau_1\mathrm{d}\tau_2$ | repulsion between the electron density on A and the overlap density |

Expanding the 16 terms of $\psi_+(1)^2\psi_+(2)^2$ and using symmetry gives $J_{++} = \frac{m + j + 2k + 4l}{2(1 + S)^2}$. Adding the internuclear repulsion, the total ground-state energy of $\ce{H2}$ is

$$
E = 2E_{1\mathrm{s}} - 2j' - \frac{2(k' - j'S)}{1 + S} + \frac{m + j + 2k + 4l}{2(1 + S)^2} + \frac{1}{R} .
\tag{8.3}
$$
The first three terms are the energy of two electrons both occupying the bonding orbital of $\ce{H2+}$, and the fourth is the repulsion between the electrons. All four two-electron integrals are positive, so the energy $\varepsilon_+ = h_{++} + J_{++}$ of the bonding orbital of $\ce{H2}$ is higher than that of $\ce{H2+}$: each electron also feels the repulsion of the other. Note that the total energy is not the sum of orbital energies: $E = 2\varepsilon_+ - J_{++}$, since simple addition counts the electron repulsion twice.

From Eq. (8.3) (H 1s basis, $\zeta = 1$) one finds $R_{\mathrm{e}} = 1.60\,a_0 = 85\,\mathrm{pm}$ and $D_{\mathrm{e}} = 2.70\,\mathrm{eV}$ ($260\,\mathrm{kJ\,mol^{-1}}$); optimizing the orbital exponent ($\zeta = 1.19$) gives $R_{\mathrm{e}} = 1.39\,a_0 = 73\,\mathrm{pm}$ and $D_{\mathrm{e}} = 3.49\,\mathrm{eV}$ ($337\,\mathrm{kJ\,mol^{-1}}$). The exact values are $R_{\mathrm{e}} = 1.401\,a_0 = 74.1\,\mathrm{pm}$ and $D_{\mathrm{e}} = 4.75\,\mathrm{eV}$ ($458\,\mathrm{kJ\,mol^{-1}}$; after subtracting the zero-point energy, $D_0 = 4.48\,\mathrm{eV}$, or $432\,\mathrm{kJ\,mol^{-1}}$). The bond length is already good, but the bond energy is still far off. Ways to improve the accuracy are: a larger basis set; finding the optimal molecular orbitals by the self-consistent field method ([6.2.14](/6.2.14)); and including electron correlation, for example by the configuration interaction of the next section.

### 8.2.3. Failure at the Dissociation Limit

Substituting $\psi_+ \propto \chi_{\mathrm{A}} + \chi_{\mathrm{B}}$ into the spatial part gives

$$
\psi_+(1)\psi_+(2) = \frac{\overbrace{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}^{\text{covalent}} + \overbrace{\chi_{\mathrm{A}}(1)\chi_{\mathrm{A}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{B}}(2)}^{\text{ionic}}}{2(1 + S)} .
$$
In the molecular orbital wavefunction the covalent structure $\ce{H-H}$ and the ionic structures $\ce{H^-H+}$ and $\ce{H+H^-}$ always carry equal weight, whatever the internuclear distance. Near the equilibrium bond length the weight of the ionic structures is too large, one reason why $D_{\mathrm{e}}$ is too small; as $R \to \infty$ the problem becomes worse: real $\ce{H2}$ dissociates into two hydrogen atoms, but $\Psi_1$ dissociates into "half two hydrogen atoms and half $\ce{H+}$ and $\ce{H-}$", with an energy far above that of two hydrogen atoms. In contrast, the VB wavefunction $\Psi_{\mathrm{HL}}$ contains only covalent structures and has the correct dissociation limit ([6.2.7](/6.2.7)). The root of this failure is the independent-particle approximation: the two electrons are distributed over the two nuclei independently of each other, with no correlation of the kind "when one electron is at A, the other tends to be at B". The red line in the figure below (Section 8.3.2) shows this.

## 8.3. Configuration Interaction

### 8.3.1. Electron Configurations of the Hydrogen Molecule

One way to compute electron correlation is to let different electron configurations mix. With the two molecular orbitals $\sigma_{\mathrm{g}}$ ($\psi_+$) and $\sigma_{\mathrm{u}}$ ($\psi_-$), $\ce{H2}$ has three configurations and four electronic states (for term symbols see 8.8; $\Theta_{\mathrm{S}}$ and $\Theta_{\mathrm{T}}$ are the singlet and triplet spin functions):

| Configuration | Wavefunction | Term symbol |
|---|---|---|
| $1\sigma_{\mathrm{g}}^2$ | $\Psi_1 = \psi_+(1)\psi_+(2)\,\Theta_{\mathrm{S}}(1, 2)$ | $^1\Sigma_{\mathrm{g}}^+$ |
| $1\sigma_{\mathrm{g}}^1 1\sigma_{\mathrm{u}}^1$ | $\Psi_2 = \frac{1}{\sqrt{2}}[\psi_+(1)\psi_-(2) - \psi_-(1)\psi_+(2)]\,\Theta_{\mathrm{T}}(1, 2)$ | $^3\Sigma_{\mathrm{u}}^+$ |
| $1\sigma_{\mathrm{g}}^1 1\sigma_{\mathrm{u}}^1$ | $\Psi_3 = \frac{1}{\sqrt{2}}[\psi_+(1)\psi_-(2) + \psi_-(1)\psi_+(2)]\,\Theta_{\mathrm{S}}(1, 2)$ | $^1\Sigma_{\mathrm{u}}^+$ |
| $1\sigma_{\mathrm{u}}^2$ | $\Psi_4 = \psi_-(1)\psi_-(2)\,\Theta_{\mathrm{S}}(1, 2)$ | $^1\Sigma_{\mathrm{g}}^+$ |

The molecular orbital treatment of Section 8.2 considered only $\Psi_1$. $\Psi_2$ is the lowest triplet of $\ce{H2}$, the $\Psi_{\mathrm{T}}$ of valence bond theory (expansion shows that they are identical); $\Psi_3$ is the first excited singlet, and the strong absorption of $\ce{H2}$ in the vacuum ultraviolet (the Lyman band) is the transition $^1\Sigma_{\mathrm{u}}^+ \leftarrow {}^1\Sigma_{\mathrm{g}}^+$.

### 8.3.2. Interaction of Two Configurations

We can take the wavefunctions of these four electronic states as a new basis and carry out another linear variation. Since the Hamiltonian does not change symmetry, the matrix elements $H_{ij}$ and $S_{ij}$ between states of different symmetry vanish and such states do not mix (for the general proof see [6.2.11](/6.2.11)). Only $\Psi_4$, which has the same symmetry ($^1\Sigma_{\mathrm{g}}^+$) as $\Psi_1$, can combine with it:

$$
\Psi = c_1\Psi_1 + c_4\Psi_4 .
$$
Solving the $2\times 2$ secular equations, the two $^1\Sigma_{\mathrm{g}}^+$ levels "repel" each other: the lower goes down and the higher goes up. This yields a ground state lower than $\Psi_1$.

**Definition 8.3.1 (Configuration Interaction)** The method that writes the many-electron wavefunction as a linear combination of the wavefunctions of several electron configurations (Slater determinants or their spin-adapted combinations) and determines the coefficients by the linear variation method, in order to include electron correlation, is called **configuration interaction** (CI). Only configurations of the same symmetry interact.

Expanding the spatial parts of $\Psi_1$ and $\Psi_4$ in atomic orbitals,

$$
c_1\psi_+(1)\psi_+(2) + c_4\psi_-(1)\psi_-(2)
= \left[\frac{c_1}{2(1 + S)} + \frac{c_4}{2(1 - S)}\right]\left[\chi_{\mathrm{A}}\chi_{\mathrm{A}} + \chi_{\mathrm{B}}\chi_{\mathrm{B}}\right]
+ \left[\frac{c_1}{2(1 + S)} - \frac{c_4}{2(1 - S)}\right]\left[\chi_{\mathrm{A}}\chi_{\mathrm{B}} + \chi_{\mathrm{B}}\chi_{\mathrm{A}}\right],
$$
where $\chi_{\mathrm{A}}\chi_{\mathrm{B}}$ is shorthand for $\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)$. All three wavefunctions are special cases of this:

- molecular orbital theory: $c_4 = 0$, with equal weights of covalent and ionic structures;
- valence bond theory ($\Psi_{\mathrm{HL}}$): $c_4/c_1 = -(1 - S)/(1 + S)$, so the ionic terms vanish ($c_1 = -c_4 = 1/\sqrt{2}$ as $S \to 0$);
- configuration interaction: both $c_1$ and $c_4$ are determined variationally, equivalent to the resonance hybrid $\Psi_{\mathrm{HL}} + \kappa\Psi_{\mathrm{ionic}}$ with ionic structures in valence bond theory, and also to the Coulson–Fischer wavefunction ([6.2.7](/6.2.7)).

![Potential energy curves of H₂ in a minimal basis (H 1s): the single-determinant molecular orbital wavefunction (red) dissociates to the wrong limit; the VB wavefunction (green dashed) and the two-configuration CI (blue) dissociate correctly, with CI lowest in energy; the black dot marks the exact minimum](./plots/h2-mo-ci.py)

In the same basis, CI has the lowest energy ($D_{\mathrm{e}} = 3.23\,\mathrm{eV}$ for $\zeta = 1$; about $4.0\,\mathrm{eV}$ with optimized orbital exponent) and is correct at every internuclear distance: as $R \to \infty$, $c_4/c_1 \to -1$ and the ionic terms vanish automatically. CI links molecular orbital theory with valence bond theory (including modern valence bond theory): both are approximations in the same variational space, differing only in their starting points. Systematic CI calculations are an important post-Hartree–Fock method ([6.2.14](/6.2.14)).

## 8.4. Rules for Combining Atomic Orbitals into Molecular Orbitals

Consider the interaction of two orbitals A and B (atomic orbitals, or orbitals of two molecular fragments). The secular determinant is

$$
\begin{vmatrix} \alpha_{\mathrm{A}} - E & \beta - ES \\ \beta - ES & \alpha_{\mathrm{B}} - E \end{vmatrix} = 0,
\qquad \alpha_{\mathrm{A}} = \langle\mathrm{A}|\hat{H}|\mathrm{A}\rangle,\ \alpha_{\mathrm{B}} = \langle\mathrm{B}|\hat{H}|\mathrm{B}\rangle,\ \beta = \langle\mathrm{A}|\hat{H}|\mathrm{B}\rangle,\ S = \langle\mathrm{A}|\mathrm{B}\rangle,
$$
where $\alpha_{\mathrm{A}}$ and $\alpha_{\mathrm{B}}$ can be regarded approximately as the energies of the two orbitals. The solutions are

$$
E_\pm = \frac{\alpha_{\mathrm{A}} + \alpha_{\mathrm{B}} - 2\beta S \mp \sqrt{(\alpha_{\mathrm{A}} + \alpha_{\mathrm{B}} - 2\beta S)^2 - 4(1 - S^2)(\alpha_{\mathrm{A}}\alpha_{\mathrm{B}} - \beta^2)}}{2(1 - S^2)} .
$$
If overlap is neglected ($S = 0$), this simplifies to

$$
E_\pm = \frac{\alpha_{\mathrm{A}} + \alpha_{\mathrm{B}}}{2} \mp \frac{1}{2}\sqrt{(\alpha_{\mathrm{A}} - \alpha_{\mathrm{B}})^2 + 4\beta^2} .
\tag{8.4}
$$
From this follow three principles for atomic orbitals to combine effectively into molecular orbitals (popularly the "three principles of bonding", described qualitatively in [6.1.3](/6.1.3)):

1. Symmetry matching (decides whether bonding is possible): only orbitals of the same symmetry can combine into molecular orbitals. If the symmetries do not match, the positive and negative parts of the integrand cancel exactly, $S = \beta = 0$, and Eq. (8.4) gives $E_\pm = \alpha_{\mathrm{A}}$ or $\alpha_{\mathrm{B}}$: both orbitals remain as they are and no bond forms. For example, with the bond axis along $z$, the overlap of s with $\mathrm{p}_x$ is zero.
2. Similar energies: if $\alpha_{\mathrm{A}} = \alpha_{\mathrm{B}} = \alpha$, then $E_\pm = \alpha \pm \beta$, and the bonding effect is greatest (the asymmetry between bonding and antibonding disappears here as a result of neglecting $S$). If $\lvert\alpha_{\mathrm{A}} - \alpha_{\mathrm{B}}\rvert \gg \lvert\beta\rvert$ (with $\alpha_{\mathrm{A}} < \alpha_{\mathrm{B}}$), expanding the square root gives

   $$
   E_+ \approx \alpha_{\mathrm{A}} - \frac{\beta^2}{\alpha_{\mathrm{B}} - \alpha_{\mathrm{A}}}, \qquad E_- \approx \alpha_{\mathrm{B}} + \frac{\beta^2}{\alpha_{\mathrm{B}} - \alpha_{\mathrm{A}}},
   $$
   so the bonding orbital lies only slightly below the low-energy orbital and the bonding is weak (this has precisely the form of second-order perturbation theory, [6.2.3](/6.2.3)). In discussing bonding between two atoms or fragments, therefore, only orbitals of similar energy need be considered.
3. Maximum overlap: for given $\alpha_{\mathrm{A}}$ and $\alpha_{\mathrm{B}}$, the larger $\lvert\beta\rvert$, the stronger the bond, and $\lvert\beta\rvert$ is roughly proportional to $\lvert S\rvert$. The bonding orbitals must be neither too diffuse nor too compact, or the overlap is too small: generally only the overlap between valence-shell orbitals need be considered (the outer ones are too diffuse and the inner ones too compact). Atomic orbitals other than s are directional, so the principle of maximum overlap determines the directionality of covalent bonds (the **principle of maximum overlap** of valence bond theory).

![Interaction of two orbitals (overlap neglected): (a) the stabilization of the bonding orbital relative to the lower atomic orbital, and the destabilization of the antibonding orbital relative to the higher one, decrease as the energy gap increases and approach the second-order perturbation result for large gaps; (b) the weight of the lower atomic orbital in the bonding orbital tends to 1 as the energy gap increases](./plots/two-orbital-mixing.py)

## 8.5. Symmetry Classification of Molecular Orbitals

For a diatomic molecule we take the bond axis as the $z$ axis. Molecular orbitals are classified by their symmetry about the bond axis:

| Type | Symmetry about the bond axis | Mode of bonding | $\lambda$ |
|---|---|---|---|
| σ orbital | cylindrically symmetric, no nodal plane containing the axis | "head-on" | 0 |
| π orbital | 1 nodal plane containing the axis | "side-by-side" | 1 |
| δ orbital | 2 nodal planes containing the axis | "face-to-face" | 2 |

Here $\lambda$ is the quantum number of the component of orbital angular momentum along the bond axis ($m_\lambda = \pm\lambda$; π and δ orbitals are doubly degenerate). The strength of interaction is usually σ > π > δ. Bonding and antibonding orbitals are often written σ and $\sigma^*$, π and $\pi^*$, δ and $\delta^*$, corresponding to **σ bonds**, **π bonds**, and **δ bonds** ([6.1.3](/6.1.3)).

Homonuclear diatomic molecules also have parity. With a common coordinate system, A on the negative side of the $z$ axis and B on the positive side, the two sets of 2p orbitals form

$$
\begin{aligned}
\sigma_{\mathrm{g}} &= N(\chi_{\mathrm{A}2\mathrm{p}_z} - \chi_{\mathrm{B}2\mathrm{p}_z})\ (\text{bonding}), &\qquad \sigma_{\mathrm{u}} &= N(\chi_{\mathrm{A}2\mathrm{p}_z} + \chi_{\mathrm{B}2\mathrm{p}_z})\ (\text{antibonding}), \\
\pi_{\mathrm{u}} &= N(\chi_{\mathrm{A}2\mathrm{p}_x} + \chi_{\mathrm{B}2\mathrm{p}_x})\ (\text{bonding}), &\qquad \pi_{\mathrm{g}} &= N(\chi_{\mathrm{A}2\mathrm{p}_x} - \chi_{\mathrm{B}2\mathrm{p}_x})\ (\text{antibonding}),
\end{aligned}
$$
(likewise for $2\mathrm{p}_y$; $N$ is a normalization constant). Inversion turns $\chi_{\mathrm{A}2\mathrm{p}_z}$ into $-\chi_{\mathrm{B}2\mathrm{p}_z}$, so σ orbitals are g when bonding and u when antibonding, whereas π orbitals are u when bonding and g when antibonding. The rule is that the more nodal planes, the higher the energy of the molecular orbital; an antibonding orbital has one more nodal plane perpendicular to the bond axis than the corresponding bonding orbital.

Two sets of d orbitals can form molecular orbitals of σ, π, and δ types: σ between $\mathrm{d}_{z^2}$ orbitals, π between $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$, and δ between $\mathrm{d}_{xy}$ (or $\mathrm{d}_{x^2-y^2}$).

**Example 8.5.1** The metal–metal bond in $\ce{[Re2Cl8]^2-}$. Each $\ce{Re^3+}$ has 4 d electrons ($5\mathrm{d}^4$); $\mathrm{d}_{x^2-y^2}$ is used for bonding with four Cl, and the other four d orbitals combine pairwise into four bonding orbitals, σ, 2π, and δ, and the corresponding antibonding orbitals. The 8 d electrons of the two $\ce{Re^3+}$ exactly fill the four bonding orbitals, giving the configuration $\sigma^2\pi^4\delta^2$ with no antibonding electrons and a bond order of 4: this was the first confirmed metal–metal quadruple bond (Cotton, 1964). The Re–Re distance is only $224\,\mathrm{pm}$; the δ bond requires the $\mathrm{d}_{xy}$ orbitals at the two ends to be parallel, so the two $\ce{ReCl4}$ units adopt the eclipsed conformation rather than the sterically less hindered staggered one.

:::

## 8.6. Homonuclear Diatomic Molecules

### 8.6.1. Molecular Orbital Energies and s–p Mixing

Atoms of the second period have 4 valence orbitals (2s, $2\mathrm{p}_x$, $2\mathrm{p}_y$, $2\mathrm{p}_z$), so their homonuclear diatomics have 8 valence molecular orbitals (the inner 1s orbitals hardly take part in bonding and are denoted KK). Numbered by symmetry from low to high energy (counting only valence orbitals), they are $1\sigma_{\mathrm{g}}$ and $1\sigma_{\mathrm{u}}$, made mainly of 2s, and $2\sigma_{\mathrm{g}}$, $1\pi_{\mathrm{u}}$, $1\pi_{\mathrm{g}}$, and $2\sigma_{\mathrm{u}}$, made mainly of 2p. By the principle of maximum overlap σ overlap is stronger than π overlap, so $2\sigma_{\mathrm{g}}$ should lie below $1\pi_{\mathrm{u}}$. The actual orderings, however, are of two kinds:

- $Z \ge 8$ ($\ce{O2}$, $\ce{F2}$): $1\sigma_{\mathrm{g}} < 1\sigma_{\mathrm{u}} < 2\sigma_{\mathrm{g}} < 1\pi_{\mathrm{u}} < 1\pi_{\mathrm{g}} < 2\sigma_{\mathrm{u}}$;
- $Z \le 7$ ($\ce{Li2}$–$\ce{N2}$): $1\sigma_{\mathrm{g}} < 1\sigma_{\mathrm{u}} < 1\pi_{\mathrm{u}} < 2\sigma_{\mathrm{g}} < 1\pi_{\mathrm{g}} < 2\sigma_{\mathrm{u}}$.

The reason is s–p mixing. $1\sigma_{\mathrm{g}}$, made mainly of 2s, and $2\sigma_{\mathrm{g}}$, made mainly of 2p, have the same symmetry, so by the two-orbital rule of Section 8.4 they also interact: $1\sigma_{\mathrm{g}}$ is pushed down and $2\sigma_{\mathrm{g}}$ up (likewise for $1\sigma_{\mathrm{u}}$ and $2\sigma_{\mathrm{u}}$). The size of this interaction depends on the 2s–2p energy gap: for $Z \le 7$ the gap is small, mixing is pronounced, and $2\sigma_{\mathrm{g}}$ is pushed above $1\pi_{\mathrm{u}}$. From Li to F the nuclear charge increases and the 2s level falls faster than 2p, so the gap widens, mixing weakens, and by O and F the normal order is restored. This is the same principle as "states of the same symmetry repel each other" in the configuration interaction of Section 8.3, except that here orbitals rather than configurations are mixed. For the energy-level diagrams of the two orderings see [6.1.3](/6.1.3).

![Model calculation of s–p mixing (Hückel type, overlap neglected, fixed coupling parameters): for a small 2s–2p gap, 2σg is pushed above 1πu; for a large gap the normal order is restored](./plots/sp-mixing.py)

### 8.6.2. Electron Configurations, Bond Order, and Magnetism

With the energy levels determined, filling them with electrons according to the **Pauli exclusion principle**, the aufbau principle, and **Hund's rule** gives the electron configuration of the molecule. From it we obtain the **bond order** $b = \frac{1}{2}(N_{\text{bonding}} - N_{\text{antibonding}})$: the larger the bond order, the shorter and stronger the bond. The derivation of the ground-state term symbols is given in Section 8.8.

| Molecule | Valence electron configuration | Bond order | Ground state | Magnetism |
|---|---|---|---|---|
| $\ce{Li2}$ | $1\sigma_{\mathrm{g}}^2$ | 1 | $^1\Sigma_{\mathrm{g}}^+$ | diamagnetic |
| $\ce{Be2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2$ | 0 | $^1\Sigma_{\mathrm{g}}^+$ | diamagnetic |
| $\ce{B2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 1\pi_{\mathrm{u}}^2$ | 1 | $^3\Sigma_{\mathrm{g}}^-$ | paramagnetic |
| $\ce{C2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 1\pi_{\mathrm{u}}^4$ | 2 | $^1\Sigma_{\mathrm{g}}^+$ | diamagnetic |
| $\ce{N2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 1\pi_{\mathrm{u}}^4 2\sigma_{\mathrm{g}}^2$ | 3 | $^1\Sigma_{\mathrm{g}}^+$ | diamagnetic |
| $\ce{O2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 2\sigma_{\mathrm{g}}^2 1\pi_{\mathrm{u}}^4 1\pi_{\mathrm{g}}^2$ | 2 | $^3\Sigma_{\mathrm{g}}^-$ | paramagnetic |
| $\ce{F2}$ | $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 2\sigma_{\mathrm{g}}^2 1\pi_{\mathrm{u}}^4 1\pi_{\mathrm{g}}^4$ | 1 | $^1\Sigma_{\mathrm{g}}^+$ | diamagnetic |

For data on bond lengths and dissociation energies see [6.1.3](/6.1.3). Two points deserve notice:

- the **highest occupied molecular orbitals** of $\ce{B2}$ and $\ce{O2}$ are both doubly degenerate π orbitals ($1\pi_{\mathrm{u}}$ and $1\pi_{\mathrm{g}}$ respectively). By Hund's rule the last two electrons occupy the two π orbitals separately with parallel spins, the total spin is $S = 1$, and both molecules are triplets. Electron spin produces a magnetic moment, so both are paramagnetic, as experiment confirms. The paramagnetism of $\ce{B2}$ also proves that its $1\pi_{\mathrm{u}}$ lies below $2\sigma_{\mathrm{g}}$; otherwise the last two electrons would pair in $2\sigma_{\mathrm{g}}$;
- by bond order $\ce{Be2}$ should not be bonded. Experimentally it is a very weakly bound molecule, with bond length $245\,\mathrm{pm}$ and $D_{\mathrm{e}} = 929\,\mathrm{cm^{-1}}$ ($0.115\,\mathrm{eV}$; Merritt, Bondybey, Heaven, *Science* 2009, 324, 1548). Its binding comes from two effects: s–p mixing gives $1\sigma_{\mathrm{u}}$ some 2p character and weakens its antibonding nature; and electron correlation, that is, configuration interaction between the ground configuration and configurations such as $1\sigma_{\mathrm{u}}^2 \to 1\pi_{\mathrm{u}}^2$ and $2\sigma_{\mathrm{g}}^2$ (the 2s and 2p energies of the Be atom are close, so these configurations are not high in energy). A single-determinant Hartree–Fock calculation finds $\ce{Be2}$ unbound.

## 8.7. Heteronuclear Diatomic Molecules

### 8.7.1. The Orbital Picture of the Polar Bond

The LCAO-MO of a heteronuclear diatomic is still $\psi = c_{\mathrm{A}}\chi_{\mathrm{A}} + c_{\mathrm{B}}\chi_{\mathrm{B}}$; the difference from the homonuclear case is that the two atomic orbitals have different energies. Let $\alpha_{\mathrm{A}} < \alpha_{\mathrm{B}}$ (A has the greater **electronegativity**). From Eq. (8.4) and the coefficients:

- in the bonding orbital $c_{\mathrm{A}}$ and $c_{\mathrm{B}}$ have the same sign and $c_{\mathrm{A}}^2 > c_{\mathrm{B}}^2$, so the low-energy $\chi_{\mathrm{A}}$ dominates;
- in the antibonding orbital they have opposite signs and $c_{\mathrm{A}}^2 < c_{\mathrm{B}}^2$, so the high-energy $\chi_{\mathrm{B}}$ dominates.

The bonding electrons are drawn toward the more electronegative atom, which is precisely the picture of a **polar bond**; when the energy difference is very large the bonding orbital is almost entirely $\chi_{\mathrm{A}}$, the electron is transferred to A, and we arrive at the **ionic bond**. Because of the energy difference, the shifts of the molecular orbital energies relative to the atomic orbitals are smaller than in homonuclear molecules (the similar-energy principle of Section 8.4). The energy-level diagram of a homonuclear diatomic can thus be generalized to the heteronuclear case by reducing the energy splitting between bonding and antibonding orbitals, increasing the low-energy atomic orbital character of the bonding orbitals, and increasing the high-energy character of the antibonding ones. Heteronuclear molecules have no center of symmetry, and their molecular orbitals are classified only as σ or π and numbered consecutively (1σ, 2σ, 3σ, …).

### 8.7.2. HF

The H 1s energy ($-13.6\,\mathrm{eV}$) is close to that of F 2p, while F 2s is much lower, so H 1s combines mainly with $2\mathrm{p}_z$ of F. The ground configuration of $\ce{HF}$ is $1\sigma^2 2\sigma^2 3\sigma^2 1\pi^4$: $1\sigma$ is F 1s, $2\sigma$ is essentially F 2s, $3\sigma$ is the bonding orbital, $1\pi$ consists of $2\mathrm{p}_x$ and $2\mathrm{p}_y$ of F (whose symmetry does not match H 1s; these are nonbonding orbitals, the lone pairs on F), and the antibonding $4\sigma$ is empty. A simple calculation gives $3\sigma \approx 0.24\chi_{\mathrm{H}} + 0.97\chi_{\mathrm{F}}$, so the bonding orbital is dominated by F $2\mathrm{p}_z$. The two bonding electrons are drawn toward F, making F partially negative and H partially positive, and $\ce{HF}$ has a large **electric dipole moment** ($6.09\times 10^{-30}\,\mathrm{C\,m}$, or 1.83 D).

![Schematic valence molecular orbital energy diagram of HF (not to scale): the bonding 3σ is mainly F 2pz; 2σ (F 2s) and 1π (F 2px, 2py) are essentially nonbonding; 4σ is the empty antibonding orbital](./plots/hf-mo-diagram.py)

### 8.7.3. CO

$\ce{CO}$ and $\ce{N2}$ are **isoelectronic species** with similar molecular orbital energy levels (for the diagram see [6.1.3](/6.1.3)). The ground configuration is $1\sigma^2 2\sigma^2 3\sigma^2 4\sigma^2 1\pi^4 5\sigma^2$ ($1\sigma$ and $2\sigma$ are O 1s and C 1s; counting only valence orbitals, it is written $1\sigma^2 2\sigma^2 1\pi^4 3\sigma^2$). The orbitals of O lie lower in energy, and the bonding $3\sigma$ and $1\pi$ are polarized toward O; the HOMO $5\sigma$ consists mainly of the lone pair on the outer side of C, and the **lowest unoccupied molecular orbital** $2\pi$ ($\pi^*$) is also mainly C 2p. Thus the HOMO of $\ce{CO}$ can donate electrons into an empty metal orbital to form a σ coordinate bond, and its LUMO can accept metal d electrons to form **π back-bonding**. This explains the strong coordinating ability of the carbonyl ligand and why it generally binds to metals through the C end ([6.1.5](/6.1.5)); the same orbital picture is used for the adsorption of CO on metal surfaces ([6.2.20](/6.2.20)).

## 8.8. Term Symbols of Diatomic Molecules

### 8.8.1. Term Symbols

As for atoms ([6.2.6](/6.2.6)), fixing the electron configuration does not completely fix the electronic state of a molecule, which must be labeled by a **term symbol**. Term symbols are expressed through angular momentum quantum numbers, but molecules lack the spherical symmetry of atoms. The bond axis of a diatomic molecule fixes an axial symmetry about the $z$ axis, so:

- the total orbital angular momentum is not conserved, only its component along the bond axis. A single electron has component quantum number $m_\lambda = \pm\lambda$, the total component is $M_\Lambda = \sum_i m_{\lambda,i}$, and $\Lambda = \lvert M_\Lambda\rvert$. The component takes only the values $\pm\Lambda$, not $0, \pm 1, \dots, \pm\Lambda$;
- coupling two electrons gives $\Lambda = \lambda_1 + \lambda_2$ or $\lvert\lambda_1 - \lambda_2\rvert$ (the components add or subtract), rather than the Clebsch–Gordan series of atoms;
- the properties and coupling of spin angular momentum are the same as in atoms, and the total spin $S$ gives the **spin multiplicity** $2S + 1$.

**Definition 8.8.1** An electronic state of a diatomic molecule is labeled by the term symbol

$$
{}^{2S+1}\Lambda_{\mathrm{g/u}}^{(\pm)}
$$
where $\Lambda = 0, 1, 2, 3, \dots$ is written $\Sigma, \Pi, \Delta, \Phi, \dots$; the right subscript g or u is the total parity (for homonuclear diatomics only), the product of the parities of the individual electrons ($\mathrm{g}\times\mathrm{g} = \mathrm{u}\times\mathrm{u} = \mathrm{g}$, $\mathrm{g}\times\mathrm{u} = \mathrm{u}$); and the right superscript + or − is used only for Σ states and indicates that the total wavefunction is symmetric (+) or antisymmetric (−) under reflection in a plane containing the bond axis.

Closed shells contribute $^1\Sigma_{\mathrm{g}}^+$ (homonuclear) or $^1\Sigma^+$ (heteronuclear), so only the open-shell electrons need be considered. For example, for the $\ce{H2}$ ground configuration $1\sigma_{\mathrm{g}}^2$: two σ electrons give $\Lambda = 0$; they are paired, $S = 0$; the parity is $\mathrm{g}\times\mathrm{g} = \mathrm{g}$; and σ orbitals are symmetric under the reflection, $+\times+ = +$. The ground term is $^1\Sigma_{\mathrm{g}}^+$.

### 8.8.2. The Microstate-Table Method: O₂

The ground configuration of $\ce{O2}$ is $1\sigma_{\mathrm{g}}^2 1\sigma_{\mathrm{u}}^2 2\sigma_{\mathrm{g}}^2 1\pi_{\mathrm{u}}^4 1\pi_{\mathrm{g}}^2$. The open shell $1\pi_{\mathrm{g}}^2$ has two electrons in four spin orbitals ($m_\lambda = \pm 1$, each with ${\uparrow}$ or ${\downarrow}$), giving $\binom{4}{2} = 6$ microstates:

| $m_\lambda = +1$ | $m_\lambda = -1$ | $M_\Lambda$ | $M_S$ |
|---|---|---|---|
| ${\uparrow\downarrow}$ | | 2 | 0 |
| | ${\uparrow\downarrow}$ | −2 | 0 |
| ${\uparrow}$ | ${\downarrow}$ | 0 | 0 |
| ${\downarrow}$ | ${\uparrow}$ | 0 | 0 |
| ${\uparrow}$ | ${\uparrow}$ | 0 | 1 |
| ${\downarrow}$ | ${\downarrow}$ | 0 | −1 |

Counting the microstates by $(M_\Lambda, M_S)$:

| $M_\Lambda \backslash M_S$ | 1 | 0 | −1 |
|---|---|---|---|
| 2 | 0 | 1 | 0 |
| 0 | 1 | 2 | 1 |
| −2 | 0 | 1 | 0 |

Start from the largest value $M_\Lambda = 2$: it can belong only to $^1\Delta$ with $\Lambda = 2$, $S = 0$, which includes the two microstates $M_\Lambda = \pm 2$, $M_S = 0$. After striking these out, four microstates with $M_\Lambda = 0$ remain: one each with $M_S = 1, 0, -1$ belongs to $^3\Sigma$ with $\Lambda = 0$, $S = 1$, and the last one belongs to $^1\Sigma$ with $\Lambda = 0$, $S = 0$. Thus the $\pi^2$ configuration gives the three terms $^1\Delta$, $^3\Sigma$, and $^1\Sigma$.

Next, the parity and reflection symmetry. Parity: $\mathrm{g}\times\mathrm{g} = \mathrm{g}$, so all three terms are g. Reflection symmetry: using the complex π orbitals $\pi_{+1}$ and $\pi_{-1}$ ($m_\lambda = \pm 1$), a mirror plane containing the bond axis (such as the $xz$ plane) takes $\varphi \to -\varphi$, that is, it interchanges $\pi_{+1}$ and $\pi_{-1}$. The spatial parts of the two Σ states are

$$
{}^3\Sigma:\ \pi_{+1}(1)\pi_{-1}(2) - \pi_{-1}(1)\pi_{+1}(2), \qquad
{}^1\Sigma:\ \pi_{+1}(1)\pi_{-1}(2) + \pi_{-1}(1)\pi_{+1}(2)
$$
(the spatial part of a triplet must be antisymmetric and that of a singlet symmetric). Under reflection the former changes sign and the latter does not, so the triplet is $\Sigma^-$ and the singlet $\Sigma^+$. The three terms of $\ce{O2}$ are $^3\Sigma_{\mathrm{g}}^-$, $^1\Delta_{\mathrm{g}}$, and $^1\Sigma_{\mathrm{g}}^+$. By empirical rules like Hund's rules, $^3\Sigma_{\mathrm{g}}^-$, with the largest spin multiplicity, is lowest in energy and is the ground state (written $\mathrm{X}\,{}^3\Sigma_{\mathrm{g}}^-$); next comes $\mathrm{a}\,{}^1\Delta_{\mathrm{g}}$, with the larger $\Lambda$ ($0.98\,\mathrm{eV}$ higher), and then $\mathrm{b}\,{}^1\Sigma_{\mathrm{g}}^+$ ($1.63\,\mathrm{eV}$ higher), in agreement with experiment. $\mathrm{a}\,{}^1\Delta_{\mathrm{g}}$ is the singlet oxygen of photochemistry and photodynamic therapy, whose reactivity differs greatly from that of ground-state triplet oxygen. The same derivation is simpler with group theory ([6.2.11](/6.2.11)). The $1\pi_{\mathrm{u}}^2$ configuration of $\ce{B2}$ gives the same three terms (with parity g), and its ground state is also $^3\Sigma_{\mathrm{g}}^-$.

## 8.9. Selection Rules for Diatomic Molecules

As for atomic spectra, electric-dipole selection rules are determined by whether the **transition dipole moment** $\boldsymbol{p}_{\mathrm{fi}} = \langle\Psi_{\mathrm{f}}|-e\sum_i\boldsymbol{r}_i|\Psi_{\mathrm{i}}\rangle$ vanishes ([6.2.3](/6.2.3)). Electric-dipole transitions between two terms of a diatomic molecule satisfy:

1. $\Delta\Lambda = 0, \pm 1$: the $z$ component of the dipole operator corresponds to $\lambda = 0$ and the $x \pm \mathrm{i}y$ components to $\lambda = \pm 1$, so coupling with the initial state can change $\Lambda$ only by 0 or $\pm 1$.
2. $\Delta S = 0$: the electric dipole operator does not involve spin.
3. For Σ states: $\Sigma^+ \leftrightarrow \Sigma^+$ and $\Sigma^- \leftrightarrow \Sigma^-$ are allowed and $\Sigma^+ \leftrightarrow \Sigma^-$ is forbidden, because the $z$ component of the dipole operator is symmetric under reflection in a plane containing the bond axis (it belongs to $\Sigma^+$).
4. For homonuclear diatomics: $\mathrm{g} \leftrightarrow \mathrm{u}$ is allowed and $\mathrm{g} \leftrightarrow \mathrm{g}$ and $\mathrm{u} \leftrightarrow \mathrm{u}$ are forbidden, because the dipole operator $-e\boldsymbol{r}$ changes sign under inversion (it is u). This is the form of the Laporte rule in diatomic molecules.

**Example 8.9.1** Determine whether two transitions of $\ce{O2}$ are allowed: (a) $\mathrm{B}\,{}^3\Sigma_{\mathrm{u}}^- \leftarrow \mathrm{X}\,{}^3\Sigma_{\mathrm{g}}^-$; (b) $\mathrm{b}\,{}^1\Sigma_{\mathrm{g}}^+ \leftarrow \mathrm{X}\,{}^3\Sigma_{\mathrm{g}}^-$.

(a) $\Delta\Lambda = 0$, $\Delta S = 0$, $\Sigma^- \leftrightarrow \Sigma^-$, and $\mathrm{u} \leftrightarrow \mathrm{g}$ are all satisfied, so the transition is allowed. This is the Schumann–Runge band of $\ce{O2}$ at $175$–$200\,\mathrm{nm}$, whose strong absorption makes $\ce{O2}$ in the upper atmosphere absorb shorter-wavelength ultraviolet light and photodissociate.

(b) $\Delta S \ne 0$, $\Sigma^+ \leftrightarrow \Sigma^-$, and $\mathrm{g} \leftrightarrow \mathrm{g}$: all three rules are violated, and the electric-dipole transition is strictly forbidden. Its absorption at $762\,\mathrm{nm}$ (the atmospheric A band) is a magnetic-dipole transition, extremely weak, but the optical path of $\ce{O2}$ in the atmosphere is so long that it can still be observed in the solar spectrum.

:::

These judgments can be made uniformly and simply with the direct-product method of group theory ([6.2.11](/6.2.11), [6.2.17](/6.2.17)).

## Summary

| Topic | Key points |
|---|---|
| LCAO-MO | $\psi = \sum_i c_i\chi_i$; secular equations (8.1), $\det(H - ES) = 0$ |
| $\ce{H2+}$ | overlap integral $S$ and resonance integral $\beta$ (Definition 8.1.1); $E_\pm = \frac{\alpha \pm \beta}{1 \pm S}$ (Eq. (8.2)), $\psi_\pm \propto \chi_{\mathrm{A}} \pm \chi_{\mathrm{B}}$; antibonding rises more than bonding falls (Pauli repulsion); parity g/u (Definition 8.1.2) |
| MO treatment of $\ce{H2}$ | $\Psi_1 = \lvert\psi_+\bar\psi_+\rvert$; $E = 2h_{++} + J_{++} = 2\varepsilon_+ - J_{++}$, Eq. (8.3); equal covalent and ionic weights, wrong dissociation limit |
| Configuration interaction (Definition 8.3.1) | configurations of the same symmetry $\Psi_1$, $\Psi_4$ ($^1\Sigma_{\mathrm{g}}^+$) mix; MO ($c_4 = 0$), VB, and CI are cases in one variational space |
| Three principles of bonding | symmetry matching (no bond if $S = \beta = 0$), similar energies (for a large gap $\Delta E \approx \beta^2/\Delta\alpha$), maximum overlap |
| Symmetry classification | σ, π, δ ($\lambda = 0, 1, 2$); homonuclear: bonding σ is g, bonding π is u; the quadruple bond of $\ce{[Re2Cl8]^2-}$ (Example 8.5.1) |
| Homonuclear diatomics | s–p mixing gives $2\sigma_{\mathrm{g}} > 1\pi_{\mathrm{u}}$ for $Z \le 7$; bond order $b = \frac{1}{2}(N_{\text{bonding}} - N_{\text{antibonding}})$; $\ce{B2}$, $\ce{O2}$ are $^3\Sigma_{\mathrm{g}}^-$, paramagnetic |
| Heteronuclear diatomics | bonding orbital polarized toward the low-energy (electronegative) atom: polar bond; $3\sigma$ of HF mainly F 2p; $5\sigma$ (σ donation) and $2\pi$ (π back-donation) of CO are both at the C end |
| Term symbols (Definition 8.8.1) | ${}^{2S+1}\Lambda_{\mathrm{g/u}}^{(\pm)}$; $\Lambda = \lvert\sum m_\lambda\rvert$; microstate tables; $\ce{O2}$: $^3\Sigma_{\mathrm{g}}^- < {}^1\Delta_{\mathrm{g}} < {}^1\Sigma_{\mathrm{g}}^+$ |
| Selection rules | $\Delta\Lambda = 0, \pm 1$; $\Delta S = 0$; $\Sigma^+ \leftrightarrow \Sigma^+$, $\Sigma^- \leftrightarrow \Sigma^-$; $\mathrm{g} \leftrightarrow \mathrm{u}$ |

## Questions

1. At $R = 2\,a_0$, two H 1s orbitals have $S = 0.586$, $j' = 0.473$, $k' = 0.406$ (atomic units). Find the energies of the two states of $\ce{H2+}$ in the LCAO approximation (relative to $\ce{H}(1\mathrm{s}) + \ce{H+}$, including internuclear repulsion), and compare with the exact value $-2.79\,\mathrm{eV}$ (bonding state).

   **Answer** $E_\pm - E_{1\mathrm{s}} = -j' \mp \frac{k' - j'S}{1 \pm S} + \frac{1}{R}$, where $k' - j'S = 0.406 - 0.473\times 0.586 = 0.129$. Bonding state: $-0.473 - 0.129/1.586 + 0.500 = -0.054\,E_{\mathrm{h}} = -1.46\,\mathrm{eV}$; antibonding state: $-0.473 + 0.129/0.414 + 0.500 = 0.339\,E_{\mathrm{h}} = 9.2\,\mathrm{eV}$. The binding energy of the bonding state is only about half the exact value (the LCAO minimum is $1.76\,\mathrm{eV}$ at $2.49\,a_0$), and the rise of the antibonding state is much larger than the fall of the bonding state.
2. Compare the bond lengths of $\ce{N2}$ and $\ce{N2+}$, and of $\ce{O2}$ and $\ce{O2+}$, and give the ground-state term symbols of the two cations.

   **Answer** The HOMO $2\sigma_{\mathrm{g}}$ of $\ce{N2}$ is bonding, so ionization lowers the bond order from 3 to 2.5 and lengthens the bond ($110 \to 112\,\mathrm{pm}$); the open shell of $\ce{N2+}$ is $2\sigma_{\mathrm{g}}^1$, ground state $^2\Sigma_{\mathrm{g}}^+$. The HOMO $1\pi_{\mathrm{g}}$ of $\ce{O2}$ is antibonding, so ionization raises the bond order from 2 to 2.5 and shortens the bond ($121 \to 112\,\mathrm{pm}$); the open shell of $\ce{O2+}$ is $1\pi_{\mathrm{g}}^1$, with $\Lambda = 1$ and $S = \frac{1}{2}$, ground state $^2\Pi_{\mathrm{g}}$.
3. Write the valence electron configuration and ground term symbol of $\ce{NO}$, and state its magnetism.

   **Answer** $\ce{NO}$ has 11 valence electrons, one more than $\ce{N2}$ and $\ce{CO}$, and this electron enters the antibonding $2\pi$ ($\pi^*$): $\cdots 1\pi^4 5\sigma^2 2\pi^1$ (numbering including the inner orbitals). The bond order is 2.5. The open shell $\pi^1$ gives $\Lambda = 1$ and $S = \frac{1}{2}$; a heteronuclear molecule has no parity, so the ground state is $^2\Pi$ (further split by spin–orbit coupling into $^2\Pi_{1/2}$ and $^2\Pi_{3/2}$). With one unpaired electron, it is paramagnetic.
4. Show that the CI wavefunction $c_1\Psi_1 + c_4\Psi_4$ with $c_4/c_1 = -(1 - S)/(1 + S)$ is identical to the Heitler–London $\Psi_{\mathrm{HL}}$.

   **Answer** From the expansion in 8.3.2, the coefficient of the ionic terms is $\frac{c_1}{2(1 + S)} + \frac{c_4}{2(1 - S)}$; substituting $c_4 = -c_1(1 - S)/(1 + S)$ gives $\frac{c_1}{2(1 + S)} - \frac{c_1}{2(1 + S)} = 0$, while the coefficient of the covalent terms is $\frac{c_1}{1 + S} \ne 0$. The spatial part is therefore $\propto \chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)$, and both spin parts are singlets, so it is $\Psi_{\mathrm{HL}}$ (up to a normalization constant).
5. The first strong electric-dipole absorption of $\ce{N2}$ lies in the vacuum ultraviolet. Which of the following transitions from the ground state $\mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$ are electric-dipole allowed: $^1\Pi_{\mathrm{g}}$, $^1\Pi_{\mathrm{u}}$, $^1\Sigma_{\mathrm{u}}^+$, $^1\Sigma_{\mathrm{u}}^-$, $^3\Sigma_{\mathrm{u}}^+$?

   **Answer** Only $^1\Pi_{\mathrm{u}}$ and $^1\Sigma_{\mathrm{u}}^+$ are allowed. $^1\Pi_{\mathrm{g}}$ violates g ↔ u; $^1\Sigma_{\mathrm{u}}^-$ violates the prohibition of $\Sigma^+ \leftrightarrow \Sigma^-$; $^3\Sigma_{\mathrm{u}}^+$ violates $\Delta S = 0$. (The $\mathrm{a}\,{}^1\Pi_{\mathrm{g}} \leftarrow \mathrm{X}$ transition of $\ce{N2}$, the Lyman–Birge–Hopfield band, is a very weak magnetic-dipole and electric-quadrupole transition.)
