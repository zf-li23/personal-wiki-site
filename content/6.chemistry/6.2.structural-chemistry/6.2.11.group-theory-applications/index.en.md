---
title: Applications of Group Theory in Chemistry
source_hash: 95a652a412df
---

Chapter [6.2.10](/6.2.10) sets up point groups, matrix representations, and character tables. This chapter turns these tools into a few standard procedures for solving chemical problems. The starting point is a theorem: the energy eigenfunctions of a molecule are classified by irreducible representations, and the degeneracy of an energy level equals the dimension of the irreducible representation. Given any set of basis functions (atomic orbitals, or displacement coordinates of the atoms), we therefore first use the reduction formula to find which irreducible representations it contains, and then use projection operators to construct the linear combinations belonging to each of them (SALCs). The secular determinant then factorizes into blocks by symmetry, and molecular vibrations separate into normal modes of definite symmetry. Finally, direct product representations tell us whether an integral must vanish, from which we derive term symbols and spectroscopic selection rules. These methods are used repeatedly in the electronic structure of polyatomic molecules ([6.2.12](/6.2.12)), ligand field theory ([6.2.13](/6.2.13)), and vibrational and electronic spectroscopy ([6.2.16](/6.2.16), [6.2.17](/6.2.17)).

## 11.1. Energy Eigenfunctions as Bases of Irreducible Representations

The Hamiltonian of a molecule is unchanged under every symmetry operation of its point group: the kinetic energy operator is invariant under rotations and reflections, and the potential energy depends only on the distances between particles, which are unaltered when a symmetry operation interchanges equivalent nuclei. So for any $R$ in the point group, $\hat{R}^{-1}\hat{H}\hat{R} = \hat{H}$, that is, $\hat{H}\hat{R} = \hat{R}\hat{H}$.

**Theorem 11.1.1** Let $\hat{H}$ commute with all symmetry operations of a point group. Then the eigenfunctions belonging to one energy level $E$ are transformed by the symmetry operations only into linear combinations of one another and form a basis of a representation of the point group. Apart from accidental degeneracy, a nondegenerate eigenfunction is a basis of a one-dimensional irreducible representation, and a set of eigenfunctions with $g$-fold **degeneracy** is a basis of a $g$-dimensional irreducible representation.

**Proof** If $\hat{H}\psi = E\psi$, then $\hat{H}(\hat{R}\psi) = \hat{R}\hat{H}\psi = E(\hat{R}\psi)$, so $\hat{R}\psi$ is again an eigenfunction with energy $E$ and belongs to the same $g$-dimensional eigenspace. With these $g$ functions as a basis, the matrix of every operation is $g \times g$, giving a $g$-dimensional representation; with all eigenfunctions as a basis, the matrices of all operations are block diagonal by energy level. If this $g$-dimensional representation were reducible, the eigenspace could be split into parts that are each invariant under all operations, and their having equal energies would be a coincidence (accidental degeneracy) rather than a requirement of symmetry. $\square$

Consequently:

- eigenfunctions can be labeled by the Mulliken symbols of irreducible representations, and the dimension of the irreducible representation is the degeneracy required by symmetry. A $C_{3\mathrm{v}}$ molecule has at most twofold degeneracy, while $T_{\mathrm{d}}$ and $O_{\mathrm{h}}$ molecules can have threefold degeneracy; molecules with abelian groups (such as $C_{2\mathrm{v}}$) have no symmetry-induced degeneracy;
- "eigenfunctions" here include many-electron states (term symbols, uppercase, such as the ground state $\tilde{X}\,^1A_1$ of $\ce{H2O}$), molecular orbitals (lowercase, such as the $e_{1\mathrm{g}}$ orbital of benzene), and vibrational modes (lowercase, such as the $b_1$ vibration of $\ce{H2O}$).

## 11.2. Reduction of Representations

### 11.2.1. The Reduction Formula

The representation $\Gamma$ given by any set of basis functions can be reduced to a direct sum of irreducible representations,

$$
\Gamma = \bigoplus_l a_l\,\Gamma^{(l)},
$$

where $a_l$ is the number of times $\Gamma^{(l)}$ occurs. For example, the four s orbitals of $\ce{NH3}$ in [6.2.10](/6.2.10) give $\Gamma = 2A_1 \oplus E$ (often written $2A_1 + E$ in the chemical literature). The question is how to find $a_l$ without carrying out a similarity transformation.

**Theorem 11.2.1 (Reduction Formula)** The number of times the irreducible representation $\Gamma^{(l)}$ occurs in the representation $\Gamma$ is

$$
a_l = \frac{1}{h}\sum_R \chi^{(l)}(R)^*\,\chi(R) = \frac{1}{h}\sum_c g(c)\,\chi^{(l)}(c)^*\,\chi(c). \tag{11.1}
$$

**Proof** A similarity transformation does not change characters, so the character of every operation is the same before and after reduction: $\chi(R) = \sum_l a_l\,\chi^{(l)}(R)$. Multiplying both sides by $\chi^{(l')}(R)^*$ and summing over all operations, by the little orthogonality theorem ([6.2.10](/6.2.10), Theorem 10.4.2),

$$
\sum_R \chi^{(l')}(R)^*\chi(R) = \sum_l a_l \sum_R \chi^{(l')}(R)^*\chi^{(l)}(R) = h\,a_{l'}.
$$
Operations in the same class have equal characters, so the sum may be taken over classes. $\square$

Each $a_l$ must be a nonnegative integer, which is a good check on the arithmetic. Reduction requires only two things: the characters of the reducible representation and the character table.

### 11.2.2. A Shortcut for Finding Characters

A character is the sum of the diagonal elements of a matrix, so the whole matrix need not be written out. If the operations permute a set of basis functions among themselves (possibly with a sign change), then:

- a basis function that is not moved contributes $+1$;
- one that is not moved but changes sign contributes $-1$;
- one that moves elsewhere (turns into another basis function) contributes $0$.

This rule applies only to basis functions that move or stay "as a whole". If an operation turns a basis function into a linear combination that includes itself (for example, $C_3$ turns $\mathrm{p}_x$ into $-\frac12\mathrm{p}_x + \frac{\sqrt3}{2}\mathrm{p}_y$), the diagonal element is that coefficient and cannot be taken as $0$. For the orbitals of a central atom, read the result directly from the two right-hand columns of the character table.

For the displacement coordinates of atoms ($x_k, y_k, z_k$ on each atom, $3N$ in all), only atoms that do not move contribute, and each contributes the character of the three-dimensional coordinates under the operation:

$$
\chi_{3N}(R) = N_{\text{unmoved}}(R)\cdot\chi_{xyz}(R), \qquad
\chi_{xyz}(C_\theta) = 1 + 2\cos\theta, \quad \chi_{xyz}(S_\theta) = -1 + 2\cos\theta, \tag{11.2}
$$

where $C_\theta$ and $S_\theta$ denote proper and improper rotations through the angle $\theta$. Hence $\chi_{xyz}(E) = 3$, $\chi_{xyz}(C_2) = -1$, $\chi_{xyz}(\sigma) = 1$, and $\chi_{xyz}(i) = -3$.

### 11.2.3. Examples

**Example 11.2.1** The basis $(s_{\mathrm{N}}, s_{\mathrm{A}}, s_{\mathrm{B}}, s_{\mathrm{C}})$ of $\ce{NH3}$. Under $E$ all four stay put, $\chi = 4$; under $C_3$ only $s_{\mathrm{N}}$ stays put, $\chi = 1$; under $\sigma_{\mathrm{v}}$, $s_{\mathrm{N}}$ and the H in the mirror plane stay put, $\chi = 2$. With the character table of $C_{3\mathrm{v}}$ ($h = 6$):

$$
\begin{aligned}
a_{A_1} &= \tfrac16(1 \cdot 1 \cdot 4 + 2 \cdot 1 \cdot 1 + 3 \cdot 1 \cdot 2) = 2, \\
a_{A_2} &= \tfrac16(1 \cdot 1 \cdot 4 + 2 \cdot 1 \cdot 1 + 3 \cdot (-1) \cdot 2) = 0, \\
a_E &= \tfrac16(1 \cdot 2 \cdot 4 + 2 \cdot (-1) \cdot 1 + 3 \cdot 0 \cdot 2) = 1,
\end{aligned}
$$
so $\Gamma = 2A_1 + E$, in agreement with the result obtained by similarity transformation in Section 10.2.3 of [6.2.10](/6.2.10).

**Example 11.2.2** The $(\mathrm{p}_x, \mathrm{p}_y, \mathrm{p}_z)$ orbitals of N in $\ce{NH3}$. A $\mathrm{p}$ orbital is written $xf(r)$, $yf(r)$, or $zf(r)$; N lies at the common point of all symmetry elements and the symmetry operations do not change $r$, so these orbitals transform in the same way as $(x, y, z)$. Applying the shortcut mechanically, one would think that only $\mathrm{p}_z$ stays put under $C_3$ and obtain $\chi(C_3) = 1$, which is wrong: the diagonal elements of the matrix of $C_3$ ([6.2.10](/6.2.10), Example 10.2.1) are $-\frac12, -\frac12, 1$, so $\chi(C_3) = 0$; and $\chi(\sigma_{\mathrm{v}}) = 1 - 1 + 1 = 1$. Thus $\Gamma = (3, 0, 1)$, $a_{A_1} = \frac16(3 + 0 + 3) = 1$, $a_{A_2} = \frac16(3 + 0 - 3) = 0$, $a_E = \frac16(6 + 0 + 0) = 1$, and $\Gamma = A_1 + E$. A quicker route is to read the character table directly: $z$ belongs to $A_1$ and $(x, y)$ to $E$, so $\mathrm{p}_z$ is $a_1$ and $(\mathrm{p}_x, \mathrm{p}_y)$ is $e$. Note that this works only for the central atom; p orbitals on the H atoms cannot be looked up this way.

**Example 11.2.3** The valence basis $(\phi_{1\mathrm{s}}, \phi_{1\mathrm{s}'}, \phi_{2\mathrm{s}}, \phi_{2\mathrm{p}_x}, \phi_{2\mathrm{p}_y}, \phi_{2\mathrm{p}_z})$ of $\ce{H2O}$, with the molecule in the $xz$ plane and the $z$ axis as the $C_2$ axis. O is the central atom, and the character table of $C_{2\mathrm{v}}$ shows that $\phi_{2\mathrm{s}}$ and $\phi_{2\mathrm{p}_z}$ belong to $A_1$, $\phi_{2\mathrm{p}_x}$ to $B_1$, and $\phi_{2\mathrm{p}_y}$ to $B_2$. For the $1\mathrm{s}$ orbitals of the two H atoms we use the shortcut:

| $C_{2\mathrm{v}}$ | $E$ | $C_2$ | $\sigma_{\mathrm{v}}(xz)$ | $\sigma_{\mathrm{v}}'(yz)$ |
|---|---|---|---|---|
| $\Gamma_{\mathrm{H}}$ | $2$ | $0$ | $2$ | $0$ |

$a_{A_1} = \frac14(2 + 0 + 2 + 0) = 1$, $a_{A_2} = \frac14(2 + 0 - 2 - 0) = 0$, $a_{B_1} = \frac14(2 - 0 + 2 - 0) = 1$, and $a_{B_2} = 0$, so $\Gamma_{\mathrm{H}} = A_1 + B_1$. The whole six-dimensional basis gives

$$
\Gamma = 3A_1 + 2B_1 + B_2.
$$

The original $6 \times 6$ secular determinant therefore splits into a $3 \times 3$ block (three $a_1$ basis functions), a $2 \times 2$ block (two $b_1$), and a $1 \times 1$ block ($\phi_{2\mathrm{p}_y}$ by itself forms a $b_2$ molecular orbital, the nonbonding lone-pair orbital). The first two blocks also require the explicit $a_1$ and $b_1$ combinations of the H orbitals, which projection operators provide (Example 11.3.1).

**Example 11.2.4** The $9$ degrees of freedom of $\ce{H2O}$. By Eq. (11.2): under $E$ all three atoms stay put, $\chi = 3 \times 3 = 9$; under $C_2$ only O stays put, $\chi = 1 \times (-1) = -1$; under $\sigma_{\mathrm{v}}(xz)$ (the molecular plane) all three stay put, $\chi = 3 \times 1 = 3$; under $\sigma_{\mathrm{v}}'(yz)$ only O stays put, $\chi = 1$.

$$
\begin{aligned}
a_{A_1} &= \tfrac14(9 - 1 + 3 + 1) = 3, & a_{A_2} &= \tfrac14(9 - 1 - 3 - 1) = 1, \\
a_{B_1} &= \tfrac14(9 + 1 + 3 - 1) = 3, & a_{B_2} &= \tfrac14(9 + 1 - 3 + 1) = 2,
\end{aligned}
$$
so $\Gamma_{3N} = 3A_1 + A_2 + 3B_1 + 2B_2$. Translations transform like $(x, y, z)$, giving $\Gamma_{\text{trans}} = A_1 + B_1 + B_2$, and rotations like $(R_x, R_y, R_z)$, giving $\Gamma_{\text{rot}} = A_2 + B_1 + B_2$. Removing them leaves the representation of the vibrations,

$$
\Gamma_{\text{vib}} = \Gamma_{3N} - \Gamma_{\text{trans}} - \Gamma_{\text{rot}} = 2A_1 + B_1,
$$

that is, two of the $3N - 6 = 3$ **normal modes** of $\ce{H2O}$ are $a_1$ and one is $b_1$. Their explicit forms are given in Example 11.3.3.

:::

## 11.3. Projection Operators and Symmetry-Adapted Linear Combinations

### 11.3.1. Projection Operators

The reduction formula tells us which irreducible representations a set of basis functions contains, but it does not give the combination belonging to each.

**Definition 11.3.1 (Symmetry-Adapted Linear Combination)** A function formed as a linear combination of a set of basis functions that serves as a basis of an irreducible representation is a **symmetry-adapted linear combination** (SALC) of that irreducible representation.

**Definition 11.3.2 (Projection Operator)** The **projection operator** of the irreducible representation $\Gamma^{(l)}$ (dimension $d_l$, matrices $D^{(l)}$) is

$$
\hat{P}^{(l)}_{ij} = \frac{d_l}{h}\sum_R D^{(l)}_{ij}(R)^*\,\hat{R}. \tag{11.3}
$$

**Theorem 11.3.1** Let $f^{(l')}_{j'}$ be the $j'$-th basis function of the irreducible representation $\Gamma^{(l')}$ (transforming according to the matrices $D^{(l')}$). Then

$$
\hat{P}^{(l)}_{ij}\,f^{(l')}_{j'} = \delta_{ll'}\,\delta_{jj'}\,f^{(l)}_i.
$$

**Proof** From $\hat{R}f^{(l')}_{j'} = \sum_k f^{(l')}_k D^{(l')}_{kj'}(R)$ and the great orthogonality theorem ([6.2.10](/6.2.10), Theorem 10.4.1),

$$
\hat{P}^{(l)}_{ij}f^{(l')}_{j'} = \frac{d_l}{h}\sum_k f^{(l')}_k \sum_R D^{(l)}_{ij}(R)^* D^{(l')}_{kj'}(R) = \frac{d_l}{h}\sum_k f^{(l')}_k\,\frac{h}{d_l}\,\delta_{ll'}\delta_{ik}\delta_{jj'} = \delta_{ll'}\delta_{jj'}f^{(l)}_i. \quad\square
$$

The name "projection operator" is explained as follows. Any function $f$ can be expanded as a sum of basis functions of the irreducible representations, $f = \sum_{l', j'} f^{(l')}_{j'}$, and therefore $\hat{P}^{(l)}_{ii}f = f^{(l)}_i$: $\hat{P}^{(l)}_{ii}$ picks out of an arbitrary function the part belonging to the $i$-th component of $\Gamma^{(l)}$. The projected function is generally not normalized, and a zero result means that $f$ contains no such component.

Equation (11.3) requires the matrix elements of the irreducible representation in advance and is impractical. As with the little orthogonality theorem, summing over $i$ gives a version that needs only characters:

$$
\hat{p}^{(l)} = \sum_i \hat{P}^{(l)}_{ii} = \frac{d_l}{h}\sum_R \chi^{(l)}(R)^*\,\hat{R}, \qquad \hat{p}^{(l)}f = \sum_i f^{(l)}_i. \tag{11.4}
$$

For a one-dimensional irreducible representation, $\hat{p}^{(l)}$ gives the SALC directly. For a multidimensional one, it gives the sum of the basis functions of the representation, so it must be applied to several different functions and the results orthogonalized. In using Eq. (11.4), the sum runs over every operation separately and cannot be collected by classes: operations in the same class acting on the same function generally give different results.

### 11.3.2. SALCs of Molecular Orbitals

**Example 11.3.1** The $1\mathrm{s}$ orbitals of the two H atoms in $\ce{H2O}$. By Example 11.2.3 they give $A_1 + B_1$. Apply $\hat{p}^{A_1}$ and $\hat{p}^{B_1}$ to $\phi_{1\mathrm{s}}$ ($C_2$ and $\sigma_{\mathrm{v}}'(yz)$ turn it into $\phi_{1\mathrm{s}'}$, while $\sigma_{\mathrm{v}}(xz)$ leaves it unchanged):

$$
\begin{aligned}
\hat{p}^{A_1}\phi_{1\mathrm{s}} &= \tfrac14(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'} + \phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'}) = \tfrac12(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'}), \\
\hat{p}^{B_1}\phi_{1\mathrm{s}} &= \tfrac14(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'} + \phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'}) = \tfrac12(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'}).
\end{aligned}
$$

After normalization (neglecting the overlap between the two H orbitals), the six-dimensional basis falls into three sets of symmetry-adapted functions:

| Irreducible representation | SALCs |
|---|---|
| $A_1$ | $\phi_{2\mathrm{s}}$, $\phi_{2\mathrm{p}_z}$, $\frac{1}{\sqrt2}(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'})$ |
| $B_1$ | $\phi_{2\mathrm{p}_x}$, $\frac{1}{\sqrt2}(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'})$ |
| $B_2$ | $\phi_{2\mathrm{p}_y}$ |

Functions in the same set can interact to form molecular orbitals, whereas the Hamiltonian matrix elements and overlap integrals between functions in different sets all vanish (Section 11.4.4), so the $6 \times 6$ secular determinant reduces to blocks of order $3 \times 3$, $2 \times 2$, and $1 \times 1$. This is precisely the conclusion reached intuitively in Section 9.1 of [6.2.9](/6.2.9); the complete molecular orbital energy level diagram of $\ce{H2O}$ is given in [6.2.12](/6.2.12).

**Example 11.3.2** The valence orbitals $(s_{\mathrm{A}}, s_{\mathrm{B}}, s_{\mathrm{C}}, s_{\mathrm{N}}, \mathrm{p}_x, \mathrm{p}_y, \mathrm{p}_z)$ of $\ce{NH3}$, oriented as in Example 10.1.1 of [6.2.10](/6.2.10) ($\mathrm{H_A}$ lies in the $xz$ plane on the $+x$ side). From the table, $s_{\mathrm{N}}$ and $\mathrm{p}_z$ belong to $A_1$ and $(\mathrm{p}_x, \mathrm{p}_y)$ to $E$; the three H orbitals give $A_1 + E$ (Example 11.2.1).

$A_1$: the six operations take $s_{\mathrm{A}}$ successively to $s_{\mathrm{A}}$ ($E$), $s_{\mathrm{B}}$ ($C_3^+$), $s_{\mathrm{C}}$ ($C_3^-$), $s_{\mathrm{A}}$ ($\sigma_{\mathrm{v}}$), $s_{\mathrm{C}}$ ($\sigma_{\mathrm{v}}'$), and $s_{\mathrm{B}}$ ($\sigma_{\mathrm{v}}''$). The three reflections of one class give different results and must be computed one by one.

$$
\hat{p}^{A_1}s_{\mathrm{A}} = \tfrac16(s_{\mathrm{A}} + s_{\mathrm{B}} + s_{\mathrm{C}} + s_{\mathrm{A}} + s_{\mathrm{C}} + s_{\mathrm{B}}) = \tfrac13(s_{\mathrm{A}} + s_{\mathrm{B}} + s_{\mathrm{C}}).
$$

$E$: with $\chi^E = (2, -1, -1, 0, 0, 0)$ the reflection terms vanish,

$$
\hat{p}^{E}s_{\mathrm{A}} = \tfrac26(2s_{\mathrm{A}} - s_{\mathrm{B}} - s_{\mathrm{C}}), \qquad
\hat{p}^{E}s_{\mathrm{B}} = \tfrac26(2s_{\mathrm{B}} - s_{\mathrm{C}} - s_{\mathrm{A}}).
$$
Both belong to $E$ but are not orthogonal. Let $s_2 = \frac{1}{\sqrt6}(2s_{\mathrm{A}} - s_{\mathrm{B}} - s_{\mathrm{C}})$ and $s_3' = \frac{1}{\sqrt6}(2s_{\mathrm{B}} - s_{\mathrm{C}} - s_{\mathrm{A}})$ (neglecting overlap among the H orbitals), so that $\langle s_2 | s_3'\rangle = \frac16(-2 - 2 + 1) = -\frac12$. The **Gram–Schmidt process** gives

$$
s_3' - \langle s_2 | s_3'\rangle s_2 = \tfrac{1}{\sqrt6}\left(2s_{\mathrm{B}} - s_{\mathrm{C}} - s_{\mathrm{A}} + s_{\mathrm{A}} - \tfrac12 s_{\mathrm{B}} - \tfrac12 s_{\mathrm{C}}\right) = \tfrac{3}{2\sqrt6}(s_{\mathrm{B}} - s_{\mathrm{C}}),
$$
and normalization gives $s_3 = \frac{1}{\sqrt2}(s_{\mathrm{B}} - s_{\mathrm{C}})$. Hence

| Irreducible representation | SALCs |
|---|---|
| $A_1$ | $s_{\mathrm{N}}$, $\mathrm{p}_z$, $s_1 = \frac{1}{\sqrt3}(s_{\mathrm{A}} + s_{\mathrm{B}} + s_{\mathrm{C}})$ |
| $E$ | $(\mathrm{p}_x, \mathrm{p}_y)$; $(s_2, s_3) = \left(\frac{1}{\sqrt6}(2s_{\mathrm{A}} - s_{\mathrm{B}} - s_{\mathrm{C}}), \frac{1}{\sqrt2}(s_{\mathrm{B}} - s_{\mathrm{C}})\right)$ |

The two sets of $E$ basis functions must be paired component by component: $(s_2, s_3)$ and $(x, y)$ have identical transformation matrices (Section 10.2.3 of [6.2.10](/6.2.10)), so $s_2$ matches $\mathrm{p}_x$ in symmetry and $s_3$ matches $\mathrm{p}_y$, whereas the overlap of $s_2$ with $\mathrm{p}_y$ is zero (Figure 11.3.1). The $7 \times 7$ secular determinant therefore splits into one $3 \times 3$ block ($a_1$) and two identical $2 \times 2$ blocks (the two components of $e$, which give the same energies, that is, doubly degenerate $e$ orbitals).

![Symmetry matching of the H $1\mathrm{s}$ SALCs of $\ce{NH3}$ with the valence orbitals of N (viewed down the $C_3$ axis; circle size shows the absolute value of the coefficient, blue positive and red negative). Left: the $a_1$ combination $s_1$ and the N $2\mathrm{s}$ orbital ($2\mathrm{p}_z$ points along the line of sight and is not drawn). Middle: $s_2$ and $2\mathrm{p}_x$. Right: $s_3$ and $2\mathrm{p}_y$.](./plots/nh3-salc.py)

:::

### 11.3.3. SALCs of Vibrations

**Example 11.3.3** The normal modes of $\ce{H2O}$. Example 11.2.4 gives $\Gamma_{\text{vib}} = 2A_1 + B_1$. Projection operators cannot be applied directly to the $9$ Cartesian displacements, which mix in translations and rotations. Instead we use the changes of three internal coordinates $(\Delta d_1, \Delta d_2, \Delta\theta)$: the two O–H bond lengths and the H–O–H bond angle.

$\Delta\theta$ is unchanged by all four operations, with characters $(1, 1, 1, 1)$, and is itself an $A_1$ SALC. $\Delta d_1$ and $\Delta d_2$ are interchanged by $C_2$ and $\sigma_{\mathrm{v}}'(yz)$ and preserved by $\sigma_{\mathrm{v}}(xz)$:

$$
\begin{aligned}
\hat{p}^{A_1}\Delta d_1 &= \tfrac14(\Delta d_1 + \Delta d_2 + \Delta d_1 + \Delta d_2) = \tfrac12(\Delta d_1 + \Delta d_2), \\
\hat{p}^{B_1}\Delta d_1 &= \tfrac14(\Delta d_1 - \Delta d_2 + \Delta d_1 - \Delta d_2) = \tfrac12(\Delta d_1 - \Delta d_2).
\end{aligned}
$$

| Symmetry | SALC | Name | Observed fundamental (gas phase) |
|---|---|---|---|
| $a_1$ | $\frac{1}{\sqrt2}(\Delta d_1 + \Delta d_2)$ | symmetric stretch $\nu_1$ | $3657\,\mathrm{cm^{-1}}$ |
| $a_1$ | $\Delta\theta$ | bend $\nu_2$ | $1595\,\mathrm{cm^{-1}}$ |
| $b_1$ | $\frac{1}{\sqrt2}(\Delta d_1 - \Delta d_2)$ | asymmetric stretch $\nu_3$ | $3756\,\mathrm{cm^{-1}}$ |

The two $a_1$ coordinates have the same symmetry, so the true normal modes are linear combinations of them (each dominated by a **stretching vibration** or a **bending vibration**), with the degree of mixing determined by the force constants and masses. There is only one $b_1$ mode, and its shape is determined entirely by symmetry. Figure 11.3.2 shows the normal modes computed with a simple valence force field model.

![The three normal modes of $\ce{H2O}$ (computed with a valence force field model; arrows show atomic displacements, and the O displacement is very small). Left: symmetric stretch $\nu_1$ ($a_1$). Middle: bend $\nu_2$ ($a_1$). Right: asymmetric stretch $\nu_3$ ($b_1$, under the convention that the molecule lies in the $xz$ plane).](./plots/h2o-normal-modes.py)

:::

## 11.4. Direct Products

### 11.4.1. Direct Product Representations

**Definition 11.4.1 (Direct Product Representation)** Let $(\psi_1, \dots, \psi_{d_i})$ and $(\phi_1, \dots, \phi_{d_j})$ be bases of the representations $\Gamma_i$ and $\Gamma_j$. Then all the products $\psi_k\phi_m$ ($d_id_j$ in number) form a basis of a new representation, the **direct product representation** of $\Gamma_i$ and $\Gamma_j$, written $\Gamma_i \otimes \Gamma_j$ and often abbreviated $\Gamma_i\Gamma_j$.

Its matrices are the Kronecker products $D_i(R) \otimes D_j(R)$ of the matrices of the two representations, that is, the **tensor product** of linear algebra.

**Theorem 11.4.1** The characters of a direct product representation are the products of the characters of the two representations: $\chi_{\Gamma_i \otimes \Gamma_j}(R) = \chi_{\Gamma_i}(R)\,\chi_{\Gamma_j}(R)$.

**Proof** $\hat{R}(\psi_k\phi_m) = \sum_{k', m'} \psi_{k'}\phi_{m'}\,D^{(i)}_{k'k}(R)\,D^{(j)}_{m'm}(R)$, so the diagonal elements are $D^{(i)}_{kk}(R)D^{(j)}_{mm}(R)$; summing over $k$ and $m$ gives the result. $\square$

With the characters in hand, the reduction formula decomposes a direct product into irreducible representations.

**Definition 11.4.2 (Totally Symmetric Representation)** The one-dimensional representation whose characters are all $1$ is the **totally symmetric representation**; it is always listed in the first row of a character table ($A_1$, $A_{1\mathrm{g}}$, $A'$, $\Sigma^+$, and so on).

**Example 11.4.1** Direct products in $C_{3\mathrm{v}}$. Multiplying any representation by $A_1$ leaves it unchanged: $A_1A_2 = A_2$ and $A_1E = E$. The others are $A_2A_2 = A_1$, $A_2E = E$, and $EE$, whose characters $(4, 1, 0)$ reduce to $EE = A_1 + A_2 + E$.

:::

**Theorem 11.4.2** The direct product $\Gamma^{(l)} \otimes \Gamma^{(l')}$ of two irreducible representations contains the totally symmetric representation if and only if $\Gamma^{(l')}$ is the complex conjugate of $\Gamma^{(l)}$. For point groups with real characters (the great majority of point groups in chemistry), this means if and only if $\Gamma^{(l)} = \Gamma^{(l')}$. The totally symmetric representation then occurs exactly once.

**Proof** By the reduction formula and the little orthogonality theorem, $a_{A_1} = \frac1h\sum_R \chi^{(l)}(R)\chi^{(l')}(R) = \frac1h\sum_R \big(\chi^{(l)}(R)^*\big)^*\chi^{(l')}(R)$, which equals $1$ if and only if $\chi^{(l')} = \chi^{(l)*}$ and is $0$ otherwise. $\square$

### 11.4.2. Symmetric and Antisymmetric Direct Products

The direct product of a representation with itself can be decomposed further. Take the basis $(x, y)$ of $E$: the basis of $EE$ is $x^2$, $xy$, $yx$, $y^2$, but the character table shows that these quadratic functions give only $A_1 + E$, with $A_2$ missing. The reason is that $xy$ and $yx$ form a symmetric combination $\frac12(xy + yx)$ and an antisymmetric one $\frac12(xy - yx)$. For one set of coordinates the antisymmetric combination is identically zero, which corresponds to the vanished $A_2$. If the two factors are different functions, however (for example, two electrons each occupying one component of an $e$ orbital, $\psi_1(1)\psi_2(2) - \psi_2(1)\psi_1(2)$), the antisymmetric combination is not zero and cannot be discarded.

**Theorem 11.4.3** The direct product of a representation $\Gamma$ with itself decomposes into the sum of the symmetric direct product $[\Gamma^2]$ and the antisymmetric direct product $\{\Gamma^2\}$, with characters

$$
\chi_{\pm}(R) = \frac12\left[\chi(R)^2 \pm \chi(R^2)\right], \tag{11.5}
$$

where $+$ refers to the symmetric product (dimension $\frac12 d(d+1)$) and $-$ to the antisymmetric one (dimension $\frac12 d(d-1)$).

**Proof** The symmetric combinations $\psi_k\phi_m + \psi_m\phi_k$ ($k \le m$) and the antisymmetric combinations $\psi_k\phi_m - \psi_m\phi_k$ ($k < m$) each span an invariant subspace. Compute with the eigenvalues $\lambda_1, \dots, \lambda_d$ of $D(R)$ (we may take $D(R)$ diagonalized): the character of the symmetric part is $\sum_{k \le m}\lambda_k\lambda_m = \frac12\big[(\sum_k\lambda_k)^2 + \sum_k\lambda_k^2\big]$, that of the antisymmetric part is $\sum_{k<m}\lambda_k\lambda_m = \frac12\big[(\sum_k\lambda_k)^2 - \sum_k\lambda_k^2\big]$, and $\sum_k\lambda_k^2 = \operatorname{tr}D(R)^2 = \chi(R^2)$. $\square$

**Example 11.4.2** $EE$ in $C_{3\mathrm{v}}$. $C_3^2 = C_3^{-1}$ is in the same class as $C_3$, and $\sigma_{\mathrm{v}}^2 = E$:

| | $E$ | $2C_3$ | $3\sigma_{\mathrm{v}}$ | Reduction |
|---|---|---|---|---|
| $\chi_+$ | $\frac12(4 + 2) = 3$ | $\frac12(1 - 1) = 0$ | $\frac12(0 + 2) = 1$ | $A_1 + E$ |
| $\chi_-$ | $\frac12(4 - 2) = 1$ | $\frac12(1 + 1) = 1$ | $\frac12(0 - 2) = -1$ | $A_2$ |

Hence $EE = [E^2] + \{E^2\} = (A_1 + E) + A_2$, often written $EE = A_1 + [A_2] + E$ with the antisymmetric part in square brackets.

:::

### 11.4.3. Application 1: Term Symbols

In the orbital approximation a many-electron state is specified by an electron configuration, and every occupied orbital is a basis of an irreducible representation, so the symmetry of the states arising from a configuration is the direct product of the irreducible representations of these orbitals. A filled shell contributes the totally symmetric representation, so only the unfilled part need be considered.

When two electrons occupy the same set of degenerate orbitals (equivalent electrons), the total wavefunction must be antisymmetric under exchange of the two electrons ([6.2.5](/6.2.5)): if the spatial part is symmetric, the spin part must be antisymmetric, giving a singlet; if the spatial part is antisymmetric, the spin part is symmetric, giving a triplet. Thus the symmetric direct product yields singlets and the antisymmetric one triplets.

**Example 11.4.3** The $\mathrm{p}^2$ configuration of the C atom. In the full rotation group of the atom, $\mathrm{P} \otimes \mathrm{P} = \mathrm{S} + \mathrm{P} + \mathrm{D}$, where the symmetric product is $\mathrm{S} + \mathrm{D}$ and the antisymmetric product is $\mathrm{P}$ (the three functions with $L = 1$ in $\mathrm{P}$ are the three components of $\boldsymbol{r}_1 \times \boldsymbol{r}_2$, which is antisymmetric under exchange). The allowed term symbols are $^1\mathrm{S}$, $^1\mathrm{D}$, and $^3\mathrm{P}$, in agreement with the result obtained from the table of microstates in [6.2.6](/6.2.6).

**Example 11.4.4** The ground configuration $\cdots(1\pi_{\mathrm{g}})^2$ of $\ce{O2}$. In $D_{\infty\mathrm{h}}$, $\Pi_{\mathrm{g}} \otimes \Pi_{\mathrm{g}} = \Sigma_{\mathrm{g}}^+ + \Sigma_{\mathrm{g}}^- + \Delta_{\mathrm{g}}$, and the antisymmetric product is $\Sigma_{\mathrm{g}}^-$ ($\pi_x\pi_y - \pi_y\pi_x$ is antisymmetric under a mirror plane containing the molecular axis). The allowed term symbols are $^3\Sigma_{\mathrm{g}}^-$, $^1\Delta_{\mathrm{g}}$, and $^1\Sigma_{\mathrm{g}}^+$; by Hund's rules the ground state is $^3\Sigma_{\mathrm{g}}^-$, so $\ce{O2}$ is paramagnetic ([6.2.8](/6.2.8)).

:::

### 11.4.4. Application 2: When Matrix Elements Vanish

**Theorem 11.4.4** Let the region of integration be invariant under all operations of the point group (for example, all space). A necessary condition for the integral $\int f\,\mathrm{d}\tau$ to be nonzero is that the representation to which the integrand $f$ belongs contains the totally symmetric representation.

**Proof** Decompose $f$ into components belonging to the irreducible representations. A symmetry operation merely changes the variables of integration and does not change the value of the integral, so $\int f\,\mathrm{d}\tau = \int \hat{R}f\,\mathrm{d}\tau$ for all $R$; averaging over $R$ gives $\int f\,\mathrm{d}\tau = \int \hat{p}^{A_1}f\,\mathrm{d}\tau$ ($\hat{p}^{A_1} = \frac1h\sum_R\hat{R}$). If $f$ has no totally symmetric component, then $\hat{p}^{A_1}f = 0$ and the integral vanishes. $\square$

Theorem 11.4.2 then gives immediately:

- the overlap integral $S_{ij} = \int\psi_i^*\psi_j\,\mathrm{d}\tau$ can be nonzero only if $\psi_i$ and $\psi_j$ belong to the same irreducible representation;
- $\hat{H}$ is totally symmetric, so the Hamiltonian matrix element $H_{ij} = \int\psi_i^*\hat{H}\psi_j\,\mathrm{d}\tau$ can likewise be nonzero only if $\psi_i$ and $\psi_j$ belong to the same irreducible representation.

This is why the secular determinant factorizes by irreducible representation when SALCs are used as the basis (Examples 11.3.1 and 11.3.2). For multidimensional representations a stronger result holds: matrix elements between functions belonging to different components of the same irreducible representation also vanish, and those between functions of the same component are independent of the component, which is why the two $e$ blocks of $\ce{NH3}$ are identical.

### 11.4.5. Application 3: Spectroscopic Selection Rules

The intensity of an electric dipole transition is proportional to the squared modulus of the **transition dipole moment** $\boldsymbol{p}_{\mathrm{fi}} = \int\psi_{\mathrm{f}}^*\,\boldsymbol{p}\,\psi_{\mathrm{i}}\,\mathrm{d}\tau$ ([6.2.3](/6.2.3)), where the dipole moment operator $\boldsymbol{p} = \sum_k q_k\boldsymbol{r}_k$ is summed over all charged particles and its three components transform like $x$, $y$, and $z$. By Theorem 11.4.4, a necessary condition for a transition to be allowed is

$$
\Gamma_{\mathrm{f}} \otimes \Gamma_{x,y,z} \otimes \Gamma_{\mathrm{i}} \ni \text{totally symmetric representation},
$$

that is, $\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ contains the same irreducible representation as $x$, $y$, or $z$; whichever it contains gives the direction of polarization of the transition. This is the group-theoretical form of the **selection rules** of electronic spectroscopy.

**Example 11.4.5** Transitions from the $A_1$ ground state of a $C_{2\mathrm{v}}$ molecule. $A_1 \otimes B_1 = B_1 \ni x$: $A_1 \to B_1$ is allowed and polarized along $x$; $A_1 \to B_2$ is allowed and polarized along $y$; $A_1 \to A_1$ is allowed and polarized along $z$; $A_1 \otimes A_2 = A_2$ contains none of $x, y, z$, so $A_1 \to A_2$ is dipole forbidden.

:::

Vibrational transitions are decided on the same principle, except that the ground vibrational wavefunction is totally symmetric: infrared activity depends on whether the vibrational mode itself belongs to the same irreducible representation as $x, y$, or $z$, and Raman activity on whether it belongs to the same irreducible representation as a quadratic function (a polarizability component); see [6.2.16](/6.2.16). For applications to electronic spectroscopy see [6.2.17](/6.2.17).

## 11.5. Applications of Subgroups

The **direct product** of two **groups** is also useful. Let a group $G$ of order $h$ and a group $G'$ of order $h'$ have only the element $E$ in common, and let every element of $G$ commute with every element of $G'$. Then the pairwise products $RR'$ form a group $G'' = G \otimes G'$ of order $hh'$, called the direct product group, of which both $G$ and $G'$ are **subgroups** (for the general theory of direct products of groups see Section 2.8 of [1.3.2](/1.3.2)). The character of $RR'$ in the direct product group is the product of the characters of the two factors, $\chi(RR') = \chi(R)\chi(R')$, so the character tables of groups of higher order can be built from those of lower order.

**Example 11.5.1** $D_{3\mathrm{h}} = C_{3\mathrm{v}} \otimes C_{\mathrm{s}}$, where $C_{\mathrm{s}} = \{E, \sigma_{\mathrm{h}}\}$. $\sigma_{\mathrm{h}}$ commutes with every operation of $C_{3\mathrm{v}}$, and the products give $\sigma_{\mathrm{h}}C_3 = S_3$ and $\sigma_{\mathrm{h}}\sigma_{\mathrm{v}} = C_2$ (the product of two mutually perpendicular reflections is the twofold axis along their line of intersection), so $D_{3\mathrm{h}} = \{E, 2C_3, 3\sigma_{\mathrm{v}}, \sigma_{\mathrm{h}}, 2S_3, 3C_2\}$, of order $12$. For example, $z$ belongs to $A_1$ in $C_{3\mathrm{v}}$ and is antisymmetric under $\sigma_{\mathrm{h}}$ in $C_{\mathrm{s}}$ ($A''$); the product representation has characters $\chi(\sigma_{\mathrm{v}}) = 1$, $\chi(C_2) = \chi(\sigma_{\mathrm{h}})\chi(\sigma_{\mathrm{v}}) = -1$, and $\chi(\sigma_{\mathrm{h}}) = \chi(S_3) = -1$, which is exactly $A_2''$ of $D_{3\mathrm{h}}$ (by the Mulliken rules it is antisymmetric under the perpendicular $C_2$, hence the subscript $2$).

:::

Another use of subgroups is to simplify projection. Equation (11.4) sums over every operation, and projecting in a subgroup instead reduces the number of operations several-fold. Each irreducible representation of the larger group corresponds in the subgroup to a definite (generally reducible) representation; this is called correlation. For example, on descending from $C_{2\mathrm{v}}$ to its subgroup $C_2 = \{E, C_2\}$, $A_1, A_2 \to A$ and $B_1, B_2 \to B$.

**Example 11.5.2** Construct the SALCs of the H $1\mathrm{s}$ orbitals of $\ce{H2O}$ using the subgroup $C_2$. $A_1$ corresponds to $A$ of $C_2$, and $B_1$ to $B$:

$$
\hat{p}^{A}\phi_{1\mathrm{s}} = \tfrac12(E + C_2)\phi_{1\mathrm{s}} = \tfrac12(\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'}), \qquad
\hat{p}^{B}\phi_{1\mathrm{s}} = \tfrac12(E - C_2)\phi_{1\mathrm{s}} = \tfrac12(\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'}),
$$
the same as the result of Example 11.3.1 with half the work. When lowering the symmetry, one must check that representations of the larger group that become identical in the subgroup (such as $A_1$ and $A_2$, both of which become $A$) do not occur together in the basis under study; otherwise one has to return to the original group to distinguish them. Here the two H orbitals contain only $A_1 + B_1$, so we can safely work in $C_2$.

:::

## Summary

| Question | Tool | Formula |
|---|---|---|
| How are eigenfunctions classified? | Theorem 11.1.1 | dimension of the irreducible representation $=$ degeneracy required by symmetry |
| Which irreducible representations does a basis contain? | reduction formula (Theorem 11.2.1) | $a_l = \frac1h\sum_c g(c)\chi^{(l)}(c)^*\chi(c)$ |
| Characters of a reducible representation | shortcut (Section 11.2.2) | unmoved $+1$, sign change $-1$, moved $0$; $\chi_{3N} = N_{\text{unmoved}}\chi_{xyz}$ |
| Constructing SALCs | projection operator (Eq. (11.4)) | $\hat{p}^{(l)} = \frac{d_l}{h}\sum_R\chi^{(l)}(R)^*\hat{R}$, summed operation by operation |
| Symmetry of direct products | Theorem 11.4.1, Theorem 11.4.3 | $\chi_{\Gamma_i\Gamma_j} = \chi_i\chi_j$; $\chi_\pm = \frac12[\chi(R)^2 \pm \chi(R^2)]$ |
| Does an integral vanish? | Theorem 11.4.4 | the integrand must contain the totally symmetric representation |
| Selection rules | Section 11.4.5 | $\Gamma_{\mathrm{f}}\otimes\Gamma_{\mathrm{i}}$ contains the representation of $x, y$, or $z$ |

- Typical results: the valence orbitals of $\ce{H2O}$ give $3A_1 + 2B_1 + B_2$ and its vibrations $2A_1 + B_1$; the H $1\mathrm{s}$ orbitals of $\ce{NH3}$ give $A_1 + E$, with SALCs $s_1$ and $(s_2, s_3)$.
- Equivalent electrons: the symmetric direct product corresponds to singlets and the antisymmetric one to triplets ($\mathrm{p}^2$: $^1\mathrm{S}$, $^1\mathrm{D}$, $^3\mathrm{P}$; $\ce{O2}$: $^3\Sigma_{\mathrm{g}}^-$, $^1\Delta_{\mathrm{g}}$, $^1\Sigma_{\mathrm{g}}^+$).
- Subgroups: the characters of a direct product group are products of the characters of the factors; projecting in a subgroup reduces the work.

## Questions

1. Find the irreducible representations to which the $2\mathrm{p}_z$ orbitals (perpendicular to the molecular plane) of the three F atoms in planar $\ce{BF3}$ ($D_{3\mathrm{h}}$) belong. The relevant characters of $D_{3\mathrm{h}}$ are $A_2''$: $(1, 1, -1, -1, -1, 1)$ and $E''$: $(2, -1, 0, -2, 1, 0)$, with the classes in the order $E, 2C_3, 3C_2, \sigma_{\mathrm{h}}, 2S_3, 3\sigma_{\mathrm{v}}$.

   **Answer** $E$: $3$. $C_3$: all three orbitals are moved, $0$. $C_2$ (along one B–F bond): that F is not moved but its $\mathrm{p}_z$ changes sign, $-1$. $\sigma_{\mathrm{h}}$: all three change sign, $-3$. $S_3$: moved, $0$. $\sigma_{\mathrm{v}}$: one F is not moved and its $\mathrm{p}_z$ is unchanged, $+1$. So $\Gamma = (3, 0, -1, -3, 0, 1)$. $a_{A_2''} = \frac{1}{12}(3 + 0 + 3 + 3 + 0 + 3) = 1$, $a_{E''} = \frac{1}{12}(6 + 0 + 0 + 6 + 0 + 0) = 1$, and the rest vanish (check the dimensions: $1 + 2 = 3$). Hence $\Gamma = A_2'' + E''$. The $2\mathrm{p}_z$ orbital of B belongs to $A_2''$ (the same as $z$) and combines with the $a_2''$ combination of the F orbitals to form a delocalized π bond; the $e''$ combinations are nonbonding.

2. Use projection operators to find the SALCs of the $2\mathrm{p}_z$ orbitals of the two O atoms in $\ce{CO2}$ ($z$ is the molecular axis), and state which orbital of C each interacts with.

   **Answer** Only the inversion $i$ is needed: it interchanges the two O atoms and changes the sign of $\mathrm{p}_z$ ($i\,\mathrm{p}_z^{(1)} = -\mathrm{p}_z^{(2)}$). Projecting in the subgroup $C_{\mathrm{i}} = \{E, i\}$ gives $\hat{p}^{\mathrm{g}}\mathrm{p}_z^{(1)} = \frac12(\mathrm{p}_z^{(1)} - \mathrm{p}_z^{(2)})$ and $\hat{p}^{\mathrm{u}}\mathrm{p}_z^{(1)} = \frac12(\mathrm{p}_z^{(1)} + \mathrm{p}_z^{(2)})$. The first is $\sigma_{\mathrm{g}}^+$ (the combination in which both $\mathrm{p}_z$ orbitals point their positive lobes toward C) and interacts with the C $2\mathrm{s}$ orbital; the second is $\sigma_{\mathrm{u}}^+$ and interacts with the C $2\mathrm{p}_z$ orbital. (The $\mathrm{p}_z$ orbitals of both O atoms are taken along the same $+z$ direction.)

3. Use Eq. (11.2) to find the vibrational representation of $\ce{NH3}$, and state whether each vibrational mode is infrared active.

   **Answer** $E$: $4 \times 3 = 12$. $C_3$: only N stays put, $1 \times 0 = 0$. $\sigma_{\mathrm{v}}$: N and one H stay put, $2 \times 1 = 2$. So $\Gamma_{3N} = (12, 0, 2)$, which reduces as $a_{A_1} = \frac16(12 + 0 + 6) = 3$, $a_{A_2} = \frac16(12 - 6) = 1$, $a_E = \frac16(24) = 4$. Removing $\Gamma_{\text{trans}} = A_1 + E$ and $\Gamma_{\text{rot}} = A_2 + E$ gives $\Gamma_{\text{vib}} = 2A_1 + 2E$ ($2 + 4 = 6 = 3N - 6$ degrees of freedom). $A_1$ contains $z$ and $E$ contains $(x, y)$, so all four fundamentals (two $a_1$ and two $e$) are infrared active.

4. In $O_{\mathrm{h}}$, is the $t_{2\mathrm{g}} \to e_{\mathrm{g}}$ transition of the $d^1$ complex $[\ce{Ti(H2O)6}]^{3+}$ electric dipole allowed? Why is the absorption band nevertheless observed?

   **Answer** $T_{2\mathrm{g}} \otimes E_{\mathrm{g}}$ contains only g representations, while $(x, y, z)$ belongs to $T_{1\mathrm{u}}$, so the transition dipole moment vanishes and the transition is forbidden (Laporte forbidden: g↔g). The observed band is very weak (a molar absorption coefficient in the single digits, in units of $\mathrm{L\,mol^{-1}\,cm^{-1}}$) and arises from vibronic coupling: when a vibration of u symmetry such as $t_{1\mathrm{u}}$ or $t_{2\mathrm{u}}$ is excited at the same time, the direct product of the vibronic wavefunctions can contain $T_{1\mathrm{u}}$, and the transition becomes partially allowed ([6.2.17](/6.2.17)).

5. Show that if $\psi_i$ belongs to $A_2$ and $\psi_j$ to $A_1$ ($C_{3\mathrm{v}}$), then $\int\psi_i^*\hat{O}\psi_j\,\mathrm{d}\tau$ vanishes whether $\hat{O}$ is $\hat{H}$ or the $z$ component of the dipole operator, whereas it may be nonzero if $\hat{O}$ is $\hat{L}_z$ (which transforms like $R_z$).

   **Answer** The integrand belongs to $A_2 \otimes \Gamma_{\hat{O}} \otimes A_1 = A_2 \otimes \Gamma_{\hat{O}}$. Both $\hat{H}$ and $z$ belong to $A_1$, so the product is $A_2$ in either case, which does not contain the totally symmetric representation, and the integral vanishes (Theorem 11.4.4). $R_z$ belongs to $A_2$, and $A_2 \otimes A_2 = A_1$ contains the totally symmetric representation, so the integral may be nonzero. This is the group-theoretical statement that "the angular momentum operator can couple $A_1$ and $A_2$ states".
