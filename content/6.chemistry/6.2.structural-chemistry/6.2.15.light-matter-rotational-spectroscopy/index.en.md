---
title: Light–Matter Interaction and Rotational Spectroscopy
description: The hierarchy of molecular spectra and the spectral regions; quantum expressions for the Einstein coefficients, spontaneous emission and linewidths, and the Beer–Lambert law from the Einstein coefficients; gross and specific selection rules; the classical picture of Rayleigh and Raman scattering; rotational spectra of the rigid rotor, line intensities, centrifugal distortion, polyatomic rotors, rotational Raman spectra, and nuclear spin statistics.
source_hash: a0df2f000025
---

**Molecular spectra** are the most important experimental means of determining molecular structure. After light (electromagnetic radiation of any kind) interacts with molecules, we plot the intensity of the light they absorb, emit, or scatter against frequency: the positions of the lines give energy level differences, and their intensities and widths give transition probabilities and state lifetimes. This chapter is the first of three on molecular spectroscopy. It first sets up the framework common to all spectra: the three processes of absorption, emission, and scattering and their rates (the Einstein coefficients), what determines line intensities, and the two levels of selection rules. It then discusses the transitions of lowest energy, the rotational spectra of molecules. The quantum mechanical tools come from earlier chapters: the energy levels of the **rigid rotor** ([6.2.2](/6.2.2#sec-2.5)), and time-dependent perturbation theory and the **transition dipole moment** ([6.2.3](/6.2.3#sec-3.2)). [5.5.5](/5.5.5#sec-5.2) introduces the Einstein coefficients from the point of view of lasers, and [5.5.5 Section 5.3.2](/5.5.5#sec-5.3.2) gives a first look at rotational spectra; this chapter adds the quantum mechanical derivations. Vibrational and electronic spectroscopy are treated in [6.2.16](/6.2.16) and [6.2.17](/6.2.17).

## 15.1. An Overview of Molecular Spectra

Leaving aside the internal degrees of freedom of the nuclei, the internal motion of a molecule consists of electronic motion, nuclear vibration, and overall rotation. In the **Born–Oppenheimer approximation**, neglecting the coupling among the three, the energy of a molecule is a sum of three parts:

$$
E = E_{\mathrm{e}} + E_{\mathrm{v}} + E_{\mathrm{r}} .
$$
When a molecule makes a transition between the levels $E'$ and $E''$ (the spectroscopic convention is that $'$ denotes the upper level and $''$ the lower one), the corresponding wavenumber $\tilde\nu = 1/\lambda$ also separates into three parts:

$$
\tilde\nu = \frac{E' - E''}{hc} = \frac{E_{\mathrm{e}}' - E_{\mathrm{e}}''}{hc} + \frac{E_{\mathrm{v}}' - E_{\mathrm{v}}''}{hc} + \frac{E_{\mathrm{r}}' - E_{\mathrm{r}}''}{hc} .
$$
The level spacings of the three kinds of motion differ greatly. In general

$$
\Delta E_{\mathrm{r}} \ll \Delta E_{\mathrm{v}} \ll \Delta E_{\mathrm{e}},
$$
decreasing roughly in the ratio $1 : (m_{\mathrm{e}}/M)^{1/2} : m_{\mathrm{e}}/M$ ($M$ is a nuclear mass; [5.5.5 Section 5.3.1](/5.5.5#sec-5.3.1)). This gives molecular spectra their hierarchical structure:

- transitions that change only the rotational state give pure rotational spectra, which lie in the microwave and far-infrared regions and consist of discrete lines;
- vibrational transitions are always accompanied by rotational transitions, so that in a vibrational (infrared) spectrum each vibrational transition spreads into a group of rotational lines and appears as a band;
- electronic transitions are accompanied by both vibrational and rotational transitions, so electronic (ultraviolet–visible) spectra are the most complex, usually consisting of a band system made up of several vibrational bands.

We therefore take up the spectra in order of increasing transition energy: rotational spectra (Section 15.5 of this chapter), then vibrational and electronic spectra. Before that, we discuss the general laws of the interaction between light and matter, which apply to all three.

## 15.2. Absorption and Emission

### 15.2.1. The Einstein Coefficients

Bohr's frequency condition states that when matter makes a transition between the levels $\mathrm{i}$ and $\mathrm{f}$ ($E_{\mathrm{f}} > E_{\mathrm{i}}$), it exchanges energy by absorbing or emitting a photon of frequency $\nu_{\mathrm{fi}}$:

$$
h\nu_{\mathrm{fi}} = E_{\mathrm{f}} - E_{\mathrm{i}} .
$$
This explains where the lines are, but says nothing about how fast the transitions occur. In 1917 Einstein described three processes in spectroscopy with three coefficients: **stimulated absorption**, **stimulated emission**, and **spontaneous emission** ([5.5.5 Section 5.2.1](/5.5.5#sec-5.2.1)). The rate of each process is proportional to one of the **Einstein coefficients**.

Consider a single molecule in state $\mathrm{i}$. The probability per unit time that it makes a transition to $\mathrm{f}$ is the transition rate $W_{\mathrm{f}\leftarrow\mathrm{i}}$. It is proportional to the spectral energy density $u_\nu$ of the radiation field at the transition frequency ($u_\nu\,\mathrm{d}\nu$ is the electromagnetic energy density in the frequency range from $\nu$ to $\nu + \mathrm{d}\nu$, with units $\mathrm{J\,m^{-3}\,Hz^{-1}}$):

$$
W_{\mathrm{f}\leftarrow\mathrm{i}} = B_{\mathrm{f}\leftarrow\mathrm{i}}\,u_\nu(\nu_{\mathrm{fi}}),
$$
where $B_{\mathrm{f}\leftarrow\mathrm{i}}$ is the coefficient of stimulated absorption. It can be calculated from **Fermi's golden rule** ([Theorem 3.2.1](/6.2.3#thm-3.2.1)). For randomly oriented molecules, the transition rate induced by a monochromatic field $\boldsymbol{E}_0\cos\omega t$ is

$$
W = \frac{\pi}{6\hbar^2}\,\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2E_0^2\,\delta(\omega - \omega_{\mathrm{fi}}),
$$
where $\boldsymbol{p}_{\mathrm{fi}} = \langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ is the transition dipole moment ($\boldsymbol{p}$ is the **electric dipole moment** operator of the molecule, often written $\boldsymbol\mu$ in the chemical literature). The time-averaged energy density of a monochromatic wave is $\varepsilon_0E_0^2/2$ (the electric and magnetic fields contribute half each). We regard continuous radiation as a sum of many monochromatic components, so that $E_0^2 \to (2/\varepsilon_0)\,u_\omega\,\mathrm{d}\omega$, integrate over $\omega$ to remove the $\delta$ function, and use $u_\omega\,\mathrm{d}\omega = u_\nu\,\mathrm{d}\nu$, which gives $u_\omega = u_\nu/2\pi$. Hence

$$
W_{\mathrm{f}\leftarrow\mathrm{i}} = \frac{\pi\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2}{3\varepsilon_0\hbar^2}\,u_\omega(\omega_{\mathrm{fi}}) = \frac{\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2}{6\varepsilon_0\hbar^2}\,u_\nu(\nu_{\mathrm{fi}}) .
$$

The same interaction also drives a molecule in state $\mathrm{f}$ back to $\mathrm{i}$ in the radiation field, at the rate $W_{\mathrm{f}\to\mathrm{i}} = B_{\mathrm{f}\to\mathrm{i}}\,u_\nu$: this is stimulated emission. The dipole moment operator is Hermitian, so $\lvert\boldsymbol{p}_{\mathrm{if}}\rvert = \lvert\boldsymbol{p}_{\mathrm{fi}}\rvert$ and therefore $B_{\mathrm{f}\to\mathrm{i}} = B_{\mathrm{f}\leftarrow\mathrm{i}}$.

With only these two processes, however, matter and radiation could never reach thermal equilibrium. At equilibrium $N_{\mathrm{i}}W_{\mathrm{f}\leftarrow\mathrm{i}} = N_{\mathrm{f}}W_{\mathrm{f}\to\mathrm{i}}$, and if the two rates were equal we would have $N_{\mathrm{i}} = N_{\mathrm{f}}$, contradicting the **Boltzmann distribution** $N_{\mathrm{f}}/N_{\mathrm{i}} = \mathrm{e}^{-h\nu_{\mathrm{fi}}/k_{\mathrm{B}}T}$. Einstein therefore proposed a further kind of emission that is independent of the radiation field, spontaneous emission, with rate $A_{\mathrm{f}\to\mathrm{i}}$. The total emission rate is $A_{\mathrm{f}\to\mathrm{i}} + B_{\mathrm{f}\to\mathrm{i}}u_\nu$. Comparing the equilibrium condition with **Planck's law** (for the derivation see [Theorem 5.2.1 of 5.5.5](/5.5.5#thm-5.2.1)) gives the following result.

**Theorem 15.2.1 (Einstein Coefficients)** For two nondegenerate levels,

$$
B_{\mathrm{f}\leftarrow\mathrm{i}} = B_{\mathrm{f}\to\mathrm{i}} = \frac{\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2}{6\varepsilon_0\hbar^2},\qquad A_{\mathrm{f}\to\mathrm{i}} = \frac{8\pi h\nu_{\mathrm{fi}}^3}{c^3}\,B_{\mathrm{f}\to\mathrm{i}} = \frac{8\pi^2\nu_{\mathrm{fi}}^3}{3\varepsilon_0\hbar c^3}\,\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2 .
\tag{15.1}
$$

All three coefficients are determined by the same transition dipole moment: once $\boldsymbol{p}_{\mathrm{fi}}$ is known, all the rates of absorption and emission can be calculated.

### 15.2.2. Spontaneous Emission and Linewidths

The semiclassical theory treats light as a classical electromagnetic field, in which spontaneous emission does not exist; Einstein "added" it by a thermodynamic argument. In quantum electrodynamics the electromagnetic field is quantized too, and even with no photons present it still has zero-point fluctuations. These fluctuations perturb an excited state and cause it to drop to a lower level. They cannot cause "spontaneous absorption": a field without photons has no energy to give, since that would violate energy conservation. Equation (15.1) has several important consequences:

- The photon produced by stimulated emission has the same frequency, phase, and direction as the incident photon. This is the physical basis of the **laser** ([5.5.5 Section 5.2.3](/5.5.5#sec-5.2.3)).
- $A \propto \nu^3$: the higher the frequency, the more important spontaneous emission. Take $\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert = 1\,\mathrm{D}$ ($3.336\times10^{-30}\,\mathrm{C\,m}$). An electronic transition in the visible ($500\,\mathrm{nm}$) then has $A \approx 2.5\times10^6\,\mathrm{s^{-1}}$ and a lifetime of about $0.4\,\mu\mathrm{s}$, whereas a rotational transition with the same dipole moment in the microwave region ($\lambda = 1\,\mathrm{cm}$) has $A \approx 3\times10^{-7}\,\mathrm{s^{-1}}$, so that spontaneous emission can be neglected. This is also why X-ray lasers are hard to build: highly excited states lose energy mainly by spontaneous emission, and the population inversion needed for stimulated emission is difficult to sustain.
- Spontaneous emission gives an excited state a finite lifetime $\tau$. By the energy–time uncertainty relation ([6.2.1 Section 1.3.8](/6.2.1#sec-1.3.8)), the level has a width $\delta E \approx \hbar/\tau$, so an absorption spectrum contains no infinitely sharp lines, only absorption peaks with a certain **spectral linewidth**. In wavenumbers,

  $$
  \delta\tilde\nu \approx \frac{1}{2\pi c\tau} = \frac{5.3\,\mathrm{cm^{-1}}}{\tau/\mathrm{ps}} .
  $$
  A width determined by the lifetime is called lifetime broadening; spontaneous emission sets its lower limit (the natural linewidth). Collisions between molecules shorten the lifetime and broaden the lines further.

### 15.2.3. The Beer–Lambert Law from the Einstein Coefficients

Consider light passing through a layer of absorbing material. Let $N_0$ and $N_1$ be the numbers of molecules per unit volume in the lower and upper levels. Neglecting spontaneous emission (it goes in all directions and contributes negligibly to the incident beam), the net rate of photon absorption per unit volume is

$$
-\frac{\mathrm{d}n}{\mathrm{d}t} = N_0W_{1\leftarrow0} - N_1W_{1\to0} = (N_0 - N_1)\,B\,u_\nu .
$$
The net absorption is proportional to the population difference between the two levels. At thermal equilibrium $N_1/N_0 = \mathrm{e}^{-h\nu/k_{\mathrm{B}}T}$. For electronic transitions and most vibrational transitions, $h\nu \gg k_{\mathrm{B}}T$ at ordinary temperatures and $N_1 \ll N_0$, so that $-\mathrm{d}n/\mathrm{d}t \approx NBu_\nu$, where $N$ is the total number of molecules per unit volume. (If $N_1 > N_0$, a **population inversion**, light is amplified in the medium: this is the gain medium of a laser.)

For a beam at normal incidence, the photon flux per unit area is $F = cn$, and the energy density is related to it by $u_\nu \propto h\nu\,n$. As the light travels a distance $\mathrm{d}x = c\,\mathrm{d}t$,

$$
\frac{\mathrm{d}F}{F} = -\frac{Bh\nu}{c}\,N\,\mathrm{d}x = -\sigma N\,\mathrm{d}x,\qquad \sigma = \frac{Bh\nu}{c},
$$
where $\sigma$ is the absorption cross section (with the dimensions of area; here it is the value integrated over the whole line, to be multiplied by a normalized line shape function when the line has a finite width). Integrating over the path length $L$ gives

$$
\ln\frac{F_0}{F} = \sigma NL .
$$
The intensity is $I \propto F$ and the number density is $N = N_{\mathrm{A}}c_{\mathrm{B}}$ ($c_{\mathrm{B}}$ is the concentration of the absorbing species). Changing to common logarithms,

$$
\lg\frac{I_0}{I} = \varepsilon c_{\mathrm{B}}L,\qquad \varepsilon = \frac{N_{\mathrm{A}}\sigma}{\ln 10} .
$$
This is the **Beer–Lambert law**, and $\varepsilon$ is the **molar absorption coefficient**. It is the fundamental law of light absorption, valid for all absorbing substances and all regions of the electromagnetic spectrum, and the quantitative basis of spectrophotometry (for applications and deviations see [6.4.9 Section 9.3](/6.4.9#sec-9.3)). The derivation shows that $\varepsilon \propto B \propto \lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$: the strength of absorption is ultimately determined by the transition dipole moment.

### 15.2.4. Line Intensities, Widths, and Selection Rules

The discussion above yields laws common to all kinds of spectra:

| Property of a line | Determined by |
|---|---|
| Position | energy level difference $\Delta E = h\nu$ |
| Intensity | transition dipole moment $\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$; populations of the initial and final states (Boltzmann distribution) |
| Width | lifetimes of the states |

Collisions between molecules affect the last two at once: they change the populations of the states, and hence the intensities, and they shorten the lifetimes, and hence increase the widths.

A transition whose transition dipole moment vanishes does not appear, so the first task is to decide whether $\boldsymbol{p}_{\mathrm{fi}}$ is zero; this is the business of **selection rules**. Spectroscopy distinguishes two levels of selection rules:

**Definition 15.2.1** The property that a molecule must possess in order to show a spectrum of a given kind (rotational, vibrational, electronic, and so on) is the **gross selection rule** for that kind of transition; the changes of quantum numbers allowed within that kind of transition are the **specific selection rules**.

For example, the gross selection rule for rotational spectra is that the molecule have a permanent dipole moment, and the specific selection rule is $\Delta J = \pm1$ (Section 15.5.2). For absorption and emission, both kinds of rules are determined by $\boldsymbol{p}_{\mathrm{fi}}$. There is another kind of light–matter interaction whose selection rules are determined by the **polarizability** of the molecule: Raman scattering.

## 15.3. Raman Scattering

### 15.3.1. Rayleigh and Raman Scattering

When light enters matter, besides being absorbed and transmitted, a small part of it is sent off in all directions; this is light scattering. There are two kinds:

- Elastic scattering: the photon and the molecule exchange no energy, only the direction changes, and the scattered light has the frequency of the incident light. This is **Rayleigh scattering**, whose intensity is inversely proportional to the fourth power of the wavelength ($I_{\mathrm{s}} \propto \lambda^{-4}$); it is why the sky is blue ([5.4.3](/5.4.3#sec-3.4.2)).
- Inelastic scattering: the photon and the molecule exchange energy, and the frequency of the scattered light changes.

**Definition 15.3.1 (Raman Scattering)** Inelastic scattering in which an incident photon causes a molecule to make a transition between two levels, so that the frequency of the scattered light is lower or higher than that of the incident light by $\Delta E/h$ ($\Delta E$ is the energy level difference of the molecule), is called **Raman scattering**. A photon that gives energy to the molecule (which goes to a higher level) leaves with a lower frequency and produces a **Stokes line**; a photon that gains energy from a molecule in a higher level leaves with a higher frequency and produces an anti-Stokes line.

Raman and Krishnan discovered Raman scattering in 1928 in the light scattered by liquids, including benzene. It is very weak: Raman lines are two or three orders of magnitude weaker than the Rayleigh line, which is itself weak. In contrast to absorption, the incident frequency $\nu_0$ in Raman scattering can be chosen at will (usually a visible or near-infrared laser), and the molecular information is carried by the frequency shift $\Delta\nu = \Delta E/h$; absorption requires $\nu = \Delta E/h$.

![Processes in the interaction of light with molecules (i and f are two molecular levels): the rates of stimulated absorption and stimulated emission are proportional to $B\,u_\nu$, and the rate of spontaneous emission is $A$; Rayleigh and Raman scattering proceed through an extremely short-lived virtual state (not an eigenstate of the molecule). The Stokes line has frequency $\nu_0 - \nu_{\mathrm{fi}}$ and the anti-Stokes line $\nu_0 + \nu_{\mathrm{fi}}$; the latter requires the molecule to start in the upper level](./plots/light-matter-processes.py)

### 15.3.2. The Classical Picture and the Gross Selection Rule

The electric field $\boldsymbol{E}(t)$ of light distorts the electron cloud of a molecule and produces an induced dipole moment

$$
\boldsymbol{p}_{\mathrm{ind}} = \boldsymbol\alpha\boldsymbol{E},
$$
where $\boldsymbol\alpha$ is the polarizability of the molecule, in general a second-rank tensor (the induced dipole need not be parallel to the field). The oscillating induced dipole radiates in all directions, and this is the scattered light. For the moment treat $\boldsymbol\alpha$, $\boldsymbol{p}$, and $\boldsymbol{E}$ as scalars. Let the incident light be $E(t) = E_0\cos\omega t$, and let the rotation or vibration of the molecule make the polarizability vary about its mean value $\alpha_0$ with frequency $\omega_{\mathrm{int}}$, $\alpha(t) = \alpha_0 + \Delta\alpha\cos\omega_{\mathrm{int}}t$. Then

$$
p_{\mathrm{ind}}(t) = \alpha_0E_0\cos\omega t + \frac12\Delta\alpha E_0\big[\cos(\omega - \omega_{\mathrm{int}})t + \cos(\omega + \omega_{\mathrm{int}})t\big] .
$$
The first term has the frequency of the incident light and gives Rayleigh scattering; the other two give the Stokes line at $\omega - \omega_{\mathrm{int}}$ and the anti-Stokes line at $\omega + \omega_{\mathrm{int}}$, which appear only if $\Delta\alpha \ne 0$. This yields the gross selection rules of Raman spectroscopy:

- A rotational Raman spectrum requires an anisotropic polarizability: the orientation of the molecule relative to the field changes as it rotates, and the induced dipole changes with rotation only if the polarizability depends on direction.
- A vibrational Raman spectrum requires the polarizability to change during the vibration ([6.2.16](/6.2.16#sec-16.3)).

This is a classical derivation. The specific selection rules require the matrix elements $\langle\mathrm{f}\vert\boldsymbol\alpha\vert\mathrm{i}\rangle\cdot\boldsymbol{E}$ of the polarizability between two states. Nor can classical theory explain why Stokes lines are stronger than anti-Stokes lines, which follows from the Boltzmann populations of the levels ([6.4.11 Section 11.5.1](/6.4.11#sec-11.5.1)).

## 15.4. Spectral Regions

Line positions in spectroscopy are commonly expressed as wavenumbers $\tilde\nu$ (in $\mathrm{cm^{-1}}$). Useful conversions are that $1\,\mathrm{eV}$ corresponds to $8065.5\,\mathrm{cm^{-1}}$ and $1\,\mathrm{cm^{-1}}$ to $29.98\,\mathrm{GHz}$; at room temperature ($298\,\mathrm{K}$), $k_{\mathrm{B}}T/hc \approx 207\,\mathrm{cm^{-1}}$. The regions of molecular spectroscopy are as follows:

| Region | Wavelength $\lambda$ | Wavenumber $\tilde\nu/\mathrm{cm^{-1}}$ | Energy $E/\mathrm{eV}$ | Main transitions |
|---|---|---|---|---|
| Microwave | $30\,\mathrm{cm}$–$1\,\mathrm{mm}$ | $0.033$–$10$ | $4\times10^{-6}$–$1.2\times10^{-3}$ | rotational |
| Far infrared | $500$–$25\,\mu\mathrm{m}$ | $20$–$400$ | $2.5\times10^{-3}$–$0.05$ | rotational, low-frequency vibrational |
| Mid infrared | $25$–$2.5\,\mu\mathrm{m}$ | $400$–$4000$ | $0.05$–$0.5$ | vibrational (fundamentals) |
| Near infrared | $2.5$–$1.0\,\mu\mathrm{m}$ | $4000$–$10^4$ | $0.5$–$1.24$ | vibrational overtones and combinations |
| Visible | $800$–$400\,\mathrm{nm}$ | $1.25\times10^4$–$2.5\times10^4$ | $1.55$–$3.1$ | valence electrons |
| Near ultraviolet | $400$–$200\,\mathrm{nm}$ | $2.5\times10^4$–$5\times10^4$ | $3.1$–$6.2$ | valence electrons |
| Far ultraviolet | $200$–$100\,\mathrm{nm}$ | $5\times10^4$–$10^5$ | $6.2$–$12.4$ | valence electrons (absorbed by air; vacuum required) |

For this reason pure rotational spectra are also called microwave or far-infrared spectra, vibrational spectra are called infrared spectra, and electronic spectra are called ultraviolet–visible spectra.

## 15.5. Rotational Spectra

Rotational spectra measure the moments of inertia of molecules, from which extremely precise bond lengths and bond angles can be obtained; radio astronomy also identifies interstellar molecules by their rotational lines (more than two hundred interstellar molecules are known). This section concentrates on diatomic molecules and ends with a brief account of polyatomic molecules and rotational Raman spectra.

### 15.5.1. Rotational Energy Levels

The rotation of a diatomic molecule is approximately that of a **rigid rotor**, with energy levels $E_J = J(J+1)\hbar^2/2I$ (Eq. (2.4)), where $I = \mu R^2$ is the **moment of inertia**, $\mu$ is the **reduced mass**, and $R$ is the internuclear distance. (In molecular spectroscopy the rotational quantum number is written $J$ and the moment of inertia $I$.) Spectroscopists customarily express energy levels as wavenumbers, that is, as rotational terms $F(J) = E_J/hc$.

**Definition 15.5.1 (Rotational Constant)** The quantity

$$
\tilde B = \frac{\hbar}{4\pi cI} = \frac{h}{8\pi^2cI}
$$
is the **rotational constant** of the molecule (in wavenumber units). The rotational terms are

$$
F(J) = \tilde BJ(J+1),\qquad J = 0, 1, 2, \dots
\tag{15.2}
$$
Each level has a $(2J+1)$-fold **degeneracy** ($M_J = -J, \dots, J$).

The rotational constant is inversely proportional to the moment of inertia: light molecules have large $\tilde B$ (about $60\,\mathrm{cm^{-1}}$ for $\ce{H2}$ and $10\,\mathrm{cm^{-1}}$ for $\ce{HCl}$), and heavy molecules have small $\tilde B$ (about $0.037\,\mathrm{cm^{-1}}$ for $\ce{I2}$).

### 15.5.2. Selection Rules for Rotational Transitions

Gross selection rule: the molecule must have a permanent electric dipole moment. Classically, as a molecule with a dipole moment rotates, the direction of the dipole in space keeps changing; it acts as a rotating dipole that can exchange energy with electromagnetic waves of the same frequency. Thus $\ce{HCl}$ and $\ce{CO}$ have pure rotational spectra, while homonuclear diatomics ($\ce{H2}$, $\ce{N2}$) and linear molecules with a center of symmetry such as $\ce{CO2}$ do not.

Specific selection rules: $\Delta J = \pm1$, $\Delta M_J = 0, \pm1$. Let the permanent dipole moment $p_0$ of the molecule lie along the bond axis, whose direction is $(\theta, \phi)$. The components of the dipole moment in the laboratory frame are

$$
p_z = p_0\cos\theta,\qquad p_x \pm \mathrm{i}p_y = p_0\sin\theta\,\mathrm{e}^{\pm\mathrm{i}\phi} .
$$
The $z$ component of the transition dipole moment is $p_0\int Y_{J'}^{M_J'*}\cos\theta\,Y_J^{M_J}\,\mathrm{d}\Omega$. By the recursion relations of the associated Legendre functions, $\cos\theta\,Y_J^{M_J}$ is a linear combination of $Y_{J+1}^{M_J}$ and $Y_{J-1}^{M_J}$; then, by the orthogonality of the **spherical harmonics**, the integral is nonzero only if $J' = J \pm 1$ and $M_J' = M_J$. The $x$ and $y$ components contain $\mathrm{e}^{\pm\mathrm{i}\phi}$ and give $M_J' = M_J \pm 1$. Physically, a photon carries one unit of angular momentum, so the angular momentum of the molecule can change by only one unit when a photon is absorbed or emitted; and since the **parity** of $Y_J$ is $(-1)^J$ while the dipole operator has odd parity, $\Delta J = 0$ is excluded as well.

The wavenumbers of the absorption lines $J+1 \leftarrow J$ are

$$
\tilde\nu(J+1 \leftarrow J) = F(J+1) - F(J) = 2\tilde B(J+1),\qquad J = 0, 1, 2, \dots
\tag{15.3}
$$
A pure rotational spectrum is a set of equally spaced lines separated by $2\tilde B$, the first of them at $2\tilde B$.

**Example 15.5.1** The $J = 1 \leftarrow 0$ transition of $^{12}\mathrm{C}^{16}\mathrm{O}$ is at $115.271\,\mathrm{GHz}$. Find its bond length.

By Eq. (15.3), $2\tilde B c = 115.271\,\mathrm{GHz}$. The rotational constant in frequency units is $B = \tilde Bc = 57.636\,\mathrm{GHz}$, and $\tilde B = 1.9225\,\mathrm{cm^{-1}}$. Then $I = h/(8\pi^2 B) = 1.4560\times10^{-46}\,\mathrm{kg\,m^2}$. The reduced mass is $\mu = \frac{12.000 \times 15.995}{27.995}\,\mathrm{u} = 6.856\,\mathrm{u} = 1.1385\times10^{-26}\,\mathrm{kg}$, so $R = (I/\mu)^{1/2} = 113.1\,\mathrm{pm}$. This line is the standard one used in radio astronomy to trace interstellar molecular clouds.

:::

Microwave measurements reach a precision of $10^{-7}$ or better, so the bond lengths obtained from rotational spectra are among the most precise data on molecular structure. Strictly speaking, what is measured in the vibrational ground state is $R_0 = \langle R^{-2}\rangle^{-1/2}$, which differs slightly from the equilibrium bond length $R_{\mathrm{e}}$ at the potential energy minimum ([6.2.16](/6.2.16#sec-16.4)).

### 15.5.3. Line Intensities

Line intensities depend mainly on the population of the initial state. By the Boltzmann distribution, the relative population of level $J$ is

$$
\frac{N_J}{N} \propto (2J+1)\,\mathrm{e}^{-hc\tilde BJ(J+1)/k_{\mathrm{B}}T} .
$$
The degeneracy $2J+1$ increases with $J$ while the Boltzmann factor decreases, so $N_J$ first rises and then falls. Setting $\mathrm{d}N_J/\mathrm{d}J = 0$ shows that the most populated level is

$$
J_{\max} \approx \Big(\frac{k_{\mathrm{B}}T}{2hc\tilde B}\Big)^{1/2} - \frac12 .
$$
For example, $\ce{H^{35}Cl}$ ($\tilde B_0 = 10.44\,\mathrm{cm^{-1}}$) at $300\,\mathrm{K}$ has $k_{\mathrm{B}}T/hc = 208.5\,\mathrm{cm^{-1}}$ and $J_{\max} \approx 2.7$, so the levels near $J = 3$ are the most populated. The absorption intensity also includes the angular factor $(J+1)/(2J+1)$ of the transition dipole moment and frequency factors (the larger $\tilde\nu$, the more energy is absorbed each time and the less stimulated emission cancels the absorption), so the strongest absorption line falls near $5 \leftarrow 4$ (left panel of the figure below).

### 15.5.4. Centrifugal Distortion

Real chemical bonds are not rigid. The faster the rotation, the further centrifugal effects pull the two atoms apart; the moment of inertia grows, and the levels lie below those of the rigid rotor:

**Definition 15.5.2** When the stretching of the bond with rotation is taken into account, the rotational terms of a diatomic molecule are

$$
F(J) = \tilde BJ(J+1) - \tilde DJ^2(J+1)^2,
$$
where the correction term represents **centrifugal distortion** and $\tilde D$ is the centrifugal distortion constant.

For a harmonic bond one can show that $\tilde D = 4\tilde B^3/\tilde\nu_{\mathrm{vib}}^2$ ($\tilde\nu_{\mathrm{vib}}$ is the vibrational wavenumber): the stiffer the bond, the smaller the distortion. For $\ce{HCl}$, $\tilde D = 5.3\times10^{-4}\,\mathrm{cm^{-1}}$, only one twenty-thousandth of $\tilde B$. The line wavenumbers become

$$
\tilde\nu(J+1 \leftarrow J) = 2\tilde B(J+1) - 4\tilde D(J+1)^3,
$$
so the spacing of the lines gradually decreases at high $J$.

![Left: pure rotational absorption spectrum of $\ce{H^{35}Cl}$ at $300\,\mathrm{K}$ (relative intensities calculated from Eq. (15.2), centrifugal distortion, and the Boltzmann distribution), with a line spacing of about $2\tilde B$. Right: rotational Raman spectrum of $^{14}\mathrm{N}_2$ at $300\,\mathrm{K}$; Stokes and anti-Stokes lines lie on either side of the Rayleigh line, adjacent lines are separated by $4\tilde B$, the first is $6\tilde B$ from the Rayleigh line, and the intensities of even-$J$ and odd-$J$ lines alternate in the ratio $2:1$ because of nuclear spin statistics](./plots/rotational-spectra.py)

### 15.5.5. Rotation of Polyatomic Molecules

The rotation of a rigid body is described by three principal moments of inertia $I_a \le I_b \le I_c$, with corresponding rotational constants $\tilde A \ge \tilde B \ge \tilde C$ ($\tilde A = h/8\pi^2cI_a$ and so on). According to the relations among the principal moments, molecules fall into four classes:

| Type | Principal moments of inertia | Examples | Rotational terms |
|---|---|---|---|
| Linear rotor | $I_a = 0$, $I_b = I_c$ | $\ce{HCl}$, $\ce{CO2}$, $\ce{HC#CH}$ | $\tilde BJ(J+1)$ |
| Spherical top | $I_a = I_b = I_c$ | $\ce{CH4}$, $\ce{SF6}$ | $\tilde BJ(J+1)$, degeneracy $(2J+1)^2$ |
| Symmetric top | two equal | prolate: $\ce{CH3Cl}$ ($I_a < I_b = I_c$); oblate: $\ce{NH3}$, $\ce{C6H6}$ ($I_a = I_b < I_c$) | prolate $\tilde BJ(J+1) + (\tilde A - \tilde B)K^2$; oblate $\tilde BJ(J+1) + (\tilde C - \tilde B)K^2$ |
| Asymmetric top | all three different | $\ce{H2O}$, $\ce{CH2O}$ | no closed form |

A symmetric top has an additional quantum number $K = 0, \pm1, \dots, \pm J$, where $K\hbar$ is the component of the angular momentum along the molecular symmetry axis. For $\lvert K\rvert = J$ the molecule rotates essentially about the symmetry axis, and for $K = 0$ about an axis perpendicular to it. The dipole moment of a symmetric top lies along the symmetry axis, and rotation does not change the angular momentum component along that axis, so the specific selection rules are $\Delta J = \pm1$, $\Delta K = 0$. The lines are still at $2\tilde B(J+1)$, as for linear molecules. Spherical tops have no permanent dipole moment and hence no pure rotational spectrum. Among linear molecules, only those without a center of symmetry ($\ce{OCS}$, $\ce{HCN}$) have rotational spectra.

### 15.5.6. Rotational Raman Spectra

The gross selection rule for rotational Raman spectra is an anisotropic polarizability: linear molecules (including the homonuclear diatomics $\ce{H2}$, $\ce{N2}$, and $\ce{O2}$, and also $\ce{CO2}$) and symmetric tops are rotationally Raman active, while spherical tops are not. Homonuclear diatomics, which have no pure rotational absorption spectrum, can therefore have their bond lengths determined from rotational Raman spectra.

The specific selection rules for linear molecules are $\Delta J = 0, \pm2$. One way to understand this is to picture the polarizability of a linear molecule as an ellipsoid whose symmetry axis is the bond axis. After the molecule turns through $180^\circ$ the ellipsoid coincides with its original position, so when the rotation frequency is $\omega_{\mathrm{rot}}$ the polarizability varies at $2\omega_{\mathrm{rot}}$, which corresponds to a change of two units of angular momentum. Quantum mechanically, the anisotropic part of the polarizability tensor transforms like the spherical harmonics with $l = 2$. $\Delta J = 0$ is the Rayleigh line. The Stokes lines ($J+2 \leftarrow J$) and anti-Stokes lines ($J \leftarrow J+2$) are at

$$
\tilde\nu = \tilde\nu_0 \mp \big[F(J+2) - F(J)\big] = \tilde\nu_0 \mp 2\tilde B(2J+3),\qquad J = 0, 1, 2, \dots
$$
The first line is $6\tilde B$ from the Rayleigh line, and the spacing thereafter is $4\tilde B$.

### 15.5.7. Nuclear Spin Statistics

In the rotational Raman spectrum of $\ce{N2}$ in the right panel above, the intensities of even-$J$ and odd-$J$ lines alternate; in the rotational spectrum of $\ce{CO2}$, the odd-$J$ lines do not appear at all. These are effects of the identity of the nuclei.

The two nuclei of a homonuclear diatomic molecule are identical particles. By the **Pauli principle**, under exchange of the two nuclei the total wavefunction is antisymmetric if the nuclei are **fermions** (**nuclear spin quantum number** $I$ half-integral) and symmetric if they are **bosons** ($I$ integral). For a $\Sigma_{\mathrm{g}}^+$ electronic state, exchanging the two nuclei is equivalent to turning the molecule through $180^\circ$, which changes the rotational wavefunction $Y_J^{M_J}$ into $(-1)^JY_J^{M_J}$. Of the $(2I+1)^2$ nuclear spin states, $(I+1)(2I+1)$ are symmetric under exchange and $I(2I+1)$ antisymmetric. Each rotational level can therefore combine only with nuclear spin states of one symmetry:

| Nuclei | Even $J$ pairs with | Odd $J$ pairs with | Statistical weight ratio even : odd | Examples |
|---|---|---|---|---|
| Fermions | antisymmetric nuclear spin | symmetric nuclear spin | $I : (I+1)$ | $\ce{H2}$ ($I = \frac12$): $1 : 3$ |
| Bosons | symmetric nuclear spin | antisymmetric nuclear spin | $(I+1) : I$ | $^{14}\mathrm{N}_2$ ($I = 1$): $2 : 1$; $I = 0$ for $^{16}\mathrm{O}$: odd $J$ absent |

In $\ce{H2}$, ortho-hydrogen with odd $J$ and **parahydrogen** with even $J$ hardly interconvert without a catalyst and behave as two different substances, which affects the low-temperature heat capacity and the rotational partition function ([6.3.11 Section 11.5](/6.3.11#sec-11.5)). The two $^{16}\mathrm{O}$ nuclei in $\ce{CO2}$ are bosons with $I = 0$ and have only one, symmetric, nuclear spin state, so ground-state $\ce{CO2}$ has only rotational levels of even $J$, and the line spacing in its rotational Raman spectrum is $8\tilde B$.

## Summary

- Hierarchy of molecular spectra: $\Delta E_{\mathrm{r}} \ll \Delta E_{\mathrm{v}} \ll \Delta E_{\mathrm{e}}$; rotational spectra lie in the microwave and far-infrared regions (lines), vibrational spectra in the infrared (bands), and electronic spectra in the ultraviolet–visible (band systems).
- Absorption and emission ($h\nu = \Delta E$): the three Einstein coefficients are determined by the transition dipole moment (Theorem 15.2.1), $B = \lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2/6\varepsilon_0\hbar^2$, $A = (8\pi h\nu^3/c^3)B$. Spontaneous emission gives excited states a finite lifetime and lines a width $\delta\tilde\nu \approx 1/2\pi c\tau$; the Beer–Lambert law follows from the Einstein coefficients, with $\varepsilon \propto \lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$.
- Line position ← energy level difference; intensity ← $\lvert\boldsymbol{p}_{\mathrm{fi}}\rvert^2$ and Boltzmann populations; width ← lifetime. Selection rules are divided into gross and specific ones (Definition 15.2.1).
- Raman scattering (Definition 15.3.1): the incident frequency is arbitrary and the shift is $\Delta\nu = \Delta E/h$; the selection rules are determined by the change of polarizability.
- Rotational spectra:

  | | Pure rotational absorption | Rotational Raman |
  |---|---|---|
  | Gross selection rule | permanent dipole moment | anisotropic polarizability |
  | Specific selection rule (linear molecules) | $\Delta J = \pm1$ | $\Delta J = 0, \pm2$ |
  | Lines | $2\tilde B(J+1)$, spacing $2\tilde B$ | $\tilde\nu_0 \mp 2\tilde B(2J+3)$, spacing $4\tilde B$ |

- The rotational constant $\tilde B = h/8\pi^2cI$ (Definition 15.5.1) gives bond lengths; intensities first rise and then fall as $(2J+1)\mathrm{e}^{-hc\tilde BJ(J+1)/k_{\mathrm{B}}T}$; centrifugal distortion contributes $-\tilde DJ^2(J+1)^2$ (Definition 15.5.2).
- Line intensities of homonuclear diatomics are governed by nuclear spin statistics: even : odd $= 1:3$ for $\ce{H2}$ and $2:1$ for $\ce{N2}$; molecules containing two $^{16}\mathrm{O}$ nuclei have only even ($\ce{CO2}$) or only odd rotational quantum numbers.

## Questions

1. Which of the following molecules have a pure rotational absorption spectrum, and which have a rotational Raman spectrum: $\ce{H2}$, $\ce{HCl}$, $\ce{CO2}$, $\ce{OCS}$, $\ce{CH4}$, $\ce{CH3Cl}$, $\ce{SF6}$, $\ce{H2O}$?

   **Answer** Pure rotational absorption requires a permanent dipole moment: $\ce{HCl}$, $\ce{OCS}$, $\ce{CH3Cl}$, and $\ce{H2O}$ have one; $\ce{H2}$ and $\ce{CO2}$ (which have a center of symmetry) and $\ce{CH4}$ and $\ce{SF6}$ (spherical tops) do not. Rotational Raman scattering requires an anisotropic polarizability: all of them have it except the spherical tops $\ce{CH4}$ and $\ce{SF6}$.

2. Adjacent lines in the pure rotational spectrum of $\ce{H^{35}Cl}$ are separated by about $20.9\,\mathrm{cm^{-1}}$. Estimate the line spacing of $\ce{D^{35}Cl}$ (assume the same bond length, $m_{\mathrm{D}} = 2.014\,\mathrm{u}$, $m_{\mathrm{H}} = 1.008\,\mathrm{u}$, $m_{\mathrm{Cl}} = 34.969\,\mathrm{u}$).

   **Answer** At equal bond lengths, $\tilde B \propto 1/\mu$. We have $\mu_{\mathrm{HCl}} = 1.008 \times 34.969/35.977 = 0.9797\,\mathrm{u}$ and $\mu_{\mathrm{DCl}} = 2.014 \times 34.969/36.983 = 1.9043\,\mathrm{u}$, with ratio $0.5145$. The spacing of $\ce{DCl}$ is therefore about $20.9 \times 0.5145 = 10.8\,\mathrm{cm^{-1}}$ (measured $2\tilde B_0 \approx 10.8\,\mathrm{cm^{-1}}$).

3. Show that for a given line $\mathrm{f} \leftarrow \mathrm{i}$, the ratio of the spontaneous emission rate to the stimulated emission rate in a thermal radiation field is $\mathrm{e}^{h\nu/k_{\mathrm{B}}T} - 1$, and use this to explain why, in the microwave region at room temperature, stimulated emission and absorption almost cancel, making rotational absorption lines very weak.

   **Answer** By Eq. (15.1), $A/(Bu_\nu) = (8\pi h\nu^3/c^3)/u_\nu$. Substituting Planck's formula $u_\nu = (8\pi h\nu^3/c^3)/(\mathrm{e}^{h\nu/k_{\mathrm{B}}T} - 1)$ gives the ratio $\mathrm{e}^{h\nu/k_{\mathrm{B}}T} - 1$. In the microwave region $h\nu \ll k_{\mathrm{B}}T$ (for $\tilde\nu = 1\,\mathrm{cm^{-1}}$, $h\nu/k_{\mathrm{B}}T \approx 0.005$). On the one hand, spontaneous emission is then much weaker than stimulated emission. On the other hand, with degeneracy taken into account, the net absorption is proportional to $N_J(1 - \mathrm{e}^{-h\nu/k_{\mathrm{B}}T})$: the populations (per state) of the upper and lower levels are almost equal, and the net absorption is only of order $h\nu/k_{\mathrm{B}}T$ times the total absorption. Microwave absorption is therefore very weak and requires long path lengths and sensitive detection.

4. The electronic ground state of $^{16}\mathrm{O}_2$ is $^3\Sigma_{\mathrm{g}}^-$. The $^{16}\mathrm{O}$ nucleus has $I = 0$, and a $\Sigma_{\mathrm{g}}^-$ electronic wavefunction changes sign when the two nuclei are exchanged. Which rotational levels are allowed for $^{16}\mathrm{O}_2$? What about $^{16}\mathrm{O}^{18}\mathrm{O}$?

   **Answer** The two $^{16}\mathrm{O}$ nuclei are bosons with $I = 0$, so the total wavefunction must be symmetric under exchange, and there is only one, symmetric, nuclear spin state. The electronic part contributes a factor $-1$ and the rotational part $(-1)^N$ ($N$ is the rotational quantum number excluding spin), so only $(-1)^{N+1} = +1$ is allowed, that is, odd $N$; the lines of even $N$ are missing from the rotational Raman spectrum. The two nuclei of $^{16}\mathrm{O}^{18}\mathrm{O}$ are not identical particles, so there is no such restriction and all $N$ occur.
