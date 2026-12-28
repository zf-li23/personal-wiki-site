---
title: Crystal Lattices, Symmetry and Structures
description: "Geometry and algebra of periodic structures: lattices and the translation group, the five plane lattices, unit cells and fractional coordinates; the crystallographic restriction theorem and quasicrystals, screw axes and glide planes, the 7 crystal systems and 14 Bravais lattices, the 32 crystallographic point groups and international notation, the 230 space groups; close packing and the structures of common elements, binary and ternary compounds; Miller and Miller–Bravais indices, low-index fcc faces, surface reconstruction, Wood notation, and adsorption sites."
source_hash: b0bda8c616ea
---

The preceding chapters all treat finite systems: atoms, molecules, and the point groups that describe their symmetry ([6.2.9](/6.2.9)–[6.2.11](/6.2.11)). The atoms of a solid are arranged periodically in three-dimensional space, so the system is, in principle, infinite. This chapter and the three that follow extend structural chemistry to such periodic systems. Here we treat the geometry of periodic structures: how to describe them, what symmetries they can have, which structures real crystals adopt, and how to label crystal surfaces. Chapter [6.2.19](/6.2.19) then builds band theory on this foundation in the language of molecular orbitals, and [6.2.20](/6.2.20) and [6.2.21](/6.2.21) apply it to surface adsorption and catalysis. The basic notions of lattices, unit cells, crystal systems, and Bravais lattices, as well as the structure types of close packings and ionic crystals, were introduced qualitatively in [6.1.1](/6.1.1#sec-1.3) and [6.1.4](/6.1.4). Here we organize them systematically around symmetry: how translational symmetry restricts the rotation axes a crystal can have, how it brings in screw and glide operations that molecules lack, and how this leads to the 32 crystallographic point groups and the 230 space groups. Space groups and the reciprocal lattice are also the basis of X-ray diffraction ([7.6.10](/7.6.10)).

## 18.1. Lattices and Unit Cells

### 18.1.1. Lattices and the Translation Group

A periodic structure has two ingredients: the repeat period (its size and direction) and the motif (the content that is repeated). For equal spheres packed along a straight line, for example, the period is the sphere diameter $a$, directed along the line, and the motif is one sphere. For linear polyethylene, the period is the vector $\boldsymbol{a}$ joining two carbon atoms separated by one other carbon atom, and the motif is $\ce{[C2H4]}$.

Replacing each motif by a point gives an array of points called a **crystal lattice** ([6.1.1](/6.1.1#def-1.3.1)): a set of points that is restored by translation through the vector joining any two of them. It follows that a lattice must satisfy the following:

- it contains infinitely many points, since otherwise points at the boundary could not be restored after translation;
- every point has the same environment;
- the period along a given translation direction is the same everywhere.

Thus "periodic structure = lattice + motif". The lattice is the geometric tool for describing periodicity, and the group formed by its symmetry operations is the algebraic tool.

**Definition 18.1.1 (Translation Group)** Let $\boldsymbol{a}$ be the lattice vector of a one-dimensional lattice, let $\hat{T}_n$ denote translation by $n\boldsymbol{a}$ ($n \in \mathbb{Z}$), and define multiplication as successive translation: $\hat{T}_m\hat{T}_n = \hat{T}_{m+n}$. The set of all $\hat{T}_n$ forms an infinite abelian **group**, called the **translation group** of the lattice. The translations of a three-dimensional lattice carry three subscripts: $\hat{T}_{mnp}$ denotes translation by $m\boldsymbol{a}_1 + n\boldsymbol{a}_2 + p\boldsymbol{a}_3$.

All four group axioms are easily verified: $\hat{T}_0$ is the identity; $\hat{T}_m\hat{T}_n = \hat{T}_{m+n}$ guarantees closure; composition of translations is associative; and $\hat{T}_{-m}$ is the inverse of $\hat{T}_m$. Each lattice corresponds to one translation group. The irreducible representations of the translation group provide the labels of energy bands in [6.2.19](/6.2.19): the wave vector $k$.

### 18.1.2. Line Lattices and Plane Lattices

Lattices are classified by dimension into line lattices, plane lattices, and space lattices.

The points of a line lattice all lie on one straight line. The vector $\boldsymbol{a}$ joining two neighboring points is called the lattice vector, and its length $a$ is the lattice parameter (also called the lattice constant). The points at the two ends of the unit vector are each shared by two neighboring units, so each unit contains $2 \times \frac12 = 1$ lattice point. A unit containing a single lattice point is called primitive, and one containing several is called centered.

A plane lattice can be viewed as a tiling of the plane by identical parallelogram cells whose sides are the lattice vectors $\boldsymbol{a}$ and $\boldsymbol{b}$ (also written $\boldsymbol{a}_1$ and $\boldsymbol{a}_2$). The translations are $\hat{T}_{mn} = m\boldsymbol{a} + n\boldsymbol{b}$, and there are three lattice parameters: $a$, $b$, and the included angle $\gamma$. For a given plane lattice, $\boldsymbol{a}$ and $\boldsymbol{b}$ can be chosen in infinitely many ways. By convention we choose them, as far as possible, so that $\gamma$ is $90^\circ$ or $120^\circ$ ($60^\circ$) and, subject to that, so that the cell contains as few lattice points as possible. According to the symmetry of the lattice itself, there are only five plane lattices, the five plane **Bravais lattices**:

| Crystal system | Lattice | Lattice parameters | Point group of the lattice |
|---|---|---|---|
| Monoclinic | Oblique | $a \ne b$, $\gamma \ne 90^\circ$ | $2$ ($C_2$) |
| Orthorhombic | Rectangular | $a \ne b$, $\gamma = 90^\circ$ | $2mm$ ($D_2$) |
| Orthorhombic | Centered rectangular | $a \ne b$, $\gamma = 90^\circ$ | $2mm$ ($D_2$) |
| Tetragonal | Square | $a = b$, $\gamma = 90^\circ$ | $4mm$ ($D_4$) |
| Hexagonal | Hexagonal | $a = b$, $\gamma = 120^\circ$ | $6mm$ ($D_6$) |

The symbols in parentheses are the symmetry groups of the plane figures (the dihedral group $D_n$ contains $n$ mirror lines in the plane). The relationships among these lattices can be understood as follows. If $a = b$ in an oblique lattice, the symmetry rises, and we can choose a centered rectangular cell instead. A centered rectangular lattice can also be described by a primitive cell with $a = b$ and $\gamma \ne 90^\circ$; but if $\gamma$ then happens to be $60^\circ$ or $120^\circ$, the symmetry rises again and the lattice becomes hexagonal.

![The five plane Bravais lattices. Shading marks the conventional cell and red arrows the lattice vectors; in the centered rectangular lattice the dashed rhombus is a primitive cell](./plots/plane-lattices.py)

### 18.1.3. Space Lattices, Unit Cells and Fractional Coordinates

A **space lattice** can be viewed as a close stacking of identical parallelepiped cells in space. Such a cell is a lattice cell, its three edges are the lattice vectors $\boldsymbol{a}$, $\boldsymbol{b}$, and $\boldsymbol{c}$ ($\boldsymbol{a}_1$, $\boldsymbol{a}_2$, $\boldsymbol{a}_3$), and the translations are $\hat{T}_{mnp} = m\boldsymbol{a} + n\boldsymbol{b} + p\boldsymbol{c}$. There are six cell parameters: $a, b, c$ and the angles $\alpha$ (between $\boldsymbol{b}$ and $\boldsymbol{c}$), $\beta$ (between $\boldsymbol{c}$ and $\boldsymbol{a}$), and $\gamma$ (between $\boldsymbol{a}$ and $\boldsymbol{b}$). There are 14 space Bravais lattices (§18.2.4).

In a real crystal, the counterpart of the lattice cell is the **unit cell**, which has two ingredients: the size and shape of the cell, fixed by the **unit cell parameters** $a, b, c;\ \alpha, \beta, \gamma$; and the structure within the cell, that is, the kinds, numbers, and positions of the atoms. A unit cell and a lattice cell are not the same thing. The cubic unit cell of $\ce{NaCl}$ contains four $\ce{Na+}$ and four $\ce{Cl-}$ ions, and the corresponding lattice is face-centered cubic: each cell has four lattice points (a centered unit), and each lattice point represents one $\ce{Na+}$–$\ce{Cl-}$ pair.

Atomic positions can be given as Cartesian coordinates $(x_i, y_i, z_i)$, but it is more common to use *fractional coordinates* $(u_i, v_i, w_i)$, which take the cell vectors as the coordinate system:

$$
\begin{bmatrix} x_i \\ y_i \\ z_i \end{bmatrix}
= u_i \begin{bmatrix} a_x \\ a_y \\ a_z \end{bmatrix}
+ v_i \begin{bmatrix} b_x \\ b_y \\ b_z \end{bmatrix}
+ w_i \begin{bmatrix} c_x \\ c_y \\ c_z \end{bmatrix},
$$
that is, $\boldsymbol{r}_i = u_i\boldsymbol{a} + v_i\boldsymbol{b} + w_i\boldsymbol{c}$; the three coordinate axes are called the crystallographic axes. Fractional coordinates need only be taken in $0 \le u, v, w < 1$: positions differing by integers are related by translation and are images of the same atom in different cells. With $\ce{Cl}$ at the origin, the fractional coordinates of the atoms in the $\ce{NaCl}$ cell are

- $\ce{Cl}$: $(0,0,0)$, $(\frac12,\frac12,0)$, $(\frac12,0,\frac12)$, $(0,\frac12,\frac12)$;
- $\ce{Na}$: $(\frac12,0,0)$, $(0,\frac12,0)$, $(0,0,\frac12)$, $(\frac12,\frac12,\frac12)$.

The last three $\ce{Cl}$ positions follow from the first by adding face-centering translations such as $(\frac12,\frac12,0)$, and likewise for $\ce{Na}$. This is precisely what "a face-centered cubic lattice with a two-atom motif" means.

## 18.2. Symmetry of Crystal Structures

### 18.2.1. Macroscopic and Microscopic Symmetry

Crystal symmetry has two levels:

- Macroscopic symmetry: the symmetry of the external form of a crystal, that is, of the polyhedron it would grow into under ideal conditions. Like molecular symmetry, it involves only rotation, reflection, inversion, and rotation–reflection ([6.2.9](/6.2.9#sec-9.2)); all the symmetry elements pass through one point and form a point group.
- Microscopic symmetry: the internal symmetry of the crystal viewed as a lattice structure with translational symmetry. Translational symmetry on the one hand restricts the symmetry of a crystal, so that certain symmetry elements possible in molecules (such as a $C_5$ axis) cannot occur in crystals; on the other hand, it goes beyond point groups and introduces two new types of operation, screw and glide.

### 18.2.2. The Crystallographic Restriction Theorem and Quasicrystals

**Theorem 18.2.1 (Crystallographic Restriction Theorem)** The rotation axes of a crystal can only be 1-, 2-, 3-, 4-, or 6-fold.

**Proof** Let an $n$-fold axis pass through a lattice point $O$, let $A$ be one of the lattice points nearest to $O$, and let $\boldsymbol{a} = \overrightarrow{OA}$ be the corresponding lattice vector, of length $a$. By translational symmetry, translating $O$ by $-\boldsymbol{a}$ gives a lattice point $A'$. Rotating $A$ by $2\pi/n$ about the axis gives $B$, and rotating $A'$ by $-2\pi/n$ gives $B'$. Both are lattice points, and $BB'$ is parallel to $AA'$, so $\overrightarrow{B'B}$ is a lattice vector whose length is an integer multiple of $a$: $\lvert BB'\rvert = ma$ ($m \in \mathbb{Z}$). On the other hand, the geometry gives $\lvert BB'\rvert = 2a\cos\frac{2\pi}{n}$ (figure (a) below; the value may be negative, meaning that $B'$ lies to the right of $B$). Hence

$$
\cos\frac{2\pi}{n} = \frac{m}{2}.
$$
Since $\lvert\cos\frac{2\pi}{n}\rvert \le 1$, $m$ can only be $0, \pm1, \pm2$, corresponding to $n = 4, 6, 3, 1, 2$. $\square$

Section [7.6.10](/7.6.10#sec-10.1.3) gives another proof using the trace of the rotation matrix (in a lattice basis the matrix elements are integers, so the trace $1 + 2\cos\varphi$ must be an integer). The two are the geometric and algebraic sides of the same fact.

![(a) Proof of the crystallographic restriction theorem: B and B′, obtained by rotating A and A′ by ±2π/n about O, are also lattice points, so the length of BB′ must be an integer multiple of a (not satisfied for n = 5 as drawn). (b) A 3₁ screw axis: rotate by 120° about the axis, then translate by c/3 along it; three such steps advance by one period. (c) An axial glide plane (side view): reflect in the plane, then translate by a/2 parallel to it](./plots/symmetry-operations.py)

A crystal with translational symmetry cannot have a 5-fold axis, but a solid with long-range order can. The Penrose tiling covers the plane with two kinds of rhombus in a way that is everywhere ordered but has no translational period, and it has 5-fold symmetry. **Quasicrystals** are solids of this kind: they have long-range order but no translational symmetry, so they can have rotation axes forbidden to crystals, such as 5-fold and 10-fold ones. In 1982 Shechtman observed an electron diffraction pattern with 10-fold symmetry from an $\ce{Al}$–$\ce{Mn}$ alloy. His finding was at first doubted by many, Pauling among them, but quasicrystals were later confirmed in many alloys, and Shechtman received the 2011 Nobel Prize in Chemistry. The International Union of Crystallography subsequently redefined a crystal as "any solid having an essentially discrete diffraction diagram", no longer requiring translational periodicity.

### 18.2.3. Screw Axes and Glide Planes

Combining translations with point operations gives two new types of symmetry operation.

**Definition 18.2.1 (Screw Axis)** A rotation by $2\pi/n$ about an axis followed by translation by $\frac{m}{n}a$ along it ($a$ being the repeat period in that direction and $m = 1, 2, \dots, n-1$) that restores the structure is called a screw operation and is denoted $n_m$:

$$
n_m = \hat{T}\!\left(\tfrac{m}{n}a\right)\hat{C}\!\left(\tfrac{2\pi}{n}\right),
$$
and the symmetry element on which it depends is called a **screw axis**.

When $m = n$ the translation is a full period and the screw axis reduces to an ordinary $n$-fold rotation axis. By the crystallographic restriction theorem, only 11 kinds of screw axis occur in crystals: $2_1$; $3_1, 3_2$; $4_1, 4_2, 4_3$; $6_1, 6_2, 6_3, 6_4, 6_5$. The pairs $3_1$ and $3_2$ ($4_1$ and $4_3$, and so on) are mirror images, being right-handed and left-handed screws, respectively.

**Definition 18.2.2 (Glide Plane)** A reflection in a plane followed by translation parallel to that plane that restores the structure is called a glide operation, and the symmetry element on which it depends is a **glide plane**. According to the direction and length of the translation there are three types:

- axial glide planes $a$, $b$, $c$: reflect, then translate by $\frac12$ of the axis length along $\boldsymbol{a}$, $\boldsymbol{b}$, or $\boldsymbol{c}$;
- diagonal glide planes $n$: reflect, then translate by $\frac12$ of $\boldsymbol{a}+\boldsymbol{b}$, $\boldsymbol{b}+\boldsymbol{c}$, or $\boldsymbol{c}+\boldsymbol{a}$;
- diamond glide planes $d$: reflect, then translate by $\frac14$ of one of these diagonal vectors (found only in centered lattices).

Take $\ce{NaCl}$ (cubic cell with $\ce{Cl}$ at the origin) as an example. The 4-fold axis through the origin parallel to $\boldsymbol{c}$, combined with the face-centering translation $(\frac12, 0, \frac12)$, gives $(x, y, z) \mapsto (\frac12 - y, x, z + \frac12)$, a $4_2$ screw axis parallel to $\boldsymbol{c}$ through $(\frac14, \frac14, z)$. The mirror plane $x = 0$ perpendicular to $\boldsymbol{a}$, combined with $(\frac12, 0, \frac12)$, gives $(x, y, z) \mapsto (\frac12 - x, y, z + \frac12)$, a $c$ glide plane at $x = \frac14$ gliding along $\boldsymbol{c}$. Thus combining the point operations of a centered lattice with centering translations naturally produces screw axes and glide planes.

The diamond crystal (atoms at the points of a face-centered cubic lattice and displaced from them by $(\frac14, \frac14, \frac14)$) has a $4_1$ screw axis parallel to $z$ through $(\frac12, \frac14, z)$ and a $d$ glide plane perpendicular to $z$ at $z = \frac18$ (reflect, then translate by $(\frac14, \frac14, 0)$).

Crystallography labels symmetry elements with a set of alphanumeric symbols, which are the building blocks of international notation:

| Symmetry element | Symbol |
|---|---|
| Rotation axis | $1, 2, 3, 4, 6$ |
| Inversion axis (rotation followed by inversion) | $\bar 1$ (the **center of inversion** $i$), $\bar 2 = m$ (the **mirror plane**), $\bar 3$, $\bar 4$, $\bar 6$ |
| Screw axis | $2_1$; $3_1, 3_2$; $4_1, 4_2, 4_3$; $6_1$–$6_5$ |
| Mirror and glide planes | $m$; $a, b, c$; $n$; $d$ |

International notation uses inversion axes $\bar n$ (rotation by $2\pi/n$ followed by inversion) in place of the **improper rotation axis** $S_n$ of the Schoenflies system (rotation followed by reflection in a perpendicular plane). The two describe the same symmetry but are matched differently: $\bar 1 = S_2 = i$, $\bar 2 = S_1 = \sigma$, $\bar 3 = S_6$, $\bar 4 = S_4$, $\bar 6 = S_3$.

### 18.2.4. The Seven Crystal Systems and 14 Bravais Lattices

The symmetry of a lattice is determined by its cell parameters and the positions of the lattice points in the cell. Subject to the cell being a parallelepiped, there are only seven combinations of cell parameters with different symmetry, the seven **crystal systems** ([6.1.1](/6.1.1#def-1.3.3)). In order of symmetry they fall into three crystal families:

| Family | Crystal system | Cell parameters | Characteristic symmetry element | Point group of the lattice |
|---|---|---|---|---|
| High | Cubic | $a = b = c$, $\alpha = \beta = \gamma = 90^\circ$ | Four 3-fold axes | $O_{\mathrm{h}}$ ($m\bar3m$) |
| Intermediate | Hexagonal | $a = b \ne c$, $\alpha = \beta = 90^\circ$, $\gamma = 120^\circ$ | One 6-fold axis | $D_{6\mathrm{h}}$ ($6/mmm$) |
| Intermediate | Tetragonal | $a = b \ne c$, $\alpha = \beta = \gamma = 90^\circ$ | One 4-fold axis | $D_{4\mathrm{h}}$ ($4/mmm$) |
| Intermediate | Trigonal | $a = b = c$, $\alpha = \beta = \gamma \ne 90^\circ$ (rhombohedral cell) | One 3-fold axis | $D_{3\mathrm{d}}$ ($\bar3m$) |
| Low | Orthorhombic | $a \ne b \ne c$, $\alpha = \beta = \gamma = 90^\circ$ | Three mutually perpendicular 2-fold axes or mirror planes | $D_{2\mathrm{h}}$ ($mmm$) |
| Low | Monoclinic | $a \ne b \ne c$, two angles $90^\circ$ | One 2-fold axis or mirror plane | $C_{2\mathrm{h}}$ ($2/m$) |
| Low | Triclinic | $a \ne b \ne c$, $\alpha \ne \beta \ne \gamma$ | None | $C_{\mathrm{i}}$ ($\bar1$) |

In the table, "$\ne$" means "not required by symmetry", not that the values must differ. The rhombohedral cell of the trigonal system requires $\alpha \ne 60^\circ, 90^\circ, 109^\circ28'$: these three angles give the primitive cells of the face-centered cubic, simple cubic, and body-centered cubic lattices, which have higher symmetry. Conventions differ as to which two angles are $90^\circ$ in the monoclinic system; the current one takes $\boldsymbol{b}$ as the unique axis ($\alpha = \gamma = 90^\circ$).

Adding particular lattice points to the seven lattices without lowering their symmetry is called centering. A single face-centering is denoted $A$, $B$, or $C$ (points at the centers of the pair of faces perpendicular to $\boldsymbol{a}$, $\boldsymbol{b}$, or $\boldsymbol{c}$), body centering $I$, and all-face centering $F$; a primitive lattice without centering is $P$. Not every combination gives a new lattice. A centered triclinic lattice can always be redescribed with a smaller primitive triclinic cell; tetragonal $C$ is equivalent to a smaller tetragonal $P$, and tetragonal $F$ to tetragonal $I$; a cubic lattice cannot be centered on just one pair of faces, or it loses its 3-fold axes. The rhombohedral lattice of the trigonal system (denoted $R$) can also be described with a hexagonal cell by adding lattice points at $\frac13$ and $\frac23$ along the long diagonal, that is, at $(\frac23, \frac13, \frac13)$ and $(\frac13, \frac23, \frac23)$. Excluding all equivalent cases leaves 14 **Bravais lattices** (all 14 are illustrated in [6.1.1](/6.1.1#def-1.3.4)):

| Crystal system | Bravais lattices |
|---|---|
| Cubic | $cP$, $cI$, $cF$ |
| Tetragonal | $tP$, $tI$ |
| Orthorhombic | $oP$, $oC$, $oI$, $oF$ |
| Hexagonal | $hP$ |
| Trigonal | $hR$ |
| Monoclinic | $mP$, $mC$ |
| Triclinic | $aP$ |

A trigonal crystal may also use the hexagonal lattice $hP$ (α-quartz, for example), so crystal systems and lattice types do not correspond one to one. When classified by the symmetry of the lattice itself, $hP$ and $hR$ are called the hexagonal and rhombohedral lattice systems.

### 18.2.5. The 32 Crystallographic Point Groups and International Notation

By the crystallographic restriction theorem, only eight macroscopic symmetry elements can exist independently in a crystal: $1, 2, 3, 4, 6, m, \bar1, \bar4$ ($\bar3 = 3 + \bar1$ and $\bar6 = 3 + m$ are not independent).

**Definition 18.2.3 (Crystallographic Point Group)** The point groups that can be built from these macroscopic symmetry elements, consistently with the group axioms, and are compatible with a three-dimensional lattice are called **crystallographic point groups**. There are 32 of them, and they describe the macroscopic symmetry of crystals. Their international symbols constitute **Hermann–Mauguin notation**.

According to their characteristic symmetry elements, the 32 point groups are distributed among the seven crystal systems:

| Crystal system | Point groups (Schoenflies symbol / international symbol) |
|---|---|
| Triclinic | $C_1$ / $1$; $C_{\mathrm{i}}$ / $\bar1$ |
| Monoclinic | $C_2$ / $2$; $C_{\mathrm{s}}$ / $m$; $C_{2\mathrm{h}}$ / $2/m$ |
| Orthorhombic | $D_2$ / $222$; $C_{2\mathrm{v}}$ / $mm2$; $D_{2\mathrm{h}}$ / $mmm$ |
| Tetragonal | $C_4$ / $4$; $S_4$ / $\bar4$; $C_{4\mathrm{h}}$ / $4/m$; $D_4$ / $422$; $C_{4\mathrm{v}}$ / $4mm$; $D_{2\mathrm{d}}$ / $\bar42m$; $D_{4\mathrm{h}}$ / $4/mmm$ |
| Trigonal | $C_3$ / $3$; $S_6$ / $\bar3$; $D_3$ / $32$; $C_{3\mathrm{v}}$ / $3m$; $D_{3\mathrm{d}}$ / $\bar3m$ |
| Hexagonal | $C_6$ / $6$; $C_{3\mathrm{h}}$ / $\bar6$; $C_{6\mathrm{h}}$ / $6/m$; $D_6$ / $622$; $C_{6\mathrm{v}}$ / $6mm$; $D_{3\mathrm{h}}$ / $\bar6m2$; $D_{6\mathrm{h}}$ / $6/mmm$ |
| Cubic | $T$ / $23$; $T_{\mathrm{h}}$ / $m\bar3$; $O$ / $432$; $T_{\mathrm{d}}$ / $\bar43m$; $O_{\mathrm{h}}$ / $m\bar3m$ |

The last point group of each crystal system is the point group of the lattice of that system, and is called its holohedry. Molecules lack translational symmetry and can belong to any point group (such as $C_5$, $D_{5\mathrm{h}}$, or $I_{\mathrm{h}}$), but only these 32 can be the point group of a crystal.

International notation lists, in order, the symmetry elements along certain directions prescribed for each crystal system (the symmetry directions): a rotation axis (or inversion axis or screw axis) along the direction is written as a number, a mirror (glide) plane perpendicular to it as a letter, and when both are present they are written as a fraction, such as $4/m$ (a mirror plane perpendicular to a 4-fold axis).

| Crystal system | First position | Second position | Third position |
|---|---|---|---|
| Monoclinic | $\boldsymbol{b}$ | | |
| Orthorhombic | $\boldsymbol{a}$ | $\boldsymbol{b}$ | $\boldsymbol{c}$ |
| Tetragonal | $\boldsymbol{c}$ | $\boldsymbol{a}$ | $\boldsymbol{a}+\boldsymbol{b}$ |
| Trigonal and hexagonal (hexagonal axes) | $\boldsymbol{c}$ | $\boldsymbol{a}$ | $2\boldsymbol{a}+\boldsymbol{b}$ |
| Cubic | $\boldsymbol{a}$ | $\boldsymbol{a}+\boldsymbol{b}+\boldsymbol{c}$ | $\boldsymbol{a}+\boldsymbol{b}$ |

To write the international symbol of a point group, we first determine the crystal system from the cell parameters, then the symmetry directions, and finally write down the symmetry elements along them. For example, $T_{\mathrm{d}}$ (the site symmetry of the carbon atom in methane and in diamond) belongs to the cubic system: along $\boldsymbol{a}$ there is a $\bar4$ axis ($S_4$), along the body diagonal $\boldsymbol{a}+\boldsymbol{b}+\boldsymbol{c}$ a 3-fold axis, and perpendicular to the face diagonal $\boldsymbol{a}+\boldsymbol{b}$ a mirror plane ($\sigma_{\mathrm{d}}$), so $T_{\mathrm{d}} = \bar43m$. The second position of a cubic point group is always $3$ or $\bar3$, which identifies the cubic point groups. The full symbol of $O_{\mathrm{h}}$ is $\frac{4}{m}\bar3\frac{2}{m}$, abbreviated $m\bar3m$.

### 18.2.6. Space Groups

**Definition 18.2.4 (Space Group)** All the symmetry operations that map a crystal structure onto itself (lattice translations, point operations, and screw and glide operations) form a **group**, the **space group** of the crystal. It describes the microscopic symmetry of the crystal.

The symmetry elements of space groups are rotation axes, inversion axes, centers of symmetry, mirror planes, screw axes, glide planes, and the translations of the lattice itself. Fedorov and Schoenflies independently showed at the end of the nineteenth century that in three dimensions there are only 230 different ways of combining them: the 230 space groups. A space group has all the lattice translations as a normal **subgroup**, and what remains after "removing" the translations, the rotational part, is the point group of the crystal. One crystallographic point group can therefore be extended into several space groups: the lattice can be centered in different ways, rotation axes can be replaced by screw axes, and mirror planes by glide planes.

For example, a monoclinic crystal with point group $C_{2\mathrm{h}} = 2/m$ can belong to any of the following six space groups (the superscript of the Schoenflies symbol is a serial number):

| Schoenflies | International symbol (full) | International symbol (short) |
|---|---|---|
| $C_{2\mathrm{h}}^1$ | $P\,\frac{2}{m}$ | $P2/m$ |
| $C_{2\mathrm{h}}^2$ | $P\,\frac{2_1}{m}$ | $P2_1/m$ |
| $C_{2\mathrm{h}}^3$ | $C\,\frac{2}{m}$ | $C2/m$ |
| $C_{2\mathrm{h}}^4$ | $P\,\frac{2}{c}$ | $P2/c$ |
| $C_{2\mathrm{h}}^5$ | $P\,\frac{2_1}{c}$ | $P2_1/c$ |
| $C_{2\mathrm{h}}^6$ | $C\,\frac{2}{c}$ | $C2/c$ |

The international symbol of a space group begins with the lattice type ($P$, $A$/$B$/$C$, $I$, $F$, $R$), followed by the symmetry elements along the symmetry directions; below the fraction bar is the mirror or glide plane perpendicular to the axis above it. Some examples from this chapter: face-centered cubic metals and $\ce{NaCl}$ are $Fm\bar3m$, diamond is $Fd\bar3m$, hexagonal close-packed metals and graphite are $P6_3/mmc$, and zinc blende is $F\bar43m$.

The complete list of the 230 space groups, their equivalent positions, and information on their Brillouin zones are given in volume A of the International Tables for Crystallography and on the Bilbao Crystallographic Server ([www.cryst.ehu.es](https://www.cryst.ehu.es/)). The enumeration of the 230 space groups completed geometric crystallography: the microscopic symmetry of no crystal can lie outside them. In fact, most known crystal structures belong to only about 100 of them, and no more than 30 are common. The most common space group for organic molecular crystals is $P2_1/c$, whereas chiral biological macromolecules can only belong to the 65 space groups that contain no inversion or mirror planes ([7.6.10](/7.6.10#sec-10.1.5)).

## 18.3. Typical Crystal Structures

### 18.3.1. Close Packing of Equal Spheres

The most important structures of elemental crystals are close-packed ones ([6.1.4](/6.1.4#def-4.1.3)). Metallic bonding is neither directional nor saturable, so to use space as efficiently as possible and lower the potential energy, metal crystals often adopt **close packing**. We build it up layer by layer from a single layer:

- Close-packed layer: there is only one densest arrangement of equal spheres in a plane, a plane hexagonal lattice in which each sphere has six neighbors; each cell contains one sphere and two triangular holes (equivalent in a single layer).
- Close-packed bilayer: the spheres of the second layer sit above one set of holes of the first, again in only one way. The holes now divide into two classes: **tetrahedral holes** directly below a sphere of the second layer (or above a sphere of the first), and **octahedral holes** at positions with no sphere in either layer.
- Three layers: the third layer can be placed in two ways. Above the octahedral holes, the three layers occupy different positions, giving ABCABC… stacking, cubic close packing; above the tetrahedral holes, directly above the spheres of the first layer, gives ABAB… stacking, hexagonal close packing.
- Longer periods of four or more layers allow other sequences; the simplest is ABACABAC…, double hexagonal close packing.

![Stacking sequences of close-packed layers (schematic side view): cubic close packing ABC, hexagonal close packing AB, and double hexagonal close packing ABAC; A, B, and C denote the three projected positions of the sphere centers in a close-packed layer](./plots/stacking.py)

### 18.3.2. Common Metal Structures

Let the atomic radius be $r$. The parameters of the four common metal structures are as follows (unit cell diagrams are given in [6.1.4](/6.1.4#sec-4.1.2)):

| Structure | Cell parameters | Space group | Atoms per cell and fractional coordinates | Close-packed plane | Examples |
|---|---|---|---|---|---|
| **cubic close packing** (face-centered), denoted ccp or fcc | $a = 2\sqrt2\,r$ | $Fm\bar3m$ | 4: $(0,0,0)$, $(\frac12,\frac12,0)$, $(0,\frac12,\frac12)$, $(\frac12,0,\frac12)$ | $(111)$ | $\ce{Al}$, $\ce{Cu}$, $\ce{Ag}$, $\ce{Au}$, $\ce{Ni}$, $\ce{Pd}$, $\ce{Pt}$, γ-$\ce{Fe}$ |
| **hexagonal close packing**, denoted hcp | $a = 2r$, $c = \frac{2\sqrt6}{3}a \approx 1.633a$ | $P6_3/mmc$ | 2: $(0,0,0)$, $(\frac13,\frac23,\frac12)$ | $(0001)$ | $\ce{Be}$, $\ce{Mg}$, α-$\ce{Ti}$, $\ce{Co}$, $\ce{Zn}$, $\ce{Zr}$, $\ce{Ru}$, $\ce{Cd}$ |
| Double hexagonal close packing, denoted dhcp | $a = 2r$, $c = \frac{4\sqrt6}{3}a \approx 3.266a$ | $P6_3/mmc$ | 4: $(0,0,0)$, $(\frac13,\frac23,\frac14)$, $(0,0,\frac12)$, $(\frac23,\frac13,\frac34)$ | $(0001)$ | Some lanthanides and actinides such as $\ce{La}$ and $\ce{Ce}$ (and $\ce{Am}$) |
| **body-centered cubic packing**, denoted bcc, not a close packing | $a = \frac{4}{\sqrt3}r$ | $Im\bar3m$ | 2: $(0,0,0)$, $(\frac12,\frac12,\frac12)$ | None | All alkali metals at ambient conditions, α-$\ce{Fe}$, $\ce{Cr}$, $\ce{Mo}$, $\ce{W}$ |

The $c/a$ ratio of hcp follows from the regular tetrahedron: one sphere of layer A and the three spheres of layer B touching it form a regular tetrahedron of edge $2r$, whose height $2r\sqrt{2/3}$ is the layer spacing, and $c$ is twice the layer spacing. The $c/a$ values of real hcp metals deviate from the ideal one ($\ce{Mg}$ 1.624, $\ce{Zn}$ 1.856), showing that atoms are not really rigid spheres.

Several further points about fcc and hcp are worth knowing:

- Both have a **packing efficiency** of $\frac{\pi}{3\sqrt2} \approx 74.05\%$, the maximum attainable for equal spheres (the Kepler conjecture, proved by Hales in 1998).
- Both have a **coordination number** of 12.
- In both, the ratio of atoms : tetrahedral holes : octahedral holes is $1 : 2 : 1$. In the fcc cell the 8 tetrahedral holes are at positions such as $(\frac14,\frac14,\frac14)$ (the centers of the 8 small cubes), and the 4 octahedral holes are at the body center $(\frac12,\frac12,\frac12)$ and at the midpoints of the 12 edges (each edge center being shared by 4 cells).

The coordination number of bcc is 8 (with 6 next-nearest neighbors only 15% farther away), its packing efficiency is $\frac{\sqrt3\pi}{8} \approx 68.02\%$, slightly lower than that of fcc and hcp, and its holes are more numerous.

### 18.3.3. Sodium under Pressure and Electrides

Crystal structures can change with pressure in unexpected ways. According to the free-electron picture, compression should make the valence electrons more delocalized and the metallic character stronger. Theoretical work in 2001 predicted, however, that alkali metals could become insulators at sufficiently high pressure. In 2009, Ma Yanming and co-workers showed by experiment and first-principles calculation that sodium transforms at about $200\,\mathrm{GPa}$ into a transparent, dense insulating phase with a band gap of about $1.3\,\mathrm{eV}$, which increases with pressure and is predicted to reach about $6.5\,\mathrm{eV}$ at about $600\,\mathrm{GPa}$. In this phase the $\ce{Na}$ atoms form a double-hexagonal lattice, and the **Pauli repulsion** of the inner-shell electrons of the ion cores squeezes the valence electrons out of the regions where atoms are closest and localizes them in the voids of the lattice. The electrons in the voids play the role of anions. Such compounds are called *electrides*.

Electrides do not occur only under high pressure. In the blue solutions of sodium in liquid ammonia, the electrons are solvated by ammonia like anions. Adding a crown ether or cryptand to complex $\ce{Na+}$ and evaporating gives solid electrides, but they are unstable at room temperature. Room-temperature-stable electrides have also been synthesized, for example $\ce{[Ca24Al28O64]^4+}(\mathrm{e}^-)_4$, obtained by replacing the oxide ions in the cages of the calcium aluminate $\ce{12CaO*7Al2O3}$ with electrons.

### 18.3.4. The Elemental Forms of Carbon

The two classic forms of carbon represent two modes of bonding:

- Diamond: each carbon forms covalent bonds to 4 carbons with $\mathrm{sp}^3$ hybridization; it is a covalent network crystal with space group $Fd\bar3m$. It can be viewed as a face-centered cubic lattice with a two-carbon motif (at $(0,0,0)$ and $(\frac14,\frac14,\frac14)$), and its conventional cell contains 8 carbon atoms.
- Graphite: within a layer, $\mathrm{sp}^2$ carbons form a network of six-membered rings (**graphene**, [6.1.14](/6.1.14)), and the layers are held together by van der Waals forces; it is a crystal with mixed bonding. The common hexagonal graphite with ABAB stacking has space group $P6_3/mmc$.

The electronic structures of both are discussed with band theory in [6.2.19](/6.2.19#sec-19.6).

### 18.3.5. Binary Compounds

The table below lists the most typical AX and $\mathrm{AX_2}$ structures ([6.1.4](/6.1.4#sec-4.3.3) gives unit cell diagrams of $\ce{NaCl}$, $\ce{CsCl}$, zinc blende, fluorite, and rutile):

| Structure type | Space group (lattice) | Coordination number and local symmetry | Description | Examples |
|---|---|---|---|---|
| $\ce{NaCl}$ type (rock salt) | $Fm\bar3m$ (cF) | A and X both 6, $O_{\mathrm{h}}$ | X in a face-centered cubic array, A in all octahedral holes | Most alkali metal halides (except $\ce{CsCl}$, $\ce{CsBr}$, $\ce{CsI}$), alkaline earth chalcogenides, 1:1 transition metal nitrides and carbides such as $\ce{ScN}$ and $\ce{TiC}$ |
| $\ce{CsCl}$ type | $Pm\bar3m$ (cP) | A and X both 8, $O_{\mathrm{h}}$ | A at the body center of a simple cubic lattice of X; A and X have similar radii ($r(\ce{Cs+}) = 167\,\mathrm{pm}$, $r(\ce{Cl-}) = 181\,\mathrm{pm}$) | $\ce{CsBr}$, $\ce{CsI}$; **intermetallic compounds** such as $\ce{AlCo}$, $\ce{AgZn}$, $\ce{MgCe}$, $\ce{RuAl}$ |
| Zinc blende type | $F\bar43m$ (cF) | A and X both 4, $T_{\mathrm{d}}$ | X in a face-centered cubic array, A in half of the tetrahedral holes; diamond with its two sets of carbon atoms replaced by two elements | II–VI semiconductors such as $\ce{ZnS}$, $\ce{ZnSe}$, $\ce{CdTe}$ and III–V semiconductors such as $\ce{GaAs}$, $\ce{InSb}$; cubic $\ce{BN}$ |
| Wurtzite type | $P6_3mc$ (hP) | A and X both 4, $C_{3\mathrm{v}}$ | X hexagonally close packed, A in half of the tetrahedral holes; derived from hexagonal diamond (lonsdaleite) | α-$\ce{ZnS}$, $\ce{ZnO}$, $\ce{GaN}$, $\ce{AlN}$, hexagonal $\ce{BN}$ (w-BN) |
| Fluorite type ($\ce{CaF2}$) | $Fm\bar3m$ (cF) | A 8 ($O_{\mathrm{h}}$), X 4 ($T_{\mathrm{d}}$) | A in a face-centered cubic array, X in all tetrahedral holes | $\ce{CaF2}$, $\ce{BaF2}$, $\ce{ZrO2}$ (high-temperature phase), $\ce{CeO2}$, $\ce{UO2}$ |
| Antifluorite type | $Fm\bar3m$ (cF) | A 4, X 8 | Cation and anion positions exchanged relative to fluorite, composition $\mathrm{A_2X}$ | Alkali metal oxides and sulfides such as $\ce{Li2O}$, $\ce{K2O}$; $\ce{Mg2Si}$ |
| Rutile type | $P4_2/mnm$ (tP) | A 6 (distorted octahedron, $D_{2\mathrm{h}}$), X 3 ($C_{2\mathrm{v}}$) | $\mathrm{AX_6}$ octahedra share edges to form chains along $\boldsymbol{c}$, with chains linked by shared corners | $\ce{TiO2}$, $\ce{MgF2}$, $\ce{ZnF2}$, $\ce{CrO2}$, $\ce{RuO2}$, $\ce{IrO2}$, $\ce{VO2}$ (high-temperature phase) |

Zinc blende and wurtzite differ only in the stacking of the close-packed layers (ABC versus AB), their energies are very close, and many compounds adopt both: α-$\ce{ZnS}$ (wurtzite) and β-$\ce{ZnS}$ (zinc blende), c-BN (zinc blende) and w-BN (wurtzite). Which is more stable depends on the compound and the conditions. Besides rutile, $\ce{TiO2}$ has two other common polymorphs, anatase and brookite.

### 18.3.6. Ternary Compounds and Ice

- Perovskite type $\mathrm{ABX_3}$ (ideal structure $Pm\bar3m$): regular $\mathrm{BX_6}$ octahedra share corners to form a three-dimensional framework, with B 6-coordinate ($O_{\mathrm{h}}$). The larger A cations occupy the cavities of the framework with coordination number 12, mainly to balance the charge. The name comes from the mineral $\ce{CaTiO3}$ (which itself has an orthorhombically distorted structure with tilted octahedra). Distortions such as octahedral tilting and off-center B ions produce many derived structures; many ternary oxides ($\ce{SrTiO3}$, $\ce{BaTiO3}$), halides, and photovoltaic materials such as the organic–inorganic hybrid perovskite $\ce{CH3NH3PbI3}$ adopt the perovskite structure or a derivative.
- Spinel type $\mathrm{AB_2X_4}$ ($Fd\bar3m$, the same space group as diamond): X is usually $\ce{O}$ or $\ce{S}$, in a face-centered cubic close packing; the divalent A occupies $\frac18$ of the tetrahedral holes (coordination number 4, $T_{\mathrm{d}}$) and the trivalent B occupies $\frac12$ of the octahedral holes (coordination number 6, $O_{\mathrm{h}}$). The name comes from the mineral spinel $\ce{MgAl2O4}$; natural spinels often contain substituents such as $\ce{Fe}$, $\ce{Zn}$, $\ce{Mn}$, and $\ce{Cr}$, giving a range of colors, and can be cut as gems.
- Inverse spinel type $\mathrm{B(AB)X_4}$: half of the B ions occupy tetrahedral holes, and the other half share the octahedral holes with A. Magnetite $\ce{Fe3O4}$ is a typical inverse spinel: $\ce{Fe^3+}(\ce{Fe^2+}\ce{Fe^3+})\ce{O4}$. The choice between normal and inverse spinel is related to the **crystal field stabilization energy** of the octahedral sites ([6.2.13](/6.2.13)): $\ce{Fe^2+}$ ($\mathrm{d}^6$) has a stabilization energy in octahedral coordination, while high-spin $\ce{Fe^3+}$ ($\mathrm{d}^5$) has none, so $\ce{Fe^2+}$ goes into the octahedral holes.
- Other ternary structures include the Heusler intermetallics $\mathrm{X_2YZ}$ ($Fm\bar3m$) and the half-Heusler compounds XYZ, and the chalcopyrite type ($\ce{CuFeS2}$, $I\bar42d$, which can be viewed as two zinc blende cells stacked along $\boldsymbol{c}$, adopted by a series of ternary semiconductors).

Water looks simple, but more than twenty crystalline solid phases have been found, each stable at different temperatures and pressures. Ordinary ice at ambient pressure is ice Ih: the oxygen atoms form the same tetrahedral network as one kind of atom in wurtzite, each water molecule is hydrogen bonded to four neighbors, and the hydrogen positions are disordered (subject to the ice rules that each oxygen has two near and two far hydrogens). Water can also form two-dimensional ice phases on hydrophobic surfaces such as metals and graphite, for example a two-dimensional hexagonal ice built from a double layer of six-membered rings on $\ce{Au}(111)$.

## 18.4. Representation of Lattice Planes

### 18.4.1. Miller Indices

The lattice points of a crystal can be divided into sets of parallel, equally spaced planes; each such set is a **family of lattice planes** ([5.4.2](/5.4.2#def-2.5.1)). Miller indices label the orientation of a family of lattice planes.

**Definition 18.4.1 (Miller Indices)** Take the lattice vectors of the cell as a coordinate system, take the intercepts of a plane on the three crystallographic axes (in units of $a$, $b$, and $c$), form their reciprocals, and reduce them to coprime integers $h, k, l$, written $(hkl)$. These are the **Miller indices** of the plane. A plane parallel to an axis has an intercept $\infty$ and a corresponding index 0; a negative index is written with a bar over the number, so $(\bar110)$ means $h = -1$.

For example, the plane with intercepts $1, \infty, \infty$ is $(100)$, that with $1, 1, \infty$ is $(110)$, that with $1, 1, 1$ is $(111)$, and for intercepts $\frac12, 1, \infty$ the reciprocals are $2, 1, 0$, that is, $(210)$. The symbol $(hkl)$ refers to the whole family of parallel planes. The one closest to the origin (but not through it) meets the three axes at $\boldsymbol{a}/h$, $\boldsymbol{b}/k$, and $\boldsymbol{c}/l$; $(hkl)$ and $(\bar h\bar k\bar l)$ denote the same family.

![The (100), (110), (111), and (210) planes in a cubic unit cell and their intercepts on the three crystallographic axes](./plots/miller-planes.py)

Several related symbols are used with Miller indices:

| Symbol | Meaning | Example (cubic system) |
|---|---|---|
| $(hkl)$ | A family of parallel planes | $(100)$ |
| $\{hkl\}$ | All planes equivalent to $(hkl)$ by crystal symmetry (not necessarily parallel) | $\{100\}$ includes $(100)$, $(010)$, $(001)$, $(\bar100)$, $(0\bar10)$, $(00\bar1)$ |
| $[uvw]$ | A crystal direction, that of the vector $u\boldsymbol{a} + v\boldsymbol{b} + w\boldsymbol{c}$ | $[111]$ is the body diagonal |
| $\langle uvw\rangle$ | All directions equivalent to $[uvw]$ by symmetry | $\langle100\rangle$ includes the six cube edge directions |

In the cubic system $[hkl]$ is perpendicular to $(hkl)$, so $[111]$ is the normal to the $(111)$ plane; in a general crystal system this is not so, and the normal to $(hkl)$ is given by the reciprocal lattice vector $h\boldsymbol{b}_1 + k\boldsymbol{b}_2 + l\boldsymbol{b}_3$ ([6.2.19](/6.2.19#sec-19.5), [7.6.10](/7.6.10#sec-10.2.2)).

### 18.4.2. Miller–Bravais Indices of the Hexagonal System

In the hexagonal system, $\boldsymbol{a}_1$ and $\boldsymbol{a}_2$ make an angle of $120^\circ$, and only two of the three equivalent axes $\boldsymbol{a}_1$, $\boldsymbol{a}_2$, and $\boldsymbol{a}_3 = -(\boldsymbol{a}_1 + \boldsymbol{a}_2)$ are used as crystallographic axes, so symmetry-equivalent planes do not look equivalent in Miller indices.

**Definition 18.4.2 (Miller–Bravais Indices)** In the hexagonal system, take the reciprocals of the intercepts of a plane on the four axes $\boldsymbol{a}_1$, $\boldsymbol{a}_2$, $\boldsymbol{a}_3 = -(\boldsymbol{a}_1 + \boldsymbol{a}_2)$, and $\boldsymbol{c}$, and write them $(hkil)$. These are the **Miller–Bravais indices**. The third index is redundant:

$$
i = -(h + k).
$$

Since the 3-fold axis permutes $\boldsymbol{a}_1 \to \boldsymbol{a}_2 \to \boldsymbol{a}_3$ cyclically, cyclic permutations of $h, k, i$ (and exchanges, combined with other symmetry operations) give equivalent planes, which can be seen at a glance. For example, the Miller indices $(112)$, $(1\bar22)$, and $(\bar212)$ are three symmetry-equivalent planes; in Miller–Bravais notation they are $(11\bar22)$, $(1\bar212)$, and $(\bar2112)$, whose first three indices are cyclic permutations of one another. The close-packed plane $(001)$ of hexagonal close packing is written $(0001)$.

### 18.4.3. Close-Packed Planes and Low-Index fcc Faces

A lattice plane is called close packed if every layer, viewed along its normal, is a close-packed layer. In fcc the close-packed planes are $\{111\}$ (four sets, not parallel to one another, corresponding to the four body diagonals of the cube), and in hcp and dhcp they are $(0001)$.

Surface chemistry most often studies the three low-index faces of fcc metals, which differ in their surface atomic arrangements and surface unit cells (the smallest repeating unit of the surface). Let the nearest-neighbor distance be $d = a/\sqrt2$:

| Face | Surface atomic arrangement | Surface unit cell | Coordination number of surface atoms (12 in the bulk) |
|---|---|---|---|
| $(111)$ | Hexagonal, close-packed layer | $d \times d$, $\gamma = 120^\circ$ | 9 |
| $(100)$ | Square | $d \times d$, $\gamma = 90^\circ$ | 8 |
| $(110)$ | Rectangular, with troughs between rows of atoms along $[1\bar10]$ | $d \times a$, $\gamma = 90^\circ$ | 7 |

The lower the coordination number of a surface atom, the higher the surface energy and, in general, the higher the chemical activity ([6.2.20](/6.2.20)). The positions of adsorbates on a surface have conventional names: the top site, directly above one surface atom; the bridge site, between two neighboring atoms; and the hollow site, between three or four atoms. On fcc$(111)$ there are two kinds of threefold hollow: one with an atom of the second layer directly below, called the hcp hollow, and one with no atom in the second layer but one in the third, called the fcc hollow (an adsorbate occupying them continues the hcp or the fcc stacking sequence, respectively). The hollow of fcc$(100)$ is fourfold, and the bridge sites of fcc$(110)$ divide into short bridges along the atomic rows and long bridges across the troughs.

![Top views of fcc(100), fcc(110), and fcc(111) (dark: surface layer; light: second layer), with surface unit cells and adsorption sites. Right: the overlayer of Ni(100)-c(2×2)-CO; the p(1×1) cell is black, the c(2×2) cell purple, and the equivalent primitive cell (√2×√2)R45° red](./plots/fcc-surfaces.py)

### 18.4.4. Surface Reconstruction and Wood Notation

When a crystal is cleaved along a lattice plane, the surface atoms lose some of their neighbors and often move away from their bulk positions.

**Definition 18.4.3 (Surface Reconstruction)** A rearrangement of the surface atoms that gives the surface a translational period different from that of the corresponding plane in the bulk is called **surface reconstruction**. Motion of the surface atoms only along the normal, with unchanged period, is called surface relaxation.

Examples are the $(7\times7)$ reconstruction of $\ce{Si}(111)$, the $(1\times2)$ missing-row reconstruction of $\ce{Pt}(110)$, in which every other row of atoms is absent, and the herringbone reconstruction of $\ce{Au}(111)$. Atoms or molecules adsorbed on a surface also often form ordered overlayers with periods different from that of the substrate. Both are abbreviated with Wood notation.

**Definition 18.4.4 (Wood Notation)** Reconstructions and adsorption structures of a lattice plane are written

$$
\mathrm{Sub}(hkl)\text{-}\kappa(m \times n)\mathrm{R}\sigma\text{-}\eta\,\mathrm{Ads},
$$
which is called **Wood notation**. Here $\mathrm{Sub}$ is the chemical formula of the substrate and $(hkl)$ the Miller indices of the face; $(m \times n)$ indicates that the cell of the surface structure is $m$ times and $n$ times as long as the substrate surface cell along its two lattice vectors $\boldsymbol{a}_1$ and $\boldsymbol{a}_2$; $\mathrm{R}\sigma$ indicates that this cell is rotated by the angle $\sigma$ relative to the substrate cell (omitted if not rotated); $\kappa$ is $\mathrm{p}$ (primitive cell, often omitted) or $\mathrm{c}$ (an extra lattice point at the center of the $m \times n$ cell); $\mathrm{Ads}$ is the adsorbate and $\eta$ its number or coverage (optional).

The primitive cell corresponding to a centered cell $\mathrm{c}(m\times n)$ is spanned by $\frac12(m\boldsymbol{a}_1 + n\boldsymbol{a}_2)$ and $\frac12(-m\boldsymbol{a}_1 + n\boldsymbol{a}_2)$. For example, on the square fcc$(100)$ surface, the primitive vectors of $\mathrm{c}(2\times2)$ are $\boldsymbol{a}_1 + \boldsymbol{a}_2$ and $-\boldsymbol{a}_1 + \boldsymbol{a}_2$, of length $\sqrt2 d$ and rotated by $45^\circ$, so $\mathrm{c}(2\times2) = (\sqrt2\times\sqrt2)\mathrm{R}45^\circ$. Some examples:

- $\ce{Ni}(100)$-$\mathrm{c}(2\times2)$-$\ce{CO}$: $\ce{CO}$ occupies the top sites of every other $\ce{Ni}$ atom, with a coverage of $\frac12$ monolayer (right panel above);
- $\ce{Cu}(111)$-$(4\times4)$-$\ce{C60}$: each $\ce{C60}$ occupies $4\times4$ surface cells;
- $(\sqrt3\times\sqrt3)\mathrm{R}30^\circ$ is a common structure for $\frac13$ monolayer coverage on fcc$(111)$;
- $\ce{Si}(111)$-$(7\times7)$ denotes only a reconstruction, with no adsorbate.

Wood notation applies only when the angle between the overlayer cell vectors is the same as that of the substrate cell. More general structures use matrix notation, which writes the lattice vectors of the overlayer as linear combinations of those of the substrate.

## Summary

| Topic | Key points |
|---|---|
| Lattices and translation groups | Periodic structure = lattice + motif; the translations of a lattice form an infinite abelian group (Definition 18.1.1); line, plane, and space lattices; 5 plane Bravais lattices |
| Unit cell | Cell parameters $a, b, c;\ \alpha, \beta, \gamma$ plus the fractional coordinates of the atoms; a unit cell is not the lattice cell (the lattice of $\ce{NaCl}$ is face-centered cubic) |
| Macroscopic symmetry | Crystallographic restriction theorem: only 1-, 2-, 3-, 4-, and 6-fold axes (Theorem 18.2.1); quasicrystals have long-range order without translational symmetry; 8 independent macroscopic symmetry elements form 32 crystallographic point groups (Definition 18.2.3); international symbols are written by symmetry direction |
| Microscopic symmetry | Screw axes $n_m$ (Definition 18.2.1) and glide planes $a, b, c, n, d$ (Definition 18.2.2); 7 crystal systems, 14 Bravais lattices; 230 space groups (Definition 18.2.4) |
| Structures of elements | fcc and hcp (74.05%, coordination number 12, atoms : tetrahedral holes : octahedral holes = 1 : 2 : 1), dhcp, bcc (68.02%, coordination number 8); diamond and graphite; the electride phase of sodium at high pressure |
| Structures of compounds | AX: rock salt, $\ce{CsCl}$, zinc blende, wurtzite; $\mathrm{AX_2}$: fluorite, antifluorite, rutile; ternary: perovskite, spinel and inverse spinel |
| Lattice planes | Miller indices $(hkl)$, $\{hkl\}$, $[uvw]$, $\langle uvw\rangle$ (Definition 18.4.1); hexagonal Miller–Bravais indices $(hkil)$, $i = -(h+k)$ (Definition 18.4.2); fcc close-packed planes $\{111\}$ |
| Surfaces | Surface unit cells and adsorption sites of fcc(111)/(100)/(110) (top, bridge, hollow); surface reconstruction (Definition 18.4.3) and Wood notation (Definition 18.4.4), $\mathrm{c}(2\times2) = (\sqrt2\times\sqrt2)\mathrm{R}45^\circ$ |

## Questions

1. Why is the lattice of $\ce{CsCl}$ simple cubic rather than body-centered cubic? How many lattice points are there in the $\ce{NaCl}$ unit cell?

   **Answer** A body-centered cubic lattice requires the environments of the body center and the corners to be identical, that is, related by the translation $(\frac12,\frac12,\frac12)$. In $\ce{CsCl}$ the body center is occupied by $\ce{Cs+}$ and the corners by $\ce{Cl-}$, so this translation is not a symmetry operation; the lattice is therefore simple cubic, with one $\ce{Cs+}$–$\ce{Cl-}$ pair as the motif. The cubic cell of $\ce{NaCl}$ contains 4 formula units of $\ce{NaCl}$; its lattice is face-centered cubic with 4 lattice points, each representing one $\ce{Na+}$–$\ce{Cl-}$ pair.
2. Write down the fractional coordinates of all tetrahedral and octahedral holes in the fcc unit cell, and verify that atoms : tetrahedral holes : octahedral holes $= 1 : 2 : 1$.

   **Answer** The tetrahedral holes lie at the centers of the 8 small cubes into which the cubic cell divides: $(\frac14,\frac14,\frac14)$, $(\frac34,\frac14,\frac14)$, $(\frac14,\frac34,\frac14)$, $(\frac14,\frac14,\frac34)$, $(\frac34,\frac34,\frac14)$, $(\frac34,\frac14,\frac34)$, $(\frac14,\frac34,\frac34)$, $(\frac34,\frac34,\frac34)$, 8 in all, all inside the cell. The octahedral holes are at the body center $(\frac12,\frac12,\frac12)$ and the midpoints of the 12 edges, such as $(\frac12,0,0)$, $(0,\frac12,0)$, $(0,0,\frac12)$; an edge center is shared by 4 cells and contributes $12 \times \frac14 = 3$, giving 4 in total. The cell contains 4 atoms, so the ratio is $4 : 8 : 4 = 1 : 2 : 1$.
3. Derive the packing efficiency of bcc and the ideal axial ratio $c/a$ of hcp.

   **Answer** In bcc the atoms touch along the body diagonal: $\sqrt3 a = 4r$. The cell contains 2 atoms, and the packing efficiency is $2\cdot\frac43\pi r^3/a^3 = \frac{8\pi}{3}\cdot\frac{3\sqrt3}{64} = \frac{\sqrt3\pi}{8} \approx 0.6802$. In hcp, one atom of layer A and the three atoms of layer B above it form a regular tetrahedron of edge $a = 2r$, with height $\sqrt{2/3}\,a$, the layer spacing; $c$ spans two layers, so $c = 2\sqrt{2/3}\,a = \frac{2\sqrt6}{3}a \approx 1.633a$.
4. Why are $\bar3$ and $\bar6$ not counted as independent macroscopic symmetry elements?

   **Answer** The powers of $\bar3$ (rotation by $120^\circ$ followed by inversion) include $3$ and $\bar1$: $\bar3^2 = C_3^2$ and $\bar3^3 = i$, and conversely $3$ and $i$ generate $\bar3$, so $\bar3 = 3 + \bar1$ (that is, the group $S_6 = C_3 \times C_{\mathrm{i}}$). Similarly, $\bar6$ (rotation by $60^\circ$ followed by inversion) $= 3 + m$, where $m$ is perpendicular to the 3-fold axis (that is, the group $S_3 = C_{3\mathrm{h}}$). But $\bar4$ cannot be decomposed: $\bar4^2 = C_2$, and its group $S_4$ contains neither an inversion nor a mirror plane, so $\bar4$ is independent.
5. A plane has intercepts $2a$, $3b$, and $6c$ on the $\boldsymbol{a}$, $\boldsymbol{b}$, and $\boldsymbol{c}$ axes. Find its Miller indices. In the hexagonal system, what are the Miller–Bravais indices of the plane $(1\bar10)$?

   **Answer** The reciprocals of the intercepts are $\frac12, \frac13, \frac16$; multiplying by 6 gives $3, 2, 1$, that is, $(321)$. In the hexagonal system $i = -(h+k) = -(1-1) = 0$, so $(1\bar10)$ is written $(1\bar100)$. It is related to $(10\bar10)$, $(01\bar10)$, and so on by cyclic permutations of $h, k, i$, and they form the set of $\{10\bar10\}$ prism planes.
6. On an fcc$(111)$ surface, an adsorbate at $\frac13$ monolayer forms a $(\sqrt3\times\sqrt3)\mathrm{R}30^\circ$ structure. Explain the meaning of this symbol and verify the coverage.

   **Answer** Both lattice vectors of the overlayer cell are $\sqrt3$ times as long as the substrate vectors and are rotated by $30^\circ$ relative to them; for example, take $\boldsymbol{a}_1 + \boldsymbol{a}_2$ and $-\boldsymbol{a}_1 + 2\boldsymbol{a}_2$ (when $\boldsymbol{a}_1$ and $\boldsymbol{a}_2$ make $60^\circ$, $\lvert\boldsymbol{a}_1 + \boldsymbol{a}_2\rvert = \sqrt3 d$ and the direction is at $30^\circ$ to $\boldsymbol{a}_1$). The overlayer cell has an area $(\sqrt3)^2 = 3$ times that of the substrate cell; each overlayer cell contains one adsorbate and 3 surface atoms, so the coverage is $\frac13$.
