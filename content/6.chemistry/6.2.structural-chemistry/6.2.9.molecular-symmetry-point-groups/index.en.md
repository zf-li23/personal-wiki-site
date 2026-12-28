---
title: Molecular Symmetry and Point Groups
source_hash: fa1015e53ebb
---

In the preceding chapters the Born–Oppenheimer approximation separates a molecular problem into electronic and nuclear motion: electronic structure is described by molecular orbitals built as linear combinations of atomic orbitals ([6.2.7](/6.2.7), [6.2.8](/6.2.8)), and nuclear vibration, rotation, and translation by the harmonic oscillator, the rigid rotor, and the particle in a box ([6.2.2](/6.2.2)). This is enough for diatomic molecules, but for polyatomic molecules the order of the secular determinant grows quickly and the vibrational degrees of freedom become entangled. The geometric symmetry of a molecule lets us break these large problems into small ones that do not couple to each other, and the mathematical tool for using symmetry systematically is group theory. This chapter sets up the language of symmetry qualitatively: symmetry operations and symmetry elements, the classification of molecules by symmetry into point groups, and two properties that symmetry determines directly (the dipole moment and chirality). Chapter [6.2.10](/6.2.10) formulates point groups as **groups** and introduces representations and character tables, and [6.2.11](/6.2.11) uses them to construct molecular orbitals, analyze vibrations, and derive selection rules. The electronic structure of polyatomic molecules ([6.2.12](/6.2.12)), ligand fields ([6.2.13](/6.2.13)), and molecular spectroscopy ([6.2.15](/6.2.15)–[6.2.17](/6.2.17)) all rest on these three chapters, while the symmetry of crystals ([6.2.18](/6.2.18)) adds translation to the point group.

## 9.1. Why Introduce Symmetry

Take $\ce{H2O}$ and do an LCAO-MO calculation with the smallest valence basis: the $1\mathrm{s}$ orbitals $\phi_{1\mathrm{s}}$ and $\phi_{1\mathrm{s}'}$ of the two H atoms, and $\phi_{2\mathrm{s}}$, $\phi_{2\mathrm{p}_x}$, $\phi_{2\mathrm{p}_y}$, and $\phi_{2\mathrm{p}_z}$ of O (the O $1\mathrm{s}$ orbital lies far below the others in energy, takes almost no part in bonding, and can be omitted). The molecular orbital is written as

$$
\psi = c_1\phi_{1\mathrm{s}} + c_2\phi_{1\mathrm{s}'} + c_3\phi_{2\mathrm{s}} + c_4\phi_{2\mathrm{p}_x} + c_5\phi_{2\mathrm{p}_y} + c_6\phi_{2\mathrm{p}_z},
$$

and the energies follow from the secular determinant $\det(H - ES) = 0$, where $H$ and $S$ are both $6 \times 6$ matrices. Each root $E$ is substituted back into the secular equations to find the coefficients.

A $6$th-order determinant can of course be handed to a computer, but symmetry offers a better way. Let the molecular plane be the $xz$ plane and let the $z$ axis be the twofold axis bisecting the H–O–H angle. The $1\mathrm{s}$ orbitals of the two H atoms then admit only two combinations "compatible with the shape of the molecule": $\phi_{1\mathrm{s}} + \phi_{1\mathrm{s}'}$ and $\phi_{1\mathrm{s}} - \phi_{1\mathrm{s}'}$. The first is unchanged by a $180^\circ$ rotation about $z$ and can interact only with $\phi_{2\mathrm{s}}$ and $\phi_{2\mathrm{p}_z}$, which are also unchanged. The second changes sign and can interact only with $\phi_{2\mathrm{p}_x}$, which also changes sign and lies in the molecular plane. The orbital $\phi_{2\mathrm{p}_y}$, perpendicular to the molecular plane, interacts with nothing. The $6 \times 6$ problem thus splits into a $3 \times 3$, a $2 \times 2$, and a $1 \times 1$ problem (Example 11.3.1 in [6.2.11](/6.2.11) gives the systematic derivation).

Turning this intuition into a reliable algorithm requires the mathematical theory of symmetry, group theory. It enables us to

- construct molecular orbitals and label them by symmetry, which greatly simplifies the calculation;
- construct and label the normal modes of molecular vibration, each of which is then treated by the harmonic oscillator model;
- decide whether an integral (an expectation value or matrix element) must vanish, which yields spectroscopic selection rules;
- read the symmetry labels used throughout the literature ($a_1$, $t_{2\mathrm{g}}$, $^1A_1$, and so on).

## 9.2. Symmetry Operations and Symmetry Elements

### 9.2.1. Basic Concepts

**Definition 9.2.1 (Symmetry Operation)** A transformation applied to an object as a whole is a **symmetry operation** of the object if afterwards the object coincides exactly with (is indistinguishable from) its original state.

Examples are a rotation of a uniform sphere about any axis through its center, and a translation of the graph of $\sin x$ by $2\pi$ along the $x$ axis. Every object has at least one symmetry operation: the identity, which does nothing.

**Definition 9.2.2 (Symmetry Element)** The geometric entity (point, line, or plane) with respect to which a symmetry operation is carried out is the **symmetry element** of that operation, for example the axis of a rotation or the plane of a reflection.

A symmetry element and a symmetry operation are different notions: one element may correspond to several operations (a threefold axis corresponds to the two operations of rotating by $120^\circ$ and by $240^\circ$). We use the same symbol for an element and an operation, and add a hat, as in $\hat{C}_3$, when we need to stress that the operation acts on a function.

### 9.2.2. The Five Symmetry Operations

A molecule is a finite object and has no translational symmetry. Apart from translation there are five symmetry operations, associated with four kinds of symmetry elements (the "element" of the identity is the object itself).

**Definition 9.2.3 (Rotation Axis)** If an object coincides with itself after a rotation by $2\pi/n$ about an axis, that axis is an $n$-fold **rotation axis**, denoted $C_n$, and the operation of rotating by $2\pi m/n$ about it is denoted $C_n^m$. Looking down the axis from its positive end, a counterclockwise rotation is written $C_n$ (or $C_n^+$) and a clockwise one $C_n^{-1}$ (or $C_n^-$). When an object has several rotation axes, the one with the largest $n$ is called the **principal axis**.

Clearly $C_n^n = E$ and $C_n^{-1} = C_n^{n-1}$. When $m$ and $n$ have a common factor, $C_n^m$ is also an operation of an axis of lower order, for example $C_6^2 = C_3$ and $C_6^3 = C_2$. Benzene has one $C_6$ axis perpendicular to the molecular plane (which is also a $C_3$ and a $C_2$ axis) and six $C_2$ axes in the plane; the principal axis is the $C_6$ axis. When several axes share the largest $n$, the one passing through the most atoms is usually taken as the principal axis. For planar molecules it is the axis perpendicular to the molecular plane: of the three $C_2$ axes of naphthalene, for instance, we take the one perpendicular to the plane.

**Definition 9.2.4 (Mirror Plane)** Move every point of an object to its mirror position with respect to a plane (extend the perpendicular from the point to the plane by an equal length). If the object coincides with itself, the plane is a **mirror plane**, denoted $\sigma$, and the operation is called reflection. Mirror planes are classified by their relation to the principal axis:

- $\sigma_{\mathrm{h}}$ (horizontal): perpendicular to the principal axis;
- $\sigma_{\mathrm{v}}$ (vertical): contains the principal axis;
- $\sigma_{\mathrm{d}}$ (dihedral): contains the principal axis and bisects the angle between two adjacent $C_2$ axes perpendicular to the principal axis.

**Definition 9.2.5 (Center of Inversion)** Taking a point as the origin, move every point $(x, y, z)$ of the object to $(-x, -y, -z)$. If the object coincides with itself, the point is a **center of inversion** (also called a center of symmetry), denoted $i$, and the operation is called inversion.

Inversion is denoted by an italic $i$, distinct from the imaginary unit $\mathrm{i}$. An object that has both a $C_2$ axis and a $\sigma_{\mathrm{h}}$ perpendicular to it satisfies $i = \sigma_{\mathrm{h}}C_2$. Inversion can, however, exist on its own without a $C_2$ or a $\sigma_{\mathrm{h}}$ (for example in the molecules of the group $C_{\mathrm{i}}$ in Section 9.3).

**Definition 9.2.6 (Improper Rotation)** Rotate by $2\pi/n$ about an axis and then reflect through the plane perpendicular to that axis. If the object coincides with itself, this combined operation is an **improper rotation** (also called a rotoreflection), written $S_n = \sigma_{\mathrm{h}}C_n = C_n\sigma_{\mathrm{h}}$, and the axis is an $n$-fold **improper rotation axis**, denoted $S_n$.

Here the rotation and the reflection can be interchanged, although in general symmetry operations do not commute (Example 10.1.1 in [6.2.10](/6.2.10)). An improper rotation is an indivisible combined operation: an object with $S_n$ need not have $C_n$ or $\sigma_{\mathrm{h}}$ by itself. Methane is the classic example. The three axes through C that each bisect two H–C–H angles are all $S_4$ axes. The molecule does not coincide with itself after a $90^\circ$ rotation about one of them, but does after a further reflection through the plane through C perpendicular to the axis (Figure 9.2.1). Staggered ethane has an $S_6$ axis along the C–C bond but neither a $C_6$ axis nor a $\sigma_{\mathrm{h}}$.

![The $S_4$ operation of methane (the $S_4$ axis is vertical; dashed circles mark the original H positions). Left: the four H atoms labeled 1–4. Middle: after only a $90^\circ$ rotation about the axis, the H atoms sit where there were no atoms before, so the molecule does not coincide with itself. Right: after a further reflection through the plane through C perpendicular to the axis, every H atom occupies the position of an original H atom, and the molecule coincides with itself.](./plots/methane-s4.py)

The operations are related as follows: $S_1 = \sigma_{\mathrm{h}}$ and $S_2 = \sigma_{\mathrm{h}}C_2 = i$, so reflection and inversion can be regarded as special improper rotations. For even $n$, $S_n^n = E$; for odd $n$, $S_n^n = \sigma_{\mathrm{h}}$, in which case the $S_n$ axis is also a $C_n$ axis and a $\sigma_{\mathrm{h}}$ is present.

| Symmetry element | Symbol | Symmetry operation | Examples |
|---|---|---|---|
| The object itself | — | identity $E$ | all molecules |
| $n$-fold rotation axis | $C_n$ | rotation $C_n^m$ | $C_2$ of $\ce{H2O}$, $C_3$ of $\ce{NH3}$ |
| Mirror plane | $\sigma$ | reflection $\sigma$ | molecular plane of $\ce{H2O}$ |
| Center of inversion | $i$ | inversion $i$ | center of $\ce{CO2}$, benzene, $\ce{SF6}$ |
| $n$-fold improper rotation axis | $S_n$ | improper rotation $S_n^m$ | $S_4$ of $\ce{CH4}$, $S_6$ of staggered ethane |

## 9.3. Point Groups

### 9.3.1. Point Groups and Schoenflies Notation

Listing all the symmetry operations of a molecule gives a set, and molecules are classified by the features of this set. A molecule is a finite object, so all its symmetry elements intersect in at least one point, which is not moved by any symmetry operation.

**Definition 9.3.1 (Point Group)** A set of symmetry operations that leave one point of space fixed is a **point group**; the point group of a molecule is the set of all its symmetry operations. The number of operations in a point group is its order, denoted $h$.

It is called a "group" because, under successive application of operations, the set satisfies the axioms of a **group**, as explained in [6.2.10](/6.2.10).

**Definition 9.3.2 (Schoenflies Notation)** The notation that names a point group after its characteristic symmetry elements ($C_{2\mathrm{v}}$, $D_{6\mathrm{h}}$, $T_{\mathrm{d}}$, and so on) is **Schoenflies notation**. The letter indicates the main rotational symmetry ($C$ for a single axis; $D$ for additional $C_2$ axes perpendicular to the principal axis; $T$, $O$, and $I$ for tetrahedral, octahedral, and icosahedral symmetry; $S$ for an improper rotation axis), the numerical subscript is the order of the principal axis, and the letter subscripts $\mathrm{h}$, $\mathrm{v}$, and $\mathrm{d}$ give the type of mirror plane.

Molecular spectroscopy and quantum chemistry universally use Schoenflies notation. Crystallography uses the international (Hermann–Mauguin) notation, in which $C_{2\mathrm{v}}$ is written $mm2$ and $O_{\mathrm{h}}$ is written $m\bar{3}m$; it is more convenient for space groups, see [6.2.18](/6.2.18).

### 9.3.2. Groups without an Axis and Groups with a Single Axis

Groups without a rotation axis ($n \ge 2$):

- $C_1$: only the identity, as in $\ce{CH3CHBrCl}$ (with one chiral carbon).
- $C_{\mathrm{s}}$: a single mirror plane, as in the planar molecule $\ce{CH2=CBrCl}$.
- $C_{\mathrm{i}}$: a single center of inversion, as in the anti staggered conformation of meso-$\ce{CHBrCl-CHBrCl}$.

Single-axis groups, whose rotational symmetry consists of one $C_n$ axis ($n \ge 2$):

- $C_n$: only the $C_n$ axis, as in $\ce{H2O2}$ ($C_2$) and the propeller-shaped triphenylphosphine $\ce{PPh3}$ ($C_3$).
- $C_{n\mathrm{h}}$: a $C_n$ axis plus a $\sigma_{\mathrm{h}}$. This automatically generates $S_n = \sigma_{\mathrm{h}}C_n$, and for even $n$ also $i = \sigma_{\mathrm{h}}C_n^{n/2}$. Examples are trans-$\ce{CHF=CHF}$ ($C_{2\mathrm{h}}$) and planar boric acid $\ce{B(OH)3}$ ($C_{3\mathrm{h}}$).
- $S_{2n}$: only an improper rotation axis of even order. For odd $n$, $S_n^n = \sigma_{\mathrm{h}}$, so the $S_n$ group is $C_{n\mathrm{h}}$, and $S_2$ is $C_{\mathrm{i}}$. Hence only $S_4$, $S_6$, $S_8$, … are independent point groups. An example is 1,3,5,7-tetramethylcyclooctatetraene ($S_4$).
- $C_{n\mathrm{v}}$: a $C_n$ axis plus a $\sigma_{\mathrm{v}}$ containing it. Because of the action of $C_n$, there are $n$ mirror planes in all. Examples are $\ce{H2O}$ ($C_{2\mathrm{v}}$), $\ce{NH3}$ ($C_{3\mathrm{v}}$), and $\ce{BrF5}$ ($C_{4\mathrm{v}}$). Linear molecules without a center of inversion (heteronuclear linear molecules such as $\ce{HCl}$ and $\ce{HCN}$) belong to $C_{\infty\mathrm{v}}$.

### 9.3.3. Dihedral Groups

A dihedral group has a principal axis $C_n$ and $n$ axes $C_2$ perpendicular to it (adding one perpendicular $C_2$ lets the action of $C_n$ generate $n$ of them).

- $D_n$: only these rotation axes, as in ferrocene in a twisted conformation (between eclipsed and staggered) ($D_5$) and $[\ce{Co(en)3}]^{3+}$ ($D_3$).
- $D_{n\mathrm{d}}$: $D_n$ plus $n$ planes $\sigma_{\mathrm{d}}$ bisecting adjacent $C_2$ axes. Examples are staggered ferrocene ($D_{5\mathrm{d}}$), staggered ethane ($D_{3\mathrm{d}}$), and allene $\ce{CH2=C=CH2}$ ($D_{2\mathrm{d}}$).
- $D_{n\mathrm{h}}$: $D_n$ plus $\sigma_{\mathrm{h}}$; combining $\sigma_{\mathrm{h}}$ with the $n$ axes $C_2$ in turn produces $n$ planes $\sigma_{\mathrm{v}}$. Examples are eclipsed ferrocene ($D_{5\mathrm{h}}$), $\ce{BF3}$ ($D_{3\mathrm{h}}$), $[\ce{PtCl4}]^{2-}$ ($D_{4\mathrm{h}}$), and benzene ($D_{6\mathrm{h}}$). Linear molecules with a center of inversion ($\ce{H2}$, $\ce{CO2}$, $\ce{C2H2}$) belong to $D_{\infty\mathrm{h}}$.

### 9.3.4. Cubic Groups

Cubic (high-order) groups have several rotation axes with $n \ge 3$ and correspond to the symmetries of the regular polyhedra.

| Point group | Order $h$ | Symmetry operations | Examples |
|---|---|---|---|
| $T$ | $12$ | $E$, $8C_3$, $3C_2$ ($4$ axes $C_3$, $3$ axes $C_2$) | rare |
| $T_{\mathrm{d}}$ | $24$ | $E$, $8C_3$, $3C_2$, $6S_4$, $6\sigma_{\mathrm{d}}$ | $\ce{CH4}$, $\ce{P4}$, $\ce{SiF4}$ |
| $T_{\mathrm{h}}$ | $24$ | operations of $T$, plus $i$, $8S_6$, $3\sigma_{\mathrm{h}}$ | rare |
| $O$ | $24$ | $E$, $8C_3$, $6C_2$, $6C_4$, $3C_2$ ($=C_4^2$) | rare |
| $O_{\mathrm{h}}$ | $48$ | operations of $O$, plus $i$, $6S_4$, $8S_6$, $3\sigma_{\mathrm{h}}$, $6\sigma_{\mathrm{d}}$ | $\ce{SF6}$, $\ce{Cr(CO)6}$, cubane |
| $I$ | $60$ | $E$, $24C_5$ ($12C_5$, $12C_5^2$), $20C_3$, $15C_2$ | rare |
| $I_{\mathrm{h}}$ | $120$ | operations of $I$, plus $i$, $24S_{10}$, $20S_6$, $15\sigma$ | $\ce{C60}$, dodecahedrane $\ce{C20H20}$, $[\ce{B12H12}]^{2-}$ |

$T_{\mathrm{d}}$ is $T$ with the planes $\sigma_{\mathrm{d}}$ bisecting the $C_2$ axes added ($6$ in all), while $T_{\mathrm{h}}$, $O_{\mathrm{h}}$, and $I_{\mathrm{h}}$ are the pure rotation groups $T$, $O$, and $I$ with a center of inversion added.

Figure 9.3.1 shows the symmetry elements of several representative molecules.

![Symmetry elements of several point groups. $\ce{H2O}$ ($C_{2\mathrm{v}}$): one $C_2$ axis and two $\sigma_{\mathrm{v}}$. $\ce{NH3}$ ($C_{3\mathrm{v}}$): one $C_3$ axis and three $\sigma_{\mathrm{v}}$. Staggered ethane ($D_{3\mathrm{d}}$): the principal $C_3$ axis (also $S_6$), three perpendicular $C_2$ axes (one drawn), and three $\sigma_{\mathrm{d}}$ (one drawn). $\ce{CH4}$ ($T_{\mathrm{d}}$): one $C_3$ axis, one $S_4$ axis (also $C_2$), and one $\sigma_{\mathrm{d}}$. $\ce{SF6}$ ($O_{\mathrm{h}}$): three $C_4$ axes and one $C_3$ axis.](./plots/symmetry-elements.py)

### 9.3.5. Assigning the Point Group of a Molecule

Asking the questions in the following flowchart in order determines the point group of a molecule. The key is to identify the "special" cases first (linear, high symmetry), then to find the principal axis and the perpendicular $C_2$ axes, and finally to look for mirror planes.

```mermaid
flowchart TD
  A[Molecule] --> L{Linear?}
  L -- yes --> Li{Inversion center?}
  Li -- yes --> Dinfh[D∞h]
  Li -- no --> Cinfv[C∞v]
  L -- no --> M{Two or more Cn with n ≥ 3?}
  M -- yes --> C5{C5 axis?}
  C5 -- yes --> Ii{i?}
  Ii -- yes --> Ih[Ih]
  Ii -- no --> I[I]
  C5 -- no --> C4{C4 axis?}
  C4 -- yes --> Oi{i?}
  Oi -- yes --> Oh[Oh]
  Oi -- no --> O[O]
  C4 -- no --> Ti{i?}
  Ti -- yes --> Th[Th]
  Ti -- no --> Tsd{σd?}
  Tsd -- yes --> Td[Td]
  Tsd -- no --> T[T]
  M -- no --> Cn{Any Cn with n ≥ 2?}
  Cn -- no --> S{Mirror plane?}
  S -- yes --> Cs[Cs]
  S -- no --> Inv{i?}
  Inv -- yes --> Ci[Ci]
  Inv -- no --> C1[C1]
  Cn -- yes --> P[Take principal axis Cn]
  P --> Perp{n C2 axes ⊥ Cn?}
  Perp -- yes --> Dh{σh?}
  Dh -- yes --> Dnh[Dnh]
  Dh -- no --> Dd{n σd?}
  Dd -- yes --> Dnd[Dnd]
  Dd -- no --> Dn[Dn]
  Perp -- no --> Ch{σh?}
  Ch -- yes --> Cnh[Cnh]
  Ch -- no --> Cv{n σv?}
  Cv -- yes --> Cnv[Cnv]
  Cv -- no --> S2n{S2n collinear with Cn?}
  S2n -- yes --> S2nG[S2n]
  S2n -- no --> CnG[Cn]
```

**Example 9.3.1** Assign the point groups of several molecules.

| Molecule | Reasoning | Point group |
|---|---|---|
| $\ce{NH3}$ | Nonlinear; a single $C_3$; no perpendicular $C_2$; no $\sigma_{\mathrm{h}}$; three $\sigma_{\mathrm{v}}$ | $C_{3\mathrm{v}}$ |
| $\ce{BF3}$ | Principal axis $C_3$; three perpendicular $C_2$ (along the B–F bonds); has $\sigma_{\mathrm{h}}$ (the molecular plane) | $D_{3\mathrm{h}}$ |
| Staggered ethane | Principal axis $C_3$ (the C–C axis); three perpendicular $C_2$; no $\sigma_{\mathrm{h}}$; three $\sigma_{\mathrm{d}}$ | $D_{3\mathrm{d}}$ |
| Eclipsed ethane | Principal axis $C_3$; three perpendicular $C_2$; has $\sigma_{\mathrm{h}}$ | $D_{3\mathrm{h}}$ |
| Allene | Principal axis $C_2$ (the $\ce{C=C=C}$ axis, also $S_4$); two perpendicular $C_2$; no $\sigma_{\mathrm{h}}$; two $\sigma_{\mathrm{d}}$ (the two $\ce{CH2}$ planes) | $D_{2\mathrm{d}}$ |
| trans-$\ce{CHF=CHF}$ | One $C_2$ (perpendicular to the molecular plane); no perpendicular $C_2$; the molecular plane is $\sigma_{\mathrm{h}}$ | $C_{2\mathrm{h}}$ |
| $\ce{H2O2}$ (nonplanar) | One $C_2$; no mirror planes | $C_2$ |

:::

In practice, programs such as Jmol and GaussView can also determine point groups automatically.

## 9.4. Molecular Symmetry and Molecular Properties

A symmetry operation carries a molecule into a state indistinguishable from the original, so every observable property of the molecule must be unchanged under each operation of its point group. This requirement alone decides whether certain properties can exist.

### 9.4.1. Dipole Moments

**Theorem 9.4.1** The permanent **electric dipole moment** $\boldsymbol{p}$ of a molecule must lie on every symmetry element (along the axes, within the mirror planes, at the center of inversion). Hence only molecules with point group $C_1$, $C_{\mathrm{s}}$, $C_n$, or $C_{n\mathrm{v}}$ (including $C_{\infty\mathrm{v}}$) can have a dipole moment: in a $C_{\mathrm{s}}$ molecule it lies in the mirror plane, and in $C_n$ and $C_{n\mathrm{v}}$ molecules it points along the $C_n$ axis. Molecules of all other point groups have zero dipole moment.

**Proof** The dipole moment is a vector property of the molecule, and the molecule is unchanged by a symmetry operation $R$, so $R\boldsymbol{p} = \boldsymbol{p}$. A vector left unchanged by $C_n$ ($n \ge 2$) is parallel to the axis; one left unchanged by a reflection lies in the mirror plane; only the zero vector is left unchanged by inversion. If the symmetry elements of the point group have only a single point in common (there is a center of inversion, a $\sigma_{\mathrm{h}}$, or more than one rotation axis), then $\boldsymbol{p}$ must be zero. If their common part is a line ($C_n$, $C_{n\mathrm{v}}$) or a plane ($C_{\mathrm{s}}$), $\boldsymbol{p}$ may be nonzero, with the direction stated in the theorem. $\square$

For example, $\ce{H2O}$ and $\ce{NH3}$ ($C_{n\mathrm{v}}$) have dipole moments, whereas $\ce{CO2}$ ($D_{\infty\mathrm{h}}$), $\ce{BF3}$ ($D_{3\mathrm{h}}$), and $\ce{CH4}$ ($T_{\mathrm{d}}$) have dipole moments that are strictly zero despite their polar bonds. Symmetry only says that a dipole moment "may be nonzero"; it gives no magnitude.

### 9.4.2. Optical Activity and Chirality

The rotation of the plane of polarization of plane-polarized light passing through a sample of molecules is called **optical activity**. Its basis is **chirality**: a molecule cannot be superimposed on its mirror image. The two form a pair of **enantiomers** whose rotating powers are equal in magnitude and opposite in sign, so a net rotation is observed only when the two are present in unequal amounts.

**Theorem 9.4.2** A molecule is chiral if and only if it has no improper rotation axis $S_n$ (including $\sigma = S_1$ and $i = S_2$). Hence only molecules whose point group is $C_n$, $D_n$, $T$, $O$, or $I$ (groups containing only proper rotations, including $C_1$) can be chiral.

**Proof** The mirror image of a molecule may be regarded as the result of applying one reflection to it (through any chosen plane), and every improper operation equals the product of a proper rotation and a reflection. Let the molecule be $M$. If it has an improper operation $S$ ($SM = M$), then the mirror image is $\sigma M = \sigma S^{-1}M$. Since $\sigma S^{-1}$ is the product of two improper operations, it is a proper rotation, so the mirror image coincides with the original after rotation and the molecule is not chiral. Conversely, if some proper rotation $R$ satisfies $RM = \sigma M$, then $\sigma^{-1}R$ is an improper symmetry operation of the molecule. Hence a molecule with no improper operations cannot be superimposed on its mirror image by any rotation, and is chiral. $\square$

A chiral molecule need not contain a chiral carbon: $[\ce{Co(en)3}]^{3+}$ ($D_3$) and biphenyls with several ortho substituents that cannot rotate freely (atropisomers) are chiral by virtue of their overall rotational symmetry. Conversely, a meso molecule with two stereocenters (such as certain conformations of meso-tartaric acid) has $i$ or $\sigma$ and is not chiral. Chirality is judged from the point group, which is more reliable than "looking for an asymmetric carbon" ([6.5.5](/6.5.5)).

## Summary

| Symmetry element | Operation | Key points |
|---|---|---|
| The object itself | $E$ | present in every molecule |
| $C_n$ | $C_n^m$ | the one with the largest $n$ is the principal axis |
| $\sigma$ | reflection | $\sigma_{\mathrm{h}} \perp$ principal axis; $\sigma_{\mathrm{v}} \supset$ principal axis; $\sigma_{\mathrm{d}}$ also bisects $C_2$ axes |
| $i$ | inversion | $(x,y,z) \to (-x,-y,-z)$ |
| $S_n$ | $\sigma_{\mathrm{h}}C_n$ | indivisible; $S_1 = \sigma$, $S_2 = i$ |

- Point groups (Definition 9.3.1) are labeled in Schoenflies notation: groups without an axis $C_1$, $C_{\mathrm{s}}$, $C_{\mathrm{i}}$; single-axis groups $C_n$, $C_{n\mathrm{h}}$, $S_{2n}$, $C_{n\mathrm{v}}$ ($C_{\infty\mathrm{v}}$); dihedral groups $D_n$, $D_{n\mathrm{d}}$, $D_{n\mathrm{h}}$ ($D_{\infty\mathrm{h}}$); cubic groups $T$, $T_{\mathrm{d}}$, $T_{\mathrm{h}}$, $O$, $O_{\mathrm{h}}$, $I$, $I_{\mathrm{h}}$.
- To assign a point group, check first for linearity and cubic symmetry, then find the principal axis, the perpendicular $C_2$ axes, $\sigma_{\mathrm{h}}$, and $\sigma_{\mathrm{v}}$/$\sigma_{\mathrm{d}}$ (9.3.5).
- A dipole moment is possible only in $C_1$, $C_{\mathrm{s}}$, $C_n$, and $C_{n\mathrm{v}}$ (Theorem 9.4.1); chirality only in $C_n$, $D_n$, $T$, $O$, and $I$ (Theorem 9.4.2).

## Questions

1. List all the symmetry operations of $\ce{BF3}$ and explain why its order is $12$.

   **Answer** $\ce{BF3}$ belongs to $D_{3\mathrm{h}}$: $E$; $C_3$ and $C_3^2$ about the principal axis; three $C_2$ along the B–F bonds; the molecular plane $\sigma_{\mathrm{h}}$; $S_3 = \sigma_{\mathrm{h}}C_3$ and $S_3^5 = \sigma_{\mathrm{h}}C_3^2$; and three $\sigma_{\mathrm{v}}$, each containing one B–F bond and perpendicular to the molecular plane. In all, $1 + 2 + 3 + 1 + 2 + 3 = 12$. Alternatively, $D_3$ has $6$ proper rotations, and multiplying each by $\sigma_{\mathrm{h}}$ gives an improper operation, for $12$ in total.

2. Assign the point groups of $\ce{CH2Cl2}$, $\ce{CHCl3}$, $\ce{PCl5}$ (trigonal bipyramid), $\ce{XeF4}$ (square planar), and cis-$\ce{CHF=CHF}$.

   **Answer** $\ce{CH2Cl2}$: $C_{2\mathrm{v}}$ (one $C_2$, and two mirror planes containing $\ce{CH2}$ and $\ce{CCl2}$ respectively). $\ce{CHCl3}$: $C_{3\mathrm{v}}$. $\ce{PCl5}$: $D_{3\mathrm{h}}$ (principal axis along the two axial Cl atoms, three perpendicular $C_2$ along the equatorial P–Cl bonds, and the equatorial plane as $\sigma_{\mathrm{h}}$). $\ce{XeF4}$: $D_{4\mathrm{h}}$. cis-$\ce{CHF=CHF}$: $C_{2\mathrm{v}}$ (the $C_2$ lies in the molecular plane and is the perpendicular bisector of the C=C bond).

3. Why is $S_3$ not an independent point group, whereas $S_4$ is?

   **Answer** The operations of an $S_3$ axis are successively $S_3, C_3^2, \sigma_{\mathrm{h}}, C_3, S_3^5, E$ ($S_3^3 = \sigma_{\mathrm{h}}C_3^3 = \sigma_{\mathrm{h}}$). They already include $C_3$ and $\sigma_{\mathrm{h}}$, so the group is $C_{3\mathrm{h}}$. The operations of $S_4$ are $S_4, C_2, S_4^3, E$; they include neither $\sigma_{\mathrm{h}}$ nor $C_4$ and coincide with no other point group.

4. Decide whether each of the following has a dipole moment and whether it is chiral: $\ce{SF4}$ (seesaw shape, $C_{2\mathrm{v}}$), staggered ethane, $[\ce{Co(en)3}]^{3+}$, and the allene $\ce{CHCl=C=CHCl}$.

   **Answer** $\ce{SF4}$: has a dipole moment (along the $C_2$ axis), not chiral (it has mirror planes). Staggered ethane ($D_{3\mathrm{d}}$): no dipole moment, not chiral (it has $i$). $[\ce{Co(en)3}]^{3+}$ ($D_3$): no dipole moment (several rotation axes), chiral. $\ce{CHCl=C=CHCl}$: the $\ce{CHCl}$ planes at the two ends are perpendicular to each other, and the molecule has only one $C_2$ perpendicular to the $\ce{C=C=C}$ axis, so its point group is $C_2$. It therefore has both a dipole moment (along $C_2$) and chirality (axial chirality).
