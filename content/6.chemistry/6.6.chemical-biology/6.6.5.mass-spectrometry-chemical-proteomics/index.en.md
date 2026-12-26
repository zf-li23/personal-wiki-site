---
title: Mass Spectrometry and Chemical Proteomics
description: How reagents turn mass spectrometry into a tool for chemistry, from amine-reactive isobaric and dimethyl labels for quantification, cross-linkers, affinity handles and cleavable linkers, drug-target identification by affinity, photoaffinity and thermal-stability methods, and activity-based protein profiling.
---

**Proteomics** has a harder task than genomics: proteins cannot be amplified, do not hybridize to a complementary partner, span more than seven orders of magnitude in abundance within one cell, and exist in many chemically distinct forms. Transcript levels predict protein levels only roughly, typically accounting for less than half of the variance, so a transcriptome ([7.9.5](/7.9.5)) is no substitute for measuring the proteins themselves. Mass spectrometry ([6.4.15](/6.4.15)) is the one instrument that can identify peptides in such a mixture, and the standard workflow of digestion, chromatography, tandem mass spectrometry and database search is described in [7.9.9](/7.9.9) and [6.4.15](/6.4.15#sec-15.5.3). That workflow reports which proteins are present and how much. Most of the questions of chemical biology are different: which proteins are active, which one does this drug bind, which two proteins touch, which cysteine reacts.

This chapter is about the reagents that extend the mass spectrometer's reach. They have one thing in common: each adds a defined chemical group to a protein or peptide so that something invisible to the instrument becomes visible as a mass shift, as an enrichable handle, or as a covalent link. [Section 5.1](#sec-5.1) sorts these reagents by the role they play. [Section 5.2](#sec-5.2) treats chemical tags for quantification, [Section 5.3](#sec-5.3) cross-linkers, and [Section 5.4](#sec-5.4) the affinity handles and cleavable linkers that all enrichment strategies share. [Sections 5.5](#sec-5.5) and [5.6](#sec-5.6) put these parts together in chemoproteomics, the search for the protein targets of a compound, and in activity-based protein profiling. Their reactions are those of [6.6.2](/6.6.2) and [6.6.3](/6.6.3); the rate laws and reactive groups of organic chemistry in water are assumed from [6.5.33](/6.5.33#sec-33.8.1).

## 5.1. Reagents by Role

A reagent used with mass spectrometry does one of five things. The table lists them, together with the question each answers.

| Role | Chemistry | Examples | Question answered |
|---|---|---|---|
| Mass tag | isotopic or isobaric group attached to peptides | dimethyl labels, TMT | how much of each peptide in each sample |
| Affinity handle | a group for capture on beads | biotin, alkyne for click | which proteins form a subset (reactive, modified, labeled) |
| Cross-link | a bifunctional or photoreactive reagent | DSS, DSSO, diazirines | which residues and proteins are near each other |
| Covalent probe | an electrophile that reacts with a particular residue | fluorophosphonate, iodoacetamide-alkyne | which enzymes are active, which cysteines are reactive |
| Stability perturbation | no modification; heat or protease plus a ligand | thermal shift | which proteins bind a ligand |

The first three are tools for analysis and are used in every kind of proteomics experiment; the last two are the basis of chemical proteomics. A few general properties decide whether such a reagent works. Its reaction must be selective for one functional group in the presence of thousands of other proteins and all the small nucleophiles of a lysate, its rate must be high enough at micromolar protein concentrations and room temperature, and what it leaves behind must survive tryptic digestion, liquid chromatography and ionization and yield an interpretable fragmentation spectrum. The last requirement distinguishes proteomic reagents from those of imaging ([6.6.6](/6.6.6)): the fragments of every labeled peptide must be assignable by a database search.

## 5.2. Chemical Labeling for Quantification

Quantification by **SILAC** and by **isobaric labeling** is introduced in [7.9.9](/7.9.9#sec-9.5.2) and tabulated in [6.4.15](/6.4.15#sec-15.5.4). SILAC is a metabolic labeling: cells incorporate heavy amino acids and no reagent is added. All other labels are added to peptides after digestion by organic reactions, which are the topic here.

### 5.2.1. Acylation of Amines by NHS Esters

The workhorse is the *N*-hydroxysuccinimide (NHS) ester, an activated ester ([6.5.19](/6.5.19)) of a carboxylic acid. An amine attacks the carbonyl carbon, the tetrahedral intermediate expels *N*-hydroxysuccinimide, and an amide is formed.

```smiles
O=C(CCCCCCC(=O)ON1C(=O)CCC1=O)ON1C(=O)CCC1=O DSS (two NHS esters)
```

Three properties of this reaction determine how it is used. First, only the unprotonated amine is nucleophilic. The $\varepsilon$-amino group of lysine has a $\mathrm{p}K_{\mathrm{a}}$ near $10.5$ and the $\alpha$-amino group of the N-terminus near $8$, so the N-terminus is relatively more reactive at lower pH. A buffer near pH 8 is a compromise between amine nucleophilicity and the second property, the competing hydrolysis of the ester: half-lives are of the order of hours at pH 7 and minutes at pH 8.6, which is why reagents are used in large excess, dissolved in an organic solvent and added at once. Buffers containing primary amines (Tris) compete and must be avoided. Third, the reaction is not perfectly chemoselective. In an excess of reagent, the hydroxyl groups of serine, threonine and tyrosine are acylated to a small extent; these esters are labile and are removed by brief treatment with hydroxylamine, which restores the peptide to uniform labeling. Because the label must be present on every peptide in every channel, complete labeling (above about $99\%$ of N-termini and lysines) is a requirement for quantification: a peptide that escapes labeling in one sample appears as a spurious change.

Labeling is carried out on peptides, not proteins. Peptide labeling is simple and complete, but it means that the samples are processed separately through lysis and digestion before they are mixed, which adds variance that metabolic labeling does not have.

### 5.2.2. The Design of an Isobaric Tag

An isobaric tag has three parts: an NHS ester that reacts with amines, a balancer (or normalizer) group and a reporter group. The bond between reporter and balancer is the weak point of the molecule: in collision-induced dissociation it breaks, releasing the reporter as a low-mass cation and leaving the balancer on the peptide. Within each set of tags, the heavy isotopes ($^{13}\mathrm{C}$, $^{15}\mathrm{N}$) are placed in different positions between the two halves, in such a way that the sum is the same for every tag but the reporter masses differ. The tandem mass tag (TMT) adds $229.163\,\mathrm{Da}$ to each labeled site in the 2- to 11-plex versions and the newer TMTpro $304.207\,\mathrm{Da}$ (up to 18 channels).

The consequence for the spectrum is shown in the simulation below. In MS1 the same peptide from all samples forms one envelope, so the sensitivity of the survey scan is the sum over the samples. After fragmentation each reporter appears in a region of $m/z$ $126$–$135$ where there are no peptide fragments, and the intensities are the abundance ratios. Ratio compression from co-isolated peptides, and the MS3 methods that reduce it, are treated quantitatively in [7.9.9](/7.9.9#sec-9.5.2).

The difference between channels of a 10-plex set illustrates how far isotope chemistry goes. Substituting $^{13}\mathrm{C}$ for $^{12}\mathrm{C}$ adds $1.00335\,\mathrm{Da}$ and substituting $^{15}\mathrm{N}$ for $^{14}\mathrm{N}$ adds $0.99703\,\mathrm{Da}$. Two tags that carry one extra neutron as $^{13}\mathrm{C}$ and as $^{15}\mathrm{N}$ respectively are isobaric to nominal mass but differ by $6.32\,\mathrm{mDa}$, so extending a set from 6 to 10 channels by this means requires a mass analyzer that resolves the two ions at $m/z\ 127$–$131$, that is a resolving power of about $30\,000$ or more at the reporter region.

![Isobaric labeling, simulated. A: in MS1, the peptide of all six samples gives one isotopic envelope. B: after fragmentation, the six tags release reporter ions at nominal $m/z$ 126–131 (TMT6 values) whose intensities, here 1 : 1 : 2 : 2 : 4 : 0.5, give the relative abundance in the six samples. C: two 10-plex reporters that differ by $^{13}\mathrm{C}$ against $^{15}\mathrm{N}$ substitution (127N and 127C, 6.32 mDa apart) are separated only at a resolving power of 30 000 or higher.](./plots/isobaric-tags.py)

### 5.2.3. Reductive Dimethylation

A much cheaper label uses the **reductive amination** of amines with aldehydes ([6.5.23](/6.5.23)). Formaldehyde and an amine form an iminium ion, which cyanoborohydride reduces selectively at pH 5–7 (the reduction of the iminium is far faster than the reduction of the aldehyde itself) to a methylamine, and the repetition of the sequence gives the $N,N$-dimethylamine. All primary amines in the peptide mixture (the N-terminus and lysine side chains) are converted, and each carries two methyl groups; the amine does not lose its basicity, so the charge state of the peptide is not changed. Three versions of the formaldehyde and borohydride, with hydrogen, with deuterium and with $^{13}\mathrm{C}$ and deuterium, add $28.031$, $32.056$ and $36.076\,\mathrm{Da}$ per amine, and give three samples per run. Deuterated peptides elute a little earlier than their hydrogen analogs in reversed-phase chromatography, so that the pairs are slightly shifted in retention time, an effect that the software has to take into account. The lack of a reporter ion means that, unlike isobaric labels, the quantification is done in MS1, and the number of channels is limited.

### 5.2.4. Isotope-Coded Affinity Tags

The first widely used chemical label, introduced in 1999, tagged cysteine rather than amines and also solved the problem of complexity.

**Definition 5.2.1 (Isotope-Coded Affinity Tag)** A reagent that combines a thiol-reactive group (an iodoacetamide), a linker in which several hydrogen atoms are replaced by deuterium or carbons by $^{13}\mathrm{C}$ in the heavy version, and a biotin for affinity capture, so that cysteine-containing peptides of two samples are labeled, mixed, captured and compared by the intensity ratio of light and heavy peptide pairs, is called an **isotope-coded affinity tag** (ICAT; Gygi, Aebersold and coworkers, 1999).

Only peptides that contain cysteine are captured on avidin, which reduces the complexity of the digest to a fraction, and the ratio between light and heavy forms gives the relative abundance. The original deuterated version suffered from the retention-time shift mentioned above, and many proteins have no accessible cysteine, so the method was replaced by those of the preceding sections for global quantification. Its principle, a thiol-reactive electrophile with an isotope code and an affinity handle, returned in the chemical proteomics of [Section 5.5](#sec-5.5), where the label became the probe itself.

## 5.3. Cross-Linking Mass Spectrometry

If a bifunctional reagent forms a covalent bond between two residues that are close in space, the peptides that carry the link are identified by tandem mass spectrometry and the link gives a distance restraint. **Crosslinking mass spectrometry** is used for protein complexes and, with membrane-permeable reagents, inside cells; the use of the restraints in integrative structure determination is in [7.6.15](/7.6.15). The chemistry determines what can be learned.

### 5.3.1. Anatomy of a Cross-Linker

A cross-linker is two reactive ends joined by a spacer, sometimes with a third element for enrichment or cleavage.

| Reagent | Reactive groups | Spacer | Notes |
|---|---|---|---|
| DSS (disuccinimidyl suberate) | two NHS esters (Lys, N-terminus) | $11.4\,\text{Å}$ | the standard; membrane permeable |
| BS³ | sulfonated DSS | $11.4\,\text{Å}$ | water soluble, does not cross membranes: labels the cell surface |
| DSSO | two NHS esters | $10.3\,\text{Å}$, central sulfoxide | MS-cleavable |
| EDC (with NHS) | carboxylate and amine | zero | forms an amide bond between Asp/Glu and Lys; no spacer |
| sulfo-SDA | NHS ester and diazirine | short | one end reacts with Lys, the other, after UV light, with any residue |

```smiles
O=C(CCS(=O)CCC(=O)ON1C(=O)CCC1=O)ON1C(=O)CCC1=O DSSO
CCN=C=NCCCN(C)C EDC
```

Two lysines linked by DSS are at most about $11.4\,\text{Å}$ plus the lengths of the two side chains apart in their end groups, so that the maximum distance between their $\mathrm{C}\alpha$ atoms is near $30\,\text{Å}$, somewhat more than the nominal figure when the flexibility of the protein is considered. Each link is therefore an upper bound for a distance, not a measurement of it. Lysine is chosen by most reagents because it is abundant, nucleophilic and on the surface, but the information that is obtained is limited to residues of this kind: other chemistries (carboxylate with dihydrazides and the coupling reagent DMTMM, photoreactive groups) fill the gaps.

### 5.3.2. Photo-Cross-Linking

Photoreactive groups react with essentially any residue and therefore capture contacts that no polar chemistry reaches. Three groups are in common use:

| Group | Wavelength | Reactive species | Properties |
|---|---|---|---|
| Aryl azide | 254–300 nm (nitro-substituted: up to about 365 nm) | nitrene, which can rearrange (ring expansion) to a ketenimine that reacts with nucleophiles | short wavelength damages proteins; low yield |
| Benzophenone | 350–360 nm | triplet diradical that abstracts H from C–H bonds | reversibly excited, so a failed event can be repeated; bulky; prefers methionine |
| Diazirine | 350–370 nm | carbene (after loss of $\ce{N2}$) inserting into X–H bonds; partly a diazo isomer that reacts with acids | small; the carbene is quenched by water within nanoseconds, so yields are low and the radius is short |

```smiles
CC1(CC(N)C(=O)O)N=N1 photo-leucine
CC1(CCC(N)C(=O)O)N=N1 photo-methionine
O=C(c1ccccc1)c1ccccc1 benzophenone
```

Because the small diazirine can replace a leucine or methionine in the cell's own amino-acid pool, diazirine-bearing amino acid analogs (photo-leucine and photo-methionine) are incorporated into proteins by the cell and cross-link at the interfaces of complexes in living cells on illumination. The short lifetime of the carbene is an advantage for spatial resolution, since it can react only with neighbors, and a disadvantage for efficiency. The heterobifunctional SDA reagents first react in the dark by the NHS ester with a lysine, then, after the excess reagent has been removed, are activated by light.

### 5.3.3. The Search-Space Problem and MS-Cleavable Reagents

The chemistry of the reaction is simple, but the products are few and hard to find. Only a few percent of peptides in a digest are cross-linked, and each cross-linked species is a pair of peptides held together, so that the MS2 spectrum is a superposition of two fragment series. The database search is quadratic: if the database holds $n = 10^5$ tryptic peptides, there are $n(n-1)/2 \approx 5 \times 10^9$ possible pairs of peptides, before applying the mass of the precursor to the list, and the number of false matches grows with the square of the size. Three chemical answers exist. The charge state of a cross-linked pair is higher than that of a linear peptide (two N-termini and more basic residues), and strong cation-exchange or size-exclusion chromatography exploits this to enrich them. Reagents with an affinity handle (an alkyne or azide, or biotin) allow capture. And MS-cleavable reagents break the problem in two.

In DSSO the sulfoxide is flanked by two methylene groups, and the C–S bonds next to it are the weakest in the linked peptides: collisional activation cleaves one side or the other and releases the two peptides individually with characteristic remnants (an alkene and a thiol or sulfenic acid), whose masses differ by $31.97\,\mathrm{Da}$. The two peptides are then identified separately by a second stage of fragmentation, so that the quadratic search becomes two linear ones. Even so, the error rate has to be estimated at the level of residue pairs with a target–decoy approach (typically at 1–5%), and an unlinked region may simply be too flexible or too buried to be reached.

## 5.4. Affinity Enrichment and Cleavable Linkers

A probe that labels an enzyme or a cysteine does so on a small fraction of all proteins, and the labeled proteins are rare. The standard route to find them is enrichment on beads through an affinity handle, almost always biotin.

### 5.4.1. The Biotin–Streptavidin Handle and Its Problems

Biotin binds streptavidin with a dissociation constant of about $10^{-14}\,\mathrm{M}$, among the strongest noncovalent interactions known. This allows stringent washes (detergents, high salt, urea) that remove nearly all nonspecific protein, but it also means that biotinylated proteins cannot be eluted gently. Elution by boiling in SDS releases streptavidin subunits and contaminates the sample; digestion on the beads releases the bound proteins as peptides but also streptavidin peptides; and the biotin-containing carboxylases of the cell (acetyl-CoA, propionyl-CoA, pyruvate and methylcrotonyl-CoA carboxylase, with their covalently bound biotin cofactor) are always captured, whatever the probe.

Several solutions have been found, and all of them are chemical. A weaker handle, desthiobiotin (a biotin without the sulfur ring, $K_{\mathrm{d}} \approx 10^{-11}\,\mathrm{M}$), is still captured stringently but can be displaced by excess free biotin; and a linker that can be broken under mild conditions allows release of the proteins.

```smiles
O=C(O)CCCC[C@@H]1SC[C@@H]2NC(=O)N[C@@H]12 biotin
C[C@@H]1NC(=O)N[C@@H]1CCCCCC(=O)O desthiobiotin
```

### 5.4.2. Cleavable Linkers

**Definition 5.4.1 (Cleavable Linker)** A group between the probe and its affinity handle that contains a bond which can be broken selectively under mild conditions, so that captured proteins or peptides can be released from the beads without harsh elution and carry a small remnant, is called a **cleavable linker**.

| Linker | Cleavage | Remnant on the labeled peptide | Remarks |
|---|---|---|---|
| Disulfide | thiol–disulfide exchange: DTT or TCEP | a thiol | simple, but the probe may be reduced in cells or in lysates, and the thiol reacts with alkylating agents |
| Dialkoxydiphenylsilane (DADPS) | 10% formic acid, about an hour | a small hydroxyl-bearing fragment (about $143\,\mathrm{Da}$) | acid hydrolysis of a silyl ether; compatible with proteomic workflows, and the small remnant eases identification |
| Azobenzene | sodium dithionite | an aniline derivative | reductive cleavage of the $\ce{N=N}$ bond; dithionite also affects other groups |
| $o$-Nitrobenzyl | UV light, 365 nm | a nitroso compound and an aldehyde | reagent-free, but photoproducts react |
| Protease site (TEV) | TEV protease | a peptide of several residues | very mild, specific; large remnant and an extra enzyme |

The choice of linker is dictated by what the next analysis step needs. For the identification of proteins, any cleavable linker reduces the background of streptavidin and endogenous biotin. For the localization of a modification site on a peptide, the small, defined remnant is important: its mass is entered as a variable modification in the database search, and a large or heterogeneous remnant would obscure the fragments.

Two further points apply to all probes. First, a two-step design uses a small alkyne or azide as the probe's tag, which permeates cells without hindrance, and attaches the biotin after lysis by the copper-catalyzed or strain-promoted click reaction ([6.6.2](/6.6.2)); a bulky biotin or fluorophore on the probe would otherwise change its distribution and its binding. Second, enriching peptides after digestion, with antibodies against biotin or with a cleavable linker, discards the unlabeled remainder of every protein and so identifies the site, whereas enriching proteins identifies only the protein.

## 5.5. Chemoproteomics

**Definition 5.5.1 (Chemoproteomics)** The use of small-molecule probes to enrich, detect or quantify the part of a proteome that reacts with, binds to or is stabilized by a chemical, and the identification of that part by mass spectrometry, is called **chemoproteomics**.

Chemoproteomics works from the compound to the protein. The question may be "what does this drug bind?" (target identification, part of the forward chemical genetics of [6.6.7](/6.6.7)) or "which of the thousands of cysteines of the proteome can be reached by a covalent fragment?" Three strategies differ in what they require of the compound.

### 5.5.1. Immobilized Ligands

A compound is attached through a linker to beads and incubated with a lysate; proteins that bind are retained, washed and identified, usually with a quantitative method to separate specific from nonspecific binders. The design questions are chemical. The attachment point has to be one where the structure–activity relationship tolerates a substituent, since a tag in the wrong place destroys the binding. The linker (polyethylene glycol rather than alkyl chains) should not itself adhere to proteins. And the experiment needs controls: beads carrying an inactive analog, ideally the inactive enantiomer, and, most telling, competition in which free compound in excess prevents the specific proteins from binding to the beads. In a quantitative experiment (SILAC or isobaric tags, [Section 5.2](#sec-5.2)), a specific target is one whose recovery falls in a dose-dependent manner as the free compound is added.

The best-developed form is a mixture of broad-spectrum inhibitors of **protein kinases** on beads, "kinobeads", which capture several hundred kinases from a lysate. Adding a drug to the lysate before capture reduces the binding of those kinases that the drug occupies, and the concentration dependence of the loss gives an apparent dissociation constant for each kinase, so that a single experiment profiles the selectivity of an inhibitor across the expressed kinome. The method needs only the free drug, no derivative, but it is limited to the proteins that the bead ligands can capture.

The weaknesses are shared by all affinity purification. Weak binders ($K_{\mathrm{d}}$ in the micromolar range or above) are lost in the washing steps, hydrophobic compounds bind many proteins nonspecifically, and abundant proteins dominate. A compound that binds the target covalently as part of its mechanism of action is the most favorable case.

### 5.5.2. Photoaffinity Labeling

A noncovalent complex that is too weak or too transient to survive washing can be frozen by a photoreactive group on the compound, which on illumination forms a covalent bond with whatever it is bound to. The usual design is minimal: a diazirine (small, so that it hardly changes the binding) and an alkyne (for the later attachment of biotin by click chemistry), both placed on the molecule at positions that the structure–activity relationship permits. The labeled sample is analyzed by comparing the probe with and without competition by the unmodified parent compound, which removes the labeling of specific targets but not the background.

The strengths are that membrane proteins and transient interactions are accessible and that the site of labeling can be mapped when the labeled peptide is identified. The limits are the low yield of carbene insertion (a few percent at best, since water quenches the carbene), a preference of the carbene for particular residues, and the background labeling of abundant proteins that lie close to the compound at random. The photoaffinity approach has also been applied to libraries of small fragments carrying a diazirine and an alkyne, which, when put into cells, map the proteins that bind fragments of low molecular weight and give starting points for ligand discovery.

### 5.5.3. Reactivity Profiling and Covalent Fragments

For electrophilic compounds the covalent bond that they form with a cysteine (or lysine, tyrosine, histidine) is itself the signal. A pan-reactive probe maps which residues are reachable, and competition by a test compound shows which of them it occupies. The best-developed version profiles the cysteines of the proteome with iodoacetamide-alkyne (IA-alkyne):

```smiles
C#CCCCCNC(=O)CI IA-alkyne
C=CC(=O)NC acrylamide (a typical covalent fragment warhead)
ClCC(=O)NC chloroacetamide
```

In the isotopic tandem orthogonal proteolysis ABPP method (isoTOP-ABPP), two samples (one treated with the compound, one with vehicle) are labeled with IA-alkyne, and each is clicked to a biotin azide that carries a cleavable TEV site and an isotopically light or heavy label. The samples are mixed, the proteins captured on streptavidin and digested on the beads with trypsin, and the labeled peptides are released by the TEV protease and measured. The ratio of light to heavy of each cysteine peptide reports how much of the site is blocked by the compound: a ratio of 4 or higher corresponds to occupancy of at least $75\%$. Later versions replace the isotopic pair by isobaric tags or by isotopically coded desthiobiotin azides to reach more samples, and the same logic holds for lysine with sulfonyl fluorides and similar electrophiles.

Two findings made this approach important. First, a minority of cysteines are hyper-reactive, because the local environment lowers the $\mathrm{p}K_{\mathrm{a}}$ of the thiol, and these are enriched in active sites and regulatory sites. Second, libraries of electrophilic fragments screened across the proteome in living cells revealed that cysteines in many proteins that had been thought undruggable (transcription factors, adaptors, scaffolds) can be engaged by small electrophiles, giving a route to covalent ligands of proteins without known function ([6.6.15](/6.6.15)). The warning that has to be added is that reactivity is not function: a reactive cysteine may be irrelevant to the protein's activity, and a ligand that binds it need not change anything.

### 5.5.4. Thermal Proteome Profiling

A compound that is neither modified nor immobilized can still be detected through its effect on stability. A protein with a bound ligand needs more energy to unfold, so its melting temperature rises.

**Definition 5.5.2 (Thermal Proteome Profiling)** The method in which cells or lysates, treated with a compound or a vehicle, are heated to a series of temperatures, the soluble (still folded) proteins are quantified at each temperature by isobaric labeling and mass spectrometry, and a melting curve is fitted to every protein, so that proteins whose melting temperature shifts on addition of the compound are identified as direct or indirect targets, is called **thermal proteome profiling** (TPP; Savitski and coworkers, 2014).

The size of the shift follows from thermodynamics. Take a two-state protein in which the native form N unfolds to U (which then aggregates and drops out of the supernatant) with unfolding free energy $\Delta G_{\mathrm{u}}(T) \approx \Delta H_{\mathrm{u}}(1 - T/T_{\mathrm{m}})$, and a ligand that binds only the native state with dissociation constant $K_{\mathrm{d}}$. The native population is multiplied by $1 + [\mathrm{L}]/K_{\mathrm{d}}$, so the apparent unfolding free energy increases by $RT\ln(1 + [\mathrm{L}]/K_{\mathrm{d}})$. Near $T_{\mathrm{m}}$, where $\Delta G_{\mathrm{u}}$ changes with temperature at the rate $-\Delta S_{\mathrm{u}} = -\Delta H_{\mathrm{u}}/T_{\mathrm{m}}$, this displaces the midpoint by

$$
\Delta T_{\mathrm{m}} \approx \frac{R T_{\mathrm{m}}^2}{\Delta H_{\mathrm{u}}}\,\ln\!\left(1 + \frac{[\mathrm{L}]}{K_{\mathrm{d}}}\right).
$$

For a protein with $T_{\mathrm{m}} = 325\,\mathrm{K}$ and $\Delta H_{\mathrm{u}} = 400\,\mathrm{kJ\,mol^{-1}}$, a ligand at ten times its $K_{\mathrm{d}}$ shifts the midpoint by about $5\,\mathrm{K}$ and at a hundred times by about $10\,\mathrm{K}$, as the numerical solution in the figure shows. Large proteins that unfold with a high enthalpy shift less, and a ligand must be present at a concentration above its $K_{\mathrm{d}}$ to give a measurable shift.

![Thermal proteome profiling in a two-state model. A: melting curves of a protein ($T_{\mathrm{m}} = 52\,^\circ\mathrm{C}$, $\Delta H_{\mathrm{u}} = 400\,\mathrm{kJ\,mol^{-1}}$) without ligand and with a ligand at ten and a hundred times its dissociation constant; the ligand binds only the native state. B: the shift of the midpoint as a function of $[\mathrm{L}]/K_{\mathrm{d}}$ for three unfolding enthalpies.](./plots/tpp-melting.py)

TPP is label-free for the compound, works in intact cells (where it also reports on the drug's cell permeability and metabolism) and in lysates, and finds off-targets. Its results need care. Shifts also arise indirectly: a drug that changes a phosphorylation, the level of a metabolite or the association of a protein with its partners alters the stability of proteins that it does not bind. Proteins with a small $\Delta T_{\mathrm{m}}$ (large enthalpy, or weak binding), integral membrane proteins and proteins that do not unfold in a simple two-state process are missed. Related stability methods use the same principle with a different perturbation: the protease sensitivity of the protein (drug affinity responsive target stability, limited proteolysis, which also localizes the binding region), or its sensitivity to a chemical denaturant measured through the oxidation of methionine. Measuring the soluble amount at a single temperature range, the integral of the melting curve, increases throughput.

## 5.6. Activity-Based Protein Profiling

Abundance and activity are different things. An enzyme may be present as an inactive **zymogen**, held in check by an inhibitor protein, or modified; the amount of protein on a proteomic list does not say which. Activity-based protein profiling asks for the active species directly, by using the chemistry of the active site.

**Definition 5.6.1 (Activity-Based Protein Profiling)** The method in which a probe containing a reactive group that is converted by the catalytic mechanism of an enzyme class into a covalent bond with the active site, a linker, and a reporter tag is added to a proteome, so that the labeled proteins, which are the active members of the class, are detected, enriched and identified, is called **activity-based protein profiling** (ABPP; Cravatt, Bogyo and coworkers, from the late 1990s).

A probe has three parts: a reactive group (the warhead), which is an electrophile that is attacked by a nucleophilic residue in the active site and gives a stable covalent bond; a linker; and a reporter, either a fluorophore for gels and microscopy, a biotin for capture, or an alkyne or azide as a handle for two-step labeling ([Section 5.4.2](#sec-5.4.2)). Probes in which the warhead is a mechanism-based group (it needs the catalytic machinery of the enzyme to react) label only enzymes that are catalytically competent; a zymogen, or an enzyme blocked by a reversible inhibitor, is not labeled.

### 5.6.1. Warheads for Different Enzyme Classes

| Enzyme class | Warhead | Residue modified | Remarks |
|---|---|---|---|
| Serine hydrolases | fluorophosphonate (FP) | active-site serine | one probe labels dozens of enzymes of a large superfamily |
| Cysteine proteases | epoxysuccinate (E-64 derivatives), acyloxymethyl ketone, vinyl sulfone | active-site cysteine | the thiolate opens the epoxide or displaces the acyloxy group |
| Proteasome (Thr) | vinyl sulfone, epoxyketone (epoxomicin) | N-terminal threonine | the epoxyketone reacts with both the hydroxyl and the amine of the same residue, giving a seven-membered 1,4-oxazepane ring |
| Kinases | acyl phosphate of ATP or ADP (with a desthiobiotin) | conserved lysine in the ATP site | binds like ATP and acylates the lysine |
| Glycosidases | cyclophellitol epoxides or aziridines | catalytic carboxylate | mimic the oxocarbenium-like transition state |
| Deubiquitinases | ubiquitin with a vinyl sulfone or a propargylamide warhead | active-site cysteine | the protein itself is the recognition element |

```smiles
CC(C)C[C@H](NC(=O)C1OC1C(=O)O)C(=O)NCCCCNC(N)=N E-64 (epoxysuccinate warhead)
C#CCCCCCCCCCP(=O)(F)OCC fluorophosphonate with an alkyne handle (schematic)
OC[C@@H]1[C@@H](O)[C@H](O)[C@@H](O)[C@H]2O[C@@H]12 cyclophellitol-type epoxide
```

The reason a single warhead gives a class-wide probe is that the catalytic mechanism is conserved: the serine hydrolases (proteases, lipases, esterases, amidases) all use an activated serine, in many cases within a **catalytic triad**, and the fluorophosphonate imitates the tetrahedral intermediate of the reaction at their active site. The same compounds, phosphonates and phosphates of the type found in nerve agents and insecticides, inhibit these enzymes by exactly this mechanism, which is why probes were designed on this basis.

![Labeling of an active-site serine by a fluorophosphonate probe. The serine oxygen, activated by the histidine of the catalytic triad, attacks phosphorus; the pentacoordinate intermediate expels fluoride, and the phosphonate ester that results is not hydrolyzed by the enzyme, so the serine is permanently blocked and carries the probe's linker and tag (R: the rest of the probe; Enz: the enzyme).](./plots/fp-serine.py)

### 5.6.2. Readouts

A probe with a fluorophore is read out in a gel: the proteome is separated by SDS–PAGE and scanned for fluorescence, giving a fingerprint of tens of active enzymes within an hour, which is ideal for comparing many samples or testing inhibitors. A probe with biotin or an alkyne gives access to mass spectrometry: labeled proteins are captured, digested and identified, quantitatively with SILAC or isobaric tags, or the labeled peptides are identified to define the site. Because the alkyne tag is small, probes enter living cells, and the reporter is attached afterward ([Section 5.4.2](#sec-5.4.2)). For imaging, quenched probes are designed so that the quencher forms part of the leaving group of the warhead: the probe is dark until it reacts with its target, at which point the quencher is released and the dye stays attached to the enzyme, which allows protease activity to be followed in living cells and tumors without washing.

### 5.6.3. Competitive ABPP: Potency and Selectivity from One Experiment

The most valuable use of ABPP in drug discovery is competition. A proteome is pre-incubated with a test compound and then labeled with the probe; if the compound occupies the active site, the probe signal falls. The measurement has three advantages over testing recombinant enzymes. The enzymes are in their native context, with the right modifications and partners. No substrate has to be known, because the probe stands in for the activity assay. And every enzyme that the probe labels is tested in parallel, so potency and selectivity are measured in a single experiment.

For a reversible competitor in equilibrium, the signal that remains is $1/(1 + [\mathrm{I}]/\mathrm{IC}_{50})$. For an irreversible inhibitor the situation is kinetic. If the inhibitor binds with dissociation constant $K_{\mathrm{I}}$ and then reacts with rate constant $k_{\mathrm{inact}}$, the active enzyme decays with $k_{\mathrm{obs}} = k_{\mathrm{inact}}[\mathrm{I}]/(K_{\mathrm{I}} + [\mathrm{I}])$, and after a pre-incubation $t$ the labeling that remains is $\mathrm{e}^{-k_{\mathrm{obs}}t}$. At low inhibitor concentration the apparent $\mathrm{IC}_{50} \approx \ln 2/\bigl(t\,k_{\mathrm{inact}}/K_{\mathrm{I}}\bigr)$, which falls in inverse proportion to the incubation time.

![Competitive ABPP with a covalent and a reversible inhibitor (simulated, $k_{\mathrm{inact}} = 0.01\,\mathrm{s^{-1}}$, $K_{\mathrm{I}} = 1\,\mu\mathrm{M}$). A: remaining probe labeling against inhibitor concentration after 15 and 60 min of pre-incubation, compared with a reversible inhibitor of $\mathrm{IC}_{50} = 1\,\mu\mathrm{M}$. B: the apparent $\mathrm{IC}_{50}$ of the covalent inhibitor falls with the incubation time; that of the reversible one does not.](./plots/competitive-abpp.py)

This is why the potency of a covalent compound has to be reported as $k_{\mathrm{inact}}/K_{\mathrm{I}}$, or at a stated incubation time, and why two covalent compounds can be ranked only under the same conditions. A classic demonstration of the selectivity information that competitive profiling provides is the work on inhibitors of fatty acid amide hydrolase (FAAH). The carbamate URB597 inhibits FAAH but in tissue proteomes also labels several carboxylesterases of the liver, whereas urea-based FAAH inhibitors of later generations (PF-3845 and PF-04457845) were found to react with FAAH alone among the serine hydrolases detected, which explained differences in their tolerability and led to the selection of the clean compound for clinical development.

### 5.6.4. What ABPP Does Not Tell

An activity-based probe measures that an active site is accessible to the warhead, not how fast the enzyme turns over a substrate, and the extent of labeling is a poor proxy for catalytic activity when the probe and the substrate bind differently. A probe is also only as complete as its chemistry: enzymes without a nucleophile in the active site (many kinases, metalloenzymes) need directed probes that bind through a recognition element and a photoreactive group, which are less specific. The comparison with the reactivity profiling of [Section 5.5.3](#sec-5.5.3) is useful. In ABPP the reactive residue is the catalytic one by construction of the probe, so that labeling means activity; in reactivity profiling the probe is a general electrophile, and the interpretation of a reactive residue has to come from elsewhere.

## Summary

- Reagents give the mass spectrometer five kinds of information: mass tags for quantification, affinity handles for enrichment, cross-links for proximity, covalent probes for activity and reactivity, and, without any modification, ligand-induced stability (Section 5.1).
- Isobaric tags (an NHS ester, a balancer and a reporter) are attached to the amines of peptides; the bond between reporter and balancer breaks in fragmentation, so that all samples give one peak in MS1 and the reporter ions in MS2. Channels differing by $^{13}\mathrm{C}$ against $^{15}\mathrm{N}$ need resolving power above about 30 000. Dimethylation and ICAT use reductive amination and cysteine alkylation (Section 5.2).
- Cross-linkers (NHS esters, photoreactive diazirines) give upper bounds for distances; the quadratic search for linked peptide pairs is relieved by enrichment through charge and by MS-cleavable sulfoxide linkers (Section 5.3).
- Biotin–streptavidin binds too strongly for gentle elution; desthiobiotin and cleavable linkers (disulfide, silyl ether, azobenzene, o-nitrobenzyl, TEV) release the proteins or peptides and leave a defined remnant (Section 5.4).
- Chemoproteomics finds the proteins that react with, bind to or are stabilized by a compound: immobilized ligands with competition, photoaffinity probes, isoTOP-ABPP of cysteine reactivity, and thermal profiling, in which $\Delta T_{\mathrm{m}} \approx (R T_{\mathrm{m}}^2/\Delta H_{\mathrm{u}})\ln(1 + [\mathrm{L}]/K_{\mathrm{d}})$ (Section 5.5).
- ABPP uses mechanism-based warheads to label only active enzymes; competitive ABPP measures potency and selectivity against many enzymes together, and for covalent inhibitors the apparent $\mathrm{IC}_{50}$ depends on time through $k_{\mathrm{inact}}/K_{\mathrm{I}}$ (Section 5.6).

## Questions

1. You must compare protein abundances in tumor samples from 30 patients and in a reference. Why would you choose isobaric labeling over SILAC, and how would you design the sets?

   **Answer** SILAC requires that cells grow in labeled medium, which is impossible for patient tissue (and possible for animals only with labeled diets), whereas isobaric tags are added to peptides of any sample. A 16- or 18-plex set takes 15–17 patients plus one or two channels for a common reference made of the pooled material; the same reference in every set puts the sets on one scale, so that the ratios of each patient to the reference can be compared between sets. Patients of all groups (tumor and normal, stages, sexes) must be distributed over the sets, not confined to one set, otherwise differences between groups cannot be separated from differences between sets. The compression of ratios by co-isolated peptides has to be reduced by narrow isolation windows or an MS3 method.

2. A protein has $T_{\mathrm{m}} = 325\,\mathrm{K}$ and $\Delta H_{\mathrm{u}} = 400\,\mathrm{kJ\,mol^{-1}}$. By how much should a ligand with $K_{\mathrm{d}} = 50\,\mathrm{nM}$ at $1\,\mu\mathrm{M}$ shift its melting temperature, and which protein of the same $K_{\mathrm{d}}$ would show a larger shift?

   **Answer** $[\mathrm{L}]/K_{\mathrm{d}} = 20$, so $\Delta T_{\mathrm{m}} \approx (8.314 \times 10^{-3} \times 325^2/400)\ln 21 = 2.20 \times 3.04 \approx 6.7\,\mathrm{K}$. The shift is inversely proportional to $\Delta H_{\mathrm{u}}$, so a smaller protein, which unfolds with a lower enthalpy, shifts more for the same ligand; a protein of $\Delta H_{\mathrm{u}} = 200\,\mathrm{kJ\,mol^{-1}}$ would shift by about $13\,\mathrm{K}$ (the linear approximation becomes less accurate for large shifts, and the assumption that $K_{\mathrm{d}}$ does not change with temperature overestimates the effect).

3. An irreversible inhibitor has $k_{\mathrm{inact}}/K_{\mathrm{I}} = 10^4\,\mathrm{M^{-1}\,s^{-1}}$ for enzyme A and $10^3\,\mathrm{M^{-1}\,s^{-1}}$ for enzyme B, both well below saturation. Estimate the $\mathrm{IC}_{50}$ of each in competitive ABPP after 30 min, and say what changes if the pre-incubation is 2 h.

   **Answer** $\mathrm{IC}_{50} \approx \ln 2/(t\,k_{\mathrm{inact}}/K_{\mathrm{I}})$ with $t = 1800\,\mathrm{s}$: for A, $0.693/(1800 \times 10^4) = 3.9 \times 10^{-8}\,\mathrm{M}$ (39 nM); for B, 385 nM. The selectivity ratio, 10, is the ratio of the second-order rate constants and does not change with time, but both values fall by a factor of four at 2 h (10 nM and 96 nM). A reversible competitor would show no such change, and an irreversible inhibitor that reaches the saturation range ($[\mathrm{I}] \gg K_{\mathrm{I}}$) is limited by $k_{\mathrm{inact}}$, so the simple formula no longer applies there.

4. In a cross-linking experiment with DSS on a complex, you obtain 200 links, of which 12 connect residues whose $\mathrm{C}\alpha$ atoms are $38$–$45\,\text{Å}$ apart in a crystal structure. List chemical and biological explanations.

   **Answer** The upper bound of about $30\,\text{Å}$ applies to a rigid structure; if the complex is flexible or adopts several conformations, residues can approach more closely in some of them than in the crystal. The links may connect two copies of the complex in an oligomer or aggregate (intermolecular links of an oligomer are indistinguishable from intramolecular ones when both peptides are identical). The crystal may be in a different state from that in solution. And some of the matches may be false: a target–decoy estimate of a few percent of 200 links includes a handful of false ones, which are usually the long ones. Experimentally, links to the same residues in samples with different cross-linker concentrations, or the use of a second cross-linker chemistry, can separate real long-distance links from noise.

5. Why does a cysteine that reacts rapidly with IA-alkyne tend to be functionally important, and why is this not a sufficient criterion?

   **Answer** Fast reaction requires a thiolate, so the $\mathrm{p}K_{\mathrm{a}}$ of the thiol must be lowered by the environment (a nearby cationic group, an N-terminal helix dipole, hydrogen bonding), which is the very feature that catalytic and regulatory cysteines need to be nucleophilic at neutral pH; hyper-reactive cysteines are therefore enriched in active sites, in redox-sensitive switches and in metal-binding sites. It is not a sufficient criterion because a low $\mathrm{p}K_{\mathrm{a}}$ may arise from the structure of the protein without being used for anything, because accessibility to a bulky electrophile also matters, and because a ligand that modifies a reactive cysteine need not affect the protein's function; additional evidence from mutation of the cysteine or from an activity assay is required.
