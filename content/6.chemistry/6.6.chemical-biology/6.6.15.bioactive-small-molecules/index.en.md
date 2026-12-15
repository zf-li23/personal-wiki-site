---
title: Bioactive Small Molecules, Screening, Optimization and Protein Interactions
description: How small molecules act on targets (binding thermodynamics and kinetics, residence time, covalent inhibition, transition-state analogs); finding hits (fragment-based discovery, virtual and covalent-fragment screening); optimization (structure-activity relationships, ligand efficiency, ADME, metabolic soft spots and bioisosteres); modulating protein-protein interactions (hot spots, BH3 mimetics, nutlins, interface stabilizers); and the KRAS G12C inhibitors as a case.
---

A compound found in a screen is a starting point and not a result. Between a hit that gives a signal at $10\,\mu\mathrm{M}$ and a molecule that can be used as a probe or a drug lie several rounds of chemistry guided by measurements of binding, selectivity, stability and permeability. This chapter treats that route as an applied physical-organic problem. It begins with what determines the strength and duration of the binding of a small molecule to a protein (15.1), turns to the strategies of finding starting points (15.2) and of optimizing them (15.3), and then to the class of targets that conventional enzyme-inhibitor thinking handles badly: protein–protein interactions (15.4, 15.5). A single case, the covalent inhibitors of the oncoprotein KRAS (15.6), brings together fragment screening, covalent chemistry and structure-based design.

Several things that belong to this story are in other chapters and are only recalled here. The design of phenotypic and target-directed screens, the Z′ factor, selectivity windows and the criteria for a chemical probe are in [6.6.7](/6.6.7#sec-7.6.1); the kinetics of covalent kinase inhibitors and resistance mutations are in [6.6.10](/6.6.10#sec-10.5.2); libraries are in [6.6.14](/6.6.14); the enzymology of inhibition ($K_\mathrm{I}$, $\mathrm{IC_{50}}$, the Cheng–Prusoff relation) is in [7.1.9](/7.1.9#sec-9.4.1); and the statistical thermodynamics of binding is in [7.6.3](/7.6.3#sec-3.3.1). The pharmacology and the disease biology of the targets are not treated.

## 15.1. How a Small Molecule Acts on a Target

### 15.1.1. Affinity: Free Energy and Its Components

For a one-site binding equilibrium $\ce{P + L <=> PL}$ the dissociation constant $K_\mathrm{d} = [\mathrm{P}][\mathrm{L}]/[\mathrm{PL}]$ is related to the standard free energy of binding by

$$
\Delta G^\circ = RT\ln\frac{K_\mathrm{d}}{c^\circ}, \qquad \text{so that } K_\mathrm{d} = 10\,\mathrm{nM} \text{ corresponds to } \Delta G^\circ \approx -11\,\mathrm{kcal\,mol^{-1}} \text{ at } 298\,\mathrm{K}.
\tag{15.1}
$$

Each factor of ten in $K_\mathrm{d}$ corresponds to $RT\ln 10 = 1.36\,\mathrm{kcal\,mol^{-1}}$. A nanomolar binder therefore needs only about $-12\,\mathrm{kcal\,mol^{-1}}$ of net free energy, small compared with the many contributions that sum to it: the hydrophobic effect (the release of ordered water from the surface of the ligand and the pocket), hydrogen bonds and salt bridges that must compete with those formed with water, van der Waals contacts, and the penalty of losing the ligand's translational, rotational and conformational freedom. These terms are large and of opposite sign (enthalpy–entropy compensation), and the net value is small and hard to predict, which is the fundamental reason why optimization proceeds by measurement and not by calculation.

Two consequences matter in practice. First, binding free energy grows with contact area, but only if the atoms added are used. A larger ligand pays a larger entropic cost and gains less per atom as it grows, so beyond a molecular mass of about 500 Da affinity rarely rises further (Section 15.3.1). Second, rigidifying a ligand in its bound conformation, by cyclization or by introducing a double bond, reduces the entropic cost of binding; a rigidified analog gains affinity only if the bound conformation was guessed correctly and otherwise loses it completely.

### 15.1.2. Kinetics: $k_\mathrm{on}$, $k_\mathrm{off}$ and Residence Time

The dissociation constant is the ratio of two rate constants, $K_\mathrm{d} = k_\mathrm{off}/k_\mathrm{on}$, and compounds with the same $K_\mathrm{d}$ can behave very differently.

**Definition 15.1.1 (Residence Time)** The **residence time** of a ligand on its target is the mean lifetime of the complex, $\tau = 1/k_\mathrm{off}$.

The association rate of a small molecule with a protein is limited by diffusion to about $10^8$–$10^9\,\mathrm{M^{-1}\,s^{-1}}$ ([7.6.3](/7.6.3#sec-3.5.1)) and typically lies between $10^5$ and $10^7\,\mathrm{M^{-1}\,s^{-1}}$, because only a fraction of collisions have the correct orientation and because some targets must change conformation to bind. The dissociation rate constant varies over many more orders of magnitude, from $1\,\mathrm{s^{-1}}$ to below $10^{-5}\,\mathrm{s^{-1}}$ (days), and it is $k_\mathrm{off}$ that distinguishes tight binders. Surface plasmon resonance, which immobilizes the target on a sensor chip and monitors the mass change as a solution of the compound flows past, measures both constants directly: the response approaches equilibrium exponentially with rate $k_\mathrm{obs} = k_\mathrm{on}c + k_\mathrm{off}$ at concentration $c$ and decays after the injection as $\mathrm{e}^{-k_\mathrm{off}t}$.

![Simulated surface plasmon resonance sensorgrams for 1:1 binding. Left: five concentrations of a compound with $k_\mathrm{on} = 10^5\,\mathrm{M^{-1}\,s^{-1}}$ and $k_\mathrm{off} = 10^{-3}\,\mathrm{s^{-1}}$ ($K_\mathrm{d} = 10$ nM); the dotted line marks the end of the injection. Right: two compounds with the same $K_\mathrm{d}$ and the same concentration whose dissociation phases differ by a factor of 100 in time](./plots/spr-sensorgram.py)

Residence time matters because in an organism the concentration of a drug is not constant. After a dose, its free concentration rises and falls on the time scale of absorption and clearance; a compound that dissociates in seconds loses occupancy as soon as the concentration drops, whereas one with a residence time of hours keeps the target occupied after the plasma level has fallen. Slow dissociation is often the result of a conformational change of the protein after the initial encounter (induced fit), which is one reason why type II kinase inhibitors ([6.6.10](/6.6.10#sec-10.5.1)) act longer than their equilibrium affinities suggest. The argument has limits: it applies only when rebinding is slow compared with clearance and when the target turnover is slow, and for a target whose protein is resynthesized quickly the benefit disappears.

### 15.1.3. Covalent Inhibitors

**Definition 15.1.2 (Covalent Inhibitor)** A **covalent inhibitor** is a compound that binds its target first reversibly, with dissociation constant $K_\mathrm{I}$, and then forms a covalent bond with a nucleophilic residue, at rate constant $k_\mathrm{inact}$.

The two-step scheme, the observed rate $k_\mathrm{obs} = k_\mathrm{inact}[\mathrm{I}]/(K_\mathrm{I} + [\mathrm{I}])$ and the efficiency $k_\mathrm{inact}/K_\mathrm{I}$ are treated in [6.6.10](/6.6.10#sec-10.5.2) and [7.1.9](/7.1.9#sec-9.4.4). What must be added here is the design rule. The reactivity of the electrophile (the warhead) should be as low as is consistent with reaction in the pocket. A highly reactive group such as a chloroacetamide labels any accessible cysteine and is a liability; a weakly reactive acrylamide reacts at a useful rate only when binding places it next to a cysteine for a long time, so that the selectivity comes from the reversible step and the covalent bond converts a good binder into a durable one. Among the warheads in use are acrylamides, vinyl sulfonamides, chloro- and fluoroacetamides, nitriles and cyanoacrylamides (reversible), sulfonyl fluorides, which can target Tyr, Lys and His, and boronic acids, which form reversible bonds with Ser and Thr.

Reversible and mechanism-based inhibition are related ideas. A *transition-state analog* is a stable compound whose structure resembles the transition state of the enzymatic reaction, which the enzyme binds more tightly than substrate by a ratio that in principle approaches $K_\mathrm{M}/K_\mathrm{TS}$ ([7.1.8](/7.1.8)). The neuraminidase inhibitors oseltamivir and zanamivir mimic the oxocarbenium-like transition state of sialic acid cleavage, and the hydroxyethylene core of the HIV protease inhibitors mimics the tetrahedral intermediate of amide hydrolysis. A *mechanism-based* (suicide) inhibitor is a substrate that the enzyme converts into a reactive species in the active site, which then modifies it; vigabatrin and eflornithine, which inactivate GABA aminotransferase and ornithine decarboxylase through their pyridoxal phosphate cofactors, and clavulanate, which acylates and then inactivates $\beta$-lactamases, are examples.

### 15.1.4. Allosteric Binding

A ligand that binds outside the site of the natural substrate can change the conformational equilibrium of the protein ([7.6.4](/7.6.4)). Allosteric compounds are attractive because the sites that bind natural ligands are conserved within a family, whereas allosteric pockets are not; the MEK inhibitors and asciminib, discussed in [6.6.10](/6.6.10), are cases. Their disadvantage is that the pocket is often visible only in one conformation of the protein, so that a screen on a different conformation will not find it, and the structure–activity relationship may be sensitive to the assay (a compound may increase, decrease or leave unchanged the activity depending on how the readout is made).

## 15.2. Finding Starting Points

### 15.2.1. Screening Revisited

The mechanics of screening, meaning the choice of biochemical or cell-based assays, the Z′ factor, the confirmation cascade and the typical artifacts (aggregation, interference, reactivity), are in [6.6.7](/6.6.7#sec-7.6.1). Two strategies for what to screen determine what is found. A *target-based* screen measures the effect of a compound on a purified protein and gives a hit for which the mechanism is known but whose action in a cell is not guaranteed. A *phenotypic* screen measures a change in a cell or organism and gives hits that are active in a physiological context, with the target to be determined afterward ([6.6.7](/6.6.7#sec-7.2.3)). Analyses of the origins of first-in-class drugs have found that phenotypic screens contributed more than their share relative to the effort invested, a result usually explained by the fact that they do not require that the biology of the target be understood beforehand. Libraries of $10^5$ to $10^6$ compounds ([6.6.14](/6.6.14)) give hit rates of 0.01–1 %, most of which are artifacts or have no useful potency.

### 15.2.2. Fragment-Based Drug Discovery

**Definition 15.2.1 (Fragment-Based Drug Discovery)** **Fragment-based drug discovery** (FBDD) screens small compounds ("fragments", typically 8–20 heavy atoms and molecular mass below about 300 Da) at high concentration for weak binding, determines how they bind, and builds them into larger ligands by chemistry guided by structure.

The argument for starting small is statistical. A compound of molecular mass 450 Da has so many features that the probability that all of them fit a given pocket is very low, but the probability that some part fits is high; if a collection of $10^3$ fragments represents a larger library of drug-like compounds, binding that is lost by missing a part is recovered by the possibility of growing from the part that does fit. A fragment library of a thousand to a few thousand compounds therefore samples chemical space more efficiently than a library of a million larger ones. The guideline for fragments is the "rule of three" (Congreve, 2003): molecular mass of 300 Da or less, calculated logP of 3 or less, and no more than three hydrogen-bond donors and acceptors each.

Fragments bind weakly ($K_\mathrm{d}$ from $0.1$ to $10\,\mathrm{mM}$), so the assay must be sensitive and not subject to artifacts at high concentration: ligand-observed NMR, surface plasmon resonance, thermal shift measurements, and above all X-ray crystallography, in which soaking a crystal of the protein in a fragment cocktail shows directly where the fragment sits. Weak binding raises the question of how to judge a fragment, because potency is not the criterion. The criterion is the efficiency with which the atoms are used.

**Definition 15.2.2 (Ligand Efficiency)** The **ligand efficiency** of a compound with dissociation constant $K_\mathrm{d}$ and $N_\mathrm{HA}$ non-hydrogen atoms is the binding free energy per heavy atom,

$$
\mathrm{LE} = \frac{-\Delta G^\circ}{N_\mathrm{HA}} = \frac{RT\ln 10\;\mathrm{p}K_\mathrm{d}}{N_\mathrm{HA}} \approx \frac{1.37\,\mathrm{p}K_\mathrm{d}}{N_\mathrm{HA}}\ \mathrm{kcal\,mol^{-1}}\ \text{per heavy atom}.
\tag{15.2}
$$

A fragment with $K_\mathrm{d} = 1\,\mathrm{mM}$ and 12 heavy atoms has $\mathrm{LE} = 1.37\times3/12 = 0.34$, a respectable value, whereas an optimized drug with $K_\mathrm{d} = 1\,\mathrm{nM}$ and 40 heavy atoms has $0.31$. Values above about 0.3 are taken to indicate a good starting point, and the aim of optimization is to maintain the efficiency while the compound grows. A related measure that penalizes lipophilicity, the lipophilic ligand efficiency $\mathrm{LLE} = \mathrm{p}K_\mathrm{d} - \log P$, guards against the common route to potency by adding hydrophobic bulk, which raises binding by the hydrophobic effect but lowers solubility and selectivity.

![Affinity ($\mathrm{p}K_\mathrm{d}$) against the number of heavy atoms with lines of constant ligand efficiency (illustrative values). A fragment ($K_\mathrm{d} = 1$ mM, 12 heavy atoms) grown efficiently to a 3 nM lead keeps $\mathrm{LE}$ near 0.35–0.4; a path that adds atoms with little gain in affinity ends at a larger and less efficient molecule](./plots/ligand-efficiency.py)

There are three routes from a fragment to a lead. *Growing* adds groups to the fragment toward neighboring pockets, guided by the structure. *Linking* joins two fragments that bind adjacent subsites with a linker; because the free energy of the joined molecule can exceed the sum of the two by the entropy that was paid once and not twice (the "superadditivity" of Jencks), a linked pair of weak fragments can be a strong binder, but the geometry of the linker has to be right. *Merging* combines overlapping fragments into one. The approach has produced approved drugs, among them vemurafenib, the inhibitor of the mutant BRAF kinase in melanoma, which was grown from a 7-azaindole fragment that binds the hinge of the kinase through two hydrogen bonds, and venetoclax (Section 15.4.3), whose origin was a linking of two fragments found by NMR.

```smiles
c1cnc2[nH]ccc2c1 7-azaindole (fragment)
CCCS(=O)(=O)Nc1ccc(F)c(C(=O)c2c[nH]c3ncc(-c4ccc(Cl)cc4)cc23)c1F vemurafenib
```

### 15.2.3. Computation and DNA-Encoded Libraries

Virtual screening docks the structures of compounds from large virtual libraries (up to $10^9$ or more compounds for ultra-large libraries) into a pocket, scores the fit with a force field or empirical function ([7.6.15](/7.6.15)), and tests the best-scored compounds. Hit rates of docking campaigns are higher than for random screens, but the scores correlate poorly with affinity, and the method depends on a structure of the right conformational state of the protein (the structure-prediction methods of [7.6.15](/7.6.15) have extended it to targets without experimental structures, with more uncertainty). DNA-encoded libraries ([6.6.14](/6.6.14#sec-14.2.4)) screen $10^8$–$10^{10}$ compounds by affinity selection in one tube, and are also now a source of starting points of industry.

### 15.2.4. Covalent Fragments

A variant uses fragments that carry a weakly reactive electrophile (an acrylamide or a chloroacetamide) and screens by mass spectrometry for covalent labeling of a particular cysteine, or in cells by competition with a broad cysteine-directed probe ([6.6.5](/6.6.5)). The covalent bond makes even weak reversible binding visible, since it converts an equilibrium of millimolar affinity into an irreversible mark. The approach found the lead for KRAS G12C (Section 15.6) and has been used to map ligandable cysteines across the proteome. Disulfide *tethering* (Erlanson, Wells and coworkers) uses the same principle with a reversible bond: a library of disulfide-bearing fragments is equilibrated with a protein that has a cysteine near the site of interest, in the presence of a reducing agent at a concentration chosen so that only fragments that bind favorably remain attached.

## 15.3. Optimizing a Hit

### 15.3.1. Structure–Activity Relationships

**Definition 15.3.1 (Structure–Activity Relationship)** A **structure–activity relationship** (SAR) is the dependence of a biological or physical property of a series of compounds on their structure, determined by making and testing systematic variants of a lead.

An SAR campaign changes one feature at a time (a substituent, a ring, a stereocenter) and measures the effect. A comparison of two compounds that differ in one feature (a matched pair) is the unit of the analysis; the change of a methyl to a hydrogen, of a phenyl to a pyridyl or of a chlorine to a fluorine shows whether the group makes contact, accepts or donates a hydrogen bond or must be desolvated. The information from the SAR is plotted as potency against a property such as $\log P$ or molecular mass, with the lines of constant LE or LLE as guides (Section 15.2.2), so that a modification that gains potency only by size or lipophilicity is distinguished from one that is useful. Activity cliffs, in which a small change in structure causes a change in potency by a factor of a hundred or more, are common and often point to a specific interaction or to a change in binding mode, and an unexpected cliff is a reason to obtain a crystal structure.

### 15.3.2. ADME

Potency in a test tube is of no value if a compound does not reach its target. The properties that decide this are grouped as ADME.

**Definition 15.3.2 (ADME)** **ADME** stands for absorption, distribution, metabolism and excretion: the processes by which a compound enters the body, spreads among tissues, is chemically transformed and is eliminated, and which together determine the concentration of the free compound at the target as a function of time.

- *Absorption.* A compound taken orally has to dissolve and cross the intestinal epithelium. Solubility depends on crystal-lattice energy and lipophilicity; permeability on size, polarity and charge (the rule of five, [6.6.14](/6.6.14#sec-14.1.3)). Efflux transporters such as P-glycoprotein return many compounds to the lumen.
- *Distribution.* Only the unbound compound is active; binding to plasma albumin and to lipids affects the amount that is free, and lipophilic bases accumulate in acidic lysosomes. Entry into the brain requires crossing the blood–brain barrier, which favors low polar surface area.
- *Metabolism.* The liver oxidizes lipophilic compounds, mostly by cytochrome P450 enzymes, to more polar products that can be conjugated and excreted (glucuronidation, sulfation). Sites that are oxidized readily are metabolic soft spots: benzylic and allylic C–H bonds, para positions of unsubstituted phenyl rings, N- and O-methyl groups, and electron-rich heteroaromatics.
- *Excretion.* Renal and biliary clearance remove the compound and its metabolites; the half-life is determined by clearance and by the volume of distribution.

A series of strategies address metabolic instability. Blocking the soft spot with a group that cannot be oxidized (a fluorine in place of a para hydrogen, a trifluoromethyl in place of a methyl) removes the site, because the C–F bond (about $116\,\mathrm{kcal\,mol^{-1}}$) is much stronger than C–H and the electronegativity of fluorine also deactivates the ring toward oxidation. Replacement of hydrogen by deuterium at the site slows the oxidation by a primary kinetic isotope effect, which can reduce the rate by a factor of two to seven in the rate-limiting C–H cleavage (deutetrabenazine, approved in 2017, is an example). Lowering lipophilicity, which reduces affinity for the lipophilic active sites of cytochromes, is generally effective.

```smiles
CC(=O)Nc1ccc(C)cc1 soft spot: benzylic oxidation
CC(=O)Nc1ccc(C(F)(F)F)cc1 blocked: CF3
CC(=O)Nc1ccc(F)cc1 blocked: para F
```

### 15.3.3. Bioisosteres

**Definition 15.3.3 (Bioisostere)** Two groups are **bioisosteres** when they have similar size, shape or electronic character, so that exchanging them keeps the biological activity while changing physical or pharmacokinetic properties.

Common examples are carboxylic acid and tetrazole (both are acidic with $\mathrm{p}K_\mathrm{a}$ near 4.5–5, but the tetrazole is more lipophilic and resistant to glucuronidation, as in losartan), an amide and a 1,2,4-oxadiazole or a 1,2,3-triazole (a peptide-bond replacement that resists proteases, [6.6.16](/6.6.16)), phenyl and pyridyl rings (the nitrogen lowers $\log P$ and adds a hydrogen-bond acceptor), and hydrogen and fluorine. The substitution of $\mathrm{C}$–$\mathrm{H}$ by $\mathrm{C}$–$\mathrm{F}$ is the most frequently used and is much more than isosteric, since fluorine alters the $\mathrm{p}K_\mathrm{a}$ of nearby amines, the conformation of the ring and the lipophilicity.

```smiles
c1ccccc1C(=O)O benzoic acid
c1ccccc1-c1nnn[nH]1 5-phenyltetrazole
```

### 15.3.4. The Clinical Frame

After the identification of a candidate with acceptable potency, selectivity, ADME and safety in animals, the route to a drug is through three phases of clinical trials, the first in healthy volunteers to establish safety and pharmacokinetics, the second in patients to find a dose and a signal of efficacy, and the third in larger numbers to establish benefit against the standard of care, followed by regulatory approval. The majority of compounds that enter the clinic fail, mostly in phase II for lack of efficacy and in phase I and III for safety; the failures are the reason why chemical-biology criteria such as target engagement in cells and selectivity profiling are applied before a compound is advanced. The clinical stages are mentioned here only as the frame in which the chemistry takes place.

## 15.4. Protein–Protein Interactions as Targets

### 15.4.1. Why They Are Different

**Definition 15.4.1 (Protein–Protein Interaction)** A **protein–protein interaction** (PPI) is the specific, noncovalent association of two proteins, or of a protein with a peptide segment of another, through a contact interface. PPIs organize signaling, assembly and regulation in the cell, and the human interactome is estimated to contain several hundred thousand of them.

PPIs are a large class of targets, and their involvement in disease is well established, yet few of them were successfully treated by small molecules until the last twenty years. Chemistry gives the reasons. The substrate-binding site of an enzyme is a pocket that evolved to bind a small molecule and has well-defined chemical features, and a known substrate or product gives the first lead. A PPI interface is large (typically $1000$–$2000\,\mathrm{\AA^2}$ buried on each side), flat or only gently curved, more hydrophobic than the rest of the surface, and has no small natural ligand to imitate; a small molecule covers $300$–$1000\,\mathrm{\AA^2}$ at most, and so cannot compete with the whole surface.

### 15.4.2. Hot Spots

The decisive observation is that the free energy of binding is not spread evenly over the interface.

**Definition 15.4.2 (Hot Spot)** A **hot spot** of a protein interface is a small set of residues that contribute most of the binding free energy: replacing one by alanine lowers the binding free energy by $2\,\mathrm{kcal\,mol^{-1}}$ or more.

Clackson and Wells (1995) showed by alanine scanning of the complex of human growth hormone with its receptor that, of the 31 side chains of the hormone in contact with the receptor, a small number, clustered at the center, accounted for most of the binding energy. Hot spots are enriched in Trp, Arg and Tyr, are buried and shielded from solvent by surrounding residues that act as a "lid", and often form a pocket in which a small molecule can sit. This is what makes small-molecule inhibitors feasible: the ligand has to imitate a handful of side chains and not the whole surface, and the interfaces contain deeper pockets near the hot spots. Methods to find hot spots are alanine scanning, computational scanning, and fragment screening by crystallography, in which fragments cluster at the hot spots.

Several approaches have been used to find the interactions to target. Yeast two-hybrid screens, in which an interaction of two proteins reconstitutes a transcription factor from its DNA-binding and activation domains, and affinity purification followed by mass spectrometry ([6.6.5](/6.6.5)) or proximity labeling ([6.6.3](/6.6.3#sec-3.5.4)) map interactions; surface plasmon resonance and fluorescence methods characterize them quantitatively.

### 15.4.3. Competitive Inhibitors

*Peptide-mimicking inhibitors.* When the interface contains a short peptide segment bound in a groove, a small molecule can imitate its key side chains. The tumor suppressor p53 binds MDM2, which ubiquitinates it and marks it for degradation ([6.6.12](/6.6.12)), through an $\alpha$-helix of p53 in which three residues, Phe19, Trp23 and Leu26, insert into a hydrophobic cleft of MDM2. The nutlins (Vassilev and coworkers, 2004), *cis*-imidazolines with three aryl and alkyl substituents placed at the positions of the three side chains, bind the cleft with an affinity in the range of 100 nM and release p53 in cells that carry wild-type p53; they were the first potent small-molecule inhibitors of a PPI that act in cells.

```smiles
CC(C)Oc1cc(OC)ccc1C1=NC(c2ccc(Cl)cc2)C(c2ccc(Cl)cc2)N1C(=O)N1CCNC(=O)C1 nutlin-3 (the active enantiomer is nutlin-3a; stereochemistry not shown)
```

*BH3 mimetics.* The proteins of the BCL-2 family decide whether a cell undergoes apoptosis. The anti-apoptotic members (BCL-2, BCL-xL, MCL-1) bind the BH3 helix of pro-apoptotic members in a hydrophobic groove, and cancer cells that depend on them can be killed by displacing the BH3 helix. Rosenberg, Fesik and coworkers at Abbott used NMR-based fragment screening ("SAR by NMR") to find two weak ligands (biphenyl acid and a naphthol-type group) that bind adjacent subpockets of BCL-xL and linked them; optimization gave ABT-737 (2005), which has nanomolar affinity but is not orally available. Its oral analog navitoclax (ABT-263) inhibits BCL-2 and BCL-xL, and the latter causes thrombocytopenia, because platelets depend on BCL-xL. Removal of the interaction with BCL-xL by structure-based design gave venetoclax (ABT-199), selective for BCL-2 with picomolar affinity (approved in 2016 for chronic lymphocytic leukemia). It is a very large molecule (molecular mass 868 Da) outside the rule of five, which shows that for targets of this type the permeability rules have to be relaxed.

```smiles
CC1(C)CCC(=C(C1)c1ccc(Cl)cc1)CN1CCN(CC1)c1ccc(c(c1)Oc1cnc2[nH]ccc2c1)C(=O)NS(=O)(=O)c1ccc(NCC2CCOCC2)c(c1)[N+]([O-])=O venetoclax
```

*Peptidomimetic and constrained peptides.* If no small molecule can reproduce the epitope, the epitope itself can be stabilized: $\alpha$-helices by hydrocarbon staples or other constraints, $\beta$-turns by mimics, and miniature proteins that present a helix on a stable scaffold ([6.6.16](/6.6.16)). *Surface mimetics*, synthetic scaffolds (calixarenes, porphyrins, cyclodextrin dimers) that present hydrophobic and charged groups over a large area, bind the exterior of a protein with defined stoichiometry and compete with partner proteins, but they are large and difficult to optimize.

### 15.4.4. Allosteric Inhibitors

A compound can also disrupt a PPI without touching the interface by binding elsewhere and shifting the conformational equilibrium to a state that cannot bind the partner ([7.6.4](/7.6.4)). The principle is that of allosteric enzyme inhibition, and it relieves the difficulty of the large flat surface, because the allosteric pocket is a conventional one.

## 15.5. Stabilizing and Inducing Protein Interactions

Most known PPI modulators are inhibitors, but many biological processes would be better served by making an interaction tighter, or by creating one. The thermodynamic picture is simple: an inhibitor binds one partner preferentially and lowers the free energy of the dissociated state, whereas a stabilizer binds the complex preferentially and lowers the free energy of the associated state (figure).

![Schematic free-energy levels (illustrative values) of the partners A and B with a modulator. Left: an inhibitor I that binds A more tightly than B does puts the state A$\cdot$I + B below the complex A$\cdot$B. Right: a stabilizer S that binds the interface of the complex places A$\cdot$B$\cdot$S below A$\cdot$B](./plots/ppi-energy-levels.py)

Two modes of stabilization are known. In *allosteric* stabilization the compound binds a site away from the interface and strengthens the contact indirectly: paclitaxel binds a pocket in the $\beta$-subunit of tubulin in the polymer and strengthens lateral contacts between protofilaments, stabilizing microtubules. In *direct* stabilization the compound binds at or next to the interface. In the extreme case the compound binds one protein first and creates a surface for the second, so that two proteins that do not associate alone are brought together: FK506 and rapamycin bind FKBP12 and then calcineurin or the FRB domain of mTOR ([6.6.7](/6.6.7#sec-7.5), [6.6.14](/6.6.14#sec-14.6)). The less extreme case is the binding of a compound at the rim of an existing interface, where it makes contact with both proteins and increases the affinity. Fusicoccin A, a fungal diterpene glycoside, stabilizes the complex of 14-3-3 proteins with the plant plasma-membrane H$^+$-ATPase and with other phosphoserine-containing client proteins, and the same site on 14-3-3 has been used in the search for stabilizers of other client complexes. Brefeldin A, which blocks vesicular traffic from the Golgi apparatus, acts by binding at the interface between the GTPase ARF1 in its GDP-bound state and the Sec7 domain of its exchange factor, forming a dead-end ternary complex (an uncompetitive inhibitor that traps the complex: stabilization as a mode of inhibition). The drug tafamidis stabilizes the tetramer of transthyretin by binding the thyroxine sites at the dimer–dimer interface, and so prevents the dissociation that starts the formation of amyloid.

The same idea underlies the induction of an interaction that does not exist. A *bifunctional* molecule links a ligand of one protein to a ligand of another, as in proteolysis-targeting chimeras that bring an E3 ligase to a target ([6.6.12](/6.6.12#sec-12.4.1)), and a **molecular glue** does so through a single small molecule that alters one surface so that another binds ([6.6.12](/6.6.12#sec-12.4.3)). The thermodynamic requirement is not that the compound binds either protein strongly but that the ternary complex is more stable than the binary ones (positive cooperativity; [6.6.12](/6.6.12#sec-12.4.2)). The strategy extends to other effector proteins, for example to deubiquitinases, kinases and phosphatases, which a bifunctional compound can recruit to a target, and it moves the criterion of "druggability" from the existence of a pocket to the ability to alter a surface.

## 15.6. Case: KRAS G12C

### 15.6.1. A Target Without a Pocket

The RAS proteins are small GTPases that switch between an inactive GDP-bound and an active GTP-bound state ([7.1.15](/7.1.15)); KRAS is the most frequently mutated of them in cancer (pancreatic, colorectal and lung adenocarcinoma). The oncogenic mutations at Gly12, Gly13 and Gln61 impair GTP hydrolysis, which leaves the protein in the active state. For three decades KRAS was regarded as undruggable for two chemical reasons: the affinity of KRAS for GTP is in the picomolar range, which excludes competition at the nucleotide site at cellular concentrations of GTP in the hundreds of micromolar, and the surface has no deep pocket for an allosteric ligand.

### 15.6.2. Tethering Finds a Hidden Pocket

The G12C mutation (Gly12 replaced by Cys, found in about 13 % of lung adenocarcinomas) introduced a nucleophile that other RAS proteins lack. Ostrem, Shokat and coworkers (2013) screened a library of disulfide-containing fragments by tethering against KRAS G12C and found compounds that bind a previously unseen pocket under the switch II region, which is only present in the GDP-bound conformation. Binding in this pocket changes the position of switch II and decreases the affinity of the protein for the nucleotide exchange factor SOS, so that the protein cannot exchange GDP for GTP and is trapped in the inactive state. The compound has a double role: the reversible binding supplies the selectivity for the mutant, because wild-type KRAS has no Cys12 and the compound does not stay on it, and the covalent bond makes the occupancy persistent (the principles of Section 15.1.3). The kinetic selectivity for the GDP state is an essential property of the mechanism, because in cells KRAS cycles between states, and the covalent reaction depletes the GDP-bound pool.

### 15.6.3. From Tethering Hit to Drug

Optimization replaced the disulfide by an acrylamide and used structure-based design to fill the pocket: the piperazine acrylamide of the early compounds was retained, and new aryl groups that occupy a pocket formed by His95, Tyr96 and Gln99 improved the rate of covalent modification by several orders of magnitude. Sotorasib (AMG 510; Canon and coworkers, 2019) was approved in 2021 for KRAS G12C-mutated non-small-cell lung cancer and was the first drug against a RAS protein; adagrasib (MRTX849) followed in 2022. Both have an acrylamide placed on a piperazine, a biaryl group that fits the cryptic pocket, and a polar core, and the atropisomerism of the biaryl bond in sotorasib is part of the design, as only one rotamer fits.

```smiles
C=CC(=O)N1CCN(CC1C)c1nc(=O)n(-c2c(C)ccnc2C(C)C)c2nc(-c3c(O)cccc3F)c(F)cc12 sotorasib (stereochemistry not shown)
```

Resistance to these inhibitors appears in months and is of two kinds, which recall the logic of [6.6.10](/6.6.10#sec-10.5.3): mutations of Cys12 itself or of residues that form the pocket, which remove the covalent anchor, and activation of the pathway through other RAS isoforms or upstream kinases, which cannot be reached by an inhibitor that acts only on KRAS G12C in its GDP state. The next generation of compounds therefore addresses the active GTP-bound state: inhibitors that form a ternary complex with a cyclophilin (an abundant intracellular protein) and the GTP-bound RAS, in the manner of a molecular glue (Section 15.5), are in clinical development, and so are compounds directed at other KRAS mutants.

The case shows several things. A screen can find a ligand for a protein without a pocket if the screen is sensitive to weak binding (fragments, covalent capture); a mutation that is a cause of disease can also be a chemical handle for selectivity; and kinetic and structural properties of the target (the nucleotide cycle, the conformation of switch II) decide how an inhibitor must be designed as much as its affinity.

## Summary

- Affinity is a free energy (Eq. 15.1), with a factor of ten in $K_\mathrm{d}$ equal to $1.36\,\mathrm{kcal\,mol^{-1}}$ and large, compensating enthalpic and entropic terms. The residence time $1/k_\mathrm{off}$ (Definition 15.1.1) distinguishes compounds of equal $K_\mathrm{d}$; covalent inhibitors (Definition 15.1.2) obtain selectivity from the reversible step and durability from the bond.
- Fragment-based discovery (Definition 15.2.1) starts from small, weakly binding compounds, evaluated by ligand efficiency (Definition 15.2.2, Eq. 15.2), and grows, links or merges them by structure-guided chemistry; docking, DNA-encoded libraries and covalent fragments are complementary sources of starting points.
- Optimization is guided by structure–activity relationships (Definition 15.3.1) and keeps ligand efficiency and lipophilic efficiency under control while satisfying ADME (Definition 15.3.2): metabolic soft spots are blocked by fluorine, deuterium or a change in lipophilicity, and bioisosteres (Definition 15.3.3) change properties without changing binding.
- Protein–protein interactions (Definition 15.4.1) have large, flat interfaces, but the binding energy is concentrated in hot spots (Definition 15.4.2) that small molecules can address: nutlins imitate three side chains of p53, and venetoclax binds the BH3 groove of BCL-2.
- A modulator can also stabilize an interaction, allosterically (paclitaxel) or at the interface (rapamycin, fusicoccin, brefeldin A, tafamidis), and bifunctional compounds and molecular glues create new interactions.
- KRAS G12C was addressed by covalent tethering of a cryptic pocket in the GDP-bound state; the story combines fragment screening, covalent chemistry and structure-based optimization.

## Questions

1. Compound A has $K_\mathrm{d} = 20\,\mathrm{nM}$ and 28 heavy atoms; compound B has $K_\mathrm{d} = 200\,\mathrm{nM}$ and 20 heavy atoms. Which is the better starting point for optimization if the aim is a drug of 35 heavy atoms?

   **Answer** $\mathrm{LE}_\mathrm{A} = 1.37\times7.70/28 = 0.38$, $\mathrm{LE}_\mathrm{B} = 1.37\times6.70/20 = 0.46$. B is more efficient: at the same efficiency it would reach $\mathrm{p}K_\mathrm{d} = 0.46\times35/1.37 = 11.7$ with 35 atoms (a picomolar binder), whereas A at constant efficiency would reach $\mathrm{p}K_\mathrm{d}$ of 9.7. B is the better starting point, provided that its binding mode is known and the efficiency can be maintained, which it often cannot.

2. Two inhibitors have the same $K_\mathrm{d} = 10\,\mathrm{nM}$; one has $k_\mathrm{on} = 10^7\,\mathrm{M^{-1}\,s^{-1}}$ and the other $k_\mathrm{on} = 10^4\,\mathrm{M^{-1}\,s^{-1}}$. Find $k_\mathrm{off}$ and the residence time of each, and say in which situation the second is better.

   **Answer** $k_\mathrm{off} = K_\mathrm{d}k_\mathrm{on}$: $0.1\,\mathrm{s^{-1}}$ ($\tau = 10$ s) and $10^{-4}\,\mathrm{s^{-1}}$ ($\tau \approx 2.8$ h). The second keeps the target occupied for hours after its concentration has fallen, which is an advantage when the compound is cleared quickly and the target turns over slowly. It is not an advantage when the target is resynthesized within minutes, or when the compound is needed to reach equilibrium quickly (at 10 nM it takes about $1/(k_\mathrm{on}c + k_\mathrm{off}) = 1/(2\times10^{-4}\,\mathrm{s^{-1}})$, about 1.4 h to reach equilibrium).

3. A para-unsubstituted phenyl ring in a lead is oxidized rapidly in liver microsomes. Give three modifications and the risks of each.

   **Answer** (i) A para fluorine blocks the position, because the C–F bond is not oxidized, at the risk of changing the electrostatics and lipophilicity and of a shift of the oxidation to another position. (ii) Replacement of the ring by a pyridine lowers $\log P$ and the electron density of the ring, at the risk of losing a hydrophobic contact or of introducing a basic nitrogen that binds to cytochrome heme iron. (iii) Deuteration of the para position lowers the rate by a primary isotope effect, but the effect is small if C–H cleavage is not rate-limiting, and metabolism may be diverted to other positions ("metabolic switching").

4. A competitive inhibitor with dissociation constant $K_\mathrm{i}$ for protein A is used against the complex A$\cdot$B, whose dissociation constant is $K_\mathrm{d}^\mathrm{PPI} = 10\,\mathrm{nM}$, in a cell where free B is at $100\,\mathrm{nM}$. What $K_\mathrm{i}$ and free inhibitor concentration are needed to reduce the fraction of A bound to B from its starting value to $10\,\%$?

   **Answer** With competition, the fraction of A in the complex is $f = [\mathrm{B}]/\big([\mathrm{B}] + K_\mathrm{d}^\mathrm{PPI}(1 + [\mathrm{I}]/K_\mathrm{i})\big)$. Without inhibitor $f = 100/110 = 0.91$. For $f = 0.1$ one needs $K_\mathrm{d}^\mathrm{PPI}(1 + [\mathrm{I}]/K_\mathrm{i}) = 9[\mathrm{B}] = 900\,\mathrm{nM}$, so $1 + [\mathrm{I}]/K_\mathrm{i} = 90$ and $[\mathrm{I}] = 89K_\mathrm{i}$. An inhibitor with $K_\mathrm{i} = 10\,\mathrm{nM}$ must therefore be present at about $0.9\,\mu\mathrm{M}$ free, and one with $K_\mathrm{i} = 1\,\mu\mathrm{M}$ at about $89\,\mu\mathrm{M}$, which is out of reach. The inhibitor has to be about as potent as the interaction it displaces, or more, because the abundant partner competes at full strength; this is a main reason why PPI inhibitors need large, well-optimized binding surfaces.

5. (Design) You have a small-molecule ligand that binds a kinase and want to convert it into a compound that stabilizes the complex of the kinase with its regulatory partner instead of competing with the active site. Which structural and chemical information do you need, and how would you test whether the compound acts by stabilization?

   **Answer** Needed: a structure of the complex and of the compound bound to either partner, to see whether the compound can reach the interface at a position where a substituent could contact the partner. A test of stabilization: binding to the preformed complex is tighter than to the single protein, with positive cooperativity in surface plasmon resonance or isothermal calorimetry (the affinity of the partner increases in the presence of the compound); a ternary-complex crystal structure; thermal stabilization of the complex; and in cells, an increase and not a loss of a readout of the interaction (proximity ligation or a split-reporter assay). The pair of controls is a compound that binds the active site but cannot reach the interface, which should not stabilize.
