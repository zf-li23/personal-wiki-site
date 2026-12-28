---
title: Group Theory and Character Tables
source_hash: e509294eeebb
---

Chapter [6.2.9](/6.2.9) describes molecular symmetry qualitatively: we list the symmetry operations and classify molecules by point group. To calculate with symmetry, we need to turn the symmetry operations into mathematical objects that can be multiplied and traced. This chapter shows that a point group forms a **group** under successive application of operations, represents symmetry operations by matrices, and reduces the infinitely many possible representations to a finite number of **irreducible representations**. The characters of all the irreducible representations of a point group, arranged in a character table, are the main tool by which chemists use group theory. The orthogonality theorems at the end determine the structure of character tables and also underlie the reduction formula and projection operators of [6.2.11](/6.2.11). The general theory of groups, conjugacy classes, representations, and characters is covered in the group theory ([1.3.2](/1.3.2)) and representation theory ([1.3.6](/1.3.6)) chapters of discrete mathematics; here we treat only the parts used in chemistry and make them concrete with molecular examples.

## 10.1. Point Groups and Group Operations

### 10.1.1. Multiplication of Symmetry Operations

Two symmetry operations of the same molecule can be applied one after the other, and the molecule still ends up coinciding with itself. We write "first $R$, then $S$" as the product $SR$ (the same order as in matrix multiplication and function composition: the right factor acts first). In computing products the symmetry elements stay fixed in space and do not move with the preceding operation.

Multiplication of symmetry operations is not necessarily commutative. If $RS = SR$ the two operations commute; otherwise they do not.

**Example 10.1.1** In $\ce{NH3}$ ($C_{3\mathrm{v}}$), $C_3^+$ and $\sigma_{\mathrm{v}}$ do not commute. Look down the positive $z$ axis (the $C_3$ axis) and label the three H atoms $\mathrm{H_A}$ (on the $x$ axis), $\mathrm{H_B}$, and $\mathrm{H_C}$ (counterclockwise at intervals of $120^\circ$). The three mirror planes $\sigma_{\mathrm{v}}$, $\sigma_{\mathrm{v}}'$, and $\sigma_{\mathrm{v}}''$ contain $\mathrm{H_A}$, $\mathrm{H_B}$, and $\mathrm{H_C}$, respectively (Figure 10.1.1, left). $C_3^+$ (a counterclockwise rotation by $120^\circ$) takes $\mathrm{A \to B \to C \to A}$; $\sigma_{\mathrm{v}}$ keeps A fixed and interchanges B and C. Therefore

- $C_3^+\sigma_{\mathrm{v}}$: $\mathrm{A \to A \to B}$, $\mathrm{B \to C \to A}$, $\mathrm{C \to B \to C}$, that is, C is fixed and A and B are interchanged, which is precisely $\sigma_{\mathrm{v}}''$;
- $\sigma_{\mathrm{v}}C_3^+$: $\mathrm{A \to B \to C}$, $\mathrm{B \to C \to B}$, $\mathrm{C \to A \to A}$, that is, B is fixed, which is $\sigma_{\mathrm{v}}'$.

Hence $C_3^+\sigma_{\mathrm{v}} = \sigma_{\mathrm{v}}'' \ne \sigma_{\mathrm{v}}' = \sigma_{\mathrm{v}}C_3^+$.

![Products of operations in $C_{3\mathrm{v}}$ (viewed down the $C_3$ axis). Left: positions of the three H atoms and the three mirror planes. Middle: a general point $P$ is first reflected by $\sigma_{\mathrm{v}}$ and then rotated by $C_3^+$; the result equals reflection in $\sigma_{\mathrm{v}}''$. Right: with the order reversed, the result equals reflection in $\sigma_{\mathrm{v}}'$.](./plots/c3v-products.py)

### 10.1.2. A Point Group Is a Group

The set of all symmetry operations of a molecule, under this multiplication, has the following properties:

- it contains the identity $E$, with $ER = RE = R$;
- closure: the product of two symmetry operations is again a symmetry operation of the molecule, $RS = T$ (for example $C_3^+\sigma_{\mathrm{v}} = \sigma_{\mathrm{v}}''$);
- associativity: $(RS)T = R(ST)$ (the operations are transformations of space, and composition of transformations is associative);
- every operation $R$ has an inverse $R^{-1}$ with $RR^{-1} = R^{-1}R = E$ (for example $C_3^+C_3^- = E$, and every reflection is its own inverse).

These are exactly the four axioms of a **group** ([Definition 2.2.1](/1.3.2#def-2.2.1)), so a point group is indeed a group, and the mathematical theory of groups applies directly to molecular symmetry. If any two elements of a group commute, it is an **abelian group** (for example $C_{2\mathrm{v}}$ and $C_n$); Example 10.1.1 shows that $C_{3\mathrm{v}}$ is not abelian. The order $h$ of a point group is the number of elements of the group.

**Definition 10.1.1 (Group Multiplication Table)** Arrange the results of all pairwise products of the elements of a group in a table, writing the product $SR$ in row $S$ and column $R$. This table is the **group multiplication table**; it specifies the structure of the group completely.

**Example 10.1.2** The multiplication table of $C_{3\mathrm{v}}$ ($h = 6$; the entry in row $S$ and column $R$ is $SR$, that is, first $R$, then $S$):

| $SR$ | $E$ | $C_3^+$ | $C_3^-$ | $\sigma_{\mathrm{v}}$ | $\sigma_{\mathrm{v}}'$ | $\sigma_{\mathrm{v}}''$ |
|---|---|---|---|---|---|---|
| $E$ | $E$ | $C_3^+$ | $C_3^-$ | $\sigma_{\mathrm{v}}$ | $\sigma_{\mathrm{v}}'$ | $\sigma_{\mathrm{v}}''$ |
| $C_3^+$ | $C_3^+$ | $C_3^-$ | $E$ | $\sigma_{\mathrm{v}}''$ | $\sigma_{\mathrm{v}}$ | $\sigma_{\mathrm{v}}'$ |
| $C_3^-$ | $C_3^-$ | $E$ | $C_3^+$ | $\sigma_{\mathrm{v}}'$ | $\sigma_{\mathrm{v}}''$ | $\sigma_{\mathrm{v}}$ |
| $\sigma_{\mathrm{v}}$ | $\sigma_{\mathrm{v}}$ | $\sigma_{\mathrm{v}}'$ | $\sigma_{\mathrm{v}}''$ | $E$ | $C_3^+$ | $C_3^-$ |
| $\sigma_{\mathrm{v}}'$ | $\sigma_{\mathrm{v}}'$ | $\sigma_{\mathrm{v}}''$ | $\sigma_{\mathrm{v}}$ | $C_3^-$ | $E$ | $C_3^+$ |
| $\sigma_{\mathrm{v}}''$ | $\sigma_{\mathrm{v}}''$ | $\sigma_{\mathrm{v}}$ | $\sigma_{\mathrm{v}}'$ | $C_3^+$ | $C_3^-$ | $E$ |

The table is not symmetric about its diagonal, reflecting noncommutativity. Every row and every column lists each of the six elements exactly once (the rearrangement theorem: if $SR = SR'$, multiplying on the left by $S^{-1}$ gives $R = R'$). Products of three or more operations need no further table: by associativity they follow from successive lookups of pairwise products.

:::

$C_{3\mathrm{v}}$ is isomorphic to the permutation group $S_3$ of three objects (each operation corresponds to a permutation of the three H atoms), so its structure is exactly that of $S_3$ in [Example 6.4.1](/1.3.6#ex-6.4.1) of representation theory.

### 10.1.3. Conjugacy Classes

**Definition 10.1.2 (Class)** If there is an operation $S$ in a point group such that $R' = S^{-1}RS$, then $R$ and $R'$ are conjugate. Conjugacy is an equivalence relation, and it partitions the point group into disjoint **conjugacy classes**, called simply "classes" in chemistry.

$S^{-1}RS$ has the same form as a similarity transformation of matrices: it is the same kind of operation "viewed from a different angle". About classes:

- different classes have no element in common (conjugacy is an equivalence relation and therefore transitive);
- an element that commutes with every element of the group forms a class by itself, for example $E$: if $RS = SR$ for all $S$, then $S^{-1}RS = R$. Hence every element of an abelian group forms its own class;
- whether two operations are in the same class depends on the point group. In $C_{3\mathrm{v}}$, $\sigma_{\mathrm{v}}^{-1}C_3^+\sigma_{\mathrm{v}} = C_3^-$ (from the multiplication table, $\sigma_{\mathrm{v}}C_3^+ = \sigma_{\mathrm{v}}'$ and $\sigma_{\mathrm{v}}'\sigma_{\mathrm{v}} = C_3^-$), so $C_3^+$ and $C_3^-$ are in the same class. The group $C_3$ has no $\sigma_{\mathrm{v}}$, and there the two form separate classes.

The six operations of $C_{3\mathrm{v}}$ fall into three classes, $\{E\}$, $\{C_3^+, C_3^-\}$, and $\{\sigma_{\mathrm{v}}, \sigma_{\mathrm{v}}', \sigma_{\mathrm{v}}''\}$, abbreviated $E$, $2C_3$, and $3\sigma_{\mathrm{v}}$. The number of elements in class $c$ is denoted $g(c)$, with $\sum_c g(c) = h$. Geometrically, operations in one class are "equivalent" operations transformed into one another by other operations of the group: $C_3$ interconverts the three $\sigma_{\mathrm{v}}$, and a mirror plane interconverts rotation by $+120^\circ$ and by $-120^\circ$.

## 10.2. Matrix Representations of Point Groups

### 10.2.1. Coordinates as a Basis

The multiplication table is only an abstract summary. To compute quantitatively we represent symmetry operations by matrices. An operation $R$ takes a point $(x, y, z)$ to $(x', y', z')$, and the two are linearly related:

$$
\begin{bmatrix} x' \\ y' \\ z' \end{bmatrix} = D(R)\begin{bmatrix} x \\ y \\ z \end{bmatrix}.
$$

For example, for a counterclockwise rotation by $\theta$ about the $z$ axis, the three unit vectors become $(\cos\theta, \sin\theta, 0)$, $(-\sin\theta, \cos\theta, 0)$, and $(0, 0, 1)$, which are the three columns of the matrix:

$$
D(C_\theta) = \begin{bmatrix} \cos\theta & -\sin\theta & 0 \\ \sin\theta & \cos\theta & 0 \\ 0 & 0 & 1 \end{bmatrix}.
$$

**Example 10.2.1** With the orientation of Example 10.1.1, the matrices of the six operations of $C_{3\mathrm{v}}$ in the coordinates $(x, y, z)$ are as follows (the $z$ component never changes, so only the upper-left $2 \times 2$ block is written; the lower-right element is $1$):

$$
\begin{aligned}
&E\colon \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}, \quad
C_3^+\colon \begin{bmatrix} -\frac12 & -\frac{\sqrt3}{2} \\ \frac{\sqrt3}{2} & -\frac12 \end{bmatrix}, \quad
C_3^-\colon \begin{bmatrix} -\frac12 & \frac{\sqrt3}{2} \\ -\frac{\sqrt3}{2} & -\frac12 \end{bmatrix}, \\
&\sigma_{\mathrm{v}}\colon \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}, \quad
\sigma_{\mathrm{v}}'\colon \begin{bmatrix} -\frac12 & -\frac{\sqrt3}{2} \\ -\frac{\sqrt3}{2} & \frac12 \end{bmatrix}, \quad
\sigma_{\mathrm{v}}''\colon \begin{bmatrix} -\frac12 & \frac{\sqrt3}{2} \\ \frac{\sqrt3}{2} & \frac12 \end{bmatrix}.
\end{aligned}
$$

(The matrix of a reflection in a vertical plane at angle $\varphi$ to the $x$ axis is $\begin{bmatrix} \cos2\varphi & \sin2\varphi \\ \sin2\varphi & -\cos2\varphi \end{bmatrix}$; $\sigma_{\mathrm{v}}'$ and $\sigma_{\mathrm{v}}''$ correspond to $\varphi = 120^\circ, 240^\circ$.) Matrix multiplication corresponds one-to-one with multiplication of operations; for instance, one can verify that $D(C_3^+)D(\sigma_{\mathrm{v}}) = D(\sigma_{\mathrm{v}}'')$, in agreement with the multiplication table.

:::

### 10.2.2. Representations and Bases

**Definition 10.2.1 (Matrix Representation of a Point Group)** Assign to each operation $R$ of a point group a $d \times d$ matrix $D(R)$ such that multiplication is preserved: $D(R)D(S) = D(RS)$. Such a set of matrices is a $d$-dimensional matrix **representation** of the point group, denoted $\Gamma$ or $\Gamma^{(d)}$.

A representation is a homomorphism from the point group to a matrix group and need not be one-to-one: assigning the number $1$ to every operation is also a (one-dimensional) representation. $D(E)$ is always the identity matrix.

To construct a representation, we first choose a set of functions $(f_1, \dots, f_d)$ as its **basis** and see how the symmetry operations turn them into linear combinations of one another:

$$
\hat{R}f_j = \sum_{i=1}^{d} f_i\,D_{ij}(R), \qquad\text{that is,}\qquad \hat{R}(f_1, \dots, f_d) = (f_1, \dots, f_d)\,D(R).
$$

With this convention (column $j$ holds the expansion coefficients of the image of $f_j$), $D(R)D(S) = D(RS)$. Writing the coefficients by rows instead gives the transposed matrices and reverses the order of multiplication, a common mistake for beginners.

The basis can be chosen arbitrarily: the coordinates $(x, y, z)$, a set of atomic orbitals, the displacement coordinates on the atoms, and so on. Each choice gives a representation, so a point group has infinitely many representations.

**Example 10.2.2** Take the four s orbitals $(s_{\mathrm{N}}, s_{\mathrm{A}}, s_{\mathrm{B}}, s_{\mathrm{C}})$ of $\ce{NH3}$ as a basis. A symmetry operation merely permutes them: for instance $\sigma_{\mathrm{v}}$ keeps $s_{\mathrm{N}}$ and $s_{\mathrm{A}}$ fixed and interchanges $s_{\mathrm{B}}$ and $s_{\mathrm{C}}$, while $C_3^+$ takes $s_{\mathrm{A}} \to s_{\mathrm{B}} \to s_{\mathrm{C}} \to s_{\mathrm{A}}$:

$$
D(\sigma_{\mathrm{v}}) = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \qquad
D(C_3^+) = \begin{bmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \end{bmatrix}.
$$

(The second column of $D(C_3^+)$ says that $\hat{C}_3^+s_{\mathrm{A}} = s_{\mathrm{B}}$.) All six matrices have the block-diagonal form "a $1 \times 1$ block plus a $3 \times 3$ block": $s_{\mathrm{N}}$ always maps only into itself, and the three H orbitals transform only among themselves.

:::

### 10.2.3. Reduction of Representations

The four-dimensional basis of Example 10.2.2 falls into two sets, $(s_{\mathrm{N}})$ and $(s_{\mathrm{A}}, s_{\mathrm{B}}, s_{\mathrm{C}})$, and the two diagonal blocks of each matrix form representations with these as bases. We write

$$
\Gamma^{(4)} = \Gamma^{(1)} \oplus \Gamma^{(3)},
$$

called the direct sum of the two representations. A direct sum assembles matrices of low-dimensional representations along the diagonal into matrices of a higher-dimensional one; it is not matrix addition. Decomposing a representation into a direct sum of lower-dimensional ones is called reducing the representation.

$\Gamma^{(3)}$ can be decomposed further. Use instead the following linear combinations of H orbitals as a basis:

$$
s_1 = s_{\mathrm{A}} + s_{\mathrm{B}} + s_{\mathrm{C}}, \qquad s_2 = 2s_{\mathrm{A}} - s_{\mathrm{B}} - s_{\mathrm{C}}, \qquad s_3 = s_{\mathrm{B}} - s_{\mathrm{C}}.
$$

If the new basis is $(f_1', \dots, f_d') = (f_1, \dots, f_d)\,T$ (the columns of $T$ are the expansion coefficients of the new basis functions), then $\hat{R}(f') = (f)D(R)T = (f')\,T^{-1}D(R)T$, so the new matrices are

$$
D'(R) = T^{-1}D(R)\,T,
$$

a similarity transformation of the old ones: the two sets are **similar matrices**. A direct calculation shows that $s_1$ is unchanged by all operations; $\sigma_{\mathrm{v}}$ takes $s_2 \to s_2$ and $s_3 \to -s_3$; and $C_3^+$ takes $s_2 \to 2s_{\mathrm{B}} - s_{\mathrm{C}} - s_{\mathrm{A}} = -\frac12 s_2 + \frac32 s_3$ and $s_3 \to s_{\mathrm{C}} - s_{\mathrm{A}} = -\frac12 s_2 - \frac12 s_3$. So in the basis $(s_{\mathrm{N}}, s_1, s_2, s_3)$ every matrix has the block-diagonal form "$1 + 1 + 2$":

$$
\Gamma^{(4)} = \Gamma^{(1)} \oplus \Gamma^{(1)} \oplus \Gamma^{(2)},
$$

where the two one-dimensional representations have bases $s_{\mathrm{N}}$ and $s_1$, and the two-dimensional one has basis $(s_2, s_3)$. If $s_2$ and $s_3$ are normalized (neglecting overlap among the H orbitals, $\hat{s}_2 = s_2/\sqrt6$ and $\hat{s}_3 = s_3/\sqrt2$), the two-dimensional blocks become exactly the $(x, y)$ matrices of Example 10.2.1: $(\hat{s}_2, \hat{s}_3)$ and $(x, y)$ transform in precisely the same way.

The two-dimensional representation $\Gamma^{(2)}$ cannot be reduced further. If a single similarity transformation could diagonalize all six matrices simultaneously, the diagonal matrices would commute pairwise, contradicting $D(C_3^+)D(\sigma_{\mathrm{v}}) = D(\sigma_{\mathrm{v}}'') \ne D(\sigma_{\mathrm{v}}') = D(\sigma_{\mathrm{v}})D(C_3^+)$. Hence $\Gamma^{(2)}$ is an **irreducible representation** of $C_{3\mathrm{v}}$, whereas $\Gamma^{(3)}$ and $\Gamma^{(4)}$ are **reducible representations**; every one-dimensional representation is irreducible. For a finite group, every representation is equivalent to a direct sum of irreducible representations (Maschke's theorem, [Theorem 6.1.1](/1.3.6#thm-6.1.1)), so irreducible representations are the basic units for studying point groups.

### 10.2.4. Characters

Irreducible representations of dimension two or higher can still be transformed by similarity into infinitely many different sets of matrices. To capture only the information independent of the choice of basis, we characterize an operation by the **trace** of its matrix.

The **character** of operation $R$ in representation $\Gamma$ is

$$
\chi_\Gamma(R) = \operatorname{tr} D_\Gamma(R) = \sum_i D_{ii}(R).
$$

Characters have three basic properties:

- a similarity transformation does not change the trace, $\operatorname{tr}(T^{-1}DT) = \operatorname{tr}(TT^{-1}D) = \operatorname{tr}D$, so equivalent representations have identical characters;
- operations in the same class have equal characters: if $R' = S^{-1}RS$, then $D(R') = D(S)^{-1}D(R)D(S)$;
- $\chi(E) = d$: the identity operation corresponds to the identity matrix, so the dimension of a representation can be read directly from $\chi(E)$.

For the four-dimensional representation of Example 10.2.2, for instance, $\chi(E) = 4$, $\chi(C_3^\pm) = 1$ (only $s_{\mathrm{N}}$ stays put), and $\chi(\sigma_{\mathrm{v}}) = 2$ ($s_{\mathrm{N}}$ and $s_{\mathrm{A}}$ stay put), the same for all three mirror planes. The characters of its three irreducible constituents add up to exactly $(4, 1, 2)$: $(1,1,1) + (1,1,1) + (2,-1,0)$.

## 10.3. Character Tables

### 10.3.1. Structure of a Character Table

The orthogonality theorems (Section 10.4) guarantee that, as far as characters are concerned, a finite point group has only finitely many distinct irreducible representations, as many as there are classes. Listing them in one table characterizes the symmetry of the point group completely.

**Definition 10.3.1 (Character Table)** The table of characters of all (inequivalent) irreducible representations of a point group for each class of operations is the **character table** of the point group.

Each irreducible representation is called a *symmetry species*: two sets of basis functions that belong to the same irreducible representation are said to have the same symmetry (to be symmetry-adapted to each other). For instance, in Example 10.2.2 $s_{\mathrm{N}}$ and $s_1$ belong to the same one-dimensional representation and have matching symmetry.

The character table of $C_{3\mathrm{v}}$:

| $C_{3\mathrm{v}}$ | $E$ | $2C_3$ | $3\sigma_{\mathrm{v}}$ | Linear functions, rotations | Quadratic functions |
|---|---|---|---|---|---|
| $A_1$ | $1$ | $1$ | $1$ | $z$ | $x^2+y^2$, $z^2$ |
| $A_2$ | $1$ | $1$ | $-1$ | $R_z$ | |
| $E$ | $2$ | $-1$ | $0$ | $(x, y)$, $(R_x, R_y)$ | $(x^2-y^2, xy)$, $(xz, yz)$ |

The parts of the table are:

- top left: the point group symbol; first row: the operations listed by class, the preceding number being the number $g(c)$ of elements in the class, whose sum is the order $h = 1 + 2 + 3 = 6$ (the order is the number of operations, not the number of classes);
- first column: the Mulliken symbols of the irreducible representations (Definition 10.3.2);
- body: the characters. The first row is always the totally symmetric representation, all $1$;
- next-to-last column: the irreducible representations to which $x, y, z$ and the rotations $R_x, R_y, R_z$ about the three axes belong; parentheses indicate that several functions together form a basis of a multidimensional representation;
- last column: the irreducible representations to which quadratic functions such as $x^2$ and $xy$ (or combinations of them) belong.

The last two columns are the ones used most in applications:

| Basis function | Corresponding physical object | Use |
|---|---|---|
| $x, y, z$ | p orbitals of the central atom; electric dipole operator; translation | constructing molecular orbitals; selection rules for electronic and infrared transitions; removing translations from the degrees of freedom |
| $R_x, R_y, R_z$ | rotations about the three axes; angular momentum components | removing rotations from the degrees of freedom; deciding whether spin–orbit coupling can mix singlet and triplet states |
| $x^2, xy, \dots$ | d orbitals of the central atom; components of the **polarizability** tensor | ligand field splitting; Raman selection rules |

Judging the symmetry of p orbitals from $x, y, z$ presupposes that the atom lies at the common point of all symmetry elements (a central atom), so that $\mathrm{p}_x = xf(r)$ and the like transform in the same way as $x$. This lookup is not valid for off-center atoms (such as the H atoms in $\ce{NH3}$).

### 10.3.2. Mulliken Symbols

**Definition 10.3.2 (Mulliken Symbols)** Chemists label irreducible representations with **Mulliken symbols**:

- dimension: one-dimensional representations are denoted $A$ or $B$, two-dimensional ones $E$, and three-dimensional ones $T$ (four-dimensional $G$ and five-dimensional $H$ occur only in the icosahedral groups);
- among one-dimensional representations, those symmetric under the principal $C_n$ ($\chi(C_n) = 1$) are denoted $A$, and antisymmetric ones ($\chi(C_n) = -1$) $B$;
- subscript $1$ indicates symmetry, and $2$ antisymmetry, with respect to a $C_2$ perpendicular to the principal axis (or, in its absence, to $\sigma_{\mathrm{v}}$);
- a superscript $'$ indicates symmetry, and $''$ antisymmetry, with respect to $\sigma_{\mathrm{h}}$;
- a subscript $\mathrm{g}$ (gerade, German for "even") indicates symmetry, and $\mathrm{u}$ (ungerade, "odd") antisymmetry, with respect to inversion $i$.

There are also rules for numerical subscripts of two- and three-dimensional representations, but in practice they merely serve as labels distinguishing different representations. Uppercase Mulliken symbols denote states of the whole molecule (for example the ground state $^1A_1$ of $\ce{H2O}$), and lowercase ones denote one-electron molecular orbitals and vibrational modes (for example the $e_{1\mathrm{g}}$ orbital of benzene or the $b_1$ vibration of $\ce{H2O}$).

Linear molecules ($C_{\infty\mathrm{v}}$, $D_{\infty\mathrm{h}}$) retain Greek letters: $\Sigma^+$, $\Sigma^-$, $\Pi$, $\Delta$, …, corresponding to the angular momentum component about the molecular axis $\Lambda = 0, 0, 1, 2$, consistent with the notation for molecular orbitals and term symbols of diatomic molecules ([6.2.8](/6.2.8)).

### 10.3.3. Common Character Tables

The following tables are used repeatedly in later chapters ($\ce{H2O}$, $\ce{NH3}$, $\ce{CH4}$, octahedral complexes).

$C_{2\mathrm{v}}$ ($h = 4$; abelian, so each of the four operations forms its own class):

| $C_{2\mathrm{v}}$ | $E$ | $C_2$ | $\sigma_{\mathrm{v}}(xz)$ | $\sigma_{\mathrm{v}}'(yz)$ | | |
|---|---|---|---|---|---|---|
| $A_1$ | $1$ | $1$ | $1$ | $1$ | $z$ | $x^2$, $y^2$, $z^2$ |
| $A_2$ | $1$ | $1$ | $-1$ | $-1$ | $R_z$ | $xy$ |
| $B_1$ | $1$ | $-1$ | $1$ | $-1$ | $x$, $R_y$ | $xz$ |
| $B_2$ | $1$ | $-1$ | $-1$ | $1$ | $y$, $R_x$ | $yz$ |

The distinction between $B_1$ and $B_2$ depends on which mirror plane is called $xz$. This course follows the convention of textbooks such as Cotton's and places a planar $C_{2\mathrm{v}}$ molecule in the $xz$ plane. IUPAC (Mulliken) recommends placing it in the $yz$ plane, in which case $B_1$ and $B_2$ are interchanged. Check the coordinate convention when reading the literature.

$T_{\mathrm{d}}$ ($h = 24$):

| $T_{\mathrm{d}}$ | $E$ | $8C_3$ | $3C_2$ | $6S_4$ | $6\sigma_{\mathrm{d}}$ | | |
|---|---|---|---|---|---|---|---|
| $A_1$ | $1$ | $1$ | $1$ | $1$ | $1$ | | $x^2+y^2+z^2$ |
| $A_2$ | $1$ | $1$ | $1$ | $-1$ | $-1$ | | |
| $E$ | $2$ | $-1$ | $2$ | $0$ | $0$ | | $(2z^2-x^2-y^2, x^2-y^2)$ |
| $T_1$ | $3$ | $0$ | $-1$ | $1$ | $-1$ | $(R_x, R_y, R_z)$ | |
| $T_2$ | $3$ | $0$ | $-1$ | $-1$ | $1$ | $(x, y, z)$ | $(xy, xz, yz)$ |

$O_{\mathrm{h}}$ ($h = 48$; $3C_2$ denotes $C_4^2$, and $6C_2$ the twofold axes through midpoints of edges):

| $O_{\mathrm{h}}$ | $E$ | $8C_3$ | $6C_2$ | $6C_4$ | $3C_2$ | $i$ | $6S_4$ | $8S_6$ | $3\sigma_{\mathrm{h}}$ | $6\sigma_{\mathrm{d}}$ | |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $A_{1\mathrm{g}}$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ | $x^2+y^2+z^2$ |
| $A_{2\mathrm{g}}$ | $1$ | $1$ | $-1$ | $-1$ | $1$ | $1$ | $-1$ | $1$ | $1$ | $-1$ | |
| $E_{\mathrm{g}}$ | $2$ | $-1$ | $0$ | $0$ | $2$ | $2$ | $0$ | $-1$ | $2$ | $0$ | $(2z^2-x^2-y^2, x^2-y^2)$ |
| $T_{1\mathrm{g}}$ | $3$ | $0$ | $-1$ | $1$ | $-1$ | $3$ | $1$ | $0$ | $-1$ | $-1$ | $(R_x, R_y, R_z)$ |
| $T_{2\mathrm{g}}$ | $3$ | $0$ | $1$ | $-1$ | $-1$ | $3$ | $-1$ | $0$ | $-1$ | $1$ | $(xy, xz, yz)$ |
| $A_{1\mathrm{u}}$ | $1$ | $1$ | $1$ | $1$ | $1$ | $-1$ | $-1$ | $-1$ | $-1$ | $-1$ | |
| $A_{2\mathrm{u}}$ | $1$ | $1$ | $-1$ | $-1$ | $1$ | $-1$ | $1$ | $-1$ | $-1$ | $1$ | |
| $E_{\mathrm{u}}$ | $2$ | $-1$ | $0$ | $0$ | $2$ | $-2$ | $0$ | $1$ | $-2$ | $0$ | |
| $T_{1\mathrm{u}}$ | $3$ | $0$ | $-1$ | $1$ | $-1$ | $-3$ | $-1$ | $0$ | $1$ | $1$ | $(x, y, z)$ |
| $T_{2\mathrm{u}}$ | $3$ | $0$ | $1$ | $-1$ | $-1$ | $-3$ | $1$ | $0$ | $1$ | $-1$ | |

In $O_{\mathrm{h}}$ the d orbitals divide into two sets, $e_{\mathrm{g}}$ ($\mathrm{d}_{z^2}$, $\mathrm{d}_{x^2-y^2}$) and $t_{2\mathrm{g}}$ ($\mathrm{d}_{xy}$, $\mathrm{d}_{xz}$, $\mathrm{d}_{yz}$). This is the symmetry basis of d-orbital splitting in the **crystal field theory** of octahedral complexes ([6.2.13](/6.2.13)). In $T_{\mathrm{d}}$ the d orbitals divide into $e$ and $t_2$, with no g/u distinction.

## 10.4. Orthogonality Theorems

How is a character table constructed? How is the representation given by an arbitrary basis decomposed into irreducible representations? How do we build combinations of basis functions that belong to a particular irreducible representation? All three questions are answered by the orthogonality relations among the matrix elements of irreducible representations.

### 10.4.1. The Great Orthogonality Theorem

Below we may always assume that the representation matrices are unitary (for a finite group, every representation is equivalent to a unitary one, and this holds automatically when the basis functions are orthonormal), so that $D(R^{-1}) = D(R)^{-1} = D(R)^\dagger$.

**Theorem 10.4.1 (Great Orthogonality Theorem)** Let two irreducible representations $\Gamma^{(l)}$ and $\Gamma^{(l')}$ of a point group of order $h$ have dimensions $d_l$ and $d_{l'}$ and unitary matrices (take $l \ne l'$ for inequivalent representations, and the same set of matrices for equivalent ones). Then

$$
\sum_R D^{(l)}_{ij}(R)^*\,D^{(l')}_{i'j'}(R) = \frac{h}{d_l}\,\delta_{ll'}\,\delta_{ii'}\,\delta_{jj'}. \tag{10.1}
$$

Here $l$ is only a label of the irreducible representation, not its dimension.

**Proof** Take any $d_l \times d_{l'}$ matrix $X$ and let $M = \sum_R D^{(l)}(R^{-1})\,X\,D^{(l')}(R)$. For any operation $S$,

$$
D^{(l)}(S^{-1})\,M\,D^{(l')}(S) = \sum_R D^{(l)}\big((RS)^{-1}\big)\,X\,D^{(l')}(RS) = M,
$$
where we use the fact that $RS$ runs over the whole group as $R$ does (the rearrangement theorem). Hence $M D^{(l')}(S) = D^{(l)}(S) M$ for all $S$. By **Schur's lemma** ([Theorem 6.4.1](/1.3.6#thm-6.4.1)), $M = O$ if $l \ne l'$, and $M = \lambda I$ if $l = l'$. Let $X$ have a single element $1$ at position $(j, j')$, read off the $(i, i')$ element of $M$, and use $D(R^{-1})_{ij} = D_{ji}(R)^*$ to obtain $\sum_R D^{(l)}_{ji}(R)^* D^{(l')}_{j'i'}(R) = \lambda\,\delta_{ll'}\delta_{ii'}$. To find $\lambda$, set $i = i'$ and take the trace over $i$: $\sum_i M_{ii} = \sum_R \operatorname{tr}\big(D(R^{-1})XD(R)\big) = h\operatorname{tr}X = h\,\delta_{jj'}$, while the left side is $d_l\lambda$, so $\lambda = \frac{h}{d_l}\delta_{jj'}$. Renaming the indices gives Eq. (10.1). $\square$

Geometrically, arrange the matrix elements at a given position of one irreducible representation over the operations into an $h$-dimensional vector $\big(D^{(l)}_{ij}(R_1), D^{(l)}_{ij}(R_2), \dots\big)$. The vectors obtained from all irreducible representations and all positions are mutually orthogonal, each with squared length $h/d_l$.

**Example 10.4.1** In $C_{3\mathrm{v}}$, ordering the operations as $E, C_3^+, C_3^-, \sigma_{\mathrm{v}}, \sigma_{\mathrm{v}}', \sigma_{\mathrm{v}}''$, $A_1$ gives the vector $(1, 1, 1, 1, 1, 1)$, and the $(1,1)$ element of the two-dimensional representation $E$ (the $(x, y)$ block of Example 10.2.1) gives $\big(1, -\frac12, -\frac12, 1, -\frac12, -\frac12\big)$. The first has squared length $6 = h/1$, the second $1 + 4 \times \frac14 + 1 = 3 = h/2$, and their inner product is $0$.

### 10.4.2. The Little Orthogonality Theorem

The great orthogonality theorem requires the matrix elements and is inconvenient to use. Setting $i = j$ and $i' = j'$ in Eq. (10.1) and summing over $i$ and $i'$ gives a version involving only characters.

**Theorem 10.4.2 (Little Orthogonality Theorem)** The characters of the irreducible representations of a point group satisfy

$$
\sum_R \chi^{(l)}(R)^*\,\chi^{(l')}(R) = h\,\delta_{ll'}. \tag{10.2}
$$

Since operations in the same class have equal characters, the sum can also be taken over classes:

$$
\sum_c g(c)\,\chi^{(l)}(c)^*\,\chi^{(l')}(c) = h\,\delta_{ll'}. \tag{10.3}
$$

This is the same as the orthogonality relation of characters in [Theorem 6.4.2](/1.3.6#thm-6.4.2) of representation theory. For example, for $A_1$ and $A_2$ of $C_{3\mathrm{v}}$: $1 \cdot 1 + 2 \cdot 1 \cdot 1 + 3 \cdot 1 \cdot (-1) = 0$; for $E$ with itself: $1 \cdot 4 + 2 \cdot 1 + 3 \cdot 0 = 6$.

### 10.4.3. Structure of the Character Table

**Corollary 10.4.1** For a finite point group:

1. the number of irreducible representations equals the number of classes;
2. the sum of the squares of the dimensions of all irreducible representations equals the order: $\sum_l d_l^2 = h$;
3. the characters of each irreducible representation satisfy $\sum_c g(c)\lvert\chi^{(l)}(c)\rvert^2 = h$, and those of different irreducible representations are orthogonal in the sense of Eq. (10.3).

**Proof** (of the inequalities) Let $\nu^{(l)}_c = \sqrt{g(c)}\,\chi^{(l)}(c)$. Equation (10.3) says that the vectors $\boldsymbol{\nu}^{(l)}$ are mutually orthogonal, and the space containing them has dimension equal to the number of classes, so the number of irreducible representations does not exceed the number of classes. Likewise, Eq. (10.1) provides $\sum_l d_l^2$ mutually orthogonal $h$-dimensional vectors, so $\sum_l d_l^2 \le h$. In fact equality holds in both; see [Theorem 6.4.3](/1.3.6#thm-6.4.3) of representation theory for the proof. $\square$

With these conditions and a few easily written irreducible representations, the whole character table can be constructed.

**Example 10.4.2** Construct the character table of $C_{3\mathrm{v}}$. $C_{3\mathrm{v}}$ has three classes and hence three irreducible representations, and $d_1^2 + d_2^2 + d_3^2 = 6$ has only one set of positive integer solutions, $1, 1, 2$. The totally symmetric representation is $A_1 = (1, 1, 1)$. The characters of the other one-dimensional representation are the matrices themselves and must obey the multiplication table: $\sigma_{\mathrm{v}}^2 = E$ gives $\chi(\sigma_{\mathrm{v}}) = \pm1$; $C_3^+$ and $C_3^-$ are in the same class and are mutually inverse, so $\chi(C_3^+) = \chi(C_3^-) = \chi(C_3^+)^{-1}$, and with $C_3^3 = E$ this gives $\chi(C_3) = 1$. Orthogonality with $A_1$ then requires $\chi(\sigma_{\mathrm{v}}) = -1$, that is, $A_2 = (1, 1, -1)$. The two-dimensional representation $E = (2, a, b)$ is orthogonal to $A_1$ and $A_2$: $2 + 2a + 3b = 0$ and $2 + 2a - 3b = 0$, giving $a = -1$ and $b = 0$. This is the table of Section 10.3.1.

:::

One need not master the construction of character tables for general point groups, since they can be looked up. What matters is that the same orthogonality relations give the reduction formula and the projection operators of [6.2.11](/6.2.11).

## Summary

- A point group satisfies the four group axioms under successive application (Section 10.1.2). Multiplication is in general noncommutative (Example 10.1.1); the group multiplication table (Definition 10.1.1) specifies the group structure, and mutually conjugate operations form classes (Definition 10.1.2).
- Choosing a basis gives a matrix representation (Definition 10.2.1), with the convention $\hat{R}f_j = \sum_i f_i D_{ij}(R)$; a change of basis is a similarity transformation $D' = T^{-1}DT$. A representation can be reduced to a direct sum of irreducible representations, for example the four s orbitals of $\ce{NH3}$: $\Gamma^{(4)} = 2A_1 \oplus E$.
- The character $\chi(R) = \operatorname{tr}D(R)$ does not depend on the basis, is equal within a class, and $\chi(E)$ equals the dimension.
- In a character table (Definition 10.3.1) the rows are irreducible representations (Mulliken symbols, Definition 10.3.2) and the columns are classes; the two columns on the right give the symmetry of $x, y, z$, $R_x, R_y, R_z$, and the quadratic functions.
- Orthogonality theorems:

  | Theorem | Formula | Consequence |
  |---|---|---|
  | Great orthogonality theorem 10.4.1 | $\sum_R D^{(l)}_{ij}(R)^* D^{(l')}_{i'j'}(R) = \frac{h}{d_l}\delta_{ll'}\delta_{ii'}\delta_{jj'}$ | $\sum_l d_l^2 = h$ |
  | Little orthogonality theorem 10.4.2 | $\sum_c g(c)\chi^{(l)}(c)^*\chi^{(l')}(c) = h\delta_{ll'}$ | number of irreducible representations $=$ number of classes |

## Questions

1. Write the multiplication table of $C_{2\mathrm{v}}$, show that it is abelian, and verify that its character table satisfies Corollary 10.4.1.

   **Answer** Take $E$, $C_2$, $\sigma_{\mathrm{v}}(xz)$, $\sigma_{\mathrm{v}}'(yz)$. Every element is its own inverse; $C_2\sigma_{\mathrm{v}} = \sigma_{\mathrm{v}}\,C_2 = \sigma_{\mathrm{v}}'$, $C_2\sigma_{\mathrm{v}}' = \sigma_{\mathrm{v}}'C_2 = \sigma_{\mathrm{v}}$, and $\sigma_{\mathrm{v}}\sigma_{\mathrm{v}}' = \sigma_{\mathrm{v}}'\sigma_{\mathrm{v}} = C_2$ (the product of two mutually perpendicular reflections is the $C_2$ about their line of intersection). The table is symmetric, so the group is abelian. Each of the four elements forms its own class, so there are four irreducible representations, and $1^2 \times 4 = 4 = h$ shows that all are one-dimensional. The inner product of any two rows of characters vanishes, for example $B_1 \cdot B_2 = 1 - 1 - 1 + 1 = 0$.

2. In the group $D_3$ ($E$, $2C_3$, $3C_2$), do the three $C_2$ perpendicular to the principal axis belong to the same class? What about $C_3^+$ and $C_3^-$? Hence write the character table of $D_3$.

   **Answer** $C_3$ interconverts the three $C_2$ axes, so the three $C_2$ are in one class. A $180^\circ$ rotation about any $C_2$ axis reverses the principal axis and turns $C_3^+$ into $C_3^-$, so these two are also in one class. $D_3$ therefore has three classes as well and is isomorphic to $C_{3\mathrm{v}}$ (the three $C_2$ correspond to the three $\sigma_{\mathrm{v}}$), with the same character table: $A_1 = (1, 1, 1)$, $A_2 = (1, 1, -1)$, $E = (2, -1, 0)$. The difference lies in the two columns on the right: in $D_3$ both $z$ and $R_z$ belong to $A_2$, and both $(x, y)$ and $(R_x, R_y)$ to $E$.

3. Taking the coordinates $(x, y, z)$ as a basis, find the characters of the three-dimensional representation of $C_{3\mathrm{v}}$ and decompose it into irreducible representations.

   **Answer** From Example 10.2.1, $\chi(E) = 3$, $\chi(C_3) = -\frac12 - \frac12 + 1 = 0$, and $\chi(\sigma_{\mathrm{v}}) = 1 - 1 + 1 = 1$. It is already the direct sum of $z$ (a one-dimensional block) and $(x, y)$ (a two-dimensional block), and the table gives $\Gamma = A_1 \oplus E$. Adding characters confirms this: $(1,1,1) + (2,-1,0) = (3,0,1)$.

4. Why can the two-dimensional representation $E$ of $C_{3\mathrm{v}}$ not be reduced to two one-dimensional ones, whereas the two-dimensional representation spanned by $(x, y)$ in the group $C_3$ can (over the complex numbers)?

   **Answer** In $C_{3\mathrm{v}}$, simultaneous diagonalization would make all the matrices commute, contradicting the fact that $C_3^+$ and $\sigma_{\mathrm{v}}$ do not commute. $C_3$ is abelian (the cyclic group of order three), its three elements form separate classes, and it has three one-dimensional irreducible representations. The representation on $(x, y)$ is diagonalized by the complex basis $x \pm \mathrm{i}y$: with the convention of Section 10.2.2 for operations acting on functions, $\hat{C}_3^+(x \pm \mathrm{i}y) = \mathrm{e}^{\mp 2\pi\mathrm{i}/3}(x \pm \mathrm{i}y)$, which splits it into two complex conjugate one-dimensional representations. Chemical character tables often write such a pair together as $E$ and indicate $\varepsilon = \mathrm{e}^{2\pi\mathrm{i}/3}$ in the table.
