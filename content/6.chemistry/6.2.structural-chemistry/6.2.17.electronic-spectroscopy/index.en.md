---
title: Electronic Spectroscopy
description: Term symbols of electronic levels and group theoretical selection rules for electronic transitions (H₂, the π*←n transition of formaldehyde); the semiclassical and quantum formulations of the Franck–Condon principle, Franck–Condon factors, displaced harmonic oscillators and three band shapes, dissociation energies from band convergence; vibronic coupling and vibronically allowed transitions (formaldehyde, benzene); spin–orbit coupling and singlet–triplet transitions; chromophores; thermal decay, fluorescence, phosphorescence, and thermally activated delayed fluorescence of excited states.
source_hash: 354cf83c19c7
---

Electronic spectra arise from transitions of the electrons of a molecule between different electronic states and lie in the visible and ultraviolet regions. They are the most complex of the three kinds of molecular spectra: every electronic transition is accompanied by vibrational and rotational transitions, so that a spectrum consists of band systems made up of many vibrational bands, and symmetry-forbidden transitions can "borrow" intensity through vibration or spin–orbit coupling. This chapter first uses the group theoretical methods of [6.2.11](/6.2.11#sec-11.4.5) to find the selection rules for electronic transitions, then explains the vibrational structure accompanying them with the **Franck–Condon principle**, discusses vibronically allowed and spin–orbit allowed transitions, and finally introduces chromophores and the decay pathways of excited states. For term symbols of electronic states see [6.2.8 Section 8.8](/6.2.8#sec-8.8) (diatomic molecules) and [6.2.11 Section 11.4.3](/6.2.11#sec-11.4.3) (derivation from direct products), for the general laws of absorption see [6.2.15](/6.2.15), and for vibrational normal modes see [6.2.16](/6.2.16). The instrumentation and applications of ultraviolet–visible spectroscopy are treated in [6.4.9](/6.4.9), and the photochemistry of excited states in [6.3.17 Section 17.2](/6.3.17#sec-17.2) and [6.5.31](/6.5.31).

## 17.1. Electronic Energy Levels and Selection Rules

### 17.1.1. Labeling Electronic Levels

An electronic transition always changes the charge distribution, and the transition dipole moment generally does not vanish identically because of some property of the molecule itself, so all molecules have electronic spectra and no gross selection rule needs to be considered. What determines an electronic spectrum is the electronic energy levels and the specific selection rules. The electronic levels of a molecule are determined first by the **electron configuration**; electron–electron interaction splits a configuration into **term symbols** of different energy; and when **spin–orbit coupling** is included, the terms split further into levels. Electronic levels are therefore labeled by term symbols, and selection rules are expressed in terms of them. To distinguish the levels, a letter is often placed before the term symbol: X denotes the ground state; A, B, C, … denote, in order of increasing energy, excited states with the same **spin multiplicity** as the ground state, and a, b, c, … excited states with a different spin multiplicity (this nomenclature is largely historical and does not always follow energy order strictly).

The selection rules for diatomic molecules were given in [6.2.8 Section 8.9](/6.2.8#sec-8.9):

- $\Delta S = 0$, $\Delta\Lambda = 0, \pm1$;
- $\Sigma^+ \leftrightarrow \Sigma^+$ and $\Sigma^- \leftrightarrow \Sigma^-$ are allowed, $\Sigma^+ \leftrightarrow \Sigma^-$ is forbidden;
- for homonuclear diatomics, $\mathrm{u} \leftrightarrow \mathrm{g}$ is allowed, while $\mathrm{g} \leftrightarrow \mathrm{g}$ and $\mathrm{u} \leftrightarrow \mathrm{u}$ are forbidden (the **Laporte rule**).

$\Delta S = 0$ follows from the fact that the electric dipole operator does not act on spin; when spin–orbit coupling is neglected, it holds for all molecules. The other rules are consequences of spatial symmetry and can all be derived uniformly by group theory.

### 17.1.2. The General Group Theoretical Procedure

A transition $\mathrm{f} \leftarrow \mathrm{i}$ is allowed if the **transition dipole moment** $\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ is nonzero. By [Theorem 11.4.4](/6.2.11#thm-11.4.4), the representation of the integrand $\Psi_{\mathrm{f}}^*\boldsymbol{p}\Psi_{\mathrm{i}}$ must contain the **totally symmetric representation**, that is, $\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ must contain the irreducible representation of some component of the dipole moment (the same as that of $x$, $y$, or $z$). The steps are:

1. From the electron configurations, write down the term symbols of the two electronic states (that is, their irreducible representations): a closed shell belongs to the totally symmetric representation; for an open shell, form the **direct product representation** of the irreducible representations of the molecular orbitals occupied by the unpaired electrons and reduce it to a direct sum of irreducible representations. For a partly filled degenerate orbital (such as $\pi_{\mathrm{g}}^2$), distinguish the symmetric and antisymmetric direct products, which combine with antisymmetric (singlet) and symmetric (triplet) spin functions respectively ([6.2.11 Section 11.4.2](/6.2.11#sec-11.4.2)).
2. Form $\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ and reduce it. If one of the two is totally symmetric, simply look at the other.
3. Consult the **character table**: if the direct sum from step 2 contains the irreducible representation of $x$, $y$, or $z$, the transition is allowed, polarized along that component; otherwise it is forbidden.

**Example 17.1.1** $\ce{H2}$ ($D_{\infty\mathrm{h}}$). The ground configuration $\sigma_{\mathrm{g}}^2$ has the term $\mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$. Among the low excited configurations, $\sigma_{\mathrm{g}}^1\sigma_{\mathrm{u}}^1$ gives $\Sigma_{\mathrm{g}}^+ \otimes \Sigma_{\mathrm{u}}^+ = \Sigma_{\mathrm{u}}^+$, that is, $\mathrm{B}\,{}^1\Sigma_{\mathrm{u}}^+$ and $\mathrm{b}\,{}^3\Sigma_{\mathrm{u}}^+$; $\sigma_{\mathrm{g}}^1\pi_{\mathrm{u}}^1$ gives $\mathrm{C}\,{}^1\Pi_{\mathrm{u}}$ (and the corresponding triplet); the doubly excited configuration $\sigma_{\mathrm{u}}^2$ is a closed shell and gives $^1\Sigma_{\mathrm{g}}^+$. $\Delta S = 0$ excludes $\mathrm{b}\,{}^3\Sigma_{\mathrm{u}}^+ \leftarrow \mathrm{X}$. For the other transitions we form the direct product with the totally symmetric ground state:

| Transition | $\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ | Conclusion |
|---|---|---|
| $\mathrm{B}\,{}^1\Sigma_{\mathrm{u}}^+ \leftarrow \mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$ | $\Sigma_{\mathrm{u}}^+ \ni z$ | allowed, polarized parallel to the bond axis |
| $\mathrm{C}\,{}^1\Pi_{\mathrm{u}} \leftarrow \mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$ | $\Pi_{\mathrm{u}} \ni (x, y)$ | allowed, polarized perpendicular to the bond axis |
| $^1\Sigma_{\mathrm{g}}^+(\sigma_{\mathrm{u}}^2) \leftarrow \mathrm{X}\,{}^1\Sigma_{\mathrm{g}}^+$ | $\Sigma_{\mathrm{g}}^+$ | forbidden |

The results agree with the diatomic selection rules of Section 17.1.1 ($\mathrm{B} \leftarrow \mathrm{X}$ and $\mathrm{C} \leftarrow \mathrm{X}$ are the Lyman and Werner bands in the far ultraviolet). The procedure, however, is not restricted to diatomic molecules and applies directly to any polyatomic molecule.

**Example 17.1.2** The $\pi^* \leftarrow \mathrm{n}$ transition of the carbonyl group in formaldehyde. $\ce{H2CO}$ belongs to $C_{2\mathrm{v}}$; take $z$ as the $C_2$ axis and let the molecule lie in the $xz$ plane (as for $\ce{H2O}$ in [Example 11.2.4](/6.2.11#ex-11.2.4)). The HOMO is $b_1$, essentially the $2\mathrm{p}_x$ orbital of the O atom in the molecular plane, which takes no part in bonding and is written n (a nonbonding orbital); the LUMO is $b_2$, essentially the antibonding $\pi$ orbital of the carbonyl group perpendicular to the molecular plane, written $\pi^*$. The one-electron HOMO → LUMO transition is therefore approximately a local $\pi^* \leftarrow \mathrm{n}$ transition of the carbonyl group. The ground state $\cdots b_1^2b_2^0$ is $^1A_1$; the excited configuration $\cdots b_1^1b_2^1$ has spatial symmetry $B_1 \otimes B_2 = A_2$ and gives $^1A_2$ and $^3A_2$. For the singlet, $A_2 \otimes A_1 = A_2$, while in $C_{2\mathrm{v}}$, $x$, $y$, and $z$ belong to $B_1$, $B_2$, and $A_1$, so $^1A_2 \leftarrow {}^1A_1$ is symmetry forbidden. Experimentally this absorption band is indeed very weak (aldehydes and ketones absorb near $280$–$300\,\mathrm{nm}$ with molar absorption coefficients of only $10$–$30\,\mathrm{L\,mol^{-1}\,cm^{-1}}$); its intensity comes from coupling with vibrations (Section 17.3).

:::

## 17.2. The Franck–Condon Principle

### 17.2.1. Vibrational Structure of Electronic Spectra

Electronic levels are spaced much more widely than vibrational levels, and vibrational transitions always accompany an electronic transition, so an electronic spectrum consists of a series of vibrational bands. Including both the electronic and the vibrational energy (in the Morse form, [6.2.16](/6.2.16#sec-16.1.2)), the wavenumber of a vibronic level is

$$
\frac{E(\varepsilon, v)}{hc} = T_{\mathrm{e}}(\varepsilon) + \Big(v + \frac12\Big)\tilde\nu_{\mathrm{e}} - \Big(v + \frac12\Big)^2\tilde\nu_{\mathrm{e}}x_{\mathrm{e}},
$$
where $T_{\mathrm{e}}$ is the energy (in wavenumbers) of the minimum of the potential energy curve of the electronic state, and $\tilde\nu_{\mathrm{e}}$ and $x_{\mathrm{e}}$ are its vibrational constants. The wavenumber of a line from the lower level $(\varepsilon'', v'')$ to the upper level $(\varepsilon', v')$ is

$$
\tilde\nu = \tilde\nu_{00} + a'v' - b'v'^2 - \big(a''v'' - b''v''^2\big),
\tag{17.1}
$$
where $a = \tilde\nu_{\mathrm{e}} - \tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$ and $b = \tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$, single primes referring to the upper level and double primes to the lower one (the two electronic states have different vibrational constants). Here $\tilde\nu_{00}$ is the $0$–$0$ transition between the vibrational ground states of the two electronic states,

$$
\tilde\nu_{00} = \tilde\nu_{\mathrm{elec}} + \Big(\frac12\tilde\nu_{\mathrm{e}}' - \frac14\tilde\nu_{\mathrm{e}}'x_{\mathrm{e}}'\Big) - \Big(\frac12\tilde\nu_{\mathrm{e}}'' - \frac14\tilde\nu_{\mathrm{e}}''x_{\mathrm{e}}''\Big),
$$
which contains the electronic energy difference $\tilde\nu_{\mathrm{elec}} = T_{\mathrm{e}}' - T_{\mathrm{e}}''$ and the difference of the two zero-point energies. The vibrational transitions accompanying an electronic transition are not restricted by $\Delta v = \pm1$ (that is a selection rule within one electronic state): $v'$ can take various values, and the intensities are determined by the Franck–Condon principle. The bands from a fixed $v''$ to a series of $v'$ form a progression; since molecules are usually in the vibrational ground state of the electronic ground state, the $v'' = 0$ progression is the strongest.

**Example 17.2.1** The absorption bands of the $\mathrm{A}\,{}^1\Pi \leftarrow \mathrm{X}\,{}^1\Sigma^+$ system of $\ce{CO}$ are fitted by

$$
\tilde\nu/\mathrm{cm^{-1}} = 64\,746.5 + 1498.36\,v' - 17.2505\,v'^2 - \big(2156.05\,v'' - 13.278\,v''^2\big) .
$$
Comparing with Eq. (17.1), $\tilde\nu_{\mathrm{e}}' = a' + b' = 1515.61\,\mathrm{cm^{-1}}$ and $\tilde\nu_{\mathrm{e}}'' = a'' + b'' = 2169.33\,\mathrm{cm^{-1}}$. From $k_{\mathrm{f}} = 4\pi^2c^2\tilde\nu_{\mathrm{e}}^2\mu$ ($\mu = 6.856\,\mathrm{u}$) the ground state has $k_{\mathrm{f}}'' = 1901\,\mathrm{N\,m^{-1}}$ and the excited state $k_{\mathrm{f}}' = 928\,\mathrm{N\,m^{-1}}$: the $5\sigma \to 2\pi^*$ excitation puts an electron into an antibonding orbital and lowers the force constant of the bond to less than half. The well depths of the two states can further be estimated from the Morse potential formula $\tilde D_{\mathrm{e}} = \tilde\nu_{\mathrm{e}}^2/4\tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$.

:::

### 17.2.2. The Semiclassical Formulation

**Definition 17.2.1 (Franck–Condon Principle)** Because nuclei are far more massive than electrons, an electronic transition is much faster than nuclear motion, so the positions and momenta of the nuclei have no time to change during it: on a potential energy diagram the transition is a vertical line (a **vertical transition**), and its intensity is determined by how similar the states of nuclear motion (the vibrational wavefunctions) are before and after the transition. This law is called the **Franck–Condon principle**.

Consider a diatomic molecule. The excited state usually has more antibonding character, so its potential energy curve is shifted to the right as a whole, with equilibrium internuclear distance $R_{\mathrm{e}}' > R_{\mathrm{e}}''$ and a different force constant. Classically, a molecule in the vibrational ground state of the electronic ground state has an internuclear distance of about $R_{\mathrm{e}}''$. The distance does not change during the electronic transition, so the transition ends where the vertical line meets the excited state potential energy curve. There the nuclear kinetic energy is zero, which corresponds to a turning point of some vibrational level of the excited state; after the transition the molecule vibrates in the excited state with this amplitude.

In quantum mechanical language, an unchanged state of nuclear motion means a nuclear wavefunction that changes as little as possible. The vibrational ground state wavefunction of the lower state is a Gaussian centered at $R_{\mathrm{e}}''$; in the excited state, the vibrational wavefunction overlapping it most is one with a large peak directly above $R_{\mathrm{e}}''$, and since vibrational wavefunctions have their maxima near the classical turning points, the quantum result agrees with the classical vertical transition.

![The Franck–Condon principle: the vibrational ground state wavefunction of the electronic ground state (blue) is concentrated near $R_{\mathrm{e}}''$; the excited state (red) has a larger equilibrium internuclear distance, and the vertical transition reaches the vibrational level whose turning point lies directly above $R_{\mathrm{e}}''$, where a peak of the excited state vibrational wavefunction overlaps most with the Gaussian of the ground state (wavefunctions from numerical solution of the Schrödinger equation)](./plots/franck-condon-principle.py)

### 17.2.3. The Quantum Formulation: Franck–Condon Factors

The dipole moment operator for an electronic–vibrational transition contains electronic and nuclear contributions:

$$
\boldsymbol{p} = -e\sum_i\boldsymbol{r}_i + e\sum_IZ_I\boldsymbol{R}_I = \boldsymbol{p}_{\mathrm{e}} + \boldsymbol{p}_{\mathrm{N}} .
$$
In the Born–Oppenheimer approximation, $\vert\varepsilon v\rangle = \psi_\varepsilon(\boldsymbol{r}; \boldsymbol{R})\,\chi_{\varepsilon v}(\boldsymbol{R})$, so that

$$
\begin{aligned}
\langle\varepsilon'v'\vert\boldsymbol{p}\vert\varepsilon''v''\rangle
&= \int\chi_{\varepsilon'v'}^*\Big[\int\psi_{\varepsilon'}^*\,\boldsymbol{p}_{\mathrm{e}}\,\psi_{\varepsilon''}\,\mathrm{d}\tau_{\mathrm{e}}\Big]\chi_{\varepsilon''v''}\,\mathrm{d}\tau_{\mathrm{N}}
+ \int\chi_{\varepsilon'v'}^*\,\boldsymbol{p}_{\mathrm{N}}\Big[\int\psi_{\varepsilon'}^*\psi_{\varepsilon''}\,\mathrm{d}\tau_{\mathrm{e}}\Big]\chi_{\varepsilon''v''}\,\mathrm{d}\tau_{\mathrm{N}} .
\end{aligned}
$$
For given nuclear coordinates, different electronic states are orthogonal, so the bracket in the second term vanishes. The bracket in the first term is the electronic transition dipole moment $\boldsymbol{p}_{\varepsilon'\varepsilon''}(\boldsymbol{R})$ at the nuclear coordinates $\boldsymbol{R}$. The vibrational wavefunctions are nonzero only near the equilibrium configuration, and over this range $\boldsymbol{p}_{\varepsilon'\varepsilon''}$ may be taken as approximately independent of the nuclear coordinates (the Condon approximation) and moved outside the integral:

$$
\langle\varepsilon'v'\vert\boldsymbol{p}\vert\varepsilon''v''\rangle \approx \boldsymbol{p}_{\varepsilon'\varepsilon''}\,S(v', v''),\qquad S(v', v'') = \int\chi_{\varepsilon'v'}^*(\boldsymbol{R})\,\chi_{\varepsilon''v''}(\boldsymbol{R})\,\mathrm{d}\tau_{\mathrm{N}},
\tag{17.2}
$$
where $S(v', v'')$ is the **overlap integral** of vibrational wavefunctions of the two electronic states. Note that $\chi_{\varepsilon'v'}$ and $\chi_{\varepsilon''v''}$ are eigenfunctions for two different potential energy curves and are not orthogonal to each other.

**Definition 17.2.2 (Franck–Condon Factor)** The squared modulus $\lvert S(v', v'')\rvert^2$ of the vibrational overlap integral is called the **Franck–Condon factor**. By Eq. (17.2), the relative intensities of the vibrational bands of an electronic transition are proportional to the Franck–Condon factors.

Equation (17.2) separates the intensity of an electronic transition into two parts: $\boldsymbol{p}_{\varepsilon'\varepsilon''}$ decides whether the electronic transition as a whole is allowed and how large its total intensity is, and the Franck–Condon factors decide how this intensity is distributed among the vibrational bands. For fixed $v''$, the excited state vibrational wavefunctions $\{\chi_{\varepsilon'v'}\}$ (continuum states included) form a complete set, and by the **completeness relation**

$$
\sum_{v'}\lvert S(v', v'')\rvert^2 = 1,
$$
so the Franck–Condon factors only redistribute intensity and do not change the total intensity of the whole electronic absorption band.

### 17.2.4. The Displaced Harmonic Oscillator Model

Let the two electronic states have the same force constant and equilibrium internuclear distances differing by $\Delta R$. Both vibrational ground states are normalized Gaussians ($\kappa = (\mu k_{\mathrm{f}}/\hbar^2)^{1/4}$):

$$
\chi_0'' = \frac{\kappa^{1/2}}{\pi^{1/4}}\mathrm{e}^{-\kappa^2x^2/2},\qquad \chi_0' = \frac{\kappa^{1/2}}{\pi^{1/4}}\mathrm{e}^{-\kappa^2(x - \Delta R)^2/2} .
$$
Completing the square and integrating,

$$
S(0', 0'') = \frac{\kappa}{\pi^{1/2}}\int_{-\infty}^{\infty}\mathrm{e}^{-\kappa^2x^2/2 - \kappa^2(x - \Delta R)^2/2}\,\mathrm{d}x = \mathrm{e}^{-\kappa^2\Delta R^2/4},\qquad \lvert S(0', 0'')\rvert^2 = \mathrm{e}^{-\kappa^2\Delta R^2/2} .
$$
For $\Delta R = 0$ the Franck–Condon factor of the $0$–$0$ band takes its maximum value 1 and all other bands vanish; as $\Delta R$ increases it falls off rapidly as a Gaussian, and intensity moves to bands with $v' > 0$. The general result can be obtained similarly (using the ladder operators of [6.2.2](/6.2.2#sec-2.4.2)):

$$
\lvert S(v', 0'')\rvert^2 = \mathrm{e}^{-s}\frac{s^{v'}}{v'!},\qquad s = \frac{\kappa^2\Delta R^2}{2},
$$
that is, $v'$ follows a **Poisson distribution** with parameter $s$. The quantity $s$ is called the Huang–Rhys factor; it equals the vibrational relaxation energy in the excited state after excitation, in units of the vibrational quantum $\hbar\omega$. The most intense band is at $v' \approx s$.

The Franck–Condon principle explains three typical intensity distributions of the $v'' = 0$ progression:

- (a) the $0$–$0$ band is the strongest, and the intensity falls rapidly with increasing $v'$: the equilibrium internuclear distances of the two states are similar ($s \ll 1$), as when an electron is excited from a nonbonding orbital and the bond length hardly changes;
- (b) the intensity first rises and then falls with $v'$, with a maximum at some $v'$: the equilibrium internuclear distance of the upper state is larger than that of the lower one ($s$ of the order of a few), as in the visible absorption band of $\ce{I2}$;
- (c) the $0$–$0$ band is extremely weak and the intensity increases steadily with $v'$ until the bands converge into a continuum: $\Delta R$ is larger still, and the vertical transition reaches directly above the dissociation limit of the excited state. The onset of the continuum corresponds to the dissociation limit of the excited state and can be used to determine dissociation energies (the Schumann–Runge bands of $\ce{O2}$ converge into a continuum below $175\,\mathrm{nm}$).

![Franck–Condon factors of the $v'' = 0$ progression (harmonic ground state and Morse-type excited state, calculated numerically): (a) almost equal equilibrium internuclear distances, the $0$–$0$ band is the strongest; (b) a larger equilibrium distance in the excited state, the intensity peaks at intermediate $v'$; (c) a still larger displacement, the intensity concentrates toward the dissociation limit and extends into the continuum above it (the shading shows intensity per unit energy)](./plots/franck-condon-progressions.py)

### 17.2.5. Dissociation Energies from Band Convergence

**Example 17.2.2** The $\mathrm{B} \leftarrow \mathrm{X}$ absorption system of $\ce{I2}$ converges into a continuum at $\tilde\nu_{\mathrm{D}} = 20\,043\,\mathrm{cm^{-1}}$. The B state dissociates into one ground state I atom ($^2\mathrm{P}_{3/2}$) and one excited I$^*$ atom ($^2\mathrm{P}_{1/2}$), which differ in energy by the spin–orbit splitting of the I atom, $\tilde E_{\mathrm{a}} = 7603\,\mathrm{cm^{-1}}$ ($90.95\,\mathrm{kJ\,mol^{-1}}$). Find the dissociation energy $D_0$ of ground state $\ce{I2}$.

The ground state dissociates as $\ce{I2 -> I + I}$ and the B state as $\ce{I2^* -> I + I^*}$, and the difference between the dissociation limits of the two potential energy curves is just $\tilde E_{\mathrm{a}}$. Starting from the vibrational ground state of the electronic ground state, the energy needed to reach the dissociation limit of the B state is $D_0 + E_{\mathrm{a}} = hc\tilde\nu_{\mathrm{D}}$, so

$$
D_0 = hc(\tilde\nu_{\mathrm{D}} - \tilde E_{\mathrm{a}}) = hc \times 12\,440\,\mathrm{cm^{-1}} = 1.542\,\mathrm{eV} = 148.8\,\mathrm{kJ\,mol^{-1}} .
$$
Note that the electronic states of the dissociation products must be known: assuming mistakenly that the B state dissociates into two ground state atoms would overestimate the dissociation energy by $91\,\mathrm{kJ\,mol^{-1}}$.

:::

## 17.3. Vibronically Allowed Transitions

### 17.3.1. Vibronic Coupling and Intensity Borrowing

Electronic transitions change the selection rules of vibrational transitions; conversely, coupling with vibrations can also change the selection rules of electronic transitions, giving intensity to symmetry-forbidden ones.

**Definition 17.3.1 (Vibronic Coupling)** The electronic Hamiltonian changes with nuclear displacements, which couples electronic motion with nuclear vibration and mixes electronic states through vibration; this is called **vibronic coupling** (Herzberg–Teller coupling). A transition in which the electronic and vibrational states change simultaneously is called a vibronic transition.

Expand the electronic Hamiltonian in the normal coordinates and keep the first-order terms:

$$
\hat H = \hat H^{(0)} + \sum_i\Big(\frac{\partial\hat H}{\partial Q_i}\Big)_0Q_i + \cdots,\qquad \hat H^{(0)}\psi_\varepsilon = E_\varepsilon\psi_\varepsilon,
$$
where $\hat H^{(0)}$ is the Hamiltonian at the equilibrium configuration and the first-order term $\hat H^{(1)} = \sum_i(\partial\hat H/\partial Q_i)_0Q_i$ is treated as a perturbation. Consider a symmetry-forbidden transition $\varepsilon' \leftarrow \varepsilon''$, with $\langle\varepsilon'\vert\boldsymbol{p}\vert\varepsilon''\rangle = \boldsymbol{0}$. Suppose only the upper level is perturbed. By first-order **perturbation theory** ([Theorem 3.1.2](/6.2.3#thm-3.1.2)),

$$
\psi = \psi_{\varepsilon'} + \sum_{\varepsilon \ne \varepsilon'}c_\varepsilon\psi_\varepsilon,\qquad c_\varepsilon = \frac{\langle\varepsilon\vert\hat H^{(1)}\vert\varepsilon'\rangle}{E_{\varepsilon'} - E_\varepsilon},
$$
so that other electronic states are mixed into the upper level. The transition dipole moment becomes

$$
\boldsymbol{p}_{\varepsilon'\varepsilon''} = \langle\varepsilon'\vert\boldsymbol{p}\vert\varepsilon''\rangle + \sum_{\varepsilon \ne \varepsilon'}c_\varepsilon^*\langle\varepsilon\vert\boldsymbol{p}\vert\varepsilon''\rangle = \sum_{\varepsilon \ne \varepsilon'}c_\varepsilon^*\langle\varepsilon\vert\boldsymbol{p}\vert\varepsilon''\rangle .
$$
As long as there is one electronic state $\varepsilon$ with both $c_\varepsilon \ne 0$ and $\langle\varepsilon\vert\boldsymbol{p}\vert\varepsilon''\rangle \ne \boldsymbol{0}$, the originally forbidden transition "borrows" intensity from the allowed $\varepsilon \leftarrow \varepsilon''$ transition. The mixing coefficient is inversely proportional to the energy difference, so the borrowed intensity comes mainly from strong absorption bands close in energy and is generally only $10^{-3}$–$10^{-1}$ of theirs.

The key is to decide whether the matrix element $\langle\varepsilon\vert(\partial\hat H/\partial Q_i)_0\vert\varepsilon'\rangle$ vanishes. $\hat H$ is totally symmetric, so $(\partial\hat H/\partial Q_i)_0Q_i$ is totally symmetric too, and $(\partial\hat H/\partial Q_i)_0$ must belong to the same irreducible representation $\Gamma_i$ as the normal coordinate $Q_i$. A necessary condition for a nonzero matrix element is therefore

$$
\Gamma_\varepsilon \otimes \Gamma_i \otimes \Gamma_{\varepsilon'} \ni \text{totally symmetric representation} .
$$

The perturbation contains $Q_i$, so while mixing electronic states it also changes the vibrational state: a more complete expression is

$$
\Psi = \Psi_{\varepsilon'v'} + \sum_{(\varepsilon, v) \ne (\varepsilon', v')}c_{\varepsilon v}\Psi_{\varepsilon v},\qquad c_{\varepsilon v} = \frac{\sum_i\langle\varepsilon\vert(\partial\hat H/\partial Q_i)_0\vert\varepsilon'\rangle\langle v\vert Q_i\vert v'\rangle}{E_{\varepsilon'v'} - E_{\varepsilon v}} .
$$
$\langle v\vert Q_i\vert v'\rangle$ is nonzero only for $v = v' \pm 1$: in a vibronically allowed transition, the electronic excitation is always accompanied by a change of 1 in the vibrational quantum number of the inducing mode $Q_i$. The most fundamental way to understand "intensity borrowing" is thus that symmetry selection rules should be applied to the vibronic state as a whole, not just to the electronic state. A practical criterion is: in a forbidden electronic transition $\Gamma_{\varepsilon'} \leftarrow \Gamma_{\varepsilon''}$, if the direct product of the vibronic symmetry $\Gamma_{\varepsilon'} \otimes \Gamma_i$ with $\Gamma_{\varepsilon''}$ contains the representation of $x$, $y$, or $z$, the transition can be induced by the mode $Q_i$ and is vibronically allowed. Both the upper and the lower electronic state can have other states mixed in, and both sides must be considered.

### 17.3.2. Examples

**Example 17.3.1** The $\pi^* \leftarrow \mathrm{n}$ transition of the carbonyl group (continuing Example 17.1.2). Regard the carbonyl group as locally $C_{2\mathrm{v}}$. From the $A_1$ ground state, the allowed final states are $B_1$ ($x$), $B_2$ ($y$), and $A_1$ ($z$), which do not include the $^1A_2$ excited state. If a $b_1$ vibration is excited along with the electron, the vibronic symmetry is $A_2 \otimes B_1 = B_2$ and the transition is allowed ($y$ polarized); if a $b_2$ vibration is excited, $A_2 \otimes B_2 = B_1$, which is also allowed ($x$ polarized). The $\pi^* \leftarrow \mathrm{n}$ transition can therefore occur through vibronic coupling, but only weakly. In formaldehyde the main inducing mode is the out-of-plane wagging vibration of $\ce{CH2}$ ($b_2$ in the coordinate orientation of this chapter).

**Example 17.3.2** The HOMO → LUMO transition of benzene ($D_{6\mathrm{h}}$). The $\pi$ molecular orbitals of benzene are, in order, $a_{2\mathrm{u}}$, $e_{1\mathrm{g}}$ (HOMO), $e_{2\mathrm{u}}$ (LUMO), and $b_{2\mathrm{g}}$ ([6.2.12](/6.2.12)). The ground state consists of closed shells only, with term $^1A_{1\mathrm{g}}$; the excited configuration $a_{2\mathrm{u}}^2e_{1\mathrm{g}}^3e_{2\mathrm{u}}^1$ has spatial symmetry

$$
E_{1\mathrm{g}} \otimes E_{2\mathrm{u}} = B_{1\mathrm{u}} + B_{2\mathrm{u}} + E_{1\mathrm{u}},
$$
giving $^1B_{1\mathrm{u}}$, $^1B_{2\mathrm{u}}$, $^1E_{1\mathrm{u}}$, and the three corresponding triplets. $\Delta S = 0$ excludes the triplets. In $D_{6\mathrm{h}}$, $z$ belongs to $A_{2\mathrm{u}}$ and $(x, y)$ to $E_{1\mathrm{u}}$. Forming the direct product with the totally symmetric ground state shows that $^1E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ is allowed ($x, y$ polarized), while $^1B_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ and $^1B_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ are forbidden.

The 30 normal modes of benzene are $2A_{1\mathrm{g}} + A_{2\mathrm{g}} + 2B_{2\mathrm{g}} + E_{1\mathrm{g}} + 4E_{2\mathrm{g}} + A_{2\mathrm{u}} + 2B_{1\mathrm{u}} + 2B_{2\mathrm{u}} + 3E_{1\mathrm{u}} + 2E_{2\mathrm{u}}$ (the dimensions add up to $2 + 1 + 2 + 2 + 8 + 1 + 2 + 2 + 6 + 4 = 30$). For the product of the forbidden $B_{1\mathrm{u}}$ or $B_{2\mathrm{u}}$ with some vibration to be $A_{2\mathrm{u}}$ or $E_{1\mathrm{u}}$:

$$
B_{1\mathrm{u}} \otimes B_{2\mathrm{g}} = A_{2\mathrm{u}},\qquad B_{1\mathrm{u}} \otimes E_{2\mathrm{g}} = E_{1\mathrm{u}},\qquad B_{2\mathrm{u}} \otimes E_{2\mathrm{g}} = E_{1\mathrm{u}} .
$$
Both forbidden transitions can therefore gain intensity through $e_{2\mathrm{g}}$ (or $b_{2\mathrm{g}}$) vibrations. The weak absorption band of benzene near $260\,\mathrm{nm}$ is $^1B_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$: the vibrational structure of the band shows that it is induced by an $e_{2\mathrm{g}}$ in-plane ring deformation vibration ($606\,\mathrm{cm^{-1}}$ in the ground state, about $520\,\mathrm{cm^{-1}}$ in the excited state). The $0$–$0$ band itself hardly appears, and the strongest band is at the $0$–$0$ position plus one quantum of the $e_{2\mathrm{g}}$ vibration, on which a progression of the totally symmetric ring breathing mode is superimposed.

**Example 17.3.3** d–d transitions of octahedral complexes. $O_{\mathrm{h}}$ complexes such as $\ce{[Cr(CN)6]^3-}$ have a center of inversion, the d orbitals are all g, and d–d transitions are $\mathrm{g} \leftrightarrow \mathrm{g}$, forbidden by the Laporte rule, since the dipole operator is u ($T_{1\mathrm{u}}$). Vibrations of u symmetry ($t_{1\mathrm{u}}$, $t_{2\mathrm{u}}$) instantaneously destroy the center of inversion and mix a little p character into the d orbitals; $\mathrm{p} \leftarrow \mathrm{d}$ transitions are allowed, so the d–d transitions borrow a weak intensity (molar absorption coefficients are usually only $1$–$100\,\mathrm{L\,mol^{-1}\,cm^{-1}}$, [6.2.13](/6.2.13)). Tetrahedral complexes have no center of inversion, d and p orbitals can mix directly, and their d–d absorption is much stronger.

:::

## 17.4. Singlet–Triplet Transitions

Vibronic coupling changes the selection rules arising from spatial symmetry; **spin–orbit coupling** can break the spin selection rule $\Delta S = 0$. In molecules with appreciable spin–orbit coupling (such as those containing heavy atoms), transitions between states of different spin multiplicity can be observed, called intercombination bands. As with vibrational coupling, we must examine how spin–orbit coupling, as a perturbation, mixes states of different spin multiplicity. Its Hamiltonian is

$$
\hat H_{\mathrm{so}} = \sum_i\xi_i\,\hat{\boldsymbol{l}}_i\cdot\hat{\boldsymbol{s}}_i,
$$
summed over all electrons. For a two-electron system it can be rewritten as

$$
\hat H_{\mathrm{so}} = \frac12(\xi_1\hat{\boldsymbol{l}}_1 + \xi_2\hat{\boldsymbol{l}}_2)\cdot(\hat{\boldsymbol{s}}_1 + \hat{\boldsymbol{s}}_2) + \frac12(\xi_1\hat{\boldsymbol{l}}_1 - \xi_2\hat{\boldsymbol{l}}_2)\cdot(\hat{\boldsymbol{s}}_1 - \hat{\boldsymbol{s}}_2) .
$$
In the first term, all components of the total spin $\hat{\boldsymbol{S}} = \hat{\boldsymbol{s}}_1 + \hat{\boldsymbol{s}}_2$ commute with $\hat S^2$, so it cannot mix states of different total spin. In the second term, $\hat{\boldsymbol{s}}_1 - \hat{\boldsymbol{s}}_2$ does not commute with $\hat S^2$ and can mix singlets with triplets. Take the $z$ component acting on the singlet $\vert 0, 0\rangle = \frac{1}{\sqrt2}(\alpha_1\beta_2 - \beta_1\alpha_2)$:

$$
(\hat s_{1z} - \hat s_{2z})\vert 0, 0\rangle = \frac{\hbar}{\sqrt2}(\alpha_1\beta_2 + \beta_1\alpha_2) = \hbar\vert 1, 0\rangle,
$$
so that $\langle 1, 0\vert\hat H_{\mathrm{so}}\vert 0, 0\rangle = \frac12\hbar(\xi_1\hat l_{1z} - \xi_2\hat l_{2z})$, still an operator acting on the spatial wavefunctions. Similar results for the $x$ and $y$ components, connecting $\vert 0, 0\rangle$ with $\vert 1, \pm1\rangle$, are obtained with the **Pauli matrices**. Whether a singlet and a triplet can be mixed therefore reduces to whether the matrix elements of the orbital angular momentum operators $\hat l_x, \hat l_y, \hat l_z$ between the two spatial wavefunctions vanish. The components of orbital angular momentum transform like the rotations $R_x$, $R_y$, $R_z$, so group theory can be used again:

$$
\Gamma_{\varepsilon} \otimes \Gamma(R_{x,y,z}) \otimes \Gamma_{\varepsilon'} \ni \text{totally symmetric representation} .
$$
$\xi$ increases rapidly with nuclear charge ($\propto Z^4$ in hydrogenlike atoms), so singlet–triplet transitions are much stronger in molecules containing heavy atoms (or in solvents containing heavy atoms, the external heavy atom effect).

**Example 17.4.1** The $^3B_2 \leftarrow {}^1A_1$ transition of a $C_{2\mathrm{v}}$ molecule. $\Delta S \ne 0$, so it is forbidden in the absence of spin–orbit coupling. In $C_{2\mathrm{v}}$, $R_x$, $R_y$, and $R_z$ belong to $B_2$, $B_1$, and $A_2$. Spin–orbit coupling mixes

- into the ground state $^1A_1$, triplet states of spatial symmetry $A_1 \otimes \{B_2, B_1, A_2\}$, that is, $^3B_2$, $^3B_1$, and $^3A_2$;
- into the excited state $^3B_2$, singlet states of spatial symmetry $B_2 \otimes \{B_2, B_1, A_2\}$, that is, $^1A_1$, $^1A_2$, and $^1B_1$.

Now ask whether these admixtures can make a spin-allowed transition with the other state ($\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}}$ containing $A_1$, $B_1$, or $B_2$): $^3B_2 \leftarrow {}^3A_2$ ($B_1$, $x$ polarized) and $^3B_2 \leftarrow {}^3B_2$ ($A_1$, $z$ polarized) are allowed, $^3B_2 \leftarrow {}^3B_1$ ($A_2$) is forbidden; $^1B_1 \leftarrow {}^1A_1$ ($x$) and $^1A_1 \leftarrow {}^1A_1$ ($z$) are allowed, $^1A_2 \leftarrow {}^1A_1$ is forbidden. So $^3B_2 \leftarrow {}^1A_1$ can borrow intensity through spin–orbit coupling, polarized along $x$ or $z$.

**Example 17.4.2** The $^3E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ transition of benzene (continuing Example 17.3.2). In $D_{6\mathrm{h}}$, $(R_x, R_y)$ belongs to $E_{1\mathrm{g}}$ and $R_z$ to $A_{2\mathrm{g}}$. The ground state $^1A_{1\mathrm{g}}$ can acquire $^3E_{1\mathrm{g}}$ and $^3A_{2\mathrm{g}}$ character. The singlets that can be mixed into the excited state $^3E_{1\mathrm{u}}$ are $E_{1\mathrm{u}} \otimes E_{1\mathrm{g}} = A_{1\mathrm{u}} + A_{2\mathrm{u}} + E_{2\mathrm{u}}$ and $E_{1\mathrm{u}} \otimes A_{2\mathrm{g}} = E_{1\mathrm{u}}$, that is, $^1A_{1\mathrm{u}}$, $^1A_{2\mathrm{u}}$, $^1E_{2\mathrm{u}}$, and $^1E_{1\mathrm{u}}$. The dipole moment belongs to $A_{2\mathrm{u}}$ ($z$) and $E_{1\mathrm{u}}$ ($x, y$). On the singlet side, $^1A_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ ($z$) and $^1E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ ($x, y$) are allowed. On the triplet side, $E_{1\mathrm{u}} \otimes E_{1\mathrm{g}}$ contains $A_{2\mathrm{u}}$ ($z$) and $E_{1\mathrm{u}} \otimes A_{2\mathrm{g}} = E_{1\mathrm{u}}$ ($x, y$), which are also allowed. So $^3E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ can occur through spin–orbit coupling. Benzene contains no heavy atoms, $\xi$ is small, and intercombination transitions of this kind are extremely weak.

:::

## 17.5. Chromophores

As with the characteristic bands of infrared spectroscopy, the electronic spectra of large molecules are usually analyzed in terms of their **chromophores**: the absorption is determined mainly by the electronic transition of some local group in the molecule, such as a carbonyl group, a $\ce{C=C}$ double bond, or an aromatic ring, the typical types being $\pi^* \leftarrow \mathrm{n}$ and $\pi^* \leftarrow \pi$ ([6.4.9 Section 9.2](/6.4.9#sec-9.2)).

- The $\pi^* \leftarrow \mathrm{n}$ transition of the carbonyl group (about $290\,\mathrm{nm}$) is a weak vibronically allowed absorption (Section 17.3). An electron moves from the n orbital of the O atom into the $\pi^*$ orbital shared by C and O, and the dipole moment of the excited state is smaller than that of the ground state. In polar or hydrogen-bonding solvents, the ground state molecule is stabilized by the oriented solvent molecules (and by **hydrogen bonds** to the n electrons). By the Franck–Condon principle, the solvent molecules have no time to reorient during the electronic transition and stabilize the excited state much less, so the transition energy increases and the absorption moves to higher frequency (a **hypsochromic shift**, or blue shift). This is often used to distinguish $\pi^* \leftarrow \mathrm{n}$ from $\pi^* \leftarrow \pi$ transitions (the latter generally show a **bathochromic shift**, or red shift, in polar solvents).
- The $\pi^* \leftarrow \pi$ transition of $\ce{C=C}$ is a strong, symmetry-allowed absorption, at about $165\,\mathrm{nm}$ in ethylene and shifted to $175$–$190\,\mathrm{nm}$ in alkyl-substituted alkenes. The transition moves a bonding electron to an antibonding orbital, reducing the $\pi$ bond order to zero, so that in the excited state $\pi^1\pi^{*1}$ the C–C bond no longer hinders twisting; to reduce the antibonding interaction, the two $\ce{CH2}$ planes of the excited state rotate until they are mutually perpendicular. This is the basis of the photochemical cis–trans isomerization of alkenes ([6.5.31 Section 31.3.1](/6.5.31#sec-31.3.1)).
- The benzene ring has three ultraviolet absorption bands, all from the HOMO → LUMO excitation of Example 17.3.2:

  | Position | Transition | Character | Molar absorption coefficient / $\mathrm{L\,mol^{-1}\,cm^{-1}}$ |
  |---|---|---|---|
  | $184\,\mathrm{nm}$ | $^1E_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ | symmetry allowed | about $6\times10^4$ |
  | $204\,\mathrm{nm}$ | $^1B_{1\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ | forbidden, vibronically allowed | about $8\times10^3$ |
  | $254\,\mathrm{nm}$ | $^1B_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$ | forbidden, vibronically allowed, with fine vibrational structure | about $200$ |

  The same configuration also gives triplets, but benzene contains no heavy atoms and the intercombination transitions are extremely weak. Substituents lower the symmetry of the molecule, increasing the intensity of the forbidden bands and shifting them to the red, which is one source of the effect of an **auxochrome**.

## 17.6. Decay of Excited States

After a molecule is excited to an electronically excited state, the excess energy can be dissipated by several pathways: nonradiative decay (thermal dissipation) and radiative decay (fluorescence and phosphorescence). These processes are summarized in the **Jablonski diagram** ([6.3.17 Section 17.2.4](/6.3.17#sec-17.2.4)).

### 17.6.1. Nonradiative Decay

The most common nonradiative decay is thermal decay: through a series of nonradiative transitions, the energy of the excited state turns into thermal motion of the surrounding molecules. Energy is transferred from the electronically excited molecule to neighboring solvent molecules, which undergo vibrational transitions, and the efficiency of the transfer depends on how well the energies match. Water has high vibrational wavenumbers ($1595$, $3657$, and $3756\,\mathrm{cm^{-1}}$), and its overtones and combinations can match electronic excitation energies fairly well, so excited states in water easily decay thermally and usually have short lifetimes. The highest vibrational wavenumber of selenium oxychloride ($\ce{SeOCl2}$) is only $995\,\mathrm{cm^{-1}}$; it is a poor acceptor of electronic excitation energy, and excited states in it live much longer. The solvent can therefore change excited state lifetimes markedly. Intramolecular **vibrational relaxation** and **internal conversion** between electronic states are also nonradiative processes.

### 17.6.2. Fluorescence

In radiative decay the energy is released as photons, by **fluorescence** or **phosphorescence**, both of which are spontaneous emission. The most obvious difference is that fluorescence disappears almost immediately when the exciting light is removed (its lifetime is generally of the order of $\mathrm{ns}$), whereas phosphorescence can persist much longer ($\mu\mathrm{s}$ to $\mathrm{s}$). This stems from their different mechanisms: fluorescence occurs between states of the same spin multiplicity, while the spin multiplicity changes in the course of phosphorescence.

The mechanism of fluorescence is:

1. $^1\mathrm{A} \leftarrow {}^1\mathrm{X}$ absorption, following the Franck–Condon principle, to a series of vibrationally excited states of $^1\mathrm{A}$;
2. collisions of the excited molecule with surrounding molecules relax it vibrationally to the vibrational ground state of $^1\mathrm{A}$; the electronic excitation energy itself does not match the vibrational energies of the solvent and is not easily released nonradiatively;
3. after staying long enough in the vibrational ground state of $^1\mathrm{A}$, the molecule spontaneously emits a photon and returns to the various vibrational levels of $^1\mathrm{X}$. This step also follows the Franck–Condon principle, so the fluorescence spectrum reflects the vibrational structure of the electronic ground state (the band spacings are ground state vibrational wavenumbers).

It follows that vibrational relaxation gives part of the excitation energy to the environment, so fluorescence has a longer wavelength than absorption (a shift to lower wavenumber, the **Stokes shift**); fluorescence emission almost always starts from the vibrational ground state of the lowest excited singlet state (**Kasha's rule**), independent of the excitation wavelength; fluorescence spectra provide information on the ground state potential energy curve; and the variation of fluorescence intensity with solvent can be used to study intermolecular energy transfer. If the potential energy curves of the two states have similar shapes, the absorption and fluorescence bands are roughly mirror images about the $0$–$0$ band.

### 17.6.3. Phosphorescence and Thermally Activated Delayed Fluorescence

The mechanism of phosphorescence is:

1. again, first $^1\mathrm{A} \leftarrow {}^1\mathrm{X}$ absorption;
2. during the vibrational relaxation of $^1\mathrm{A}$, if a triplet state $^3\mathrm{A}$ of similar energy lies nearby, spin–orbit coupling can drive **intersystem crossing** (ISC), a nonradiative transition that changes the spin multiplicity. When spin–orbit coupling is strong enough (for instance when the molecule contains heavy atoms), intersystem crossing can be very fast. It too follows the Franck–Condon principle and reaches vibrationally excited states of $^3\mathrm{A}$;
3. the molecule relaxes vibrationally on $^3\mathrm{A}$ to its vibrational ground state. It then has not enough energy to return to $^1\mathrm{A}$, and the transition back to $^1\mathrm{X}$ is spin forbidden. But the occurrence of intersystem crossing shows that spin–orbit coupling is sufficient to make $^3\mathrm{A} \to {}^1\mathrm{X}$ partly allowed (Section 17.4), and the system slowly emits photons: this is phosphorescence.

If the energy difference $\Delta E_{\mathrm{ST}}$ between $^3\mathrm{A}$ and $^1\mathrm{A}$ is small (comparable to $k_{\mathrm{B}}T$), molecules in $^3\mathrm{A}$ can absorb thermal energy, return to $^1\mathrm{A}$ by reverse intersystem crossing (RISC), and then fluoresce. Because they spend a long time in the triplet state along the way, this fluorescence is delayed relative to ordinary fluorescence and is called thermally activated delayed fluorescence (TADF). In **organic light-emitting diodes**, $75\%$ of the excitons produced by electrical excitation are triplets; TADF materials convert them into singlets that then emit, approaching $100\%$ internal **quantum yield** without phosphorescent materials containing precious metals. The key to designing TADF molecules is to separate the HOMO and LUMO in space (a donor–acceptor structure), which reduces the exchange integral and hence $\Delta E_{\mathrm{ST}}$.

![Jablonski diagram of the decay pathways of excited states: absorption reaches vibrationally excited levels of $\mathrm{S}_1$; after vibrational relaxation to the vibrational ground state of $\mathrm{S}_1$, the molecule can fluoresce, return to $\mathrm{S}_0$ by internal conversion, or cross to $\mathrm{T}_1$ by intersystem crossing (ISC); $\mathrm{T}_1$ phosphoresces or returns nonradiatively to $\mathrm{S}_0$ by ISC; when $\Delta E_{\mathrm{ST}}$ is small, $\mathrm{T}_1$ can return to $\mathrm{S}_1$ by thermally activated reverse intersystem crossing (RISC), producing delayed fluorescence](./plots/jablonski.py)

## Summary

- The core of the selection rules for electronic transitions is to decide by group theory whether $\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ vanishes. Obtain the terms $\Gamma_{\mathrm{f}}$ and $\Gamma_{\mathrm{i}}$ from the configurations, look up $\Gamma(x, y, z)$, and check whether $\Gamma_{\mathrm{f}} \otimes \Gamma(x, y, z) \otimes \Gamma_{\mathrm{i}}$ contains the totally symmetric representation; without spin–orbit coupling, $\Delta S = 0$ is also required.
- Franck–Condon principle (Definition 17.2.1): vertical transitions; the intensities of vibrational bands are proportional to the Franck–Condon factors $\lvert S(v', v'')\rvert^2$ (Definition 17.2.2), with $\sum_{v'}\lvert S\rvert^2 = 1$; for displaced harmonic oscillators $\lvert S(v', 0)\rvert^2 = \mathrm{e}^{-s}s^{v'}/v'!$. As $\Delta R$ increases, the $v'' = 0$ progression goes from a strongest $0$–$0$ band, to an intermediate maximum, to convergence into a continuum; band convergence gives the dissociation energy (mind the electronic states of the dissociation products).
- Two mechanisms of "intensity borrowing":

  | | Vibronically allowed transitions | Singlet–triplet transitions |
  |---|---|---|
  | Selection rule broken | spatial symmetry | $\Delta S = 0$ |
  | Perturbation | vibronic coupling $(\partial\hat H/\partial Q_i)_0Q_i$ (Definition 17.3.1) | spin–orbit coupling $\xi\,\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}$ |
  | Mixing condition | $(\partial\hat H/\partial Q_i)_0$ in the same representation as $Q_i$ | $\hat l_{x,y,z}$ in the same representation as $R_{x,y,z}$ |
  | Examples | carbonyl $\pi^* \leftarrow \mathrm{n}$; the $260\,\mathrm{nm}$ band of benzene (induced by $e_{2\mathrm{g}}$); octahedral d–d | phosphorescence of molecules with heavy atoms; $^3B_2 \leftarrow {}^1A_1$ in $C_{2\mathrm{v}}$ |

- Chromophores: carbonyl $\pi^* \leftarrow \mathrm{n}$ (about $290\,\mathrm{nm}$, weak, blue-shifted in polar solvents), $\ce{C=C}$ $\pi^* \leftarrow \pi$ (strong, twisted excited state), and the three bands of benzene ($^1E_{1\mathrm{u}}$, $^1B_{1\mathrm{u}}$, $^1B_{2\mathrm{u}} \leftarrow {}^1A_{1\mathrm{g}}$).
- Decay of excited states: thermal decay (accelerated by solvent vibrations of matching energy); fluorescence (absorption → vibrational relaxation → emission; reflects ground state vibrational structure; Stokes shift); phosphorescence (absorption → ISC → vibrational relaxation in the triplet → slow emission); TADF (the triplet returns to the singlet by thermally activated RISC and then fluoresces).

## Questions

1. Use group theory to decide whether the $\mathrm{B}\,{}^3\Sigma_{\mathrm{u}}^- \leftarrow \mathrm{X}\,{}^3\Sigma_{\mathrm{g}}^-$ transition of $\ce{O2}$ is allowed and along which direction it is polarized. (In $D_{\infty\mathrm{h}}$, $\Sigma_{\mathrm{g}}^- \otimes \Sigma_{\mathrm{u}}^- = \Sigma_{\mathrm{u}}^+$.)

   **Answer** $\Delta S = 0$. $\Gamma_{\mathrm{f}} \otimes \Gamma_{\mathrm{i}} = \Sigma_{\mathrm{u}}^- \otimes \Sigma_{\mathrm{g}}^- = \Sigma_{\mathrm{u}}^+$, which is precisely the representation of $z$, so the transition is allowed and polarized parallel to the bond axis. These are the Schumann–Runge bands at $175$–$200\,\mathrm{nm}$ (consistent with the conclusion of [Example 8.9.1](/6.2.8#ex-8.9.1)).

2. Two electronic states have the same vibrational frequency, and in the $v'' = 0$ progression from the ground state the $0$–$0$ and $1$–$0$ bands are equally intense. According to the displaced harmonic oscillator model, which band is the strongest? What fraction of the intensity of the whole progression is in the $0$–$0$ band?

   **Answer** $\lvert S(v', 0)\rvert^2 = \mathrm{e}^{-s}s^{v'}/v'!$, and equality of $0$–$0$ and $1$–$0$ requires $s = 1$. The bands $v' = 0$ and $v' = 1$ are then jointly the strongest, each with $\mathrm{e}^{-1} = 36.8\%$; $v' = 2$ has $18.4\%$, $v' = 3$ has $6.1\%$, and so on in decreasing order.

3. In pyrazine ($D_{2\mathrm{h}}$) the $\mathrm{n}\pi^*$ singlet state has spatial symmetry $B_{3\mathrm{u}}$ (ground state $A_{\mathrm{g}}$). In $D_{2\mathrm{h}}$, $x$, $y$, and $z$ belong to $B_{3\mathrm{u}}$, $B_{2\mathrm{u}}$, and $B_{1\mathrm{u}}$. Is this transition symmetry allowed? What does a comparison with the $\pi^* \leftarrow \mathrm{n}$ transition of formaldehyde show?

   **Answer** $B_{3\mathrm{u}} \otimes A_{\mathrm{g}} = B_{3\mathrm{u}}$, the same representation as $x$, so the $^1B_{3\mathrm{u}} \leftarrow {}^1A_{\mathrm{g}}$ transition of pyrazine is symmetry allowed ($x$ polarized, perpendicular to the molecular plane). Thus "$\pi^* \leftarrow \mathrm{n}$ is forbidden" is not a general law but depends on the symmetries of the n and $\pi^*$ orbitals in the particular point group. Because the spatial overlap of the n and $\pi^*$ orbitals is small, however, even a symmetry-allowed $\pi^* \leftarrow \mathrm{n}$ transition is much weaker than a $\pi^* \leftarrow \pi$ transition (the $\mathrm{n}\pi^*$ band of pyrazine near $320\,\mathrm{nm}$ has a molar absorption coefficient of about $10^3\,\mathrm{L\,mol^{-1}\,cm^{-1}}$).

4. Why does the vibrational structure of a fluorescence spectrum reflect the electronic ground state, while that of an absorption spectrum reflects the electronic excited state? Why do aromatic compounds containing iodine or bromine fluoresce weakly and phosphoresce strongly?

   **Answer** Absorption starts from $v'' = 0$ of the ground state and reaches various $v'$ of the excited state, so the band spacings are vibrational level spacings of the excited state; fluorescence starts from $v' = 0$ of the excited state (after vibrational relaxation) and reaches various $v''$ of the ground state, so the band spacings are vibrational level spacings of the ground state. Heavy atoms such as iodine and bromine greatly increase the spin–orbit coupling constant ($\xi \propto Z^4$): the rate of $\mathrm{S}_1 \to \mathrm{T}_1$ intersystem crossing far exceeds that of fluorescence, so most of the singlet population is transferred to the triplet (the fluorescence quantum yield drops); at the same time the radiative $\mathrm{T}_1 \to \mathrm{S}_0$ transition also becomes more allowed through spin–orbit coupling, and phosphorescence is enhanced (the heavy atom effect).
