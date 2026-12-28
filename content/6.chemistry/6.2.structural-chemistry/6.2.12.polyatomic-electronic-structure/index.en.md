---
title: Electronic Structure of Polyatomic Molecules
source_hash: 762ef2928493
---

In [6.2.8](/6.2.8) we treated diatomic molecules by linear combination of atomic orbitals, and in [6.2.9](/6.2.9)–[6.2.11](/6.2.11) we built up the machinery of point groups and group representations. This chapter combines the two to treat polyatomic molecules. The basic method is still LCAO-MO: we solve the secular equations obtained from the variation method and find molecular orbitals that extend over the whole molecule. The role of group theory is to block the secular determinant according to irreducible representations, which greatly simplifies both the calculation and its interpretation. In Section 12.1 we use this method to find the electronic structures of $\ce{H2O}$, $\ce{NH3}$, and $\ce{CH4}$ and test them against photoelectron spectroscopy. Delocalized molecular orbitals do not correspond to the "bonds" and "lone pairs" familiar to chemists; Section 12.2 introduces several ways of extracting a localized picture from the molecular orbitals or the electron density, and Section 12.3 re-examines hybrid orbitals from the same point of view. Sections 12.4–12.6 develop the Hückel method, a further approximation to the secular determinant that accounts quantitatively for conjugation and aromaticity and is also the starting point of the band theory of periodic systems in [6.2.19](/6.2.19). Chemical applications of hybridization and the Hückel method are given in 6.1.3 and in 6.5.2 and 6.5.13; here the emphasis is on their quantum mechanical and group-theoretical foundations.

## 12.1. Molecular Orbital Theory and Symmetry

### 12.1.1. Basic Approximations

The **molecular orbital theory** established in [6.2.7](/6.2.7) and [6.2.8](/6.2.8) rests on two approximations:

- the **Born–Oppenheimer approximation**: the nuclei are regarded as fixed and only the electronic Schrödinger equation is solved, giving a potential energy surface with the nuclear coordinates as variables;
- the independent-particle approximation (Definition 5.5.1 of [6.2.5](/6.2.5)): each electron moves independently in the average field formed by the nuclei and the other electrons, so the many-electron problem reduces to a set of one-electron equations whose solutions are the molecular orbitals $\psi_i$. The many-electron wavefunction is written as a Slater determinant of the occupied spin orbitals (Definition 5.4.1 of [6.2.5](/6.2.5)), for example for a closed-shell molecule

  $$
  \Psi \propto \det\lvert \psi_1\alpha(1)\ \psi_1\beta(2)\ \psi_2\alpha(3)\ \cdots \rvert .
  $$

Molecular orbitals are usually expanded in a set of basis functions. The choice that matches chemical intuition is the **linear combination of atomic orbitals** (LCAO):

$$
\psi = \sum_{i} c_i\phi_i ,
$$
where the atomic orbitals $\{\phi_i\}$ form the basis set (other functions may also be used; periodic systems, for example, commonly use plane waves, see [6.2.14](/6.2.14)). By the **linear variation method**, the coefficients satisfy the **secular equations**

$$
\sum_j \big(H_{ij} - ES_{ij}\big)c_j = 0, \qquad \text{that is,}\quad H\boldsymbol{c} = ES\boldsymbol{c}, \tag{12.1}
$$
with $H_{ij} = \langle\phi_i\vert\hat{H}\vert\phi_j\rangle$ and $S_{ij} = \langle\phi_i\vert\phi_j\rangle$. We first find the energy levels from the secular determinant $\det(H - ES) = 0$, substitute each level back into Eq. (12.1) to find the coefficients, and finally feed the electrons into the molecular orbitals according to the **Pauli exclusion principle** and **Hund's rule** and write down the total wavefunction.

### 12.1.2. Simplification by Group Theory

A set of $n$ basis functions gives a secular determinant of order $n$. By Theorem 11.1.1 and Section 11.4.4 of [6.2.11](/6.2.11), $H_{ij} = S_{ij} = 0$ between basis functions belonging to different irreducible representations. If we first combine the basis functions into **symmetry-adapted linear combinations** (SALCs), the secular determinant therefore splits into several blocks of low order according to the irreducible representations.

**Algorithm 12.1.1 (Group-Theory-Assisted LCAO-MO Method)**

1. Determine the **point group** of the molecule and look up its **character table**.
2. Find the **characters** of the **representation** $\Gamma$ given by the atomic orbital basis: for orbitals of a central atom lying at the common point of all symmetry elements, read the symmetry directly from the last two columns of the character table ($x, y, z$ and the quadratic functions); for orbitals of the other atoms use the simple rule that for each class of operations an orbital left in place counts $+1$, an orbital left in place with its sign reversed counts $-1$, and an orbital moved elsewhere counts $0$.
3. Decompose $\Gamma$ into a direct sum of irreducible representations with the **reduction formula** $a_l = \frac{1}{h}\sum_c g(c)\,\chi^{(l)}(c)^*\chi(c)$.
4. For each irreducible representation with $a_l \ne 0$, apply the **projection operator** $\hat{p}^{(l)} = \frac{d_l}{h}\sum_R \chi^{(l)}(R)^*\hat{R}$ to an atomic orbital to obtain a SALC. The sum runs over every symmetry operation, not just every class; if necessary one can use a subgroup instead (Section 11.5 of [6.2.11](/6.2.11)).
5. Group the SALCs by irreducible representation and solve the low-order secular determinant of each group to obtain the energies and coefficients of the molecular orbitals.
6. Fill in the electrons and write down the electron configuration and total wavefunction; the ground state of a closed-shell molecule is a singlet of the **totally symmetric representation**.

:::

### 12.1.3. The Water Molecule

**Example 12.1.1** Find the valence electronic structure of $\ce{H2O}$ by the LCAO-MO method. The molecule lies in the $xz$ plane with the $z$ axis as the $C_2$ axis, and the basis consists of the O $2\mathrm{s}$ and $2\mathrm{p}$ orbitals and the two H $1\mathrm{s}$ orbitals ($\phi_{1\mathrm{s}}$, $\phi_{1\mathrm{s}'}$). Steps 1–4 were carried out in Example 11.2.3 and Section 11.3.1 of [6.2.11](/6.2.11):

| Irreducible representation | SALC |
|---|---|
| $A_1$ | $\phi_{2\mathrm{s}}$, $\phi_{2\mathrm{p}_z}$, $\frac{1}{\sqrt2}(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $B_1$ | $\phi_{2\mathrm{p}_x}$, $\frac{1}{\sqrt2}(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$ |
| $B_2$ | $\phi_{2\mathrm{p}_y}$ |

$B_2$ has only one basis function, which is itself a molecular orbital: $\psi(b_2) = \phi_{2\mathrm{p}_y}$, with energy $E(b_2) = \alpha_{2\mathrm{p}_y} = \langle\phi_{2\mathrm{p}_y}\vert\hat{H}\vert\phi_{2\mathrm{p}_y}\rangle$. Note that $\hat{H}$ is the one-electron Hamiltonian in the molecule, which contains the attraction of the H nuclei and the average repulsion of the other electrons, so $\alpha_{2\mathrm{p}_y}$ is not equal to the energy of the $2\mathrm{p}$ orbital of a free O atom.

$B_1$ has two basis functions. Let $\phi_1 = \phi_{2\mathrm{p}_x}$ and $\phi_2 = \frac{1}{\sqrt2}(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$. Then

$$
H_{11} = \alpha_{2\mathrm{p}_x}, \qquad H_{22} = \tfrac12(\alpha_{1\mathrm{s}} + \alpha_{1\mathrm{s}'}) = \alpha_{1\mathrm{s}}, \qquad H_{12} = \tfrac{1}{\sqrt2}\big(\beta_{2\mathrm{p}_x,1\mathrm{s}} - \beta_{2\mathrm{p}_x,1\mathrm{s}'}\big) = \sqrt2\,\beta ,
$$
where we used $\beta_{2\mathrm{p}_x,1\mathrm{s}'} = -\beta_{2\mathrm{p}_x,1\mathrm{s}} \equiv -\beta$ (the two H atoms lie on the sides of the positive and negative lobes of $\mathrm{p}_x$). Similarly $S_{11} = S_{22} = 1$ and $S_{12} = \sqrt2\,S$. The secular determinant

$$
\begin{vmatrix} \alpha_{2\mathrm{p}_x} - E & \sqrt2(\beta - ES) \\ \sqrt2(\beta - ES) & \alpha_{1\mathrm{s}} - E \end{vmatrix} = 0
$$
is exactly the problem of two interacting orbitals of different energies studied in [6.2.8](/6.2.8). The three basis functions of $A_1$ give a $3 \times 3$ determinant whose analytic solution is already cumbersome, so it is normally solved numerically. A self-consistent field calculation with a minimal Slater basis at the experimental geometry gives the following (in atomic units; the lowest orbital, dominated by O $1\mathrm{s}$, is labeled $1a_1$).

| Molecular orbital | $\varepsilon/E_{\mathrm{h}}$ | Composition |
|---|---|---|
| $2a_1$ | $-1.28$ | $0.82\phi_{2\mathrm{s}} + 0.13\phi_{2\mathrm{p}_z} + 0.11(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $1b_1$ | $-0.62$ | $0.62\phi_{2\mathrm{p}_x} + 0.30(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$ |
| $3a_1$ | $-0.47$ | $-0.50\phi_{2\mathrm{s}} + 0.79\phi_{2\mathrm{p}_z} + 0.18(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $1b_2$ | $\approx\alpha_{2\mathrm{p}_y}$ | $\phi_{2\mathrm{p}_y}$ (nonbonding) |
| $4a_1$ | $0.61$ | $0.84\phi_{2\mathrm{s}} + 0.70\phi_{2\mathrm{p}_z} - 0.53(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $2b_1$ | $0.75$ | $0.99\phi_{2\mathrm{p}_x} - 0.63(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$ |

(The coefficients are expansion coefficients in a nonorthogonal basis, so their squares do not sum to 1.) The 8 valence electrons fill the four lowest orbitals, giving the ground configuration $(1a_1)^2(2a_1)^2(1b_1)^2(3a_1)^2(1b_2)^2$; the **highest occupied molecular orbital** is the nonbonding $2\mathrm{p}_y$ orbital of O. In a closed-shell configuration every orbital is doubly occupied, and the overall symmetry is the product of the direct products of each occupied orbital's irreducible representation with itself, namely $A_1$, so the ground term is $\tilde{X}\,^1A_1$.

:::

![Valence molecular orbital energy-level diagrams of $\ce{H2O}$ (left, $C_{2\mathrm{v}}$, molecule in the $xz$ plane) and $\ce{CH4}$ (right, $T_{\mathrm{d}}$), schematic and not to scale. Dashed lines connect atomic and molecular orbitals of the same symmetry that interact; the $1b_2$ orbital of $\ce{H2O}$ is the nonbonding $2\mathrm{p}_y$ orbital of O, and the 4 bonding electron pairs of $\ce{CH4}$ are distributed over $a_1$ and the triply degenerate $t_2$ levels of different energy](./plots/mo-diagrams.py)

The molecular orbital picture differs greatly from that of valence bond theory. According to **valence bond theory** and **hybrid orbitals**, $\ce{H2O}$ has two equivalent O–H bonding electron pairs and two equivalent lone pairs, that is, two sets of doubly "degenerate" electron pairs; molecular orbital theory instead gives four occupied orbitals with four different energies, $2a_1 < 1b_1 < 3a_1 < 1b_2$. The two make very different predictions for the photoelectron spectrum: by Koopmans' theorem (Theorem 5.6.1 of [6.2.5](/6.2.5)), each occupied orbital corresponds to one ionization peak, and the **ionization energy** is approximately the negative of the orbital energy. The photoelectron spectrum of $\ce{H2O}$ has four valence peaks, at about $12.6$, $14.7$, $18.5$, and $32.2\,\mathrm{eV}$, assigned in turn to $1b_2$, $3a_1$, $1b_1$, and $2a_1$, supporting the molecular orbital picture.

This does not mean that the valence bond picture is wrong. Section 12.2 shows that a unitary transformation among the occupied orbitals leaves the many-electron wavefunction unchanged, so equivalent "bonds" and "lone pairs" can be obtained by transforming the canonical orbitals. Ionization, however, removes an electron from an energy eigenstate of definite symmetry, so what the photoelectron spectrum sees are the canonical molecular orbitals.

### 12.1.4. Ammonia and Methane

**Example 12.1.2** $\ce{NH3}$ ($C_{3\mathrm{v}}$). From Example 11.3.2 of [6.2.11](/6.2.11), the N $2\mathrm{s}$ and $2\mathrm{p}_z$ orbitals and the $a_1$ combination of H orbitals, $s_1 = \frac{1}{\sqrt3}(s_{\mathrm{A}} + s_{\mathrm{B}} + s_{\mathrm{C}})$, belong to $A_1$; the N $(2\mathrm{p}_x, 2\mathrm{p}_y)$ orbitals and the $e$ combinations of H orbitals $(s_2, s_3)$ belong to $E$. The secular determinant reduces to one $3 \times 3$ block ($a_1$) and two identical $2 \times 2$ blocks (the two components of $e$). Of the 7 orbitals, 4 are occupied: besides $1a_1$ (N $1\mathrm{s}$), the occupied valence orbitals are $2a_1$, the doubly degenerate $1e$, and $3a_1$. The $3a_1$ orbital is mainly the N $2\mathrm{p}_z$ orbital (with some $2\mathrm{s}$ mixed in), the orbital usually called the lone pair, and it is the HOMO. The ground state is $^1A_1$. The photoelectron spectrum has two valence peaks, at about $11\,\mathrm{eV}$ ($3a_1$) and about $16\,\mathrm{eV}$ ($1e$), the latter corresponding to the doubly degenerate orbitals; again there are not three equivalent N–H bonds.

:::

**Example 12.1.3** $\ce{CH4}$ ($T_{\mathrm{d}}$, $h = 24$). The basis consists of the C $2\mathrm{s}, 2\mathrm{p}_x, 2\mathrm{p}_y, 2\mathrm{p}_z$ orbitals and the $1\mathrm{s}$ orbitals of the four H atoms. Put C at the center of a cube and the H atoms at four mutually nonadjacent vertices $\mathrm{H}_1(1,1,1)$, $\mathrm{H}_2(-1,-1,1)$, $\mathrm{H}_3(1,-1,-1)$, $\mathrm{H}_4(-1,1,-1)$.

Steps 1–3: from the character table of $T_{\mathrm{d}}$, $\phi_{2\mathrm{s}}$ belongs to $A_1$ and $(\phi_{2\mathrm{p}_x}, \phi_{2\mathrm{p}_y}, \phi_{2\mathrm{p}_z})$ to $T_2$. The characters of the four H $1\mathrm{s}$ orbitals follow from the simple rule:

| $T_{\mathrm{d}}$ | $E$ | $8C_3$ | $3C_2$ | $6S_4$ | $6\sigma_{\mathrm{d}}$ |
|---|---|---|---|---|---|
| $\Gamma_{\mathrm{H}}$ | $4$ | $1$ | $0$ | $0$ | $2$ |

$$
\begin{aligned}
a_{A_1} &= \tfrac{1}{24}(4 + 8 + 12) = 1, & a_{A_2} &= \tfrac{1}{24}(4 + 8 - 12) = 0, & a_E &= \tfrac{1}{24}(8 - 8 + 0) = 0,\\
a_{T_1} &= \tfrac{1}{24}(12 + 0 - 12) = 0, & a_{T_2} &= \tfrac{1}{24}(12 + 0 + 12) = 1,
\end{aligned}
$$
so $\Gamma_{\mathrm{H}} = A_1 + T_2$.

Step 4: construct the SALCs in the pure rotational subgroup $T = \{E, 4C_3, 4C_3^2, 3C_2\}$ ($h = 12$); $A_1$ and $T_2$ of $T_{\mathrm{d}}$ correspond to $A$ and $T$ of $T$. Projection onto $A$: the 12 operations carry $\phi_1$ to each of the four H atoms three times,

$$
\hat{p}^{A}\phi_1 = \tfrac{1}{12}\sum_R \hat{R}\phi_1 = \tfrac14(\phi_1 + \phi_2 + \phi_3 + \phi_4).
$$
The characters of $T$ are $\chi(E) = 3$, $\chi(C_3) = 0$, and $\chi(C_2) = -1$, and the three $C_2$ operations carry $\phi_1$ into $\phi_2$ ($C_2^z$), $\phi_3$ ($C_2^x$), and $\phi_4$ ($C_2^y$):

$$
\hat{p}^{\mathsf T}\phi_1 = \tfrac{3}{12}\big(3\phi_1 - \phi_2 - \phi_3 - \phi_4\big) = \tfrac14(3\phi_1 - \phi_2 - \phi_3 - \phi_4).
$$
Acting on $\phi_2$ and $\phi_3$ gives the other two; the three are linearly independent but not orthogonal. There is no need for Gram–Schmidt orthogonalization: adding them in pairs gives

$$
\phi_1 + \phi_2 - \phi_3 - \phi_4, \qquad \phi_1 - \phi_2 + \phi_3 - \phi_4, \qquad \phi_1 - \phi_2 - \phi_3 + \phi_4 ,
$$
which are mutually orthogonal, with coefficient signs matching the $z$, $x$, and $y$ coordinates of the four H atoms, so they pair one-to-one with the C $2\mathrm{p}_z$, $2\mathrm{p}_x$, and $2\mathrm{p}_y$ orbitals.

Step 5: $a_1$ gives a $2 \times 2$ determinant ($\phi_{2\mathrm{s}}$ with $\frac12\sum\phi_k$) and $t_2$ gives three identical $2 \times 2$ determinants; the bonding combinations are $2a_1$ and the triply degenerate $1t_2$. The 8 valence electrons give the configuration $(2a_1)^2(1t_2)^6$ and a $^1A_1$ ground state. The photoelectron spectrum has one valence ionization band at about $23\,\mathrm{eV}$ ($2a_1$) and one at about $14\,\mathrm{eV}$ (the triply degenerate $1t_2$), in agreement with the molecular orbital picture and contrary to the single ionization energy suggested by the localized picture of "four equivalent C–H bonds."

:::

## 12.2. Localized Molecular Orbitals and Localization Analysis

### 12.2.1. Canonical and Localized Orbitals

**Definition 12.2.1** The eigenfunctions of a one-electron effective Hamiltonian (such as the Fock operator) are called **canonical molecular orbitals** (also delocalized molecular orbitals): they have definite orbital energies, are mutually orthogonal, belong to irreducible representations of the molecular point group, and generally extend over the whole molecule. Orbitals concentrated mainly near one or two atoms and corresponding to chemical bonds, lone pairs, or inner-shell electrons are called **localized molecular orbitals** (LMOs).

Canonical orbitals are energy eigenstates with a clear physical meaning (ionization energies, spectra). Localized orbitals have no definite energy and do not display the overall symmetry of the molecule, but they match the chemist's language of "bonds" and "lone pairs." Both describe the same many-electron state: let $\psi_1, \dots, \psi_N$ be the occupied canonical spin orbitals, $U$ any $N \times N$ unitary matrix, and $\psi'_i = \sum_j U_{ji}\psi_j$. Then by the multiplication of determinants

$$
\det\lvert \psi'_1 \cdots \psi'_N \rvert = \det U \cdot \det\lvert \psi_1 \cdots \psi_N \rvert ,
$$
with $\lvert\det U\rvert = 1$, so the Slater determinants differ only by a phase factor and the total energy and electron density are unchanged. We can therefore choose $U$ by some criterion so as to make the occupied orbitals as localized as possible: for example, by minimizing the sum of the spatial extents $\langle r^2\rangle - \langle\boldsymbol{r}\rangle^2$ of the orbitals (the Boys method), or by concentrating the charge of each orbital on as few atoms as possible (the Pipek–Mezey method). Doing this for $\ce{H2O}$ gives two equivalent O–H bond orbitals and two lone-pair orbitals. Localization can only be carried out among the occupied orbitals; mixing in virtual orbitals changes the wavefunction.

Methods for extracting localized information such as atomic charges, bond orders, and chemical bonds from molecular orbitals or the electron density are known collectively as localization analyses. Three common ones follow.

### 12.2.2. Mulliken Population Analysis

Suppose a normalized molecular orbital $\psi = \sum_i c_i\phi_i$ (with $\phi_i$ normalized and real) holds $N$ electrons. Then

$$
N = N\int\psi^2\,\mathrm{d}\tau = N\sum_i c_i^2 + 2N\sum_{i<j}c_ic_jS_{ij} .
$$
We may interpret this as: $Nc_i^2$ electrons belong to $\phi_i$, and $2Nc_ic_jS_{ij}$ electrons are shared by $\phi_i$ and $\phi_j$.

**Definition 12.2.2 (Mulliken Population Analysis)** Let molecular orbital $\psi_k = \sum_i c_{ki}\phi_i$ have occupation number $N_k$. The quantities

$$
P_{ij} = 2\sum_k N_kc_{ki}c_{kj}S_{ij} \quad (i \ne j), \qquad P_i = \sum_k N_k\Big(c_{ki}^2 + \sum_{j \ne i}c_{ki}c_{kj}S_{ij}\Big)
$$
are called the overlap population between the atomic orbitals $\phi_i$ and $\phi_j$ and the orbital population of $\phi_i$ (the overlap population is split equally between the two orbitals). The population of atom $n$ is $P_n = \sum_{i \in n}P_i$, and its **Mulliken charge** is

$$
Q_n = Z_n - P_n ,
$$
where $Z_n$ is the nuclear charge number (the number of valence electrons if only valence electrons are counted); the bond overlap population between atoms $m$ and $n$ is $P_{mn} = \sum_{i \in m,\, j \in n}P_{ij}$. This scheme is called **Mulliken population analysis**.

The sum of all orbital populations equals the total number of electrons. A positive bond overlap population indicates bonding and a negative one antibonding, so it can be used to compare bond strengths.

**Example 12.2.1** $\ce{H2}$, with the $1\mathrm{s}$ orbitals of the two H atoms as basis, $\psi_\pm = (\phi_1 \pm \phi_2)/\sqrt{2 \pm 2S}$. When both electrons are in $\psi_+$,

$$
P_{12,+} = 2 \times 2 \times \frac{1}{2 + 2S}\,S = \frac{2S}{1 + S} > 0, \qquad P_{1,+} = \frac{2}{2 + 2S}(1 + S) = 1 ;
$$
when both are in $\psi_-$,

$$
P_{12,-} = -\frac{2S}{1 - S} < 0, \qquad P_{1,-} = \frac{2}{2 - 2S}(1 - S) = 1 .
$$
$\psi_+$ is bonding and $\psi_-$ antibonding, and $\lvert P_{12,-}\rvert > P_{12,+}$: the antibonding orbital destabilizes more than the bonding orbital stabilizes, in agreement with the conclusion of [6.2.8](/6.2.8). In both cases the charge on each H atom is zero, as symmetry requires.

:::

Mulliken analysis is simple and serves for preliminary qualitative discussion, but it has serious flaws: splitting the overlap population equally between two atoms is arbitrary, and the results depend strongly on the basis set. For example, the Mulliken charge on O in $\ce{H2O}$ computed with different basis sets ranges from about $-0.3$ to about $-0.7$ and does not converge as the basis grows; large basis sets containing diffuse functions can even give results that violate chemical common sense (such as negative orbital populations).

### 12.2.3. Natural Bond Orbital Analysis

**Definition 12.2.3 (Natural Orbital)** The first-order reduced density matrix of an $N$-electron wavefunction $\Psi$ is

$$
\gamma(\boldsymbol{r}_1; \boldsymbol{r}_1') = N\int\Psi(\boldsymbol{r}_1, \boldsymbol{r}_2, \dots, \boldsymbol{r}_N)\,\Psi^*(\boldsymbol{r}_1', \boldsymbol{r}_2, \dots, \boldsymbol{r}_N)\,\mathrm{d}\boldsymbol{r}_2\cdots\mathrm{d}\boldsymbol{r}_N .
$$
(We integrate over all coordinates except those of electron 1 and sum over the spin of electron 1.) The eigenfunctions $\theta_i$ of the operator $\hat\gamma$ with this integral kernel are called **natural orbitals** (Löwdin, 1955), and the eigenvalues $n_i$ ($\hat\gamma\theta_i = n_i\theta_i$) are called the occupation numbers of the natural orbitals, $0 \le n_i \le 2$.

$\gamma(\boldsymbol{r}_1; \boldsymbol{r}_1)$ is just the electron density $\rho(\boldsymbol{r}_1)$. For a single Slater determinant, $\gamma = \sum_i^{\text{occ}}N_i\,\psi_i(\boldsymbol{r}_1)\psi_i^*(\boldsymbol{r}_1')$, written in **Dirac notation** as $\hat\gamma = \sum_i^{\text{occ}}N_i\lvert\psi_i\rangle\langle\psi_i\rvert$; in an atomic orbital basis its matrix elements are $\gamma_{jk} = \sum_i^{\text{occ}}N_ic_{ij}c_{ik}^*$. For a closed-shell single Slater determinant the natural orbitals are the occupied molecular orbitals, with occupation numbers 2 or 0; for wavefunctions that include **electron correlation** ([6.2.14](/6.2.14)) the occupation numbers lie between 0 and 2 and measure quantitatively the departure from the single-determinant picture. Natural orbitals are well defined but still delocalized.

**Definition 12.2.4 (Natural Bond Orbital)** Partitioning the first-order reduced density matrix in the atomic orbital basis into blocks by atoms and atom pairs and diagonalizing each gives in turn the natural atomic orbitals (NAOs), natural hybrid orbitals (NHOs), and **natural bond orbitals** (NBOs). NBOs are one-center (lone pair, core) and two-center (bond) localized orbitals with occupation numbers as close to 2 as possible, and together they make up the "natural Lewis structure" of the molecule.

Atomic charges from NAOs (natural population analysis) are far less sensitive to the basis set than Mulliken charges. For $\ce{H2O}$, NBO analysis gives two O–H bond orbitals (BD), two lone-pair orbitals (LP), and one core orbital on O (CR), with occupation numbers all close to 2 (about $1.9996$): two single bonds and two lone pairs, in agreement with the Lewis structure. Notably, the two lone pairs are not equivalent: one is a pure $2\mathrm{p}$ orbital (perpendicular to the molecular plane), while the other has considerable $2\mathrm{s}$ character and much lower energy, echoing the distinction between $1b_2$ and $3a_1$ in Section 12.1.3. The departure of NBO occupation numbers from 2 (such as delocalization of bonding orbitals into antibonding orbitals) also provides a quantitative description of effects like hyperconjugation.

### 12.2.4. Atoms in Molecules

**Definition 12.2.5 (Quantum Theory of Atoms in Molecules)** Bader's **quantum theory of atoms in molecules** (QTAIM, also called AIM analysis or Bader analysis) partitions a molecule using only the electron density $\rho(\boldsymbol{r})$: the nuclei lie at maxima of $\rho$, and the region of each atom (its atomic basin) is bounded by zero-flux surfaces, on which everywhere

$$
\nabla\rho(\boldsymbol{r}) \cdot \boldsymbol{n}(\boldsymbol{r}) = 0
$$
($\boldsymbol{n}$ is the normal vector of the surface). The critical points where $\nabla\rho = \boldsymbol{0}$ are classified by the signs of the eigenvalues of the Hessian matrix; the line joining two atoms along a "ridge" of $\rho$ is called a bond path, and the saddle point of $\rho$ on the bond path is called the bond critical point.

In ethylene, for example, $\rho$ has maxima at the C and H nuclei. Following the gradient lines of $\nabla\rho$ outward from the nuclei, the gradient lines of neighboring nuclei are separated at zero-flux surfaces, which divide space into atomic basins; there is one bond path each between the C atoms and between each C and H, corresponding exactly to the bonds of the structural formula. Integrating the electron density over an atomic basin gives the atomic charge (Bader charge), and the values of $\rho$ and $\nabla^2\rho$ at a bond critical point distinguish covalent bonds (large $\rho$, $\nabla^2\rho < 0$) from closed-shell interactions such as ionic and hydrogen bonds (small $\rho$, $\nabla^2\rho > 0$). QTAIM is mathematically well defined and depends only on the electron density, not on the basis set, so it is especially widely used in calculations on periodic systems (where delocalized plane-wave basis sets are common and electrons cannot be partitioned by atomic orbitals).

## 12.3. Hybrid Orbital Theory

### 12.3.1. Hybridization and Bonding Power

Valence bond theory emphasizes electron pairing, but atomic orbitals alone cannot explain the bond angles of $\ce{CH4}$ and $\ce{H2O}$. In 1931 Pauling proposed **hybrid orbitals** ([6.1.3](/6.1.3#sec-3.4)): atomic orbitals of similar energy on the same atom are linearly recombined,

$$
\phi'_j = \sum_i c_{ij}\phi_i ,
$$
and a hybrid orbital is still an orbital of that atom. Hybridization should make the resulting bonds stronger, so a hybrid orbital should have greater bonding power than the original orbitals. Within one shell the radial parts are similar, and Pauling expressed bonding power by the maximum of the angular part: the maximum of a real spherical harmonic ([6.2.4](/6.2.4)) is proportional to $\sqrt{2l + 1}$, and he defined the bonding power $f = \sqrt{2l + 1}$, so that $f_{\mathrm{s}} = 1$ and $f_{\mathrm{p}} = \sqrt3 \approx 1.73$. For an $\mathrm{sp}^n$ hybrid orbital

$$
\phi_{\mathrm{sp}^n} = \frac{1}{\sqrt{n + 1}}\big(\phi_{\mathrm{s}} + \sqrt{n}\,\phi_{\mathrm{p}}\big), \qquad f_{\mathrm{sp}^n} = \frac{1 + \sqrt{3n}}{\sqrt{n + 1}} ,
$$
which gives $f = 1.93, 1.99, 2.00$ for $n = 1, 2, 3$, all greater than $f_{\mathrm{s}}$ and $f_{\mathrm{p}}$. More generally, let $a$ be the s character of the hybrid orbital, $\phi = \sqrt{a}\,\phi_{\mathrm{s}} + \sqrt{1 - a}\,\phi_{\mathrm{p}}$, with $f = \sqrt{a} + \sqrt{3(1 - a)}$. When all hybrid orbitals have the same composition we speak of **equivalent hybridization**, otherwise of **nonequivalent hybridization**.

| Hybridization | s, p, d character | Bonding power | Geometry |
|---|---|---|---|
| sp | $\frac12, \frac12, 0$ | $1.93$ | linear |
| $\mathrm{sp}^2$ | $\frac13, \frac23, 0$ | $1.99$ | trigonal planar |
| $\mathrm{sp}^3$ | $\frac14, \frac34, 0$ | $2.00$ | tetrahedral |
| $\mathrm{dsp}^2$ | $\frac14, \frac12, \frac14$ | $2.69$ | square planar |
| $\mathrm{d}^2\mathrm{sp}^3$ | $\frac16, \frac12, \frac13$ | $2.92$ | octahedral |

When d orbitals are involved, $f = \sqrt{a_{\mathrm{s}}}\,f_{\mathrm{s}} + \sqrt{a_{\mathrm{p}}}\,f_{\mathrm{p}} + \sqrt{a_{\mathrm{d}}}\,f_{\mathrm{d}}$, where $f_{\mathrm{d}}$ is the angular value of the d combination used, taken along the direction of hybridization ($\sqrt5$ for $\mathrm{d}_{z^2}$ along $z$, $\sqrt{15}/2$ for $\mathrm{d}_{x^2-y^2}$ along $x$). In the trigonal bipyramidal $\mathrm{dsp}^3$ hybridization the orbital compositions of the axial and equatorial directions differ, so it is a case of nonequivalent hybridization.

### 12.3.2. Orthogonality and Bond Angles

Hybrid orbitals are a set of orthonormal functions on one atom: $\int\phi'_k\phi'_l\,\mathrm{d}\tau = \delta_{kl}$. Consequently the number of orbitals is conserved on hybridization, and the angle between hybrid orbitals is fixed by their composition.

**Theorem 12.3.1** Let $\phi_k = \sqrt{a_k}\,\phi_{\mathrm{s}} + \sqrt{1 - a_k}\,\phi_{\mathrm{p}}^{(k)}$ and $\phi_l = \sqrt{a_l}\,\phi_{\mathrm{s}} + \sqrt{1 - a_l}\,\phi_{\mathrm{p}}^{(l)}$ be two orthogonal s–p hybrid orbitals on the same atom, where $\phi_{\mathrm{p}}^{(k)}$ and $\phi_{\mathrm{p}}^{(l)}$ are p orbitals pointing along the unit vectors $\boldsymbol{n}_k$ and $\boldsymbol{n}_l$ with angle $\theta$ between them. Then

$$
\cos\theta = -\sqrt{\frac{a_ka_l}{(1 - a_k)(1 - a_l)}} ; \tag{12.2}
$$
for equivalent hybridization ($a_k = a_l = a$), $\cos\theta = -\dfrac{a}{1 - a}$.

**Proof** The p orbital pointing along $\boldsymbol{n}$ is $\phi_{\mathrm{p}}^{(\boldsymbol{n})} = n_x\phi_{\mathrm{p}_x} + n_y\phi_{\mathrm{p}_y} + n_z\phi_{\mathrm{p}_z}$, so $\int\phi_{\mathrm{p}}^{(k)}\phi_{\mathrm{p}}^{(l)}\,\mathrm{d}\tau = \boldsymbol{n}_k \cdot \boldsymbol{n}_l = \cos\theta$, while s is orthogonal to p. Hence

$$
0 = \int\phi_k\phi_l\,\mathrm{d}\tau = \sqrt{a_ka_l} + \sqrt{(1 - a_k)(1 - a_l)}\,\cos\theta ,
$$
which is Eq. (12.2). $\square$

For sp, $\mathrm{sp}^2$, and $\mathrm{sp}^3$, $a = \frac12, \frac13, \frac14$, giving $\theta = 180^\circ, 120^\circ, 109.47^\circ$. Tang Au-chin generalized this result to hybridization involving d and f orbitals: if the s, p, d, and f characters of two hybrid orbitals are $\alpha_i, \beta_i, \gamma_i, \delta_i$ ($i = k, l$, with each $l$ component pointing along the orbital's own direction), then

$$
\sqrt{\alpha_k\alpha_l} + \sqrt{\beta_k\beta_l}\,P_1(\cos\theta) + \sqrt{\gamma_k\gamma_l}\,P_2(\cos\theta) + \sqrt{\delta_k\delta_l}\,P_3(\cos\theta) = 0 ,
$$
where $P_1(x) = x$, $P_2(x) = \frac12(3x^2 - 1)$, and $P_3(x) = \frac12(5x^3 - 3x)$ are **Legendre polynomials**. The reason is that, by the addition theorem for spherical harmonics, the overlap integral of two normalized orbitals of angular momentum $l$ pointing along $\boldsymbol{n}_k$ and $\boldsymbol{n}_l$ equals $P_l(\cos\theta)$; for $l = 1$ this is the $\cos\theta$ above.

### 12.3.3. Examples

**Example 12.3.1** Equivalent $\mathrm{sp}^3$ hybridization in $\ce{CH4}$. $\phi_k = \frac12(\phi_{\mathrm{s}} + \sqrt3\,\phi_{\mathrm{p}}^{(k)})$, with the four p directions pointing to the four vertices of the cube in Example 12.1.3:

$$
\begin{aligned}
\phi_1 &= \tfrac12(\mathrm{s} + \mathrm{p}_x + \mathrm{p}_y + \mathrm{p}_z), & \phi_2 &= \tfrac12(\mathrm{s} - \mathrm{p}_x - \mathrm{p}_y + \mathrm{p}_z),\\
\phi_3 &= \tfrac12(\mathrm{s} + \mathrm{p}_x - \mathrm{p}_y - \mathrm{p}_z), & \phi_4 &= \tfrac12(\mathrm{s} - \mathrm{p}_x + \mathrm{p}_y - \mathrm{p}_z),
\end{aligned}
$$
which are easily verified to be orthonormal. Each $\phi_k$ combines with the corresponding H $1\mathrm{s}$ orbital into a valence bond wavefunction $\psi_k = c_1\phi_k(1)\phi_{\mathrm{H}_k}(2) + c_2\phi_{\mathrm{H}_k}(1)\phi_k(2)$, with coefficients determined by the variation method.

:::

**Example 12.3.2** Nonequivalent hybridization in $\ce{NH3}$. The experimental bond angle is $\angle\mathrm{HNH} = 107.3^\circ$ and the three bonding hybrid orbitals are equivalent; from $\cos 107.3^\circ = -\frac{a}{1 - a}$ we get $a = 0.23$, that is, $\phi_i = \sqrt{0.23}\,\phi_{\mathrm{s}} + \sqrt{0.77}\,\phi_{\mathrm{p}}^{(i)}$ ($i = 1, 2, 3$). The total s character is 1, so the s character of the lone-pair orbital is $a' = 1 - 3a = 0.31$ and $\phi_4 = \sqrt{0.31}\,\phi_{\mathrm{s}} + \sqrt{0.69}\,\phi_{\mathrm{p}_z}$. The lone-pair orbital has considerably more s character, consistent with the qualitative conclusion of [6.1.3](/6.1.3#sec-3.4.3).

:::

From the standpoint of Section 12.2, a hybrid orbital is essentially a localized orbital: it is not an energy eigenstate, has no orbital energy, and does not belong to an irreducible representation of the molecular point group (although hybrid orbitals can be used as basis functions to construct SALCs). Hybrid orbital theory explains molecular geometry concisely. Hybrid orbitals generally form **σ bonds** or hold lone pairs, while p orbitals not involved in hybridization form **π bonds**, which are treated by the Hückel method below.

## 12.4. The Hückel Molecular Orbital Method

### 12.4.1. σ–π Separation

In the 1930s Hückel proposed an approximate method for calculating the π systems of conjugated polyenes and aromatic compounds, which laid the theoretical foundation of **Hückel's rule**. In a planar conjugated molecule the σ and π systems can be treated separately:

- energetically, π bonds are weaker than σ bonds, π orbital energies lie in the middle (the HOMO and LUMO are both π orbitals), and the interaction between the two kinds of orbitals is weak;
- in terms of symmetry, the molecular plane is a mirror plane. Atomic orbitals in the plane ($\mathrm{s}$ and the in-plane $\mathrm{p}$) are symmetric with respect to it and form the σ system, while the $\mathrm{p}$ orbitals perpendicular to the plane are antisymmetric and form the π system. The two belong to different irreducible representations of the point group, so $H_{ij} = S_{ij} = 0$ between them.

The secular determinant therefore blocks as

$$
\det(H - ES) = \begin{vmatrix} (H - ES)_\sigma & 0 \\ 0 & (H - ES)_\pi \end{vmatrix} = \det(H - ES)_\sigma \cdot \det(H - ES)_\pi = 0 .
$$
This treatment is called *σ–π separation*. In linear molecules such as acetylene, σ and π belong to different irreducible representations of $D_{\infty\mathrm{h}}$, and the names "σ" and "π" come from the symbols of these representations in the first place. Hückel assumed that the σ framework of the molecule is fixed and that the π electrons move on it, and that many chemical properties of the molecule are determined mainly by the π electrons, so only the π system needs to be solved.

### 12.4.2. The Three Approximations

**Definition 12.4.1 (Hückel Molecular Orbital Method)** The method that takes as basis one p orbital $\phi_i$, perpendicular to the molecular plane, on each atom of the conjugated system and makes the following approximations in the secular equations (12.1) is called the **Hückel molecular orbital method** (HMO):

1. the orbital matrix elements (Coulomb integrals) of all carbon atoms are the same: $H_{ii} = \alpha < 0$;
2. the resonance integrals between neighboring atoms are the same and those between non-neighbors vanish: $H_{ij} = \beta < 0$ ($i$, $j$ adjacent), $H_{ij} = 0$ (otherwise);
3. overlap integrals are neglected: $S_{ij} = \delta_{ij}$.

The first approximation is reasonable because every $\phi_i$ is a C $2\mathrm{p}$ orbital in a similar environment. $\beta$ is the most important parameter in HMO theory, since it determines the splitting of the levels. The third approximation is in fact rather crude ($S \approx 0.25$ for neighboring C $2\mathrm{p}_\pi$ orbitals in benzene), but removing it does not change the relative order of the levels; it only raises the antibonding orbitals more than it lowers the bonding ones ([6.2.8](/6.2.8)). With the three approximations the secular equations become an ordinary eigenvalue problem $H\boldsymbol{c} = E\boldsymbol{c}$ with $H = \alpha I + \beta A$, where $A$ is the adjacency matrix of the molecular σ framework.

### 12.4.3. Ethylene

**Example 12.4.1** The secular determinant of ethylene is

$$
\begin{vmatrix} \alpha - E & \beta \\ \beta & \alpha - E \end{vmatrix} = 0 .
$$
With $x = (\alpha - E)/\beta$ it becomes $\begin{vmatrix} x & 1 \\ 1 & x \end{vmatrix} = x^2 - 1 = 0$, so $x = \pm1$, that is, $E = \alpha \mp \beta$. Substituting back into the secular equation $xc_1 + c_2 = 0$ gives $c_2 = \mp c_1$:

$$
E_+ = \alpha + \beta, \quad \psi_+ = \tfrac{1}{\sqrt2}(\phi_1 + \phi_2); \qquad E_- = \alpha - \beta, \quad \psi_- = \tfrac{1}{\sqrt2}(\phi_1 - \phi_2).
$$
The two π electrons occupy $\psi_+$, and the energy of the π system is $E_\pi = 2\alpha + 2\beta$.

:::

Some remarks on this result:

- HMO theory neglects electron–electron repulsion, so the total energy of the π system is the sum of the occupied orbital energies.
- Relative to two isolated p electrons ($2\alpha$), one π bond brings a stabilization of $2\beta$, which serves as the reference for the discussion of conjugation and aromaticity below.
- Ethylene belongs to $D_{2\mathrm{h}}$, which has no two-dimensional irreducible representation, so strictly speaking its orbitals should be labeled $b_{3\mathrm{u}}$ and $b_{2\mathrm{g}}$ (depending on the choice of axes); "π" is a name borrowed from diatomic molecules.
- The **tight-binding model** of solid state physics is essentially the same as HMO theory and is used to compute the energy bands of periodic systems ([6.2.19](/6.2.19)). Hoffmann extended HMO theory to all valence electrons, including the σ system, developing the extended Hückel method (EHMO), and used it to provide a computational basis for the **Woodward–Hoffmann rules**.

## 12.5. The π System of Butadiene and Conjugation

### 12.5.1. Solution by Symmetry Blocking

**Example 12.5.1** cis-Butadiene (the s-cis conformer) belongs to $C_{2\mathrm{v}}$. Take the molecular plane as the $xz$ plane with the $z$ axis as the $C_2$ axis, and number the carbon atoms $1, 2, 3, 4$. The four $\mathrm{p}_y$ orbitals are exchanged in pairs by $C_2$, all reverse sign in place under $\sigma_{\mathrm{v}}(xz)$ (the molecular plane), and are exchanged in pairs under $\sigma_{\mathrm{v}}'(yz)$:

| $C_{2\mathrm{v}}$ | $E$ | $C_2$ | $\sigma_{\mathrm{v}}(xz)$ | $\sigma_{\mathrm{v}}'(yz)$ |
|---|---|---|---|---|
| $\Gamma_\pi$ | $4$ | $0$ | $-4$ | $0$ |

$$
a_{A_1} = \tfrac14(4 - 4) = 0, \quad a_{A_2} = \tfrac14(4 + 4) = 2, \quad a_{B_1} = \tfrac14(4 - 4) = 0, \quad a_{B_2} = \tfrac14(4 + 4) = 2 ,
$$
so $\Gamma_\pi = 2A_2 + 2B_2$. Applying the projection operators to $\phi_1$ and $\phi_2$ ($C_2\phi_1 = -\phi_4$, $\sigma_{\mathrm{v}}\phi_1 = -\phi_1$, $\sigma_{\mathrm{v}}'\phi_1 = \phi_4$):

$$
\hat{p}^{A_2}\phi_1 = \tfrac14\big(\phi_1 - \phi_4 + \phi_1 - \phi_4\big) = \tfrac12(\phi_1 - \phi_4), \qquad \hat{p}^{B_2}\phi_1 = \tfrac12(\phi_1 + \phi_4),
$$
and likewise $\hat{p}^{A_2}\phi_2 = \frac12(\phi_2 - \phi_3)$ and $\hat{p}^{B_2}\phi_2 = \frac12(\phi_2 + \phi_3)$. The normalized SALCs are

$$
A_2:\ \phi'_1 = \tfrac{1}{\sqrt2}(\phi_1 - \phi_4),\ \phi'_2 = \tfrac{1}{\sqrt2}(\phi_2 - \phi_3); \qquad B_2:\ \phi''_1 = \tfrac{1}{\sqrt2}(\phi_1 + \phi_4),\ \phi''_2 = \tfrac{1}{\sqrt2}(\phi_2 + \phi_3).
$$

$A_2$ block: $H_{11} = \frac12(\alpha + \alpha) = \alpha$, $H_{22} = \frac12(\alpha - 2\beta + \alpha) = \alpha - \beta$ ($\phi_2$ and $\phi_3$ are adjacent), $H_{12} = \frac12(\beta + \beta) = \beta$. The secular determinant is

$$
\begin{vmatrix} x & 1 \\ 1 & x - 1 \end{vmatrix} = x^2 - x - 1 = 0, \qquad x = \frac{1 \pm \sqrt5}{2} = 1.618,\ -0.618 .
$$
$B_2$ block: $H_{22} = \alpha + \beta$ and the secular determinant is $x^2 + x - 1 = 0$, $x = \frac{-1 \pm \sqrt5}{2} = 0.618,\ -1.618$. Solving $xc_1 + c_2 = 0$ for the coefficients and normalizing, the four molecular orbitals in order of increasing energy are

| Orbital | Symmetry | Energy | Coefficients $(c_1, c_2, c_3, c_4)$ | Number of nodes |
|---|---|---|---|---|
| $\psi_1$ | $b_2$ | $\alpha + 1.618\beta$ | $(0.372, 0.602, 0.602, 0.372)$ | 0 |
| $\psi_2$ | $a_2$ | $\alpha + 0.618\beta$ | $(0.602, 0.372, -0.372, -0.602)$ | 1 |
| $\psi_3$ | $b_2$ | $\alpha - 0.618\beta$ | $(0.602, -0.372, -0.372, 0.602)$ | 2 |
| $\psi_4$ | $a_2$ | $\alpha - 1.618\beta$ | $(0.372, -0.602, 0.602, -0.372)$ | 3 |

(The nodes counted here are the sign changes of the π orbital along the carbon chain, not including the molecular plane itself.)

:::

These results agree with the general formula for linear polyenes, $x_k = 2\cos\frac{k\pi}{n + 1}$, of [6.5.2](/6.5.2#sec-2.2.3). Group theory turns the $4 \times 4$ problem into two $2 \times 2$ problems and guarantees from the outset that every orbital is symmetric or antisymmetric under $C_2$.

![Hückel π molecular orbitals of butadiene (left; the HMO result does not depend on conformation, and a zigzag is drawn) and benzene (right). The vertical axis is $(E - \alpha)/\lvert\beta\rvert$ ($\beta < 0$), with bonding orbitals at the bottom; each orbital is drawn on the molecular framework, with circle areas proportional to the squared coefficients and colors indicating sign. The higher the energy, the more sign changes between neighboring atoms (node theorem); the $e_{1\mathrm{g}}$ and $e_{2\mathrm{u}}$ levels of benzene are each doubly degenerate](./plots/huckel-mos.py)

### 12.5.2. Nodes and the Conjugation Effect

The molecular orbital energies of butadiene increase with the number of nodes, just as for the wavefunctions of the particle in a one-dimensional box ([6.2.2](/6.2.2)). This is the node theorem: within a given system, the more nodes a wavefunction has, the higher its energy.

The 4 π electrons fill $\psi_1$ and $\psi_2$:

$$
E_\pi = 2(\alpha + 1.618\beta) + 2(\alpha + 0.618\beta) = 4\alpha + 4.472\beta .
$$
Regarded as two isolated π bonds, the energy would be $4\alpha + 2 \times 2\beta = 4\alpha + 4\beta$. The extra stabilization of butadiene, $\Delta E = 0.472\beta$, is its **delocalization energy** (conjugation energy), a quantitative expression of the **conjugation effect**: forming a **delocalized π bond** brings additional stabilization. Taking $\beta \approx -0.8\,\mathrm{eV}$ (fitted to ultraviolet spectra or thermochemical data; different properties give rather different values of $\beta$), $\Delta E \approx 0.4\,\mathrm{eV}$.

### 12.5.3. Example: A Heteronuclear Triatomic Cluster

The HMO approach is not limited to carbon π systems. Once a basis is chosen and the parameters are defined, other molecules can be discussed qualitatively in the same way.

**Example 12.5.2** Discuss the electronic structure of $\ce{AuAg2}$ by a Hückel-type method, with a basis consisting only of the Au $6\mathrm{s}$ orbital ($\phi_1$) and the $5\mathrm{s}$ orbitals of the two Ag atoms ($\phi_2$, $\phi_3$). The molecule is an isosceles triangle belonging to $C_{2\mathrm{v}}$, with Au on the $C_2$ axis and the molecule in the $xz$ plane. The characters of the three s orbitals are $\Gamma = (3, 1, 3, 1)$, which reduces to $\Gamma = 2A_1 + B_1$. The projection operators give the SALCs: $\phi_1$ and $\frac{1}{\sqrt2}(\phi_2 + \phi_3)$ for $A_1$, and $\frac{1}{\sqrt2}(\phi_2 - \phi_3)$ for $B_1$. Define the parameters

$$
\alpha_{\mathrm{Au}} = H_{11}, \quad \alpha_{\mathrm{Ag}} = H_{22} = H_{33}, \quad \beta_{\mathrm{AuAg}} = H_{12} = H_{13}, \quad \beta_{\mathrm{AgAg}} = H_{23} .
$$
The $B_1$ SALC is itself a molecular orbital, with energy $E(b_1) = \frac12(2\alpha_{\mathrm{Ag}} - 2\beta_{\mathrm{AgAg}}) = \alpha_{\mathrm{Ag}} - \beta_{\mathrm{AgAg}}$. The secular determinant of the $A_1$ block is

$$
\begin{vmatrix} \alpha_{\mathrm{Au}} - E & \sqrt2\,\beta_{\mathrm{AuAg}} \\ \sqrt2\,\beta_{\mathrm{AuAg}} & \alpha_{\mathrm{Ag}} + \beta_{\mathrm{AgAg}} - E \end{vmatrix} = 0 .
$$
First make the crude approximation $\alpha_{\mathrm{Au}} = \alpha_{\mathrm{Ag}} \equiv \alpha$ and $\beta_{\mathrm{AuAg}} = \beta_{\mathrm{AgAg}} \equiv \beta$: with $x = (\alpha - E)/\beta$ we get $x(x + 1) - 2 = 0$, $x = -2, 1$, that is, $E = \alpha + 2\beta$ and $\alpha - \beta$. The latter is degenerate with $E(b_1)$, because this approximation in effect turns the molecule into an equilateral triangle ($D_{3\mathrm{h}}$), in which $a_1$ and $b_1$ combine into the two-dimensional $e'$ of $D_{3\mathrm{h}}$.

In reality the two kinds of atoms differ, and in $C_{2\mathrm{v}}$ the $e'$ level splits into $2a_1$ and $1b_1$. First-order perturbation theory at the degenerate point (the coefficients of $2a_1$ give $c_1^2 = \frac23$ and $c_1c_2 = -\frac{\sqrt2}{3}$), with $\delta = \alpha_{\mathrm{Au}} - \alpha_{\mathrm{Ag}}$ and $\Delta = \beta_{\mathrm{AuAg}} - \beta_{\mathrm{AgAg}}$, gives

$$
E(2a_1) - E(1b_1) \approx \tfrac23\,\delta - \tfrac43\,\Delta .
$$
Their order depends on the parameters: if $2a_1$ lies higher, the ground configuration of the 3 valence electrons is $(1a_1)^2(1b_1)^1$ and the ground state is $^2B_1$; otherwise it is $^2A_1$. In either case, the cation $[\ce{AuAg2}]^+$ has only 2 valence electrons, which fill $1a_1$, so its ground state is $^1A_1$. Once numerical values of the parameters are given, the secular equations can be solved directly by numerical methods.

:::

## 12.6. The π System of Benzene and Aromaticity

### 12.6.1. Solution

**Example 12.6.1** Benzene belongs to $D_{6\mathrm{h}}$ ($h = 24$). The characters of the 6 $\mathrm{p}_z$ orbitals (with $z$ as the $C_6$ axis) are

| $D_{6\mathrm{h}}$ | $E$ | $2C_6$ | $2C_3$ | $C_2$ | $3C_2'$ | $3C_2''$ | $i$ | $2S_3$ | $2S_6$ | $\sigma_{\mathrm{h}}$ | $3\sigma_{\mathrm{d}}$ | $3\sigma_{\mathrm{v}}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\Gamma_\pi$ | $6$ | $0$ | $0$ | $0$ | $-2$ | $0$ | $0$ | $0$ | $0$ | $-6$ | $0$ | $2$ |

($C_2'$ and $\sigma_{\mathrm{v}}$ pass through two opposite carbon atoms.) Only the four columns $E$, $C_2'$, $\sigma_{\mathrm{h}}$, and $\sigma_{\mathrm{v}}$ are nonzero, so only these need to be considered in the reduction, for example

$$
a_{A_{2\mathrm{u}}} = \tfrac{1}{24}\big[6 + 3(-1)(-2) + (-1)(-6) + 3(1)(2)\big] = 1, \qquad a_{E_{1\mathrm{g}}} = \tfrac{1}{24}\big[12 + 0 + (-2)(-6) + 0\big] = 1 ,
$$
and finally $\Gamma_\pi = A_{2\mathrm{u}} + B_{2\mathrm{g}} + E_{1\mathrm{g}} + E_{2\mathrm{u}}$.

To construct the SALCs we switch to the pure rotational subgroup $C_6$, with $\hat{C}_6\phi_k = \phi_{k+1}$ (indices modulo 6). $A_{2\mathrm{u}}$ and $B_{2\mathrm{g}}$ correspond to $A$ and $B$ of $C_6$:

$$
\psi_1 = \tfrac{1}{\sqrt6}(\phi_1 + \phi_2 + \phi_3 + \phi_4 + \phi_5 + \phi_6), \qquad \psi_6 = \tfrac{1}{\sqrt6}(\phi_1 - \phi_2 + \phi_3 - \phi_4 + \phi_5 - \phi_6),
$$
with energies $E_1 = \langle\psi_1\vert\hat{H}\vert\psi_1\rangle = \alpha + 2\beta$ and $E_6 = \alpha - 2\beta$. The $E_1$ representation of $C_6$ consists of a pair of mutually complex conjugate one-dimensional representations whose characters contain $\varepsilon = \mathrm{e}^{2\pi\mathrm{i}/6}$. Adding the two gives the real characters $(2, 1, -1, -2, -1, 1)$ (corresponding in turn to $E, C_6, C_3, C_2, C_3^2, C_6^5$), with which we project:

$$
\hat{p}^{E_1}\phi_1 = \tfrac{1}{6}\big(2\phi_1 + \phi_2 - \phi_3 - 2\phi_4 - \phi_5 + \phi_6\big), \qquad \hat{p}^{E_1}\phi_2 = \tfrac{1}{6}\big(\phi_1 + 2\phi_2 + \phi_3 - \phi_4 - 2\phi_5 - \phi_6\big).
$$
The two are not orthogonal; subtracting from the second its projection onto the first gives $\phi_2 + \phi_3 - \phi_5 - \phi_6$. $E_{2\mathrm{u}}$ is treated in the same way. The $H_{ij}$ between the two SALCs of each pair vanishes, so the $2 \times 2$ blocks are already diagonal and there is no need to solve further secular equations:

| Orbital | Symmetry | Energy | Molecular orbital |
|---|---|---|---|
| $\psi_1$ | $a_{2\mathrm{u}}$ | $\alpha + 2\beta$ | $\frac{1}{\sqrt6}(\phi_1 + \phi_2 + \phi_3 + \phi_4 + \phi_5 + \phi_6)$ |
| $\psi_2, \psi_3$ | $e_{1\mathrm{g}}$ | $\alpha + \beta$ | $\frac{1}{\sqrt{12}}(2\phi_1 + \phi_2 - \phi_3 - 2\phi_4 - \phi_5 + \phi_6)$, $\frac12(\phi_2 + \phi_3 - \phi_5 - \phi_6)$ |
| $\psi_4, \psi_5$ | $e_{2\mathrm{u}}$ | $\alpha - \beta$ | $\frac{1}{\sqrt{12}}(2\phi_1 - \phi_2 - \phi_3 + 2\phi_4 - \phi_5 - \phi_6)$, $\frac12(\phi_2 - \phi_3 + \phi_5 - \phi_6)$ |
| $\psi_6$ | $b_{2\mathrm{g}}$ | $\alpha - 2\beta$ | $\frac{1}{\sqrt6}(\phi_1 - \phi_2 + \phi_3 - \phi_4 + \phi_5 - \phi_6)$ |

:::

The levels again obey the node theorem: $a_{2\mathrm{u}}$ does not change sign around the ring, $e_{1\mathrm{g}}$ has one node, $e_{2\mathrm{u}}$ two, and $b_{2\mathrm{g}}$ three. This agrees with the general formula for cyclic polyenes, $x_k = 2\cos\frac{2\pi k}{n}$, of [6.5.2](/6.5.2#eq-2.3). It also shows why the levels of cyclic conjugated systems are all doubly degenerate except the lowest (and, for even $n$, the highest): the two one-dimensional representations of $C_n$ with wave numbers $\pm k$ are complex conjugates of each other and have the same energy.

### 12.6.2. Aromaticity and Hückel's Rule

The 6 π electrons fill $a_{2\mathrm{u}}$ and $e_{1\mathrm{g}}$:

$$
E_\pi = 2(\alpha + 2\beta) + 4(\alpha + \beta) = 6\alpha + 8\beta .
$$
The energy of three isolated π bonds is $6\alpha + 6\beta$, so the delocalization energy of benzene is $\Delta E = 2\beta$. Estimating from the conjugation effect in butadiene, three pairs of adjacent π bonds would contribute $0.472\beta$ each, $1.416\beta$ in all, still clearly less than $2\beta$; the delocalization energy of open-chain hexatriene is also only $0.988\beta$. This extra stability of the benzene π system, far larger than that of conjugated polyenes, is **aromaticity** (the name comes from the characteristic odors of benzene derivatives; for criteria and chemical consequences see [6.5.13](/6.5.13)).

HMO theory gives **Hückel's rule**: a planar (or nearly planar), monocyclic, continuously conjugated system with $4n + 2$ π electrons ($n = 0, 1, 2, \dots$) is aromatic. The rule follows from the level structure common to cyclic conjugated systems: at the bottom is a nondegenerate $a$ orbital, followed by a series of doubly degenerate $e$ orbitals. With $4n + 2$ π electrons the $a$ orbital and $n$ sets of $e$ orbitals are exactly filled, giving a closed shell; with $4n$ electrons the last two singly occupy a pair of degenerate orbitals (with parallel spins by Hund's rule), so the system is a diradical with little or no delocalization energy, showing **antiaromaticity** (as in planar cyclobutadiene, [6.5.13](/6.5.13)).

The concept of aromaticity has been generalized repeatedly: σ aromaticity, δ aromaticity (transition metal clusters), spherical aromaticity (the $2(N + 1)^2$ rule of fullerenes), Möbius aromaticity (rings with one twist, the $4n$ rule), all-metal aromaticity (such as $\ce{Al4^2-}$), and excited-state aromaticity (Baird's rule: in the lowest triplet state $4n$ is aromatic and $4n + 2$ antiaromatic), among others. "Cubic aromaticity" has been proposed for clusters of cubic symmetry, whose levels consist of one $a$ orbital plus several sets of triply degenerate $t$ orbitals, so that the rule becomes $6n + 2$. These generalizations have in common that the degeneracy structure of a set of delocalized orbitals determines which electron counts give especially stable closed shells.

## Summary

- LCAO-MO with group theory (Algorithm 12.1.1): point group → characters of the basis → reduction formula → SALCs by projection operators → solve the secular equations block by block → fill electrons and assign the term.
  - $\ce{H2O}$: $3A_1 + 2B_1 + B_2$; occupied valence orbitals $2a_1 < 1b_1 < 3a_1 < 1b_2$ ($1b_2$ is the nonbonding O $2\mathrm{p}_y$); ground state $^1A_1$.
  - $\ce{NH3}$: occupied valence orbitals $2a_1$, $1e$, $3a_1$ (lone pair, HOMO); $\ce{CH4}$: the H SALCs are $A_1 + T_2$, with occupation $(2a_1)^2(1t_2)^6$.
  - The number and degeneracy of photoelectron peaks support the picture of canonical molecular orbitals, not equivalent localized bonds.
- Canonical and localized orbitals (Definition 12.2.1): a unitary transformation among occupied orbitals leaves the Slater determinant unchanged, so localized and canonical orbitals describe the same state.

  | Method | Basis | Gives | Features |
  |---|---|---|---|
  | Mulliken population (Definition 12.2.2) | LCAO coefficients and overlap | atomic charges, bond overlap populations | simple; strongly basis-set dependent |
  | NBO (Definition 12.2.4) | block diagonalization of the first-order reduced density matrix (Definition 12.2.3) | NAO charges, bonds and lone pairs, natural Lewis structure | insensitive to basis set; clear chemical picture |
  | QTAIM (Definition 12.2.5) | topology of the electron density | Bader charges, bond paths and bond critical points | independent of basis set; suits periodic systems |

- **Hybrid orbitals**: bonding power $f = \sqrt{a} + \sqrt{3(1 - a)}$; orthogonality fixes the bond angle, $\cos\theta = -\sqrt{a_ka_l/[(1 - a_k)(1 - a_l)]}$ (Theorem 12.3.1), or $-a/(1 - a)$ for equivalent hybrids; in $\ce{NH3}$ the bonding orbitals have $a = 0.23$ and the lone pair $a' = 0.31$. A hybrid orbital is a kind of localized orbital.
- **Hückel method** (Definition 12.4.1): σ–π separation; $H_{ii} = \alpha$, $H_{ij} = \beta$ for neighbors, $S_{ij} = \delta_{ij}$; $x = (\alpha - E)/\beta$.

  | System | π levels ($x$ in $E = \alpha + x\beta$) | $E_\pi$ | Delocalization energy |
  |---|---|---|---|
  | ethylene | $1, -1$ | $2\alpha + 2\beta$ | $0$ (reference) |
  | butadiene | $1.618, 0.618, -0.618, -1.618$ | $4\alpha + 4.472\beta$ | $0.472\beta$ |
  | benzene | $2, 1, 1, -1, -1, -2$ | $6\alpha + 8\beta$ | $2\beta$ |

- Energy increases with the number of nodes (node theorem); the levels of a cyclic conjugated system are one $a$ plus a series of doubly degenerate $e$, and $4n + 2$ π electrons form a closed shell (Hückel's rule).

## Questions

1. In Example 12.1.1, why is the energy of the $1b_2$ orbital of $\ce{H2O}$ not equal to that of the $2\mathrm{p}$ orbital of a free O atom? Judging from the photoelectron spectrum, which is higher?

   **Answer** The $\hat{H}$ in $\alpha_{2\mathrm{p}_y} = \langle\phi_{2\mathrm{p}_y}\vert\hat{H}\vert\phi_{2\mathrm{p}_y}\rangle$ is the one-electron effective Hamiltonian in the molecule, which differs from that of the free atom in two ways: the attraction of the two H nuclei lowers the energy, and since O carries a partial negative charge in the molecule, the increased electron repulsion raises it. The ionization energy of $1b_2$ ($12.6\,\mathrm{eV}$) is lower than the first ionization energy of the O atom ($13.6\,\mathrm{eV}$), showing that the latter effect dominates and that the $1b_2$ orbital energy is slightly higher than that of the free O $2\mathrm{p}$. Thus "nonbonding" for $1b_2$ only means that it does not mix with H orbitals; its energy is still affected by the molecular environment.

2. Use group theory to explain which valence orbitals of B in $\ce{BH3}$ (planar, $D_{3\mathrm{h}}$) can combine with the $1\mathrm{s}$ orbitals of the three H atoms, and which is an empty nonbonding orbital.

   **Answer** The characters of the three H $1\mathrm{s}$ orbitals are 3 under $E$, 0 under $C_3$, 1 under $C_2$, 3 under $\sigma_{\mathrm{h}}$, 0 under $S_3$, and 1 under $\sigma_{\mathrm{v}}$, which reduces to $A_1' + E'$. The B $2\mathrm{s}$ orbital belongs to $A_1'$, $(2\mathrm{p}_x, 2\mathrm{p}_y)$ to $E'$, and $2\mathrm{p}_z$ to $A_2''$. So $2\mathrm{s}$ combines with $a_1'$ and $2\mathrm{p}_x, 2\mathrm{p}_y$ with $e'$, forming the bonding orbitals $1a_1'$ and $1e'$, which hold the 6 valence electrons; $2\mathrm{p}_z$ finds no H combination of matching symmetry and becomes an empty nonbonding orbital (the LUMO), which is the orbital basis of the Lewis acidity of $\ce{BH3}$.

3. Show that in Mulliken population analysis the sum of all orbital populations $P_i$ equals the total number of electrons.

   **Answer** $\sum_iP_i = \sum_kN_k\big(\sum_ic_{ki}^2 + \sum_i\sum_{j \ne i}c_{ki}c_{kj}S_{ij}\big) = \sum_kN_k\sum_{i,j}c_{ki}c_{kj}S_{ij} = \sum_kN_k\langle\psi_k\vert\psi_k\rangle = \sum_kN_k$, using $S_{ii} = 1$ and the normalization of $\psi_k$.

4. Use Theorem 12.3.1 to find the s character of the bonding hybrid orbitals of O in $\ce{H2O}$ ($\angle\mathrm{HOH} = 104.5^\circ$). Assuming the two lone-pair orbitals are equivalent, what is their s character, and what is the angle between them?

   **Answer** $\cos 104.5^\circ = -0.2504 = -a/(1 - a)$, so $a = 0.200$. The two lone pairs share the remaining s character $1 - 2 \times 0.200 = 0.600$, so each has $a' = 0.300$; the angle satisfies $\cos\theta' = -0.3/0.7 = -0.429$, $\theta' = 115.4^\circ$. Note that the two lone pairs given by NBO analysis (Section 12.2.3) are not equivalent; equivalence is just one choice within the valence bond model. The two descriptions are related by a unitary transformation of the occupied orbitals and have the same total wavefunction.

5. Use HMO theory to find the π levels of the allyl system ($\ce{CH2=CH-CH2}$, three carbons) and compare the delocalization energies of the cation, radical, and anion.

   **Answer** The secular determinant $\begin{vmatrix} x & 1 & 0 \\ 1 & x & 1 \\ 0 & 1 & x \end{vmatrix} = x^3 - 2x = 0$ gives $x = -\sqrt2, 0, \sqrt2$, that is, $E = \alpha + \sqrt2\beta$, $\alpha$, $\alpha - \sqrt2\beta$. The middle level is a nonbonding orbital with coefficients $\frac{1}{\sqrt2}(1, 0, -1)$. For the cation (2 π electrons), $E_\pi = 2\alpha + 2.828\beta$; compared with an isolated π bond plus an empty p orbital ($2\alpha + 2\beta$), the delocalization energy is $0.828\beta$. In the radical and anion the extra electrons enter the nonbonding orbital with energy $\alpha$, and the reference structure also gains an $\alpha$, so the delocalization energy is again $0.828\beta$ (HMO theory neglects electron repulsion and therefore gives the same value).

6. What are the HMO π levels of square planar cyclobutadiene? Why is its ground state a triplet according to Hund's rule? Why is real cyclobutadiene rectangular?

   **Answer** From $x_k = 2\cos(2\pi k/4)$: $x = 2, 0, 0, -2$, that is, $\alpha + 2\beta$, $\alpha$ (doubly degenerate), and $\alpha - 2\beta$. Two of the 4 electrons fill the lowest orbital and the other two singly occupy the two degenerate nonbonding orbitals, with parallel spins by Hund's rule, giving a triplet diradical; $E_\pi = 4\alpha + 4\beta$ and the delocalization energy is zero. The electronic state of the square geometry is orbitally degenerate, the situation of the **Jahn–Teller effect** ([6.2.13](/6.2.13)): on distortion to a rectangle the two nonbonding orbitals split, the two electrons pair in the lower one, and the energy falls, so the real molecule is a rectangular singlet with alternating bond lengths.

7. In Example 12.5.2, if the Au $6\mathrm{s}$ orbital lies below the Ag $5\mathrm{s}$ orbital ($\delta < 0$) and the two values of $\beta$ are the same, what is the ground term of $\ce{AuAg2}$? Verify with numpy, taking $\alpha_{\mathrm{Ag}} = 0$, $\beta = -1$, and $\delta = -0.5$ (arbitrary units).

   **Answer** Since $E(2a_1) - E(1b_1) \approx \frac23\delta < 0$, $2a_1$ lies below $1b_1$, the 3 valence electrons are $(1a_1)^2(2a_1)^1$, and the ground state is $^2A_1$. Numerically, `numpy.linalg.eigvalsh([[-0.5, -1.414], [-1.414, -1]])` gives $-2.19$ and $0.69$, while $E(b_1) = 1$, so indeed $E(2a_1) = 0.69 < 1$. In the real molecule $\beta_{\mathrm{AuAg}}$ and $\beta_{\mathrm{AgAg}}$ also differ, and the order depends further on the geometry.
