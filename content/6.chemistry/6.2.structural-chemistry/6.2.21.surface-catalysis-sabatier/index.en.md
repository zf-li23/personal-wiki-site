---
title: Linear Relations and Sabatier Analysis in Surface Catalysis
source_hash: 9c1659f260da
---

**Heterogeneous catalysis** is a core technology of chemical manufacturing and energy conversion, and a typical complex chemical system: a surface-catalyzed reaction involves several elementary steps, many adsorbed intermediates, and several transition states, and catalyst structures vary endlessly. [6.3.20](/6.3.20) states the **Sabatier principle** qualitatively: a good catalyst binds the key species neither too strongly nor too weakly. This chapter shows how this old empirical rule becomes a quantitative design tool. Section 21.1 poses the problem of catalyst design. Sections 21.2 and 21.3 introduce two linear relations discovered around the turn of this century, the scaling relations between adsorption energies and the BEP relation for transition-state energies, and explain them with the d-band model of [6.2.20](/6.2.20). Section 21.4 uses the two relations to express the reaction rate as a function of a few adsorption energies (descriptors), obtains volcano-shaped curves by microkinetic analysis, and discusses ammonia synthesis and CO methanation. Section 21.5 applies the same ideas to electrocatalysis (hydrogen evolution, oxygen reduction, and oxygen evolution), and 21.6 briefly treats the sintering of nanocatalysts and gives an outlook. The kinetics draws on the rate-determining step and steady-state approximation of [6.3.15](/6.3.15) and the transition-state theory of [6.3.16](/6.3.16), and the electrochemistry on the overpotential of [6.3.14](/6.3.14).

## 21.1. Heterogeneous Catalysis and Catalyst Design

A catalyst changes the kinetics of a reaction but not its thermodynamics: it opens a new path, which may be one step with a lower barrier or several steps each with a low barrier. In heterogeneous catalysis, the catalyst and the reactants are in different phases and the reaction occurs at the interface, generally in three stages: adsorption, surface transformation, and desorption ([6.3.20](/6.3.20#sec-20.8.3)). Ammonia synthesis is the classic example: Haber achieved the catalytic synthesis of ammonia from the elements (Nobel Prize in Chemistry, 1918), Bosch developed it into an industrial process (Nobel Prize in Chemistry, 1931), and Ertl elucidated the reaction mechanism by surface science methods (2007). The nitrogen fertilizer supplied by ammonia synthesis has sustained the growth of the world population since the twentieth century.

The central problem in designing heterogeneous catalysts is to establish structure–activity relationships: the atomic structure of the active sites and the reaction mechanism are obtained from experimental characterization and theoretical simulation, and empirical rules or approximate theories are then distilled from them to guide design. A natural question is whether a perfect catalyst has no barrier in any step. The Sabatier principle answers no. In the 1920s Sabatier pointed out that a good heterogeneous catalyst should adsorb the key species of the reaction neither too strongly nor too weakly: with adsorption that is too weak the reactants are not activated, and with adsorption that is too strong the intermediates occupy the active sites and the products have trouble desorbing. Surface adsorption energies can therefore be used to judge catalytic activity. The difficulty is that a reaction involves several intermediates and transition states with different energies; how can the whole reaction be summarized by a few adsorption energies? The answer lies in the linear relations of the next two sections.

## 21.2. Scaling Relations

**Definition 21.2.1** In chemisorption on surfaces, the adsorption energies of a series of adsorbed species $\mathrm{AH}_x$ bonded to the surface through the same atom obey the linear relation

$$
\Delta E_{\mathrm{AH}_x} = \gamma(x)\,\Delta E_{\mathrm{A}} + \xi ,
\qquad \gamma(x) \approx \frac{x_{\max} - x}{x_{\max}},
\tag{21.1}
$$
called a **scaling relation**. Here $x_{\max}$ is the maximum number of H atoms that saturates the valence electrons of A, namely 4, 3, and 2 for C, N, and O:

$$
\gamma_{\mathrm{CH}_x} \approx \frac{4 - x}{4}, \qquad \gamma_{\mathrm{NH}_x} \approx \frac{3 - x}{3}, \qquad \gamma_{\mathrm{OH}_x} \approx \frac{2 - x}{2}.
$$

DFT calculations (Abild-Pedersen et al., 2007) show that neither $\gamma$ nor $\xi$ depends on the metal, whereas $\xi$ varies with the adsorption site. The slope is determined by the number of unsaturated valences of A, which can be understood qualitatively from the d-band model.

Consider first a single metal surface (fixed $\varepsilon_{\mathrm{d}}$). In the d-band model ([6.2.20](/6.2.20), Eq. (20.2)), the variation of the adsorption energy $\Delta E = \Delta E_{\mathrm{s}} + \Delta E_{\mathrm{d}}$ with the species $\mathrm{AH}_x$ comes mainly from $\Delta E_{\mathrm{d}}(x) \propto V_{a\mathrm{d}}^2(x)$. If the levels $\lvert a\rangle$ of the adsorbed species that can bond with the surface are regarded as $x_{\max} - x$ mutually orthogonal degenerate states (the valence orbitals of A not saturated by H), then $V_{a\mathrm{d}}^2(x) \propto (x_{\max} - x)/x_{\max}$, so that

$$
\Delta E_{\mathrm{d}}(x) = \frac{x_{\max} - x}{x_{\max}}\,\Delta E_{\mathrm{d}}^{\mathrm{A}} = \gamma(x)\,\Delta E_{\mathrm{d}}^{\mathrm{A}} .
$$
The effect of different metal surfaces (different $\varepsilon_{\mathrm{d}}$) is already contained in $\Delta E_{\mathrm{d}}^{\mathrm{A}}$, so $\gamma(x)$ does not depend on the metal. The adsorption energy of $\mathrm{AH}_x$ can be written $\Delta E_{\mathrm{AH}_x} = \Delta E_{\mathrm{s}}^{\mathrm{AH}_x} + \gamma(x)\,\Delta E_{\mathrm{d}}^{\mathrm{A}}$; comparing with Eq. (21.1),

$$
\xi = \Delta E_{\mathrm{s}}^{\mathrm{AH}_x} - \gamma(x)\big(\Delta E_{\mathrm{A}} - \Delta E_{\mathrm{d}}^{\mathrm{A}}\big) = \Delta E_{\mathrm{s}}^{\mathrm{AH}_x} - \gamma(x)\,\Delta E_{\mathrm{s}}^{\mathrm{A}} .
$$
The basic approximation of the d-band model is that $\Delta E_{\mathrm{s}}^{\mathrm{AH}_x}$ and $\Delta E_{\mathrm{s}}^{\mathrm{A}}$ vary little between metals, so $\xi$ does not depend on the metal either. When the adsorption site changes, $\Delta E_{\mathrm{d}}(x) = \gamma(x)\Delta E_{\mathrm{d}}^{\mathrm{A}}$ still holds and $\gamma(x)$ is unchanged, while $\xi$ may change systematically, producing a constant offset. Note that $\xi$ itself depends strongly on $\gamma(x)$.

Scaling relations also apply to species adsorbed on the metal atoms of metal compound surfaces (oxides, nitrides, sulfides, carbides), for example OH and O on oxides, NH, $\mathrm{NH}_2$, and N on nitrides, and SH and S on sulfides; the slopes again follow $\gamma(x) = (x_{\max} - x)/x_{\max}$ (Fernández et al., 2008).

## 21.3. The BEP Relation and Scaling of Transition-State Energies

### 21.3.1. The BEP Relation

**Definition 21.3.1** For elementary reactions of the same type, the linear relation between the activation energy and the reaction energy

$$
E_{\mathrm{a}} = \alpha\,\Delta E + E_0 \qquad (0 \le \alpha \le 1)
\tag{21.2}
$$
is called the **BEP relation** (after the initials of Brønsted, Evans, and Polanyi).

Brønsted (1928) found a linear free-energy relation between rate constants and acid dissociation constants in acid–base catalysis (the **Brønsted catalysis law**, [6.3.17](/6.3.17)), and Evans and Polanyi (1938) expressed it as a linear relation between activation energy and heat of reaction. It was long assumed that the BEP relation also holds in heterogeneous catalysis, but systematic verification had to wait until theoretical calculations matured around 2000, for example for the dehydrogenation of ethyl to ethylene on different metals (Pallassana and Neurock, 2000) and the dissociation of $\ce{N2}$ (Logadottir et al., 2001). The data for $\ce{N2}$ dissociation show that the BEP relation depends on the reaction site: at the same reaction energy, the activation energy at step sites is much lower than on close-packed faces.

The slope $\alpha$ reflects the position of the transition state along the reaction coordinate: $\alpha \approx 1$ means that the transition state resembles the products (a "late" transition state), so that almost all of a change in the reaction energy is passed on to the barrier, and $\alpha \approx 0$ means that the transition state resembles the reactants. This agrees with the intuition of the **Hammond postulate**.

### 21.3.2. Understanding the BEP Relation from Scaling Relations

Regard the path of elementary reactions in heterogeneous catalysis as a series of adsorbed states S, each consisting of several adsorbed species $\mathrm{A}_i\mathrm{X}_{x_i}$. Taking the bare surface and the gas-phase reactants as the energy reference, the energies of the initial, transition, and final states are all energies of such adsorbed states. The transition state is just a particular adsorbed state, and to first order its energy is linear in the adsorption energies of its constituent species on the surface:

$$
E^{\mathrm{TS}} = \sum_i \gamma_i\,\Delta E^{\mathrm{A}_i} + \xi .
\tag{21.3}
$$
This is called the transition-state scaling relation: $E^{\mathrm{TS}}$ varies linearly with the adsorption energies of specific atoms on different surfaces. The energies $\Delta E_{\mathrm{X}}$ and $\Delta E_{\mathrm{Y}}$ of the initial state X and final state Y are also linear in $\Delta E^{\mathrm{A}_i}$. All three are linear in the same set of $\Delta E^{\mathrm{A}_i}$, and to first order along the reaction coordinate, if the relative position of the transition state is fixed, $E_{\mathrm{a}} = E^{\mathrm{TS}} - \Delta E_{\mathrm{X}}$ and $\Delta E = \Delta E_{\mathrm{Y}} - \Delta E_{\mathrm{X}}$ are naturally linearly related: this is the BEP relation. For dissociation reactions the structure of the transition state is close to that of the dissociated final state and the slope is near 1; reactions on close-packed and stepped surfaces fall on separate lines with different intercepts.

Transition-state scaling and BEP relations have a certain universality. For the dissociation of similar molecules such as $\ce{N2}$, $\ce{O2}$, CO, and NO on transition metals, transition-state energies and dissociation energies $\Delta E_{\mathrm{diss}}$ fall on the same line (Nørskov et al., 2002):

$$
\text{close-packed:}\ E^{\mathrm{TS}} = (0.90 \pm 0.04)\,\Delta E_{\mathrm{diss}} + (2.07 \pm 0.07)\,\mathrm{eV},
\qquad
\text{step:}\ E^{\mathrm{TS}} = (0.87 \pm 0.05)\,\Delta E_{\mathrm{diss}} + (1.34 \pm 0.09)\,\mathrm{eV} ,
$$
which may stem from the similar relative positions of the transition states of these molecules and similar intercepts at the same adsorption sites. Dissociation reactions on the (110) faces of rutile-structured transition-metal oxides obey a similar relation. Another kind of universality is that the transition-state energies of different elementary reactions on the same surface are linear in the adsorption energies of the corresponding intermediates (products). For example, the series of C–C, C–H, C–O, and O–H bond-breaking reactions that may occur during hydrogen production by ethanol reforming on Pt(111) all obey such a relation, so the thermodynamic energy profile of a reaction path can be used to judge selectivity roughly.

## 21.4. Sabatier Analysis and Volcano Curves

With scaling relations and the BEP relation, the performance of surface catalysis can be expressed as a function of a few adsorption energies, which states the Sabatier principle quantitatively.

### 21.4.1. Microkinetics of a Model Reaction

Consider a simple model surface-catalyzed reaction $\ce{A2(g) + 2B(g) -> 2AB(g)}$ consisting of two elementary steps ($*$ denotes a surface active site):

$$
\text{(1)}\ \ce{A2(g) + 2* -> 2A*}, \qquad \text{(2)}\ \ce{A* + B(g) -> AB(g) + *}.
$$
The overall reaction energy $\Delta E$ and the entropies of $\ce{A2}$, B, and AB are fixed and independent of the catalyst; once the temperature and partial pressures are given, the overall Gibbs free energy change $\Delta G$ is also fixed. Changing the catalyst changes the adsorption energy of A, $\Delta E_1$ (the reaction energy of the first step), and the reaction energy of the second step changes with it: $\Delta E_2 = (\Delta E - \Delta E_1)/2$.

**Definition 21.4.1** The method of writing rate equations for every elementary reaction of a mechanism and, combining them with the steady-state condition (or equilibrium conditions for some steps) and conservation of active sites, finding the coverages of the intermediates and the overall reaction rate is called a **microkinetic model**.

Suppose that the reaction is at steady state, so that the concentrations, partial pressures, and coverages are constant, and that the first step is the **rate-determining step**. The overall rate (which may also be regarded as the **turnover frequency**) is

$$
v = k_1 p_{\mathrm{A_2}}\theta_*^2 - k_{-1}\theta_{\mathrm{A}}^2 , \qquad \frac{k_1}{k_{-1}} = K_1 ,
$$
where $\theta_*$ and $\theta_{\mathrm{A}}$ are the fractions of empty and A-covered active sites, $\theta_* + \theta_{\mathrm{A}} = 1$ (partial pressures are expressed in units of $p^\circ$). The second step is comparatively fast and in equilibrium, $p_{\mathrm{AB}}\theta_*/(p_{\mathrm{B}}\theta_{\mathrm{A}}) = K_2$; this is the **pre-equilibrium approximation** applied to a surface. Hence

$$
\theta_{\mathrm{A}} = \frac{p_{\mathrm{AB}}\theta_*}{p_{\mathrm{B}}K_2}, \qquad \theta_* = \left(1 + \frac{p_{\mathrm{AB}}}{p_{\mathrm{B}}K_2}\right)^{-1}.
$$
The overall equilibrium constant is $K = K_1K_2^2$, so $K_2 = \sqrt{K/K_1}$. Substituting into the rate equation,

$$
v = k_1 p_{\mathrm{A_2}}\left(1 + \frac{p_{\mathrm{AB}}}{p_{\mathrm{B}}}\sqrt{\frac{K_1}{K}}\right)^{-2}\left(1 - \frac{p_{\mathrm{AB}}^2}{p_{\mathrm{A_2}}p_{\mathrm{B}}^2K}\right).
\tag{21.4}
$$
Here $K = \mathrm{e}^{-\Delta G/k_{\mathrm{B}}T}$ does not change with the catalyst. What does change are $K_1$ and $k_1$, both determined by $\Delta E_1$:

- $K_1 = \mathrm{e}^{-\Delta G_1/k_{\mathrm{B}}T} = \mathrm{e}^{-\Delta E_1/k_{\mathrm{B}}T}\,\mathrm{e}^{\Delta S_1/k_{\mathrm{B}}}$; neglecting the entropy of adsorbed A, $\Delta S_1 \approx -S(\ce{A2})$ is fixed.
- By the **Eyring equation** ([6.3.16](/6.3.16)), $k_1 = \frac{k_{\mathrm{B}}T}{h}\,\mathrm{e}^{\Delta S^{\ddagger}/k_{\mathrm{B}}}\,\mathrm{e}^{-E_{\mathrm{a}}/k_{\mathrm{B}}T}$, and by the BEP relation $E_{\mathrm{a}} = \alpha\,\Delta E_1 + E_0$, so it too is determined by $\Delta E_1$.

### 21.4.2. Volcano Curves

With the pressures, temperature, $\Delta E$, and gas-phase molecular entropies given, the reaction rate can be computed as a function of $\Delta E_1$.

**Definition 21.4.2** A curve that first rises and then falls, obtained by plotting catalytic activity (turnover frequency, exchange current density, etc., often on a logarithmic scale) against a variable that describes the catalyst, is called a **volcano plot**. The variable used to construct the volcano plot is called a **descriptor**, usually the adsorption energy of a key intermediate.

The result of Eq. (21.4) states the Sabatier principle clearly: for a given reaction, the catalytic activity follows a volcano curve as the catalyst properties vary. If the key intermediate A is adsorbed too strongly ($\Delta E_1$ very negative), $K_1$ is large and $\theta_*$ small, the active sites being occupied by A; if the adsorption is too weak, the BEP relation makes the activation energy of the first step too high and the rate of adsorptive activation too small. The guiding idea of heterogeneous catalyst design is moderate adsorption, with the optimal catalyst at the top of the volcano.

![Volcano curves for the model reaction A₂ + 2B → 2AB (illustrative parameters: ΔE = −1.5 eV, S(A₂) = 2.0 × 10⁻³ eV K⁻¹, first step Ea = 0.9ΔE₁ + 2.0 eV with the transition state losing all the entropy of A₂, second step Ea = 0.9ΔE₂ + 1.2 eV, p(A₂) = p(B) = 1 bar, p(AB) = 0.01 bar): (a) turnover frequency from Eq. (21.4) with the first step rate-determining; the peak shifts toward stronger adsorption with increasing temperature; (b) the two straight lines of the Sabatier analysis at 600 K and their minimum, compared with the model of (a)](./plots/model-volcano.py)

The peak of the volcano shifts with reaction conditions:

- As the temperature rises, the peak shifts toward stronger adsorption and the top region broadens: at high temperature $\theta_*$ does not decrease as readily when $\Delta E_1$ becomes more exothermic, and increasing $k_1$ is more effective.
- Changes in pressure (such as $p_{\mathrm{A_2}}$) have little effect on the peak position, because the pressure does not appear in an exponent.

### 21.4.3. Sabatier Analysis

Dropping the assumption of a rate-determining step gives a simpler and more general volcano curve. Define the approach to equilibrium of each elementary step as $\Gamma_i = Q_i/K_i$ ($Q_i$ being the reaction quotient):

$$
\Gamma_1 = \frac{\theta_{\mathrm{A}}^2}{p_{\mathrm{A_2}}\theta_*^2K_1}, \qquad \Gamma_2 = \frac{p_{\mathrm{AB}}\theta_*}{p_{\mathrm{B}}\theta_{\mathrm{A}}K_2}, \qquad \Gamma = \Gamma_1\Gamma_2^2 = \frac{p_{\mathrm{AB}}^2}{p_{\mathrm{A_2}}p_{\mathrm{B}}^2K} .
$$
The net rates of the two elementary steps can then be written

$$
v_1 = k_1 p_{\mathrm{A_2}}\theta_*^2(1 - \Gamma_1), \qquad v_2 = k_2 p_{\mathrm{B}}\theta_{\mathrm{A}}(1 - \Gamma_2).
$$
If A is adsorbed too strongly, the activation energy of the first step is small and it quickly reaches equilibrium ($\Gamma_1 \approx 1$), the second step becomes rate-determining, and $\theta_{\mathrm{A}} \approx 1$; then $\Gamma_2 \approx \sqrt{\Gamma}$, so $v \approx v_2 \approx k_2p_{\mathrm{B}}(1 - \sqrt{\Gamma})$. If A is adsorbed too weakly, similarly $\theta_* \approx 1$ and $v \approx v_1 \approx k_1p_{\mathrm{A_2}}(1 - \Gamma)$. Far from equilibrium ($\Gamma \ll 1$) both factors representing the reverse reaction are close to 1, and for simplicity we write both as $1 - \Gamma$; for any adsorption strength the overall rate can then be approximated by

$$
v \approx \min\big\{k_1p_{\mathrm{A_2}}(1 - \Gamma),\ k_2p_{\mathrm{B}}(1 - \Gamma)\big\} .
\tag{21.5}
$$

**Definition 21.4.3** The method of obtaining a volcano curve by assuming that each elementary step proceeds at its most favorable coverage with the other steps in equilibrium, and taking the smallest of the maximum rates of the steps as the estimate of the overall rate (Eq. (21.5)), is called **Sabatier analysis**.

In Eq. (21.5), $\lg v$ plotted against $\Delta E_1$ is a volcano made of two straight lines: $k_1$ varies exponentially with $\Delta E_1$ through the BEP relation, and $k_2$ varies exponentially with $\Delta E_2 = (\Delta E - \Delta E_1)/2$ through the BEP relation of the second step, the two slopes having opposite signs. It is an upper bound to the true rate and is very close to the full microkinetic result far from equilibrium ($\Gamma \to 0$); for systems approaching equilibrium ($\Gamma \to 1$), the optimal catalyst requires weaker adsorption. More important, the position of a catalyst on the volcano tells us the rate-determining step: catalysts on the left branch (strong adsorption) are limited by product formation or desorption, and those on the right branch (weak adsorption) by reactant activation.

### 21.4.4. Ammonia Synthesis

The mechanism of ammonia synthesis in the Haber–Bosch process comprises six elementary reactions:

$$
\begin{aligned}
&\text{1: } \ce{N2(g) + 2* -> 2N*}, &&\text{2: } \ce{H2(g) + 2* -> 2H*}, &&\text{3: } \ce{N* + H* -> NH* + *},\\
&\text{4: } \ce{NH* + H* -> NH2* + *}, &&\text{5: } \ce{NH2* + H* -> NH3* + *}, &&\text{6: } \ce{NH3* -> NH3(g) + *}.
\end{aligned}
$$
Free-energy diagrams from DFT calculations show that on Fe, Co, Ni, Ru, Rh, and Pd the rate-determining step is step 1, the dissociation of $\ce{N2}$ (the reaction energy of step 2 is approximately fixed at $-0.3\,\mathrm{eV}$ on all these metals). The overall rate can therefore be written

$$
v = \frac{k_{\mathrm{B}}T}{h}\,\mathrm{e}^{\Delta S^{\ddagger}/k_{\mathrm{B}}}\,\mathrm{e}^{-\Delta E^{\ddagger}/k_{\mathrm{B}}T}\,p_{\mathrm{N_2}}\theta_*^2(1 - \Gamma),
$$
with all other steps in equilibrium. The coverages follow in turn from $\theta_* + \theta_{\mathrm{H}} + \theta_{\mathrm{NH_3}} + \theta_{\mathrm{NH_2}} + \theta_{\mathrm{NH}} + \theta_{\mathrm{N}} = 1$:

$$
\theta_* = \left(1 + \sqrt{K_2p_{\mathrm{H_2}}} + \frac{p_{\mathrm{NH_3}}}{K_6} + \frac{p_{\mathrm{NH_3}}}{\sqrt{K_2p_{\mathrm{H_2}}}\,K_5K_6} + \frac{p_{\mathrm{NH_3}}}{K_2p_{\mathrm{H_2}}K_4K_5K_6} + \frac{p_{\mathrm{NH_3}}}{K_2^{3/2}p_{\mathrm{H_2}}^{3/2}K_3K_4K_5K_6}\right)^{-1}.
$$
Scaling relations express the adsorption energies of $\mathrm{NH}_x$ as linear functions of the adsorption energy $E_{\mathrm{N}}$ of the N atom, and the BEP relation expresses the activation energy $\Delta E^{\ddagger}$ of $\ce{N2}$ dissociation as a linear function of $E_{\mathrm{N}}$ too, so for given reaction conditions the rate is a function of $E_{\mathrm{N}}$ alone. Microkinetic analysis gives a volcano with $E_{\mathrm{N}}$ as the descriptor: Fe- and Ru-based catalysts are closest to the top, and they are indeed the best transition-metal catalysts. The volcano shape can be understood as a competition between the activation energy of step 1 and $\theta_*$: when $E_{\mathrm{N}}$ is too negative, $\theta_*$ is too small ($\mathrm{NH}_x$ and N occupy the active sites), and when $E_{\mathrm{N}}$ is too positive, $\Delta E^{\ddagger}$ is too large and $\ce{N2}$ is hard to dissociate.

The Sabatier principle reflected in the volcano in fact also limits the design of ammonia synthesis catalysts: scaling relations tie the dissociation of $\ce{N2}$ (which needs strong adsorption) and the hydrogenation and desorption of $\mathrm{NH}_x$ (which needs weak adsorption) to the same descriptor, so the activity of a single metal site has an upper limit. The way to break through is to break the scaling relation, for example by introducing a second functional site so that the activation of N and its hydrogenation take place on different sites (composite catalysts of transition metals with LiH and the like are of this kind).

### 21.4.5. CO Methanation and Selectivity Maps

The methanation of CO, $\ce{CO + 3H2 -> CH4 + H2O}$, converts synthesis gas into natural gas. The mechanism can be divided into three parts: CO dissociation (possibly H-assisted), hydrogenation of C to $\ce{CH4}$, and hydrogenation of O to $\ce{H2O}$. The adsorption energies $\Delta E_{\mathrm{C}}$ and $\Delta E_{\mathrm{O}}$ of C and O obey no scaling relation with each other, so two descriptors are needed, giving a two-dimensional volcano surface (activity map). Ru and Co are both near the peak, but industry uses Ni-based catalysts because they are cheap; theory predicted from the activity map that Ni–Fe alloys (such as $\ce{Ni3Fe}$) would be better than Ni, and this was subsequently confirmed by experiment.

For reactions with several products (several reaction paths), a volcano curve or map can be built for each product, and comparing them gives a selectivity map in terms of the descriptors. Besides methane, CO hydrogenation can give methanol, ethanol, and other products; selectivity maps show that no catalyst with high selectivity for $\mathrm{C}_{\ge 2}$ alcohols has yet been found in the descriptor space of the transition metals.

## 21.5. Sabatier Analysis in Electrocatalysis

### 21.5.1. The Computational Hydrogen Electrode and the Nørskov Scheme

Computational electrochemistry plays an important role in the Sabatier analysis of electrocatalysis, and the most common approach is the scheme based on the computational hydrogen electrode proposed by Nørskov and coworkers. The potentials of electrochemical half-reactions are referred to the **standard hydrogen electrode**,

$$
\ce{H+(aq) + e- -> 1/2 H2(g)}, \qquad U = 0\,\mathrm{V} ,
$$
and it is very difficult to compute $\ce{H+(aq)}$ in solution and the electron in the electrode directly.

**Definition 21.5.1** The method of using the equilibrium of the standard hydrogen electrode to replace the free energy of $\ce{H+(aq) + e-}$ at $U = 0\,\mathrm{V}$ (versus SHE, $\mathrm{pH} = 0$) by that of $\tfrac12\ce{H2(g)}$, so that only gas-phase $\ce{H2}$ and adsorbed states need to be computed, is called the **computational hydrogen electrode** (CHE).

For an electrochemical reduction step $\ce{X* + H+ + e- -> XH*}$, the value of $\Delta G(0)$ at $U = 0$ is then equal to $\Delta G$ of the chemical reaction $\ce{X* + 1/2H2(g) -> XH*}$, since the latter is exactly the difference between the former and the SHE half-reaction. At potential $U$ the free energy of the electron changes by $-eU$, so every one-electron reduction step satisfies

$$
\Delta G(U) = \Delta G(0) + eU = \Delta G(U^\circ) - e\eta, \qquad \eta = U^\circ - U .
\tag{21.6}
$$
(For nonzero pH, $k_{\mathrm{B}}T\ln 10\cdot\mathrm{pH}$ is added.) Nørskov further proposed to neglect the kinetics (activation energies) of the elementary electrochemical reactions and consider only the thermodynamics (reaction free energies). Then only adsorption energies are needed, and these obey scaling relations.

**Definition 21.5.2** In the Nørskov scheme, the highest potential (for reduction reactions) at which no elementary electrochemical step is endergonic ($\Delta G_i(U) \le 0$) is called the **limiting potential** $U_{\mathrm{L}}$; the elementary step that limits $U_{\mathrm{L}}$ is called the potential-determining step. The theoretical overpotential is $\eta = U^\circ - U_{\mathrm{L}}$.

Equivalently, at the equilibrium potential $U = U^\circ$ the largest $\Delta G_i(U^\circ)$ among the steps determines the overpotential: $\eta = \max_i \Delta G_i(U^\circ)/e$. This gives a thermodynamic lower bound, which often follows the same trend as experimental overpotentials, because under the BEP relation barriers increase with increasing reaction free energy.

### 21.5.2. The Hydrogen Evolution Reaction

The **hydrogen evolution reaction** is the cathode reaction of hydrogen production by water electrolysis, and its mechanism ([6.3.14](/6.3.14#sec-14.3.5)) comprises

$$
\text{Volmer:}\ \ce{* + H+ + e- -> H*}, \qquad \text{Heyrovsky:}\ \ce{H* + H+ + e- -> H2 + *}, \qquad \text{Tafel:}\ \ce{2H* -> H2 + 2*},
$$
with a single adsorbed intermediate H*. In the Nørskov scheme, the free energies of the Volmer, Tafel, and Heyrovsky steps are all functions of the adsorption free energy $\Delta G_{\mathrm{H^*}}$ of H alone: at $U = 0$ the Volmer step is $\Delta G_{\mathrm{H^*}}$ and the Heyrovsky step $-\Delta G_{\mathrm{H^*}}$ (the Tafel step is $-2\Delta G_{\mathrm{H^*}}$). When $\Delta G_{\mathrm{H^*}} > 0$, the Volmer step (H adsorption) limits activity; when $\Delta G_{\mathrm{H^*}} < 0$, the Tafel or Heyrovsky step (H desorption) does. The optimal HER catalyst therefore requires $\Delta G_{\mathrm{H^*}} \approx 0$, and the position of a catalyst on the volcano tells the potential-determining step.

![Sabatier analysis of electrocatalysis (illustrative values, not data for particular metals): (a) exchange-current volcano from a hydrogen evolution kinetic model with a single intermediate, j₀ ∝ 1/(1 + exp(|ΔG_H*|/kBT)); (b) free-energy diagram of associative four-electron oxygen reduction on a model catalyst at U = 0, at the limiting potential U_L, and at the equilibrium potential 1.23 V; (c) limiting-potential volcano for oxygen reduction from the scaling relations ΔG_OOH* = ΔG_OH* + 3.2 eV and ΔG_O* = 2ΔG_OH*; the lines for the last two steps coincide in this approximation](./plots/electrocatalysis.py)

The computed volcano for HER catalyzed by transition metals (with $\Delta G_{\mathrm{H^*}}$ as descriptor) agrees with measured exchange current densities, with the Pt-group metals near the peak (Nørskov et al., 2005). Note that $\Delta G_{\mathrm{H^*}}$ may depend on the H coverage (the adsorption site may change at high coverage). Computational electrochemistry and Sabatier analysis can be used to design new HER catalysts:

- Surface alloys to tune $\Delta G_{\mathrm{H^*}}$: introducing a guest metal into the surface of a host metal and varying the fraction of guest (1/3, 2/3, or a full monolayer) allows fine adjustment of $\Delta G_{\mathrm{H^*}}$. High-throughput calculations that also considered stability screened hundreds of surface alloys and picked out a Pt surface with 1/3 coverage of Bi, which was confirmed experimentally (Greeley et al., 2006).
- Tuning by strain and defects: in $\ce{MoS2}$ only the edge sites are active, the basal plane binding H too weakly. Introducing S vacancies in the basal plane and applying tensile strain brings $\Delta G_{\mathrm{H^*}}$ close to zero; experiments confirm that about 12.5% S vacancies with 1.35% strain give the best activity (Li et al., 2016).

### 21.5.3. The Oxygen Reduction Reaction

**Definition 21.5.3** The electrode reaction that reduces $\ce{O2}$ to water at the cathode (in acidic solution $\ce{O2 + 4H+ + 4e- -> 2H2O}$, $U^\circ = 1.23\,\mathrm{V}$) is called the **oxygen reduction reaction** (ORR).

$\ce{O2}$ is the most widely used oxidant, and the ORR is the reaction of fuel cell cathodes and metal–air batteries and one of the most important electrochemical processes. Its difficulty is that even on the best Pt catalysts the overpotential is about $0.3\,\mathrm{V}$, and the mechanism and rate-determining step are still debated. There are two classes of possible mechanisms:

| Dissociative mechanism | Associative mechanism |
|---|---|
| $\ce{O2 -> 2O*}$ | $\ce{O2 + H+ + e- -> OOH*}$ |
| $\ce{O* + H+ + e- -> OH*}$ | $\ce{OOH* + H+ + e- -> O* + H2O}$ (or $\ce{-> 2OH*}$) |
| $\ce{OH* + H+ + e- -> H2O}$ | $\ce{O* + H+ + e- -> OH*}$, $\ce{OH* + H+ + e- -> H2O}$ |

Treating the dissociative mechanism with the Nørskov scheme (Nørskov et al., 2004): the computational hydrogen electrode gives $\Delta G(0)$ of each electrochemical step at $U = 0$; for example, $\Delta G$ of $\ce{O* + 1/2H2(g) -> OH*}$ is $\Delta G(0)$ versus SHE of the step $\ce{O* + H+ + e- -> OH*}$. Eq. (21.6) then gives the free-energy diagram at any potential. On Pt(111), at $U^\circ = 1.23\,\mathrm{V}$ the step $\ce{O* + H+ + e- -> OH*}$ has $\Delta G_1 = 0.45\,\mathrm{eV}$, and the highest potential at which no step is endergonic is $U_{\mathrm{L}} = 0.78\,\mathrm{V}$; hence $\eta = 0.45\,\mathrm{V}$, and the potential-determining step is the hydrogenation of O* (that is, O adsorbs too strongly).

The $\Delta G_i$ of all intermediates obey scaling relations with the O adsorption energy $\Delta E_{\mathrm{O}}$, and the activation energy of $\ce{O2}$ dissociation is also a function of $\Delta E_{\mathrm{O}}$ through the BEP relation. A microkinetic analysis on this basis gives a volcano with $\Delta E_{\mathrm{O}}$ as descriptor, which explains why Pt is the best transition-metal ORR catalyst. The volcano also shows finer changes in the potential-determining step: the strong-binding branch is limited by the hydrogenation of O* and OH*; when binding is very weak, the activation energy of $\ce{O2}$ dissociation is too high and the mechanism switches to the associative one, limited by the step that turns $\ce{O2}$ into OOH*. Adsorption of O weakens as the O coverage increases, so the mechanism also switches with potential and $\theta_{\mathrm{O}}$.

The associative mechanism has a general limitation: OOH* and OH* both bind to the surface through an O atom by a single bond, and according to scaling relations their adsorption free energies differ by an approximately catalyst-independent constant, $\Delta G_{\mathrm{OOH^*}} \approx \Delta G_{\mathrm{OH^*}} + 3.2\,\mathrm{eV}$. An ideal four-electron catalyst requires each step to be $1.23\,\mathrm{eV}$, so OOH* and OH* should differ by $2 \times 1.23 = 2.46\,\mathrm{eV}$; the scaling relation fixes the difference at about $3.2\,\mathrm{eV}$. The limiting potential of the ORR on metal surfaces therefore has an upper bound (the volcano top in the figure is about $0.86\,\mathrm{V}$), and the theoretical overpotential cannot be lower than about $0.37\,\mathrm{V}$.

Computational electrochemistry and Sabatier analysis are also used to design new ORR catalysts:

- Alloying to tune $\Delta E_{\mathrm{O}}$: alloys of Pt with early transition metals (such as $\ce{Pt3Y}$ and $\ce{Pt3Sc}$) slightly weaken O adsorption and are also stable because their formation energies are very negative (Greeley et al., 2009).
- Strain to tune $\Delta E_{\mathrm{OH}}$: Pt binds OH slightly more strongly than is optimal, and compressive strain weakens OH adsorption ([6.2.20](/6.2.20#sec-20.4.3)).
- The d-band center as descriptor: the $\varepsilon_{\mathrm{d}}$ of a series of $\ce{Pt3M}$ alloys can be measured by ultraviolet photoelectron spectroscopy, and using the measured $\varepsilon_{\mathrm{d}}$ as descriptor gives an experimental volcano (Stamenkovic et al., 2007). This shows that Sabatier analysis is a practical route to the rational design of catalysts and also explains microscopically why alloying can optimize the performance of Pt.
- Coordination number as descriptor: see the generalized coordination number below.

**Definition 21.5.4** Let site $i$ have $n_i$ neighboring atoms, let the coordination number of neighbor $j$ be $\mathrm{CN}(j)$, and let $\mathrm{CN}_{\max}$ be the maximum coordination number in the bulk (12 for fcc). Then

$$
\overline{\mathrm{CN}}(i) = \sum_{j=1}^{n_i}\frac{\mathrm{CN}(j)}{\mathrm{CN}_{\max}}
$$
is called the **generalized coordination number** of site $i$.

The generalized coordination number weights each neighbor by its own degree of coordination, so it reflects both the direct coordination of the site and the second-neighbor environment; its linear relation with adsorption energies is better than that of the ordinary **coordination number** or of $\varepsilon_{\mathrm{d}}$ (Calle-Vallejo et al., 2014).

**Example 21.5.1** A top-site atom on fcc(111) has 6 in-plane neighbors (each with coordination number 9) and 3 neighbors in the layer below (bulk atoms, coordination number 12):

$$
\overline{\mathrm{CN}} = 6 \times \frac{9}{12} + 3 \times \frac{12}{12} = 7.5 .
$$
The ordinary coordination number of the same atom is 9.

:::

The ORR volcano with the generalized coordination number as descriptor shows that $\overline{\mathrm{CN}} = 7.5$ for Pt(111) lies on the strong-binding side of the peak, while sites with $\overline{\mathrm{CN}}$ of about 8.3 are closest to it. Creating concave sites on Pt surfaces (atoms in cavities have more neighbors, hence a higher generalized coordination number and weaker OH* binding) therefore raises the activity, and this rational design has been confirmed experimentally (Calle-Vallejo et al., 2015).

### 21.5.4. The Oxygen Evolution Reaction

**Definition 21.5.5** The electrode reaction that oxidizes water to $\ce{O2}$ at the anode ($\ce{2H2O -> O2 + 4H+ + 4e-}$) is called the **oxygen evolution reaction** (OER).

The OER is the anode reaction of water electrolysis, artificial photosynthesis, and related processes; its large overpotential is the main source of energy loss. As with the ORR, its mechanism is still debated, for example:

| Water nucleophilic attack mechanism (WHAA) | Intramolecular oxygen coupling mechanism (IMOC) |
|---|---|
| $\ce{* + H2O -> OH* + H+ + e-}$ | $\ce{2* + H2O -> * + OH* + H+ + e-}$ |
| $\ce{OH* -> O* + H+ + e-}$ | $\ce{* + OH* -> * + O* + H+ + e-}$ |
| $\ce{O* + H2O -> OOH* + H+ + e-}$ | $\ce{O* + * + H2O -> O* + OH* + H+ + e-}$ |
| $\ce{OOH* -> * + O2 + H+ + e-}$ | $\ce{O* + OH* -> 2O* + H+ + e-}$, $\ce{2O* -> O2 + 2*}$ |

The OER and ORR share the same intermediates (OH*, O*, OOH*), and the scaling relations between their adsorption energies on metals, rutile-type oxides, and perovskite oxides are also similar (although the suitable catalysts are entirely different). Volcano curves with descriptors such as $\Delta G_{\mathrm{O^*}} - \Delta G_{\mathrm{OH^*}}$ can therefore likewise be built to understand and predict activity, and the scaling relation $\Delta G_{\mathrm{OOH^*}} - \Delta G_{\mathrm{OH^*}} \approx 3.2\,\mathrm{eV}$ likewise gives a lower bound of about $(3.2 - 2.46)/2 \approx 0.37\,\mathrm{V}$ for the theoretical overpotential. Breaking this scaling relation (for example, by making mechanisms such as IMOC that avoid OOH* operate) is one of the main ideas in the design of efficient OER catalysts.

## 21.6. Sintering of Nanocatalysts and Outlook

Sabatier analysis is not used only for activity. Supported metal nanoparticle catalysts sinter, grow, and deactivate under reaction conditions by two mechanisms: particle migration and coalescence (PMC), in which whole particles diffuse over the support and merge, and **Ostwald ripening** (OR), in which atoms detach from small particles and migrate across the support to large ones. Scaling relations and BEP relations also hold for the adsorption and diffusion of metal atoms and particles on support surfaces: the diffusion barrier of an atom on a support is linear in its binding energy to the support, and the adhesion energy of a particle to the support is linear in the binding energy of the atom. The rates of both sintering mechanisms can therefore be written as functions of a single descriptor, the metal atom–support binding energy: if the binding is too weak, particles adhere weakly to the support and easily migrate and coalesce; if it is too strong, atoms easily leave the particles and are stabilized on the support, accelerating Ostwald ripening. A plot of sintering onset temperature against binding energy is a volcano, and supports with intermediate binding strength stabilize nanoparticles best (Hu and Li, 2021).

Frontier orbital theory, the d-band model, scaling relations, the BEP relation, Sabatier analysis, and volcano curves form a set of approximate theories of surface chemistry and are the basis of the rational design of heterogeneous catalysts. Real catalytic processes, however, are also coupled to many complicating factors: applied electric fields and potentials, structural evolution of the catalyst during reaction, and reaction environments such as solvents and gas atmospheres. How to simulate the coupling of these factors on large time and length scales, and how to distill new theoretical understanding from complex simulations, remain open problems. Beyond the research paradigm of "experiment + computation → theory", data-driven methods (high-throughput computation and machine learning) are becoming new tools.

## Summary

| Topic | Key points |
|---|---|
| Scaling relations | $\Delta E_{\mathrm{AH}_x} = \gamma(x)\Delta E_{\mathrm{A}} + \xi$ with $\gamma(x) = (x_{\max} - x)/x_{\max}$ (Definition 21.2.1); $\gamma$ and $\xi$ do not depend on the metal, $\xi$ depends on the site; they follow from $V_{a\mathrm{d}}^2 \propto$ number of unsaturated valences in the d-band model |
| BEP relation | $E_{\mathrm{a}} = \alpha\Delta E + E_0$ (Definition 21.3.1); can be understood from transition-state scaling; $\alpha \approx 0.9$ for dissociation, with a lower intercept at step sites |
| Microkinetics | Rate-determining step + equilibrium for the other steps + site conservation → Eq. (21.4); $K_1$ and $k_1$ are both determined by the descriptor $\Delta E_1$ |
| Volcano curves | Too strong adsorption: active sites occupied; too weak: activation too slow; higher temperature moves the peak toward strong adsorption, pressure has little effect |
| Sabatier analysis | $v \approx \min_i v_i^{\max}$ (Eq. (21.5)), two straight lines; the branch occupied identifies the rate-determining step |
| Ammonia synthesis and methanation | Descriptor $E_{\mathrm{N}}$; Fe and Ru are near the peak; scaling relations limit the maximum activity; methanation needs the two descriptors $\Delta E_{\mathrm{C}}$ and $\Delta E_{\mathrm{O}}$; selectivity maps |
| Electrocatalysis | Computational hydrogen electrode (Definition 21.5.1) and Eq. (21.6); limiting potential and potential-determining step (Definition 21.5.2); optimal $\Delta G_{\mathrm{H^*}} \approx 0$ for HER; Pt is near the peak for ORR, $\eta(\mathrm{Pt}) \approx 0.45\,\mathrm{V}$; the OOH*–OH* scaling relation sets a lower bound on the ORR and OER overpotentials |
| Descriptors | Adsorption energies, d-band center, generalized coordination number (Definition 21.5.4); support binding energy (sintering) |

## Questions

1. From the slopes of Eq. (21.1), if C adsorbs on one metal $0.8\,\mathrm{eV}$ more strongly than on another, by how much do the adsorption energies of $\mathrm{CH}_3$ and $\mathrm{CH}$ differ? Why is $\mathrm{CH}_3$ the least sensitive to the metal?

   **Answer** $\gamma_{\mathrm{CH}_3} = 1/4$ and $\gamma_{\mathrm{CH}} = 3/4$, so the adsorption energies of $\mathrm{CH}_3$ differ by about $0.2\,\mathrm{eV}$ and those of $\mathrm{CH}$ by about $0.6\,\mathrm{eV}$. The C in $\mathrm{CH}_3$ has only one unsaturated valence left, the states coupling to the d band amount to only a quarter of those of a C atom, and $\Delta E_{\mathrm{d}}$ is only a quarter as large; differences between metals come precisely from $\Delta E_{\mathrm{d}}$.

2. Starting from Eq. (21.4), derive the slopes of $\lg v$ with respect to $\Delta E_1$ in the strong- and weak-adsorption limits.

   **Answer** For weak adsorption ($K_1$ small), $\theta_* \approx 1$ and $v \approx k_1p_{\mathrm{A_2}}(1 - \Gamma)$, so $\ln v = -\alpha\Delta E_1/k_{\mathrm{B}}T + \text{const}$ and the slope is $-\alpha/(k_{\mathrm{B}}T\ln 10)$ (the more positive $\Delta E_1$, the slower the reaction). For strong adsorption, $\theta_* \approx \frac{p_{\mathrm{B}}}{p_{\mathrm{AB}}}\sqrt{K/K_1}$, $\theta_*^2 \propto K_1^{-1} \propto \mathrm{e}^{\Delta E_1/k_{\mathrm{B}}T}$, and $v \propto k_1\theta_*^2 \propto \mathrm{e}^{(1 - \alpha)\Delta E_1/k_{\mathrm{B}}T}$, so the slope is $(1 - \alpha)/(k_{\mathrm{B}}T\ln 10) > 0$ (the more negative $\Delta E_1$, the slower the reaction). If adsorption is so strong that the activation energy has dropped to zero, $k_1$ no longer changes and the slope increases to $1/(k_{\mathrm{B}}T\ln 10)$, which is the case at the far end of the left branch in the figure. The slopes of the two branches have opposite signs, which forms the volcano; as the temperature rises, both slopes decrease in magnitude and the top region broadens.

3. Using the computational hydrogen electrode, which is the potential-determining step of hydrogen evolution on a surface with $\Delta G_{\mathrm{H^*}} = -0.3\,\mathrm{eV}$? How negative must the potential be for no step to be endergonic?

   **Answer** At $U = 0$ the Volmer step has $\Delta G = -0.3\,\mathrm{eV}$ (exergonic) and the Heyrovsky step $\Delta G = +0.3\,\mathrm{eV}$ (endergonic), so the potential-determining step is the Heyrovsky step (H desorption). For a reduction step $\Delta G(U) = \Delta G(0) + eU$, and $0.3\,\mathrm{eV} + eU \le 0$ requires $U \le -0.3\,\mathrm{V}$, a theoretical overpotential of $0.3\,\mathrm{V}$. This surface adsorbs H too strongly and lies on the left branch of the volcano.

4. Explain why scaling relations are both the basis of Sabatier analysis and a limitation on catalyst optimization. Give one idea for breaking them.

   **Answer** Scaling relations reduce the energies of the many intermediates and transition states to one or two descriptors, which is what allows the activity to be plotted as a function of descriptors and the volcano top to be found; this is the premise of Sabatier analysis. But the same relations tie together the requirements of different steps: in ammonia synthesis, $\ce{N2}$ dissociation needs strong adsorption and $\mathrm{NH}_x$ desorption needs weak adsorption; in the ORR and OER, the difference in adsorption energy between OOH* and OH* is fixed at about $3.2\,\mathrm{eV}$. Hence even a catalyst sitting exactly at the volcano top has a limited activity. Ways of breaking them are to let different intermediates adsorb on different types of sites (bifunctional sites, composites of transition metals with LiH, cooperation between single atoms and supports), to change the mechanism so as to bypass the constrained intermediate (such as lattice-oxygen or IMOC mechanisms for the OER), or to change the environment of the intermediates (solvation, confinement, external fields) so as to shift the intercept $\xi$.

5. Calculate the generalized coordination number of a top-site atom on fcc(100), compare it with fcc(111), and decide on which face OH adsorbs more strongly.

   **Answer** A surface atom on fcc(100) has 4 in-plane neighbors (each with coordination number 8) and 4 neighbors in the layer below (bulk, coordination number 12), so $\overline{\mathrm{CN}} = 4 \times 8/12 + 4 \times 12/12 \approx 6.67$, lower than the 7.5 of (111). The lower the generalized coordination number, the stronger the adsorption, so OH adsorbs more strongly on (100). Since Pt already binds slightly too strongly, this implies that the ORR activity of Pt(100) is lower than that of Pt(111), in agreement with experiments in perchloric acid solution.
