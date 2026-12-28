---
title: Electronic Structure of Periodic Systems
description: "Band theory built in the language of molecular orbitals: from the Hückel solution of an n-membered ring to Bloch functions and dispersion relations, band widths and directions; density of states, s–p mixing, and numerical solution for bands; band analysis of the Pt(CN)₄²⁻ chain and the cohesive energies of transition metals; band folding in supercells and the Peierls distortion; the reciprocal lattice, Brillouin zones, and Fermi surfaces; the electronic structures of graphene, h-BN, diamond, and zinc blende."
source_hash: 44089352bac6
---

Chapter [6.2.18](/6.2.18) describes the geometry and symmetry of periodic structures; this chapter studies the electrons in them. Physicists obtain **energy bands** by starting from nearly free electrons or a periodic potential ([5.5.6](/5.5.6#sec-6.2)). Chemists can instead regard a one-dimensional crystal as an infinitely large ring molecule and, starting from the **Hückel molecular orbital method** ([6.2.12](/6.2.12)), construct the "molecular orbitals" of the crystal with the **projection operators** of the translation group. Both routes lead to the same mathematics (the **tight-binding model**), but the chemical language ties bands directly to bonding and antibonding: the width of a band reflects the overlap between orbitals, its direction reflects their symmetry, and its filling determines the strength of the bonding. We first develop the concepts of bands, dispersion, and density of states in one dimension (19.1, 19.2) and use them to analyze the structures and properties of real systems qualitatively (19.3), discuss supercells and the Peierls distortion (19.4), then generalize to reciprocal space, Brillouin zones, and Fermi surfaces in three dimensions (19.5), and finally analyze typical crystals such as graphene and diamond (19.6). These tools underlie the analysis of surface adsorption and catalysis in the next two chapters ([6.2.20](/6.2.20), [6.2.21](/6.2.21)).

## 19.1. From Molecular Orbitals to Energy Bands

### 19.1.1. An Infinitely Large Ring

Consider a one-dimensional periodic system (a line lattice), in which each lattice point may carry any structural unit, such as an H atom or a CH unit. We join the two ends of this infinitely long chain and regard it as an infinitely large ring molecule: when the ring is large enough, no part of it feels the curvature. This amounts to imposing **periodic boundary conditions** (Born–von Kármán boundary conditions) on the chain.

Start with the simplest case, in which each unit contributes one atomic orbital and the atoms are equally spaced, for example a hypothetical one-dimensional hydrogen chain (one $1\mathrm{s}$ orbital per H) or a hypothetical polyacetylene π system with equal bond lengths (one $2\mathrm{p}_\pi$ orbital per C). For an $n$-membered ring (symmetry $D_{n\mathrm{h}}$) we need only the $n$ one-dimensional irreducible representations of its cyclic subgroup $C_n$. The **character** of $C_n^p$ in the $j$th irreducible representation is $\mathrm{e}^{2\pi\mathrm{i}pj/n}$ ([6.2.10](/6.2.10)); applying the projection operator ([6.2.11](/6.2.11#sec-11.3.1)) to one atomic orbital $\phi_0$ gives all $n$ molecular orbitals:

$$
\psi_j = \frac{1}{\sqrt n}\sum_{p=0}^{n-1}\mathrm{e}^{2\pi\mathrm{i}pj/n}\,\hat{C}_n^p\phi_0 = \frac{1}{\sqrt n}\sum_{p=0}^{n-1}\mathrm{e}^{2\pi\mathrm{i}pj/n}\,\phi_p,
\qquad j = 0, \pm1, \pm2, \dots,
$$
where $\phi_p = \hat{C}_n^p\phi_0$ is the orbital on the $p$th atom and $j$ runs over $n$ consecutive integers: $\lvert j\rvert \le \frac{n-1}{2}$ for odd $n$ and $-\frac n2 < j \le \frac n2$ for even $n$. The value $j = 0$ corresponds to the totally symmetric representation $A$, and for even $n$, $j = \frac n2$ corresponds to $B$.

Each irreducible representation occurs only once, so the $\psi_j$ are directly the molecular orbitals in the Hückel approximation, with no **secular equation** left to solve. Keeping only the **resonance integral** $\beta$ between neighboring atoms and neglecting the **overlap integral**, the energies are

$$
E_j = \langle\psi_j|\hat{H}|\psi_j\rangle = \alpha + \beta\left(\mathrm{e}^{2\pi\mathrm{i}j/n} + \mathrm{e}^{-2\pi\mathrm{i}j/n}\right) = \alpha + 2\beta\cos\frac{2\pi j}{n}.
\tag{19.1}
$$
The states $\psi_j$ and $\psi_{-j}$ are degenerate and can be combined into real functions (of $\cos$ and $\sin$ type). The lowest has $j = 0$, $E_0 = \alpha + 2\beta$, and in $\psi_0 = n^{-1/2}\sum_p\phi_p$ all atomic orbitals are in phase, which for s or $\mathrm{p}_\pi$ orbitals is fully bonding. For even $n$ the highest has $j = \frac n2$, $E = \alpha - 2\beta$, and in $\psi = n^{-1/2}\sum_p(-1)^p\phi_p$ neighboring orbitals are all out of phase, which is fully antibonding. The orbitals in between are ordered by the node theorem ([6.2.2](/6.2.2)): starting from the fully bonding orbital, the number of phase reversals increases and the energy rises until the orbital is fully antibonding. The levels $\alpha + 2\beta$, $\alpha + \beta$ (doubly degenerate), $\alpha - \beta$ (doubly degenerate), and $\alpha - 2\beta$ of benzene ($n = 6$) are just a special case of Eq. (19.1) ([6.5.2](/6.5.2)).

### 19.1.2. Wave Vector, Dispersion and the Brillouin Zone

As $n \to \infty$, the levels of Eq. (19.1) become ever more dense in $[\alpha + 2\beta, \alpha - 2\beta]$, and drawn as a molecular orbital energy level diagram they become an unresolvable continuous band (figure (a) below). It is better to regard the energy as a function of a continuous variable. Let the lattice parameter be $a$ and define the **wave vector**

$$
k \equiv \frac{2\pi j}{na},
$$
which varies quasi-continuously as $n \to \infty$; Eq. (19.1) becomes

$$
E(k) = \alpha + 2\beta\cos ka.
\tag{19.2}
$$
This curve is one energy band. The dependence $E(k)$ of the energy on $k$ is the **dispersion relation** of the band, and the $E(k)$ curves of all bands together form the *band structure*. From the range of $j$,

$$
-\frac{\pi}{a} < k \le \frac{\pi}{a},
$$
and this interval contains all distinct values of $k$: without restriction on $k$, $E(k)$ is periodic with period $2\pi/a$, and $k$ and $k + 2\pi/a$ describe the same state. This interval is the first **Brillouin zone**, and the space in which $k$ lives is called *reciprocal space*. Since $E(k) = E(-k)$, band diagrams usually show only $0 \le k \le \pi/a$.

The quantity $k$ has two meanings:

- Since $j$ labels the irreducible representations of $C_n$, $k$ labels the **irreducible representation** of the translation group to which a band wave function of a periodic system belongs, that is, its symmetry. The translation group is an infinite abelian group with infinitely many irreducible representations, so a continuous variable is needed as a label.
- Since $j$ also corresponds to the number of nodes of a molecular orbital, $k$ reflects the number of nodes of the band wave function: for s orbitals, there is no node at $k = 0$, and at $k = \pi/a$ there is a node between every pair of neighboring atoms. But "larger $k$, more nodes, higher energy" does not always hold; it depends on the orbitals that make up the band (§19.1.5).

The wave functions within a band are called *crystal orbitals* (also band orbitals).

![From the Hückel ring to a one-dimensional band. (a) Levels of an n-membered ring (Eq. 19.1, β < 0), which fill a band of width 4|β| as n → ∞. (b) Dispersion relations in the first Brillouin zone: the s band (dashed line includes overlap S = 0.15, raising the antibonding end more) and the pσ band, which runs the opposite way. (c) Density of states of the one-dimensional s band, diverging at both band edges; the shading is the occupied part at half filling](./plots/ring-to-band.py)

### 19.1.3. Bloch Functions

Letting $n \to \infty$ and replacing $j$ by $k$, the molecular orbitals of the ring become

$$
\psi_k = \frac{1}{\sqrt n}\sum_{p}\mathrm{e}^{\mathrm{i}kpa}\,\phi_p.
$$
The same result follows directly from the translation group. Let $\hat{T}_p$ be translation by $pa$ ([6.2.18](/6.2.18#def-18.1.1)); it takes the atomic orbital $\phi(\boldsymbol{r})$ at the origin into $\phi(\boldsymbol{r} - pa\boldsymbol{e}_x) = \phi_p$, and its character in the irreducible representation $k$ is $\mathrm{e}^{\mathrm{i}kpa}$. The projection operator of the translation group gives

$$
\psi_k(\boldsymbol{r}) \propto \sum_p \mathrm{e}^{\mathrm{i}kpa}\,\hat{T}_p\phi(\boldsymbol{r}) = \sum_p \mathrm{e}^{\mathrm{i}kpa}\,\phi(\boldsymbol{r} - pa\boldsymbol{e}_x).
$$

**Definition 19.1.1 (Bloch Function)** The function formed by combining the orbitals $\phi$ of the unit cells according to the irreducible representation $k$ of the translation group,

$$
\psi_k(\boldsymbol{r}) = \frac{1}{\sqrt n}\sum_p \mathrm{e}^{\mathrm{i}kpa}\,\phi(\boldsymbol{r} - pa\boldsymbol{e}_x),
$$
is called a **Bloch function** (Bloch sum). It is the **symmetry-adapted linear combination** of the translation group.

A direct check gives $\psi_k(\boldsymbol{r} + a\boldsymbol{e}_x) = \frac{1}{\sqrt n}\sum_p\mathrm{e}^{\mathrm{i}kpa}\phi(\boldsymbol{r} - (p-1)a\boldsymbol{e}_x) = \mathrm{e}^{\mathrm{i}ka}\psi_k(\boldsymbol{r})$. This is just what **Bloch's theorem** ([5.5.6](/5.5.6#sec-6.2.2)) requires of the eigenstates of a periodic system: translation by one period multiplies the wave function only by a phase factor. In group-theoretical terms, Bloch's theorem merely says that energy eigenfunctions can be classified by the irreducible representations of the translation group ([6.2.11](/6.2.11#sec-11.1)), each $k$ being one symmetry species. Equation (19.2) is the tight-binding band $E = \varepsilon_0 - 2t\cos ka$ of [5.5.6](/5.5.6#sec-6.2.3), with $\varepsilon_0 = \alpha$ and hopping integral $t = -\beta$.

For s or $\mathrm{p}_\pi$ orbitals, at $k = 0$ (corresponding to $j = 0$) all atomic orbitals are in phase, fully bonding; at $k = \pi/a$ (corresponding to $j = \frac n2$) neighboring orbitals are out of phase, fully antibonding.

### 19.1.4. Band Width

By Eq. (19.2) the width of the band is $4\lvert\beta\rvert$. Equation (19.2) was obtained in the Hückel approximation neglecting the overlap integral $S$ between neighboring orbitals. When $S$ is included, $\langle\psi_k|\psi_k\rangle = 1 + 2S\cos ka$ and

$$
E(k) = \frac{\alpha + 2\beta\cos ka}{1 + 2S\cos ka}.
$$
Taking $\alpha = 0$, with $S > 0$ and $\beta < 0$, the bottom of the band is $2\beta/(1+2S)$ and the top $-2\beta/(1-2S)$: the top rises much more than the bottom falls, so the center of gravity of the band moves up. Antibonding destabilization exceeds bonding stabilization, the same effect as the asymmetry of the bonding and antibonding orbitals of $\ce{H2+}$ ([6.2.8](/6.2.8)).

We draw two conclusions:

- The band width grows with $\lvert\beta\rvert$ (roughly proportional to $S$). The smaller the interatomic distance in the one-dimensional hydrogen chain, the wider the $1\mathrm{s}$ band, and it spreads asymmetrically about its center of gravity.
- Conversely, a band that is wide in energy implies a large $\beta$ and band orbitals that are highly delocalized in space: "delocalization" in energy corresponds to delocalization in space. When each atom interacts with $z$ neighbors, the band width is $2z\lvert\beta\rvert$ ($4\lvert\beta\rvert$ in one dimension, $8\lvert\beta\rvert$ for a two-dimensional square lattice, $12\lvert\beta\rvert$ for a simple cubic lattice), so the width increases with coordination number; the bands of surface atoms, for example, are narrower than those of the bulk ([6.2.20](/6.2.20)).

### 19.1.5. Band Direction

Whether $E(k)$ rises or falls from $k = 0$ to $\pi/a$ depends on the symmetry of the orbitals in the unit cell:

- s, $\mathrm{p}_\pi$, and $\mathrm{d}_{z^2}$ ($\mathrm{d}_\sigma$, along the chain axis): at $k = 0$ neighboring orbitals are in phase and bond with each other, and at $k = \pi/a$ they are fully antibonding, so the band rises steadily from $k = 0$ to $\pi/a$. The same holds for $\mathrm{d}_\pi$ and $\mathrm{d}_\delta$, with successively smaller widths.
- $\mathrm{p}_\sigma$ (p orbitals along the chain axis): at $k = 0$ all orbitals are in phase, and the facing lobes of neighboring atoms have opposite signs, so the state is fully antibonding; at $k = \pi/a$ neighboring orbitals are out of phase, the facing lobes have the same sign, and the state is fully bonding. The $\mathrm{p}_\sigma$ band therefore falls steadily from $k = 0$ to $\pi/a$.

The orbitals in the unit cell may also be molecular orbitals rather than atomic ones, and the rule is the same: the dispersion of a band is determined by the bonding or antibonding character of the interaction between unit cell orbitals at $k = 0$ and $k = \pi/a$. Whatever the direction, the higher-energy part of a band always has more antibonding character.

## 19.2. Density of States and Solving for Bands

### 19.2.1. Density of States and the Fermi Level

Each $k$ in a band corresponds to one state. A description even more condensed than the band structure is the **density of states** $\rho(E)$ (DOS): the number of states with energy between $E$ and $E + \mathrm{d}E$ is $\rho(E)\,\mathrm{d}E$. On a chain of length $na$ the allowed values of $k$ are spaced $\frac{2\pi}{na}$ apart, and counting the two branches $\pm k$,

$$
\rho(E) = \frac{na}{\pi}\left\lvert\frac{\mathrm{d}E}{\mathrm{d}k}\right\rvert^{-1}.
$$
For Eq. (19.2), $\frac{\mathrm{d}E}{\mathrm{d}k} = -2\beta a\sin ka$, so the average per atom is

$$
\frac{\rho(E)}{n} = \frac{1}{\pi\sqrt{4\beta^2 - (E-\alpha)^2}}.
$$
The band is flat at $k = 0$ and $k = \pi/a$, where $\mathrm{d}E/\mathrm{d}k = 0$ and the DOS diverges (van Hove singularities). Hence a general feature: the DOS of a one-dimensional band has a sharp peak at each end (figure (c) above), which is often used to identify one-dimensional bands in a DOS. The DOS also inherits the properties of the bands: the upper half of the DOS of a band usually has more antibonding character, so electrons occupying it weaken the corresponding chemical bond; and a DOS broad in energy indicates band orbitals delocalized in space.

Electrons fill the bands from the bottom up according to the Pauli principle. The highest level occupied at 0 K is the Fermi level, and its energy is the **Fermi energy** $E_{\mathrm{F}}$ ([5.5.6](/5.5.6#def-6.1.3)); the corresponding wave vector is the Fermi wave vector $k_{\mathrm{F}}$. The one-dimensional hydrogen chain has one electron per atom, so the band is half filled, $E_{\mathrm{F}} = \alpha$, and $k_{\mathrm{F}} = \pi/2a$.

### 19.2.2. Solving for Bands: Mixing of s and pσ

Now consider a slightly more complex one-dimensional system with one atom per unit cell that provides two orbitals, s and $\mathrm{p}_\sigma$. Their SALCs under the translation group are two Bloch functions,

$$
\psi_{\mathrm{s}}(k) = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}kpa}\phi_{\mathrm{s},p},\qquad
\psi_{\mathrm{p}\sigma}(k) = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}kpa}\phi_{\mathrm{p}\sigma,p}.
$$
Ignoring mixing, each gives a band, $E_{\mathrm{s}}(k) = \alpha_{\mathrm{s}} + 2\beta_{\mathrm{ss}}\cos ka$ and $E_{\mathrm{p}\sigma}(k) = \alpha_{\mathrm{p}} + 2\beta_{\mathrm{pp}}\cos ka$ ($\beta_{\mathrm{pp}} > 0$, running downward). But for the same $k$ the two belong to the same irreducible representation of the translation group and can mix. With $|1\rangle = \psi_{\mathrm{s}}(k)$ and $|2\rangle = \psi_{\mathrm{p}\sigma}(k)$ as basis, the secular determinant in the Hückel approximation is

$$
\begin{vmatrix}
\alpha_{\mathrm{s}} + 2\beta_{\mathrm{ss}}\cos ka - E & 2\mathrm{i}\beta_{\mathrm{sp}}\sin ka \\
-2\mathrm{i}\beta_{\mathrm{sp}}\sin ka & \alpha_{\mathrm{p}} + 2\beta_{\mathrm{pp}}\cos ka - E
\end{vmatrix} = 0,
$$
where $\beta_{\mathrm{sp}}$ is the resonance integral between an s orbital and the $\mathrm{p}_\sigma$ orbital of a neighboring atom. The off-diagonal element comes from the interaction of an s orbital with the $\mathrm{p}_\sigma$ orbitals of its two neighbors: the positive lobe of $\mathrm{p}_\sigma$ points toward one neighbor and the negative lobe toward the other, so the two terms have opposite signs and combine to $\beta_{\mathrm{sp}}(\mathrm{e}^{\mathrm{i}ka} - \mathrm{e}^{-\mathrm{i}ka})$.

- At $k = 0$ and $k = \pi/a$ the off-diagonal elements vanish and s and $\mathrm{p}_\sigma$ do not mix. At these two points the Bloch functions have definite parity under inversion through an atom: that of s is even and that of $\mathrm{p}_\sigma$ is odd.
- At other values of $k$ the two mix (hybridize), pushing the two bands farther apart. If the unmixed bands cross, mixing produces an avoided crossing, and the composition of the band orbitals changes gradually with $k$ from s to p (figure (b) below).
- s and $\mathrm{p}_\pi$ do not mix at any $k$: $\mathrm{p}_\pi$ is antisymmetric with respect to a mirror plane containing the chain axis, whereas s is symmetric.

![Mixing of the s and pσ bands of a one-dimensional chain (color shows the s character). (a) When the two bands do not cross, mixing separates them further. (b) When the unmixed bands (dashed and dotted lines) cross, mixing produces an avoided crossing, and the character of each band changes gradually from s to p](./plots/sp-mixing.py)

### 19.2.3. Band Calculations for Real Systems

In real systems the unit cell contains many orbitals, and neither band energies nor band orbitals can be written as analytic functions of $k$. Actual calculations (for example with density functional theory, [6.2.14](/6.2.14)) take a discrete set of $k$ points in the Brillouin zone and at each one solve, as for a molecule, the generalized secular equation

$$
\det\bigl(H(k) - E\,S(k)\bigr) = 0,
$$
where $H(k)$ and $S(k)$ are the Hamiltonian and overlap matrices in the basis of the Bloch functions of the orbitals in the unit cell, of order equal to the number of orbitals in the cell. A real crystal has about $10^{23}$ $k$ points, and calculations approximate them with solutions at tens to thousands of points: points along high-symmetry paths give a band structure diagram, and uniformly distributed points throughout the Brillouin zone, with the energies binned, give the DOS.

### 19.2.4. Metals, Semiconductors and Insulators

Some basic concepts of band structures ([5.5.6](/5.5.6#sec-6.3.2)): the highest band completely filled with electrons is the **valence band** (VB), and its highest point is the valence band maximum (VBM); the empty band above it is the **conduction band** (CB), and its lowest point is the conduction band minimum (CBM). The energy separation between the VBM and the CBM is the **band gap** (the width of the forbidden band) $E_{\mathrm{g}}$.

- A metallic conductor has a partly filled band (or overlapping valence and conduction bands), so the DOS at $E_{\mathrm{F}}$ is nonzero.
- A **semiconductor** and an **insulator** both have a full valence band and an empty conduction band; they differ in the size of the gap, which is of order $10^0\,\mathrm{eV}$ for semiconductors and $10^1\,\mathrm{eV}$ for insulators.

The conductivity of a metal falls with increasing temperature (lattice vibrations scatter the electrons more strongly), whereas that of a semiconductor rises, because the electrons thermally excited into the conduction band and the holes left in the valence band increase with temperature as $\exp(-E_{\mathrm{g}}/2k_{\mathrm{B}}T)$.

## 19.3. From Bands to the Properties of Periodic Systems

Band structures and DOS can be drawn qualitatively, like molecular orbital energy level diagrams, and used to understand the structures and properties of periodic systems.

### 19.3.1. Tetracyanoplatinate Chains

In crystals of $\ce{K2[Pt(CN)4]}$, square planar $\ce{[Pt(CN)4]^2-}$ units stack along the direction perpendicular to the molecular plane (taken as the $z$ axis) to form a one-dimensional chain with $\ce{Pt}$–$\ce{Pt}$ spacing $a$. In the hydrate, $a \approx 3.48\,\text{Å}$, much larger than the $2.77\,\text{Å}$ in platinum metal. On partial oxidation, for example in $\ce{K2[Pt(CN)4]Br_{0.3}*3H2O}$ (KCP), the anion becomes $\ce{[Pt(CN)4]^{(2-\delta)-}}$ ($\delta = 0.3$), the crystal takes on a metallic luster and conducts along the chain, and $a$ shortens markedly to about $2.88\,\text{Å}$. Band theory explains this.

Starting from the molecular orbitals of $\ce{[Pt(CN)4]^2-}$ ($D_{4\mathrm{h}}$), we need only follow the orbitals made mainly of the $\ce{Pt}$ d orbitals (and $\mathrm{p}_z$), since they include the HOMO and LUMO. $\ce{Pt^2+}$ is $\mathrm{d}^8$: $\mathrm{d}_{x^2-y^2}$ ($b_{1g}$), which interacts most strongly with the σ ligands, is pushed very high and is empty, while $\mathrm{d}_{xy}$ ($b_{2g}$), $\mathrm{d}_{xz}, \mathrm{d}_{yz}$ ($e_g$), and $\mathrm{d}_{z^2}$ ($a_{1g}$) are all occupied, $\mathrm{d}_{z^2}$ being the HOMO; $\mathrm{p}_z$ ($a_{2u}$, mixed with the CN π* orbitals) is the LUMO. When the units stack into a chain, the bands formed from these orbitals can be judged qualitatively:

| Orbital | Type of overlap along the chain | Band width | Direction from $k = 0$ to $\pi/a$ |
|---|---|---|---|
| $\mathrm{d}_{z^2}$ ($a_{1g}$) | σ | Wide | Rises |
| $\mathrm{d}_{xz}, \mathrm{d}_{yz}$ ($e_g$) | π | Medium | Rises |
| $\mathrm{d}_{xy}$, $\mathrm{d}_{x^2-y^2}$ | δ | Very narrow | Rises |
| $\mathrm{p}_z$ ($a_{2u}$) | σ ($\mathrm{p}_\sigma$ type) | Wide | Falls |

That is, the energies of the molecular orbitals fix the positions of the bands, the symmetry of the orbitals fixes the direction of dispersion, and the size of the overlap (σ > π > δ) fixes the relative widths.

![Qualitative band structure (a) and DOS (b) of a [Pt(CN)₄]²⁻ chain. The d⁸ Pt(II) fills the z² band, and the Fermi level lies at its top, the fully antibonding end; partial oxidation removes electrons from there](./plots/pt-chain-bands.py)

It follows that:

- In the unoxidized $\ce{[Pt(CN)4]^2-}$ chain the $\mathrm{d}_{z^2}$ band is completely full, with $E_{\mathrm{F}}$ at its top. A full band occupies both its bonding and antibonding parts, giving no net bonding along the chain, so $a$ is large and the crystal is an insulator.
- On partial oxidation, electrons are removed from the top of the $\mathrm{d}_{z^2}$ band, which is $\ce{Pt}$–$\ce{Pt}$ antibonding. Net bonding then arises along the chain and $a$ shortens; the band is no longer full, and the system is a one-dimensional conductor.
- On partial reduction, electrons enter the bottom of the $\mathrm{p}_z$ band at $k = \pi/a$, which is $\ce{Pt}$–$\ce{Pt}$ bonding, so $a$ again shortens.

The drop in the conductivity of KCP at low temperature is an example of the Peierls distortion discussed in 19.4 below.

### 19.3.2. Cohesive Energies of Elemental Solids

A more general example is the *cohesive energy* of an elemental solid, the energy needed to separate the solid into widely separated neutral atoms (the atomization energy), which reflects the strength of chemical bonding in the solid. It can be understood from the total energy of the electrons in the solid. Let $\rho(E)$ be the orbital density of states per unit cell; each orbital holds two electrons of opposite spin, so the total energy is

$$
E_{\mathrm{T}} = \int_{-\infty}^{E_{\mathrm{F}}} 2\rho(E)\,E\,\mathrm{d}E.
$$
As in adding the energies of the occupied orbitals of a molecule, this counts electron–electron repulsion twice; we do not pursue this further.

To compare the elements in general terms, we consider only the DOS formed by the valence orbitals, approximate it by a rectangle of width $W$, and assume that $W$ does not depend on the element or on the number of electrons. This is the *rigid band approximation*. With $M$ valence orbitals per unit cell, $\rho(E) = M/W$. Taking the center (also the center of gravity) of the DOS as the zero of energy, the bottom and top of the band are at $-W/2$ and $W/2$. Filling $N$ electrons in pairs,

$$
E_{\mathrm{F}} = -\frac W2 + \frac{N}{2\rho} = -\frac W2 + \frac{NW}{2M},
$$

$$
E_{\mathrm{T}} = \int_{-W/2}^{E_{\mathrm{F}}} \frac{2M}{W}\,E\,\mathrm{d}E = \frac{M}{W}\left(E_{\mathrm{F}}^2 - \frac{W^2}{4}\right) = -\frac{W}{4M}N(2M - N).
\tag{19.3}
$$
Since $N \le 2M$, $E_{\mathrm{T}} \le 0$. $E_{\mathrm{T}}$ is a quadratic function of $N$, and $\frac{\mathrm{d}E_{\mathrm{T}}}{\mathrm{d}N} = -\frac{W}{4M}(2M - 2N) = 0$ gives $N = M$: $E_{\mathrm{T}}$ is lowest, $E_{\mathrm{T}} = -WM/4$, when the DOS of the valence orbitals is half filled, and there the solid is most stable and the cohesive energy largest. Below half filling, electrons go into bonding states in the lower half of the DOS; above half filling, into antibonding states in the upper half.

This extremely simple model accounts well for experiment:

- The valence orbitals of main group elements are s and p, $M = 4$, so the cohesive energy should peak at $N = 4$, group 14: $\ce{C}$ (diamond, $7.37\,\mathrm{eV}$) in the second period and $\ce{Si}$ ($4.63\,\mathrm{eV}$) in the third are the maxima of their periods.
- Bonding in transition metals is dominated by the d orbitals, $M = 5$, so the cohesive energy should peak near a half-filled d band, groups 5 and 6: the 4d metals $\ce{Nb}$ and $\ce{Mo}$ and the 5d metals $\ce{Ta}$ and $\ce{W}$ have the largest cohesive energies ($\ce{W}$, $8.90\,\mathrm{eV}$, also has the highest melting point); the values fall off symmetrically on both sides and are very low for $\ce{Zn}$, $\ce{Cd}$, and $\ce{Hg}$ in group 12.
- In the 3d series there is a marked dip at $\ce{Mn}$ ($\ce{Fe}$, $\ce{Co}$, and $\ce{Ni}$ are also somewhat low). The cohesive energy is measured relative to free atoms, and the free $\ce{Mn}$ atom is $3\mathrm{d}^5 4\mathrm{s}^2$, whose half-filled d shell has a large exchange stabilization ([6.2.5](/6.2.5)) that is largely lost on forming the metal. The 3d orbitals are rather compact and their bands narrow, and the metals retain magnetism, so the rigid band approximation suits them least.

![(a) The parabola of total energy versus electron number from the rectangular DOS model (Eq. 19.3); (b) experimental cohesive energies of main group elements and (c) of transition metals, data from Kittel, Introduction to Solid State Physics, 8th ed., Table 3.1](./plots/cohesive-energy.py)

This conclusion also reflects the antibonding character of the upper half of the valence DOS: electrons added beyond half filling weaken the bonds in the solid, raise $E_{\mathrm{T}}$, and lengthen the bonds. Atomic radii decrease from left to right across a period, but the metallic radius (half the bond length) of the elemental transition metals first decreases, reaches a minimum near group 8, and then increases as antibonding states begin to fill. The same idea explains an empirical rule: alloys of early and late transition metals (such as $\ce{ZrPt3}$) are usually especially stable, because on average their valence DOS is closer to half filled.

## 19.4. Bands of Supercells and the Peierls Distortion

### 19.4.1. Supercells and Band Folding

**Definition 19.4.1 (Supercell)** A cell formed by combining several original unit cells (primitive cells) into one to describe a periodic system is called a **supercell**.

The periodic system itself does not change, but the appearance of its band structure does. Take the one-dimensional hydrogen chain (or the π system of polyacetylene with equal bond lengths) as an example: the primitive cell contains one s (or $\mathrm{p}_\pi$) orbital and gives one band. With two primitive cells as a supercell, of lattice parameter $a' = 2a$, the cell contains two orbitals and should give two bands.

The two atomic orbitals in the supercell (on the odd- and even-numbered atoms) form two Bloch functions,

$$
\psi_1(k') = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}k'pa'}\phi_{2p+1},\qquad
\psi_2(k') = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}k'pa'}\phi_{2p+2},\qquad -\frac{\pi}{a'} < k' \le \frac{\pi}{a'}.
$$
Odd atom $2p+1$ neighbors even atom $2p+2$ in the same supercell and even atom $2p$ in the preceding one, and the secular determinant is

$$
\begin{vmatrix}
\alpha - E & \beta\left(1 + \mathrm{e}^{-\mathrm{i}k'a'}\right) \\
\beta\left(1 + \mathrm{e}^{\mathrm{i}k'a'}\right) & \alpha - E
\end{vmatrix} = 0,
$$
which gives two bands

$$
E(k') = \alpha \pm 2\beta\cos\frac{k'a'}{2},\qquad \lvert k'\rvert \le \frac{\pi}{a'} = \frac{\pi}{2a}.
$$
The two bands meet at the Brillouin zone boundary $k' = \pi/a'$ (both equal $\alpha$). Compared with the band $E(k) = \alpha + 2\beta\cos ka$ ($\lvert k\rvert \le \pi/a$) of the primitive cell, the Brillouin zone of the supercell is half as large, but the total band width is exactly the same. The two are in fact completely equivalent: the band structure of the supercell is that of the primitive cell folded (figure (a) below). Of the two values $\alpha \pm 2\beta\cos ka$ at $k' = k$, $\alpha + 2\beta\cos ka$ is the value of the primitive band at $k$, and $\alpha - 2\beta\cos ka = \alpha + 2\beta\cos(ka - \pi)$ is its value at $k - \pi/a$: the outer half of the primitive Brillouin zone, translated by the reciprocal lattice vector $2\pi/a' = \pi/a$ of the supercell, is folded onto the inner half.

The correspondence between band orbitals can also be made clear. Taking as basis Bloch functions built from the "molecular orbitals" $\psi_{\mathrm{b}} = (\phi_1 + \phi_2)/\sqrt2$ (bonding) and $\psi_{\mathrm{a}} = (\phi_1 - \phi_2)/\sqrt2$ (antibonding) of the supercell, the secular determinant becomes

$$
\begin{vmatrix}
\alpha + \beta + \beta\cos k'a' - E & -\mathrm{i}\beta\sin k'a' \\
\mathrm{i}\beta\sin k'a' & \alpha - \beta - \beta\cos k'a' - E
\end{vmatrix} = 0,
$$
with unchanged eigenvalues. At $k' = 0$ and $\pi/a'$ the off-diagonal elements vanish and the two sets of Bloch functions do not mix, so the band-edge orbitals can be written down directly: at $k' = 0$, $\psi_{\mathrm{b}}$ repeated in phase is fully bonding ($\alpha + 2\beta$, that is, $k = 0$ of the primitive cell), and $\psi_{\mathrm{a}}$ repeated in phase is fully antibonding with all neighboring atoms out of phase ($\alpha - 2\beta$, that is, $k = \pi/a$ of the primitive cell); at $k' = \pi/a'$ both give $\alpha$ ($k = \pm\pi/2a$ of the primitive cell). Folding thus merely regroups the band orbitals of the primitive cell according to how their phases vary. Larger supercells (3 or 4 primitive cells) correspond to more folds.

### 19.4.2. A Chain of Two Alternating Atoms

A supercell changes nothing by itself, but it allows us to discuss structural changes that double the period. Consider first a hypothetical $\ce{(BHNH)_n}$ chain derived from polyacetylene: B and N alternate, equally spaced. Writing $\bar\alpha = (\alpha_{\mathrm{N}} + \alpha_{\mathrm{B}})/2$ and $\delta\alpha = (\alpha_{\mathrm{N}} - \alpha_{\mathrm{B}})/2$, we likewise obtain two bands,

$$
E(k') = \bar\alpha \pm \sqrt{\delta\alpha^2 + 4\beta^2\cos^2\frac{k'a'}{2}}.
$$
The two bands no longer meet at $k' = \pi/a'$: a band gap of width $2\lvert\delta\alpha\rvert$ appears, arising from the difference in orbital energies of the two kinds of atom. So can polyacetylene, made of carbon alone, develop a band gap?

### 19.4.3. The Peierls Distortion

Suppose an equally spaced chain (the one-dimensional hydrogen chain or the π system of polyacetylene) distorts as follows: the supercell parameter $a'$ is unchanged, and the two atoms in the cell move toward each other (dimerization), forming alternating short and long bonds. The resonance integrals $\beta_1$ of the short bond and $\beta_2$ of the long bond satisfy $\lvert\beta_1\rvert > \lvert\beta\rvert > \lvert\beta_2\rvert$, that is, $\beta_1 < \beta < \beta_2 < 0$. With the Bloch functions built from $\phi_1$ and $\phi_2$ as basis,

$$
\begin{vmatrix}
\alpha - E & \beta_1 + \beta_2\mathrm{e}^{-\mathrm{i}k'a'} \\
\beta_1 + \beta_2\mathrm{e}^{\mathrm{i}k'a'} & \alpha - E
\end{vmatrix} = 0,
\qquad
E(k') = \alpha \pm \sqrt{\beta_1^2 + \beta_2^2 + 2\beta_1\beta_2\cos k'a'}.
$$
The separation of the two bands is $\Delta E = 2\sqrt{\beta_1^2 + \beta_2^2 + 2\beta_1\beta_2\cos k'a'} \ge 2\sqrt{(\beta_1 - \beta_2)^2} = 2\lvert\beta_1 - \beta_2\rvert > 0$, with its minimum at $k' = \pi/a'$. The distorted chain necessarily has a band gap.

![(a) The bands of a doubled supercell are the folded bands of the primitive cell. (b) Dimerization (β₁,₂ = β(1 ± δ)) opens a gap of width 2|β₁ − β₂| at the Brillouin zone boundary. (c) The lowering of the electronic energy per atom with δ at half filling (blue) and the total energy after adding the elastic energy Kδ² (red), which has a minimum at δ ≠ 0](./plots/peierls.py)

The appearance of the gap means that this distortion occurs spontaneously: at half filling only the lower band is occupied, and opening the gap lowers its upper end (near $k' = \pi/a'$), while the raised upper band is empty. A very crude estimate approximates the average energy of the occupied band by the mean of the lowest and highest occupied levels. With two electrons per supercell, before distortion

$$
E_{\mathrm{T}} = 2 \times \frac{(\alpha + 2\beta) + \alpha}{2} = 2(\alpha + \beta),
$$
and after distortion

$$
E_{\mathrm{T}}' = 2 \times \frac{(\alpha + \beta_1 + \beta_2) + (\alpha + \beta_1 - \beta_2)}{2} = 2(\alpha + \beta_1) < E_{\mathrm{T}}.
$$
Dimerization therefore lowers the total energy and has an energetic driving force. An accurate calculation (figure (c) above) shows that with $\beta_{1,2} = \beta(1 \pm \delta)$ the lowering of the electronic energy is proportional to $\delta^2\ln(1/\delta)$ for small $\delta$, which grows with $\delta$ faster than the elastic energy (proportional to $\delta^2$), so a uniform structure is unstable for a chain of any stiffness.

**Definition 19.4.2 (Peierls Distortion)** A spontaneous displacement of the atoms of a one-dimensional metal (with a partly filled band) that doubles the period (more generally, makes it commensurate with $\pi/k_{\mathrm{F}}$), opens a gap at the Fermi level, and lowers the total electronic energy is called a **Peierls distortion**.

The Peierls distortion is essentially the same as the **Jahn–Teller effect** ([6.2.13](/6.2.13)): a system with degenerate, partly occupied orbitals (here the band orbitals at $\pm k_{\mathrm{F}}$ on $E_{\mathrm{F}}$, which after folding are degenerate at the same $k'$) lowers its total energy by spontaneously distorting to a lower symmetry.

Polyacetylene therefore has alternating single and double bonds. The difference between their lengths (about $0.06$–$0.08\,\text{Å}$), however, is far smaller than that between standard single and double bonds (about $0.2\,\text{Å}$), because elastic forces resist it. Approximating the bonds as springs of force constant $k$, the elastic energy for bond lengths alternating by $\pm\Delta a$ is

$$
E = \frac12 k(a - \Delta a)^2 + \frac12 k(a + \Delta a)^2 = ka^2 + k(\Delta a)^2,
$$
(here $a$ is the equilibrium length of the spring), which is lowest at $\Delta a = 0$. Elastic forces favor uniform bond lengths but cannot eliminate the Peierls distortion entirely. In graphite (graphene) the elastic forces overcome the electronic driving force, and the structure does not distort. In addition, polyacetylene can be doped (oxidized or reduced, removing or adding electrons), which changes the band filling and weakens the effect of the Peierls distortion, raising the conductivity by more than ten orders of magnitude and making it a conductor: Shirakawa, Heeger, and MacDiarmid received the 2000 Nobel Prize in Chemistry for the discovery of conducting polymers.

## 19.5. Reciprocal Space, Brillouin Zones and Fermi Surfaces

### 19.5.1. Bloch's Theorem in Three Dimensions and the Reciprocal Lattice

The potential of a three-dimensional periodic system satisfies $V(\boldsymbol{r} + \boldsymbol{R}) = V(\boldsymbol{r})$, where $\boldsymbol{R} = n_1\boldsymbol{a}_1 + n_2\boldsymbol{a}_2 + n_3\boldsymbol{a}_3$ is any lattice vector. The general form of Bloch's theorem is that the one-electron eigenstates (band orbitals) can be taken to satisfy

$$
\psi_{\boldsymbol{k}}(\boldsymbol{r} + \boldsymbol{R}) = \mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{R}}\psi_{\boldsymbol{k}}(\boldsymbol{r}),
\qquad\text{or equivalently}\qquad
\psi_{\boldsymbol{k}}(\boldsymbol{r}) = \mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{r}}u_{\boldsymbol{k}}(\boldsymbol{r}),\quad u_{\boldsymbol{k}}(\boldsymbol{r} + \boldsymbol{R}) = u_{\boldsymbol{k}}(\boldsymbol{r}).
$$
For the one-dimensional hydrogen chain, $u(\boldsymbol{r}) = \sum_p\phi_{1\mathrm{s},p}$ has the period of the lattice, and the phase factor $\mathrm{e}^{\mathrm{i}kx}$ adds nodes to the wave function as $k$ goes from $0$ to $\pi/a$. In essence, Bloch's theorem constructs the SALC of each irreducible representation $\boldsymbol{k}$ of the translation group.

In three dimensions, the phase factor $\mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{R}}$ is unchanged when certain vectors are added to $\boldsymbol{k}$; these vectors form another lattice.

**Definition 19.5.1 (Reciprocal Lattice)** From the lattice vectors $\boldsymbol{a}_1$, $\boldsymbol{a}_2$, $\boldsymbol{a}_3$, define three vectors satisfying $\boldsymbol{b}_i\cdot\boldsymbol{a}_j = 2\pi\delta_{ij}$:

$$
\boldsymbol{b}_1 = \frac{2\pi}{V}\,\boldsymbol{a}_2\times\boldsymbol{a}_3,\qquad
\boldsymbol{b}_2 = \frac{2\pi}{V}\,\boldsymbol{a}_3\times\boldsymbol{a}_1,\qquad
\boldsymbol{b}_3 = \frac{2\pi}{V}\,\boldsymbol{a}_1\times\boldsymbol{a}_2,
$$
where $V = \boldsymbol{a}_1\cdot(\boldsymbol{a}_2\times\boldsymbol{a}_3)$ is the volume of the unit cell. The lattice with lattice vectors $\boldsymbol{b}_1, \boldsymbol{b}_2, \boldsymbol{b}_3$, $\boldsymbol{G} = m_1\boldsymbol{b}_1 + m_2\boldsymbol{b}_2 + m_3\boldsymbol{b}_3$ ($m_i \in \mathbb{Z}$), is the **reciprocal lattice**.

For any $\boldsymbol{G}$ and $\boldsymbol{R}$, $\boldsymbol{G}\cdot\boldsymbol{R} = 2\pi\times$ an integer and $\mathrm{e}^{\mathrm{i}\boldsymbol{G}\cdot\boldsymbol{R}} = 1$, so $\boldsymbol{k}$ and $\boldsymbol{k} + \boldsymbol{G}$ belong to the same irreducible representation of the translation group and describe the same set of states. Writing $\boldsymbol{k} = \kappa_1\boldsymbol{b}_1 + \kappa_2\boldsymbol{b}_2 + \kappa_3\boldsymbol{b}_3$, we have $\boldsymbol{k}\cdot\boldsymbol{a}_i = 2\pi\kappa_i$: the component $\kappa_i$ of $\boldsymbol{k}$ along $\boldsymbol{b}_i$ labels the irreducible representation of translations along $\boldsymbol{a}_i$, and the phase $\mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{r}}$ serves to build SALCs with the translational symmetry along $\boldsymbol{a}_i$. In one dimension $b = 2\pi/a$, recovering §19.1.2. X-ray crystallography usually uses the definition without the $2\pi$ ($\boldsymbol{a}^*\cdot\boldsymbol{a} = 1$, [7.6.10](/7.6.10#def-10.2.1)), which differs only by a factor. The reciprocal lattice vector $h\boldsymbol{b}_1 + k\boldsymbol{b}_2 + l\boldsymbol{b}_3$ is perpendicular to the lattice plane $(hkl)$ ([6.2.18](/6.2.18#sec-18.4.1)).

### 19.5.2. Brillouin Zones

The vector $\boldsymbol{k}$ need only range over one primitive cell of the reciprocal lattice. A primitive cell can be chosen in many ways; the following one best displays the symmetry of reciprocal space.

**Definition 19.5.2 (Wigner–Seitz Cell)** In a lattice, starting from one lattice point, draw the perpendicular bisector planes of the lines joining it to the other lattice points. The smallest region enclosed by these planes that contains the point is called the **Wigner–Seitz cell**. It contains one lattice point and has the full point symmetry of the lattice.

The first **Brillouin zone** is the Wigner–Seitz cell of the reciprocal lattice. Some examples:

- The reciprocal lattice of a face-centered cubic lattice is body-centered cubic, and vice versa. The first Brillouin zone of an fcc crystal (such as copper, diamond, or zinc blende) is a truncated octahedron.
- The reciprocal lattice of a simple orthorhombic lattice ($a, b, c$ mutually perpendicular) is also simple orthorhombic, with $\lvert\boldsymbol{b}_i\rvert = 2\pi/a_i$, and the first Brillouin zone is the box $\lvert\kappa_i\rvert \le \frac12$.

Band diagrams focus on the high-symmetry points of the Brillouin zone, labeled by the fractional coordinates $(\kappa_1, \kappa_2, \kappa_3)$ of $\boldsymbol{k}$ with respect to $\boldsymbol{b}_i$, with $\pm\frac12$ corresponding to the zone boundaries in each direction. The symmetry points of the simple orthorhombic lattice are $\Gamma(0,0,0)$, $\mathrm{X}(\frac12,0,0)$, $\mathrm{Y}(0,\frac12,0)$, $\mathrm{Z}(0,0,\frac12)$, $\mathrm{S}(\frac12,\frac12,0)$, $\mathrm{U}(\frac12,0,\frac12)$, $\mathrm{T}(0,\frac12,\frac12)$, and $\mathrm{R}(\frac12,\frac12,\frac12)$. Those of an fcc crystal include $\Gamma$, $\mathrm{X}(\frac12,0,\frac12)$, $\mathrm{L}(\frac12,\frac12,\frac12)$, $\mathrm{W}$, and $\mathrm{K}$ (coordinates referred to the reciprocal vectors of the primitive cell). The Brillouin zones, symmetry points, and symmetry paths of complex lattices can be looked up on the Bilbao Crystallographic Server by entering the space group ([6.2.18](/6.2.18#sec-18.2.6)). A three-dimensional band structure cannot be drawn completely, so band structure diagrams are usually drawn along paths joining high-symmetry points.

### 19.5.3. Fermi Surfaces

**Definition 19.5.3 (Fermi Surface)** The constant-energy surface $E_n(\boldsymbol{k}) = E_{\mathrm{F}}$ in reciprocal space, that is, the surface separating occupied from unoccupied states, is called the **Fermi surface**.

Consider a simple example: a two-dimensional square lattice of H atoms with lattice parameter $a$. The Brillouin zone is a square with symmetry points $\Gamma(0,0)$, $\mathrm{X}(\frac12,0)$, and $\mathrm{M}(\frac12,\frac12)$. Each H atom has 4 neighbors, and one readily finds

$$
E(\boldsymbol{k}) = \alpha + 2\beta\cos(\boldsymbol{k}\cdot\boldsymbol{a}_1) + 2\beta\cos(\boldsymbol{k}\cdot\boldsymbol{a}_2) = \alpha + 2\beta(\cos k_xa + \cos k_ya).
$$
The band width is $8\lvert\beta\rvert$, twice that of the one-dimensional chain, directly reflecting the coordination number (§19.1.4). From $E(\boldsymbol{k})$ we can draw the contour lines over the whole Brillouin zone, but for three-dimensional systems such plots are too complicated, so the band structure is drawn along $\Gamma$–X–M–$\Gamma$. With one electron per cell the band is half filled, $E_{\mathrm{F}} = \alpha$, and the Fermi surface (a Fermi line in two dimensions) is given by $\cos k_xa + \cos k_ya = 0$, that is, $\lvert k_x\rvert + \lvert k_y\rvert = \pi/a$, a square joining the four X points. Opposite sides of this Fermi line can be brought into coincidence by translation through the same vector $(\pi/a, \pi/a)$ (perfect nesting), which makes the two-dimensional square lattice likewise unstable to a period-doubling distortion of the Peierls type.

![The 1s band of a two-dimensional square lattice. (a) Contour lines of E(k) over the whole Brillouin zone; the purple line is the Fermi surface at half filling and the green line the symmetry path. (b) The band along Γ–X–M–Γ. (c) The DOS, of width 8|β|, with a logarithmic divergence at the band center (saddle point at X)](./plots/square-lattice.py)

Fermi surfaces of real systems are much more complicated; that of copper, for instance, is nearly spherical but extends "necks" at the hexagonal faces (the L points) of the Brillouin zone that join the Fermi surfaces of neighboring zones. The electrons near the Fermi surface determine many properties of a metal, such as electrical and thermal conductivity, magnetism, and superconductivity.

## 19.6. Electronic Structures of Typical Crystals

### 19.6.1. Graphene and h-BN

**Graphene** ([6.1.14](/6.1.14)) is a typical two-dimensional crystal. Take lattice vectors $\boldsymbol{a}_1$ and $\boldsymbol{a}_2$ at $120^\circ$; each unit cell has two carbon atoms (two sublattices), the Brillouin zone is a hexagon, and the symmetry points are $\Gamma(0,0)$, $\mathrm{K}(\frac13,\frac13)$, and $\mathrm{M}(\frac12,0)$. Considering only the π system, with one $\mathrm{p}_\pi$ orbital per carbon, we take as basis the Bloch functions $\psi_1(\boldsymbol{k})$ and $\psi_2(\boldsymbol{k})$ built from the $\mathrm{p}_\pi$ orbitals of the two carbons. The 3 neighbors of each carbon atom are all on the other sublattice, in the same unit cell and in two neighboring cells, and the secular determinant is

$$
\begin{vmatrix}
\alpha - E & \beta f(\boldsymbol{k}) \\
\beta f^*(\boldsymbol{k}) & \alpha - E
\end{vmatrix} = 0,\qquad
f(\boldsymbol{k}) = 1 + \mathrm{e}^{-\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{a}_1} + \mathrm{e}^{\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{a}_2},
$$
which gives two bands

$$
E(\boldsymbol{k}) = \alpha \pm \beta\sqrt{A(\boldsymbol{k})},\qquad
A(\boldsymbol{k}) = \lvert f\rvert^2 = 3 + 2\cos(\boldsymbol{k}\cdot\boldsymbol{a}_1) + 2\cos(\boldsymbol{k}\cdot\boldsymbol{a}_2) + 2\cos\bigl(\boldsymbol{k}\cdot(\boldsymbol{a}_1 + \boldsymbol{a}_2)\bigr).
$$
(If the Bloch functions built from the "molecular orbitals" $(\phi_1 \pm \phi_2)/\sqrt2$ are taken as basis, the secular determinant looks different but has the same eigenvalues.) At the symmetry points:

- $\Gamma$: $\boldsymbol{k}\cdot\boldsymbol{a}_i = 0$, $A = 9$, $E = \alpha \pm 3\beta$, that is, fully bonding and fully antibonding;
- $\mathrm{M}$: $\boldsymbol{k}\cdot\boldsymbol{a}_1 = \pi$, $\boldsymbol{k}\cdot\boldsymbol{a}_2 = 0$, $A = 1$, $E = \alpha \pm \beta$;
- $\mathrm{K}$: $\boldsymbol{k}\cdot\boldsymbol{a}_1 = \boldsymbol{k}\cdot\boldsymbol{a}_2 = \frac{2\pi}{3}$, $A = 0$, $E = \alpha$.

The two bands are degenerate at the K point. With one π electron per carbon, the lower band is exactly full and $E_{\mathrm{F}} = \alpha$ falls precisely at the degeneracy:

- The degeneracy at K makes graphene (and graphite) a *semimetal*, in which the valence and conduction bands just touch and the DOS at the Fermi level is zero.
- At K, $f = 0$, so the two sublattices do not interact: each of the two degenerate band orbitals consists only of $\mathrm{p}_\pi$ orbitals of one sublattice and is a nonbonding band orbital.
- The conduction band consists of "π* molecular orbitals", so n-type doping (for example, intercalating potassium to form $\ce{KC8}$) lengthens the $\ce{C}$–$\ce{C}$ bonds.
- Near K, $E - \alpha$ is proportional to $\lvert\boldsymbol{k} - \boldsymbol{K}\rvert$, and the bands take the form of two cones touching apex to apex, called a *Dirac cone*. The electrons in them behave like massless relativistic particles with a speed of about $10^6\,\mathrm{m\,s^{-1}}$, which underlies many of the unusual properties for which Geim and Novoselov received the 2010 Nobel Prize in Physics.

![π bands of graphene and h-BN (Hückel approximation). (a) The hexagonal Brillouin zone and symmetry path. (b) The bands along Γ–M–K–Γ: graphene (solid) is degenerate at K, and h-BN (dashed, δα = 1.1|β|) has a gap 2|δα| at K. (c) The Dirac cone of graphene near K](./plots/graphene-bands.py)

Replacing the two sets of carbons of graphene by B and N gives hexagonal boron nitride (h-BN). As in the BN chain of §19.4.2, the two sublattices have different $\alpha$, the diagonal elements of the secular determinant become $\bar\alpha \pm \delta\alpha$, and the bands become $E = \bar\alpha \pm \sqrt{\delta\alpha^2 + \beta^2 A(\boldsymbol{k})}$: the degeneracy at K is lifted, and the band gap is $2\lvert\delta\alpha\rvert$. The band gap of h-BN is about $6\,\mathrm{eV}$; it is a white insulator, often called "white graphite".

### 19.6.2. Diamond: An Indirect Band Gap

Now consider a three-dimensional crystal: the bands formed by the $\mathrm{s}$ and $\mathrm{p}$ valence orbitals of diamond. The unit cell of diamond can be chosen in two ways: the conventional cell is the customary cubic cell that best displays the symmetry of the crystal and contains 8 carbon atoms; the **primitive cell** is the smallest cell and contains 2. The first Brillouin zone is the Wigner–Seitz cell of the reciprocal lattice, so band structures are usually studied with the primitive cell. Each primitive cell has 8 valence orbitals (one s and three p on each of two carbons) and 8 valence electrons.

Consider first $\Gamma(0,0,0)$, where the atomic orbitals in the primitive cell are in phase along all three lattice directions. Centered on the carbon atom at the origin, the local symmetry is $T_{\mathrm{d}}$; the s orbitals of the 4 surrounding carbon atoms combined in phase belong to $a_1$, and the p orbitals of the central carbon belong to $t_2$. Since their symmetries differ, they cannot interact (bond) at $\Gamma$.

Suppose first that s and p do not mix at any $\boldsymbol{k}$. The secular determinant factorizes into a $2 \times 2$ block with s orbitals as basis and a $6 \times 6$ block with p orbitals, giving the s bands and the p bands. Filling both with 8 electrons, we find that they fill exactly up to the degeneracy of the s and p bands at the point $\mathrm{X}(\frac12,0,\frac12)$: diamond would be a semimetal like graphene. This is evidently contrary to fact, and s–p mixing must be taken into account.

In $T_{\mathrm{d}}$ symmetry, how do the p orbitals of the central atom bond with the s orbitals of the 4 surrounding atoms? Recall the molecular orbitals of $\ce{CH4}$ ([6.2.12](/6.2.12)): the $t_2$ SALCs of the four H $1\mathrm{s}$ orbitals need two positive and two negative phases. In diamond, the 4 neighbors of the carbon at the origin lie in the same primitive cell and in the cells in the $-\boldsymbol{a}_1$, $-\boldsymbol{a}_2$, and $-\boldsymbol{a}_3$ directions, with phase factors $1$ and $\mathrm{e}^{-\mathrm{i}\boldsymbol{k}\cdot\boldsymbol{a}_i}$. To obtain s–p combinations like those in $\ce{CH4}$, two of the orbitals in the three neighboring cells need only be opposite in phase: $\boldsymbol{k}\cdot\boldsymbol{a}_1 = \boldsymbol{k}\cdot\boldsymbol{a}_3 = \pi$ and $\boldsymbol{k}\cdot\boldsymbol{a}_2 = 0$, which is exactly the X point (and likewise the two other equivalent points).

Solving with all s and p orbitals as basis, s and p mix at X, lowering the bonding bands and raising the antibonding ones and opening a band gap, while the bands at $\Gamma$ are unchanged. The two edges of the gap therefore lie at different $\boldsymbol{k}$: the VBM is at $\Gamma$ and the CBM near X (accurate calculations place the CBM on the $\Gamma$–X line about $\frac34$ of the way from $\Gamma$). A band gap formed by a VBM and a CBM at different $\boldsymbol{k}$ points is called an *indirect band gap*. The indirect gap is about $5.5\,\mathrm{eV}$ in diamond and about $1.1\,\mathrm{eV}$ in silicon.

### 19.6.3. Zinc Blende: A Direct Band Gap

In the zinc blende structure, derived from the diamond structure, the two sets of carbon atoms are replaced by different elements, as in $\ce{ZnSe}$:

- As in going from graphene to h-BN, even without s–p mixing the s and p bands are not degenerate at X, and a gap already exists.
- With s–p mixing, the antibonding states at X are pushed higher still, and the CBM moves to the $\Gamma$ point, which is unaffected by the mixing. The bottom of the conduction band consists mainly of $\ce{Zn}$ 4s, and the top of the valence band mainly of $\ce{Se}$ 4p.

A gap whose VBM and CBM lie at the same $\boldsymbol{k}$ point is called a *direct band gap*, as in $\ce{ZnSe}$ (about $2.7\,\mathrm{eV}$) and $\ce{GaAs}$ (about $1.4\,\mathrm{eV}$). A photon carries very little momentum, so the $\boldsymbol{k}$ of an electron hardly changes when a photon is absorbed or emitted. In a direct-gap semiconductor an electron at the bottom of the conduction band can recombine directly with a hole at the top of the valence band and emit light, whereas an indirect-gap semiconductor also needs a phonon to supply momentum and emits light very inefficiently. This is why light-emitting diodes and semiconductor lasers ([5.5.6](/5.5.6#sec-6.6.1)) use direct-gap materials such as $\ce{GaAs}$ and $\ce{GaN}$, not silicon.

## Summary

| Topic | Key points |
|---|---|
| From molecular orbitals to bands | Periodic boundary conditions turn the chain into an infinite ring; the projection operator of $C_n$ gives $E_j = \alpha + 2\beta\cos(2\pi j/n)$ (Eq. 19.1); $k = 2\pi j/(na)$, $E(k) = \alpha + 2\beta\cos ka$ (Eq. 19.2), with $-\pi/a < k \le \pi/a$ the first Brillouin zone |
| Bloch functions | SALCs of the translation group $\psi_k = n^{-1/2}\sum_p\mathrm{e}^{\mathrm{i}kpa}\phi_p$ (Definition 19.1.1), satisfying Bloch's theorem; $k$ labels irreducible representations of the translation group |
| Shape of bands | Width $4\lvert\beta\rvert$ (in general $2z\lvert\beta\rvert$), growing with overlap and coordination number; including $S$ raises the antibonding end; s, $\mathrm{p}_\pi$, and $\mathrm{d}_{z^2}$ bands rise, $\mathrm{p}_\sigma$ bands fall; the upper half has more antibonding character |
| DOS and solving for bands | $\rho(E) \propto \lvert\mathrm{d}E/\mathrm{d}k\rvert^{-1}$, with sharp peaks at both ends in one dimension; $E_{\mathrm{F}}$, $k_{\mathrm{F}}$; s and $\mathrm{p}_\sigma$ mix at $k \ne 0, \pi/a$, s and $\mathrm{p}_\pi$ do not; actual calculations solve $\det(H(k) - ES(k)) = 0$ at discrete $k$ points |
| From bands to properties | $\ce{[Pt(CN)4]^2-}$ chain: oxidation removes antibonding electrons from the top of the $\mathrm{d}_{z^2}$ band and shortens $\ce{Pt}$–$\ce{Pt}$; with a rectangular DOS $E_{\mathrm{T}} = -\frac{W}{4M}N(2M - N)$ (Eq. 19.3), most stable at half filling: cohesive energy peaks for group 14 among main group elements and groups 5–6 among transition metals |
| Supercells and the Peierls distortion | The bands of a supercell (Definition 19.4.1) are the folded bands of the primitive cell; alternating two kinds of atom opens a gap $2\lvert\delta\alpha\rvert$; dimerization opens a gap $2\lvert\beta_1 - \beta_2\rvert$ and lowers the energy, the Peierls distortion (Definition 19.4.2), akin to the Jahn–Teller effect; elastic forces limit its amplitude |
| Reciprocal space | $\boldsymbol{b}_i\cdot\boldsymbol{a}_j = 2\pi\delta_{ij}$ (Definition 19.5.1); the first Brillouin zone is the Wigner–Seitz cell of the reciprocal lattice (Definition 19.5.2); bands are drawn along high-symmetry paths; Fermi surfaces (Definition 19.5.3), a square for the half-filled two-dimensional square lattice |
| Typical crystals | Graphene: $E = \alpha \pm \beta\sqrt{A(\boldsymbol{k})}$, degenerate at K, semimetal, Dirac cone; h-BN: gap $2\lvert\delta\alpha\rvert$; diamond: s–p mixing at X opens an indirect gap; zinc blende: the CBM moves to $\Gamma$, a direct gap |

## Questions

1. Use Eq. (19.1) to write down the Hückel levels of cyclobutadiene ($n = 4$), and explain why an infinitely long equally spaced hydrogen chain is a metal.

   **Answer** For $n = 4$, $j = 0, \pm1, 2$, and $E = \alpha + 2\beta$, $\alpha$ (doubly degenerate, $j = \pm1$), $\alpha - 2\beta$. Of the 4 π electrons, two fill $\alpha + 2\beta$ and the remaining two occupy the degenerate nonbonding orbitals at $\alpha$ singly, which is the origin of antiaromaticity. An equally spaced hydrogen chain has one electron per atom, so the 1s band is half filled and the DOS at $E_{\mathrm{F}} = \alpha$ is nonzero. There are empty states immediately above $E_{\mathrm{F}}$, so the electrons can be accelerated by an arbitrarily small electric field: the chain is a metal (although it undergoes a Peierls distortion into a chain of $\ce{H2}$ molecules).
2. Can s and $\mathrm{p}_\pi$ mix in a one-dimensional chain? What about $\mathrm{d}_{xz}$ and $\mathrm{p}_x$ (chain axis along $z$)?

   **Answer** With respect to the $yz$ mirror plane containing the chain axis, s is symmetric and $\mathrm{p}_\pi$ (such as $\mathrm{p}_x$) antisymmetric. Translation does not change this, so at any $k$ their Bloch functions belong to different symmetry species and do not mix. $\mathrm{d}_{xz}$ and $\mathrm{p}_x$ are both antisymmetric with respect to the $yz$ plane and both symmetric with respect to the $xz$ plane, so they can mix; but at $k = 0$ and $\pi/a$ they differ in parity under inversion through an atom ($\mathrm{d}_{xz}$ even, $\mathrm{p}_x$ odd) and do not mix, as in the s–$\mathrm{p}_\sigma$ case.
3. If the $\ce{[Pt(CN)4]^2-}$ chain is partially reduced rather than oxidized, how does the $\ce{Pt}$–$\ce{Pt}$ distance change, and why?

   **Answer** The added electrons enter the lowest empty band, at the bottom of the $\mathrm{p}_z$ band. The $\mathrm{p}_z$ band is of $\mathrm{p}_\sigma$ type and runs downward, with its bottom at $k = \pi/a$, where neighboring $\mathrm{p}_z$ orbitals are out of phase and the facing lobes have the same sign, so the state is $\ce{Pt}$–$\ce{Pt}$ bonding. The $\ce{Pt}$–$\ce{Pt}$ distance therefore also shortens.
4. Using the rectangular DOS model, estimate how much $E_{\mathrm{T}}$ changes when the number of d electrons in a transition metal with a valence DOS of width $W = 10\,\mathrm{eV}$ increases from 5 to 10. What does the model neglect?

   **Answer** With $M = 5$, $E_{\mathrm{T}} = -\frac{W}{20}N(10 - N)$. At $N = 5$, $E_{\mathrm{T}} = -12.5\,\mathrm{eV}$, and at $N = 10$, $E_{\mathrm{T}} = 0$, an increase of $12.5\,\mathrm{eV}$: a filled d band makes no net contribution to bonding, consistent with the small cohesive energies of the group 11 and 12 metals ($\ce{Cu}$, $\ce{Zn}$, and so on), whose binding comes mainly from the s electrons. The model neglects the contributions of the s and p bands, the variation of band width between elements (5d bands are wider than 3d bands, so 5d metals have larger cohesive energies), the double counting of electron repulsion, and the exchange energy and magnetism of free atoms.
5. Explain why the band structure of a supercell is completely equivalent to that of the primitive cell, whereas the Peierls distortion really changes the band structure.

   **Answer** Choosing a supercell only changes the description; the atoms do not move, and the translational symmetry of the Hamiltonian is still that of period $a$. The Brillouin zone of the supercell is half as large, and the part of the primitive band with $\lvert k\rvert > \pi/2a$ folds in after translation by the reciprocal lattice vector $\pi/a$; at the new zone boundary $k' = \pi/a'$ the two bands meet degenerately with no gap. The Peierls distortion moves the atoms, so the translational period of the Hamiltonian really becomes $2a$, and $\beta_1 \ne \beta_2$ lifts the degeneracy at the zone boundary and opens a gap $2\lvert\beta_1 - \beta_2\rvert$.
6. Prove that the reciprocal lattice of a face-centered cubic lattice (cubic cell edge $a$) is a body-centered cubic lattice.

   **Answer** Take the primitive vectors of fcc as $\boldsymbol{a}_1 = \frac a2(0,1,1)$, $\boldsymbol{a}_2 = \frac a2(1,0,1)$, $\boldsymbol{a}_3 = \frac a2(1,1,0)$, with primitive cell volume $V = a^3/4$. Since $\boldsymbol{a}_2\times\boldsymbol{a}_3 = \frac{a^2}{4}(-1,1,1)$, $\boldsymbol{b}_1 = \frac{2\pi}{V}\cdot\frac{a^2}{4}(-1,1,1) = \frac{2\pi}{a}(-1,1,1)$; similarly $\boldsymbol{b}_2 = \frac{2\pi}{a}(1,-1,1)$ and $\boldsymbol{b}_3 = \frac{2\pi}{a}(1,1,-1)$. These are precisely the primitive vectors of the body-centered cubic lattice with cubic cell edge $\frac{4\pi}{a}$ (vectors from the center of the cube to three of its vertices, $\frac{4\pi}{a}\cdot\frac12(\pm1,\pm1,\pm1)$).
7. Why is silicon unsuitable for light-emitting diodes while $\ce{GaAs}$ is suitable? Explain in terms of bands what changes on going from silicon to $\ce{GaAs}$.

   **Answer** Silicon has the diamond structure. s–p mixing opens a gap only near X, with the VBM at $\Gamma$ and the CBM near X, so the gap is indirect: the electron at the bottom of the conduction band and the hole at the top of the valence band differ in $\boldsymbol{k}$, radiative recombination must simultaneously absorb or emit a phonon to make up the momentum, the probability is very low, and the energy is mostly released as heat. $\ce{GaAs}$ has the zinc blende structure; its two kinds of atom have different orbital energies, so a gap exists at X even without s–p mixing, and the mixing raises the antibonding states at X, moving the CBM to $\Gamma$. The gap becomes direct, and electrons and holes can recombine directly and emit light.
