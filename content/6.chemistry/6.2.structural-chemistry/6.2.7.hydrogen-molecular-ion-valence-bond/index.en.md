---
title: The Hydrogen Molecular Ion and Valence Bond Theory
source_hash: 5ebaf9bdfee7
---

From this chapter on we turn from atoms to molecules. Chemical bonding is the central question of chemistry: why atoms can combine into molecules (synthesis) and why they recombine in chemical reactions (transformation). Answering these questions requires the electronic structure of molecules, and the first step is to separate the motion of the nuclei from that of the electrons. This is the Born–Oppenheimer approximation (7.1), which gives rise to the concepts of the **potential energy curve** and the **potential energy surface**, the common starting point of molecular spectroscopy, statistical thermodynamics, and reaction dynamics later on. Within this approximation, $\ce{H2+}$, with only one electron, can be solved exactly (7.2), and its bonding and antibonding orbitals provide the orbital picture for understanding all molecules. We use it to discuss a question that looks simple but is in fact subtle: where does the lowering of energy in a chemical bond come from (7.3)? There are two complementary languages for the electronic structure of many-electron molecules: **valence bond theory** and **molecular orbital theory**. In this chapter we treat $\ce{H2}$ with valence bond theory (7.4), which leads to the concept of resonance (7.5) and to modern valence bond theory (7.6); molecular orbital theory and diatomic molecules are the subject of [6.2.8](/6.2.8). [6.1.3](/6.1.3) gave the qualitative picture of both theories, and this chapter and the next supply the quantum-mechanical derivations. The mathematical tools are the linear variation method and secular equations of [6.2.3](/6.2.3), and the two-electron spin functions and exchange symmetry of [6.2.4](/6.2.4) and [6.2.5](/6.2.5).

## 7.1. The Born–Oppenheimer Approximation

### 7.1.1. The Molecular Hamiltonian

$\ce{H2+}$ is the simplest molecule: two protons A and B and one electron. Let the positions of the protons be $\boldsymbol{R}_{\mathrm{A}}$ and $\boldsymbol{R}_{\mathrm{B}}$, the distances of the electron from the two nuclei $r_{\mathrm{A}}$ and $r_{\mathrm{B}}$, and the internuclear distance $R$. Its **Hamiltonian** is

$$
\hat{H} = -\frac{\hbar^2}{2m_{\mathrm{p}}}\nabla_{\mathrm{A}}^2 - \frac{\hbar^2}{2m_{\mathrm{p}}}\nabla_{\mathrm{B}}^2 - \frac{\hbar^2}{2m_{\mathrm{e}}}\nabla^2 - \frac{e^2}{4\pi\varepsilon_0 r_{\mathrm{A}}} - \frac{e^2}{4\pi\varepsilon_0 r_{\mathrm{B}}} + \frac{e^2}{4\pi\varepsilon_0 R},
$$
where $\nabla_{\mathrm{A}}^2$ and $\nabla_{\mathrm{B}}^2$ are Laplacians with respect to the coordinates of the two protons. This is a three-body problem and cannot be solved analytically. But two of the particles are protons, $m_{\mathrm{p}}/m_{\mathrm{e}} \approx 1836$ times heavier than the electron, and this difference in mass allows us to treat the motion of the nuclei separately from that of the electrons.

For a general molecule with electrons $i, j, \dots$ and nuclei $N$ (nuclear charge number $Z_N$, mass $M_N$), the Hamiltonian can be written

$$
\hat{H} = \hat{T}_{\mathrm{N}} + \hat{T}_{\mathrm{e}} + \hat{V}, \qquad
\hat{T}_{\mathrm{N}} = -\sum_N \frac{\hbar^2}{2M_N}\nabla_N^2, \quad
\hat{T}_{\mathrm{e}} = -\sum_i \frac{\hbar^2}{2m_{\mathrm{e}}}\nabla_i^2,
$$
where $\hat{V}$ contains all the Coulomb interactions: nucleus–electron attraction, electron–electron repulsion, and nucleus–nucleus repulsion.

### 7.1.2. Separating Nuclear and Electronic Motion

**Definition 7.1.1 (Born–Oppenheimer Approximation)** Electrons are much lighter and move much faster than nuclei, so when the nuclear positions change, the electrons adjust almost instantly to the corresponding state. We may therefore first regard the nuclei as fixed at positions $\boldsymbol{R} = (\boldsymbol{R}_1, \boldsymbol{R}_2, \dots)$ and solve the Schrödinger equation for the electrons in the Coulomb field of these nuclei, obtaining electronic energies $E_{\mathrm{e}}(\boldsymbol{R})$ that depend parametrically on the nuclear coordinates; we then use $E_{\mathrm{e}}(\boldsymbol{R})$ as the potential energy for nuclear motion and solve the nuclear Schrödinger equation. This is called the **Born–Oppenheimer approximation** (BO approximation).

The derivation is as follows. Write the molecular wavefunction as a product,

$$
\Psi(\boldsymbol{r}, \boldsymbol{R}) = \psi(\boldsymbol{r}; \boldsymbol{R})\,\Phi(\boldsymbol{R}),
$$
where $\boldsymbol{r}$ denotes all electronic coordinates, $\psi(\boldsymbol{r}; \boldsymbol{R})$ is an electronic wavefunction depending parametrically on the nuclear coordinates, and $\Phi(\boldsymbol{R})$ is the nuclear wavefunction. $\hat{T}_{\mathrm{e}}$ and $\hat{V}$ contain no derivatives with respect to $\boldsymbol{R}$ and act only on $\psi$; when $\hat{T}_{\mathrm{N}}$ acts on the product, the product rule gives

$$
\hat{T}_{\mathrm{N}}(\psi\Phi) = \psi\,\hat{T}_{\mathrm{N}}\Phi + W, \qquad
W = -\sum_N \frac{\hbar^2}{2M_N}\left(2\nabla_N\psi\cdot\nabla_N\Phi + \Phi\,\nabla_N^2\psi\right).
$$
The term $W$ comes from the variation of the electronic wavefunction with the nuclear coordinates, and each of its terms carries a factor $\hbar^2/M_N$. The electronic wavefunction varies with $\boldsymbol{R}$ on a length scale comparable to that of its variation with $\boldsymbol{r}$, so the ratio of the term in $\nabla_N^2\psi$ to the electronic kinetic energy is about $m_{\mathrm{e}}/M_N$. The term in $\nabla_N\psi\cdot\nabla_N\Phi$ has no diagonal contribution for a real, normalized, nondegenerate electronic state ($\int\psi\nabla_N\psi\,\mathrm{d}\boldsymbol{r} = \frac{1}{2}\nabla_N\int\psi^2\,\mathrm{d}\boldsymbol{r} = 0$) and only couples different electronic states. Hence $W$ can be neglected. Setting $W \approx 0$, the Schrödinger equation $\hat{H}\Psi = E\Psi$ separates into two equations:

1. the electronic Schrödinger equation (nuclear coordinates fixed):

   $$
   \left(\hat{T}_{\mathrm{e}} + \hat{V}\right)\psi_k(\boldsymbol{r}; \boldsymbol{R}) = E_k(\boldsymbol{R})\,\psi_k(\boldsymbol{r}; \boldsymbol{R}).
   $$
   The electronic energy $E_k(\boldsymbol{R})$ includes the electronic kinetic energy, the electron–nucleus attraction, the electron–electron repulsion, and the internuclear repulsion at that nuclear configuration (a constant);
2. the nuclear Schrödinger equation:

   $$
   \left[\hat{T}_{\mathrm{N}} + E_k(\boldsymbol{R})\right]\Phi(\boldsymbol{R}) = E\,\Phi(\boldsymbol{R}).
   $$
   Here the electronic energy $E_k(\boldsymbol{R})$ plays the role of the potential energy for nuclear motion, and $E$ is the total energy of the molecule. Molecular translation, rotation, vibration, and the nuclear motion in chemical reactions are all described by this equation ([6.2.15](/6.2.15), [6.2.16](/6.2.16)).

$W$ describes the coupling between electronic states induced by nuclear motion and is called *nonadiabatic coupling*. It links the nuclear motion to the electronic state $k$: when the energies $E_k(\boldsymbol{R})$ and $E_{k'}(\boldsymbol{R})$ of two electronic states come close, the nonadiabatic coupling grows, nuclear motion induces transitions between the electronic states, and the BO approximation breaks down. The approximation that keeps the diagonal part of $W$ (the correction within a single electronic state) and neglects only the coupling between different electronic states is called the adiabatic approximation, and the BO approximation is often loosely called by that name. For ground-state molecules near their equilibrium structures, electronic excitation energies are much larger than vibrational energies and the BO approximation is excellent. It fails mainly in electronically excited states, for example near conical intersections where two potential energy surfaces cross, which are the channels for radiationless transitions (**internal conversion**, [6.3.17](/6.3.17)) in photochemistry.

### 7.1.3. The Electronic Hamiltonian in Atomic Units

In atomic units ([6.2.1](/6.2.1): $\hbar = m_{\mathrm{e}} = e = 4\pi\varepsilon_0 = 1$, length unit $a_0$, energy unit $E_{\mathrm{h}}$), the electronic Hamiltonian of any molecule is

$$
\hat{H}_{\mathrm{e}} = -\frac{1}{2}\sum_i \nabla_i^2 - \sum_{i,N}\frac{Z_N}{\lvert\boldsymbol{r}_i - \boldsymbol{R}_N\rvert} + \sum_{i<j}\frac{1}{\lvert\boldsymbol{r}_i - \boldsymbol{r}_j\rvert} + \sum_{N<N'}\frac{Z_N Z_{N'}}{\lvert\boldsymbol{R}_N - \boldsymbol{R}_{N'}\rvert}.
\tag{7.1}
$$
The last term is just a constant in the BO approximation; it can be omitted while solving the electronic equation and added back after the electronic energy is obtained. All later chapters discuss only the electronic equation, abbreviating $\hat{H}_{\mathrm{e}}$ and $E_k$ to $\hat{H}$ and $E$, and often writing $r_{iN} = \lvert\boldsymbol{r}_i - \boldsymbol{R}_N\rvert$, $r_{ij} = \lvert\boldsymbol{r}_i - \boldsymbol{r}_j\rvert$, $R_{NN'} = \lvert\boldsymbol{R}_N - \boldsymbol{R}_{N'}\rvert$.

**Example 7.1.1** Write the electronic Hamiltonians of $\ce{H2+}$ and $\ce{H2}$ in the BO approximation and atomic units.

$\ce{H2+}$ has only one electron:

$$
\hat{H} = -\frac{1}{2}\nabla^2 - \frac{1}{r_{\mathrm{A}}} - \frac{1}{r_{\mathrm{B}}} + \frac{1}{R}.
$$

$\ce{H2}$ has two electrons, 1 and 2:

$$
\hat{H} = -\frac{1}{2}\nabla_1^2 - \frac{1}{2}\nabla_2^2 - \frac{1}{r_{\mathrm{A}1}} - \frac{1}{r_{\mathrm{B}1}} - \frac{1}{r_{\mathrm{A}2}} - \frac{1}{r_{\mathrm{B}2}} + \frac{1}{r_{12}} + \frac{1}{R}.
$$

:::

### 7.1.4. Potential Energy Curves and Surfaces

Solving the electronic equation for each nuclear configuration gives the electronic energy as a function of the nuclear coordinates.

**Definition 7.1.2 (Potential Energy Surface)** In the BO approximation, the surface (a hypersurface for polyatomic molecules) formed in nuclear coordinate space by the energy $E_k(\boldsymbol{R})$ of electronic state $k$ (including internuclear repulsion) as a function of the nuclear coordinates is called the **potential energy surface** (PES) of that electronic state. A diatomic molecule has only one nuclear coordinate $R$, and the potential energy surface reduces to a **potential energy curve** $E_k(R)$.

A molecule of $N$ atoms has $3N$ nuclear coordinates; after removing overall translation and rotation, the potential energy surface is a function of $3N - 6$ internal coordinates ($3N - 5$ for linear molecules). Minima on the surface are stable equilibrium structures, and the lowest point of a diatomic potential energy curve corresponds to the equilibrium bond length $R_{\mathrm{e}}$. The lowest-energy path connecting two minima passes through a saddle point, the transition state of the reaction ([6.3.16](/6.3.16)). The concept of the potential energy surface rests entirely on the BO approximation: without separating nuclear and electronic motion there is no "potential energy on which the nuclei move".

## 7.2. Molecular Orbitals of the Hydrogen Molecular Ion

### 7.2.1. The Exact Solution

In the BO approximation, $\ce{H2+}$ is the only molecule that can be solved exactly. In its electronic Hamiltonian (Example 7.1.1) the electron is attracted by two fixed point charges. In elliptic coordinates with the two nuclei as foci,

$$
\mu = \frac{r_{\mathrm{A}} + r_{\mathrm{B}}}{R}\ (1 \le \mu < \infty), \qquad
\nu = \frac{r_{\mathrm{A}} - r_{\mathrm{B}}}{R}\ (-1 \le \nu \le 1), \qquad \varphi,
$$
the Schrödinger equation can be reduced by **separation of variables** to three ordinary differential equations in $\mu$, $\nu$, and $\varphi$, whose solutions can be computed numerically to any accuracy. $\ce{H2+}$ has the same standing among molecules as the hydrogen-like atom among atoms ([6.2.4](/6.2.4)):

- each of its eigenfunctions is a one-electron wavefunction spread over the whole molecule, called a **molecular orbital**; the orbital picture of many-electron molecules is built on it ([6.2.8](/6.2.8));
- each of its eigenvalues is a function of $R$ and gives a potential energy curve.

Molecular orbitals are labeled by symmetry. The component $\lambda = 0, 1, 2, \dots$ of angular momentum about the bond axis is denoted σ, π, δ, …; when the two nuclei are identical, the wavefunction either is unchanged under inversion through the molecular center (g, from German *gerade*) or changes sign (u, *ungerade*); states of the same symmetry are numbered in order of increasing energy. The two lowest states are $1\sigma_{\mathrm{g}}$ and $1\sigma_{\mathrm{u}}$ (which evolve from the in-phase and out-of-phase combinations of the two H 1s orbitals and are also written $\sigma_{1\mathrm{s}}$ and $\sigma^*_{1\mathrm{s}}$). The strict meaning of these symmetry labels comes from group theory ([6.2.9](/6.2.9)–[6.2.11](/6.2.11)); for now we treat them as names.

### 7.2.2. Potential Energy Curves

![Exact BO potential energy curves of H₂⁺: the bonding 1σg state has a minimum at R = 2.00 a₀, while the antibonding 1σu state decreases monotonically with no minimum (energy zero at H(1s) + H⁺)](./plots/h2plus-exact-curves.py)

The two curves share some features: as $R \to 0$ the internuclear repulsion $1/R$ dominates and the energy rises; as $R \to \infty$ both curves merge into the dissociation products, a ground-state hydrogen atom and a proton, usually taken as the zero of energy. They differ as follows:

- the $1\sigma_{\mathrm{g}}$ curve has a minimum at $R_{\mathrm{e}} = 2.00\,a_0 = 106\,\mathrm{pm}$, with well depth $D_{\mathrm{e}} = 0.1026\,E_{\mathrm{h}} = 2.79\,\mathrm{eV}$. $\ce{H2+}$ is stable, and a single electron suffices to form a chemical bond. After subtracting the vibrational zero-point energy, the calculated dissociation energy $D_0 = 2.65\,\mathrm{eV}$ agrees completely with the experimental values of $106\,\mathrm{pm}$ for the bond length and $2.65\,\mathrm{eV}$ for the dissociation energy. $1\sigma_{\mathrm{g}}$ is therefore called a bonding state;
- the energy of the $1\sigma_{\mathrm{u}}$ curve rises monotonically as $R$ decreases, has no minimum, and cannot form a bond; it is called an antibonding state. $\ce{H2+}$ excited to $1\sigma_{\mathrm{u}}$ dissociates (photodissociation).

### 7.2.3. Shapes of the Molecular Orbitals

![Exact 1σg and 1σu orbitals of H₂⁺ (R = 2 a₀): left and middle, contours in the xz plane (blue positive, red negative; 1σu has a nodal plane on the perpendicular bisector of the two nuclei); right, the electron density along the bond axis, compared with the average of the densities of two hydrogen atoms](./plots/h2plus-orbitals.py)

In $1\sigma_{\mathrm{g}}$ the phases between the two nuclei are the same, and the wavefunction is "joined into one" in the bonding region; in $1\sigma_{\mathrm{u}}$ the phases are opposite, and the perpendicular bisector plane is a **nodal plane**. In the bonding region between the nuclei, therefore, the probability density of a $1\sigma_{\mathrm{g}}$ electron is larger than the average of the two atomic densities, and that of a $1\sigma_{\mathrm{u}}$ electron smaller. This leads to the traditional explanation of chemical bonding: electrons gathered in the bonding region are attracted by both nuclei at once, their potential energy is lowered, and so the energy is lower than that of the dissociated system. The next section shows that this explanation is too crude and in fact incorrect.

## 7.3. The Driving Force of Chemical Bonding

### 7.3.1. Problems with the Electrostatic Picture

The electron–nucleus attraction $V_{\mathrm{Ne}} = -\frac{1}{r_{\mathrm{A}}} - \frac{1}{r_{\mathrm{B}}}$ tends to $-\infty$ near the two nuclei and is comparatively high in the bonding region between them. For an electron, the most favorable place for potential energy is close to a nucleus, not the bonding region. $1\sigma_{\mathrm{g}}$ moves part of the electron density from near the nuclei into the bonding region, which by itself raises the potential energy; $1\sigma_{\mathrm{u}}$ pushes density from the bonding region back toward the nuclei, which lowers it. Calculating the potential energy expectation values of the two states as functions of $R$ confirms this: at large internuclear distances, when bonding is just beginning, the potential energy of $1\sigma_{\mathrm{g}}$ is higher than that of the dissociated system (the red line in the figure below). Thus "increased electron density in the bonding region lowers the potential energy" is not the reason for bonding.

### 7.3.2. Lowering of the Kinetic Energy

The kinetic energy expectation value $\langle\hat{T}\rangle = \frac{1}{2}\int\lvert\nabla\psi\rvert^2\,\mathrm{d}\tau$ is positively correlated with the gradient of the wavefunction: the flatter the wavefunction, the lower the kinetic energy. In the bonding region, after in-phase superposition of the two 1s orbitals, $1\sigma_{\mathrm{g}}$ is flatter than the 1s orbital of a single atom, whereas the out-of-phase superposition $1\sigma_{\mathrm{u}}$ changes sign sharply across the nodal plane and is steeper. Hence $1\sigma_{\mathrm{g}}$ lowers the kinetic energy and $1\sigma_{\mathrm{u}}$ raises it. According to this picture (Hellmann 1933, Ruedenberg 1962), the electron is delocalized between the two nuclei, and constructive interference of the wavefunction lowers the kinetic energy; this is the driving force of bonding, and it is a purely quantum-mechanical effect.

### 7.3.3. The Constraint of the Virial Theorem

This kinetic-energy picture meets a strong objection. For Coulomb systems the virial theorem ([6.2.4](/6.2.4)) gives $\langle\hat{V}\rangle = -2\langle\hat{T}\rangle$ for atoms, and for molecules in the BO approximation the exact electronic eigenstates satisfy (Slater 1933)

$$
2\langle\hat{T}\rangle + \langle\hat{V}\rangle = -R\,\frac{\mathrm{d}E}{\mathrm{d}R},
\tag{7.2}
$$
where $\hat{V}$ includes the internuclear repulsion. At the equilibrium bond length $\mathrm{d}E/\mathrm{d}R = 0$, so both the molecule and the separated atoms satisfy $E = -\langle\hat{T}\rangle = \langle\hat{V}\rangle/2$. Bonding lowers the energy by $\Delta E = -D_{\mathrm{e}} < 0$, so at $R_{\mathrm{e}}$

$$
\Delta\langle\hat{T}\rangle = -\Delta E = D_{\mathrm{e}} > 0, \qquad \Delta\langle\hat{V}\rangle = 2\Delta E = -2D_{\mathrm{e}} < 0 .
$$
Compared with the separated atoms, the molecule at equilibrium actually has a higher kinetic energy and a lower potential energy. For $\ce{H2+}$, the kinetic energy rises by $2.79\,\mathrm{eV}$ and the potential energy falls by $5.58\,\mathrm{eV}$.

From Eq. (7.2) and $E = \langle\hat{T}\rangle + \langle\hat{V}\rangle$, knowing only the exact potential energy curve $E(R)$, we can find the kinetic and potential energies at every $R$:

$$
\langle\hat{T}\rangle = -E - R\frac{\mathrm{d}E}{\mathrm{d}R}, \qquad \langle\hat{V}\rangle = 2E + R\frac{\mathrm{d}E}{\mathrm{d}R}.
$$

![Energy decomposition of H₂⁺ (1σg) computed from the exact potential energy curve and the virial theorem: relative to H(1s) + H⁺, at large internuclear distances the kinetic energy falls and the potential energy rises; at small distances the kinetic energy rises and the potential energy falls sharply](./plots/h2plus-virial.py)

The figure shows two stages of bonding: as the nuclei approach from afar ($R \gtrsim 3\,a_0$), the kinetic energy falls and the potential energy rises, so the lowering of the energy is driven by the kinetic energy; near the equilibrium bond length, the kinetic energy turns upward and the potential energy falls sharply. This fall in potential energy does not come from accumulation of electrons in the bonding region but from another effect: on bonding, the molecular orbital contracts around each nucleus relative to the 1s orbital of the isolated atom. The contraction brings the electron closer to the nuclei, lowering the potential energy considerably and raising the kinetic energy somewhat, and by the virial theorem the former outweighs the latter. This can be checked directly with an LCAO wavefunction: if the exponent $\zeta$ of the 1s orbital is treated as a variational parameter ($\chi \propto \mathrm{e}^{-\zeta r}$), the optimum value for $\ce{H2+}$ at the equilibrium bond length is $\zeta \approx 1.24 > 1$ ([6.2.8](/6.2.8)). In $1\sigma_{\mathrm{u}}$ the opposite happens: the wavefunction near the nuclei expands and the potential energy rises.

### 7.3.4. The Modern View of Energy Decomposition

We thus have two seemingly contradictory statements: "bonding comes from lowering of the kinetic energy" and "at equilibrium the kinetic energy rises and the potential energy falls". Ruedenberg and co-workers reconciled them by decomposing bond formation into two steps:

1. intra-atomic contraction: each atomic orbital first contracts, $\phi \to \phi'$. Taken alone, this step raises the energy (the 1s orbital of an isolated atom is already optimal), with the kinetic energy rising and the potential energy falling;
2. interatomic delocalization: the contracted atomic orbitals combine into a molecular orbital $\phi'_{\mathrm{A}} + \phi'_{\mathrm{B}}$, the electron delocalizes between the two nuclei, and constructive interference lowers the kinetic energy.

The lowering of kinetic energy in the second step is the only step that lowers the energy and is the driving force of bonding. Delocalization lowers the kinetic energy in the bonding region, offsetting the kinetic cost of contraction, so the orbitals can contract in exchange for a lower potential energy; the final energy partition satisfies the virial theorem. Quantitative quantum-chemical analysis (Bacskay, Nordholm, Ruedenberg, *J. Phys. Chem. A* 2018, 122, 7880) supports this conclusion for $\ce{H2+}$, $\ce{H2}$, and second-period diatomics: the driving force of covalent bonding is the lowering of kinetic energy caused by interatomic delocalization of electrons. This remains a debated question in the theory of the chemical bond, but it is certain that the classical electrostatic picture is insufficient to explain bonding, which is essentially a quantum-mechanical effect.

## 7.4. Valence Bond Theory: The Heitler–London Treatment of H₂

### 7.4.1. Basis Functions and the Secular Determinant

In 1916 Lewis proposed shared electron pairs and the octet rule in "The Atom and the Molecule", laying the foundation of the **Lewis structure** and classical valence theory ([6.1.3](/6.1.3)). In 1927 Heitler and London were the first to treat the $\ce{H2}$ molecule successfully by quantum mechanics, founding valence bond theory.

The electronic Hamiltonian of $\ce{H2}$ is given in Example 7.1.1. As $R \to \infty$ the system is two independent hydrogen atoms, each electron belonging to one proton, and there are two wavefunctions of equal energy ($\chi_{\mathrm{A}}$ and $\chi_{\mathrm{B}}$ are the 1s orbitals of the two atoms):

$$
\varphi_1 = \chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2), \qquad \varphi_2 = \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2).
$$
The two electrons are indistinguishable, and there is no reason to prefer either $\varphi_1$ or $\varphi_2$. For bonded $\ce{H2}$ we take a linear combination of them as the trial function (considering only the spatial part for now; spin is treated in 7.4.2):

$$
\psi(1, 2) = c_1\varphi_1 + c_2\varphi_2 .
$$
By the linear variation method ([6.2.3](/6.2.3)), the coefficients are determined by the secular equations, which have a nonzero solution only if the secular determinant vanishes:

$$
\begin{vmatrix} H_{11} - ES_{11} & H_{12} - ES_{12} \\ H_{21} - ES_{21} & H_{22} - ES_{22} \end{vmatrix} = 0,
\qquad H_{ij} = \int\varphi_i\hat{H}\varphi_j\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2, \quad S_{ij} = \int\varphi_i\varphi_j\,\mathrm{d}\tau_1\,\mathrm{d}\tau_2 .
$$
Here $H_{ij}$ are the matrix elements of the Hamiltonian in the basis $\{\varphi_1, \varphi_2\}$ and $S_{ij}$ the overlap matrix elements of the basis functions.

The two nuclei are identical, and relabeling the two electrons leaves $\hat{H}$ unchanged, so $H_{11} = H_{22}$; $\hat{H}$ is Hermitian and the functions are real, so $H_{12} = H_{21}$. Both are negative. Since $\chi_{\mathrm{A}}$ and $\chi_{\mathrm{B}}$ are normalized, $S_{11} = S_{22} = 1$, while

$$
S_{12} = \int\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(1)\,\mathrm{d}\tau_1\int\chi_{\mathrm{B}}(2)\chi_{\mathrm{A}}(2)\,\mathrm{d}\tau_2 = S^2, \qquad S = \int\chi_{\mathrm{A}}\chi_{\mathrm{B}}\,\mathrm{d}\tau,
$$
where $S$ is the overlap integral of the two atomic orbitals. The secular determinant reduces to $(H_{11} - E)^2 = (H_{12} - ES^2)^2$, that is, $H_{11} - E = \pm(H_{12} - ES^2)$, giving

$$
E_1 = \frac{H_{11} + H_{12}}{1 + S^2}, \qquad E_2 = \frac{H_{11} - H_{12}}{1 - S^2}, \qquad E_1 < E_2 .
$$
Substituting $E_1$ back into the secular equations gives $c_1 = c_2$, after which we normalize; likewise $E_2$ gives $c_1 = -c_2$:

$$
\psi_1 = \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}{\sqrt{2 + 2S^2}}, \qquad
\psi_2 = \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) - \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}{\sqrt{2 - 2S^2}} .
$$

### 7.4.2. Singlet and Triplet States

Electrons are **fermions**, and the total wavefunction (space × spin) must be antisymmetric under exchange of the two electrons (**Pauli exclusion principle**, [6.2.5](/6.2.5)). $\psi_1$ is symmetric under exchange and $\psi_2$ antisymmetric, so $\psi_1$ can only be multiplied by the antisymmetric singlet spin function, and $\psi_2$ only by the symmetric triplet spin functions (for the two-electron spin functions see [6.2.4](/6.2.4)):

$$
\begin{aligned}
\Psi_{\mathrm{HL}} &= \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}{\sqrt{2 + 2S^2}}\cdot\frac{\alpha(1)\beta(2) - \beta(1)\alpha(2)}{\sqrt{2}}, \\
\Psi_{\mathrm{T}} &= \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) - \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)}{\sqrt{2 - 2S^2}}\cdot
\begin{cases} \alpha(1)\alpha(2) \\ [\alpha(1)\beta(2) + \beta(1)\alpha(2)]/\sqrt{2} \\ \beta(1)\beta(2) \end{cases}
\end{aligned}
$$
$\Psi_{\mathrm{HL}}$ is the ground-state wavefunction found by Heitler and London: the two electrons have opposite spins (are paired), forming a **singlet state** with term symbol $^1\Sigma_{\mathrm{g}}^+$ ([6.2.8](/6.2.8)). The three $\Psi_{\mathrm{T}}$ have the same energy and form a degenerate **triplet state** $^3\Sigma_{\mathrm{u}}^+$.

**Definition 7.4.1 (Heitler–London Method)** The variational treatment of a molecule using as basis the atomic orbitals of its constituent atoms, with each pair of bonding electrons occupying orbitals of two atoms and spin-paired into a singlet, and with such electron-pair wavefunctions, is called the **Heitler–London method**. Its generalization to arbitrary molecules is the starting point of valence bond (VB) theory.

### 7.4.3. Valence Bond Determinants

The valence bond picture of "a covalent bond formed by pairing electrons of opposite spin" can have spin built in from the start. Using the Slater-determinant notation of [6.2.5](/6.2.5), with an overbar denoting β spin (no bar meaning α spin), define the VB determinant

$$
\lvert\chi_{\mathrm{A}}\bar\chi_{\mathrm{B}}\rvert = \frac{1}{\sqrt{2}}
\begin{vmatrix} \chi_{\mathrm{A}}(1)\alpha(1) & \chi_{\mathrm{A}}(2)\alpha(2) \\ \chi_{\mathrm{B}}(1)\beta(1) & \chi_{\mathrm{B}}(2)\beta(2) \end{vmatrix}
= \frac{\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)\alpha(1)\beta(2) - \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)\beta(1)\alpha(2)}{\sqrt{2}},
$$
abbreviated $\lvert \mathrm{A}\bar{\mathrm{B}}\rvert$. It represents an α electron in the orbital of atom A and a β electron in the orbital of atom B, that is, one definite "arrow diagram" $\mathrm{A}{\uparrow}\ \mathrm{B}{\downarrow}$; the determinant ensures exchange antisymmetry. But $\lvert \mathrm{A}\bar{\mathrm{B}}\rvert$ is not an eigenfunction of the total spin and does not equal $\Psi_{\mathrm{HL}}$. Combining it with the spin-swapped $\lvert \mathrm{B}\bar{\mathrm{A}}\rvert$ ($\mathrm{A}{\downarrow}\ \mathrm{B}{\uparrow}$), one can verify by expansion that

$$
\Psi_{\mathrm{HL}} \propto \lvert \mathrm{A}\bar{\mathrm{B}}\rvert + \lvert \mathrm{B}\bar{\mathrm{A}}\rvert, \qquad
\Psi_{\mathrm{T}}(M_S = 0) \propto \lvert \mathrm{A}\bar{\mathrm{B}}\rvert - \lvert \mathrm{B}\bar{\mathrm{A}}\rvert .
$$
In valence bond theory, then, the ground state of $\ce{H2}$ is a superposition of the two classical pictures $\mathrm{A}{\uparrow}\ \mathrm{B}{\downarrow}$ and $\mathrm{A}{\downarrow}\ \mathrm{B}{\uparrow}$, which leads to the concept of resonance.

## 7.5. Resonance

### 7.5.1. Quasi-Classical State and Exchange Term

Leaving out the internuclear repulsion for the moment, write the electronic Hamiltonian of $\ce{H2}$ as

$$
\hat{H} = \hat{h}(1) + \hat{h}(2) + \frac{1}{r_{12}}, \qquad \hat{h}(i) = -\frac{1}{2}\nabla_i^2 - \frac{1}{r_{\mathrm{A}i}} - \frac{1}{r_{\mathrm{B}i}} .
$$
Let $h_{\mathrm{AA}} = \langle\chi_{\mathrm{A}}|\hat{h}|\chi_{\mathrm{A}}\rangle$ and $h_{\mathrm{AB}} = \langle\chi_{\mathrm{A}}|\hat{h}|\chi_{\mathrm{B}}\rangle$ (one-electron integrals), and define two two-electron integrals

$$
J_{\mathrm{AB}} = \left\langle\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)\right|\frac{1}{r_{12}}\left|\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)\right\rangle, \qquad
K_{\mathrm{AB}} = \left\langle\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2)\right|\frac{1}{r_{12}}\left|\chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)\right\rangle,
$$
which are of the same kind as the Coulomb and exchange integrals of the helium excited states in [6.2.5](/6.2.5), except that the two orbitals belong to two different atoms. With the two VB determinants as basis, the matrix elements are

$$
\begin{aligned}
Q &= \langle\mathrm{A}\bar{\mathrm{B}}|\hat{H}|\mathrm{A}\bar{\mathrm{B}}\rangle = 2h_{\mathrm{AA}} + J_{\mathrm{AB}} < 0, \\
K &= \langle\mathrm{A}\bar{\mathrm{B}}|\hat{H}|\mathrm{B}\bar{\mathrm{A}}\rangle = K_{\mathrm{AB}} + 2S h_{\mathrm{AB}} < 0, \\
&\phantom{=}\ \langle\mathrm{A}\bar{\mathrm{B}}|\mathrm{B}\bar{\mathrm{A}}\rangle = S^2 .
\end{aligned}
$$
In $K$, $K_{\mathrm{AB}} > 0$ is small and $2Sh_{\mathrm{AB}}$ is a larger negative number, so $K < 0$. This gives the total energies of three electronic states (with the internuclear repulsion $1/R$ added back):

1. the quasi-classical state $\Psi_{\mathrm{QC}} = \lvert \mathrm{A}\bar{\mathrm{B}}\rvert$ (each electron belongs to one atom, with definite spin):

   $$
   E_{\mathrm{QC}} = Q + \frac{1}{R}.
   $$
2. the VB ground state $\Psi_{\mathrm{HL}} \propto \lvert \mathrm{A}\bar{\mathrm{B}}\rvert + \lvert \mathrm{B}\bar{\mathrm{A}}\rvert$:

   $$
   E_{\mathrm{HL}} = \frac{Q + K}{1 + S^2} + \frac{1}{R}.
   $$
3. the VB triplet state $\Psi_{\mathrm{T}} \propto \lvert \mathrm{A}\bar{\mathrm{B}}\rvert - \lvert \mathrm{B}\bar{\mathrm{A}}\rvert$:

   $$
   E_{\mathrm{T}} = \frac{Q - K}{1 - S^2} + \frac{1}{R}.
   $$

![Potential energy curves of H₂ from the Heitler–London treatment (H 1s basis): the singlet Ψ_HL has a pronounced minimum, the triplet Ψ_T is repulsive, and the quasi-classical state Ψ_QC is only very weakly bound; the black dot marks the exact minimum](./plots/h2-heitler-london.py)

All the integrals over 1s orbitals have analytic expressions, from which the curves in the figure were computed. Several conclusions follow:

- the potential energy curve of $\Psi_{\mathrm{HL}}$ is qualitatively correct: $R_{\mathrm{e}} = 1.64\,a_0 = 87\,\mathrm{pm}$ and $D_{\mathrm{e}} = 3.16\,\mathrm{eV}$ ($304\,\mathrm{kJ\,mol^{-1}}$), whereas the exact values are $74.1\,\mathrm{pm}$ and $4.75\,\mathrm{eV}$ ($458\,\mathrm{kJ\,mol^{-1}}$). The valence bond formed by electron pairing is the main contribution to the bond in $\ce{H2}$;
- every term in the energy $Q$ of $\Psi_{\mathrm{QC}}$ has a classical counterpart: the kinetic energy of the electrons and the electrostatic interactions between the particles. From infinity to the equilibrium position it binds by only about $0.5\,\mathrm{eV}$. Relative to it, the great majority of the bond energy of $\Psi_{\mathrm{HL}}$ comes from the exchange term $K = \langle\mathrm{A}\bar{\mathrm{B}}|\hat{H}|\mathrm{B}\bar{\mathrm{A}}\rangle$, that is, the coupling between the two electronic configurations $\mathrm{A}{\uparrow}\,\mathrm{B}{\downarrow}$ and $\mathrm{A}{\downarrow}\,\mathrm{B}{\uparrow}$. Such coupling between different electronic configurations is called resonance, and it is the key to chemical bonding;
- in the triplet the two electrons have parallel spins, and $K < 0$ raises the energy, making the state repulsive at all internuclear distances.

### 7.5.2. Ionic Structures and Resonance Hybrids

In 1931–1934, in his series of papers "The Nature of the Chemical Bond", Pauling connected the quantum-mechanical picture of Heitler and London with Lewis's covalent bond and proposed that a molecule can resonate among several valence bond structures: if several reasonable valence bond structures can be written for a molecule, the true ground state is their superposition, with an energy lower than that of any one of them, the lowering being called the resonance energy. This is the quantum-mechanical basis of **resonance theory** in organic chemistry ([6.5.1](/6.5.1)): each valence bond structure corresponds to a **resonance structure**, and the true electronic state is a **resonance hybrid**. Note that the superposition is a definite stationary state; the molecule does not switch back and forth between the structures.

The idea of resonance can improve $\Psi_{\mathrm{HL}}$. $\Psi_{\mathrm{HL}}$ contains only the two covalent structures and ignores the ionic structures $\ce{H^-H+}$ and $\ce{H+H^-}$, in which both electrons are on the same atom:

$$
\Psi_{\mathrm{ionic}} = \lvert \mathrm{A}\bar{\mathrm{A}}\rvert + \lvert \mathrm{B}\bar{\mathrm{B}}\rvert \propto [\chi_{\mathrm{A}}(1)\chi_{\mathrm{A}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{B}}(2)]\,[\alpha(1)\beta(2) - \beta(1)\alpha(2)] .
$$
Taking

$$
\Psi = \Psi_{\mathrm{HL}} + \kappa\,\Psi_{\mathrm{ionic}},
\tag{7.3}
$$
with $\kappa$ as a new variational parameter amounts to resonance among the four electronic structures $\mathrm{A}{\uparrow}\,\mathrm{B}{\downarrow}$, $\mathrm{A}{\downarrow}\,\mathrm{B}{\uparrow}$, $\mathrm{A}{\uparrow\downarrow}\,\mathrm{B}$, and $\mathrm{A}\,\mathrm{B}{\uparrow\downarrow}$. By the variational principle the energy can only be lowered, closer to the true ground state. With H 1s orbitals, the optimum is $\kappa \approx 0.16$ and $D_{\mathrm{e}}$ rises from $3.16\,\mathrm{eV}$ to $3.23\,\mathrm{eV}$; if the orbital exponent is optimized as well (Weinbaum 1933), $\kappa \approx 0.26$ and $D_{\mathrm{e}} \approx 4.0\,\mathrm{eV}$. The weight of the ionic structures is small but cannot be neglected.

## 7.6. Developments of Valence Bond Theory

In 1949 Coulson and Fischer proposed another form that keeps the simplicity of $\Psi_{\mathrm{HL}}$ while including the contribution of the ionic structures:

$$
\Psi_{\mathrm{CF}} = \lvert\varphi_{\mathrm{A}}\bar\varphi_{\mathrm{B}}\rvert + \lvert\varphi_{\mathrm{B}}\bar\varphi_{\mathrm{A}}\rvert, \qquad
\varphi_{\mathrm{A}} = \chi_{\mathrm{A}} + \varepsilon\chi_{\mathrm{B}}, \quad \varphi_{\mathrm{B}} = \chi_{\mathrm{B}} + \varepsilon\chi_{\mathrm{A}} .
$$
Formally it is still "two electrons occupying two orbitals with paired spins", but the orbitals $\varphi_{\mathrm{A}}$ and $\varphi_{\mathrm{B}}$ are no longer pure atomic orbitals; each is partly delocalized onto the other atom, and the variational parameter $\varepsilon$ measures the extent of delocalization. Expanding the spatial part,

$$
\varphi_{\mathrm{A}}(1)\varphi_{\mathrm{B}}(2) + \varphi_{\mathrm{B}}(1)\varphi_{\mathrm{A}}(2) = (1 + \varepsilon^2)[\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)] + 2\varepsilon[\chi_{\mathrm{A}}(1)\chi_{\mathrm{A}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{B}}(2)],
$$
we see that $\Psi_{\mathrm{CF}}$ is exactly the resonance hybrid of Eq. (7.3) with $\kappa = 2\varepsilon/(1 + \varepsilon^2)$. The contribution of the ionic structures has been absorbed into slightly delocalized orbitals. As the internuclear distance increases, the optimal $\varepsilon \to 0$ and $\Psi_{\mathrm{CF}}$ automatically reverts to $\Psi_{\mathrm{HL}}$, dissociating correctly into two hydrogen atoms; we shall see in [6.2.8](/6.2.8) that the simplest molecular orbital wavefunction fails precisely at this.

The Coulson–Fischer wavefunction laid the foundation of modern valence bond theory. For many-electron molecules, the *generalized valence bond* (GVB) method developed by Goddard and others lets each pair of bonding electrons occupy a pair of nonorthogonal, fully variationally optimized orbitals coupled into a singlet; the spin-coupled valence bond method further allows every way of coupling the spins of all the electrons to take part in the variation. The orbitals of these methods retain the intuitive picture of "atomic orbitals slightly deformed toward the bonding partner" while approaching the accuracy of correlated calculations. Valence bond theory and molecular orbital theory, once configuration interaction is included, arrive at the same result by different routes ([6.2.8](/6.2.8)).

## Summary

| Topic | Key points |
|---|---|
| BO approximation (Definition 7.1.1) | $M_N \gg m_{\mathrm{e}}$; with nuclei fixed, solve the electronic equation for $E_k(\boldsymbol{R})$, then the nuclear equation; the neglected nonadiabatic coupling matters when electronic states are nearly degenerate |
| Electronic Hamiltonian | Eq. (7.1), atomic units; internuclear repulsion is a constant |
| Potential energy surface (Definition 7.1.2) | $E_k(\boldsymbol{R})$; minima = equilibrium structures, saddle points = transition states; a potential energy curve for diatomics |
| $\ce{H2+}$ | the only exactly solvable molecule; $1\sigma_{\mathrm{g}}$ bonding ($R_{\mathrm{e}} = 106\,\mathrm{pm}$, $D_{\mathrm{e}} = 2.79\,\mathrm{eV}$), $1\sigma_{\mathrm{u}}$ antibonding (nodal plane bisecting the bond) |
| Driving force of bonding | the electrostatic picture fails; the virial theorem Eq. (7.2) requires $\Delta\langle\hat{T}\rangle = D_{\mathrm{e}}$, $\Delta\langle\hat{V}\rangle = -2D_{\mathrm{e}}$ at equilibrium; delocalization lowering the kinetic energy is the driving force, and orbital contraction lowers the potential energy |
| Heitler–London (Definition 7.4.1) | $\Psi_{\mathrm{HL}} \propto [\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)]\,[\alpha\beta - \beta\alpha] \propto \lvert\mathrm{A}\bar{\mathrm{B}}\rvert + \lvert\mathrm{B}\bar{\mathrm{A}}\rvert$; $E_{\mathrm{HL}} = \frac{Q + K}{1 + S^2} + \frac{1}{R}$; the triplet is repulsive |
| Resonance | the bond energy comes mainly from the exchange term $K$; adding ionic structures, $\Psi = \Psi_{\mathrm{HL}} + \kappa\Psi_{\mathrm{ionic}}$, lowers the energy further |
| Modern VB theory | Coulson–Fischer: $\varphi_{\mathrm{A}} = \chi_{\mathrm{A}} + \varepsilon\chi_{\mathrm{B}}$, equivalent to covalent + ionic resonance; GVB |

## Questions

1. Write the electronic Hamiltonian of $\ce{LiH}$ in the BO approximation and atomic units.

   **Answer** $\ce{LiH}$ has 4 electrons $i = 1, \dots, 4$, nuclei Li ($Z = 3$) and H ($Z = 1$), and internuclear distance $R$:

   $$
   \hat{H} = -\frac{1}{2}\sum_{i=1}^{4}\nabla_i^2 - \sum_{i=1}^{4}\left(\frac{3}{r_{\mathrm{Li}\,i}} + \frac{1}{r_{\mathrm{H}\,i}}\right) + \sum_{i<j}\frac{1}{r_{ij}} + \frac{3}{R}.
   $$
   The last term is a constant in the BO approximation.
2. For $\ce{H2+}$, $D_{\mathrm{e}} = 2.79\,\mathrm{eV}$ and the vibrational wavenumber is about $2320\,\mathrm{cm^{-1}}$. Estimate $D_0$.

   **Answer** The vibrational zero-point energy is $\frac{1}{2}hc\tilde\nu \approx \frac{1}{2}\times 2320\,\mathrm{cm^{-1}} \times 1.24\times 10^{-4}\,\mathrm{eV\,cm} \approx 0.14\,\mathrm{eV}$, so $D_0 = D_{\mathrm{e}} - 0.14\,\mathrm{eV} \approx 2.65\,\mathrm{eV}$, in agreement with experiment. $D_0$, the dissociation energy measured from the vibrational ground state, is always smaller than $D_{\mathrm{e}}$, measured from the minimum of the potential energy curve.
3. For $\ce{H2}$, $D_{\mathrm{e}} = 4.75\,\mathrm{eV}$. At the equilibrium bond length, by how much do the electronic kinetic energy and the potential energy (including internuclear repulsion) change compared with two isolated hydrogen atoms? Does this show that "bonding is driven by lowering of the potential energy"?

   **Answer** By the virial theorem, $\Delta\langle\hat{T}\rangle = D_{\mathrm{e}} = +4.75\,\mathrm{eV}$ and $\Delta\langle\hat{V}\rangle = -2D_{\mathrm{e}} = -9.49\,\mathrm{eV}$. This describes only the energy partition at equilibrium, not the cause of bonding: the virial theorem holds for the equilibrium state of any Coulomb system, whatever the bonding mechanism. According to the analysis of 7.3.4, the lowering of the energy comes from the lowering of kinetic energy due to electron delocalization, and the rise in kinetic energy and fall in potential energy at equilibrium come from the orbital contraction that accompanies it.
4. Show that the Heitler–London triplet $\Psi_{\mathrm{T}}$ lies above $\Psi_{\mathrm{HL}}$ at all internuclear distances, and explain the role of the sign $K < 0$.

   **Answer** $E_{\mathrm{T}} - E_{\mathrm{HL}} = \frac{Q - K}{1 - S^2} - \frac{Q + K}{1 + S^2} = \frac{2(QS^2 - K)}{1 - S^4}$. Substituting $Q$ and $K$,

   $$
   QS^2 - K = 2S\left(Sh_{\mathrm{AA}} - h_{\mathrm{AB}}\right) + \left(S^2J_{\mathrm{AB}} - K_{\mathrm{AB}}\right).
   $$
   In the first term $Sh_{\mathrm{AA}} - h_{\mathrm{AB}} > 0$: it is precisely the quantity $k' - j'S$ that binds $\ce{H2+}$ in [6.2.8](/6.2.8). The second term is the difference of two similar two-electron integrals and is small. Evaluating with the analytic integrals over 1s orbitals, $QS^2 - K$ is positive at all internuclear distances (about $0.16\,E_{\mathrm{h}}$ at $R = 1.4\,a_0$, for example), so $E_{\mathrm{T}} > E_{\mathrm{HL}}$. Physically, $K < 0$ lowers the energy of the spatially symmetric combination (the singlet) and raises that of the spatially antisymmetric one (the triplet), with the quasi-classical state in between.
5. Rewrite $\Psi_{\mathrm{HL}}$ and $\Psi_{\mathrm{ionic}}$ in terms of spatial functions and explain why $\Psi = \Psi_{\mathrm{HL}} + \kappa\Psi_{\mathrm{ionic}}$ should have $\kappa \to 0$ as $R \to \infty$.

   **Answer** The spatial parts are $\chi_{\mathrm{A}}(1)\chi_{\mathrm{B}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{A}}(2)$ and $\chi_{\mathrm{A}}(1)\chi_{\mathrm{A}}(2) + \chi_{\mathrm{B}}(1)\chi_{\mathrm{B}}(2)$. As $R \to \infty$, the energy of the covalent structure tends to that of two hydrogen atoms, $-1\,E_{\mathrm{h}}$, and that of the ionic structure to the energy of $\ce{H+}$ and $\ce{H-}$, higher by $I - A_{\mathrm{e}} \approx 13.6 - 0.75 = 12.85\,\mathrm{eV}$ ($I$ is the ionization energy and $A_{\mathrm{e}}$ the electron affinity), while the coupling between the two decays exponentially to zero with the orbital overlap. The variation drives the weight of the high-energy ionic structure to zero, so $\kappa \to 0$, and the wavefunction dissociates correctly into two neutral hydrogen atoms.
