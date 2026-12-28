---
title: Electronic Structure of Surface Adsorption
source_hash: d695583cba54
---

Solid surfaces are the working parts of sensors, electrodes, and heterogeneous catalysts, and one of the most important properties of a surface is how strongly it adsorbs molecules. From the standpoint of electronic structure, surface adsorption is chemical bonding between two very different systems: a periodic solid with continuous **energy bands** on one side and a molecule with discrete energy levels on the other. [6.3.20](/6.3.20) describes **adsorption** from the viewpoint of thermodynamics and kinetics (adsorption isotherms, physisorption and chemisorption, heats of adsorption). This chapter addresses a more basic question: why and how do molecules bond to surfaces, and what determines the strength of the bond? Section 20.1 introduces two tools for analyzing bonding in periodic systems. Section 20.2 extends **frontier orbital** theory from intermolecular interactions to molecule–surface systems, points out the new features that arise because the **Fermi level** of a metal acts as an electron reservoir, and takes the adsorption of CO on Ni(100) as an example. Section 20.3 builds the d-band model of adsorption on transition-metal surfaces and explains why gold is the most inert metal. Section 20.4 discusses how the d-band center can be tuned through crystal facets, strain, and alloying. The chapter draws on the orbital interaction rules of [6.2.8](/6.2.8), the second-order perturbation theory of [6.2.3](/6.2.3), the surface planes and adsorption sites of [6.2.18](/6.2.18), and the bands and density of states of [6.2.19](/6.2.19). On this basis, [6.2.21](/6.2.21) builds the linear relations and Sabatier analysis of surface catalysis.

## 20.1. Tools for Analyzing Bonding in Periodic Systems

Bonding in a molecule can be read from the coefficients of its molecular orbitals and from Mulliken population analysis ([6.2.12](/6.2.12)). A periodic system has infinitely many crystal orbitals (Bloch functions) whose energies form bands, so, as for the **density of states**, we sum these quantities over the whole Brillouin zone and plot them as functions of energy.

**Definition 20.1.1** Weighting each crystal orbital in the density of states by its Mulliken share of the atomic orbital $\chi_\mu$,

$$
\rho_\mu(E) = \sum_{n,\boldsymbol{k}} \Big(\sum_\nu c_{\mu n}^*(\boldsymbol{k})\, c_{\nu n}(\boldsymbol{k})\, S_{\mu\nu}(\boldsymbol{k})\Big)\, \delta\big(E - E_n(\boldsymbol{k})\big),
$$
gives the **projected density of states** (PDOS) of $\chi_\mu$. Summing over an atom or a group of orbitals gives the projected density of states of that atom or fragment; the sum of the projected densities of states over all orbitals is the total density of states.

The projected density of states answers the question of which atoms and which orbitals the electrons in a given energy range mainly come from. Integrating it up to the Fermi level gives the electron population of the orbital.

**Definition 20.1.2** For a pair of atomic orbitals $\chi_\mu$ (on atom A) and $\chi_\nu$ (on atom B), the quantity

$$
\operatorname{COOP}_{\mu\nu}(E) = \sum_{n,\boldsymbol{k}} 2\operatorname{Re}\big[c_{\mu n}^*(\boldsymbol{k})\, c_{\nu n}(\boldsymbol{k})\big]\, S_{\mu\nu}(\boldsymbol{k})\, \delta\big(E - E_n(\boldsymbol{k})\big)
$$
is called the **crystal orbital overlap population** (COOP). Summing over all orbital pairs on A and B gives the COOP of the A–B bond. Energy ranges where it is positive are A–B bonding, and ranges where it is negative are A–B antibonding. Its integral up to the Fermi level is the A–B overlap population, a measure of bond strength.

COOP generalizes the Mulliken overlap population to energy bands (it was introduced by the Hoffmann school in extended Hückel calculations). Modern plane-wave DFT calculations often use the crystal orbital Hamilton population (COHP), in which Hamiltonian matrix elements replace overlap matrix elements. The sign conventions of the two are opposite: it is customary to plot $-\mathrm{COHP}$ so that bonding is positive.

## 20.2. Frontier Orbital Theory of Surface Adsorption

### 20.2.1. Four Types of Pairwise Orbital Interaction

Whether two systems can bond can be judged from the pairwise interactions between their orbitals. By second-order **perturbation theory** ([6.2.3](/6.2.3), or the expansion in [6.2.8](/6.2.8) of the interaction of two orbitals with a large energy gap), the energy change of orbital $i$ on mixing with orbital $j$ is

$$
\Delta E \approx \frac{\lvert H_{ij}\rvert^2}{E_i^{(0)} - E_j^{(0)}},
$$
so the conditions for a strong interaction are the three bonding principles of [6.2.8](/6.2.8): similar energies, matching symmetry, and large overlap ($\lvert H_{ij}\rvert$ is roughly proportional to the **overlap integral**). According to the occupation of the two orbitals, there are four types of interaction:

| Type | Occupation | Result (between two molecules) |
|---|---|---|
| ①, ② | An occupied orbital of A with an empty orbital of B, or the reverse | Two electrons enter the bonding orbital; net stabilization: bonding |
| ③ | Two occupied orbitals | Bonding and antibonding orbitals are both filled; the antibonding one rises more than the bonding one falls (with overlap included): net repulsion |
| ④ | Two empty orbitals | No electrons, hence no substantial interaction |

Only types ① and ② contribute to bonding, and among them the pair closest in energy is the HOMO of one partner with the LUMO of the other. This is the basis on which frontier orbital theory judges reactivity. Type ③ is the origin of the **Pauli repulsion** between two closed-shell molecules.

### 20.2.2. Molecule–Surface Interaction: The Fermi Level as an Electron Reservoir

When a molecule interacts with a metal surface, the metal side does not consist of a set of discrete levels but of continuous bands filled up to the Fermi level $\varepsilon_{\mathrm{F}}$. The metal is like a sea of electrons (a reservoir): gaining or losing a few electrons hardly changes $\varepsilon_{\mathrm{F}}$. This feature (which can be counted as a fifth kind of interaction: electron exchange between the levels formed on adsorption and the metal's Fermi sea) allows types ③ and ④ to contribute to bonding as well:

- ③: an occupied molecular orbital interacts with occupied metal states. If the antibonding combination is pushed above $\varepsilon_{\mathrm{F}}$, its electrons flow into the Fermi sea of the metal, leaving the filled bonding combination: the net result is bonding.
- ④: an empty molecular orbital interacts with empty metal states. If the bonding combination falls below $\varepsilon_{\mathrm{F}}$, the metal pours electrons into it, again forming a chemical bond.

![The four cases of two-orbital interaction: (a) an occupied and an empty orbital, net bonding; (b) two occupied orbitals, with bonding and antibonding combinations both filled, net repulsion; (c) the same two occupied orbitals on a metal surface, where the antibonding combination lies above the Fermi level and its electrons flow into the metal, net bonding; (d) two empty orbitals on a metal surface, where the bonding combination falls below the Fermi level and is filled](./plots/four-interactions.py)

The picture of molecule–surface bonding is therefore richer than that of molecule–molecule bonding: to decide whether a bond forms, we must look not only at the occupation of the orbitals but also at where the resulting bonding and antibonding states lie relative to $\varepsilon_{\mathrm{F}}$. This is the starting point of the d-band model of Section 20.3.

### 20.2.3. Adsorption of CO on Ni(100)

The adsorption of CO on transition-metal surfaces is the classic example of surface chemistry. Among the valence molecular orbitals of CO ([6.2.8](/6.2.8)), the HOMO $5\sigma$ is mainly a lone pair on the outer side of C, and the LUMO $2\pi^*$ is dominated by the C 2p orbitals. A molecular model, $\ce{NiH5-}$ (one Ni atom standing for the surface), reveals two main interactions: $5\sigma$ donates electrons into the Ni $\mathrm{d}_{z^2}$ orbital (σ coordination), and the Ni $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$ orbitals donate back into $2\pi^*$ (**π back-bonding**), just as in metal carbonyl complexes ([6.1.5](/6.1.5)). This picture is called the *Blyholder model* and was proposed by Blyholder in 1964.

Extended Hückel calculations for Ni(100)-c(2×2)-CO (Sung and Hoffmann, 1985) give a finer picture:

| Orbital | Before adsorption | After adsorption | Interaction |
|---|---|---|---|
| Surface Ni $\mathrm{d}_{xz}, \mathrm{d}_{yz}$ | $3.81$ | $3.31$ | With $2\pi^*$: type ② (back-donation from the occupied part of d into the empty $2\pi^*$) |
| CO $2\pi^*$ | $0$ | $0.74$ | |
| Surface Ni $\mathrm{d}_{z^2}$ | $1.93$ | $1.43$ | With $5\sigma$: type ③ (both are nearly full) |
| CO $5\sigma$ | $2$ | $1.62$ | |

(The entries are electron populations.) In the total density of states, the metal part changes little on adsorption (the buffering effect of the Fermi sea), and the CO levels merge into the bands, so the interactions are hard to discern directly. The projected density of states and COOP, however, show them clearly:

1. The interaction between $5\sigma$ and the almost filled $\mathrm{d}_{z^2}$ is of type ③. Their antibonding combination is pushed above $\varepsilon_{\mathrm{F}}$ and partly emptied, so both $5\sigma$ and $\mathrm{d}_{z^2}$ lose electrons, which does not happen in the molecular model.
2. $2\pi^*$ gains $0.74$ electrons from the Ni $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$ orbitals (type ②, possibly also including a type ④ interaction between the empty part of the d band and $2\pi^*$).
3. The Ni–C overlap population is $0.84$. The C–O overlap population falls from $1.21$ in free CO to $1.04$, because electrons enter $2\pi^*$, which is C–O antibonding, and leave $5\sigma$, which is slightly C–O bonding. This agrees with the experimental observation that the C–O stretching frequency drops on adsorption.

Part of the electrons lost by $5\sigma$ and $\mathrm{d}_{z^2}$ goes into $2\pi^*$, and the rest ends up near the Fermi level of the metal.

### 20.2.4. Chemisorption Is a Compromise

The electrons that move to the vicinity of the Fermi level fill states of the metal that are metal–metal antibonding (the Fermi level of a transition metal lies in the upper part of the d band), so the bonds between surface atoms are weakened. In other words, the price of bonding an adsorbed molecule to a surface is the weakening of bonds between surface atoms (extending over several atomic layers). Surface bonding is a compromise between the two, and the weakening of bonds between surface atoms can lead to adsorption-induced surface reconstruction. Another example is the chemisorption of $\ce{C2H2}$ on Pt(111): calculations show that the Pt–Pt overlap population between the Pt atoms bonded to acetylene decreases markedly.

This compromise also explains why chemisorption often has an energy barrier. In a type ③ interaction, bond making competes with bond breaking (bonds within the molecule, bonds between surface atoms, and Pauli repulsion between closed shells), which amounts to a competition between two potential energy surfaces:

- An approaching adsorbate first feels Pauli repulsion, which decays exponentially with distance ($\sim \mathrm{e}^{-\zeta r}/r$). Far away there is van der Waals attraction, which between an atom and a flat surface behaves as $-C_3/r^3$ (unlike the $-C_6/r^6$ between two atoms, so the physisorption potential differs in form from the Lennard-Jones 12-6 potential between two atoms).
- Stabilization by chemical bonding is proportional to the square of the overlap integral, $\sim -\mathrm{e}^{-\zeta r}$, and is accompanied by a nearly constant electron transfer energy.

If the two potential energy curves cross above the energy of the gas-phase molecule, chemisorption has to overcome an energy barrier, and the physisorbed state is a precursor of the chemisorbed one. This is the relationship between **physisorption** and **chemisorption** that [6.3.20](/6.3.20#sec-20.2.3) describes with a Lennard-Jones potential energy diagram. Depending on the relative positions of the two curves there are three cases: physisorption first, followed by crossing a barrier into chemisorption; physisorption only; and chemisorption only (nonactivated). Atomic force microscopy can measure this transition directly: the forces between a tip terminated with an adsorbed CO molecule and single Si, Cu, and Fe adatoms on Cu(111) show only physisorption for Si and Cu, but a transition from physisorption to chemisorption for Fe. Van der Waals forces are of the order of $10\,\mathrm{pN}$, chemical bond forces about $100\,\mathrm{pN}$.

### 20.2.5. Choice of Adsorption Site

A molecule may adsorb on a top, bridge, or hollow site of a surface ([6.2.18](/6.2.18)), and frontier orbital analysis also accounts for the choice of site.

**Example 20.2.1** Adsorption of ethylidyne ($\ce{CH3C}$≡) on Pt(111). Among the valence orbitals of C, an $a_1$ orbital (σ type) pointing toward the surface and a degenerate pair of $e$ orbitals (π type) take part in bonding. On a top site, $e$ overlaps only with the $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$ orbitals of one Pt atom, the resulting Pt–C antibonding combination $e - (xz, yz)$ still lies below $\varepsilon_{\mathrm{F}}$ and is filled, and the Pt–C overlap population is only $0.78$. In a threefold hollow site, $e$ overlaps with three Pt atoms at once; the large overlap integral pushes the antibonding combination above $\varepsilon_{\mathrm{F}}$, and the Pt–C overlap population reaches $1.60$. Ethylidyne therefore adsorbs in the threefold hollow, in agreement with experiment.

:::

The site of CO on close-packed transition-metal surfaces is a more delicate matter. σ donation is directional and favors the top site, whereas $2\pi^*$ back-donation overlaps with more metal atoms on bridge and hollow sites and favors high coordination. The choice between top and bridge or hollow sites depends on the competition between the σ and π interactions, and the outcome differs between metals and coverages (on Pt(111) at low coverage the top site dominates). Approximate electronic structure calculations often get it wrong, and it is a classic test of theoretical methods.

### 20.2.6. Symmetry and Bands

Symmetry (phase) matching also determines the strength of molecule–surface interactions, but now bands have to be considered: crystal orbitals with different $\boldsymbol{k}$ in the same band have different phase distributions around the adsorption site, so their overlap with adsorbate orbitals differs too. Take a σ-type lone-pair orbital n adsorbed on top of an atom in a one-dimensional chain:

- With the $\mathrm{d}_{z^2}$ band: n always overlaps the $\mathrm{d}_{z^2}$ orbital of the atom directly below. At the bottom of the band (all $\mathrm{d}_{z^2}$ orbitals in phase), the tail of n also overlaps the neighboring orbitals in phase and the interaction is largest; at the top of the band (neighbors out of phase), the neighbors' contributions partly cancel it and the interaction is smallest.
- With the $\mathrm{d}_{xz}$ band: the overlap of n with the $\mathrm{d}_{xz}$ orbital directly below is zero (symmetry mismatch). The contributions of the left and right neighbors cancel by mirror symmetry at both band edges (all orbitals carry the same sign at $k = 0$, and the sign alternates at $k = \pi/a$; in both cases the left and right neighbors have equal coefficients), and they survive only in the middle of the band (where the two neighbors have coefficients of opposite sign).

In analyzing molecule–surface interactions we must therefore determine which region of a surface band the molecular orbital interacts with, rather than looking only at the average energy of the band.

### 20.2.7. The Role of the Fermi Level

The Fermi level of a metal corresponds to the HOMO level of a molecule, and because the metal is an electron reservoir, its role is even more prominent than that of the HOMO in molecules. Broadly speaking, the higher the Fermi level (the smaller the work function), the more electrons can enter the $2\pi^*$ orbital of CO and the corresponding bonding combinations, and the stronger CO adsorbs. Chemical reactions on metal surfaces are also affected by the Fermi level. For example, C–C coupling between surface $\mathrm{CH}_x$ fragments occurs more readily on surfaces with a lower Fermi level, because lowering the Fermi level removes electrons from surface states that are C–C antibonding.

## 20.3. The d-Band Model of Surface Adsorption

### 20.3.1. Motivation: Why Gold Is the Most Inert Metal

Gold is the "noblest" of the metals. Hammer and Nørskov (1995) probed surface reactivity with the dissociative adsorption of $\ce{H2}$: on Ni and Pt surfaces $\ce{H2}$ dissociates almost without a barrier; on Cu a barrier must be overcome; on Au the barrier is highest and dissociative adsorption is endothermic. Across a series of surfaces, the dissociation barrier is proportional to the reaction energy of dissociative adsorption (this is the BEP relation of [6.2.21](/6.2.21)), so it suffices to examine the final state, the adsorption of H atoms on the surface. Surface reactivity (the ability to react with atoms and molecules) does not follow the same order as the reactivity of the bulk (the tendency to form compounds and alloys); only the former is discussed below.

Extending from level–level interactions to band–band interactions, the interaction of a transition-metal surface with an adsorbate has two parts:

- The interaction of the adsorbate with the sp band is strong, but the sp band is wide and half filled, and this part varies little from metal to metal.
- The interaction of the adsorbate with the d band determines the differences between metals. The d band is narrow, and an adsorbate level interacting with it splits into bonding and antibonding states. Both the lowering of the bonding state and the raising of the antibonding state are proportional to $\lvert H_{ij}\rvert^2$, and their difference (the antibonding state rises more than the bonding state falls) is the **Pauli repulsion**, called the orthogonalization penalty in the literature.

For the adsorption of an H atom, the antibonding states formed between H 1s and the d band are essentially empty on Ni and Pt and essentially filled on Cu and Au. This is connected with the filling of the d band: in the solid, the d bands of Ni and Pt are not full (about $\mathrm{d}^9$), whereas those of Cu and Au are full ($\mathrm{d}^{10}$), and accordingly the antibonding states lie above $\varepsilon_{\mathrm{F}}$ in the former and below it in the latter. Hence the surface reactivity is Ni, Pt > Cu, Au, a filling effect.

To compare Cu and Au, which are both $\mathrm{d}^{10}$, we must also consider the coupling matrix element. The difference between the rise of the antibonding state and the fall of the bonding state is proportional to $\lvert H_{ij}\rvert^2$, written $V_{\mathrm{sd}}^2$ for the interaction between H 1s and the metal d orbitals. From 3d to 5d, the d orbitals become more extended and $V_{\mathrm{sd}}^2$ with H 1s increases. On Cu and Au, where the antibonding states are filled, a larger $V_{\mathrm{sd}}^2$ means stronger repulsion, so Au is more inert than Cu; on Ni and Pt, where the antibonding states are empty, a larger $V_{\mathrm{sd}}^2$ mainly strengthens bonding, and Pt and Ni have similar reactivity. Au combines a filled d band with the largest coupling matrix element, so its surface is the most inert of all metals. This qualitative analysis is the germ of the d-band model, which we now make quantitative.

### 20.3.2. The Newns–Anderson Model

**Definition 20.3.1 (Newns–Anderson Model)** The model in which one valence level $\lvert a\rangle$ of the adsorbate (energy $\varepsilon_{\mathrm{a}}$) couples through matrix elements $V_{ak}$ to the continuous band $\{\lvert k\rangle\}$ of the metal (energies $\varepsilon_k$), with electron–electron interactions neglected, is defined by the Hamiltonian

$$
\hat H = \varepsilon_{\mathrm{a}}\lvert a\rangle\langle a\rvert + \sum_k \varepsilon_k \lvert k\rangle\langle k\rvert + \sum_k \big(V_{ak}\lvert a\rangle\langle k\rvert + V_{ak}^*\lvert k\rangle\langle a\rvert\big).
$$

Solving the model (with Green's functions; we omit the derivation) gives the projected density of states of the adsorbate level,

$$
\rho_{\mathrm{a}}(E) = \frac{1}{\pi}\,\frac{\Delta(E)}{\big(E - \varepsilon_{\mathrm{a}} - \Lambda(E)\big)^2 + \Delta(E)^2},
\qquad
\Delta(E) = \pi\sum_k \lvert V_{ak}\rvert^2\,\delta(E - \varepsilon_k),
\tag{20.1}
$$
where the chemisorption function $\Delta(E)$ is the metal density of states weighted by the coupling strength, and $\Lambda(E) = \frac{1}{\pi}\,\mathcal{P}\!\int \frac{\Delta(E')}{E - E'}\,\mathrm{d}E'$ is its Hilbert transform ($\mathcal{P}$ denotes the principal value), which shifts the level. There are two limits:

1. Wide-band limit (bandwidth $W_k \gg \lvert V_{ak}\rvert$, with $\varepsilon_{\mathrm{a}}$ in the middle of the band): $\Delta$ is approximately constant and $\Lambda \approx 0$, so $\rho_{\mathrm{a}}(E)$ is a Lorentzian centered at $\varepsilon_{\mathrm{a}}$ with half-width $\Delta$, and the broadening is $\Delta \propto \lvert V_{ak}\rvert^2$. This is the lifetime broadening of the level given by **Fermi's golden rule**: an electron in the adsorbate level can make a transition into the continuum of states of the metal.
2. Narrow-band limit ($W_k \ll \lvert V_{ak}\rvert$): the band is approximated by a single level $\varepsilon_k$, and the problem reduces to the two-level interaction between molecules, with split bonding and antibonding states; for a large energy gap $\Delta E \approx \lvert V_{ak}\rvert^2/(\varepsilon_{\mathrm{a}} - \varepsilon_k)$.

The basic approximation of the d-band model is that trends in bonding on transition-metal surfaces are determined by the d band alone. The interaction of the adsorbate with the sp band is close to the first limit: the sp bands of all transition metals are wide (delocalized) and half filled, and the lowering of the bonding energy is roughly the same, denoted $\Delta E_{\mathrm{s}}$. The interaction of the adsorbate with the d band is close to the second limit: the d band is narrow (localized) and forms bonding and antibonding states; this part, denoted $\Delta E_{\mathrm{d}}$, varies with the metal.

![Numerical solutions of the Newns–Anderson model (a semi-elliptical d band plus a constant broadening from the wide sp band; energies measured from the Fermi level, occupied parts shaded): (a) levels resembling the 5σ and 2π* of CO interacting with the d band, where 5σ forms a bonding state below the d band and a partly empty antibonding state above it, and part of 2π* falls below the Fermi level after interacting with the d band and is filled; (b) one adsorbate level (εa = −5 eV) interacting with d bands of different centers, where the antibonding state crosses the Fermi level and empties as the d-band center rises; (c) the d-band contribution to the adsorption energy (hybridization energy only) strengthens as the d-band center rises, more markedly for a larger coupling matrix element](./plots/newns-anderson.py)

### 20.3.3. The d-Band Center and d-Band Width

**Definition 20.3.2** Take $\varepsilon_{\mathrm{F}}$ as the zero of energy, and let $\rho_{\mathrm{d}}(\varepsilon)$ be the projected density of states of the d band of a metal surface atom. Its normalized first moment

$$
\varepsilon_{\mathrm{d}} = \frac{\int_{-\infty}^{\infty} \varepsilon\,\rho_{\mathrm{d}}(\varepsilon)\,\mathrm{d}\varepsilon}{\int_{-\infty}^{\infty} \rho_{\mathrm{d}}(\varepsilon)\,\mathrm{d}\varepsilon}
$$
is called the **d-band center**, and

$$
W_{\mathrm{d}} = \left(\frac{\int_{-\infty}^{\infty} \varepsilon^2\,\rho_{\mathrm{d}}(\varepsilon)\,\mathrm{d}\varepsilon}{\int_{-\infty}^{\infty} \rho_{\mathrm{d}}(\varepsilon)\,\mathrm{d}\varepsilon} - \varepsilon_{\mathrm{d}}^2\right)^{1/2}
$$
is called the d-band width.

$W_{\mathrm{d}}^2$ is the normalized second moment minus the square of the first moment, that is, the second central moment about $\varepsilon_{\mathrm{d}}$ (the same relation as $\operatorname{Var}(X) = \mathbb{E}[X^2] - (\mathbb{E}X)^2$ for the variance): $W_{\mathrm{d}}$ describes the spread of the d band about its center. A semi-elliptical d band of half-width $w$ has $W_{\mathrm{d}} = w/2$.

The d-band centers of the close-packed surfaces of several metals (DFT calculations, Ruban et al., 1997) are as follows:

| 3d | $\varepsilon_{\mathrm{d}}/\mathrm{eV}$ | 4d | $\varepsilon_{\mathrm{d}}/\mathrm{eV}$ | 5d | $\varepsilon_{\mathrm{d}}/\mathrm{eV}$ |
|---|---|---|---|---|---|
| Ni | $-1.29$ | Pd | $-1.83$ | Pt | $-2.25$ |
| Cu | $-2.67$ | Ag | $-4.30$ | Au | $-3.56$ |

### 20.3.4. The d-Band Center and Bond Strength

Consider the Newns–Anderson model for the interaction of O 2p with the Pd d band: the d band is approximated by a semi-ellipse, the d-band filling ($f = 0.9$) and $V_{\mathrm{pd}}$ are held fixed, and only $\varepsilon_{\mathrm{d}}$ is changed ($W_{\mathrm{d}}$ changes with it). The result is that the interaction $\Delta E$ strengthens as $\varepsilon_{\mathrm{d}}$ rises. This is the opposite of what one expects for two molecules: for two discrete levels, second-order perturbation theory gives $\Delta E \sim -(1-f)V_{\mathrm{pd}}^2/(\varepsilon_{\mathrm{d}} - \varepsilon_{\mathrm{p}})$, so as $\varepsilon_{\mathrm{d}}$ rises and moves away from $\varepsilon_{\mathrm{p}}$ the interaction should weaken. The reason lies in the special nature of surface bonding (20.2.2): the bonding states consist mainly of the adsorbate level (localized), while the antibonding states consist mainly of the d band, have a shape similar to the d density of states, and lie near the upper edge of the d band. A rising $\varepsilon_{\mathrm{d}}$ pushes more and more antibonding states above $\varepsilon_{\mathrm{F}}$, where they are empty, and bonding strengthens. The d-band filling $f$ therefore cannot describe adsorption completely, and $\varepsilon_{\mathrm{d}}$ is a better descriptor.

The same picture explains the trend in the adsorption of O atoms on transition-metal surfaces: from left to right along a period, the d-band center moves down, the antibonding states gradually fall below $\varepsilon_{\mathrm{F}}$ and are filled, and bonding weakens. Within each period (3d, 4d, 5d), $\varepsilon_{\mathrm{d}}$ varies monotonically and correlates well with the variation of the O adsorption energy. The correlation arises from the connection between the position of $\varepsilon_{\mathrm{d}}$ and that of the antibonding states. Because the antibonding states usually lie near the upper edge of the d band, the d-band width also plays a part. Newns–Anderson calculations show that bonding depends far less on $W_{\mathrm{d}}$ than on $\varepsilon_{\mathrm{d}}$, but replacing $\varepsilon_{\mathrm{d}}$ by the approximate upper edge $\varepsilon_{\mathrm{d}} + W_{\mathrm{d}}/2$ does improve the linear correlation with adsorption energies.

### 20.3.5. Group Trends and the d-Band Model

$\varepsilon_{\mathrm{d}}$ does not accurately describe the trends among metals of the same group. For example, O adsorption strength follows Cu > Ag > Au, whereas $\varepsilon_{\mathrm{d}}$ follows Cu > Au > Ag. Group trends come from Pauli repulsion (the orthogonalization penalty):

$$
\Delta E_{\mathrm{d}}^{\mathrm{orth}} \propto V_{a\mathrm{d}}^2 .
$$
From 3d to 5d, $V_{a\mathrm{d}}^2$ increases and the repulsion grows (for the same reason that Au is more inert than Cu in 20.3.1).

**Definition 20.3.3 (d-Band Model)** The theory that decomposes the chemisorption energy on a transition-metal surface as

$$
\Delta E = \Delta E_{\mathrm{s}} + \Delta E_{\mathrm{d}}, \qquad \Delta E_{\mathrm{d}} = \Delta E_{\mathrm{d}}^{\mathrm{hyb}} + \Delta E_{\mathrm{d}}^{\mathrm{orth}},
\tag{20.2}
$$
assumes that $\Delta E_{\mathrm{s}}$ varies little between metals, so that differences between metals come only from $\Delta E_{\mathrm{d}}$, and describes $\Delta E_{\mathrm{d}}$ by the d-band center $\varepsilon_{\mathrm{d}}$ and the coupling matrix element $V_{a\mathrm{d}}^2$ (the hybridization term $\Delta E_{\mathrm{d}}^{\mathrm{hyb}}$ is determined mainly by $\varepsilon_{\mathrm{d}}$, and the orthogonalization term $\Delta E_{\mathrm{d}}^{\mathrm{orth}} \propto V_{a\mathrm{d}}^2$) is called the Hammer–Nørskov **d-band model**.

### 20.3.6. Experimental Evidence

X-ray emission spectroscopy (XES) probes occupied states and X-ray absorption spectroscopy (XAS) probes empty states; projected onto the adsorbed atom, the two show the adsorbate–metal bonding and antibonding states directly. Take N atoms adsorbed on Ni(100) and Cu(100): bonding and antibonding states are observed on both surfaces. The $\varepsilon_{\mathrm{d}}$ of Cu lies below that of Ni, and its antibonding states are almost completely filled, so the XAS signal, which probes empty states, is very weak. This supports the qualitative chemical picture of the d-band model.

## 20.4. Tuning the d-Band Center

### 20.4.1. Second Moment and Coordination

For the adsorption of a given adsorbate on a series of surfaces of the same transition metal (structural perturbations), $\varepsilon_{\mathrm{a}}$ and $V_{a\mathrm{d}}$ are approximately constant, so tuning $\varepsilon_{\mathrm{d}}$ systematically tunes the adsorption strength. This is of great importance in the design of heterogeneous catalysts ([6.2.21](/6.2.21)).

Here the d-band filling is fixed, and $\varepsilon_{\mathrm{d}}$ can be tuned through $W_{\mathrm{d}}$: for a d band more than half filled (late transition metals), if the band narrows while its center stays put, the number of states below $\varepsilon_{\mathrm{F}}$ increases. To keep the number of electrons constant (the Fermi level being fixed by the bulk metal), the d-band center must move up. Hence a narrower d band means a higher $\varepsilon_{\mathrm{d}}$, and a wider d band a lower $\varepsilon_{\mathrm{d}}$. In turn, $W_{\mathrm{d}}$ is determined by the coordination with neighbors:

**Proposition 20.4.1** In the **tight-binding model**, take the on-site energy of atom $i$ as the zero of energy. The second moment of the local density of states of atom $i$ is

$$
\mu_2^{(i)} = \langle i\rvert \hat H^2 \lvert i\rangle = \sum_j \lvert H_{ij}\rvert^2 ;
$$
if atom $i$ has $Z$ equivalent neighbors, with hopping integral $\beta$ to each of them, then $\mu_2^{(i)} = Z\beta^2$.

**Proof** Inserting the completeness relation $\sum_j \lvert j\rangle\langle j\rvert = 1$ gives $\langle i\rvert\hat H^2\lvert i\rangle = \sum_j \langle i\rvert\hat H\lvert j\rangle\langle j\rvert\hat H\lvert i\rangle = \sum_j\lvert H_{ij}\rvert^2$; in the nearest-neighbor approximation only the $Z$ neighbors have a nonzero $H_{ij} = \beta$ ($H_{ii} = 0$). On the other hand, expanding in eigenstates of $\hat H$, $\langle i\rvert\hat H^2\lvert i\rangle = \sum_n E_n^2\lvert\langle i\vert n\rangle\rvert^2 = \int E^2\rho_i(E)\,\mathrm{d}E$, which is precisely the second moment of the local density of states. $\square$

For the d band, taking the d-band center as the zero of energy gives

$$
W_{\mathrm{d}}^2 \propto Z\,V_{\mathrm{dd}}^2 ,
\tag{20.3}
$$
so there are two factors that can be tuned: the coordination number $Z$ and the coupling matrix element $V_{\mathrm{dd}}$ between neighbors.

### 20.4.2. Tuning by Crystal Facet

Changing the crystal facet changes the **coordination number** $Z$ of the surface atoms ($Z = 12$ in the bulk of an fcc metal; $Z = 9$ for surface atoms of the (111) face, $Z = 8$ on the (100) face, $Z = 7$ for the outermost atoms of the (110) face, and still lower at step edges and kinks). The smaller $Z$ is, the narrower $W_{\mathrm{d}}$, the higher $\varepsilon_{\mathrm{d}}$, and the stronger the adsorption. This explains why low-coordinated sites such as steps and kinks usually adsorb more strongly and are more reactive.

**Example 20.4.1** By Eq. (20.3), the d-band width of a surface atom on fcc(111) is about $\sqrt{9/12} \approx 0.87$ times the bulk value, and that of an outermost atom on (110) about $\sqrt{7/12} \approx 0.76$ times. On a given metal, the adsorption strength therefore usually follows (111) < (100) < (110) < step.

:::

### 20.4.3. Tuning by Strain

Strain directly changes the distance $d$ between neighboring atoms, and $V_{\mathrm{dd}} \propto S_{\mathrm{dd}} \propto \mathrm{e}^{-\zeta d}$, so

$$
\text{tensile strain: }\ d\uparrow\ \Rightarrow\ V_{\mathrm{dd}}\downarrow\ \Rightarrow\ W_{\mathrm{d}}\downarrow\ \Rightarrow\ \varepsilon_{\mathrm{d}}\uparrow\ \Rightarrow\ \text{stronger adsorption};
$$
compressive strain has the opposite effect. On Ru(0001), for example, tensile strain strengthens the adsorption of O and CO and lowers the barrier for CO dissociation, while compressive strain does the reverse (Mavrikakis, Hammer, and Nørskov, 1998). Strain is also used to optimize electrocatalysts: the key intermediate *OH of the oxygen reduction reaction adsorbs on Pt slightly more strongly than is optimal, and applying compressive strain to Pt lowers $\varepsilon_{\mathrm{d}}$, weakens *OH adsorption, and raises the activity ([6.2.21](/6.2.21)).

### 20.4.4. Near-Surface Alloys

Introducing a second metal in the surface or subsurface layers to form a *near-surface alloy* also tunes $V_{\mathrm{dd}} \to W_{\mathrm{d}} \to \varepsilon_{\mathrm{d}}$ and can reduce the amount of noble metal needed; this was widely used to tune catalysts for the oxygen reduction reaction. There are two common types:

1. Subsurface alloys: for example, a layer of 3d transition-metal atoms (Fe, Co, Ni, etc.) is introduced in the subsurface of Pt(111), while the top layer remains Pt. The d band of the surface Pt is broadened by coupling with the subsurface 3d atoms, $\varepsilon_{\mathrm{d}}$ drops, and the adsorption of H and O weakens.
2. Overlayers: one atomic layer of a guest metal is deposited on the surface of a host metal. For instance, the $\varepsilon_{\mathrm{d}}$ of a Pd monolayer on different host metals varies with the host, and the measured hydrogen desorption potential varies accordingly: the lower $\varepsilon_{\mathrm{d}}$, the weaker H adsorption.

In analyzing these systems two origins must be distinguished: geometric effects (strain from lattice mismatch, which changes neighbor distances) and ligand effects (electronic coupling between different metal neighbors, which changes $V_{\mathrm{dd}}$ and the charge distribution). The two often coexist, and both act through $\varepsilon_{\mathrm{d}}$.

## Summary

| Topic | Key points |
|---|---|
| Analysis tools | The projected density of states (Definition 20.1.1) gives the orbital composition of the bands; the sign of COOP (Definition 20.1.2) distinguishes bonding from antibonding, and its integral up to $\varepsilon_{\mathrm{F}}$ is the overlap population |
| Four types of interaction | Occupied–empty: bonding; occupied–occupied: net repulsion between molecules; empty–empty: no interaction |
| Special features of surfaces | The metal is an electron reservoir with an almost constant Fermi level: the antibonding state of an occupied–occupied interaction empties if it lies above $\varepsilon_{\mathrm{F}}$, and the bonding state of an empty–empty interaction fills if it lies below $\varepsilon_{\mathrm{F}}$, so both can give bonding |
| CO/Ni(100) | $5\sigma$–$\mathrm{d}_{z^2}$ (type ③) and $2\pi^*$–$\mathrm{d}_{xz,yz}$ (back-donation); the C–O bond is weakened; surface metal–metal bonds are weakened too (compromise), which can cause reconstruction and adsorption barriers |
| Sites and the Fermi level | Sites with large overlap push the antibonding state above $\varepsilon_{\mathrm{F}}$ (Example 20.2.1); the CO site depends on the competition between σ and π; the higher the Fermi level, the stronger CO adsorbs |
| Newns–Anderson model | Eq. (20.1); Lorentzian broadening ($\propto V^2$) in the wide-band limit, two-level bonding and antibonding states in the narrow-band limit |
| d-band model | Eq. (20.2): $\Delta E_{\mathrm{s}}$ is nearly constant; the higher $\varepsilon_{\mathrm{d}}$, the emptier the antibonding states and the stronger the adsorption (opposite to the molecule–molecule trend); group trends are set by the Pauli repulsion from $V_{a\mathrm{d}}^2$; Au is the most inert: full d band and largest $V^2$ |
| Tuning $\varepsilon_{\mathrm{d}}$ | $W_{\mathrm{d}}^2 \propto ZV_{\mathrm{dd}}^2$ (Proposition 20.4.1); low coordination and tensile strain → narrow d band → high $\varepsilon_{\mathrm{d}}$ → strong adsorption; near-surface alloys combine geometric and ligand effects |

## Questions

1. Why is the interaction between two closed-shell molecules a net repulsion? Why can the same occupied–occupied interaction lead to bonding on a metal surface?

   **Answer** When the overlap integral $S$ is included, the antibonding orbital formed by two interacting levels rises more than the bonding orbital falls (the denominators of $E_\pm$ in [6.2.8](/6.2.8) are $1 \pm S$). With both orbitals filled, four electrons occupy the bonding and antibonding orbitals together and the net energy rises; this is Pauli repulsion. On a metal surface, if the antibonding combination is pushed above the Fermi level, its electrons flow into the Fermi sea of the metal, whose Fermi level, being that of an electron reservoir, hardly changes. The filled bonding combination that remains stabilizes the system, forming a chemical bond.

2. The C–O stretching frequency drops when CO adsorbs on a Ni surface; explain this with the orbital analysis of this chapter. How would the frequency change if an alkali metal were preadsorbed on the surface (lowering the work function)?

   **Answer** On adsorption, $2\pi^*$ (C–O antibonding) gains electrons from the metal $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$ orbitals and $5\sigma$ (slightly C–O bonding) loses electrons. The C–O overlap population falls from $1.21$ to $1.04$, the bond weakens, the force constant decreases, and the vibrational frequency drops. An alkali metal lowers the work function, which is equivalent to raising the Fermi level: more electrons enter $2\pi^*$, the C–O bond weakens further and the frequency drops further, while the metal–C bond strengthens (20.2.7).

3. Why does the d-band center $\varepsilon_{\mathrm{d}}$ describe the adsorption strength on transition-metal surfaces better than the d-band filling $f$? What can $\varepsilon_{\mathrm{d}}$ not explain?

   **Answer** The antibonding states formed between the adsorbate and the d band lie near the upper edge of the d band, and their position relative to $\varepsilon_{\mathrm{F}}$ determines how many of them are filled. That position is set by the energy of the d band relative to $\varepsilon_{\mathrm{F}}$, which $\varepsilon_{\mathrm{d}}$ describes most directly. At the same $f$, $\varepsilon_{\mathrm{d}}$ can still differ (for example, when facets or strain change $W_{\mathrm{d}}$), and Newns–Anderson calculations show that adsorption strength varies systematically with $\varepsilon_{\mathrm{d}}$. $\varepsilon_{\mathrm{d}}$ cannot explain the differences among metals of the same group (O adsorption follows Cu > Ag > Au, whereas $\varepsilon_{\mathrm{d}}$ follows Cu > Au > Ag); these require the orthogonalization term $\Delta E_{\mathrm{d}}^{\mathrm{orth}} \propto V_{a\mathrm{d}}^2$.

4. Predict: a single atomic layer of Pt is grown epitaxially on Au(111) (the lattice constant of Pt is about 4% smaller than that of Au). Does the surface Pt adsorb H more strongly or more weakly than Pt(111)? Give your reasons and possible complications.

   **Answer** The epitaxial Pt layer is forced to adopt the larger in-plane lattice constant of Au and is under tensile strain: the neighbor distance increases, $V_{\mathrm{dd}}$ decreases, $W_{\mathrm{d}}$ narrows, and $\varepsilon_{\mathrm{d}}$ rises, so by the d-band model H adsorption strengthens (geometric effect). Complications: electronic coupling between Pt and the underlying Au (ligand effect) also changes $\varepsilon_{\mathrm{d}}$; and whether the Pt monolayer stays pseudomorphic or intermixes with Au (Au has the lower surface energy and tends to segregate to the surface) affects the actual result.

5. Use Proposition 20.4.1 to estimate the d-band width of a corner atom of an fcc metal nanoparticle ($Z = 3$ to $6$; take $Z = 6$) relative to the bulk. What does this imply for the reactivity of small particles?

   **Answer** $W_{\mathrm{d}} \propto \sqrt{Z}$, and $\sqrt{6/12} \approx 0.71$, about seventy percent of the bulk value. With a narrower d band and higher $\varepsilon_{\mathrm{d}}$, corner and edge atoms adsorb more strongly. For systems that adsorb too weakly (such as Au), reducing the particle size and increasing the number of low-coordinated atoms can raise the activity, which is one reason why nanoscale gold catalyzes CO oxidation. For systems that already adsorb rather strongly, low-coordinated sites may instead be occupied by intermediates and deactivated (the Sabatier analysis of [6.2.21](/6.2.21)).
