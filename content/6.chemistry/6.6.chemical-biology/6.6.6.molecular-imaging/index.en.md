---
title: The Chemistry of Molecular Imaging
description: How chemistry creates contrast for imaging molecules in living systems, from fluorophore design and the spirocyclization switch, fluorogenic and reaction-based probes, biosensors, alkyne tags for stimulated Raman scattering, gadolinium chelates for magnetic resonance, and the radiochemistry of PET tracers.
---

An image of a molecule is only as good as the contrast that chemistry gives it. A cell is nearly transparent and nearly uniform in its absorption of light, x-rays and radio waves, so almost everything we see of a protein, a metabolite or an enzyme activity exists because someone attached a group to it, designed a reagent that changes in its presence, or labeled a compound with a radioactive atom. What differs between imaging modalities is the physical signal, which is chosen to fit the question: light for single cells, radiofrequency fields for deep tissue with soft-tissue contrast, positrons for the whole body at picomolar sensitivity. The chemistry that must be provided in each case is the subject of this chapter.

The physics of **fluorescence**, the optics of microscopes and the principles of nuclear magnetic resonance are not repeated: fluorescence, quenching and Förster energy transfer are in [6.4.10](/6.4.10), microscopy and super-resolution in [6.4.10](/6.4.10#sec-10.4.3), [7.3.2](/7.3.2) and [7.6.12](/7.6.12), Raman scattering in [6.4.11](/6.4.11), and magnetic resonance in [6.4.12](/6.4.12). Here the starting point is the molecule: how a fluorophore is built and switched, how a probe can be made to report an enzyme or an ion, how bonds can be made to give vibrational contrast, how a metal ion is held in a chelate for magnetic resonance or positron emission tomography, and how a radioactive atom is attached to a tracer in minutes. The attachment of a probe to a chosen biomolecule uses the reactions of [6.6.2](/6.6.2) and [6.6.3](/6.6.3).

## 6.1. Modalities and What Chemistry Must Supply

Each modality has a signal that is generated, detected and distinguished from background in its own way, and each therefore sets a different problem for the chemist.

| Modality | Signal | Contrast must come from | Typical resolution | Typical detection limit for the probe (orders of magnitude) |
|---|---|---|---|---|
| Fluorescence | emitted photon after excitation | fluorophore, fluorogenic switch, fluorescent protein | $0.02$–$0.3\,\mu\mathrm{m}$ (microscopy); mm (in vivo) | $10^{-9}$ to $10^{-6}\,\mathrm{M}$ |
| Stimulated Raman scattering | vibrational resonance of a bond | the bond: C–H, or a tag in the silent region | about $0.3\,\mu\mathrm{m}$ | $10^{-5}$ to $10^{-3}\,\mathrm{M}$ |
| Magnetic resonance | proton relaxation of water | paramagnetic or superparamagnetic ion; $^{19}\mathrm{F}$ | about $0.1$–$1\,\mathrm{mm}$ | $10^{-5}$ to $10^{-3}\,\mathrm{M}$ |
| Positron emission tomography | two $511\,\mathrm{keV}$ photons from positron annihilation | a radionuclide on a tracer | about $1$–$5\,\mathrm{mm}$ | $10^{-12}$ to $10^{-9}\,\mathrm{M}$ |

The detection limits explain the division of labor. In PET each decaying nucleus is counted individually and none of the signal is lost to a background of the tissue, whereas in magnetic resonance the contrast agent works indirectly by changing the relaxation of the abundant water protons and must be present at micromolar to millimolar concentrations. A PET tracer is therefore given in picomole to nanomole amounts that cannot perturb the biochemistry (the tracer principle), while an MRI contrast agent is a drug in the full sense, given in gram quantities and subject to the demands of toxicity. Fluorescence lies in between and has the greatest flexibility of design, because a molecule can be built so that its fluorescence depends on what it meets.

## 6.2. The Chemistry of Fluorophores

### 6.2.1. Dye Families

A fluorophore is a rigid, conjugated system with a high absorption coefficient, a high quantum yield and good photostability ([6.4.10](/6.4.10#sec-10.1.4)). Chemical biology uses a handful of core structures, each with a characteristic strength.

| Class | Core | Emission range | Distinguishing features |
|---|---|---|---|
| Coumarins | benzopyran-2-one with 7-amino or 7-hydroxy | $400$–$500\,\mathrm{nm}$ | small; sensitive to substituents, so used for fluorogenic switches |
| Fluoresceins | xanthene with a phenolate | about $520\,\mathrm{nm}$ | bright, but the phenol with $\mathrm{p}K_{\mathrm{a}} \approx 6.4$ makes the signal pH dependent; photobleaches quickly |
| Rhodamines | xanthene with two amino groups | $550$–$620\,\mathrm{nm}$ | photostable, cationic; the spirocyclization switch (Section 6.2.2) |
| BODIPY | boron dipyrromethene | $500$–$650\,\mathrm{nm}$ | narrow emission, $\Phi$ near 1, neutral and hydrophobic, insensitive to pH and polarity |
| Cyanines (Cy3, Cy5, Cy7) | two indolenines linked by a polymethine | $570$–$800\,\mathrm{nm}$ | extinction above $10^5\,\mathrm{L\,mol^{-1}\,cm^{-1}}$; sulfonated for water solubility; reactive chain |
| Silicon rhodamines | rhodamine with Si in place of the bridging O | $650$–$680\,\mathrm{nm}$ | far red, cell permeable, spirocyclizing |

```smiles
O=C1OC2(c3ccccc13)c1ccc(O)cc1Oc1cc(O)ccc12 fluorescein
CC1(C)c2ccccc2N(CC)C1=CC=CC=CC1=[N+](CC)c2ccccc2C1(C)C Cy5 (core)
[B-]1(F)(F)n2cccc2C=C2C=CC=[N+]12 BODIPY (core)
CN(C)c1ccc2c(c1)[Si](C)(C)c1cc(N(C)C)ccc1C2c1ccccc1C(=O)O silicon rhodamine (leuco form)
```

The color is set by the length of the conjugated system and by the push–pull character of the donor and acceptor groups. In a cyanine each additional vinylene group adds about $100\,\mathrm{nm}$ to the absorption maximum, so Cy3, Cy5 and Cy7 (three, five and seven methine carbons) absorb near 550, 650 and 750 nm. Replacing the bridging oxygen of a rhodamine by silicon lowers the energy of the LUMO through the interaction of the $\sigma^*$ orbitals of the Si–C bonds with the $\pi^*$ orbital of the chromophore, which shifts the spectrum by about $90\,\mathrm{nm}$ to the red without enlarging the chromophore.

The brightness of a dye depends not only on its absorption but on how few other ways the excited state has to lose energy. In tetramethylrhodamine the dimethylamino groups rotate in the excited state and the molecule decays through a twisted intramolecular charge-transfer state without light; replacing the dimethylamino by an azetidine ring, whose strain raises the barrier to twisting, raised the quantum yield from about $0.4$ to about $0.9$ in the Janelia Fluor dyes. This is the same logic of rigidity as in [6.4.10](/6.4.10#sec-10.1.4), applied to a substituent.

### 6.2.2. Spirocyclization

A rhodamine that carries a 2-carboxyphenyl group on the central carbon exists in two forms in equilibrium.

**Definition 6.2.1 (Spirocyclization)** The intramolecular ring closure in which the carboxylate of a rhodamine adds to the electrophilic central carbon of the xanthene and forms a lactone, so that the carbon becomes sp$^3$ and the conjugation of the chromophore is interrupted, is called **spirocyclization**: the closed spirolactone is colorless and nonfluorescent, the open zwitterion is colored and fluorescent.

![The spirocyclization switch of a rhodamine. The closed spirolactone has an sp3 central carbon and two isolated aminoaryl groups, so that it is colorless, dark and neutral enough to enter cells; the open zwitterion has the fully conjugated xanthene and absorbs and emits in the visible. The equilibrium is shifted to the open form by polar and acidic surroundings and by binding to a target that stabilizes it.](./plots/rhodamine-spirocycle.py)

The position of the equilibrium, $K_{\mathrm{L\text{–}Z}} = [\text{open}]/[\text{closed}]$, is a design parameter. Electron-withdrawing substituents on the xanthene make the central carbon more electrophilic and favor the closed form; silicon in place of oxygen does the same. By tuning the substituents, a dye can be built that is almost entirely closed (and so dark and cell permeable) in water, yet opens when it binds to its target and finds itself in a less polar, protein environment. If $K_{\mathrm{L\text{–}Z}} = 10^{-3}$ in buffer, the fraction of dye in the fluorescent form is $K/(1+K) \approx 10^{-3}$; if binding raises the constant to $10$, the fraction becomes $0.91$, a turn-on of nearly a thousand-fold from a change of constant of $10^4$. Dyes of this type bind to DNA, to tubulin or to actin through a ligand, or are attached covalently to a HaloTag ([6.6.3](/6.6.3)), and give a signal from living cells with no wash. Because a small fraction of the dye is always open, spirocyclizing dyes also blink spontaneously, which is exploited for single-molecule localization microscopy (Section 6.4.2).

### 6.2.3. Far-Red and Near-Infrared Dyes

Living tissue absorbs light below $600\,\mathrm{nm}$ (hemoglobin), above $950\,\mathrm{nm}$ (water), and scatters all of it. Imaging in animals therefore uses windows in the near-infrared: NIR-I ($650$–$950\,\mathrm{nm}$), where cyanines and silicon rhodamines emit, and NIR-II ($1000$–$1350\,\mathrm{nm}$), where scattering falls further and imaging depths of several millimeters become possible.

![Emission bands of representative fluorophore classes (Gaussian approximations with typical peak wavelengths and widths) and the near-infrared tissue windows (approximate boundaries). Dyes for deep imaging must lie in the shaded windows.](./plots/emission-windows.py)

The chemical challenges rise with wavelength. Longer polymethine chains are less stable and more prone to attack by oxygen species; the quantum yields fall, because the energy gap law makes vibrational deactivation faster as the gap shrinks (NIR-II dyes in water typically have yields of a few percent or less); and large, hydrophobic dyes stick to proteins. Sulfonation, PEGylation and the design of donor–acceptor–donor chromophores with a rigid core are the responses. Photostability is limited by the triplet state: an excited dye that crosses into the triplet reacts with oxygen to form singlet oxygen and radicals that destroy the chromophore (photobleaching), so oxygen scavengers, triplet-state quenchers and deuteration are used where long observation is needed.

## 6.3. Probe Design

### 6.3.1. Getting to the Place

Before a probe can report, it has to reach its target, and the principles of distribution are those of medicinal chemistry. A lipophilic cation (a triphenylphosphonium or a delocalized rhodamine) is driven into mitochondria by the membrane potential, which is negative on the inside; a weakly basic amine with a $\mathrm{p}K_{\mathrm{a}}$ near 6 to 7 (a morpholine) is protonated and trapped in acidic lysosomes; a lipid conjugate marks membranes; a Hoechst-type minor-groove binder stains DNA. Carboxylic acids and charged dyes do not cross membranes, a barrier that is removed by masking the acids as acetoxymethyl esters, which esterases in the cell cleave to release the trapped anion, or bypassed by using a small, uncharged bioorthogonal handle and attaching the dye after it has reached its target ([6.6.2](/6.6.2)).

### 6.3.2. Making Fluorescence Depend on the Target

A label that is always bright must be removed from the background by washing. A probe whose brightness changes on encountering the target is more powerful.

**Definition 6.3.1 (Fluorogenic Probe)** A molecule that is nonfluorescent or weakly fluorescent until it reacts with, binds to or is converted by its target, and so reports the target by an increase of its fluorescence, is called a **fluorogenic probe**.

Five mechanisms account for almost all designs.

| Mechanism | How the dark state arises | How the signal is switched on | Example |
|---|---|---|---|
| Photoinduced electron transfer (PET) | an electron-rich group transfers an electron to the excited fluorophore | the donor is protonated, bound or oxidized, so the transfer is blocked | pH indicators; metal ion sensors with an amine receptor |
| Förster resonance energy transfer (FRET), or contact quenching | a quencher near the fluorophore absorbs its energy | the quencher is cut away or moved | protease substrates with a donor and a quencher on either side of the cleaved bond |
| Spirocyclization or other ring closure | the chromophore is interrupted by an intramolecular bond | the ring opens | the rhodamine switch of Section 6.2.2 |
| Restricted motion or polarity change | a rotor dissipates the energy as motion; or the dye is quenched by water | binding or viscosity immobilizes the rotor; a nonpolar site excludes water | rotor dyes; solvatochromic dyes of the Nile red type |
| Unmasking | a protecting group blocks the fluorophore | an enzyme or reagent removes it | fluorescein diacetate and esterases |

Which one to choose depends on the target and the required speed. PET and unmasking designs are small and give large turn-on from a single bond change but can be sensitive to pH and to the redox environment; FRET-quenched peptides can be built for any protease with a known cleavage site and are the standard of enzyme assays; spirocyclizing and rotor dyes change with the environment and therefore with binding, so they suit proteins and nucleic acids.

### 6.3.3. Fluorogenic Bioorthogonal Reactions

The click reactions of [6.6.2](/6.6.2) can be made to switch on a dye as they proceed, which removes the wash step for labeling inside a living cell. In the copper-catalyzed cycloaddition, an azide on a coumarin quenches it through electron transfer from the azide, while the triazole that results is fluorescent:

```smiles
[N-]=[N+]=Nc1cc2ccc(O)cc2oc1=O 3-azido-7-hydroxycoumarin (dark)
Oc1ccc2cc(-n3cc(CC)nn3)c(=O)oc2c1 its triazole after cycloaddition with an alkyne (fluorescent)
```

A more general solution takes advantage of the 1,2,4,5-tetrazine, which is itself colored (a weak $n\to\pi^*$ absorption near $520$–$540\,\mathrm{nm}$) and quenches a fluorophore attached to it by energy transfer through bonds and through space. The inverse-electron-demand Diels–Alder reaction with a strained alkene ([6.5.12](/6.5.12#sec-12.4.4)) converts the tetrazine into a dihydropyridazine and removes the quenching, with turn-on ratios of tens to hundreds of times for blue-to-green dyes, and rate constants of $10^3$ to $10^6\,\mathrm{L\,mol^{-1}\,s^{-1}}$, so that nanomolar concentrations suffice. The distance requirement of the quenching is why such fluorogens are built with the tetrazine directly conjugated to the dye.

### 6.3.4. Reaction-Based Probes

Some analytes are neither ions that can be bound reversibly nor proteins that can be recognized through a pocket: reactive oxygen species and hydrogen sulfide are small and reactive. For these the chemistry of the analyte itself provides the selectivity.

**Definition 6.3.2 (Reaction-Based Probe)** A fluorogenic probe whose response is based on an irreversible chemical reaction between the probe and the analyte, in which a group that suppresses the fluorescence is removed or converted, is called a **reaction-based probe**.

```smiles
OB(O)c1ccc2ccc(=O)oc2c1>>Oc1ccc2ccc(=O)oc2c1 hydrogen peroxide: arylboronic acid to phenol
[N-]=[N+]=Nc1ccc2ccc(=O)oc2c1>>Nc1ccc2ccc(=O)oc2c1 hydrogen sulfide: azide to amine
```

Hydrogen peroxide reacts with an arylboronic acid or ester, which is dark because the boron-bound carbon withdraws electrons, by addition to boron followed by migration of the aryl group from boron to oxygen, much like a Baeyer–Villiger oxidation ([6.5.17](/6.5.17)); hydrolysis then releases the free phenol, which is the fluorescent dye. The selectivity over other oxidants (superoxide, hypochlorite, peroxynitrite, which also react with boronates) is not complete, and kinetics matter: the rate constant for the oxidation by hydrogen peroxide is only of the order of $1\,\mathrm{L\,mol^{-1}\,s^{-1}}$, so minutes are needed. Hydrogen sulfide is reduced by an aryl azide to an amine in a Staudinger-like reaction ([6.5.26](/6.5.26)); the problem of selectivity here is that cellular glutathione is present at millimolar concentration while sulfide is at micromolar concentration or lower, so that a probe must react with the minor nucleophile specifically; azide reduction does so because thiols do not reduce azides under physiological conditions.

An irreversible probe integrates: its signal records the total exposure and not the instantaneous concentration. This is useful for accumulating a small flux and wrong for following a transient of seconds, where a reversible indicator is required. Many ion indicators are reversible for this reason, and so are protein-based sensors.

### 6.3.5. Genetically Encoded and Chemogenetic Sensors

Proteins can be turned into sensors by the same principles. A calcium indicator of the GCaMP type fuses calmodulin and its target peptide to a circularly permuted fluorescent protein, so that calcium binding changes the protonation state of the chromophore. A **FRET** biosensor connects donor and acceptor fluorescent proteins through a domain that changes shape on binding or modification; in kinase reporters a substrate sequence and a phosphopeptide-binding domain are placed between them, so that phosphorylation of the substrate makes the two domains bind each other and increases the transfer. The FRET efficiency $E = 1/[1 + (r/R_0)^6]$ ([6.4.10](/6.4.10#sec-10.3.4)) varies most steeply near $r = R_0$, so a sensor is most sensitive if its two states lie on either side of the Förster radius.

![A FRET biosensor. A: the efficiency of energy transfer against distance for $R_0 = 5.0\,\mathrm{nm}$; a sensor switching between 6.5 nm (open) and 4.0 nm (closed) goes from $E = 0.17$ to $E = 0.79$. B: the acceptor-to-donor emission ratio of this sensor for three values of the orientation factor $\kappa^2$, which sets $R_0 \propto (\kappa^2)^{1/6}$; the relative change between the two states is large in all cases, but the absolute ratio depends on the unknown relative orientation.](./plots/fret-sensor.py)

The hybrids of chemistry and genetics are the most recent development. A synthetic dye can be attached to a protein sensor through a self-labeling tag ([6.6.3](/6.6.3)), so that the sensing domain is genetically encoded but the optical properties are those of the best synthetic dye: voltage indicators in which a HaloTag with a rhodamine dye is coupled to a rhodopsin that quenches the dye according to membrane potential are brighter and more photostable than purely protein-based ones.

## 6.4. Interface with Microscopy

### 6.4.1. Ratio, Lifetime and Sorting

Because the absolute intensity of a probe in a cell depends on its concentration, the path length and photobleaching, quantitative sensors are read out as ratios: the ratio of acceptor to donor emission of a FRET sensor, or the ratio of intensities at two excitation wavelengths (as for fura-2, [6.4.10](/6.4.10#sec-10.4.4)). Fluorescence lifetime imaging records the decay time of the donor (which is shortened by FRET) and avoids the dependence on concentration altogether ([6.4.10](/6.4.10#sec-10.3.3)). In flow cytometry and fluorescence-activated cell sorting, a probe gives a fluorescence signal per cell, and chemistry sets which signals can be separated: each dye needs a distinct excitation and emission band, which is why the spectra of [Section 6.2.3](#sec-6.2.3) matter. Panels of more than ten colors are limited by spectral overlap and compensation.

### 6.4.2. Dyes for Single-Molecule Localization

Super-resolution by localization ([7.6.12](/7.6.12)) needs molecules that can be switched between a dark and a bright state, and these properties are chemical. Cyanine dyes such as Cy5 and Alexa Fluor 647 are driven into a dark state by thiols: a thiolate adds to the polymethine chain and breaks the conjugation, and the dye returns to the fluorescent state slowly, with light or by oxidation, so that in the presence of a thiol such as mercaptoethylamine a field of dyes blinks stochastically. Photoactivatable dyes have a caged, nonfluorescent form, for example a rhodamine blocked by a photolabile group or a diazoketone that is converted into the dye by ultraviolet light. Spirocyclizing dyes of the type of [Section 6.2.2](#sec-6.2.2) blink without any additive because of their equilibrium, which makes them useful in living cells. In DNA-PAINT, the dye is attached to a short oligonucleotide that binds transiently to a complementary strand on the target; blinking comes from the binding kinetics ($k_{\mathrm{on}}$ and $k_{\mathrm{off}}$ tuned by the length of the duplex) and not from the photophysics of the dye, so that the dye can be replaced as it bleaches.

## 6.5. Vibrational Imaging

### 6.5.1. Stimulated Raman Scattering

Raman scattering reports the vibration of a bond without a label ([6.4.11](/6.4.11#sec-11.5.1)), but spontaneous Raman scattering is so weak that imaging takes minutes per frame: the cross-section of a bond is of the order of $10^{-30}\,\mathrm{cm^2}$, some fourteen orders of magnitude below the absorption cross-section of a fluorophore.

**Definition 6.5.1 (Stimulated Raman Scattering)** The process in which two laser beams, a pump at frequency $\omega_{\mathrm{p}}$ and a Stokes beam at $\omega_{\mathrm{S}}$, are applied to a sample so that their difference $\omega_{\mathrm{p}} - \omega_{\mathrm{S}}$ matches a molecular vibrational frequency $\Omega$, and the vibration is driven coherently, giving a gain of Stokes photons and an equal loss of pump photons, is called **stimulated Raman scattering** (SRS).

The effect is stimulated: the rate of the transition is proportional to the number of Stokes photons already present, so the signal increases by many orders of magnitude over the spontaneous process. It is detected as a small change of the intensity of one of the beams (typically a fractional change of $10^{-5}$ to $10^{-7}$), recovered by modulating the other beam and demodulating with a lock-in amplifier. Two properties distinguish SRS from the older coherent anti-Stokes Raman technique: the signal is linear in the concentration of the vibrating bonds, and it has no nonresonant background, so that the image has the contrast of a spontaneous Raman spectrum (Freudiger and coworkers, Xie laboratory, 2008). With the CH$_2$ stretch near $2850\,\mathrm{cm^{-1}}$, SRS gives label-free images of lipid in tissue at video rate.

### 6.5.2. Bioorthogonal Raman Tags

Most biological molecules contain many C–H bonds, so the C–H region does not tell one molecule from another. The cell is nearly empty, however, between about $1800$ and $2800\,\mathrm{cm^{-1}}$, a region in which only a few vibrations occur:

| Bond | Wavenumber / $\mathrm{cm^{-1}}$ | Example tag |
|---|---|---|
| terminal alkyne C≡C | about 2120 | ethynyl groups: EdU, 5-ethynyluridine, homopropargylglycine, alkyne fatty acids |
| internal or conjugated alkyne | 2200–2250 | aryl alkynes (stronger) |
| nitrile C≡N | about 2220 | nitrile-containing drugs |
| azide | about 2100 | azido sugars and amino acids |
| C–D | 2100–2200 | deuterated amino acids, glucose, fatty acids; heavy water labeling |

An alkyne is only two atoms, and so it is the smallest chemical tag that is also invisible to the cell's enzymes: alkyne analogs of nucleosides, amino acids, choline, fatty acids and glucose are incorporated by the cell's own machinery ([6.6.2](/6.6.2)). The cost is sensitivity, with a detection limit around tens of micromolar to the millimolar range for a plain alkyne, against nanomolar for a fluorophore. The sensitivity can be raised by extending the conjugation (aryl and conjugated alkynes have stronger signals), by working near an electronic resonance of the tag (electronic pre-resonance), and by using several tags in one molecule, and these strategies have given palettes of more than a dozen separate colors in the silent region. Deuterium takes advantage of the same window without any change to the structure, and metabolic labeling with heavy water or deuterated precursors has been used to image synthesis of lipids, proteins and DNA in living tissue. The decision between a fluorophore and an alkyne is therefore one of size against sensitivity: a dye of 30 or more atoms changes how a small metabolite is taken up and processed, while a two-atom tag may not.

## 6.6. Contrast Agents for Magnetic Resonance

**Magnetic resonance imaging** detects the $^1\mathrm{H}$ signal of tissue water, and the contrast between tissues arises mostly from differences in relaxation time ([6.4.12](/6.4.12#sec-12.6.2)). A contrast agent is a substance that shortens these times where it accumulates.

**Definition 6.6.1 (Contrast Agent)** A substance administered to increase the difference in the signal between tissues in an imaging method, which in magnetic resonance is a paramagnetic or superparamagnetic compound that shortens the relaxation times of water protons, is called a **contrast agent**.

### 6.6.1. Relaxivity

The efficiency of an agent is its relaxivity.

**Formula 6.6.1 (Relaxivity)** In the presence of a contrast agent of concentration $c$, the longitudinal relaxation rate of water protons is
$$
\frac{1}{T_1} = \frac{1}{T_{1,0}} + r_1 c, \tag{6.1}
$$
where $T_{1,0}$ is the relaxation time without the agent and $r_1$, in $\mathrm{mM^{-1}\,s^{-1}}$, is the longitudinal relaxivity of the agent (similarly $r_2$ for $1/T_2$).

Gadolinium(III) is the standard because it has seven unpaired $4f$ electrons, the maximum for a stable ion, and a long electronic relaxation time. Its action is through water molecules directly coordinated to the ion (inner sphere): the dipole–dipole interaction of a proton of such a water with the large electron spin is strong, and exchange of the bound water with the bulk transfers the effect to the large pool of water. The Solomon–Bloembergen description gives $r_1$ in terms of the number $q$ of inner-sphere waters, the residence time $\tau_{\mathrm{m}}$ of the water, the distance $r$ between Gd and the proton, and the correlation time $\tau_{\mathrm{c}}$ of the dipolar interaction, $1/\tau_{\mathrm{c}} = 1/\tau_{\mathrm{R}} + 1/\tau_{\mathrm{m}} + 1/T_{1\mathrm{e}}$, in which $\tau_{\mathrm{R}}$ is the rotational correlation time of the complex and $T_{1\mathrm{e}}$ the electronic relaxation time. Each of these quantities is a handle for chemical design: $q$ is set by the coordination number of the ligand, $\tau_{\mathrm{m}}$ by its charge and steric hindrance at the water site, and $\tau_{\mathrm{R}}$ by its size.

![Inner-sphere relaxivity of a Gd(III) chelate with one coordinated water, from the Solomon–Bloembergen equation with illustrative parameters (Gd–H distance 3.1 Å, water residence time 200 ns, electronic relaxation time fixed at 3 ns; outer-sphere contribution neglected). A small chelate tumbles in about 70 ps and relaxes poorly; slowing the rotation, by binding to a protein or attaching to a nanoparticle, raises $r_1$ several-fold at clinical field strengths. The field dependence of the electronic relaxation is not included, so the high-field curves overestimate the fall at slow tumbling.](./plots/mri-relaxivity.py)

Clinical agents with small, fast-tumbling chelates have $r_1 \approx 3$–$5\,\mathrm{mM^{-1}\,s^{-1}}$ at $1.5\,\mathrm{T}$, of which the inner sphere provides about half. The figure shows why binding the chelate to a large molecule helps: an agent that binds noncovalently to serum albumin, or one attached to a polymer or a nanoparticle, tumbles slowly and gains several-fold in relaxivity, which allows a lower dose and contrast that persists in the blood.

### 6.6.2. Chelate Design and Safety

The free gadolinium ion is toxic. Its radius (about $1.05\,\text{Å}$) is similar to that of calcium, so it blocks calcium channels and binds to the calcium sites of proteins, and it precipitates as the phosphate. The agent therefore has to hold the ion with very high stability, and two kinds of stability are not the same: the thermodynamic stability constant (of the order of $10^{22}$ to $10^{25}$ for the clinically used ligands) governs the equilibrium, and the kinetic inertness, the slowness with which the ion dissociates, governs what happens during the hours that the agent is in the body, in the presence of competing ions ($\ce{Zn^2+}$, $\ce{Cu^2+}$) and phosphate.

```smiles
OC(=O)CN(CCN(CC(O)=O)CC(O)=O)CCN(CC(O)=O)CC(O)=O DTPA (linear, octadentate)
OC(=O)CN1CCN(CC(O)=O)CCN(CC(O)=O)CCN(CC(O)=O)CC1 DOTA (macrocyclic, octadentate)
```

Both ligands are octadentate, with four nitrogen and four carboxylate oxygen donors, which leaves one site of the nine-coordinate gadolinium for a water molecule ($q = 1$). The macrocycle DOTA pre-organizes the donors in a cage and the ion dissociates from it extremely slowly (half-lives of years under physiological conditions), whereas the open-chain DTPA lets the ion leave much faster. This is not only a matter of chemistry but of clinical history: some of the least stable linear agents were associated with nephrogenic systemic fibrosis in patients with renal failure, who clear the agent slowly, and regulators restricted them; the macrocyclic agents are now preferred, and trace retention of gadolinium in tissues, including the brain, after repeated doses is an active area of research.

### 6.6.3. Responsive Agents and Other Contrast Mechanisms

Because the relaxivity depends on $q$, an agent can be designed to change on encountering an analyte. In a classic design a galactose residue blocks the inner-sphere water site of the complex; when $\beta$-galactosidase removes the sugar, water gains access, $q$ increases, and the signal rises, which reports the enzyme's activity (and, as reporter gene, its expression). Similar designs respond to calcium, pH and enzymes, and the principle of chemically switching the access of water is general.

Other ions and nuclei complement gadolinium. High-spin manganese(II) has five unpaired electrons and has been used as a calcium analog taken up by active neurons and as the basis of new, more inert complexes under development as gadolinium-free agents. Superparamagnetic iron oxide nanoparticles, with cores of $5$–$20\,\mathrm{nm}$, produce a large local field that dephases the water protons around them, and shorten $T_2$ strongly, so that regions of uptake appear dark. Fluorine-19 has a spin $\tfrac{1}{2}$, a gyromagnetic ratio $94\%$ of that of $^1\mathrm{H}$ and 100% natural abundance, and there is no endogenous fluorine signal in the body; perfluorocarbon emulsions give hot-spot images of labeled cells without background, at the price of a low concentration of nuclei. Hyperpolarization takes this further: dissolution dynamic nuclear polarization increases the signal of $^{13}\mathrm{C}$ in $[1\text{-}^{13}\mathrm{C}]$pyruvate by four orders of magnitude for about a minute, long enough to image its conversion to lactate in a tumor.

## 6.7. Radiochemistry for Positron Emission Tomography

**Definition 6.7.1 (Radiotracer)** A compound in which one atom or group is replaced by a radionuclide, or to which a radionuclide is attached, and which is given in an amount too small to change the biological process under study, so that the distribution of the radioactivity follows that of the compound, is called a **radiotracer**.

**Definition 6.7.2 (Positron Emission Tomography)** The imaging method in which a radiotracer labeled with a positron-emitting nuclide is injected, and the pairs of $511\,\mathrm{keV}$ photons emitted in opposite directions when each positron annihilates with an electron are detected in coincidence by a ring of detectors, from which the three-dimensional distribution of the tracer is reconstructed, is called **positron emission tomography** (PET).

A positron travels a short distance (for $^{18}\mathrm{F}$, a mean of about $0.6\,\mathrm{mm}$ in water) before it annihilates; the two photons are collinear to within a fraction of a degree, so every coincidence defines a line along which the decay took place, and no collimator is needed. This is the source of the high sensitivity of PET.

### 6.7.1. The Tracer Principle in Numbers

The specific activity of a carrier-free radionuclide is limited by its half-life alone: the activity of one mole of $^{18}\mathrm{F}$ is $\lambda N_{\mathrm{A}} = (\ln 2/t_{1/2})N_{\mathrm{A}}$.

**Example 6.7.1** For $^{18}\mathrm{F}$, $t_{1/2} = 109.8\,\mathrm{min} = 6588\,\mathrm{s}$, so $\lambda = 1.05 \times 10^{-4}\,\mathrm{s^{-1}}$ and the activity per mole is $6.3 \times 10^{19}\,\mathrm{Bq}$, or $63\,\mathrm{TBq\,\mu mol^{-1}}$. A typical dose of $300\,\mathrm{MBq}$ therefore contains $300 \times 10^6/6.3 \times 10^{19} \approx 5\,\mathrm{pmol}$ of $^{18}\mathrm{F}$ atoms. In practice the fluoride and the tracer contain some stable $^{19}\mathrm{F}$ from the target water and the reagents, and the specific activity is lower by a factor of $10^2$ to $10^3$ (tens to hundreds of $\mathrm{GBq\,\mu mol^{-1}}$), but the mass of tracer injected is still of the order of nanomoles, orders of magnitude below any pharmacological effect.

Because the half-life is so short, chemistry is performed in a race with decay.

![Half-lives of common positron emitters (A) and the fraction of activity left after 60 and 120 minutes from the start of synthesis to injection (B). With the half-life of $^{11}\mathrm{C}$ of 20 min, a synthesis and purification of an hour loses 87% of the activity, which is why carbon-11 chemistry uses a single, very fast labeling step; $^{89}\mathrm{Zr}$ and $^{124}\mathrm{I}$ leave days.](./plots/pet-nuclides.py)

Three consequences follow for the chemist. The labeling step should be the last step of the synthesis. It should be fast, using the radionuclide at nanomolar concentration and a large excess of the precursor, so that a reaction with a modest rate constant is nevertheless pseudo-first-order and complete within minutes. And purification, usually by HPLC, and formulation must be automated and quick, which is why PET tracers are made in shielded synthesis modules.

### 6.7.2. Fluorine-18 Chemistry

$^{18}\mathrm{F}$ is produced as aqueous fluoride from the proton bombardment of $^{18}\mathrm{O}$-enriched water. Its half-life is long enough for multistep synthesis and distribution from a central cyclotron, and the C–F bond is stable in vivo, so it is the most widely used nuclide. The standard chemistry is nucleophilic substitution, and its problems are those of fluoride ([6.5.9](/6.5.9)): in water, fluoride is strongly hydrogen bonded and unreactive; it is therefore separated on an anion exchange resin, dried by azeotropic distillation with acetonitrile in the presence of a cryptand (Kryptofix 2.2.2) with potassium carbonate, or a tetraalkylammonium salt that gives a "naked", weakly solvated fluoride. In such conditions fluoride is also a strong base, and elimination competes with substitution.

The synthesis of 2-deoxy-2-[$^{18}$F]fluoro-D-glucose (FDG), the most used tracer of all, illustrates the choices. The precursor is the mannose derivative with a triflate, an excellent leaving group, at C2 and the other hydroxyls protected as acetates. Fluoride displaces the triflate with inversion (SN2, [6.5.8](/6.5.8)), which converts the axial mannose configuration into the equatorial glucose configuration of the product, and hydrolysis of the acetates gives FDG within about 30 minutes:

```smiles
CC(=O)OC[C@H]1OC(OC(C)=O)[C@@H](OS(=O)(=O)C(F)(F)F)[C@@H](OC(C)=O)[C@@H]1OC(C)=O.[18F-]>>CC(=O)OC[C@H]1OC(OC(C)=O)[C@H]([18F])[C@@H](OC(C)=O)[C@@H]1OC(C)=O 1,3,4,6-tetra-O-acetyl-2-O-triflyl-mannopyranose with 18F-fluoride (SN2 with inversion)
OC[C@H]1OC(O)[C@H](F)[C@@H](O)[C@@H]1O FDG after hydrolysis of the acetates
```

FDG is a tracer of glucose uptake by design: the 2-hydroxyl of glucose is replaced by fluorine, which is accepted by the glucose transporters and hexokinase, so that FDG is phosphorylated to FDG-6-phosphate, but the next enzyme, phosphoglucose isomerase, needs the 2-hydroxyl and cannot process it. The tracer is trapped in the cell in proportion to glucose uptake and hexokinase activity, and the pools of unphosphorylated tracer leave with the blood (metabolic trapping). The glycolytic enzymes of this pathway are in [7.1.18](/7.1.18).

Only an activated aliphatic carbon is easily fluorinated by this route, and aromatic rings have been difficult, because the ring must be activated by an electron-withdrawing group for SNAr ([6.5.14](/6.5.14)). Late-stage methods now fill the gap: copper-mediated radiofluorination of arylboronic esters and stannanes, and of aryl iodonium salts, reaction of fluoride with ruthenium-bound phenols, and photoredox and other metal-catalyzed methods. Another route avoids carbon–fluorine chemistry entirely. The aluminum fluoride ion $\ce{AlF^2+}$ forms in water and is held strongly by a macrocyclic chelator such as NOTA, so a peptide carrying NOTA can be labeled in one step in aqueous solution; and a silicon atom with bulky substituents (a silicon-fluoride acceptor) exchanges $^{19}\mathrm{F}$ for $^{18}\mathrm{F}$ at room temperature without a purification of the precursor.

Carbon-11 ($t_{1/2} = 20.4\,\mathrm{min}$) has the advantage that a tracer can be made with the identical structure of the drug (an $\mathrm{N}$-, $\mathrm{O}$- or S-methyl group replaced by its labeled analog), so that its biology is unchanged. It is produced as $^{11}\mathrm{CO_2}$, converted to methyl iodide or methyl triflate, and used for methylation of a desmethyl precursor; the short half-life limits it to a single labeling reaction followed by quick purification.

### 6.7.3. Radiometals and Chelators

Metallic radionuclides are bound by chelators, and the chemistry of the labeling is coordination chemistry ([6.1.5](/6.1.5)) under tight constraints: a few minutes, dilute metal, physiological or mildly acidic pH, and no loss of metal in the body.

| Nuclide | Half-life | Source | Chelator | Example |
|---|---|---|---|---|
| $^{68}\mathrm{Ga}$ | $67.7\,\mathrm{min}$ | $^{68}\mathrm{Ge}/^{68}\mathrm{Ga}$ generator ($t_{1/2}$ of $^{68}\mathrm{Ge}$ $271\,\mathrm{d}$) | DOTA, NOTA, HBED | $[^{68}\mathrm{Ga}]$Ga-DOTATATE (somatostatin receptor); $[^{68}\mathrm{Ga}]$Ga-PSMA-11 |
| $^{64}\mathrm{Cu}$ | $12.7\,\mathrm{h}$ | cyclotron | DOTA, cross-bridged cyclams | copper-labeled peptides and antibodies |
| $^{89}\mathrm{Zr}$ | $78.4\,\mathrm{h}$ | cyclotron | desferrioxamine (DFO) | immuno-PET of antibodies |
| $^{18}\mathrm{F}$ | $109.8\,\mathrm{min}$ | cyclotron | NOTA, with $\ce{AlF^2+}$ | fluoride-labeled peptides |

```smiles
OC(=O)CN1CCN(CC(O)=O)CCN(CC(O)=O)CC1 NOTA
CC(=O)N(O)CCCCCNC(=O)CCC(=O)N(O)CCCCCNC(=O)CCC(=O)N(O)CCCCCN desferrioxamine (three hydroxamates)
```

Each pairing follows a coordination principle. The gallium(III) ion is small and hard and prefers six-coordinate sites; the nine-membered macrocycle NOTA fits it and labels at room temperature within minutes, whereas the larger DOTA needs heating. Zirconium(IV) is very hard and prefers eight oxygen donors: desferrioxamine, with three hydroxamates, supplies six, so that the complex is not inert in vivo and the metal is released to the bone, which led to octadentate chelators of the same type. Copper(II) in DOTA is exchanged by superoxide dismutase and other proteins of the liver, and cross-bridged macrocycles that lock the metal in a cleft are more inert. The same principles of chelate design as for gadolinium thus apply, with the difference that here the criterion is kinetic inertness at tracer concentrations over a few half-lives.

A chelator is attached to a vector (a peptide, a small-molecule inhibitor, an antibody) as a bifunctional chelator in which one end binds the metal and the other carries an NHS ester, an isothiocyanate or a click handle for bioconjugation ([6.6.2](/6.6.2)). The same chelator-vector combination, with a $\beta$- or $\alpha$-emitting nuclide such as $^{177}\mathrm{Lu}$ in place of the gallium, is used for therapy, and this "theranostic" pairing is possible only because the coordination chemistry of the diagnostic and therapeutic metals is so similar.

### 6.7.4. Pretargeting

An antibody is an excellent vector for a tumor antigen but circulates for days, while the nuclides that fit the days-long timescale of its distribution, such as $^{89}\mathrm{Zr}$, give the patient a high radiation dose from the antibody remaining in blood. Short-lived nuclides such as $^{18}\mathrm{F}$ cannot be attached to the antibody because decay would be over long before the antibody accumulates. Pretargeting separates the two phases. The antibody carrying one half of a bioorthogonal pair (a trans-cyclooctene, TCO) is injected first, and allowed to accumulate and clear from the blood. Then a small tetrazine carrying the radionuclide is given; it reacts with the antibody at the tumor within minutes and the excess is cleared by the kidney within an hour ([6.6.2](/6.6.2), [6.6.17](/6.6.17)).

**Example 6.7.2** The reaction needs to be fast at the concentrations that are available. Suppose that the TCO is localized in the tumor at $10\,\mathrm{nM}$ and the tetrazine–TCO rate constant is $k_2 = 10^5\,\mathrm{L\,mol^{-1}\,s^{-1}}$. If the tetrazine reacts with the large excess of TCO, the pseudo-first-order rate constant for loss of the tetrazine is $k_2[\mathrm{TCO}] = 10^5 \times 10^{-8} = 10^{-3}\,\mathrm{s^{-1}}$, a half-life of $\ln 2/10^{-3} \approx 690\,\mathrm{s}$, about 12 minutes. A reaction with the rate constant of $10\,\mathrm{L\,mol^{-1}\,s^{-1}}$, as for a typical copper-free azide–cyclooctyne reaction (of the order of $0.1$–$1$), would take $10^4$ times longer (about 80 days) and could not be used: only the tetrazine ligation is fast enough.

## Summary

- Each modality needs a different contribution from chemistry: a fluorophore or switch for light, a tagged bond for vibrational contrast, a paramagnetic chelate for magnetic resonance, a radionuclide on a tracer for PET. Sensitivity grows in the order MRI, SRS, fluorescence, PET, which also fixes the amount of probe that must be given (Section 6.1).
- Fluorophore color is set by conjugation and push–pull character; brightness by suppressing nonradiative pathways (azetidine rings, rigid cores); near-infrared dyes for tissue are limited by stability and low quantum yield. Spirocyclization switches a rhodamine between a dark closed and a fluorescent open form, with a turn-on set by $K_{\mathrm{L\text{–}Z}}$ (Section 6.2).
- Fluorogenic probes use PET, FRET or contact quenching, ring closure, rotors or unmasking. Click reactions can be fluorogenic (azidocoumarins, tetrazine quenchers); reaction-based probes use irreversible chemistry of the analyte (boronates for $\ce{H2O2}$, azides for $\ce{H2S}$) and integrate exposure; FRET sensors work best when their two states lie on either side of $R_0$ (Section 6.3).
- Dyes for localization microscopy blink through thiol adducts, caging, spirocyclization or transient hybridization (Section 6.4).
- SRS images the vibration of a bond, linearly in concentration; alkynes and C–D bonds vibrate in the silent region and are the smallest tags, at the cost of sensitivity (Section 6.5).
- Relaxivity $r_1$ of Gd chelates depends on $q$, $\tau_{\mathrm{m}}$ and $\tau_{\mathrm{R}}$; macrocyclic ligands are kinetically inert and safer than linear ones; $T_2$ agents, $^{19}\mathrm{F}$ and hyperpolarized $^{13}\mathrm{C}$ extend the toolbox (Section 6.6).
- PET tracers must be made, purified and injected within a few half-lives: $^{18}\mathrm{F}$ by SN2 displacement of a leaving group (FDG), newer late-stage methods and aluminum fluoride chelation; metals by chelators matched to the ion (NOTA–Ga, DFO–Zr). Pretargeting uses the fast tetrazine ligation to separate the slow antibody from the fast nuclide (Section 6.7).

## Questions

1. A rhodamine dye has $K_{\mathrm{L\text{–}Z}} = 5 \times 10^{-3}$ in water. After binding to its protein target the constant is $2$. What is the fluorescence turn-on, assuming that the open form has the same brightness in both environments, and what is the consequence for the permeability of the dye?

   **Answer** The fraction in the open, fluorescent form is $K/(1+K)$: $4.98 \times 10^{-3}$ in water and $2/3 = 0.667$ when bound, a ratio of about $134$. Since the dye is 99.5% in the neutral closed form before binding, it crosses membranes easily, which is the origin of its use in living cells; the dye that is free in the cytoplasm contributes only a small background because it remains almost entirely closed. A dye with $K_{\mathrm{L\text{–}Z}}$ close to 1 in water would be bright everywhere, charged and less permeable, with no gain on binding.

2. A tracer is made from $20\,\mathrm{GBq}$ of $^{18}\mathrm{F}$-fluoride in a 40 min synthesis with a decay-corrected radiochemical yield of 50%, and is injected 30 min after the end of synthesis. Calculate the activity injected and the number of moles of $^{18}\mathrm{F}$ it contains.

   **Answer** The yield corrected for decay refers to the starting activity. Without correction, $0.5 \times 2^{-40/109.8} = 0.5 \times 0.777 = 0.389$, so $7.8\,\mathrm{GBq}$ remain at the end of synthesis, and after the transport $7.8 \times 2^{-30/109.8} = 7.8 \times 0.827 = 6.4\,\mathrm{GBq}$. A mole of pure $^{18}\mathrm{F}$ has the activity of $6.3 \times 10^{19}\,\mathrm{Bq}$ (the activity per atom is the same at any time), so the activity corresponds to $6.4 \times 10^9/6.3 \times 10^{19} \approx 1 \times 10^{-10}\,\mathrm{mol}$, 100 pmol of $^{18}\mathrm{F}$. With a realistic specific activity of $100\,\mathrm{GBq\,\mu mol^{-1}}$ the amount of tracer is $64\,\mathrm{nmol}$, and the total dose may be divided among patients.

3. Why is the relaxivity of a small Gd chelate low, and how would you raise it?

   **Answer** Relaxation by the inner-sphere water is most efficient when the correlation time of the dipolar interaction is of the order of the inverse of the proton Larmor frequency (about $2.5\,\mathrm{ns}$ at $1.5\,\mathrm{T}$). A small chelate tumbles in about $70\,\mathrm{ps}$, so $\tau_{\mathrm{c}}$ is dominated by the rotation and is much too short. Slowing the rotation increases $r_1$: attach the chelate to a protein-binding group (albumin), to a polymer, dendrimer or nanoparticle, or include it in a virus capsid. Other parameters can be improved at the same time, for example by a second inner-sphere water ($q = 2$), at the price of stability, and by optimizing $\tau_{\mathrm{m}}$ through the charge of the ligand near the water site.

4. Why does a tetrazine ligation allow pretargeting, but not a copper-free azide–alkyne reaction with $k_2 \approx 1\,\mathrm{L\,mol^{-1}\,s^{-1}}$?

   **Answer** At the concentrations present in the tumor (nanomolar), the rate of the bimolecular reaction is $k_2[\mathrm{TCO}]$ per tetrazine. With $k_2 = 10^5$–$10^6$ the half-life is minutes to a few minutes; with $k_2 = 1$ it is $0.69/10^{-8} \approx 7 \times 10^7\,\mathrm{s}$, about two years, whereas the radiolabeled small molecule is cleared from the body by the kidney with a half-time of the order of an hour and the nuclide decays with a half-life of hours. The reaction must finish in a time comparable with these, which only the strain-promoted inverse-electron-demand Diels–Alder reaction does.

5. You want to follow the incorporation of a small-molecule drug into a lipid droplet in living cells. When would you choose an alkyne tag and SRS rather than a fluorescent dye?

   **Answer** When the drug is small and its distribution depends on its lipophilicity: a dye of 30 or more atoms will change its polarity, its transport and its binding, whereas an ethynyl group of two atoms does very little, and the drug may be incorporated by the cell's enzymes as usual. SRS also gives a quantitative signal linear in concentration, and avoids photobleaching of the label. The price is sensitivity: the detection limit of tens of micromolar to millimolar requires the compound to accumulate to this concentration, as it does in lipid droplets, which concentrate lipophilic compounds, but not for most of the cell's targets; for a low-abundance protein target, a fluorogenic dye (Section 6.3) would be the better choice.
