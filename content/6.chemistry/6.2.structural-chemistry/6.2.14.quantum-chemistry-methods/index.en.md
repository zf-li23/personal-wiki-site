---
title: Methods of Quantum Chemistry
source_hash: 8711fc75c85a
---

Earlier chapters used molecular orbitals, the Hückel method, and ligand field theory to understand the electronic structure of atoms and molecules qualitatively or semiquantitatively. This chapter introduces the methods by which modern computational chemistry actually solves the electronic Schrödinger equation. They fall into two broad classes. The first is wavefunction theory (WFT), also called ab initio methods: within the **Born–Oppenheimer approximation** we start from the Hartree–Fock method and add electron correlation step by step, which can in principle approach the exact solution systematically. The second is density functional theory (DFT): its basic variable is the electron density rather than the wavefunction, it is far cheaper, and it is today the main tool for computing the electronic structure of complex systems. Both classes need a basis set to turn their equations into matrix problems. [6.2.5](/6.2.5) introduced the self-consistent field and Hartree–Fock methods for atoms; this chapter writes out their matrix form for molecules. The calculations on periodic systems and surface catalysis in [6.2.19](/6.2.19)–[6.2.21](/6.2.21) are almost all carried out with the DFT methods of this chapter.

## 14.1. The Hartree–Fock Method

### 14.1.1. The Hartree–Fock Equations

The Hartree–Fock (HF) method (Section 5.6.2 of [6.2.5](/6.2.5)) approximates the $N$-electron wavefunction by a single Slater determinant of $N$ orthonormal spin orbitals (Definition 5.4.1 of [6.2.5](/6.2.5)) and uses the **variational principle** to find the orbitals of lowest energy. Varying the energy under the constraint of orthonormality (by the **method of Lagrange multipliers**) and then performing a unitary transformation that leaves the determinant unchanged but diagonalizes the multiplier matrix gives the canonical HF equations.

**Definition 14.1.1** Let $\psi_1, \dots, \psi_N$ be the occupied spin orbitals (atomic units). The one-electron operator

$$
\hat{f}(1) = -\frac12\nabla_1^2 - \sum_A\frac{Z_A}{r_{1A}} + \sum_{j=1}^{N}\big[\hat{J}_j(1) - \hat{K}_j(1)\big]
$$
is called the **Fock operator**, where the Coulomb and exchange operators are defined by

$$
\hat{J}_j(1)\,\psi(1) = \Big[\int\frac{\lvert\psi_j(2)\rvert^2}{r_{12}}\,\mathrm{d}\tau_2\Big]\psi(1), \qquad \hat{K}_j(1)\,\psi(1) = \Big[\int\frac{\psi_j^*(2)\,\psi(2)}{r_{12}}\,\mathrm{d}\tau_2\Big]\psi_j(1) .
$$
(The integral $\mathrm{d}\tau_2$ includes summation over the spin coordinate of electron 2, so the exchange term is nonzero only between orbitals of the same spin.)

The canonical HF equations are the eigenvalue equations of the Fock operator,

$$
\hat{f}\,\psi_i = \varepsilon_i\,\psi_i , \tag{14.1}
$$
whose solutions are the canonical molecular orbitals of Section 12.2.1; each orbital belongs to an irreducible representation of the molecular point group, and $\varepsilon_i$ is the orbital energy. $\hat{J}_j$ is the classical electrostatic potential produced by the average charge distribution of electron $j$; $\hat{K}_j$ has no classical counterpart and arises from the antisymmetry of the wavefunction. For $j = i$, $\hat{J}_i\psi_i = \hat{K}_i\psi_i$ and the two terms cancel, so in the HF method an electron does not interact with itself.

$\hat{f}$ depends on its own eigenfunctions, so Eq. (14.1) is a set of nonlinear integro-differential equations. For atoms one can exploit spherical symmetry and solve the radial equations numerically; for general molecules an exact solution is impossible, and a basis set must be introduced.

### 14.1.2. The Roothaan–Hall Equations

Expand the spatial orbitals in $K$ known basis functions,

$$
\psi_i = \sum_{\mu=1}^{K} C_{\mu i}\,\chi_\mu .
$$
The coefficients of all the orbitals form a $K \times K$ coefficient matrix $C$. Substituting into Eq. (14.1), multiplying on the left by $\chi_\nu^*$, and integrating gives

**Theorem 14.1.1 (Roothaan–Hall Equations)** For a closed shell ($N$ electrons occupying $N/2$ spatial orbitals in pairs), the HF equations in the basis $\{\chi_\mu\}$ become the generalized matrix eigenvalue problem

$$
FC = SC\varepsilon , \tag{14.2}
$$
where $S_{\mu\nu} = \langle\chi_\mu\vert\chi_\nu\rangle$ is the overlap matrix, $\varepsilon$ is the diagonal matrix with the orbital energies $\varepsilon_i$ on its diagonal, and the Fock matrix is

$$
F_{\mu\nu} = H^{\mathrm{core}}_{\mu\nu} + \sum_{\lambda\sigma}P_{\lambda\sigma}\Big[(\mu\nu\vert\lambda\sigma) - \tfrac12(\mu\lambda\vert\nu\sigma)\Big], \qquad P_{\lambda\sigma} = 2\sum_{a=1}^{N/2}C_{\lambda a}C_{\sigma a}^* ,
$$
with $H^{\mathrm{core}}_{\mu\nu}$ the matrix elements of the kinetic energy and nuclear attraction, $P$ the density matrix, and $(\mu\nu\vert\lambda\sigma) = \iint\chi_\mu^*(1)\chi_\nu(1)\,r_{12}^{-1}\,\chi_\lambda^*(2)\chi_\sigma(2)\,\mathrm{d}\boldsymbol{r}_1\mathrm{d}\boldsymbol{r}_2$ the two-electron integrals.

:::

Eq. (14.2) has the same form as the LCAO secular equations $H\boldsymbol{c} = ES\boldsymbol{c}$ (Eq. (12.1)), only with the Hamiltonian matrix replaced by the Fock matrix: solving the HF equations means diagonalizing $F$. The difference is that $F$ depends on the unknown coefficients $C$ through the density matrix, so the solution must be found iteratively. There are about $K^4/8$ two-electron integrals, which is why the cost of the HF method grows formally as $K^4$.

### 14.1.3. Self-Consistent Field Iteration

**Algorithm 14.1.1 (Self-Consistent Field Solution of the Roothaan–Hall Equations)**

1. Choose the molecular geometry and basis set, and compute $S$, $H^{\mathrm{core}}$, and the two-electron integrals.
2. Make an initial guess for the coefficient matrix $C$ (for example by diagonalizing $H^{\mathrm{core}}$ or by a Hückel-type method) and compute the density matrix $P$.
3. Construct the Fock matrix $F$ from $P$.
4. Solve the generalized eigenvalue problem $FC = SC\varepsilon$ to obtain new $C$ and $\varepsilon$, occupy the $N/2$ orbitals in order of increasing energy, and obtain a new $P$.
5. If the difference between the new and old $P$ (or total energy) is below a threshold, the calculation has converged; compute the total energy $E_{\mathrm{HF}} = \frac12\sum_{\mu\nu}P_{\nu\mu}\big(H^{\mathrm{core}}_{\mu\nu} + F_{\mu\nu}\big) + V_{\mathrm{nn}}$ ($V_{\mathrm{nn}}$ is the internuclear repulsion). Otherwise return to step 3.

:::

```mermaid
flowchart LR
  A[Geometry and basis set] --> B[Integrals S, H, two-electron]
  B --> C[Initial guess C → P]
  C --> D[Build Fock matrix F]
  D --> E[Solve FC = SCε]
  E --> F{P converged?}
  F -- No --> D
  F -- Yes --> G[E, orbitals, properties]
```

Practical programs also use extrapolation and convergence-acceleration techniques (such as the DIIS method, which forms linear combinations of the Fock matrices of previous iterations). By Koopmans' theorem (Theorem 5.6.1 of [6.2.5](/6.2.5)), the converged orbital energies approximate the ionization energies (Section 12.1.3). For open-shell systems one may use different spatial orbitals for $\alpha$ and $\beta$ spins (unrestricted HF, UHF), at the price that the wavefunction is no longer an eigenfunction of $\hat{S}^2$.

## 14.2. Basis Sets

### 14.2.1. Slater-Type and Gaussian-Type Orbitals

**Definition 14.2.1 (Basis Set)** A set of known functions $\{\chi_\mu\}$ used to expand molecular orbitals (or other one-electron functions) is called a **basis set**.

LCAO uses atomic orbitals as the basis set ([6.2.8](/6.2.8), [6.2.12](/6.2.12)). There are two main choices for the functional form of the atomic orbitals.

**Definition 14.2.2** Functions centered on a nucleus of the form

$$
\chi^{\mathrm{STO}}_{n,l,m}(r, \theta, \phi) = N\,r^{n-1}\mathrm{e}^{-\zeta r}\,Y_{lm}(\theta, \phi)
$$
are called **Slater-type orbitals** (STOs, Slater 1930), and functions of the form

$$
\chi^{\mathrm{GTO}}(x, y, z) = N\,x^{a}y^{b}z^{c}\,\mathrm{e}^{-\alpha r^2}
$$
($a + b + c = l$, with the nucleus as origin) are called **Gaussian-type orbitals** (GTOs, Boys 1950). $\zeta$ and $\alpha$ are orbital exponents and $N$ is a normalization constant ($r$ in units of $a_0$).

The form of the STO comes from hydrogen-like orbitals ([6.2.4](/6.2.4)) and has two correct physical features: a cusp at the nucleus (the slope of the electron density is fixed by the nuclear charge) and $\mathrm{e}^{-\zeta r}$ decay at long range. The orbital exponent $\zeta$ is usually optimized in advance by atomic calculations (it is close to the effective nuclear charge of Slater's rules). The drawback of STOs is that the multicenter Coulomb and exchange integrals have no simple analytic expressions, so calculations are very slow. A GTO has zero slope at the nucleus and decays too fast at long range, so a single GTO is a poor atomic orbital. It does, however, satisfy the Gaussian product theorem: the product of two Gaussians centered at $\boldsymbol{A}$ and $\boldsymbol{B}$ is a Gaussian centered at a point on the line joining them,

$$
\mathrm{e}^{-\alpha\lvert\boldsymbol{r} - \boldsymbol{A}\rvert^2}\,\mathrm{e}^{-\beta\lvert\boldsymbol{r} - \boldsymbol{B}\rvert^2} = \exp\!\Big(-\frac{\alpha\beta}{\alpha + \beta}\lvert\boldsymbol{A} - \boldsymbol{B}\rvert^2\Big)\,\mathrm{e}^{-(\alpha + \beta)\lvert\boldsymbol{r} - \boldsymbol{P}\rvert^2}, \qquad \boldsymbol{P} = \frac{\alpha\boldsymbol{A} + \beta\boldsymbol{B}}{\alpha + \beta} .
$$
As a result, four-center two-electron integrals reduce to two-center integrals, all of which can be evaluated efficiently in analytic form. Fitting an STO by a fixed linear combination of a few GTOs combines the advantages of both.

**Definition 14.2.3 (Contracted Gaussian Function)** A basis function $\chi_\mu = \sum_k d_{k\mu}\,g_k(\alpha_k)$ formed as a linear combination with fixed coefficients of several GTOs (called primitive functions) is called a contracted Gaussian function; the coefficients $d_{k\mu}$ and exponents $\alpha_k$ are determined in advance and held fixed in molecular calculations.

GTOs are now the mainstream basis for molecular calculations. The common kinds are as follows (names follow the notation of Pople and coworkers):

- STO-$n$G ($n = 2$–$6$): each atomic orbital is represented by one contracted function fitted with $n$ primitive GTOs. With only one basis function per occupied atomic orbital, this is called a minimal basis set. For example, the $1\mathrm{s}$ function with $\zeta = 1$ in STO-3G is $0.1543\,g(2.2277) + 0.5353\,g(0.4058) + 0.4446\,g(0.1098)$ ($g(\alpha)$ is a normalized s-type GTO).
- Split-valence basis sets: inner orbitals still use one contracted function, while valence orbitals use two (double-ζ) or three (triple-ζ) functions of different contraction, so that the valence orbitals can expand and contract in the molecule. In 6-31G, the inner shell has 1 function contracted from 6 primitives, and the valence shell is split into two functions built from 3 and 1 primitives; 6-311G has a triple-ζ valence shell.
- Polarization functions: functions with angular momentum higher than that of the occupied valence orbitals (d on heavy atoms, p on H), which let orbitals distort along bonding directions, written 6-31G(d) (formerly 6-31G\*) and 6-31G(d,p) (6-31G\*\*).
- Diffuse functions: functions with very small exponents that extend far into space, used for anions, excited states, and weak interactions, written 6-31+G (on heavy atoms) and 6-31++G (also on H).
- Correlation-consistent basis sets cc-pV$X$Z ($X$ = D, T, Q, 5, …, Dunning): functions are added systematically in groups according to their contribution to the correlation energy; the prefix aug- indicates added diffuse functions.

![The $1\mathrm{s}$ STO of the $\ce{H}$ atom ($\zeta = 1$) and least-squares fits with 1, 2, and 3 Gaussians (STO-1G, STO-2G, STO-3G). Left: radial function $R(r)$; the GTOs have no cusp at the nucleus and decay too fast at long range. Right: radial distribution function $r^2R^2$; 3 GTOs already reproduce well the region where the electron is mainly found](./plots/sto-ng.py)

Periodic systems ([6.2.19](/6.2.19)) commonly use plane waves $\mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{r}}$ as the basis set, which are naturally compatible with the translational symmetry of the crystal, with core electrons replaced by pseudopotentials.

### 14.2.2. The Complete Basis Set Limit

The larger the basis set, the closer the result comes to the value of the method in a complete basis, and the greater the cost. Enlarging the basis systematically (such as cc-pVDZ → cc-pVTZ → cc-pVQZ) and extrapolating the energy to an infinitely large basis gives the *complete basis set limit* (CBS limit); a common extrapolation formula for the correlation energy is $E_X = E_{\mathrm{CBS}} + AX^{-3}$. The CBS limit of the HF method is called the HF limit. The error in a calculated result therefore has two sources, the approximations of the method itself (such as the neglect of electron correlation in HF) and the incompleteness of the basis set, which must be controlled separately.

## 14.3. Electron Correlation and Post-Hartree–Fock Methods

### 14.3.1. The Correlation Energy

Even the HF limit does not predict energy changes in chemical processes well. The reason is that in the independent-particle picture of HF each electron feels only the average field of the others: electrons of parallel spin avoid each other because the wavefunction is antisymmetric, but electrons of antiparallel spin do not avoid each other instantaneously (**electron correlation**, Section 5.6.3 of [6.2.5](/6.2.5)).

**Definition 14.3.1 (Correlation Energy)** Within the Born–Oppenheimer approximation, the difference $E_{\mathrm{corr}} = E_{\mathrm{exact}} - E_{\mathrm{HF}}$ between the exact nonrelativistic energy of a system and its HF-limit energy is called the **correlation energy**; by the variational principle, $E_{\mathrm{corr}} < 0$.

The correlation energy is only about 1% of the total energy, but it is of the same order of magnitude as bond energies and reaction energies: for example, the dissociation energy of $\ce{F2}$ predicted by HF is negative (the molecule is unstable). Electron correlation is often divided into two kinds. Dynamical correlation comes from the instantaneous avoidance of electrons and is present in all systems. Static correlation arises when several configurations of similar energy are equally important, so that a single determinant is qualitatively wrong, as in stretched $\ce{H2}$ (Section 8.2.3 of [6.2.8](/6.2.8)), diradicals, and many transition metal systems.

The methods for computing the correlation energy are known collectively as *post-Hartree–Fock methods*. All start from the HF solution. With $K$ basis functions HF gives $2K$ spin orbitals, of which $N$ are occupied (labeled $i, j, k, \dots$) and the remaining $2K - N$ are unoccupied (virtual orbitals, labeled $a, b, c, \dots$). "Exciting" electrons from occupied to virtual orbitals gives excited determinants that differ from the ground determinant $\Phi_0$: singly excited $\Phi_i^a$, doubly excited $\Phi_{ij}^{ab}$, and so on.

### 14.3.2. Configuration Interaction

**Configuration interaction** (CI, Definition 8.3.1 of [6.2.8](/6.2.8)) writes the wavefunction as a linear combination of the ground determinant and excited determinants,

$$
\Psi_{\mathrm{CI}} = c_0\Phi_0 + \sum_{i,a}c_i^a\Phi_i^a + \sum_{i<j,\, a<b}c_{ij}^{ab}\Phi_{ij}^{ab} + \sum_{i<j<k,\, a<b<c}c_{ijk}^{abc}\Phi_{ijk}^{abc} + \cdots ,
$$
with coefficients determined by the **linear variation method**, that is, by diagonalizing the Hamiltonian matrix in the basis of these determinants.

- Keeping only single excitations gives CIS, keeping up to double excitations CISD, and so on. By Brillouin's theorem the Hamiltonian matrix elements $\langle\Phi_0\vert\hat{H}\vert\Phi_i^a\rangle$ between the HF determinant and singly excited determinants vanish, so CIS does not improve the ground-state energy (it is used to compute excited states); double excitations contribute most to the ground-state correlation energy.
- Including all excitations gives full configuration interaction (FCI). FCI is the exact solution of the Schrödinger equation within the given basis, and the CBS limit of FCI is the exact nonrelativistic solution within the Born–Oppenheimer approximation. But the number of determinants, $\binom{2K}{N}$, grows exponentially with system size, so FCI can currently be used only for very small molecules.
- Truncated CI is not size consistent.

**Definition 14.3.2 (Size Consistency)** A method is **size consistent** if for two noninteracting systems A and B infinitely far apart it gives $E(\mathrm{A} \cdots \mathrm{B}) = E(\mathrm{A}) + E(\mathrm{B})$.

For example, for two He atoms infinitely far apart, simultaneous double excitation on each atom is a quadruple excitation of the whole system, which CISD does not contain, so the CISD energy $E(\mathrm{He} \cdots \mathrm{He})$ lies above $2E(\mathrm{He})$. HF, FCI, coupled cluster, and MP perturbation methods are all size consistent.

Excitation of core electrons has little effect on chemical properties, so one may perform FCI only in a few orbitals around the valence shell (the active space), which is called complete active space CI (CASCI). In CI calculations the orbitals are fixed at the HF orbitals; optimizing the configuration coefficients and orbitals simultaneously gives the multiconfigurational self-consistent field (MCSCF) method, and MCSCF in an active space is CASSCF. CASSCF is the standard method for treating static correlation.

### 14.3.3. The Coupled Cluster Method

**Definition 14.3.3 (Coupled Cluster Method)** The method that writes the wavefunction in exponential form

$$
\Psi_{\mathrm{CC}} = \mathrm{e}^{\hat{T}}\Phi_0, \qquad \hat{T} = \hat{T}_1 + \hat{T}_2 + \hat{T}_3 + \cdots ,
$$
where the cluster operators $\hat{T}_1\Phi_0 = \sum_{i,a}t_i^a\Phi_i^a$, $\hat{T}_2\Phi_0 = \sum_{i<j,\, a<b}t_{ij}^{ab}\Phi_{ij}^{ab}$, and so on generate all single excitations, double excitations, …, and the amplitudes $t$ are obtained from the projected Schrödinger equation, is called the **coupled cluster method** (CC).

Expanding the exponential and grouping by excitation level,

$$
\mathrm{e}^{\hat{T}} = 1 + \hat{T}_1 + \Big(\hat{T}_2 + \tfrac12\hat{T}_1^2\Big) + \Big(\hat{T}_3 + \hat{T}_1\hat{T}_2 + \tfrac16\hat{T}_1^3\Big) + \cdots .
$$
Even if only $\hat{T} = \hat{T}_1 + \hat{T}_2$ is kept (CCSD), the wavefunction contains quadruple-excitation terms such as $\frac12\hat{T}_2^2$, which describe precisely two electron pairs each correlating independently; this makes CC size consistent, whereas CISD is not. With all the $\hat{T}_n$ included, CC is equivalent to FCI. CCSDT is too expensive, so triple excitations are usually estimated perturbatively on top of CCSD, giving CCSD(T). For single-reference systems, the CBS limit of CCSD(T) usually reaches "chemical accuracy" of about $4\,\mathrm{kJ\,mol^{-1}}$, and it is known as the "gold standard" of quantum chemistry.

### 14.3.4. Møller–Plesset Perturbation Theory

**Definition 14.3.4 (Møller–Plesset Perturbation Theory)** The method that takes the sum of the Fock operators of all electrons as the zeroth-order Hamiltonian, $\hat{H}^{(0)} = \sum_i\hat{f}(i)$, with perturbation $\hat{H} - \hat{H}^{(0)}$, and computes the energy order by order with Rayleigh–Schrödinger **perturbation theory** ([6.2.3](/6.2.3)) is called **Møller–Plesset perturbation theory**; a calculation to order $n$ is denoted MP$n$.

The HF determinant is an eigenfunction of $\hat{H}^{(0)}$; the zeroth-order energy is the sum of the occupied orbital energies, and the sum of the zeroth- and first-order energies is exactly the HF energy, so electron correlation begins at second order. By the second-order energy formula and Brillouin's theorem, only double excitations contribute:

$$
E^{(2)} = \sum_{i<j}\sum_{a<b}\frac{\lvert\langle ij\Vert ab\rangle\rvert^2}{\varepsilon_i + \varepsilon_j - \varepsilon_a - \varepsilon_b} \le 0 ,
$$
where $\langle ij\Vert ab\rangle$ are antisymmetrized two-electron integrals. MP2 is the cheapest correlated method and is commonly used for weak interactions and geometry optimization. MP$n$ is not variational, and the series does not necessarily converge; in practice it is rarely taken beyond MP4.

### 14.3.5. Computational Cost

The methods above form a hierarchy: from HF to FCI the accuracy can be improved systematically up to the exact solution. This is the most attractive feature of wavefunction methods. The price is that the cost grows steeply with the number of basis functions $K$:

| Method | HF | MP2 | CISD, CCSD | CCSD(T) | FCI |
|---|---|---|---|---|---|
| Formal scaling | $K^4$ | $K^5$ | $K^6$ | $K^7$ | exponential |

$K^7$ means that doubling the size of the system increases the cost about 128-fold. HF is affordable but not accurate enough to describe chemical change, while methods reaching chemical accuracy can be used only for small molecules. Density functional theory offers another route: the common DFT methods cost about $K^3$–$K^4$ yet are far more accurate than HF.

## 14.4. Density Functional Theory

### 14.4.1. The Hohenberg–Kohn Theorems

The $N$-electron wavefunction $\Psi(\boldsymbol{r}_1, \dots, \boldsymbol{r}_N)$ has $3N$ spatial variables, whereas the electron density

$$
\rho(\boldsymbol{r}) = N\int\lvert\Psi(\boldsymbol{r}, \boldsymbol{r}_2, \dots, \boldsymbol{r}_N)\rvert^2\,\mathrm{d}\boldsymbol{r}_2\cdots\mathrm{d}\boldsymbol{r}_N
$$
has only 3 (spin is omitted here). In the electronic Hamiltonian, the kinetic energy and electron–electron repulsion are the same for all $N$-electron systems; they differ only in the external potential produced by the nuclei, $v_{\mathrm{ext}}(\boldsymbol{r}) = -\sum_A Z_A/\lvert\boldsymbol{r} - \boldsymbol{R}_A\rvert$. In 1964 Hohenberg and Kohn proved two theorems, the *Hohenberg–Kohn theorems*, which established the basis for replacing the wavefunction by the density.

**Theorem 14.4.1 (First Hohenberg–Kohn Theorem)** The electron density $\rho_0(\boldsymbol{r})$ of a nondegenerate ground state uniquely determines the external potential $v_{\mathrm{ext}}(\boldsymbol{r})$ (up to an additive constant). Hence $\rho_0$ determines the Hamiltonian and therefore the ground-state energy and all properties of the system: the ground-state energy is a functional of the ground-state density, $E_0 = E[\rho_0]$.

**Proof** Suppose two external potentials $v$ and $v'$ whose difference is not constant have different ground states $\Psi \ne \Psi'$ but give the same density $\rho$. By the **variational principle**, using $\Psi'$ as a trial function for $\hat{H}$,

$$
E_0 < \langle\Psi'\vert\hat{H}\vert\Psi'\rangle = \langle\Psi'\vert\hat{H}'\vert\Psi'\rangle + \langle\Psi'\vert\hat{H} - \hat{H}'\vert\Psi'\rangle = E_0' + \int\big[v(\boldsymbol{r}) - v'(\boldsymbol{r})\big]\rho(\boldsymbol{r})\,\mathrm{d}\boldsymbol{r} .
$$
Interchanging primed and unprimed quantities likewise gives $E_0' < E_0 + \int(v' - v)\rho\,\mathrm{d}\boldsymbol{r}$. Adding the two inequalities yields $E_0 + E_0' < E_0' + E_0$, a contradiction. $\square$

**Theorem 14.4.2 (Second Hohenberg–Kohn Theorem)** For the energy functional $E_v[\rho]$ defined by the external potential $v_{\mathrm{ext}}$, any trial density with $\rho'(\boldsymbol{r}) \ge 0$ and $\int\rho'(\boldsymbol{r})\,\mathrm{d}\boldsymbol{r} = N$ that corresponds to some $N$-electron wavefunction satisfies $E_v[\rho'] \ge E_0$, with equality if and only if $\rho' = \rho_0$.

The second theorem is the variational principle in density form: the ground-state density minimizes the energy functional.

**Definition 14.4.1 (Density Functional Theory)** The theory that takes the electron density as the basic variable and determines the ground-state energy and properties by minimizing the energy functional is called **density functional theory** (DFT).

DFT is theoretically rigorous, and computational methods based on it are also called first-principles methods. The difficulty is that the form of $E[\rho]$ is unknown, especially for the kinetic energy. The early Thomas–Fermi–Dirac model, which used the density directly as the variable, wrote the kinetic energy in the local form of the uniform electron gas; its accuracy was very poor, and it could not even give chemical bonds.

### 14.4.2. The Kohn–Sham Equations

In 1965 Kohn and Sham found a way out: introduce a fictitious reference system of noninteracting electrons whose ground-state density equals that of the real system. The wavefunction of a noninteracting system is exactly a Slater determinant, its kinetic energy $T_{\mathrm{s}}$ can be computed exactly from the orbitals, and $T_{\mathrm{s}}$ is the major part of the true kinetic energy.

**Definition 14.4.2 (Kohn–Sham Equations)** Write the energy functional as

$$
E[\rho] = T_{\mathrm{s}}[\rho] + \int v_{\mathrm{ext}}(\boldsymbol{r})\rho(\boldsymbol{r})\,\mathrm{d}\boldsymbol{r} + \frac12\iint\frac{\rho(\boldsymbol{r})\rho(\boldsymbol{r}')}{\lvert\boldsymbol{r} - \boldsymbol{r}'\rvert}\,\mathrm{d}\boldsymbol{r}\,\mathrm{d}\boldsymbol{r}' + E_{\mathrm{xc}}[\rho] ,
$$
whose terms are in turn the kinetic energy of the noninteracting system, the nucleus–electron attraction, the classical electron–electron Coulomb repulsion (the Hartree energy $J[\rho]$), and the exchange–correlation energy. Varying the orbitals in $\rho = \sum_i^{\text{occ}}\lvert\psi_i\rvert^2$ gives the one-electron equations

$$
\Big[-\frac12\nabla^2 + v_{\mathrm{ext}}(\boldsymbol{r}) + \int\frac{\rho(\boldsymbol{r}')}{\lvert\boldsymbol{r} - \boldsymbol{r}'\rvert}\,\mathrm{d}\boldsymbol{r}' + v_{\mathrm{xc}}(\boldsymbol{r})\Big]\psi_i = \varepsilon_i\psi_i, \qquad v_{\mathrm{xc}}(\boldsymbol{r}) = \frac{\delta E_{\mathrm{xc}}[\rho]}{\delta\rho(\boldsymbol{r})} ,
$$
called the **Kohn–Sham equations**; the $\psi_i$ are called Kohn–Sham orbitals.

The Kohn–Sham equations are similar in form to the HF equations (14.1) and are likewise turned into matrix equations with a basis set and solved iteratively by the self-consistent field method (replacing the Fock matrix in Algorithm 14.1.1 by the Kohn–Sham matrix), at a cost comparable to or even lower than that of HF. The difference is that HF has exact exchange and no correlation at all, whereas in the Kohn–Sham equations both exchange and correlation are contained in $E_{\mathrm{xc}}$.

**Definition 14.4.3 (Exchange–Correlation Functional)** $E_{\mathrm{xc}}[\rho]$ in the Kohn–Sham energy expression is called the **exchange–correlation functional**. It contains the exchange energy, the correlation energy, and everything not accounted for in the differences between the true kinetic energy and $T_{\mathrm{s}}$ and between the true electron repulsion and the Hartree energy.

If the exact $E_{\mathrm{xc}}$ were known, the Kohn–Sham method would give the exact ground-state energy and density. But its form is unknown, and all the approximations are concentrated in this term: the development of DFT methods is essentially a search for ever better approximate exchange–correlation functionals.

### 14.4.3. Approximate Functionals and Jacob's Ladder

**Definition 14.4.4** The approximation $E_{\mathrm{xc}}^{\mathrm{LDA}}[\rho] = \int\rho(\boldsymbol{r})\,\varepsilon_{\mathrm{xc}}^{\mathrm{unif}}\big(\rho(\boldsymbol{r})\big)\,\mathrm{d}\boldsymbol{r}$, which depends only on the electron density at each point, is called the **local density approximation** (LDA), where $\varepsilon_{\mathrm{xc}}^{\mathrm{unif}}(\rho)$ is the exchange–correlation energy per electron in a uniform electron gas of density $\rho$; the approximation that also includes the density gradient $\nabla\rho$, $E_{\mathrm{xc}}^{\mathrm{GGA}}[\rho] = \int f\big(\rho, \nabla\rho\big)\,\mathrm{d}\boldsymbol{r}$, is called the **generalized gradient approximation** (GGA).

The exchange part of LDA has the analytic form $E_{\mathrm{x}}^{\mathrm{LDA}} = -\frac34\big(\frac3\pi\big)^{1/3}\int\rho^{4/3}\,\mathrm{d}\boldsymbol{r}$, and the correlation part is fitted to quantum Monte Carlo calculations of the uniform electron gas. LDA gives tolerable structures for solids but generally overestimates binding energies and is now rarely used for molecules. The function $f$ of GGA is derived from theoretical constraints (as in PBE) or fitted to experimental data (as in BLYP); it strikes a good balance between efficiency and accuracy and is the mainstream choice for periodic systems. Meta-GGA further introduces $\nabla^2\rho$ or the kinetic energy density $\tau(\boldsymbol{r}) = \sum_i^{\text{occ}}\frac12\lvert\nabla\psi_i\rvert^2$ (as in TPSS and SCAN), with somewhat improved accuracy.

**Definition 14.4.5 (Hybrid Functional)** A functional that mixes into the exchange part a proportion of HF exchange computed with Kohn–Sham orbitals,

$$
E_{\mathrm{xc}}^{\mathrm{hybrid}} = a\,E_{\mathrm{x}}^{\mathrm{HF}} + (1 - a)\,E_{\mathrm{x}}^{\mathrm{DFT}} + E_{\mathrm{c}}^{\mathrm{DFT}}
$$
is called a **hybrid functional** (Becke, 1993); $a$ is determined from theoretical models or by fitting thermochemical data.

Hybrid functionals markedly improve the accuracy of molecular thermochemistry and reaction barriers and quickly became the mainstream for molecular calculations, for example B3LYP (GGA hybrid, $a = 0.20$), PBE0 ($a = 0.25$), and M06-2X (meta-GGA hybrid). On this basis, double-hybrid functionals also mix into the correlation part an MP2 correlation energy computed with Kohn–Sham orbitals:

$$
E_{\mathrm{xc}}^{\mathrm{DH}} = a_{\mathrm{x}}E_{\mathrm{x}}^{\mathrm{HF}} + (1 - a_{\mathrm{x}})E_{\mathrm{x}}^{\mathrm{DFT}} + a_{\mathrm{c}}E_{\mathrm{c}}^{\mathrm{MP2}} + (1 - a_{\mathrm{c}})E_{\mathrm{c}}^{\mathrm{DFT}} ,
$$
such as B2PLYP and XYG3, developed by Zhang Ying, Xu Xin, and Goddard, which are more accurate for weak interactions and reaction barriers.

There are hundreds of approximate functionals. Perdew arranged them into a Jacob's ladder leading to "chemical accuracy": each rung up, the functional uses more information and is generally more accurate and more expensive.

| Rung | Type | Additional information used | Examples |
|---|---|---|---|
| 1 | LDA | $\rho$ | SVWN |
| 2 | GGA | $\nabla\rho$ | PBE, BLYP |
| 3 | meta-GGA | $\tau$ or $\nabla^2\rho$ | TPSS, SCAN |
| 4 | hybrid | occupied orbitals (HF exchange) | B3LYP, PBE0, M06-2X |
| 5 | double hybrid, etc. | virtual orbitals (MP2, RPA correlation) | B2PLYP, XYG3 |

![Schematic of Jacob's ladder: from the Hartree "earth" to the "heaven" of chemical accuracy, each rung of functional uses one more kind of information, generally with higher accuracy and higher cost](./plots/jacobs-ladder.py)

For main-group chemistry this ranking is quite reliable, and one can choose a functional according to the affordable cost and required accuracy. For strongly correlated transition metal systems the situation is much more complicated: pure functionals (without HF exchange) are sometimes better than hybrids, and hybrid functionals can even give a qualitatively wrong ordering of spin states.

### 14.4.4. Problems of Approximate Functionals

The errors of approximate functionals can be traced to their failure to satisfy several properties of the exact functional (Cohen, Mori-Sánchez, and Yang Weitao, 2008):

- Self-interaction error: for a one-electron system the Hartree energy $J[\rho]$ should cancel the exchange energy exactly (in HF this is guaranteed automatically by $\hat{J}_i\psi_i = \hat{K}_i\psi_i$); approximate functionals cancel it incompletely, leaving a residual repulsion of the electron with itself. The dissociation curve of $\ce{H2+}$ is therefore badly wrong.
- Delocalization error: the exact $E(N)$ is piecewise linear between integer electron numbers, while approximate functionals give downward-curving lines and favor states with dispersed charge. The consequences are underestimated reaction barriers and semiconductor band gaps and overestimated delocalization in charge-transfer and conjugated systems.
- Static correlation error: the exact functional should give a state of fractional spin the same energy as one of integer spin; approximate functionals cannot, and so fail to describe stretched $\ce{H2}$ and many strongly correlated systems.
- Dispersion: local and semilocal functionals depend only on the density near a point and cannot describe the long-range $-C_6/R^6$ dispersion attraction between two nonoverlapping electron distributions; an empirical dispersion correction (such as DFT-D) or a nonlocal correlation functional must be added.

Unlike wavefunction methods, DFT offers no systematic route to improve accuracy up to the exact solution: the exact form of $E_{\mathrm{xc}}$ is completely unknown.

## 14.5. Directions of Development

DFT moves all the difficulty of the many-electron problem into the "black box" $E_{\mathrm{xc}}$ and then approximates (fits) it with ever more complicated forms. A natural development is to use **machine learning**: training machine-learned functionals on high-accuracy data; training machine-learned potential energy functions (force fields) to run large-scale molecular dynamics with accuracy approaching DFT or even CCSD(T) at far lower cost; and building machine-learning models from structure to properties. On the other side, wavefunction methods are also advancing to large systems, for example with local correlation methods that exploit the locality of electron correlation to make the cost grow nearly linearly. But as Wigner said, "It is nice to know that the computer understands the problem. But I would like to understand it too." Calculations give numbers; understanding still needs the concepts of molecular orbitals, symmetry, and chemical bonding built up in the earlier chapters.

## Summary

- HF method: the Fock operator (Definition 14.1.1) $\hat{f} = \hat{h} + \sum_j(\hat{J}_j - \hat{K}_j)$; expansion in a basis gives the Roothaan–Hall equations $FC = SC\varepsilon$ (Theorem 14.1.1), with $F$ depending on the density matrix $P$, solved by self-consistent field iteration (Algorithm 14.1.1).
- Basis sets (Definition 14.2.1):

  | Type | Features |
  |---|---|
  | STO (Definition 14.2.2) | cusp at the nucleus and correct exponential decay; integrals hard to compute |
  | GTO (Definition 14.2.2) | Gaussian product theorem, integrals analytic; a single function has a poor shape |
  | contracted GTO (Definition 14.2.3) | STO-$n$G minimal basis; split valence 6-31G, 6-311G; polarization (d,p), diffuse (+); cc-pV$X$Z |
  | plane waves | periodic systems, with pseudopotentials |

- Error = method error + basis set error; extrapolate to the complete basis set limit; the CBS limit of HF is the HF limit.
- Correlation energy $E_{\mathrm{corr}} = E_{\mathrm{exact}} - E_{\mathrm{HF}}$ (Definition 14.3.1); dynamical and static correlation. Post-HF methods:

  | Method | Wavefunction or energy | Size consistent | Scaling |
  |---|---|---|---|
  | CISD | linear combination of $\Phi_0$ and singles and doubles | no | $K^6$ |
  | FCI | all excitations | yes | exponential |
  | CASSCF | active-space FCI + orbital optimization | yes | exponential in active space size |
  | CCSD(T) | $\mathrm{e}^{\hat{T}_1 + \hat{T}_2}\Phi_0$ + perturbative triples | yes | $K^7$ |
  | MP2 | second-order perturbation with $\hat{H}^{(0)} = \sum\hat{f}$ | yes | $K^5$ |

- DFT: the Hohenberg–Kohn theorems (Theorems 14.4.1 and 14.4.2) guarantee that the ground state is determined by the density and that the density obeys a variational principle; the Kohn–Sham equations (Definition 14.4.2) compute $T_{\mathrm{s}}$ exactly with a noninteracting reference system, and the unknown part goes into $E_{\mathrm{xc}}$ (Definition 14.4.3).
- Jacob's ladder: LDA → GGA → meta-GGA → hybrid (Definition 14.4.5) → double hybrid; main errors: self-interaction, delocalization, static correlation, dispersion.
- WFT can approach the exact solution systematically but at high cost; DFT balances efficiency and accuracy but has no route to systematic improvement.

## Questions

1. Show that the $j = i$ Coulomb and exchange terms of the HF equations cancel, and explain what this means for a one-electron system (such as the H atom).

   **Answer** $\hat{J}_i\psi_i(1) = \big[\int\lvert\psi_i(2)\rvert^2r_{12}^{-1}\,\mathrm{d}\tau_2\big]\psi_i(1)$ and $\hat{K}_i\psi_i(1) = \big[\int\psi_i^*(2)\psi_i(2)r_{12}^{-1}\,\mathrm{d}\tau_2\big]\psi_i(1)$ are identical. So the sum over $j$ in the Fock operator may include $j = i$ without introducing self-interaction. For a one-electron system $\hat{f} = -\frac12\nabla^2 - Z/r$ and HF gives the exact solution. In approximate DFT functionals the Hartree term and approximate exchange term do not cancel, so there is an error even for one-electron systems (self-interaction error, Section 14.4.4).

2. Use the Gaussian product theorem to explain why, with GTOs, the four-center two-electron integral $(\mu\nu\vert\lambda\sigma)$ can be reduced to a two-center integral.

   **Answer** $\chi_\mu^*(1)\chi_\nu(1)$ is the product of two Gaussians of electron 1 centered at $\boldsymbol{A}$ and $\boldsymbol{B}$, which by the product theorem is a constant times a Gaussian centered at $\boldsymbol{P}$ (for functions of nonzero angular momentum, the polynomial factor can be re-expanded about $\boldsymbol{P}$); likewise $\chi_\lambda^*(2)\chi_\sigma(2)$ becomes a Gaussian centered at $\boldsymbol{Q}$. The integral then involves only the two centers $\boldsymbol{P}$ and $\boldsymbol{Q}$ and can be evaluated analytically with the Boys function. Products of STOs have no such property.

3. Why is CISD not size consistent while CCSD is? Explain using two noninteracting $\ce{H2}$ molecules.

   **Answer** For a single $\ce{H2}$ (minimal basis, 2 electrons), CISD is FCI and therefore exact. The exact wavefunction of two $\ce{H2}$ molecules infinitely far apart is the product of the two exact molecular wavefunctions, which contains terms with simultaneous double excitation on both molecules, that is, quadruple excitations of the whole system. CISD, truncated at doubles, lacks this term, and its energy is higher than the sum of the two single-molecule energies. In CCSD, $\mathrm{e}^{\hat{T}_2} = 1 + \hat{T}_2 + \frac12\hat{T}_2^2 + \cdots$; with $\hat{T}_2 = \hat{T}_2^{\mathrm{A}} + \hat{T}_2^{\mathrm{B}}$ we have $\mathrm{e}^{\hat{T}_2} = \mathrm{e}^{\hat{T}_2^{\mathrm{A}}}\mathrm{e}^{\hat{T}_2^{\mathrm{B}}}$, so the wavefunction is automatically a product for the two molecules and the energies are additive.

4. A CCSD(T) calculation on a molecule with 100 basis functions takes 1 hour. Estimate the time if the number of basis functions increases to 200. What about MP2 (assume an MP2 calculation with 100 basis functions takes 1 minute)?

   **Answer** CCSD(T) scales as $K^7$: a factor of $2^7 = 128$, about 128 hours (more than 5 days). MP2 scales as $K^5$: a factor of $2^5 = 32$, about 32 minutes. This is why DFT or MP2 is often used for large systems and local correlation methods are developed to reduce the scaling.

5. Why does the first Hohenberg–Kohn theorem guarantee that "the density determines everything" but not tell us how to obtain the energy from the density? How does the Kohn–Sham method get around this difficulty?

   **Answer** The first theorem only proves that the functional $E[\rho]$ exists and is unique without giving its form; the second gives a variational principle. When the energy is written directly as an explicit functional of the density (Thomas–Fermi type), the hardest part is the kinetic energy, for which local approximations have large errors. The Kohn–Sham method introduces a noninteracting system with the same density as the real one, computes its kinetic energy $T_{\mathrm{s}}$ (the great bulk of the true kinetic energy) exactly from orbitals, computes the classical part of the Coulomb repulsion exactly as well, and leaves only the small remainder to be approximated in $E_{\mathrm{xc}}$. The price is that orbitals are reintroduced and the equations resemble those of HF.

6. Semiconductor band gaps computed with PBE (GGA) are systematically too small and improve markedly with hybrid functionals (such as HSE06). Explain in terms of the delocalization error.

   **Answer** The exact functional has $E(N)$ piecewise linear between integers, and the band gap equals $E(N+1) + E(N-1) - 2E(N)$, which includes the jump in the slope of $E(N)$ at the integer (the derivative discontinuity). The GGA $E(N)$ curves downward without a slope jump, and the Kohn–Sham HOMO–LUMO gap is much smaller than the true band gap (delocalization error). The HF $E(N)$ curves upward and tends to overestimate the gap. A hybrid functional mixes in part of HF exchange, so the two opposite curvatures partly cancel, $E(N)$ becomes closer to linear, and the band gap improves.
