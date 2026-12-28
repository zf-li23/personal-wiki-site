---
title: Atomic Spectra
description: Orbital and spin magnetic moments, spin–orbit coupling and the fine-structure constant, the fine structure of hydrogen and the Lamb shift; angular momentum coupling, LS and jj coupling, term symbols and microstate tables; Hund's rules; selection rules for atomic spectra; the Zeeman effect and the Landé g-factor; the Stark effect.
source_hash: b3cb51fd3925
---

Atomic spectra are the most precise test of theories of atomic structure. The energy levels obtained in the previous two chapters are determined by the electron configuration alone (for hydrogen, by $n$ alone), but high-resolution spectra show that the lines of a single configuration split further: the lines of hydrogen have fine structure, the $2\mathrm{p}^2$ configuration of carbon gives several states of different energy, and external magnetic or electric fields split the lines yet again. All these splittings arise from interactions between angular momenta. In this chapter we first derive spin–orbit coupling from the orbital and spin magnetic moments of the electron and explain the fine structure of hydrogen; we then use the rules of angular momentum coupling to derive the term symbols of many-electron atoms and Hund's rules; next we obtain the selection rules of atomic spectra from the transition dipole moment; and finally we discuss the splitting of energy levels in an external magnetic field (Zeeman effect) and an external electric field (Stark effect). [5.5.4](/5.5.4#sec-4.2) introduced the basic facts about spin–orbit coupling, term symbols, and the Zeeman effect from a physical point of view; here we give the quantitative treatment. Molecular term symbols and selection rules are developed along the same lines in [6.2.8](/6.2.8) and [6.2.17](/6.2.17).

## 6.1. Fine Structure of the Hydrogen Spectrum

When electron spin is ignored, the lines of hydrogen are given by the Rydberg formula $\tilde\nu=R_\infty(1/n_1^2-1/n_2^2)$ ([6.2.4](/6.2.4#sec-4.2.1)), where $n_1=1,2,3,\dots$ give the Lyman series (ultraviolet), the Balmer series (visible), the Paschen series (infrared), and so on ([5.5.4](/5.5.4#sec-4.1.1)). Experiment shows, however, that electron spin affects the spectrum: the angular momentum of a charged particle produces a **magnetic moment**, and the orbital and spin magnetic moments of the electron interact, shifting and splitting the levels slightly. This is the **fine structure** of the spectrum. It is small in hydrogen but very important in heavy atoms.

### 6.1.1. The Orbital Magnetic Moment

We start from a classical picture: an electron moving with speed $v$ on a circle of radius $r$ in the $xy$ plane, with period $\tau=2\pi r/v$, constitutes a ring current $I=-e/\tau=-ev/(2\pi r)$ with magnetic moment

$$
m_z=I\pi r^2=-\frac{ev}{2\pi r}\pi r^2=-\frac12evr .
$$
The $z$ component of the orbital angular momentum $\boldsymbol{l}=\boldsymbol{r}\times\boldsymbol{p}$ is $l_z=m_{\mathrm{e}}vr$, so $m_z=-\frac{e}{2m_{\mathrm{e}}}l_z$. For orbital motion in any plane,

$$
\boldsymbol{m}=\gamma_{\mathrm{e}}\boldsymbol{l},\qquad \gamma_{\mathrm{e}}=-\frac{e}{2m_{\mathrm{e}}},
$$
where $\gamma_{\mathrm{e}}$ is the **gyromagnetic ratio** of the orbital motion of the electron (the chemical literature also calls it the magnetogyric ratio). The orbital magnetic moment is quantized along with the angular momentum, with $z$ component

$$
m_z=\gamma_{\mathrm{e}}m_l\hbar=-m_l\mu_{\mathrm{B}},\qquad \mu_{\mathrm{B}}=-\gamma_{\mathrm{e}}\hbar=\frac{e\hbar}{2m_{\mathrm{e}}}\approx9.274\times10^{-24}\,\mathrm{J\,T^{-1}},
$$
and the **Bohr magneton** $\mu_{\mathrm{B}}$ is the basic unit of atomic magnetic moments.

### 6.1.2. The Spin Magnetic Moment

By analogy with the orbital result, the spin magnetic moment would be $\boldsymbol{m}=\gamma_{\mathrm{e}}\boldsymbol{s}$, but it is not: spin is a purely quantum phenomenon with no classical picture. Relativistic quantum mechanics (the Dirac equation) gives $\boldsymbol{m}=2\gamma_{\mathrm{e}}\boldsymbol{s}$, twice the classical result, and experiment yields

$$
\boldsymbol{m}=g_{\mathrm{e}}\gamma_{\mathrm{e}}\boldsymbol{s},\qquad g_{\mathrm{e}}\approx2.0023,
$$
where $g_{\mathrm{e}}$ is the electron **g-factor**. Its small deviation from the Dirac value of 2 is explained by *quantum electrodynamics*, the theory that also quantizes the electromagnetic field. The $z$ component of the spin magnetic moment is $m_z=-g_{\mathrm{e}}m_s\mu_{\mathrm{B}}$ with $m_s=\pm\frac12$.

### 6.1.3. Spin–Orbit Coupling

In the reference frame moving with the electron, the nucleus circles the electron, which therefore experiences a magnetic field that interacts with its spin magnetic moment. This is **spin–orbit coupling**. Classically, an electron moving with velocity $\boldsymbol{v}$ in an electric field $\boldsymbol{E}$ experiences the magnetic field $\boldsymbol{B}=\boldsymbol{E}\times\boldsymbol{v}/c^2$. If the field comes from a spherically symmetric potential $\varphi(r)$, then $\boldsymbol{E}=-\frac{\boldsymbol{r}}{r}\frac{\mathrm{d}\varphi}{\mathrm{d}r}$, and

$$
\boldsymbol{B}=-\frac{1}{rc^2}\frac{\mathrm{d}\varphi}{\mathrm{d}r}\,\boldsymbol{r}\times\boldsymbol{v}=-\frac{1}{m_{\mathrm{e}}rc^2}\frac{\mathrm{d}\varphi}{\mathrm{d}r}\,\boldsymbol{l}.
$$
The energy of the spin magnetic moment in this field is $-\boldsymbol{m}\cdot\boldsymbol{B}$, which with $g_{\mathrm{e}}\approx2$ gives $-\frac{e}{m_{\mathrm{e}}^2rc^2}\frac{\mathrm{d}\varphi}{\mathrm{d}r}\,\boldsymbol{s}\cdot\boldsymbol{l}$. This is twice the correct result given by the Dirac equation (the difference comes from the rotation of the electron's reference frame, the Thomas precession); classical pictures must be handled with particular care for problems involving spin. The correct result is

$$
\hat H_{\mathrm{so}}=\xi(r)\,\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}},\qquad
\xi(r)=-\frac{e}{2m_{\mathrm{e}}^2c^2}\frac{1}{r}\frac{\mathrm{d}\varphi}{\mathrm{d}r}.
\tag{6.1}
$$

Treating $\hat H_{\mathrm{so}}$ as a perturbation, the first-order energy correction is its expectation value in states of the type $\vert nlm_lm_s\rangle$. An s electron ($l=0$) has no orbital angular momentum and no spin–orbit coupling; for $l\ge1$, $\langle\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\rangle$ is nonzero and has the dimension of $\hbar^2$.

**Definition 6.1.1** The quantity defined by

$$
hc\,\zeta_{nl}=\hbar^2\langle nl\vert\xi(r)\vert nl\rangle
$$
is called the **spin–orbit coupling constant**; $\zeta_{nl}$ has the dimension of a wavenumber.

The potential in an atom is spherically symmetric and $\xi$ depends only on $r$, so $\zeta$ is determined by the radial function $R_{nl}$ and carries only the subscripts $nl$. For a hydrogen-like atom, $\varphi=Ze/(4\pi\varepsilon_0r)$ and $\xi(r)=\frac{Ze^2}{8\pi\varepsilon_0m_{\mathrm{e}}^2c^2r^3}$. The properties of the radial functions give

$$
\Big\langle\frac{1}{r^3}\Big\rangle_{nl}=\frac{Z^3}{n^3a_0^3\,l(l+\frac12)(l+1)}\qquad(l>0),
$$
and substitution yields a lengthy expression, which the following constant simplifies considerably.

**Definition 6.1.2** The dimensionless constant

$$
\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx7.297\times10^{-3}\approx\frac{1}{137.036}
$$
is called the **fine-structure constant**.

The constant $\alpha$ measures the strength of the coupling between charge and the electromagnetic field and is one of the most fundamental constants of physics; in atomic units the speed of light is $c=1/\alpha\approx137$. In terms of it, the spin–orbit coupling constant of a hydrogen-like atom is

$$
\zeta_{nl}=\frac{\alpha^2R_\infty Z^4}{n^3\,l(l+\frac12)(l+1)} ,
\tag{6.2}
$$
where $R_\infty\approx1.0974\times10^5\,\mathrm{cm^{-1}}$ and $\alpha^2R_\infty\approx5.84\,\mathrm{cm^{-1}}$. The key point is that $\zeta\propto Z^4$: for hydrogen 2p, $\zeta_{2\mathrm{p}}\approx0.24\,\mathrm{cm^{-1}}\approx3.0\times10^{-5}\,\mathrm{eV}$, which is negligible, whereas the valence electrons of heavy atoms penetrate close to the nucleus, feel a very large nuclear charge, and have spin–orbit couplings of the order of $10^4\,\mathrm{cm^{-1}}$. For example, the $6\mathrm{p}\ {}^2\mathrm{P}_{3/2}$ level of $\ce{Pb+}$ lies about $1.4\times10^4\,\mathrm{cm^{-1}}$ (about $1.7\,\mathrm{eV}$) above ${}^2\mathrm{P}_{1/2}$. This has very practical consequences: the conduction band of lead halide perovskite solar-cell materials (such as $\ce{CH3NH3PbI3}$) is built from Pb 6p orbitals, and strong spin–orbit coupling reduces the band gap appreciably; a considerable part of the voltage of the lead–acid battery also comes from relativistic effects.

### 6.1.4. Fine-Structure Levels

The orbital and spin angular momenta of the electron combine into the total angular momentum $\boldsymbol{j}=\boldsymbol{l}+\boldsymbol{s}$, with quantum number $j=l+\frac12$ (the two "parallel") or $j=l-\frac12$ ("antiparallel"). Without spin–orbit coupling the two values of $j$ are degenerate. With it, from

$$
\hat{\boldsymbol{j}}^2=(\hat{\boldsymbol{l}}+\hat{\boldsymbol{s}})^2=\hat{\boldsymbol{l}}^2+\hat{\boldsymbol{s}}^2+2\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}
\quad\Rightarrow\quad
\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}\,\vert ls;jm_j\rangle=\frac{\hbar^2}{2}\big[j(j+1)-l(l+1)-s(s+1)\big]\vert ls;jm_j\rangle ,
$$
the first-order energy correction in the coupled representation $\vert ls;jm_j\rangle$ is

$$
E_{\mathrm{so}}=\frac12hc\,\zeta_{nl}\big[j(j+1)-l(l+1)-s(s+1)\big]
=Z^4\alpha^2hcR_\infty\,\frac{j(j+1)-l(l+1)-s(s+1)}{2n^3\,l(l+\frac12)(l+1)} .
\tag{6.3}
$$
For a p electron, the $j=\frac32$ level is raised by $\frac12hc\zeta$ and the $j=\frac12$ level lowered by $hc\zeta$, a splitting of $\frac32hc\zeta$. For $j=l+\frac12$ the two magnetic moments are parallel and the energy is higher; for $j=l-\frac12$ they are antiparallel and the energy is lower. The energy difference comes from the magnetic interaction between the angular momenta, not from the magnitude of $j$ itself. Equation (6.3) also shows that:

- $E_{\mathrm{so}}$ is independent of $m_j$, that is, of the direction of the total angular momentum in space, so each $j$ level is $(2j+1)$-fold degenerate;
- the degeneracy-weighted average (the "center of gravity") of the split levels is unchanged: spin–orbit coupling is an internal interaction of the atom and exchanges no energy with the surroundings. For a p electron, for instance, $4\cdot\frac12\zeta+2\cdot(-\zeta)=0$.

The splitting of hydrogen 2p is $\frac32\zeta_{2\mathrm{p}}\approx0.365\,\mathrm{cm^{-1}}$ (about $4.5\times10^{-5}\,\mathrm{eV}$). A complete treatment must also include the other relativistic effects, such as the relativistic correction to the kinetic energy; the hydrogen levels given by the Dirac equation depend only on $n$ and $j$:

$$
E_{nj}=E_n\Big[1+\frac{\alpha^2}{n^2}\Big(\frac{n}{j+\frac12}-\frac34\Big)\Big],
$$
so $2\,{}^2\mathrm{S}_{1/2}$ and $2\,{}^2\mathrm{P}_{1/2}$ are degenerate, and $2\,{}^2\mathrm{P}_{3/2}$ lies $0.365\,\mathrm{cm^{-1}}$ higher. Experiment shows, however, that $2\,{}^2\mathrm{S}_{1/2}$ lies slightly above $2\,{}^2\mathrm{P}_{1/2}$, by about $0.035\,\mathrm{cm^{-1}}$ ($1058\,\mathrm{MHz}$). This is the *Lamb shift*. It arises from the effect of the zero-point fluctuations of the electromagnetic field on the motion of the electron and must be explained by quantum electrodynamics. In hydrogen the Lamb shift is only about $4\times10^{-6}\,\mathrm{eV}$ and can usually be ignored in chemistry.

![Fine structure of the $n=2$ level of hydrogen (relative to the nonrelativistic level, in $\mathrm{cm^{-1}}$). In Dirac theory, spin–orbit coupling and the other relativistic corrections make the levels depend only on $j$, so ${}^2\mathrm{S}_{1/2}$ and ${}^2\mathrm{P}_{1/2}$ are degenerate; the Lamb shift of quantum electrodynamics raises ${}^2\mathrm{S}_{1/2}$ slightly above ${}^2\mathrm{P}_{1/2}$](./plots/hydrogen-fine-structure.py)

## 6.2. Atomic Term Symbols

Atomic lines arise from transitions between energy levels, and so the levels are also called spectral terms, each labeled by a **term symbol**. The **electron configuration** specifies how the electrons occupy the atomic orbitals, but it does not fix the energy level: even the $2\mathrm{p}^1$ configuration of hydrogen is split by spin–orbit coupling, and in many-electron atoms, as in the $2\mathrm{p}^2$ configuration of carbon, the electrostatic interaction between the electrons further splits one configuration into several states of different energy. All these subdivisions come from the coupling of angular momenta and are labeled by term symbols.

### 6.2.1. Coupling of Angular Momenta

**Theorem 6.2.1 (Clebsch–Gordan Series)** Two independent angular momenta $\boldsymbol{j}_1$ and $\boldsymbol{j}_2$ (quantum numbers $j_1$, $j_2$) couple to a total angular momentum $\boldsymbol{j}=\boldsymbol{j}_1+\boldsymbol{j}_2$, for which the eigenvalues of $\hat{\boldsymbol{j}}^2$ are $j(j+1)\hbar^2$, where

$$
j=j_1+j_2,\ j_1+j_2-1,\ \dots,\ \lvert j_1-j_2\rvert ,
$$
ranging from a maximum of $j_1+j_2$ to a minimum of $\lvert j_1-j_2\rvert$ in steps of 1.

We can think of this as vector addition: the sum is longest when the two vectors point the same way and shortest when they point in opposite directions. The number of states is conserved: $\sum_{j=\lvert j_1-j_2\rvert}^{j_1+j_2}(2j+1)=(2j_1+1)(2j_2+1)$. After coupling, the following operators commute in pairs:

$$
[\hat{\boldsymbol{j}}_1^2,\hat{\boldsymbol{j}}_2^2]=0,\qquad[\hat{\boldsymbol{j}}^2,\hat{\boldsymbol{j}}_1^2]=0,\qquad[\hat{\boldsymbol{j}}^2,\hat{\boldsymbol{j}}_2^2]=0,\qquad[\hat{\boldsymbol{j}}^2,\hat j_z]=0,
$$
but $[\hat{\boldsymbol{j}}^2,\hat j_{1z}]\ne0$ and $[\hat{\boldsymbol{j}}^2,\hat j_{2z}]\ne0$. The coupled states are therefore labeled by the four quantum numbers $j_1,j_2,j,m_j$, and $m_{j1}$ and $m_{j2}$ can no longer be specified simultaneously. Coupling two $s=\frac12$ gives $S=1,0$, precisely the triplet and singlet states of two electrons ([6.2.4](/6.2.4#sec-4.4.3)).

### 6.2.2. LS Coupling and Term Symbols

**Definition 6.2.1** When the angular momenta of the electrons in an atom are coupled in the following order, the scheme is called **LS coupling** (Russell–Saunders coupling):

1. the orbital angular momenta of all the electrons couple to a total orbital angular momentum $\boldsymbol{L}=\sum_i\boldsymbol{l}_i$, with quantum number $L$ and $z$-component quantum number $M_L=0,\pm1,\dots,\pm L$;
2. the spin angular momenta of all the electrons couple to a total spin angular momentum $\boldsymbol{S}=\sum_i\boldsymbol{s}_i$, with quantum number $S$ and $M_S=-S,\dots,S$;
3. $\boldsymbol{L}$ and $\boldsymbol{S}$ couple to the total angular momentum $\boldsymbol{J}=\boldsymbol{L}+\boldsymbol{S}$, with $J=L+S,L+S-1,\dots,\lvert L-S\rvert$ and $M_J=-J,\dots,J$.

LS coupling applies to light elements (roughly $Z\lesssim30$), in which spin–orbit coupling is weak and the electrostatic interaction between electrons dominates. For example, in $2\mathrm{p}^2$ we have $l_1=l_2=1$, and the Clebsch–Gordan series gives $L=2,1,0$; two $s=\frac12$ give $S=1,0$.

States under LS coupling are labeled by the term symbol

$$
{}^{2S+1}L_J
$$
where $L=0,1,2,3,\dots$ is written as the upright capital letters S, P, D, F, …; the left superscript $2S+1$ is the **spin multiplicity**; and the right subscript $J$ labels the *level*. A symbol ${}^{2S+1}L$ without $J$ is called a term, and one with $J$ specifies a level within the term. There is a clear hierarchy from configuration to state:

```mermaid
flowchart LR
  A["Configuration<br/>e.g. 2p²"] -->|electrostatic interaction| B["Term ²ˢ⁺¹L<br/>e.g. ³P, ¹D, ¹S"]
  B -->|spin–orbit coupling| C["Level ²ˢ⁺¹L_J<br/>e.g. ³P₀, ³P₁, ³P₂"]
  C -->|external magnetic field| D["State M_J<br/>2J+1 per level"]
```

For hydrogen $L=l$ and $S=s=\frac12$, so all terms are doublets: $n\mathrm{s}^1$ gives ${}^2\mathrm{S}_{1/2}$, and $n\mathrm{p}^1$ gives ${}^2\mathrm{P}_{1/2}$ and ${}^2\mathrm{P}_{3/2}$. Each level still contains $2J+1$ states, which can be specified by writing $M_J$ as a right superscript, but they are degenerate without an external field and this is rarely done.

### 6.2.3. Terms from Configurations

Closed shells: in a fully occupied shell ($\mathrm{s}^2$, $\mathrm{p}^6$, $\mathrm{d}^{10}$, and so on), $M_L=\sum_im_{l,i}=0$ and $M_S=\sum_im_{s,i}=0$, and this is the only state, so $L=0$, $S=0$, and the term is ${}^1\mathrm{S}_0$. The more important consequence is that closed shells contribute nothing to $L$ and $S$, so only open shells need be considered in deriving terms.

A single electron in an open shell: $L=l$ and $S=\frac12$. $\mathrm{s}^1$ gives ${}^2\mathrm{S}_{1/2}$; $\mathrm{p}^1$ gives ${}^2\mathrm{P}_{1/2}$ and ${}^2\mathrm{P}_{3/2}$; $\mathrm{d}^1$ gives ${}^2\mathrm{D}_{3/2}$ and ${}^2\mathrm{D}_{5/2}$. A configuration lacking one electron from a closed shell has the same terms as the configuration with one electron (a "hole" is equivalent to an electron): $\mathrm{p}^5$ is like $\mathrm{p}^1$, and $\mathrm{d}^9$ like $\mathrm{d}^1$.

Two nonequivalent electrons: electrons differing in at least one of $n$ and $l$ are called nonequivalent, as in $\mathrm{s}^1\mathrm{p}^1$, $\mathrm{p}^1\mathrm{d}^1$, and $2\mathrm{p}^13\mathrm{p}^1$. Their quantum numbers necessarily differ, so no arrangement of spins violates the Pauli principle, and $L$ and $S$ can be combined freely. For example, in $\mathrm{p}^1\mathrm{d}^1$ we have $L=3,2,1$ and $S=1,0$, giving 6 terms, ${}^1\mathrm{F}$, ${}^3\mathrm{F}$, ${}^1\mathrm{D}$, ${}^3\mathrm{D}$, ${}^1\mathrm{P}$, and ${}^3\mathrm{P}$ ($6\times10=60$ states in all).

Two equivalent electrons: electrons with the same $n$ and $l$ are called equivalent. Here the Pauli principle excludes some of the combinations. Free combination would give ${}^3\mathrm{D}$, ${}^1\mathrm{D}$, ${}^3\mathrm{P}$, ${}^1\mathrm{P}$, ${}^3\mathrm{S}$, and ${}^1\mathrm{S}$ for $\mathrm{p}^2$; but ${}^3\mathrm{D}$ contains a state with $M_L=2$, $M_S=1$, which requires both electrons to have $m_l=1$ and $m_s=\frac12$, that is, two electrons of the same spin in the same orbital. This violates the Pauli principle, so ${}^3\mathrm{D}$ does not exist. A microstate table determines the allowed terms systematically.

**Definition 6.2.2** A specific distribution of the electrons of a configuration over the spin orbitals (with $m_l$ and $m_s$ given for each electron, without violating the Pauli principle) is called a **microstate**.

**Example 6.2.1 (Terms of the $\mathrm{p}^2$ Configuration)** Two electrons distributed over the 6 p spin orbitals give $\binom{6}{2}=15$ microstates:

| $m_l=1$ | $m_l=0$ | $m_l=-1$ | $M_L$ | $M_S$ |
|:---:|:---:|:---:|:---:|:---:|
| ↑ | ↑ | | 1 | 1 |
| ↑ | | ↑ | 0 | 1 |
| | ↑ | ↑ | −1 | 1 |
| ↑↓ | | | 2 | 0 |
| ↑ | ↓ | | 1 | 0 |
| ↓ | ↑ | | 1 | 0 |
| | ↑↓ | | 0 | 0 |
| ↑ | | ↓ | 0 | 0 |
| ↓ | | ↑ | 0 | 0 |
| | ↓ | ↑ | −1 | 0 |
| | ↑ | ↓ | −1 | 0 |
| | | ↑↓ | −2 | 0 |
| ↓ | ↓ | | 1 | −1 |
| ↓ | | ↓ | 0 | −1 |
| | ↓ | ↓ | −1 | −1 |

Counting the microstates by $(M_L,M_S)$:

| $M_L\backslash M_S$ | $1$ | $0$ | $-1$ |
|:---:|:---:|:---:|:---:|
| $2$ | 0 | 1 | 0 |
| $1$ | 1 | 2 | 1 |
| $0$ | 1 | 3 | 1 |
| $-1$ | 1 | 2 | 1 |
| $-2$ | 0 | 1 | 0 |

We now peel off terms in turn. The largest value $M_L=2$ can belong only to $L=2$, and it occurs only with $M_S=0$, so $S=0$: the term ${}^1\mathrm{D}$, with 5 microstates $M_L=2,\dots,-2$, $M_S=0$. After removing them, the largest remaining $M_L=1$ occurs once each with $M_S=1,0,-1$, so $L=1$ and $S=1$: the term ${}^3\mathrm{P}$, with $3\times3=9$ microstates. Finally one microstate with $M_L=0$, $M_S=0$ remains, the term ${}^1\mathrm{S}$. Thus the terms allowed for $\mathrm{p}^2$ are ${}^1\mathrm{D}$, ${}^3\mathrm{P}$, and ${}^1\mathrm{S}$ ($5+9+1=15$).

:::

Terms can also be derived with group theory instead of microstate tables; we do not cover this here.

### 6.2.4. jj Coupling

In heavy elements spin–orbit coupling is strong, comparable with or even larger than the electrostatic interaction between the electrons, and LS coupling no longer applies.

**Definition 6.2.3** When the orbital and spin angular momenta of each electron are first coupled into its total angular momentum $\boldsymbol{j}_i=\boldsymbol{l}_i+\boldsymbol{s}_i$, and the $\boldsymbol{j}_i$ of the electrons are then coupled into the total angular momentum of the atom, $\boldsymbol{J}=\sum_i\boldsymbol{j}_i$, the scheme is called **jj coupling**.

$L$ and $S$ are then no longer good quantum numbers, and the term symbol ${}^{2S+1}L_J$ loses its strict meaning. In both coupling schemes, however, $J$ is well defined and the number of states of a given $J$ is the same, so as spin–orbit coupling goes from weak to strong, the LS levels can be correlated one-to-one with the jj levels (for the $n\mathrm{p}^2$ configurations of C, Si, Ge, Sn, and Pb, for instance, the energy-level diagram passes gradually from the LS to the jj pattern). Even for heavy atoms, therefore, it remains customary to label states with LS term symbols.

## 6.3. Hund's Rules

For a given configuration, Hund formulated a set of empirical rules for identifying the term of lowest energy (**Hund's rules**; [5.5.4](/5.5.4#sec-4.4.3) discusses their significance for electron configurations):

1. The term of maximum multiplicity (largest $S$) has the lowest energy. In $2\mathrm{p}^2$, for example, ${}^3\mathrm{P}$ is lowest. This comes from spin correlation: electrons of the same spin are separated by a Fermi hole, which effectively weakens their repulsion (the exchange integral, [6.2.5](/6.2.5#sec-5.6.2)).
2. Among terms of equal multiplicity, the one with the largest $L$ has the lowest energy. For $3\mathrm{d}^2$, for example, ${}^3\mathrm{F}$ is lowest. Classically, electrons orbiting the nucleus in the same direction (large $L$) meet less often than those orbiting in opposite directions (small $L$), so their repulsion is smaller.
3. For a less than half-filled shell, the level with the smallest $J$ is lowest; for a more than half-filled shell, the level with the largest $J$ is lowest. For example, the ground level of C $2\mathrm{p}^2$ is ${}^3\mathrm{P}_0$, and that of O $2\mathrm{p}^4$ is ${}^3\mathrm{P}_2$. This rule comes from the sign of the spin–orbit coupling constant: for a more than half-filled shell the open shell can be regarded as holes, whose $\zeta$ is effectively negative.

Hund's rules predict ground terms quite reliably (but not necessarily the ordering of excited terms).

**Example 6.3.1** Find the ground level of the vanadium atom (valence configuration $3\mathrm{d}^34\mathrm{s}^2$).

The $4\mathrm{s}^2$ subshell is closed, so only $\mathrm{d}^3$ matters. (1) Maximum multiplicity: the three electrons have parallel spins, $S=\frac32$, $2S+1=4$. (2) Maximum $L$: with parallel spins the three electrons must occupy different $m_l$; taking the three largest, $m_l=2,1,0$, gives $M_L=3$, so $L=3$ and the term is ${}^4\mathrm{F}$. (3) $\mathrm{d}^3$ is less than half filled, so we take the smallest $J$, $J=\lvert L-S\rvert=\frac32$. The ground level is ${}^4\mathrm{F}_{3/2}$.

:::

## 6.4. Selection Rules for Atomic Spectra

Atomic levels are labeled by $L$, $S$, $J$, and $M_J$, and **selection rules** are restrictions on the changes of these quantum numbers. They are determined by whether the **transition dipole moment** $\boldsymbol{p}_{\mathrm{fi}}=\langle\mathrm{f}\vert\boldsymbol{p}\vert\mathrm{i}\rangle$ vanishes ([6.2.3](/6.2.3)), where the electric dipole operator is $\boldsymbol{p}=-e\sum_i\boldsymbol{r}_i$ (often written $\boldsymbol{\mu}$ in the chemical literature). We consider hydrogen-like atoms first.

**Theorem 6.4.1 (Laporte Rule)** Electric-dipole transitions can occur only between states of opposite parity. For hydrogen-like atoms, the parity of an orbital is $(-1)^l$, so $\Delta l$ must be odd.

**Proof** Under inversion $\boldsymbol{r}\to-\boldsymbol{r}$ ($\theta\to\pi-\theta$, $\varphi\to\varphi+\pi$), $Y_l^{m_l}\to(-1)^lY_l^{m_l}$: s and d orbitals are **even functions**, and p and f orbitals are **odd functions**. The dipole operator $-e\boldsymbol{r}$ is odd, so the parity of the integrand of $\boldsymbol{p}_{\mathrm{fi}}$ is $(-1)^{l_{\mathrm{i}}+1+l_{\mathrm{f}}}$. The integral of an odd function over all space vanishes, so the integral can be nonzero only if $l_{\mathrm{i}}+l_{\mathrm{f}}$ is odd. $\square$

The $\Delta l$ selection rule: the three components $x,y,z$ of the dipole operator are proportional to spherical harmonics with $l=1$ (the angular parts of $\mathrm{p}_x,\mathrm{p}_y,\mathrm{p}_z$), so the angular part of the integrand is a product of three angular momentum functions. Coupling $l_{\mathrm{i}}$ with 1 first, the Clebsch–Gordan series gives $l_{\mathrm{i}}-1,l_{\mathrm{i}},l_{\mathrm{i}}+1$; by the orthogonality of the spherical harmonics, the integral can be nonzero only when $l_{\mathrm{f}}$ equals one of these, that is, $\Delta l=0,\pm1$. Combined with the Laporte rule ($\Delta l$ odd),

$$
\Delta l=\pm1 .
$$

The $\Delta m_l$ selection rule: the components $z$ and $x\pm\mathrm{i}y$ of the dipole operator correspond to $m=0$ and $\pm1$, and the $\varphi$ part of the integral is

$$
\int_0^{2\pi}\mathrm{e}^{-\mathrm{i}m_{l,\mathrm{f}}\varphi}\,\mathrm{e}^{\mathrm{i}m\varphi}\,\mathrm{e}^{\mathrm{i}m_{l,\mathrm{i}}\varphi}\,\mathrm{d}\varphi=\int_0^{2\pi}\mathrm{e}^{\mathrm{i}(m_{l,\mathrm{i}}+m-m_{l,\mathrm{f}})\varphi}\,\mathrm{d}\varphi ,
$$
which is nonzero only when $m_{l,\mathrm{f}}=m_{l,\mathrm{i}}+m$. Hence $\Delta m_l=0,\pm1$ ($\Delta m_l=0$ corresponds to light polarized along $z$, and $\pm1$ to circularly polarized light).

For many-electron atoms under LS coupling the selection rules are:

| Quantum number | Selection rule | Origin |
|---|---|---|
| Parity | must change (one-electron transition, $\Delta l=\pm1$) | Laporte rule |
| $J$ | $\Delta J=0,\pm1$, but $J=0\nleftrightarrow J=0$ | coupling of the photon angular momentum 1 with that of the atom (Clebsch–Gordan series) |
| $M_J$ | $\Delta M_J=0,\pm1$ | derived as for $\Delta m_l$ |
| $L$ | $\Delta L=0,\pm1$, but $L=0\nleftrightarrow L=0$ | as for $J$ |
| $S$ | $\Delta S=0$ | the electric dipole operator does not involve spin |

The selection rule for $J$ is strict (for electric-dipole transitions), whereas those for $L$ and $S$ presuppose that these are good quantum numbers. In heavy atoms, spin–orbit coupling mixes states of different $S$, and "spin-forbidden" transitions can be observed; for example, the $253.7\,\mathrm{nm}$ line of mercury ($6\,{}^3\mathrm{P}_1\to6\,{}^1\mathrm{S}_0$) is very strong. The absence of transitions between the singlet and triplet states of helium ([6.2.5](/6.2.5#sec-5.3)) is a manifestation of $\Delta S=0$.

## 6.5. The Zeeman Effect

In 1896 Zeeman discovered that each atomic line splits into several when the light source is placed in a magnetic field: the **Zeeman effect**. It arises from the splitting of the energy levels in the field. Without an external field a level is determined by $L,S,J$, and its $2J+1$ states $M_J$ are degenerate. The magnetic moment of the atom comes from the orbital and spin motions of the electrons,

$$
\boldsymbol{m}=-\frac{\mu_{\mathrm{B}}}{\hbar}\big(\boldsymbol{L}+g_{\mathrm{e}}\boldsymbol{S}\big)\approx-\frac{\mu_{\mathrm{B}}}{\hbar}\big(\boldsymbol{L}+2\boldsymbol{S}\big).
$$
Because the spin g-factor is about 2, $\boldsymbol{m}$ is not parallel to $\boldsymbol{J}=\boldsymbol{L}+\boldsymbol{S}$. In a field that is not too strong, $\boldsymbol{L}$ and $\boldsymbol{S}$ precess rapidly about $\boldsymbol{J}$, and only the projection of $\boldsymbol{m}$ along $\boldsymbol{J}$ contributes to the energy.

**Definition 6.5.1** Under LS coupling the atomic magnetic moment of the level ${}^{2S+1}L_J$ can be written $\boldsymbol{m}_J=-g_J\mu_{\mathrm{B}}\boldsymbol{J}/\hbar$, where

$$
g_J=1+\frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}
\tag{6.4}
$$
is called the **Landé g-factor** (with $g_{\mathrm{e}}=2$).

**Proof** The projection of $\boldsymbol{m}$ along $\boldsymbol{J}$ is $-\frac{\mu_{\mathrm{B}}}{\hbar}\frac{(\boldsymbol{L}+2\boldsymbol{S})\cdot\boldsymbol{J}}{\lvert\boldsymbol{J}\rvert^2}\boldsymbol{J}=-\frac{\mu_{\mathrm{B}}}{\hbar}\Big(1+\frac{\boldsymbol{S}\cdot\boldsymbol{J}}{\lvert\boldsymbol{J}\rvert^2}\Big)\boldsymbol{J}$. From $\boldsymbol{L}=\boldsymbol{J}-\boldsymbol{S}$ we get $2\boldsymbol{S}\cdot\boldsymbol{J}=\boldsymbol{J}^2+\boldsymbol{S}^2-\boldsymbol{L}^2$, and inserting the eigenvalues $J(J+1)\hbar^2$ and so on gives Eq. (6.4). $\square$

For pure orbital angular momentum ($S=0$), $g_J=1$; for pure spin ($L=0$), $g_J=2$. In a magnetic field $\boldsymbol{B}$ along $z$, the additional energy is

$$
\Delta E=-\boldsymbol{m}_J\cdot\boldsymbol{B}=g_J\mu_{\mathrm{B}}BM_J,\qquad M_J=J,J-1,\dots,-J ,
\tag{6.5}
$$
so the level $J$ splits into $2J+1$ equally spaced levels, separated by $g_J\mu_{\mathrm{B}}B$, with lower energy for smaller $M_J$ (when $g_J>0$). For example, the 4 degenerate states of ${}^2\mathrm{P}_{3/2}$ split into 4 levels in a field. Transitions obey $\Delta M_J=0,\pm1$, so one line splits into several.

- Transitions between singlets ($S=0$, with $g_J=1$ for both upper and lower levels): each line splits into 3 equally spaced lines separated by $\mu_{\mathrm{B}}B$, called the normal Zeeman effect. This case can also be explained by classical theory (Lorentz).
- When $S\ne0$, the upper and lower levels have different $g_J$, and the number and spacing of the components vary; this is called the anomalous Zeeman effect and is direct evidence for electron spin. For the sodium D doublet, $D_1$ (${}^2\mathrm{P}_{1/2}\to{}^2\mathrm{S}_{1/2}$, with $g_J=\frac23$ and 2) splits into 4 lines and $D_2$ (${}^2\mathrm{P}_{3/2}\to{}^2\mathrm{S}_{1/2}$, with $g_J=\frac43$ and 2) into 6, 10 in all.

![Anomalous Zeeman effect of the sodium D lines. Left: splitting of ${}^2\mathrm{P}_{3/2}$, ${}^2\mathrm{P}_{1/2}$ and ${}^2\mathrm{S}_{1/2}$ in a magnetic field according to $g_J\mu_{\mathrm{B}}BM_J$ ($g_J = 4/3, 2/3, 2$), with the allowed transitions $\Delta M_J = 0, \pm1$. Right: line shifts from the field-free position (in units of $\mu_{\mathrm{B}}B$); tall lines are $\Delta M_J = 0$ and short lines $\Delta M_J = \pm1$; D₁ splits into 4 lines and D₂ into 6](./plots/anomalous-zeeman.py)

## 6.6. The Stark Effect

**Definition 6.6.1** The shifting and splitting of the energy levels and spectral lines of atoms or molecules in an external electric field is called the **Stark effect**.

Let the external field point along $z$, with magnitude denoted $F$ (to avoid confusion with the energy $E$). The perturbation is

$$
\hat H^{(1)}=-p_zF=eFz ,
$$
where $p_z=-ez$ is the $z$ component of the electric dipole operator. As in the derivation of the selection rules, $z$ has nonzero matrix elements only between orbitals with $\Delta l=\pm1$ and $\Delta m_l=0$. Therefore:

- for a nondegenerate state, the first-order correction $E^{(1)}=\langle nlm_l\vert\hat H^{(1)}\vert nlm_l\rangle=0$ (the integrand is odd);
- for degenerate states, degenerate perturbation theory is required: $\hat H^{(1)}$ is diagonalized in the degenerate subspace. If the degenerate orbitals have the same $l$, the off-diagonal elements $\langle nlm_l\vert\hat H^{(1)}\vert nlm_l'\rangle$ also vanish, they cannot mix, and there is still no first-order effect.

Only degenerate orbitals of different $l$ can mix, and this happens only in hydrogen (whose levels depend only on $n$). For example, for 2s and $2\mathrm{p}_z$ with $n=2$, the nonzero matrix element is $\lvert\langle2\mathrm{p}_z\vert\hat H^{(1)}\vert2\mathrm{s}\rangle\rvert=3ea_0F$, and diagonalizing the $2\times2$ matrix gives

$$
E^{(1)}=\pm3ea_0F,\qquad \psi=\frac{1}{\sqrt2}(2\mathrm{s}\pm2\mathrm{p}_z),
$$
The separation of the two levels, $6ea_0F$, is proportional to the field strength, the linear (first-order) Stark effect; $2\mathrm{p}_{\pm1}$ is unaffected. The charge distributions of the two mixed states are displaced along and against the field, giving permanent dipole moments of magnitude $3ea_0$, which explains their energy difference. The splitting is small: at $F=1.0\,\mathrm{MV\,m^{-1}}$ it is only about $2.6\,\mathrm{cm^{-1}}$.

The linear Stark effect depends on the $l$ degeneracy peculiar to hydrogen and is not observed in many-electron atoms. These show only the weaker quadratic Stark effect: the field distorts the charge distribution in proportion to $F$ (an induced dipole moment $\alpha_{\mathrm{pol}}F$, where $\alpha_{\mathrm{pol}}$ is the **polarizability**), and the energy shift comes from second-order perturbation theory,

$$
\Delta E=-\frac12\alpha_{\mathrm{pol}}F^2 ,
$$
proportional to the square of the field strength.

## Summary

- Fine structure: orbital magnetic moment $\boldsymbol{m}=\gamma_{\mathrm{e}}\boldsymbol{l}$, spin magnetic moment $\boldsymbol{m}=g_{\mathrm{e}}\gamma_{\mathrm{e}}\boldsymbol{s}$ ($g_{\mathrm{e}}\approx2.0023$); spin–orbit coupling $\hat H_{\mathrm{so}}=\xi(r)\hat{\boldsymbol{l}}\cdot\hat{\boldsymbol{s}}$ (Eq. (6.1)), $E_{\mathrm{so}}=\frac12hc\zeta_{nl}[j(j+1)-l(l+1)-s(s+1)]$ (Eq. (6.3)); for hydrogen-like atoms $\zeta_{nl}\propto\alpha^2Z^4$ (Eq. (6.2); for the fine-structure constant see Definition 6.1.2), so spin–orbit coupling matters in heavy atoms. In Dirac theory the hydrogen levels depend only on $n,j$; the Lamb shift requires quantum electrodynamics.
- Angular momentum coupling: the Clebsch–Gordan series $j=j_1+j_2,\dots,\lvert j_1-j_2\rvert$ (Theorem 6.2.1); coupled states are labeled by $j_1,j_2,j,m_j$.
- Term symbols: ${}^{2S+1}L_J$ under LS coupling (Definition 6.2.1); configuration → term → level → state.

  | Configuration | Terms |
  |---|---|
  | closed shell | ${}^1\mathrm{S}_0$ (no contribution to $L$, $S$) |
  | $\mathrm{p}^1$, $\mathrm{p}^5$ | ${}^2\mathrm{P}_{1/2,3/2}$ |
  | $\mathrm{p}^1\mathrm{d}^1$ (nonequivalent) | ${}^{1,3}\mathrm{F}$, ${}^{1,3}\mathrm{D}$, ${}^{1,3}\mathrm{P}$ |
  | $\mathrm{p}^2$, $\mathrm{p}^4$ (equivalent, microstate table, Example 6.2.1) | ${}^1\mathrm{D}$, ${}^3\mathrm{P}$, ${}^1\mathrm{S}$ |

  Heavy elements follow jj coupling (Definition 6.2.3), but their levels can still be correlated with LS terms.
- Hund's rules: maximum $S$ → maximum $L$ → smallest $J$ for a less than half-filled shell, largest $J$ for a more than half-filled one (Example 6.3.1: the ground level of V is ${}^4\mathrm{F}_{3/2}$).
- Selection rules: for hydrogen-like atoms $\Delta l=\pm1$, $\Delta m_l=0,\pm1$ (Laporte rule, Theorem 6.4.1); for many-electron atoms $\Delta S=0$, $\Delta L=0,\pm1$, $\Delta J=0,\pm1$ ($0\nleftrightarrow0$), $\Delta M_J=0,\pm1$.
- External fields: Zeeman effect $\Delta E=g_J\mu_{\mathrm{B}}BM_J$ (Landé g-factor, Definition 6.5.1); the Stark effect is linear in hydrogen ($\pm3ea_0F$) and quadratic in many-electron atoms ($-\frac12\alpha_{\mathrm{pol}}F^2$).

## Questions

1. Derive the terms allowed for the $\mathrm{p}^1\mathrm{d}^1$ and $\mathrm{d}^2$ configurations, and use Hund's rules to find the ground level of $\mathrm{d}^2$ (such as Ti $3\mathrm{d}^24\mathrm{s}^2$).

   **Answer** The electrons of $\mathrm{p}^1\mathrm{d}^1$ are nonequivalent, so $L=3,2,1$ combine freely with $S=0,1$: ${}^1\mathrm{F}$, ${}^3\mathrm{F}$, ${}^1\mathrm{D}$, ${}^3\mathrm{D}$, ${}^1\mathrm{P}$, ${}^3\mathrm{P}$. The electrons of $\mathrm{d}^2$ are equivalent, giving $\binom{10}{2}=45$ microstates. Peeling terms off the microstate table (the largest $M_L=4$ occurs only with $M_S=0$ → ${}^1\mathrm{G}$; the largest remaining $M_L=3$ includes $M_S=\pm1$ → ${}^3\mathrm{F}$; then ${}^1\mathrm{D}$, ${}^3\mathrm{P}$, and ${}^1\mathrm{S}$ follow), the allowed terms are ${}^1\mathrm{G}$, ${}^3\mathrm{F}$, ${}^1\mathrm{D}$, ${}^3\mathrm{P}$, ${}^1\mathrm{S}$ ($9+21+5+9+1=45$). By Hund's rules, the term with the largest $L$ among those with $S=1$ is ${}^3\mathrm{F}$; the shell is less than half filled, so $J=\lvert L-S\rvert=2$ and the ground level is ${}^3\mathrm{F}_2$.

2. Determine the ground levels of N ($2\mathrm{p}^3$) and O ($2\mathrm{p}^4$).

   **Answer** N: the three electrons occupy $m_l=1,0,-1$ with parallel spins, so $S=\frac32$, $M_L=0$, $L=0$, and the ground level is ${}^4\mathrm{S}_{3/2}$ (at half filling $L=0$ and there is only one $J$). O: $2\mathrm{p}^4$ has the same terms as $2\mathrm{p}^2$; $S=1$, $L=1$, that is ${}^3\mathrm{P}$; the shell is more than half filled, so we take the largest $J$, giving ${}^3\mathrm{P}_2$.

3. Use Eq. (6.3) to calculate the spin–orbit splitting of hydrogen 3d (in $\mathrm{cm^{-1}}$), and show that the center of gravity of ${}^2\mathrm{D}_{5/2}$ and ${}^2\mathrm{D}_{3/2}$ is unchanged.

   **Answer** By Eq. (6.2), $\zeta_{3\mathrm{d}}=\alpha^2R_\infty/(27\cdot2\cdot\frac52\cdot3)=5.84/405\approx0.0144\,\mathrm{cm^{-1}}$. For $j=\frac52$: $\frac12[\frac{35}{4}-6-\frac34]\zeta=\zeta$; for $j=\frac32$: $\frac12[\frac{15}{4}-6-\frac34]\zeta=-\frac32\zeta$; the splitting is $\frac52\zeta\approx0.036\,\mathrm{cm^{-1}}$. Center of gravity: $6\cdot\zeta+4\cdot(-\frac32\zeta)=0$.

4. Which of the following transitions are electric-dipole allowed: (a) ${}^2\mathrm{P}_{3/2}\to{}^2\mathrm{S}_{1/2}$; (b) ${}^3\mathrm{P}_0$ of the configuration $2\mathrm{p}3\mathrm{p}$ to ${}^3\mathrm{P}_0$ of $2\mathrm{p}^2$; (c) ${}^1\mathrm{D}_2\to{}^3\mathrm{P}_1$ (both from $2\mathrm{p}^2$); (d) ${}^2\mathrm{D}_{5/2}\to{}^2\mathrm{P}_{1/2}$?

   **Answer** (a) Allowed: $\Delta L=-1$, $\Delta J=-1$, $\Delta S=0$, and the parity changes (p → s). (b) Forbidden: $J=0\to J=0$; moreover $2\mathrm{p}3\mathrm{p}$ and $2\mathrm{p}^2$ have the same parity. (c) Forbidden: $\Delta S\ne0$, and the parity is unchanged within a configuration (Laporte rule). (d) Forbidden: $\Delta J=-2$.

5. Calculate the separation (in $\mathrm{cm^{-1}}$) of the two outermost components of the sodium D₂ line in a field $B=1\,\mathrm{T}$. Take $\mu_{\mathrm{B}}/hc\approx0.4669\,\mathrm{cm^{-1}\,T^{-1}}$.

   **Answer** The shift of a D₂ component is $(g_{\mathrm{u}}M_{J,\mathrm{u}}-g_{\mathrm{l}}M_{J,\mathrm{l}})\mu_{\mathrm{B}}B$ with $g_{\mathrm{u}}=\frac43$ and $g_{\mathrm{l}}=2$. The shifts of the six lines are $\pm\frac13$ ($\Delta M_J=0$) and $\pm1$, $\pm\frac53$ ($\Delta M_J=\pm1$), in units of $\mu_{\mathrm{B}}B$. The two outermost lines are $\frac{10}{3}\mu_{\mathrm{B}}B\approx\frac{10}{3}\times0.467\approx1.56\,\mathrm{cm^{-1}}$ apart (corresponding to $M_J=\frac12\to-\frac12$ and $-\frac12\to\frac12$).
