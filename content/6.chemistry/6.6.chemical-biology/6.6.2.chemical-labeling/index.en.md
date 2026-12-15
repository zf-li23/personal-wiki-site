---
title: "Chemical Labeling of Biomolecules: Bioconjugation and Bioorthogonal Reporters"
description: Design logic of bioconjugation (functional-group targets, competition between aminolysis and hydrolysis, degree of labeling); the main amine-, thiol- and carboxyl-directed reactions, crosslinkers and the biotin–streptavidin system; the practical use of bioorthogonal reactions (rate versus concentration, Staudinger ligation, CuAAC, SPAAC, tetrazine ligation, photoclick, carbonyl condensation); metabolic labeling of sugars, amino acids, lipids and nucleosides; and bioorthogonal cleavage and release.
---

Almost every technique in this course begins with the same step: attach something to a biomolecule. A fluorophore is attached to a protein to follow it in a cell, biotin to enrich it for mass spectrometry, a cytotoxic drug to an antibody to deliver it, a photocrosslinker to a ligand to find its target. The attached group can be large and complicated, but the reaction that attaches it must work on a biomolecule that cannot be heated, dried, protected or dissolved in organic solvent, and in the most demanding case it must work inside a living cell. This chapter treats that reaction as a design problem. It first covers the classical bioconjugation chemistry of the test tube, whose rules (pH windows, competing hydrolysis, degree of labeling) carry over to every later application, and then the bioorthogonal reactions that extend labeling to living systems, including the metabolic strategies that deliver a reactive handle to a chosen class of biomolecule.

Several parts of this chapter build on organic chemistry already covered. The reactivity of amino acid side chains, the definition of a **bioorthogonal reaction** and a first table of reaction types are in [6.5.33](/6.5.33#sec-33.3.5), with the mechanisms in [6.5.12](/6.5.12#sec-12.4.4), [6.5.24](/6.5.24#sec-24.8) and [6.5.26](/6.5.26). They are recalled here in one sentence each and are not derived again; this chapter concentrates on how the reactions are used, which constants decide between them, and what goes wrong. The structure and chemistry of proteins and sugars are in [7.1](/7.1), and the techniques that consume labeled molecules are the subject of the next chapters ([6.6.3](/6.6.3), [6.6.5](/6.6.5), [6.6.6](/6.6.6)).

## 2.1. The Design Logic of Bioconjugation

### 2.1.1. Targets and Partners

**Definition 2.1.1 (Bioconjugation)** Bioconjugation is the formation of a covalent bond between two molecules, at least one of which is a biomolecule, under conditions that the biomolecule tolerates.

A biomolecule offers a handful of functional groups that can serve as targets under mild conditions. The table lists them from the point of view of the design: which reactive partner is paired with which target, and what kind of bond results. The reactivity of the side chains themselves is tabulated in [6.5.33](/6.5.33#sec-33.3.5).

| Target | Where | Typical electrophilic partner | Bond formed |
|---|---|---|---|
| Primary amine | Lys side chain, N-terminus, amino-modified nucleic acids | Active ester (NHS ester), isothiocyanate, aldehyde with reduction | Amide, thiourea, secondary amine |
| Thiol | Cys side chain, thiol-modified oligonucleotides | Maleimide, haloacetamide, pyridyl disulfide | Thiosuccinimide, thioether, disulfide |
| Carboxyl | Asp, Glu, C-terminus, sialic acid | Carbodiimide followed by an amine | Amide |
| 1,2-Diol | Glycans, ribose of RNA | Periodate oxidation to aldehyde, then aminooxy or hydrazide | Oxime, hydrazone |
| Introduced handle | Azide, alkyne, tetrazine, strained alkene | Bioorthogonal partners (Section 2.3) | Triazole, dihydropyridazine |

The first four rows use groups that the biomolecule already has. Their drawback is multiplicity: a typical protein has many lysines, a few cysteines and dozens of carboxyl groups, so a reaction that is chemoselective for the functional group is not selective for the site. The last row reverses the logic. A handle that is absent from the biomolecule is first installed in a controlled way (by synthesis, metabolism, enzymes or genetic encoding), so that the labeling reaction needs to be selective only for the handle. This is why most of the chapter, and of the following one, concerns the installation of handles and the reactions that find them.

### 2.1.2. Aminolysis in Competition with Hydrolysis

Amine labeling with an active ester is the workhorse reaction of bioconjugation, and it illustrates the central difficulty. The activated ester is an acylating agent that is intended to react with the amino group of the protein, but water is present at $55\,\mathrm{mol\,L^{-1}}$ and hydroxide is also a nucleophile. The reagent is therefore consumed by two parallel paths, and the amount of conjugate depends on the ratio of their rates.

![Two paths for an NHS ester in water: aminolysis by a neutral amine gives the stable amide, hydrolysis gives the carboxylic acid. Both release N-hydroxysuccinimide.](./plots/nhs-competition.py)

The two rates depend differently on pH. Hydrolysis proceeds through water, which does not depend on pH, and through hydroxide, whose concentration increases tenfold per pH unit. Aminolysis needs the neutral amine, whose fraction $\alpha$ is given by the Henderson–Hasselbalch relation. For the amino group of lysine, $\mathrm{p}K_{\mathrm{a}} \approx 10.5$, so at pH 8 only a few thousandths of the side chains are reactive. With the hydrolysis rate constant $k_{\mathrm{hyd}}$ (a sum of the water and hydroxide terms), the aminolysis rate constant $k_{\mathrm{am}}$ of the neutral amine and the concentration $c$ of amine groups, the fraction of ester converted to conjugate is as follows.

**Formula 2.1.1 (Yield of an acylation in competition with hydrolysis)**

$$
Y = \frac{k_{\mathrm{am}}\,\alpha\, c}{k_{\mathrm{am}}\,\alpha\, c + k_{\mathrm{hyd}}}, \qquad
\alpha = \frac{1}{1 + 10^{\,\mathrm{p}K_{\mathrm{a}} - \mathrm{pH}}}.
$$

Reported half-lives of NHS esters illustrate the hydrolysis term: a few hours at pH 7 and $0\,^\circ\mathrm{C}$, about 1 h at pH 8 and $25\,^\circ\mathrm{C}$, and about 10 min at pH 8.6 and $4\,^\circ\mathrm{C}$ (Hermanson, *Bioconjugate Techniques*, 3rd ed.). The sulfonated analogue (sulfo-NHS ester) hydrolyzes at a similar rate but is charged and cannot cross membranes, which makes it a reagent for labeling cell-surface proteins only.

![An illustrative model of Formula 2.1.1 with assumed constants (see the script): (a) the hydrolysis half-life of an NHS ester against pH, calibrated to the literature values; (b) the fraction converted to amide for three total concentrations of amine groups.](./plots/nhs-ph-window.py)

Three practical consequences follow from the model. First, there is an optimum at slightly basic pH (about 7.5 to 8.5), where enough lysine is deprotonated and hydrolysis is not yet dominant; below it, the amine fraction falls tenfold per pH unit while the water-mediated hydrolysis stays constant, and above it only hydrolysis increases. Second, the yield depends on the concentration of the target: a dilute protein solution loses most of the reagent to hydrolysis whatever the pH, which is why concentrated protein and a molar excess of reagent are standard. Third, buffers that contain primary amines (Tris, glycine) are themselves substrates and must be avoided. The same structure of argument, a productive reaction in competition with a solvent reaction, recurs for maleimides, carbodiimides and photoactivated crosslinkers.

The model also explains how amines can be told apart. The $\alpha$-amino group at the N-terminus of a protein has a lower $\mathrm{p}K_{\mathrm{a}}$ (about 8) than lysine; at pH 6.5 to 7 it is the more reactive of the two in relative terms, so that, with a slow, selective reagent, the N-terminus can be modified preferentially, although the absolute rate is low.

### 2.1.3. Degree of Labeling

Reaction at every accessible lysine does not give a single product but a distribution. If a protein has $n$ reactive sites and each is labeled independently with probability $p$, the number of labels per molecule is binomially distributed, with mean $np$.

**Example 2.1.1** A protein has $n = 20$ reactive lysines and is labeled to an average of one label per molecule, so $p = 0.05$. A fraction $(1-p)^{20} = 0.36$ of the molecules carries no label, 0.38 carry one, 0.19 carry two and 0.08 carry three or more. The population is heterogeneous in both number and position of the labels, and a third of it is silent. Raising the average to reduce the unlabeled fraction increases the fraction of molecules with several labels, and with it the risk of precipitation, of fluorophore self-quenching and of modification within an active site or binding interface.

:::

The measure used in practice is the average number of labels per molecule (degree of labeling, for antibody–drug conjugates the drug-to-antibody ratio). The trade-off between yield and homogeneity is the main reason to leave random labeling for the site-specific methods of [6.6.3](/6.6.3), and a main reason why therapeutic conjugates are now made from engineered antibodies (see [6.6.17](/6.6.17)). Whenever a natural residue is the target, the control experiment is the same: show that the conjugate has retained the function (binding, enzyme activity) of the unmodified molecule.

## 2.2. Reaction Types of Classical Bioconjugation

```smiles
CC(=O)ON1C(=O)CCC1=O 1
CC(=O)ON1C(=O)C(S(=O)(=O)[O-])CC1=O 2
CN1C(=O)C=CC1=O 3
CSSc1ccccn1 4
```

(Structures 1 to 4: an NHS ester, a sulfo-NHS ester, a maleimide and a 2-pyridyl disulfide, drawn with small substituents in place of the biomolecule or label.)

### 2.2.1. Amine- and Carboxyl-Directed Reactions

The NHS ester (structure 1) is an activated ester whose leaving group, N-hydroxysuccinimide ($\mathrm{p}K_{\mathrm{a}} \approx 6$), is good enough to make the carbonyl electrophilic toward amines yet poor enough to survive in water for minutes to hours. Acylation proceeds by the **nucleophilic acyl substitution** pathway of [6.5.19](/6.5.19) through a tetrahedral intermediate and gives an amide, the same bond as in the protein backbone, so the linkage is stable and uncharged apart from the loss of the positive charge of the lysine. The cost of this charge change is a possible shift in the isoelectric point and solubility. Thiols and hydroxyl groups also attack active esters, but the thioesters and esters formed are unstable in water and are displaced by amines. Isothiocyanates give thioureas more slowly and at higher pH; they have been supplanted by NHS esters in most uses, but remain common in the classical fluorescein labeling reagent.

**Reductive amination** joins an amine to an aldehyde or ketone. The imine (Schiff base) that forms reversibly is reduced by a hydride donor that does not reduce the carbonyl compound itself at neutral pH, classically sodium cyanoborohydride, to give a stable secondary amine that remains basic. Its main use in bioconjugation is the coupling of protein amines to the aldehydes obtained by periodate oxidation of glycans, as in the labeling of glycoproteins and the immobilization of oligosaccharides.

The carboxyl group of proteins is a poor nucleophile and a poor electrophile, so it must be activated. Water-soluble carbodiimides such as EDC react with the carboxylate to give an O-acylisourea, which an amine can attack; but the intermediate hydrolyzes within seconds to minutes in water and can rearrange to an unreactive N-acylurea. Adding NHS or sulfo-NHS converts it to an NHS ester that lives long enough to react with the amine, and also permits a two-step procedure. Because no atom of the reagent remains in the product, the reaction is a "zero-length" coupling: a peptide or protein is linked directly to another amine-bearing molecule, and the same chemistry builds the arrays and surfaces used for sensors. A limitation is that the protein's own carboxyls and amines both react, so intramolecular and intermolecular crosslinking compete with the desired product.

### 2.2.2. Thiol-Directed Reactions and Disulfide Exchange

The cysteine thiol is the most useful natural target, because it is the strongest nucleophile of the side chains and the least abundant. Its reaction with a maleimide (structure 3) is a **Michael addition** to the electron-poor C=C bond of the imide. At pH 6.5 to 7.5 the thiolate adds about a thousand times faster than amines do, which gives the selectivity of the reagent; at higher pH the amine reaction and the hydrolysis of the maleimide ring begin to compete. Haloacetamides alkylate thiols by an $\mathrm{S_N2}$ reaction that is slower and less selective but gives an irreversible thioether.

The thiosuccinimide formed from a maleimide is not as stable as it appears. It can undergo a retro-Michael reaction and release the maleimide, which then reacts with another thiol, such as glutathione or the free cysteine of serum albumin, so that a label or drug migrates from the intended carrier. A competing reaction is the hydrolytic opening of the succinimide ring, which gives a stable ring-opened product that can no longer eliminate. Practical remedies follow from this competition: maleimides carrying electron-withdrawing N-aryl substituents or a neighboring basic group hydrolyze faster after conjugation and thereby lock the linkage; other thiol-reactive groups (vinyl sulfones, heteroaryl sulfones, bromomaleimides that rebridge reduced disulfides) trade rate against stability. The question of stability in plasma is the practical obstacle in the field of antibody–drug conjugates ([6.6.17](/6.6.17)).

Thiols and **disulfide bonds** also interconvert by exchange, in which a thiolate attacks one sulfur of a disulfide and displaces the other. With a 2-pyridyl disulfide (structure 4) the leaving group is 2-thiopyridone, which exists as a stable thione and cannot reverse the reaction; the equilibrium lies far on the product side, and the thione, which absorbs near 343 nm, reports how far the reaction has gone. The product disulfide is cleaved by reducing agents: dithiothreitol, or the thiol-free tris(2-carboxyethyl)phosphine, which reduces disulfides by a phosphine mechanism related to the **Staudinger reduction**. The conjugate is therefore cleavable on demand, which is useful for releasing captured proteins from beads and for linkers designed to open in the cytosol, whose glutathione concentration (millimolar) is orders of magnitude higher than that of plasma (micromolar).

### 2.2.3. Crosslinkers

A crosslinker has two reactive ends joined by a spacer. Homobifunctional reagents carry the same group at both ends (the bis-NHS esters DSS and its water-soluble sulfo version BS3 link amines), and heterobifunctional reagents carry two different groups, most often an NHS ester and a maleimide (SMCC) or pyridyl disulfide (SPDP). With a heterobifunctional reagent, the two steps are run separately: the more hydrolysis-prone NHS ester reacts first, excess reagent is removed, and the thiol-reactive end is reacted second, which avoids homopolymers and gives a defined product, such as an enzyme coupled to an antibody for a detection assay. The spacer determines the distance spanned, the solubility (polyethylene glycol spacers raise it and reduce aggregation) and the cleavability (a disulfide or another cleavable bond in the spacer). Homobifunctional crosslinkers with defined spacer lengths are also used on intact complexes in which they report which residues lie within reach of the spacer; the analysis of such crosslinked peptides by mass spectrometry is treated in [6.6.5](/6.6.5).

### 2.2.4. Biotin and Streptavidin as a Noncovalent Glue

Not every attachment has to be covalent. **Biotin** is a small vitamin that can be attached to proteins, nucleic acids and small molecules by any of the reactions above and is bound by the bacterial protein streptavidin (or egg-white avidin) with a dissociation constant of the order of $10^{-14}$ to $10^{-15}\,\mathrm{mol\,L^{-1}}$, among the strongest noncovalent interactions known. Each streptavidin tetramer has four sites. The pair is used in two ways: as a handle for affinity enrichment, because a biotinylated molecule is captured on streptavidin beads and washed under stringent conditions, and as a detection step, since streptavidin is easy to couple to enzymes and fluorophores and amplifies the signal. Its strength is also the drawback: elution requires denaturing conditions, which is why cleavable linkers, desthiobiotin (weaker binding, displaced by free biotin) or monomeric avidin variants are used when intact material is wanted. In cells and tissues, endogenous biotinylated carboxylases give background, and high doses of dietary biotin can interfere with biotin-based immunoassays.

```smiles
C1[C@H]2[C@@H]([C@@H](S1)CCCCC(=O)O)NC(=O)N2 5
```

(Structure 5: biotin.)

## 2.3. Bioorthogonal Reporters in Use

### 2.3.1. Choosing a Reporter

Classical bioconjugation fails in a living cell: NHS esters and maleimides would label the first nucleophile they meet, which is almost certainly not the intended target. The way around it is a two-step design, in which a unique functional group is installed first and then reacted with a partner that carries the label.

**Definition 2.3.1 (Chemical reporter)** A chemical reporter is a small, non-native functional group that is introduced into a biomolecule by a cellular process (metabolic incorporation of a modified precursor, an enzyme, or genetic encoding of a modified amino acid) and is later detected by a selective reaction with a probe that carries a label.

The reporter and its reaction must together meet the conditions already stated in Definition 33.8.1 of [6.5.33](/6.5.33#def-33.8.1), which in practice split into requirements on the reporter and on the reaction.

- The reporter must be small enough to be accepted by the enzymes that process the natural substrate. This is the main reason for choosing an azide (three atoms, no steric demand) rather than a dye. The label, which is large, is attached afterwards.
- It must be stable and nontoxic in the cell for the duration of the experiment and must not react with the many nucleophiles, electrophiles and redox partners of the cytosol.
- The probe must be nontoxic, must reach the compartment (cell-permeable if the target is intracellular, deliberately impermeable if only the cell surface is to be labeled) and must not stick nonspecifically to proteins or membranes; unreacted probe gives a background that has to be washed out.
- The ligation must be fast and quantitative enough at the low concentration that the cell tolerates.

The last requirement is the one that is most often limiting, and it can be made quantitative.

### 2.3.2. Rate Constants and Usable Concentrations

Formula 1.4.1 gives the half-life of a target in the presence of a reagent in excess; the fraction of the target that has reacted after a time $t$ is correspondingly $1 - \mathrm{e}^{-k_2[\mathrm{B}]t}$. Two consequences are worth stating plainly. The rate constants of bioorthogonal reactions span nine orders of magnitude (below), and the concentration of the labeling reagent is capped by toxicity, solubility and background, usually at a few to a few hundred micromolar.

![Top: half-life of a target in the presence of an excess reagent at three concentrations, as a function of the second-order rate constant. Bottom: approximate ranges of rate constants for the main bioorthogonal and related reactions (compiled from reviews and textbooks; they depend on substituents, solvent and temperature).](./plots/bioorthogonal-rates.py)

**Example 2.3.1** Azides on the surface of a cell are to be labeled with a cyclooctyne ($k_2 = 0.3\,\mathrm{L\,mol^{-1}\,s^{-1}}$, typical of the faster dibenzocyclooctynes) at $20\,\mu\mathrm{mol\,L^{-1}}$ for 30 min. Then $k_2[\mathrm{B}]t = 0.3 \times 2\times10^{-5} \times 1800 = 0.011$, and about 1 % of the azides react. With a tetrazine–trans-cyclooctene pair ($k_2 = 2\times10^{4}\,\mathrm{L\,mol^{-1}\,s^{-1}}$) at $1\,\mu\mathrm{mol\,L^{-1}}$ for 1 min, $k_2[\mathrm{B}]t = 1.2$ and about 70 % react, with a reagent concentration twenty times lower and in a thirtieth of the time.

:::

The comparison shows why "fast" matters and also puts the slow reactions in perspective. A cell carrying millions of azides on its surface still displays tens of thousands of labels after 1 % conversion, which is enough for imaging or flow cytometry. Partial labeling is therefore acceptable for qualitative detection, but not when the stoichiometry matters (the drug load of a conjugate, the recovery of a protein in a pull-down), when the time is limited by the turnover of the target, or when the reagent must be used at low concentration to avoid background. Fast ligations also allow pulse experiments, in which a population of molecules is labeled in a short window.

### 2.3.3. Azide–Alkyne Chemistry and the Staudinger Ligation

The **azide** is the most widely used reporter. Its three reactions in the biological setting are the Staudinger ligation and the two azide–alkyne cycloadditions; the mechanisms are those of [6.5.26](/6.5.26) and [6.5.24](/6.5.24#sec-24.8).

Staudinger ligation. An azide reacts with a triarylphosphine that carries an ortho ester. The aza-ylide formed as in the Staudinger reduction is trapped intramolecularly by the ester, and the product is an amide (or, in the "traceless" variant, a native amide with no phosphorus left). It was the first bioorthogonal reaction applied to living cells and animals. Its limits are the slow rate ($k_2 \approx 10^{-3}\,\mathrm{L\,mol^{-1}\,s^{-1}}$, so that reagent is used at tens to hundreds of micromolar), the oxidation of phosphines in air and in cells, and the hydrophobicity of the reagent. It has been largely replaced by the cycloadditions, but it is still used where no metal or strained alkyne is wanted.

**Definition 2.3.2 (Click chemistry)** Click chemistry is the concept, proposed by Sharpless, of reactions that are modular, broad in scope, high-yielding, stereospecific, generate only harmless by-products, are insensitive to oxygen and water, run under simple conditions and give products that are easy to isolate.

The copper-catalyzed azide–alkyne cycloaddition (CuAAC) is the standard example (Meldal and Sharpless, 2002). Copper(I) accelerates the thermal reaction of an azide with a terminal alkyne by many orders of magnitude and gives only the 1,4-disubstituted triazole. For biology, the catalyst is generated from a copper(II) salt and ascorbate and is stabilized by a water-soluble ligand (tris(triazolylmethyl)amines such as THPTA and BTTAA, whose role is to keep copper(I) from disproportionation and from generating reactive oxygen species, and to speed up the cycle); azides with a built-in chelating group (picolyl azides) increase the rate further so that micromolar copper suffices. Copper still damages cells and nucleic acids, so CuAAC is best suited to lysates, fixed cells, purified proteins and short treatments of the cell surface, and it is the preferred read-out of chemical proteomics ([6.6.5](/6.6.5)), where the sample is lysed anyway and the small, uncharged alkyne is a better citizen in the cell than a bulky cyclooctyne.

**Definition 2.3.3 (Strain-promoted azide–alkyne cycloaddition)** Strain-promoted azide–alkyne cycloaddition (SPAAC) is the cycloaddition of an azide with a cyclooctyne, driven by the release of the **ring strain** of the bent alkyne instead of by a metal catalyst.

The alkyne of a cyclooctyne is bent to about $160^\circ$ instead of $180^\circ$. The strain, of the order of $75\,\mathrm{kJ\,mol^{-1}}$ (as in [6.5.33](/6.5.33#sec-33.8.2)), raises the ground-state energy, lowers the barrier of the concerted [3+2] cycloaddition, and is released in the product, in which the new triazole is planar. The reaction needs no catalyst and can be used in living animals.

![Strain-promoted azide–alkyne cycloaddition of a dibenzocyclooctyne (DBCO) with an organic azide. The two triazole regioisomers are not distinguished in the drawing.](./plots/spaac-strain.py)

The reagents of this family differ mainly in their reactivity, size and lipophilicity. The parent cyclooctyne (OCT) reacts slowly ($k_2 \approx 10^{-3}\,\mathrm{L\,mol^{-1}\,s^{-1}}$); fluorine substituents next to the alkyne (DIFO) lower its LUMO and raise the rate; and benzo-fused (DIBO, DBCO) or cyclopropane-fused (BCN) rings that add strain reach roughly $0.1$ to $1\,\mathrm{L\,mol^{-1}\,s^{-1}}$ (structures 6 and 7).

```smiles
NCCC(=O)N1Cc2ccccc2C#Cc2ccccc21 6
OCC1C2CCC#CCCC12 7
Cc1nnc(-c2ccccc2)nn1 8
C1CC/C=C/CCC1 9
```

(Structures 6 to 9: a DBCO amine, BCN alcohol, a methyl-substituted aryl tetrazine and trans-cyclooctene.)

Each has a cost. DBCO is large and hydrophobic and tends to bind membranes and proteins, which raises the background; BCN is smaller and less hydrophobic but somewhat slower, and both react slowly with thiols, a background reaction that grows with the high thiol content of cells. SPAAC gives a mixture of regioisomers, which is irrelevant for detection but matters for defined conjugates. All azide chemistry is incompatible with reagents that reduce azides: phosphines such as TCEP and thiols can convert it to an amine, so a reduction step meant to cleave a disulfide elsewhere in the sample can silently destroy the reporter.

### 2.3.4. Tetrazine Ligation and Photoclick Reactions

The inverse-electron-demand Diels–Alder reaction between a 1,2,4,5-tetrazine and a strained alkene ([6.5.12](/6.5.12#sec-12.4.4)) has the highest rate constants of any bioorthogonal reaction ($10^3$ to $10^6\,\mathrm{L\,mol^{-1}\,s^{-1}}$ with trans-cyclooctene, structure 9 with substituents) and releases only nitrogen. Because its rate is so high, it works at nanomolar to low micromolar concentration, which makes it the choice for labeling at low abundance and in animals. The design trade-offs are those of reactivity against stability. Electron-poor tetrazines (hydrogen-, pyridyl-substituted) react fastest but are more easily destroyed by nucleophiles and by water; the methyl-substituted tetrazines of structure 8 are more stable and still react at $10^{3}\,\mathrm{L\,mol^{-1}\,s^{-1}}$ or faster. In the other partner, increased ring strain raises the rate but also the tendency of trans-cyclooctene to isomerize to the unreactive cis isomer, a process catalyzed by thiols and by copper-containing proteins; more strained and more stable derivatives have been designed to balance the two. Less strained alkenes (norbornene, methylcyclopropene) react 100 to 10 000 times more slowly but are small and stable, and are compatible with metabolic incorporation.

A further design feature of tetrazines is that they quench the fluorescence of many attached dyes. When the tetrazine is consumed, the fluorescence is restored: the probe is fluorogenic, turning on by up to tens- to hundreds-fold, so that unreacted probe need not be washed out. This is one of the major tricks for live-cell imaging ([6.6.6](/6.6.6)). The extreme rate also underlies the two-stage "pretargeting" approach: a trans-cyclooctene-modified antibody is injected and allowed to clear from the blood, and a small, radiolabeled tetrazine is given afterwards that finds the antibody only at its target, which spares the animal the long residence of a radioactive large molecule.

Photoclick reactions offer control that no thermal reaction has. In the best known (Lin), a 2,5-diaryltetrazole is converted by ultraviolet light into a nitrile imine, which adds to an alkene by 1,3-dipolar cycloaddition to give a pyrazoline that is often fluorescent. The reaction takes place only where and when the light falls, which allows spatial and temporal control. The costs are the phototoxicity of UV light (partly met by red-shifted tetrazoles), the competition of water and nucleophiles with the very reactive nitrile imine, and moderate rates. The photochemistry of masked cyclopropenone–cyclooctynes provides a related photoactivated SPAAC.

### 2.3.5. Carbonyl Condensation

The oldest bioorthogonal-type reaction is the condensation of a ketone or aldehyde with an aminooxy compound or a hydrazide, which gives an **oxime** or a hydrazone. Ketones are absent from the surface of cells, and the first metabolic labeling of cell-surface glycans, with a ketone-bearing analogue of N-acetylmannosamine (Bertozzi, 1997), used this reaction. Oximes are stable at neutral pH for days to weeks; acylhydrazones are less stable and hydrolyze readily below pH 6, which has been put to use in acid-labile linkers that open in the endosome.

The weak point is rate. The rate-limiting step at neutral pH is the acid-catalyzed dehydration of the carbinolamine, so the reaction is fastest near pH 4.5 and slow in the cytosol ($k_2 \approx 10^{-3}\,\mathrm{L\,mol^{-1}\,s^{-1}}$ or less without catalyst). Aniline and related nucleophilic catalysts form a protonated Schiff base with the aldehyde that is far more electrophilic and then undergoes exchange with the aminooxy compound, which speeds the reaction by an order of magnitude or more at neutral pH. A well-known application is the selective oxidation of the glycerol side chain of cell-surface sialic acid with mild periodate to an aldehyde, followed by aniline-catalyzed oxime ligation, which labels sialylated glycans without feeding the cells any precursor. The catalyst concentrations (millimolar) and the many natural carbonyl compounds limit use in living cells, so the carbonyl reactions have been used mainly at the cell surface, in vitro and in the construction of defined conjugates.

The practical constraints of the reactions discussed so far are collected below. The mechanisms and the first compilation of rate constants are in [6.5.33](/6.5.33#sec-33.8.2); the columns here emphasize what limits the use.

| Reaction | Partners | Catalyst or trigger | Main limitation |
|---|---|---|---|
| Staudinger ligation | Azide, phosphine | None | Slow; phosphine oxidation |
| CuAAC | Azide, terminal alkyne | Copper(I), ligand | Copper toxicity; best in lysates and fixed samples |
| SPAAC | Azide, cyclooctyne | None (strain) | Large, hydrophobic reagent; thiol background |
| Tetrazine ligation | Tetrazine, trans-cyclooctene or other strained alkene | None | Stability of tetrazine and of trans-cyclooctene |
| Photoclick | Tetrazole, alkene | Light (about 300 to 400 nm) | Phototoxicity; side reactions of nitrile imine |
| Oxime or hydrazone formation | Aldehyde or ketone, aminooxy or hydrazide | Acid, aniline | Slow at neutral pH; natural carbonyls |

## 2.4. Metabolic Labeling

### 2.4.1. Principle and Limits

A reporter has to be put on the biomolecule first. The cell can do this itself if it is fed a precursor in which the reporter replaces a small group.

**Definition 2.4.1 (Metabolic labeling)** Metabolic labeling is the incorporation of a chemical reporter into a class of biomolecules by supplying cells or organisms with a precursor (an amino acid, sugar, lipid or nucleoside) that carries the reporter and is processed by the cell's own biosynthetic enzymes, followed by bioorthogonal detection of the reporter.

The method rests on the tolerance of the biosynthetic pathway: the transporters, kinases and transferases that process the precursor must accept the modified one. Four limits recur. The unnatural precursor competes with the natural pool, so incorporation is partial; the signal reports on the flux through the pathway in the labeling window, not on the amount of the product present; a precursor can be diverted into other pathways, so that the label appears in molecules other than the intended ones; and at high concentration or long exposure the analogue may perturb metabolism or be toxic. Control experiments (no precursor, a competing natural precursor, an inhibitor of the pathway) are essential, and the interpretation of "labeled" as "of the class intended" must be verified.

```smiles
CC(=O)OC[C@@H]1[C@H]([C@@H]([C@@H](C(OC(C)=O)O1)NC(=O)CN=[N+]=[N-])OC(C)=O)OC(C)=O 10
N[C@@H](CCN=[N+]=[N-])C(=O)O 11
C#CCCCCCCCCCCCCCC(=O)O 12
C#CC1=CN(C(=O)NC1=O)[C@H]2C[C@@H]([C@H](O2)CO)O 13
```

(Structures 10 to 13: tetra-O-acetyl-N-azidoacetylmannosamine (Ac$_4$ManNAz), L-azidohomoalanine, 15-hexadecynoic acid and 5-ethynyl-2'-deoxyuridine, the reporter precursors of the following sections.)

### 2.4.2. Sugars

The sugar chains of glycoproteins and glycolipids cannot be edited by genetic means, which makes them the most important target of metabolic labeling. In the best-known case, per-O-acetylated N-azidoacetylmannosamine (structure 10) is added to the culture medium. The acetyl groups make the sugar membrane-permeable; esterases in the cytosol remove them; and the free ManNAz is accepted by the enzymes of the **sialic acid** pathway, which convert it into the azide-bearing sialic acid and transfer that to the termini of the cell-surface glycans. The cell surface thus displays azides in place of a fraction of its N-acetyl groups, and a cyclooctyne or phosphine carrying a fluorophore or biotin can label them. This permitted the visualization of glycans on living cells, and of sialylated glycans in zebrafish embryos and mice, which are processes that antibodies and lectins cannot follow.

The same logic applies to other sugars. Azido derivatives of N-acetylgalactosamine and N-acetylglucosamine enter the biosynthesis of UDP-sugars, with the interconversion between the two by an epimerase, and label mucin-type glycans and the intracellular O-GlcNAc modification of proteins. Azido- and alkynyl-fucose analogues label fucosylated glycans. Some caveats are specific to this class. The amount of modification tolerated depends on the pathway (the sialic acid pathway accepts N-acyl chains of moderate size, others are strict). Per-acetylated sugars are not perfectly clean, since a nonenzymatic reaction of the acetylated analogues with cysteine residues (artifactual S-glycosylation) has been described and has led to the use of partially protected analogues. And an alternative that avoids the cell altogether is chemoenzymatic labeling: a galactosyltransferase mutant that accepts a UDP-sugar with an azide on the sugar attaches it directly to terminal GlcNAc of O-GlcNAc-modified proteins in a lysate, followed by click chemistry with biotin. The chemistry of glycosylation and its analysis are developed further in [6.6.11](/6.6.11); the biology of glycans in [7.1](/7.1).

### 2.4.3. Amino Acids, Lipids and Nucleosides

Amino acids. Azidohomoalanine (structure 11) and homopropargylglycine are analogues of methionine that the cell's methionyl-tRNA synthetase charges onto the initiator and elongator tRNA, at a much lower rate than methionine but sufficiently so in methionine-depleted medium. Every protein synthesized during the labeling window then carries azide or alkyne groups at its methionine positions, and can be detected by fluorescence or, after a click reaction with a cleavable biotin, enriched and identified by mass spectrometry. This approach (BONCAT, bioorthogonal noncanonical amino acid tagging) sees the newly synthesized proteome in a defined interval and the proteins that respond to a stimulus within minutes to hours, which no steady-state measurement can. An alternative that does not depend on methionine content is the puromycin analogue O-propargyl-puromycin, which mimics an aminoacyl-tRNA and is attached to the C-terminus of every growing chain, terminating it; it labels truncated nascent chains.

Lipids. Fatty acids with a terminal alkyne in place of the methyl group (structure 12 and its homologues) are taken up, activated and used by the acyltransferases that attach fatty acids to proteins (S-palmitoylation, N-myristoylation) and to lipids, which makes lipid-modified proteins and lipid classes visible. The small alkyne is tolerated by the enzymes, whereas a fluorescent fatty acid analogue is much more intrusive. Similarly, propargylcholine is incorporated into phospholipids, and alkyne isoprenoid analogues label prenylated proteins; protein lipidation as a modification is treated in [6.6.10](/6.6.10).

Nucleosides. The thymidine analogue 5-ethynyl-2'-deoxyuridine (EdU, structure 13) is incorporated into DNA in S phase; the alkyne is then reacted by CuAAC with a fluorescent azide. In contrast to the established bromodeoxyuridine method, which needs the DNA to be denatured so that an antibody can reach the base, the small azide penetrates fixed tissue without harsh treatment. The ribonucleoside analogue 5-ethynyluridine labels newly transcribed RNA in the same way. As with other analogues, extended exposure is toxic (EdU slows or arrests the cell cycle), so the labeling window has to be short; the metabolic labeling of RNA with thiol-containing nucleosides, used in sequencing, is treated in [6.6.4](/6.6.4).

## 2.5. Bioorthogonal Release

The reactions above join two molecules. A bioorthogonal reaction can also be used to break a bond, to release a molecule or restore an activity at a time and place of the experimenter's choice.

**Definition 2.5.1 (Bioorthogonal cleavage)** Bioorthogonal cleavage is a bioorthogonal reaction in which a bond of a caged molecule is broken, so that a drug, a fluorophore or an amino-acid side chain is released or activated in the biological system.

Two families are in use. In the first, a transition-metal catalyst performs a deprotection that no native enzyme does. Palladium(0) complexes, nanoparticles or resins cleave propargyl and allyl carbamates and ethers, which are inert in cells; this has been used to uncage drugs and to activate a protein whose lysine was installed in a propargyloxycarbonyl-protected form by genetic code expansion ([6.6.3](/6.6.3)) in living cells. The problems are the delivery and the toxicity of the metal, and its inactivation by thiols, which is countered by supporting it on a solid carrier or by a ligand. In the second family, a tetrazine reacts with a trans-cyclooctene that bears a carbamate or carbonate at the allylic position. After the cycloaddition, the product tautomerizes and eliminates carbon dioxide and the amine or alcohol ("click-to-release"). Because the tetrazine reaction is so fast, a prodrug-linked antibody can be activated at its target by a subsequently injected tetrazine, and this has been shown to work in mice. The yield of release is not always complete, since the product can tautomerize to a form that does not eliminate, and the design of both partners is aimed at raising it.

The uncaging principle returns with different triggers in several chapters: the gene-editing agents that can be switched on by small molecules or by light ([6.6.8](/6.6.8)), the self-immolative linkers of antibody–drug conjugates ([6.6.17](/6.6.17)) and, with enzymes as the trigger, the prodrugs of [6.6.15](/6.6.15). A related use of cleavage within analysis is the cleavable linkers placed between a reporter and a biotin tag so that captured proteins can be released in the native state or in a form better suited to mass spectrometry ([6.6.5](/6.6.5)).

## Summary

- Bioconjugation (Definition 2.1.1) targets the groups that a biomolecule has (amines, thiols, carboxyls, diols) or a handle that has been installed. The first strategy gives conjugates that are heterogeneous in number and position (Example 2.1.1); the second is the basis of site-specific and in-cell labeling.
- Every acylation or alkylation in water competes with the reaction of the solvent. Formula 2.1.1 describes the yield, and its pH dependence (the amine must be neutral, hydroxide is more concentrated at higher pH) explains the optimum at slightly basic pH and the need for concentrated target and excess reagent.
- The main classical reactions are acylation of amines by NHS esters, Michael addition of thiols to maleimides (with the retro-Michael stability problem), disulfide exchange, carbodiimide coupling and reductive amination; crosslinkers combine two of them. Biotin and streptavidin provide a very strong noncovalent attachment for enrichment and detection.
- A chemical reporter (Definition 2.3.1) is a small non-native group added by cellular processes and detected in a second, bioorthogonal step. The reaction must be fast at the micromolar concentrations that cells tolerate (Formula 1.4.1), which spans $10^{-3}$ for the Staudinger ligation and slow carbonyl condensations to $10^{6}$ for tetrazine ligation.
- Each bioorthogonal reaction has a characteristic compromise: CuAAC is fast but needs copper (Definition 2.3.2); SPAAC (Definition 2.3.3) is metal-free but bulky; tetrazine ligation is the fastest but depends on the stability of both partners; photoclick adds light control; oxime ligation is small but slow.
- Metabolic labeling (Definition 2.4.1) installs reporters through the cell's own pathways: azido sugars for glycans, azidohomoalanine and puromycin analogues for new proteins, alkynyl fatty acids for lipidation, EdU for DNA. It reports flux, not abundance, and requires controls.
- Bioorthogonal cleavage (Definition 2.5.1) reverses the logic: Pd-catalyzed depropargylation and tetrazine-triggered click-to-release uncage molecules on demand.

## Questions

1. An antibody at $2\,\mathrm{mg\,mL^{-1}}$ is to be labeled with an NHS ester. Why is a buffer of pH 7.5 to 8.5 chosen, and why is Tris buffer excluded? What would happen at pH 6 and at pH 10?

   **Answer** Formula 2.1.1 shows two opposing pH dependences. Lysine amines are mostly protonated (the $\mathrm{p}K_{\mathrm{a}}$ is about 10.5), and only the neutral amine acylates, so the rate of aminolysis falls tenfold per pH unit below the $\mathrm{p}K_{\mathrm{a}}$; hydrolysis through water does not fall with the pH and that through hydroxide rises tenfold per unit. At pH 6 the amine reaction is slow compared with hydrolysis by water and the yield is poor; at pH 10 the amine is largely deprotonated but the ester is hydrolyzed within minutes by hydroxide; a slightly basic pH is the compromise. Tris and glycine contain primary amines at molar concentrations far above that of the protein lysines, so they would consume nearly all the reagent. Phosphate or bicarbonate buffer is used. Because the antibody is at moderate concentration, a molar excess of the reagent compensates for hydrolysis.

2. Using Formula 1.4.1, estimate the concentration of a cyclooctyne ($k_2 = 0.3\,\mathrm{L\,mol^{-1}\,s^{-1}}$) needed to label 90 % of cell-surface azides in 1 h, and compare it with a tetrazine used with trans-cyclooctene ($k_2 = 10^4\,\mathrm{L\,mol^{-1}\,s^{-1}}$). What does the result mean for the experimental design?

   **Answer** For 90 % conversion, $k_2[\mathrm{B}]t = \ln 10 = 2.30$. With the cyclooctyne, $[\mathrm{B}] = 2.30/(0.3 \times 3600) \approx 2\times10^{-3}\,\mathrm{mol\,L^{-1}}$, about 2 mmol per liter, which is far above what cells tolerate and what the reagent's solubility and background allow. With the tetrazine, $[\mathrm{B}] = 2.30/(10^{4} \times 3600) \approx 6\times10^{-8}\,\mathrm{mol\,L^{-1}}$, about 60 nmol per liter. So complete labeling with a SPAAC reagent is unrealistic; its use depends on partial conversion being sufficient for detection, whereas applications that need near-complete reaction at low concentration use the tetrazine reaction.

3. A maleimide–drug conjugate of an antibody loses part of its drug in serum within days, and the drug is found attached to serum albumin. Explain the mechanism, and name two chemical strategies to prevent it.

   **Answer** The thiosuccinimide formed by Michael addition can reverse by retro-Michael elimination, releasing the maleimide-drug, which is trapped by the free thiol of albumin (the reaction partner present in large excess in serum). The reaction competes with hydrolytic ring opening of the succinimide, which gives a product that cannot undergo elimination. Strategies: (a) promote ring opening after conjugation, by maleimides with a neighboring basic group or an electron-withdrawing N-substituent that makes the imide hydrolyze quickly; (b) replace the maleimide by a thiol-reactive group that gives a stable thioether (haloacetamide, heteroaryl sulfone) or by other conjugation chemistry; (c) attach the drug through a bridged disulfide or a site-specific linker at a less exposed cysteine, whose microenvironment favors hydrolysis.

4. (Design problem) You want to identify the proteins a neuron synthesizes in a 2 h window after stimulation. Choose a labeling strategy, state the controls that distinguish true signal, and name one limitation of your choice.

   **Answer** Sketch: feed the cells methionine-free medium containing azidohomoalanine (or homopropargylglycine) during the window, lyse them, react the reporter with a biotin–alkyne (or azide) by CuAAC, enrich on streptavidin and identify by mass spectrometry; for imaging use a fluorescent partner on fixed cells. Controls: cells without the analogue (background of nonspecific binding to the beads and of the click reagents), cells with the analogue plus a protein synthesis inhibitor (confirms that labeling depends on translation), cells with excess methionine (confirms competition at the synthetase), and unstimulated cells labeled in parallel for comparison. A limitation is that proteins are detected in proportion to their methionine content and the rate of analogue incorporation, so quantification must be normalized, and that the analogue is itself a perturbation of protein synthesis and stability. The puromycin analogue is an alternative that does not depend on methionine content, but it produces truncated chains.
