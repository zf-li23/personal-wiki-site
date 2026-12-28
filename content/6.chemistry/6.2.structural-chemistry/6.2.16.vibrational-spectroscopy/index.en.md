---
title: Vibrational Spectroscopy
description: The harmonic approximation and the Morse potential for diatomic molecules, the anharmonicity constant and dissociation energy; gross and specific selection rules for vibrational transitions, electrical and mechanical anharmonicity, overtones; vibrational Raman selection rules; the P and R branches of rotation–vibration spectra; normal coordinates and vibrational zero-point energy of polyatomic molecules; infrared and Raman activity from group theory and the rule of mutual exclusion; characteristic bands in infrared spectra.
source_hash: 972857962f27
---

The nuclei in a molecule vibrate incessantly about their equilibrium positions. Vibrational levels are spaced by $10^2$–$10^3\,\mathrm{cm^{-1}}$, so vibrational transitions fall in the infrared region and vibrational spectroscopy is also called infrared spectroscopy; transitions between vibrational levels can be observed by Raman scattering as well. Because vibrational frequencies are determined by the force constants of chemical bonds and the masses of the atoms, vibrational spectroscopy is a basic tool for identifying functional groups and studying bond strengths. This chapter first treats diatomic molecules with the **quantum harmonic oscillator** and the Morse potential, derives the selection rules of vibrational spectra from the transition dipole moment (within the framework of [6.2.15](/6.2.15)), and discusses rotation–vibration spectra, in which vibrational and rotational transitions occur together. It then introduces normal modes, which decompose the vibration of a polyatomic molecule into a set of independent harmonic oscillators, and uses the group theoretical methods of [6.2.11](/6.2.11) to decide whether each normal mode is infrared or Raman active. For the ladder operator solution of the harmonic oscillator see [6.2.2 Section 2.4](/6.2.2#sec-2.4); for the instrumentation and applications of infrared and Raman spectroscopy see [6.4.11](/6.4.11).

## 16.1. Vibrational Energy Levels of Diatomic Molecules

### 16.1.1. The Harmonic Approximation

Consider a diatomic molecule in a given electronic state, with internuclear distance $R$, equilibrium internuclear distance $R_{\mathrm{e}}$, and displacement $x = R - R_{\mathrm{e}}$. In the **Born–Oppenheimer approximation** the nuclei move on the **potential energy curve** $V(x)$. Expanding $V$ in a Taylor series about $x = 0$,

$$
V(x) = V(0) + \Big(\frac{\mathrm{d}V}{\mathrm{d}x}\Big)_0x + \frac{1}{2}\Big(\frac{\mathrm{d}^2V}{\mathrm{d}x^2}\Big)_0x^2 + \frac{1}{6}\Big(\frac{\mathrm{d}^3V}{\mathrm{d}x^3}\Big)_0x^3 + \cdots
$$
Take the minimum of the potential energy as zero, $V(0) = 0$; at equilibrium $(\mathrm{d}V/\mathrm{d}x)_0 = 0$. For small $x$ we drop the terms of third and higher order,

$$
V(x) \approx \frac12k_{\mathrm{f}}x^2,\qquad k_{\mathrm{f}} = \Big(\frac{\mathrm{d}^2V}{\mathrm{d}x^2}\Big)_0,
$$
where $k_{\mathrm{f}}$ is the force constant of the bond, the curvature of the potential energy curve at its minimum. After the two-body reduction of the nuclear kinetic energy, the Hamiltonian of the relative motion is

$$
\hat H = -\frac{\hbar^2}{2\mu}\frac{\mathrm{d}^2}{\mathrm{d}x^2} + \frac12k_{\mathrm{f}}x^2,\qquad \mu = \frac{m_1m_2}{m_1 + m_2},
$$
which is just the harmonic oscillator ([6.2.2 Section 2.4.1](/6.2.2#sec-2.4.1)). In vibrational problems $\mu$ is also called the effective mass, and it is dominated by the lighter atom. The vibrational energy levels are

$$
E_v = \Big(v + \frac12\Big)\hbar\omega,\qquad \omega = \Big(\frac{k_{\mathrm{f}}}{\mu}\Big)^{1/2},\qquad v = 0, 1, 2, \dots
\tag{16.1}
$$
In wavenumbers, the vibrational terms are $G(v) = E_v/hc = (v + \frac12)\tilde\nu$ with $\tilde\nu = \omega/2\pi c$.

### 16.1.2. The Morse Potential

The harmonic approximation holds only for very small amplitudes. The potential energy curve of a real molecule is asymmetric: the internuclear repulsion rises sharply on compression, while on stretching the potential energy gradually approaches the dissociation limit. The vibrational levels are therefore not equally spaced but crowd together as $v$ increases and finally merge into a continuum at the dissociation limit, where anharmonic vibration becomes important. The model most often used to describe this is the following.

**Definition 16.1.1 (Morse Potential)** The potential energy function

$$
V(x) = hc\tilde D_{\mathrm{e}}\big(1 - \mathrm{e}^{-ax}\big)^2,\qquad a = \Big(\frac{k_{\mathrm{f}}}{2hc\tilde D_{\mathrm{e}}}\Big)^{1/2}
$$
is called the **Morse potential**, where $hc\tilde D_{\mathrm{e}}$ is the depth of the potential well ($\tilde D_{\mathrm{e}}$ in wavenumber units) and $a$ determines its width.

As $x \to \infty$, $V \to hc\tilde D_{\mathrm{e}}$, the dissociation limit; for small $x$, $1 - \mathrm{e}^{-ax} \approx ax$ and $V \approx hc\tilde D_{\mathrm{e}}a^2x^2 = \frac12k_{\mathrm{f}}x^2$, which recovers the harmonic oscillator. (When the energy zero is taken at the separated atoms, the potential is written $V = \tilde D_{\mathrm{e}}hc[\mathrm{e}^{-2ax} - 2\mathrm{e}^{-ax}]$; the two forms differ only by the constant $hc\tilde D_{\mathrm{e}}$, and [6.3.16](/6.3.16#sec-16.2.1) uses the latter.) The Morse potential is simple in form and the Schrödinger equation can be solved exactly for it, with energy levels

$$
E_v = \Big(v + \frac12\Big)\hbar\omega - \Big(v + \frac12\Big)^2\hbar\omega x_{\mathrm{e}},\qquad \omega x_{\mathrm{e}} = \frac{a^2\hbar}{2\mu},
\tag{16.2}
$$
where $\omega$ is still given by $k_{\mathrm{f}}/\mu$.

**Definition 16.1.2** The dimensionless constant $x_{\mathrm{e}} = \hbar\omega/4hc\tilde D_{\mathrm{e}}$ in Eq. (16.2) is called the **anharmonicity constant**.

The second term makes the level spacing $E_{v+1} - E_v = \hbar\omega[1 - 2(v + 1)x_{\mathrm{e}}]$ decrease linearly with $v$, and the point at which the spacing falls to zero sets the upper limit of the bound levels:

$$
v_{\max} < \frac{1}{2x_{\mathrm{e}}} - \frac12 = \frac{2hc\tilde D_{\mathrm{e}}}{\hbar\omega} - \frac12,
$$
so a Morse oscillator has only a finite number of bound states. The ground state energy, the vibrational **zero-point energy**, is

$$
E_0 = \frac12\hbar\omega\Big(1 - \frac12x_{\mathrm{e}}\Big) .
$$
Because of the zero-point energy, the dissociation energy measured from the vibrational ground state is smaller than the well depth by one zero-point energy:

$$
hc\tilde D_0 = hc\tilde D_{\mathrm{e}} - E_0 .
$$
The dissociation energy measured experimentally is $\tilde D_0$, whereas the minimum of a potential energy curve from a quantum chemical calculation corresponds to $\tilde D_{\mathrm{e}}$; a zero-point correction is required when the two are compared. Another difference is that, the Morse potential being asymmetric, the expectation value $R_0 = \langle R\rangle$ of the internuclear distance in the ground state is slightly larger than $R_{\mathrm{e}}$ at the potential minimum, and the difference grows with vibrational excitation.

The energy levels of a real molecule are usually written as a series,

$$
G(v) = \Big(v + \frac12\Big)\tilde\nu_{\mathrm{e}} - \Big(v + \frac12\Big)^2\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} + \Big(v + \frac12\Big)^3\tilde\nu_{\mathrm{e}}y_{\mathrm{e}} + \cdots,
$$
where $\tilde\nu_{\mathrm{e}}$, $\tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$, $\tilde\nu_{\mathrm{e}}y_{\mathrm{e}}$, and so on are obtained by fitting experimental spectra ($\tilde\nu_{\mathrm{e}}$ is the harmonic wavenumber, often written $\omega_{\mathrm{e}}$ in the literature). Modern high-precision spectroscopy uses potential functions of more complex form built on the Morse potential, such as the Morse/long-range (MLR) potential.

![The Morse potential of $\ce{HCl}$ (solid line) and the harmonic approximation (dashed line). With the Morse parameters $\tilde\nu_{\mathrm{e}} = 2991\,\mathrm{cm^{-1}}$, $\tilde D_{\mathrm{e}} = 37\,230\,\mathrm{cm^{-1}}$, and $R_{\mathrm{e}} = 127.5\,\mathrm{pm}$ there are 25 bound vibrational levels, whose spacing decreases as $v$ increases; the levels of the harmonic oscillator (dotted lines) are equally spaced, and its potential energy grows without limit, so it cannot dissociate. $\tilde D_0$ and $\tilde D_{\mathrm{e}}$ differ by the zero-point energy](./plots/morse-potential.py)

**Example 16.1.1** The spectroscopic constants of $\ce{H^{35}Cl}$ are $\tilde\nu_{\mathrm{e}} = 2990.9\,\mathrm{cm^{-1}}$ and $\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 52.8\,\mathrm{cm^{-1}}$, and the experimental dissociation energy is $D_0 = 4.432\,\mathrm{eV}$. Find the force constant, the zero-point energy, the fundamental, the first overtone, and the well depth.

$\mu = 0.9796\,\mathrm{u}$ and $k_{\mathrm{f}} = \mu(2\pi c\tilde\nu_{\mathrm{e}})^2 = 516\,\mathrm{N\,m^{-1}}$. The zero-point energy is $G(0) = \frac12\tilde\nu_{\mathrm{e}} - \frac14\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 1482\,\mathrm{cm^{-1}}$ ($0.184\,\mathrm{eV}$). The fundamental is $G(1) - G(0) = \tilde\nu_{\mathrm{e}} - 2\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 2885\,\mathrm{cm^{-1}}$ (measured: $2886\,\mathrm{cm^{-1}}$), and the first overtone is $G(2) - G(0) = 2\tilde\nu_{\mathrm{e}} - 6\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 5665\,\mathrm{cm^{-1}}$ (measured: $5668\,\mathrm{cm^{-1}}$), which is $107\,\mathrm{cm^{-1}}$ less than twice the fundamental. The well depth is $D_{\mathrm{e}} = D_0 + G(0) = 4.616\,\mathrm{eV}$. If we work backwards from $\tilde\nu_{\mathrm{e}}$ and $\tilde\nu_{\mathrm{e}}x_{\mathrm{e}}$ assuming a strictly Morse potential, $\tilde D_{\mathrm{e}} = \tilde\nu_{\mathrm{e}}^2/4\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} = 42\,300\,\mathrm{cm^{-1}}$ ($5.25\,\mathrm{eV}$), about $14\%$ above the actual value: the Morse potential describes the bottom of the well very well but is not accurate enough near the dissociation limit.

## 16.2. Selection Rules for Vibrational Transitions of Diatomic Molecules

### 16.2.1. The Gross Selection Rule

Label the electronic state by $\varepsilon$ and ignore rotation for the moment. In the Born–Oppenheimer approximation a vibronic state is written $\vert\varepsilon, v\rangle = \psi_\varepsilon(\boldsymbol{r}; x)\,\chi_v(x)$. The transition dipole moment of a vibrational transition is

$$
\boldsymbol{p}_{v'v} = \langle\varepsilon, v'\vert\boldsymbol{p}\vert\varepsilon, v\rangle = \langle v'\vert\boldsymbol{p}_\varepsilon(x)\vert v\rangle,\qquad \boldsymbol{p}_\varepsilon(x) = \langle\varepsilon\vert\boldsymbol{p}\vert\varepsilon\rangle,
$$
where we have integrated over the electronic coordinates first; $\boldsymbol{p}_\varepsilon(x)$ is the dipole moment of the molecule in the electronic state $\varepsilon$, and it varies with the internuclear distance. Expanding it about the equilibrium position,

$$
\boldsymbol{p}_\varepsilon(x) = \boldsymbol{p}_0 + \Big(\frac{\mathrm{d}\boldsymbol{p}}{\mathrm{d}x}\Big)_0x + \frac12\Big(\frac{\mathrm{d}^2\boldsymbol{p}}{\mathrm{d}x^2}\Big)_0x^2 + \cdots,
$$
and substituting gives

$$
\boldsymbol{p}_{v'v} = \boldsymbol{p}_0\langle v'\vert v\rangle + \Big(\frac{\mathrm{d}\boldsymbol{p}}{\mathrm{d}x}\Big)_0\langle v'\vert x\vert v\rangle + \frac12\Big(\frac{\mathrm{d}^2\boldsymbol{p}}{\mathrm{d}x^2}\Big)_0\langle v'\vert x^2\vert v\rangle + \cdots
$$
For $v' \ne v$ the first term vanishes because vibrational states are orthogonal: a permanent dipole moment by itself does not cause vibrational transitions. Since $x$ is small, keeping only the first-order term shows that a necessary condition for a nonzero transition dipole moment is $(\mathrm{d}\boldsymbol{p}/\mathrm{d}x)_0 \ne \boldsymbol{0}$. The gross selection rule for vibrational transitions of diatomic molecules is therefore that the dipole moment of the molecule must change during the vibration (that is, with departure from the equilibrium bond length). Homonuclear diatomics have a dipole moment that is identically zero and show no infrared absorption; all heteronuclear diatomics do.

### 16.2.2. Specific Selection Rules

Keeping the first-order term, $\boldsymbol{p}_{v'v} = (\mathrm{d}\boldsymbol{p}/\mathrm{d}x)_0\langle v'\vert x\vert v\rangle$. We write the displacement in terms of the **ladder operators** ([Definition 2.4.1](/6.2.2#def-2.4.1)),

$$
x = \Big(\frac{\hbar}{2\mu\omega}\Big)^{1/2}(\hat a + \hat a^\dagger),\qquad \hat a\vert v\rangle = v^{1/2}\vert v - 1\rangle,\qquad \hat a^\dagger\vert v\rangle = (v + 1)^{1/2}\vert v + 1\rangle,
$$
so that $x\vert v\rangle$ contains only $\vert v \pm 1\rangle$, and we obtain at once

$$
\boldsymbol{p}_{v+1,v} = (v + 1)^{1/2}\Big(\frac{\hbar}{2\mu\omega}\Big)^{1/2}\Big(\frac{\mathrm{d}\boldsymbol{p}}{\mathrm{d}x}\Big)_0,\qquad \boldsymbol{p}_{v-1,v} = v^{1/2}\Big(\frac{\hbar}{2\mu\omega}\Big)^{1/2}\Big(\frac{\mathrm{d}\boldsymbol{p}}{\mathrm{d}x}\Big)_0,
$$
with all others zero. In the harmonic approximation, the specific selection rule for vibrational transitions of heteronuclear diatomics is therefore

$$
\Delta v = \pm1 .
$$
The absorption intensity is proportional to $\lvert\boldsymbol{p}_{v'v}\rvert^2$, and hence to $\lvert\mathrm{d}\boldsymbol{p}/\mathrm{d}x\rvert^2$: the more the polarity of a bond changes on stretching, the stronger the infrared absorption. By Eq. (16.1), all $v + 1 \leftarrow v$ transitions have the wavenumber $\tilde\nu$, so the vibrational spectrum of a harmonic heteronuclear diatomic consists of a single line. At ordinary temperatures $hc\tilde\nu \gg k_{\mathrm{B}}T$ ($hc\tilde\nu/k_{\mathrm{B}}T \approx 10$ for $\tilde\nu = 2000\,\mathrm{cm^{-1}}$), so almost all molecules are in $v = 0$, and what is observed is mainly the $1 \leftarrow 0$ **fundamental**.

**Example 16.2.1** The fundamental of $\ce{^{12}C^{16}O}$ is at $2143\,\mathrm{cm^{-1}}$ and that of $\ce{H^{35}Cl}$ at $2886\,\mathrm{cm^{-1}}$. Estimate the force constants from the harmonic oscillator: for $\ce{CO}$, $\mu = 6.856\,\mathrm{u}$ and $k_{\mathrm{f}} = \mu(2\pi c\tilde\nu)^2 = 1855\,\mathrm{N\,m^{-1}}$; for $\ce{HCl}$, $\mu = 0.9796\,\mathrm{u}$ and $k_{\mathrm{f}} = 481\,\mathrm{N\,m^{-1}}$. The force constant of the triple bond is about four times that of the single bond, and the high vibrational wavenumber of $\ce{HCl}$ is mainly due to its small reduced mass. (Using the harmonic wavenumber $\tilde\nu_{\mathrm{e}}$ instead of the fundamental gives a somewhat larger value, such as the $516\,\mathrm{N\,m^{-1}}$ for $\ce{HCl}$ in Example 16.1.1.)

:::

### 16.2.3. Anharmonicity and Overtones

Real spectra are richer than these results suggest, because of two kinds of anharmonicity.

First, with the Morse levels (16.2), different $\Delta v = +1$ transitions have different wavenumbers:

$$
\tilde\nu(v + 1 \leftarrow v) = \tilde\nu_{\mathrm{e}} - 2(v + 1)\tilde\nu_{\mathrm{e}}x_{\mathrm{e}} + \cdots
$$
Transitions starting from $v = 1$ (hot bands) lie slightly below the fundamental and appear on its low-wavenumber side as the temperature rises.

Second, transitions with $\Delta v = \pm2, \pm3, \dots$ also become allowed, with intensities falling off rapidly as $\lvert\Delta v\rvert$ increases (roughly by an order of magnitude for each step).

**Definition 16.2.1** When the variation of the dipole moment with displacement contains terms of second and higher order ($(\mathrm{d}^2\boldsymbol{p}/\mathrm{d}x^2)_0 \ne \boldsymbol{0}$ and so on), matrix elements such as $\langle v'\vert x^2\vert v\rangle$ contribute transitions with $\Delta v = \pm2, \dots$; this is called **electrical anharmonicity**. When the potential energy contains terms of third and higher order, the vibrational eigenstates are no longer those of the harmonic oscillator (they acquire admixtures of $\vert v \pm 1\rangle$, $\vert v \pm 2\rangle$, and so on), so that transitions with $\Delta v = \pm2, \dots$ are allowed even if the dipole moment has only a linear term; this is called **mechanical anharmonicity**.

The $2 \leftarrow 0$ and $3 \leftarrow 0$ transitions are the first and second **overtones** of infrared spectra, lying slightly below integral multiples of the fundamental (Example 16.1.1). The overtones and combinations of $\ce{O-H}$, $\ce{C-H}$, and $\ce{N-H}$ stretching vibrations fall in the near-infrared region and are the basis of near-infrared spectroscopic analysis ([6.4.11 Section 11.4.2](/6.4.11#sec-11.4.2)).

## 16.3. Vibrational Raman Spectra of Diatomic Molecules

Vibrational Raman transitions are determined by the off-diagonal matrix elements of the induced dipole moment $\boldsymbol{p}_{\mathrm{ind}} = \boldsymbol\alpha\boldsymbol{E}$ ([6.2.15 Section 15.3.2](/6.2.15#sec-15.3.2)):

$$
\langle\varepsilon, v'\vert\boldsymbol\alpha\boldsymbol{E}\vert\varepsilon, v\rangle = \langle\varepsilon, v'\vert\boldsymbol\alpha\vert\varepsilon, v\rangle\boldsymbol{E} .
$$
Unlike rotational Raman scattering, vibration does not change the orientation of the molecule relative to the electric field, so $\boldsymbol{E}$ can be taken out of the matrix element. Again we integrate over the electronic coordinates first, obtaining the polarizability $\boldsymbol\alpha_\varepsilon(x)$ of the electronic state $\varepsilon$, and expand it about equilibrium:

$$
\langle v'\vert\boldsymbol\alpha_\varepsilon(x)\vert v\rangle\boldsymbol{E} = \Big[\boldsymbol\alpha_0\langle v'\vert v\rangle + \Big(\frac{\mathrm{d}\boldsymbol\alpha}{\mathrm{d}x}\Big)_0\langle v'\vert x\vert v\rangle + \cdots\Big]\boldsymbol{E} .
$$
The first term vanishes for $v' \ne v$. Hence:

- Gross selection rule: the polarizability must change during the vibration, $(\mathrm{d}\boldsymbol\alpha/\mathrm{d}x)_0 \ne 0$. The electron cloud is more easily distorted when a bond is stretched, so all diatomic molecules, including homonuclear ones, satisfy this rule and have vibrational Raman spectra. The vibrational frequencies of $\ce{H2}$, $\ce{N2}$, and $\ce{O2}$ can therefore be measured only from Raman (or electronic) spectra.
- Specific selection rule: the matrix element is the same $\langle v'\vert x\vert v\rangle$ as in infrared absorption, so again $\Delta v = \pm1$.

Vibrational Raman transitions are also accompanied by rotational transitions, with the selection rule $\Delta J = 0, \pm2$ ([6.2.15 Section 15.5.6](/6.2.15#sec-15.5.6)), giving the Q, S, and O branches respectively. The lines of the Q branch ($\Delta J = 0$) almost coincide at the vibrational frequency and are usually the strongest feature of the Raman spectrum.

## 16.4. Rotation–Vibration Spectra: The P and R Branches

A vibrational transition of a gas-phase molecule is always accompanied by rotational transitions. In high-resolution infrared spectra a vibrational band spreads into many rotational lines ([5.5.5 Section 5.3.3](/5.5.5#sec-5.3.3) gives an introduction). The rotation–vibration energy levels are

$$
S(v, J) = G(v) + \tilde B_vJ(J + 1),
$$
where the rotational constant $\tilde B_v$ depends on the vibrational state: on vibrational excitation the mean internuclear distance increases and $\langle R^{-2}\rangle$ decreases, so $\tilde B_v = \tilde B_{\mathrm{e}} - \tilde\alpha_{\mathrm{e}}(v + \frac12)$ decreases with $v$ ($\tilde\alpha_{\mathrm{e}} > 0$ is the vibration–rotation coupling constant).

For a diatomic molecule in a $^1\Sigma$ electronic state, the selection rules for rotation–vibration transitions are $\Delta v = \pm1$ and $\Delta J = \pm1$: a photon carries one unit of angular momentum, which the vibrational transition itself cannot supply, so the rotational quantum number must change (molecules with electronic orbital angular momentum, such as $\ce{NO}$, are exceptions and also have a Q branch with $\Delta J = 0$). Let $\tilde\nu_0 = G(1) - G(0)$ be the band origin and $J$ the rotational quantum number of the lower level:

- R branch ($\Delta J = +1$, $J + 1 \leftarrow J$, $J = 0, 1, 2, \dots$):

  $$
  \tilde\nu_{\mathrm{R}}(J) = \tilde\nu_0 + (\tilde B_1 + \tilde B_0)(J + 1) + (\tilde B_1 - \tilde B_0)(J + 1)^2 ;
  $$
- P branch ($\Delta J = -1$, $J - 1 \leftarrow J$, $J = 1, 2, \dots$):

  $$
  \tilde\nu_{\mathrm{P}}(J) = \tilde\nu_0 - (\tilde B_1 + \tilde B_0)J + (\tilde B_1 - \tilde B_0)J^2 .
  $$

If $\tilde B_1 = \tilde B_0 = \tilde B$, the lines are at $\tilde\nu_0 \pm 2\tilde Bm$ ($m = 1, 2, \dots$): one line is missing at the band origin, and the first lines on either side are $4\tilde B$ apart. In fact $\tilde B_1 < \tilde B_0$ and the quadratic term is negative, so the lines of the R branch become ever closer and those of the P branch ever farther apart. The intensity of each line is proportional to the Boltzmann population of its lower level, and each branch has an intensity maximum. The rotational constants of both vibrational states can thereby be obtained from a single spectrum. Subtracting R and P lines that share a level,

$$
\tilde\nu_{\mathrm{R}}(J - 1) - \tilde\nu_{\mathrm{P}}(J + 1) = 4\tilde B_0\Big(J + \frac12\Big),\qquad \tilde\nu_{\mathrm{R}}(J) - \tilde\nu_{\mathrm{P}}(J) = 4\tilde B_1\Big(J + \frac12\Big),
$$
the first is the energy difference between the lower levels $J - 1$ and $J + 1$ and involves only $\tilde B_0$; the second is a difference between upper levels and involves only $\tilde B_1$. This is the method of combination differences.

![Rotation–vibration spectrum of the fundamental band of $\ce{HCl}$ at $300\,\mathrm{K}$ (calculated from the formulas above and the Boltzmann distribution). There is no line at the band origin, $2886\,\mathrm{cm^{-1}}$ (no Q branch); the P branch is on the left and the R branch on the right. Because $\tilde B_1 < \tilde B_0$, the R branch gradually becomes denser and the P branch sparser. The weaker satellite beside each line comes from $\ce{H^{37}Cl}$ (abundance about $24\%$), whose slightly larger reduced mass shifts its lines about $2\,\mathrm{cm^{-1}}$ toward low wavenumber](./plots/hcl-rovibrational.py)

## 16.5. Normal Modes of Polyatomic Molecules

### 16.5.1. Vibrational Degrees of Freedom

A molecule of $N$ atoms has $3N$ atomic coordinates (degrees of freedom). Three of them describe translation of the molecule as a whole; a nonlinear molecule has 3 overall rotations and a linear molecule only 2 (rotation about the molecular axis does not change the atomic positions). The remainder are vibrational degrees of freedom:

$$
\text{nonlinear molecules: }3N - 6,\qquad \text{linear molecules: }3N - 5 .
$$
For example, $\ce{H2O}$ has 3 vibrational degrees of freedom, $\ce{CO2}$ has 4, and $\ce{C6H6}$ has 30. Faced with $3N$ coupled coordinates, we must solve two problems: how to separate vibration systematically from translation and rotation, and how to describe each vibration concisely. The answer is normal modes, whose symmetry is in turn given by group theory.

### 16.5.2. Normal Coordinates

Let $x_i$ ($i = 1, \dots, 3N$) be the displacements of the Cartesian coordinates of the atoms from equilibrium. Expand the potential energy about the equilibrium configuration, take $V_0 = 0$, note that the first derivatives vanish at equilibrium, and drop terms of third and higher order:

$$
V = \frac12\sum_{i,j}k_{ij}x_ix_j,\qquad k_{ij} = \Big(\frac{\partial^2V}{\partial x_i\partial x_j}\Big)_0,
$$
where the $k_{ij}$ are called generalized force constants. Introducing mass-weighted coordinates $q_i = m_i^{1/2}x_i$ ($m_i$ is the mass of the atom to which the coordinate $x_i$ belongs), the classical kinetic energy becomes $\frac12\sum_im_i\dot x_i^2 = \frac12\sum_i\dot q_i^2$, and the total energy is

$$
E = \frac12\sum_i\dot q_i^2 + \frac12\sum_{i,j}K_{ij}q_iq_j,\qquad K_{ij} = \Big(\frac{\partial^2V}{\partial q_i\partial q_j}\Big)_0 = \frac{k_{ij}}{(m_im_j)^{1/2}} .
$$
The kinetic energy is already a sum of squares; the difficulty is that the cross terms with $i \ne j$ in the potential energy couple the coordinates. $K$ is a real symmetric matrix, the mass-weighted **Hessian matrix**, and can be diagonalized by an orthogonal transformation (the **spectral theorem**). An orthogonal transformation leaves the form of $\sum_i\dot q_i^2$ unchanged, which leads to the following.

**Definition 16.5.1 (Normal Coordinates)** Let $L$ be an orthogonal matrix that diagonalizes the mass-weighted Hessian matrix, $L^{\mathsf T}KL = \operatorname{diag}(k_1, \dots, k_{3N})$. The coordinates $Q_i = \sum_jL_{ji}q_j$ are called **normal coordinates**, and the energy expressed in them has no cross terms:

$$
E = \frac12\sum_i\dot Q_i^2 + \frac12\sum_ik_iQ_i^2,\qquad k_i = \Big(\frac{\partial^2V}{\partial Q_i^2}\Big)_0 .
$$

Each normal coordinate describes a synchronous motion of all the atoms with one frequency and fixed amplitude ratios, that is, a **normal mode** ([5.1.7](/5.1.7)). Translations and rotations do not change the potential energy; they correspond to the 5 or 6 normal coordinates with $k_i = 0$ and can simply be discarded. The remaining $3N - 6$ or $3N - 5$ coordinates with $k_i > 0$ are the vibrations of the molecule. Finding the normal modes therefore means finding the eigenvalues and eigenvectors of the mass-weighted Hessian matrix, which is precisely what quantum chemistry programs do in a "frequency calculation". Normal coordinates are the independent motions permitted by the symmetry of the Hamiltonian, and they transform according to the irreducible representations of the molecular point group ([6.2.11 Section 11.3.3](/6.2.11#sec-11.3.3)).

### 16.5.3. Quantization and Vibrational Zero-Point Energy

In normal coordinates the vibrational Hamiltonian separates into a sum of independent terms:

$$
\hat H = \sum_i\hat H_i,\qquad \hat H_i = -\frac{\hbar^2}{2}\frac{\partial^2}{\partial Q_i^2} + \frac12k_iQ_i^2,
$$
where each $\hat H_i$ is a one-dimensional harmonic oscillator of unit mass and force constant $k_i$. Hence

$$
E = \sum_i\Big(v_i + \frac12\Big)\hbar\omega_i,\qquad \omega_i = k_i^{1/2},\qquad v_i = 0, 1, 2, \dots
$$
The vibrational wavefunction is the product of the wavefunctions of the normal modes,

$$
\Psi = \prod_i\chi_{v_i}(Q_i),\qquad \chi_{v_i}(Q_i) = N_{v_i}H_{v_i}(\beta_iQ_i)\,\mathrm{e}^{-\beta_i^2Q_i^2/2},\qquad \beta_i = \Big(\frac{\omega_i}{\hbar}\Big)^{1/2},
$$
where the $H_v$ are **Hermite polynomials** and $N_v$ is a normalization constant. A vibrational state is often abbreviated $\vert v_1v_2\cdots\rangle$. The vibrational ground state $\vert 0_10_2\cdots\rangle$ has two important properties:

- The molecule has a vibrational zero-point energy $E_0 = \frac12\sum_i\hbar\omega_i$, an intrinsic property of the molecule and part of its internal energy. The zero-point energy of a large molecule is considerable: a molecule of 50 atoms has 144 vibrational modes, and even if all their wavenumbers were only $300\,\mathrm{cm^{-1}}$, the zero-point energy would be about $2.7\,\mathrm{eV}$ ($260\,\mathrm{kJ\,mol^{-1}}$). Differences in zero-point energy must be included when computing reaction enthalpies and activation energies (the **kinetic isotope effect** also originates here).
- Because $H_0 = 1$, the ground state wavefunction is a product of Gaussians, $\Psi_0 = N\exp\big(-\frac12\sum_i\beta_i^2Q_i^2\big)$. The quadratic form in the exponent is proportional to the vibrational potential energy (each $\beta_i^2Q_i^2 = 2\cdot\frac12k_iQ_i^2/\hbar\omega_i$) and is invariant under all symmetry operations, so the vibrational ground state belongs to the **totally symmetric representation** of the molecular point group. The first excited state $\chi_1 \propto Q_i\,\mathrm{e}^{-\beta_i^2Q_i^2/2}$ belongs to the same irreducible representation as the normal coordinate $Q_i$. These two points are the starting point for the group theoretical treatment of selection rules below.

Truncating the potential energy at the quadratic term, as done above, is called the harmonic approximation. Polyatomic molecules also show anharmonic effects: overtones, **combination bands** (simultaneous excitation of two modes), and **Fermi resonance** between levels of similar frequency; see [6.4.11 Section 11.1.6](/6.4.11#sec-11.1.6).

### 16.5.4. Example: Stretching Vibrations of a Linear Triatomic Molecule

Consider a linear $\ce{BAB}$ molecule (such as $\ce{CO2}$, with B = O and A = C) and only the displacements along the molecular axis. Let each B–A bond have force constant $k_{\mathrm{f}}$, with no interaction between the two bonds. With the atoms ordered 1 (B), 2 (A), 3 (B), the potential energy is $V = \frac12k_{\mathrm{f}}[(x_2 - x_1)^2 + (x_3 - x_2)^2]$. Diagonalizing the $3 \times 3$ mass-weighted Hessian matrix yields one translation with $k = 0$ and two normal modes:

$$
\begin{aligned}
\text{symmetric stretch:}\quad & Q_{\mathrm{s}} = \frac{1}{\sqrt2}(q_1 - q_3), & k_{\mathrm{s}} &= \frac{k_{\mathrm{f}}}{m_{\mathrm{B}}}, \\
\text{antisymmetric stretch:}\quad & Q_{\mathrm{a}} = \frac{1}{\sqrt{2m}}\big(m_{\mathrm{A}}^{1/2}q_1 - 2m_{\mathrm{B}}^{1/2}q_2 + m_{\mathrm{A}}^{1/2}q_3\big), & k_{\mathrm{a}} &= \frac{k_{\mathrm{f}}m}{m_{\mathrm{A}}m_{\mathrm{B}}},
\end{aligned}
$$
where $m = m_{\mathrm{A}} + 2m_{\mathrm{B}}$ is the total mass of the molecule. In the symmetric stretch the central atom is at rest and the end atoms move in opposite directions, so the frequency depends only on the mass of B. In the antisymmetric stretch the end atoms move in the same direction and the central atom in the opposite one, with an amplitude $2m_{\mathrm{B}}/m_{\mathrm{A}}$ times theirs, so that the center of mass stays fixed. The relative masses of the atoms determine both the shapes of the normal modes and their effective masses and frequencies.

For $\ce{CO2}$ the model gives $\omega_{\mathrm{a}}/\omega_{\mathrm{s}} = (1 + 2m_{\mathrm{O}}/m_{\mathrm{C}})^{1/2} = 1.91$, whereas the measured ratio is $2349/1333 = 1.76$ ($1333\,\mathrm{cm^{-1}}$ is the mean of the two Raman lines at $1285$ and $1388\,\mathrm{cm^{-1}}$ into which Fermi resonance splits the band). The discrepancy shows that there is an interaction force constant between the two C=O bonds; a complete force field needs cross terms in the Hessian matrix. $\ce{CO2}$ also has a pair of bending vibrations perpendicular to the molecular axis, which are degenerate and complete the $3N - 5 = 4$ vibrational modes.

![The four normal modes of $\ce{CO2}$ (arrows show the directions and relative sizes of the atomic displacements; the stretching modes are obtained numerically from the mass-weighted Hessian matrix of a linear chain). The symmetric stretch is only Raman active; the antisymmetric stretch and the two degenerate bending vibrations are only infrared active (Section 16.6)](./plots/co2-normal-modes.py)

## 16.6. Infrared and Raman Activity of Polyatomic Molecules

### 16.6.1. Selection Rules

Expand the dipole moment in the normal coordinates, $\boldsymbol{p} = \boldsymbol{p}_0 + \sum_i(\partial\boldsymbol{p}/\partial Q_i)_0Q_i + \cdots$, and keep only the first-order terms. The transition dipole moment for a transition of the $i$-th mode alone is

$$
\langle\cdots v_i'\cdots\vert\boldsymbol{p}\vert\cdots v_i\cdots\rangle = \Big(\frac{\partial\boldsymbol{p}}{\partial Q_i}\Big)_0\langle v_i'\vert Q_i\vert v_i\rangle .
$$
$Q_i$ is the coordinate of a one-dimensional harmonic oscillator and can be written as a sum of ladder operators, so $\langle v_i'\vert Q_i\vert v_i\rangle$ is nonzero only for $v_i' = v_i \pm 1$: in the harmonic approximation the specific selection rule of every normal mode is $\Delta v_i = \pm1$, with the quantum numbers of the other modes unchanged. Expanding the polarizability in the same way, $\langle v_i'\vert\boldsymbol\alpha\vert v_i\rangle\boldsymbol{E} = (\partial\boldsymbol\alpha/\partial Q_i)_0\boldsymbol{E}\langle v_i'\vert Q_i\vert v_i\rangle$, so the specific Raman selection rule is also $\Delta v_i = \pm1$.

More important is the gross selection rule: whether a normal mode can appear in the infrared or Raman spectrum.

**Definition 16.6.1 (Infrared Activity)** A normal mode that changes the dipole moment of the molecule, $(\partial\boldsymbol{p}/\partial Q_i)_0 \ne \boldsymbol{0}$, is **infrared active** and can produce infrared absorption (an electric dipole vibrational transition).

**Definition 16.6.2 (Raman Activity)** A normal mode that changes the polarizability of the molecule, $(\partial\boldsymbol\alpha/\partial Q_i)_0 \ne 0$ (at least one tensor component has a nonzero derivative), is **Raman active**.

For simple molecules infrared activity can be judged directly. For example, the symmetric stretch of $\ce{CO2}$ does not change the dipole moment (it remains zero), $(\partial\boldsymbol{p}/\partial Q_{\mathrm{s}})_0 = \boldsymbol{0}$, so it is not infrared active; the antisymmetric stretch makes the dipole moment oscillate along the molecular axis and is infrared active. Judging Raman activity by intuition is much harder: the polarizability is a tensor, and it is often not apparent whether it changes during a given vibration. Group theory supplies a systematic and concise criterion.

### 16.6.2. The Group Theoretical Criterion

To decide activity we do not need the explicit form of the normal coordinates, only the irreducible representations to which they belong. At ordinary temperatures the modes are essentially in their ground states, so we care only about the fundamental transitions $v_i = 0 \to 1$, that is, the **fundamentals**. By Section 16.5.3, the vibrational ground state belongs to the totally symmetric representation, and $\vert 1_i\rangle$ belongs to the same irreducible representation $\Gamma_i$ as $Q_i$.

- Infrared: for the three components $\langle 1_i\vert p_x\vert 0\rangle$ and so on of the transition dipole moment $\langle 1_i\vert\boldsymbol{p}\vert 0\rangle$, the integrand belongs to the representation $\Gamma_i \otimes \Gamma(p_x) \otimes A_1$. By [Theorem 11.4.4](/6.2.11#thm-11.4.4), for at least one component to be nonzero, $\Gamma_i$ must be the same irreducible representation as that of some component of the dipole moment; the components of the dipole moment transform like $x$, $y$, and $z$.
- Raman: for $\langle 1_i\vert\boldsymbol\alpha\vert 0\rangle$ to be nonzero, $\Gamma_i$ must be the same irreducible representation as that of some component of the polarizability; the components $\alpha_{xx}, \alpha_{xy}, \dots$ of the polarizability tensor transform like the quadratic functions $x^2, xy, \dots$.

This gives the criterion:

**Theorem 16.6.1** In the harmonic approximation, a necessary condition for the fundamental of a normal mode to be infrared active is that it belong to the same irreducible representation as one of $x$, $y$, or $z$; a necessary condition for it to be Raman active is that it belong to the same irreducible representation as some quadratic function ($x^2$, $y^2$, $z^2$, $xy$, $yz$, $zx$, or a combination of them).

Both pieces of information are listed on the right side of a **character table** ([6.2.10 Section 10.3.3](/6.2.10#sec-10.3.3)). The complete procedure is:

1. Taking the $3N$ displacement coordinates of all the atoms as a basis, find the characters of the reducible representation $\Gamma_{3N}$ (shortcut: $\chi_{3N}(R) =$ number of unmoved atoms $\times\ \chi_{xyz}(R)$, [6.2.11 Section 11.2.2](/6.2.11#sec-11.2.2));
2. use the **reduction formula** to decompose $\Gamma_{3N}$ into a direct sum of irreducible representations;
3. remove the irreducible representations of the translations (those of $x, y, z$) and rotations (those of $R_x, R_y, R_z$) to obtain $\Gamma_{\mathrm{vib}}$;
4. check each mode against the character table for infrared and Raman activity.

Information on polarization comes with it: a mode belonging to the same representation as $z$ can be excited only by light polarized along $z$.

### 16.6.3. Examples

**Example 16.6.1** $\ce{H2O}$ ($C_{2\mathrm{v}}$, with the molecule in the $xz$ plane). [Example 11.2.4](/6.2.11#ex-11.2.4) found $\Gamma_{\mathrm{vib}} = 2A_1 + B_1$: the symmetric stretch $\nu_1$ ($a_1$, $3657\,\mathrm{cm^{-1}}$), the bend $\nu_2$ ($a_1$, $1595\,\mathrm{cm^{-1}}$), and the asymmetric stretch $\nu_3$ ($b_1$, $3756\,\mathrm{cm^{-1}}$). In $C_{2\mathrm{v}}$, $z$ belongs to $A_1$ and $x$ to $B_1$, so all three modes are infrared active, the $a_1$ modes being excited by $z$-polarized light and the $b_1$ mode by $x$-polarized light. All four irreducible representations of $C_{2\mathrm{v}}$ have corresponding quadratic functions ($A_1$: $x^2, y^2, z^2$; $A_2$: $xy$; $B_1$: $xz$; $B_2$: $yz$), so all three modes are also Raman active.

**Example 16.6.2** $\ce{CO2}$ ($D_{\infty\mathrm{h}}$). The four vibrational modes are $\Gamma_{\mathrm{vib}} = \Sigma_{\mathrm{g}}^+ + \Sigma_{\mathrm{u}}^+ + \Pi_{\mathrm{u}}$. The symmetric stretch is symmetric under all operations and belongs to $\sigma_{\mathrm{g}}^+$; the antisymmetric stretch changes sign under inversion and is unchanged by mirror planes containing the axis, so it belongs to $\sigma_{\mathrm{u}}^+$; the two bending vibrations lie in the $xz$ and $yz$ planes and form the two-dimensional $\pi_{\mathrm{u}}$. In $D_{\infty\mathrm{h}}$, $z$ belongs to $\Sigma_{\mathrm{u}}^+$ and $(x, y)$ to $\Pi_{\mathrm{u}}$, while the quadratic functions $x^2 + y^2$ and $z^2$ belong to $\Sigma_{\mathrm{g}}^+$, $(xz, yz)$ to $\Pi_{\mathrm{g}}$, and $(x^2 - y^2, xy)$ to $\Delta_{\mathrm{g}}$. Hence $\sigma_{\mathrm{u}}^+$ ($2349\,\mathrm{cm^{-1}}$, $z$ polarized) and $\pi_{\mathrm{u}}$ ($667\,\mathrm{cm^{-1}}$, $x, y$ polarized) are infrared active but not Raman active, and $\sigma_{\mathrm{g}}^+$ is only Raman active. This agrees with intuition: both bending vibrations make the dipole moment oscillate perpendicular to the molecular axis.

**Example 16.6.3** $\ce{CH4}$ ($T_{\mathrm{d}}$). The displacements of the five atoms give

| $T_{\mathrm{d}}$ | $E$ | $8C_3$ | $3C_2$ | $6S_4$ | $6\sigma_{\mathrm{d}}$ |
|---|---|---|---|---|---|
| Unmoved atoms | $5$ | $2$ | $1$ | $1$ | $3$ |
| $\chi_{xyz}$ | $3$ | $0$ | $-1$ | $-1$ | $1$ |
| $\Gamma_{3N}$ | $15$ | $0$ | $-1$ | $-1$ | $3$ |

The character for $C_3$ is zero: $C_3$ turns $x, y, z$ into linear combinations of one another, and the sum of the diagonal elements is $1 + 2\cos 120^\circ = 0$ (as for the p orbitals of the N atom of $\ce{NH3}$ in [Example 11.2.2](/6.2.11#ex-11.2.2)). Reduction ($h = 24$) gives $a_{A_1} = \frac{1}{24}(15 - 3 - 6 + 18) = 1$, $a_{A_2} = 0$, $a_E = \frac{1}{24}(30 - 6) = 1$, $a_{T_1} = \frac{1}{24}(45 + 3 - 6 - 18) = 1$, and $a_{T_2} = \frac{1}{24}(45 + 3 + 6 + 18) = 3$, that is,

$$
\Gamma_{3N} = A_1 + E + T_1 + 3T_2 .
$$
Removing the translations $T_2$ and the rotations $T_1$ leaves $\Gamma_{\mathrm{vib}} = A_1 + E + 2T_2$, of dimension $1 + 2 + 6 = 9 = 3N - 6$. In $T_{\mathrm{d}}$, $(x, y, z)$ belongs to $T_2$; the quadratic function $x^2 + y^2 + z^2$ belongs to $A_1$, $(2z^2 - x^2 - y^2, x^2 - y^2)$ to $E$, and $(xy, yz, zx)$ to $T_2$. Hence only the two $t_2$ modes are infrared active ($3019$ and $1306\,\mathrm{cm^{-1}}$), while four modes ($a_1$ at $2917$, $e$ at $1534$, and the two $t_2$) are Raman active.

:::

### 16.6.4. The Rule of Mutual Exclusion

All three modes of $\ce{H2O}$ are both infrared and Raman active, whereas in $\ce{CO2}$ no infrared-active mode is Raman active and vice versa. The latter is a general law:

**Definition 16.6.3 (Rule of Mutual Exclusion)** In a molecule with a center of inversion, no normal mode can be both infrared active and Raman active. This law is called the **rule of mutual exclusion**.

**Proof** When a molecule has a **center of inversion**, every irreducible representation of its point group is either symmetric (g) or antisymmetric (u) under inversion. $x, y, z$ change sign under inversion and belong to u representations; quadratic functions are invariant and belong to g representations. By Theorem 16.6.1, an infrared-active mode must be u and a Raman-active mode g, and no mode can be both. $\square$

The rule restricts only molecules with a center of inversion; modes of molecules without one ($\ce{H2O}$, $\ce{CH4}$) can have both kinds of activity. A molecule with a center of inversion may also have modes with neither (such as the $a_{\mathrm{u}}$ twisting vibration of ethylene). Checking whether infrared and Raman spectra share bands of the same frequency is a simple way to decide whether a molecule has a center of inversion.

## 16.7. Characteristic Bands in Infrared Spectra

A complete normal mode analysis of a complex molecule, especially one of low symmetry, is very laborious. Experiment shows that the same group or chemical bond appears at the same or a similar position in the infrared spectra of different molecules, so these bands can be used to identify local structure. Like molecular orbitals, normal modes in principle involve the motion of all the atoms and are "delocalized". But when the stretching frequency of one bond differs greatly from those of the other motions (as for $\ce{X-H}$ bonds, where H is very light, or $\ce{C=O}$ and $\ce{C#N}$, where the force constant is large), the corresponding normal mode is almost purely the stretching of that bond and can be regarded as a localized approximation to a normal mode. A strong absorption band representing a given bond or group is called its characteristic band, and its position is the **group frequency**.

| Region | Wavenumber / $\mathrm{cm^{-1}}$ | Group | Type of vibration |
|---|---|---|---|
| $\ce{X-H}$ stretching region ($3700$–$2500$) | $3650$–$2500$ | $\ce{O-H}$ (from free to strongly hydrogen bonded, carboxylic acids) | stretch |
| | $3500$–$3300$ | $\ce{N-H}$ | stretch |
| | $3300$–$2800$ | $\ce{C-H}$ | stretch |
| Triple bond and cumulated double bond region ($2500$–$2000$) | $2300$–$2100$ | $\ce{C#C}$, $\ce{C#N}$ | stretch |
| | $2250$–$1950$ | $\ce{C=C=C}$, $\ce{N=C=O}$, etc. | stretch |
| Double bond region ($2000$–$1450$) | $1900$–$1630$ | $\ce{C=O}$, $\ce{C=N}$ | stretch |
| | $1680$–$1450$ | $\ce{C=C}$ (alkenes, aromatic rings) | stretch |
| Fingerprint region ($1500$–$600$) | $1500$–$1300$ | $\mathrm{C(sp^3)}$–H | bend |
| | $1300$–$1000$ | $\ce{C-O}$, $\ce{C-N}$ | stretch |
| | $1000$–$600$ | $\mathrm{C(sp^2)}$–H | out-of-plane bend |

The bands on the high-wavenumber side are sparse and easy to recognize, and this is called the functional group region. Below $1500\,\mathrm{cm^{-1}}$ lie mainly **bending vibrations** and single bond stretching vibrations, which couple strongly with one another; the bands are dense and very sensitive to small changes in the molecular skeleton and environment. This is the **fingerprint region**: if the fingerprint regions of two compounds agree completely, they are almost certainly the same substance. For the factors affecting characteristic frequencies and the interpretation of spectra see [6.4.11 Section 11.2](/6.4.11#sec-11.2).

## Summary

- Diatomic molecules: in the harmonic approximation $E_v = (v + \frac12)\hbar\omega$ with $\omega = (k_{\mathrm{f}}/\mu)^{1/2}$; the Morse potential (Definition 16.1.1) gives $E_v = (v + \frac12)\hbar\omega - (v + \frac12)^2\hbar\omega x_{\mathrm{e}}$, with converging levels and finitely many bound states; $hc\tilde D_0 = hc\tilde D_{\mathrm{e}} - E_0$.
- Selection rules:

  | | Infrared absorption | Vibrational Raman |
  |---|---|---|
  | Determining quantity | $\langle v'\vert\boldsymbol{p}\vert v\rangle$ | $\langle v'\vert\boldsymbol\alpha\vert v\rangle\boldsymbol{E}$ |
  | Gross selection rule | $(\partial\boldsymbol{p}/\partial Q)_0 \ne \boldsymbol{0}$ (Definition 16.6.1) | $(\partial\boldsymbol\alpha/\partial Q)_0 \ne 0$ (Definition 16.6.2) |
  | Diatomic molecules | heteronuclear only | all |
  | Specific selection rule | $\Delta v = \pm1$ | $\Delta v = \pm1$ |
  | Group theoretical criterion (Theorem 16.6.1) | same representation as $x, y, z$ | same representation as a quadratic function |

- Electrical and mechanical anharmonicity (Definition 16.2.1) produce overtones with $\Delta v = \pm2, \dots$.
- Rotation–vibration spectra: $\Delta J = \pm1$, with the R branch at $\tilde\nu_0 + 2\tilde B(J + 1)$, the P branch at $\tilde\nu_0 - 2\tilde BJ$, and no line at the band origin; $\tilde B_1 < \tilde B_0$ makes the R branch crowd together; combination differences give $\tilde B_0$ and $\tilde B_1$ separately.
- Polyatomic molecules: $3N - 6$ (linear: $3N - 5$) vibrational degrees of freedom; normal coordinates (Definition 16.5.1) are the eigenvectors of the mass-weighted Hessian matrix and separate the vibrations into independent oscillators, $E = \sum_i(v_i + \frac12)\hbar\omega_i$; the zero-point energy cannot be neglected; the vibrational ground state is totally symmetric, and $\vert 1_i\rangle$ belongs to the same irreducible representation as $Q_i$.
- Typical results: $\ce{H2O}$, $2A_1 + B_1$, all infrared and Raman active; $\ce{CO2}$, $\Sigma_{\mathrm{g}}^+$ (R) $+ \Sigma_{\mathrm{u}}^+ + \Pi_{\mathrm{u}}$ (IR); $\ce{CH4}$, $A_1 + E + 2T_2$, two IR and four Raman bands. Rule of mutual exclusion (Definition 16.6.3): in a molecule with a center of inversion, no mode is both infrared and Raman active.
- Group frequencies and the fingerprint region approximate normal modes by localized bond vibrations and serve to identify functional groups.

## Questions

1. $\ce{AuAg2}$ is a bent triatomic molecule ($C_{2\mathrm{v}}$, with Au at the apex and the molecule in the $xz$ plane). Find the irreducible representations of its vibrational modes and determine the infrared and Raman activity of each.

   **Answer** The characters of $\Gamma_{3N}$ are: $E$: $9$; $C_2$: only Au is unmoved, $1 \times (-1) = -1$; $\sigma_{\mathrm{v}}(xz)$: all three atoms are unmoved, $3 \times 1 = 3$; $\sigma_{\mathrm{v}}'(yz)$: only Au is unmoved, $1$. Reduction gives $a_{A_1} = \frac14(9 - 1 + 3 + 1) = 3$, $a_{A_2} = \frac14(9 - 1 - 3 - 1) = 1$, $a_{B_1} = \frac14(9 + 1 + 3 - 1) = 3$, and $a_{B_2} = \frac14(9 + 1 - 3 + 1) = 2$. Removing the translations $A_1 + B_1 + B_2$ and rotations $A_2 + B_1 + B_2$ leaves $\Gamma_{\mathrm{vib}} = 2A_1 + B_1$, the same as for $\ce{H2O}$. All three modes (two $a_1$ and one $b_1$) are both infrared and Raman active.

2. Which of $\ce{SF6}$ ($O_{\mathrm{h}}$) and planar $\ce{BF3}$ ($D_{3\mathrm{h}}$) necessarily has vibrational spectra obeying the rule of mutual exclusion? It is given that $\Gamma_{\mathrm{vib}} = A_1' + A_2'' + 2E'$ for $\ce{BF3}$, and that in $D_{3\mathrm{h}}$, $(x, y)$ belongs to $E'$, $z$ to $A_2''$, the quadratic functions $x^2 + y^2$ and $z^2$ to $A_1'$, and $(x^2 - y^2, xy)$ to $E'$. What are the activities of the modes of $\ce{BF3}$?

   **Answer** $\ce{SF6}$ has a center of inversion and obeys the rule of mutual exclusion; $\ce{BF3}$ has none ($D_{3\mathrm{h}}$ does not contain $i$) and is not restricted. In $\ce{BF3}$, $a_1'$ (symmetric stretch) is only Raman active; $a_2''$ (out-of-plane bend) is only infrared active ($z$ polarized); the two $e'$ modes (asymmetric stretch and in-plane bend) are both infrared and Raman active. The two $e'$ bands of $\ce{BF3}$ therefore appear in both spectra, which shows that it has no center of inversion.

3. Use ladder operators to show that in the harmonic approximation $\langle v'\vert x^2\vert v\rangle$ is nonzero only for $v' = v, v \pm 2$, and explain why electrical anharmonicity first produces overtones with $\Delta v = \pm2$.

   **Answer** $x^2 = \frac{\hbar}{2\mu\omega}(\hat a + \hat a^\dagger)^2 = \frac{\hbar}{2\mu\omega}(\hat a^2 + \hat a^{\dagger2} + \hat a\hat a^\dagger + \hat a^\dagger\hat a)$. $\hat a^2$ takes $\vert v\rangle$ to $\vert v - 2\rangle$, $\hat a^{\dagger2}$ takes it to $\vert v + 2\rangle$, and $\hat a\hat a^\dagger$ and $\hat a^\dagger\hat a$ leave $v$ unchanged, so only the matrix elements with $v' = v, v \pm 2$ are nonzero. The second-order term $\frac12(\mathrm{d}^2\boldsymbol{p}/\mathrm{d}x^2)_0x^2$ of the dipole moment expansion therefore gives transition dipole moments for $\Delta v = \pm2$ ($\Delta v = 0$ is not a transition). They are smaller than the first-order term by one power of $x$, so the first overtone is much weaker than the fundamental; the $x^3$ term gives $\Delta v = \pm3$, weaker still.

4. In the rotation–vibration spectrum of $\ce{HCl}$, R(0) is at $2906.25\,\mathrm{cm^{-1}}$, R(1) at $2925.90\,\mathrm{cm^{-1}}$, P(1) at $2865.10\,\mathrm{cm^{-1}}$, and P(2) at $2843.62\,\mathrm{cm^{-1}}$. Find $\tilde B_0$ and $\tilde B_1$ by combination differences.

   **Answer** Lower level: $\tilde\nu_{\mathrm{R}}(0) - \tilde\nu_{\mathrm{P}}(2) = 4\tilde B_0 \times \frac32 = 6\tilde B_0 = 62.63\,\mathrm{cm^{-1}}$, so $\tilde B_0 = 10.44\,\mathrm{cm^{-1}}$. Upper level: $\tilde\nu_{\mathrm{R}}(1) - \tilde\nu_{\mathrm{P}}(1) = 4\tilde B_1 \times \frac32 = 6\tilde B_1 = 60.80\,\mathrm{cm^{-1}}$, so $\tilde B_1 = 10.13\,\mathrm{cm^{-1}}$. $\tilde B_1 < \tilde B_0$: vibrational excitation increases the mean bond length.
