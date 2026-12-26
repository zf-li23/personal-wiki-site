---
title: The Chemistry of Glycosylation
description: Why glycans resist chemical analysis; chemical, enzymatic and chemoenzymatic synthesis of oligosaccharides; glycosynthases and endoglycosidase oxazolines; glycopeptide and glycoprotein synthesis and glycoform remodeling; metabolic oligosaccharide engineering and chemoenzymatic detection of O-GlcNAc; glycan release and analysis; glycoconjugate vaccines and synthetic carbohydrate drugs.
---

Every cell surface is covered by sugars, and a large share of secreted and membrane proteins carry glycans that decide how they fold, how long they live, which receptors they meet and which antibodies recognize them. Yet glycans are the least accessible of the major classes of biomolecules. Proteins and nucleic acids are encoded in the genome and can be amplified, sequenced and expressed; glycans are not. They are assembled by competing enzymes in the endoplasmic reticulum and the Golgi apparatus ([7.3.7](/7.3.7), [7.3.9](/7.3.9)), they are heterogeneous even at a single site, and there is no polymerase chain reaction for them. Whoever wants to know what a glycan does must first make it, label it or read it out with chemistry.

The structure and organic chemistry of sugars ([6.5.32](/6.5.32)) and the biology of the sugar code ([7.1.10](/7.1.10#sec-10.5)) are treated elsewhere; this chapter covers the methods. Section 11.1 defines the problem. Sections 11.2 and 11.3 compare the two ways of making glycosidic bonds, with reagents and with enzymes, and show how the two are combined. Section 11.4 turns to glycopeptides and glycoproteins, 11.5 to the labeling of glycans in cells and the readout of the dynamic modification O-GlcNAc, 11.6 to the analysis of glycans, and 11.7 to glycoconjugate vaccines and carbohydrate drugs.

## 11.1. Why Glycans Resist Chemistry

### 11.1.1. Heterogeneity Without a Template

A protein is a linear polymer of twenty building blocks joined by one kind of bond. A glycan is a branched polymer in which every monosaccharide can be joined to the next through any of several hydroxyl groups and in either anomeric configuration, so a handful of monosaccharide types give a combinatorial number of isomers. Its structure is not copied from a template; it is the outcome of the competition of glycosyltransferases and glycosidases for a growing chain, and the result depends on the cell type, its metabolic state and the accessibility of the site. A single glycosylation site of a single protein is therefore occupied by a family of structures.

**Definition 11.1.1 (Glycoform)** The different molecular forms of a glycoprotein that carry the same polypeptide but different glycans, differing in the occupancy of glycosylation sites or in the structure of the glycan at a site, are called its **glycoforms**.

The consequence for research is that a glycoprotein purified from cells is a mixture of glycoforms, each of which may bind a lectin or a receptor differently. Mixtures cannot be crystallized, cannot be assigned to a single biological effect, and (for therapeutic proteins) cannot be reproduced from batch to batch without control. The methods of this chapter exist to supply the homogeneous glycan, the homogeneous glycoprotein, or at least a tag with which the heterogeneous population can be followed.

### 11.1.2. The Three Common Linkages

Three attachments to proteins are important enough to be targets of dedicated chemistry. The names of the monosaccharides and the positions follow [6.5.32](/6.5.32#sec-32.6) and [7.1.10](/7.1.10#sec-10.4).

| Glycan class | Linkage | Where it is made | Comments |
|---|---|---|---|
| **N-linked glycan** | GlcNAc $\beta$-linked to the amide nitrogen of Asn in the sequon Asn–X–Ser/Thr ($\mathrm{X} \neq \mathrm{Pro}$) | transferred en bloc in the ER, trimmed and extended in the Golgi | large, branched; the Asn side chain is an amide, so the bond is an N-glycoside of an amide |
| **O-linked glycan** (mucin type) | GalNAc $\alpha$-linked to Ser or Thr | Golgi, by a family of about twenty GalNAc transferases | clustered on mucins; the unextended GalNAc is the Tn antigen |
| O-GlcNAc | a single GlcNAc $\beta$-linked to Ser or Thr | cytosol and nucleus, by one writer (OGT) and one eraser (OGA) | dynamic, like phosphorylation, and sometimes competing with it at the same residue |

```smiles
OC[C@H]1O[C@@H](NC(=O)C[C@H](N)C(=O)O)[C@H](NC(C)=O)[C@@H](O)[C@@H]1O GlcNAcβ–Asn
OC[C@H]1O[C@H](OC[C@H](N)C(=O)O)[C@H](NC(C)=O)[C@@H](O)[C@H]1O GalNAcα–Ser (Tn antigen)
OC[C@H]1O[C@@H](OC[C@H](N)C(=O)O)[C@H](NC(C)=O)[C@@H](O)[C@@H]1O GlcNAcβ–Ser (O-GlcNAc)
```

The two linkages of Asn and Ser have opposite anomeric configurations, and this is a chemical fact with consequences for synthesis: the $\beta$ linkage of GlcNAc to Asn can be made with a participating acetamido group at C2 (Section 11.2), but the $\alpha$ linkage of GalNAc to Ser or Thr has to be made against it.

## 11.2. Chemical Synthesis of Oligosaccharides

### 11.2.1. Decisions at Every Bond

The reaction of a **glycosyl donor** with a **glycosyl acceptor** and the means of controlling the configuration at the new anomeric center (neighboring group participation, solvent effects, the anomeric effect) are covered in [6.5.32](/6.5.32#sec-32.8) and are not repeated here. What matters for the chemical biologist is what that chemistry costs. Each glycosidic bond requires a donor whose single free anomeric position has been activated, an acceptor in which every other hydroxyl group is blocked by a **protecting group** except the one to be glycosylated, a promoter, and a way to control $\alpha$ or $\beta$. A disaccharide building block of useful complexity typically takes five to ten steps to prepare, the protecting groups must be removable in a defined order (orthogonality), and the product has to be separated from the stereoisomer.

Three ideas reduce this burden. The first is differential reactivity of donors. Ether-protected donors are more reactive ("armed") than ester-protected ones ("disarmed") because esters destabilize the oxocarbenium ion ([6.5.32](/6.5.32#sec-32.8.1)). Relative reactivities of thioglycoside donors with different protecting groups can be measured by competition experiments and tabulated; then a chain can be assembled in one flask by adding donors in order of decreasing reactivity, with the acceptor of one step being the donor of the next (programmable one-pot synthesis, Wong and coworkers). The second idea is preactivation, in which the donor is activated at low temperature in the absence of acceptor, so that the product, itself a thioglycoside, is not activated in turn; this underlies the one-pot synthesis of the 92-mer arabinogalactan mentioned in [6.5.32](/6.5.32#sec-32.8.6). The third idea is to move the whole problem onto a solid support.

### 11.2.2. Automated Glycan Assembly

In automated glycan assembly (Seeberger and coworkers) the first sugar is attached by a linker to a polymer resin, and chain elongation proceeds in a repeated cycle with a synthesizer, in analogy to peptide synthesis ([6.5.33](/6.5.33#sec-33.7.6)): glycosylation with an excess of a building block, whose hydroxyl group for the next step is blocked by a temporary protecting group (typically Fmoc, removed with a base while the permanent benzyl and ester groups remain); capping of unreacted acceptor; removal of the temporary group; and the next cycle. The excess of donor drives each coupling to completion, and washing removes it. The linker is cleaved at the end, one version by olefin cross metathesis ([6.5.29](/6.5.29)) and later versions photochemically, and the permanent protecting groups are removed in a final hydrogenolysis. Linear $\alpha$-$(1\to6)$-polymannosides of up to 100 residues have been assembled in this way (201 steps), and a branched 151-mer polymannoside was obtained by coupling blocks that were themselves made by automated glycan assembly (Seeberger and coworkers, 2020). Branched structures such as the core of N-glycans are routine.

Two limitations remain. Every cycle needs a building block that already contains the information about linkage position and anomeric configuration, so a new glycan usually needs new building blocks. And a few glycosidic bonds are so difficult that they are still made preferably by enzymes. The most important is the $\alpha$-glycoside of **sialic acid**, the nine-carbon acid at the termini of many glycans. The anomeric carbon of a sialic acid is tertiary and carries an electron-withdrawing carboxylate, there is no C2 group (the sugar is a 3-deoxy-2-ulosonic acid) to direct the incoming acceptor by neighboring group participation, and elimination to a glycal is a competing reaction, so that stereoselectivity and yield are both poor and each case needs its own optimization.

## 11.3. Enzymatic and Chemoenzymatic Synthesis

### 11.3.1. Glycosyltransferases

The biosynthetic enzymes, the glycosyltransferases, solve the problems of the previous section. A glycosyltransferase takes an activated donor, a nucleotide sugar such as UDP-Gal, UDP-GlcNAc, GDP-Fuc or CMP-sialic acid, and joins it to one position of a specific acceptor with complete control of the new anomeric configuration; there are no protecting groups and the reaction runs in water. N-Acetyllactosamine (LacNAc), the disaccharide that forms the building block of many glycan antennae, is made by $\beta$-1,4-galactosyltransferase from UDP-Gal and GlcNAc.

```smiles
OC[C@H]1O[C@@H](O[C@H]2[C@H](O)[C@@H](NC(C)=O)[C@H](O)O[C@@H]2CO)[C@H](O)[C@@H](O)[C@H]1O LacNAc (Galβ1–4GlcNAc)
```

Three problems limit their preparative use. The sugar nucleotides are expensive. The nucleoside diphosphate released (UDP, GDP) inhibits many transferases. And each transferase accepts only a narrow range of acceptors, so that a new target needs a new enzyme. The first two are overcome by in situ regeneration: the released UDP is converted back to the donor by a cascade of enzymes (for UDP-Gal, a UDP-sugar pyrophosphorylase, or a sucrose synthase that makes UDP-glucose from sucrose and UDP, followed by a 4-epimerase), and a phosphatase can remove the inhibitor. Sialylated products are made by one-pot multienzyme systems, in which a sialic acid aldolase condenses ManNAc and pyruvate, a CMP-sialic acid synthetase activates the product with CTP and a sialyltransferase transfers it, all in the same vessel (Chen and coworkers). The third problem turns into an advantage in metabolic labeling: transferases often tolerate unnatural groups on the donor, such as an azide, if they are small enough ([6.6.2](/6.6.2)).

| | Chemical synthesis | Enzymatic synthesis |
|---|---|---|
| Regiochemistry | protecting groups needed | built in |
| Anomeric configuration | the principal difficulty | built in |
| Scale | gram, with effort | milligram to gram |
| Substrate range | wide (any donor, acceptor) | narrow, enzyme-specific |
| Unnatural groups | easy | sometimes tolerated |
| Typical use | building blocks, non-natural glycans | defined natural glycans, sialosides |

### 11.3.2. Glycosidases and Glycosynthases

Glycosidases break glycosidic bonds, but in a reaction in which a nucleophile other than water competes, the same enzymes can form them. A retaining glycosidase uses two carboxylates in a double displacement ([7.1.8](/7.1.8#sec-8.3.4) for the language of covalent catalysis): one acts as the nucleophile and attacks C1 with expulsion of the aglycone, giving a covalent glycosyl–enzyme intermediate; the other, an acid/base, first protonates the leaving group and then deprotonates the water (or the acceptor) that cleaves the intermediate. If an acceptor alcohol is present in high concentration, the intermediate can be intercepted in a transglycosylation. But the product is itself a glycosidase substrate, so yields are limited by the competing hydrolysis, and the reaction has to be stopped under kinetic control.

**Definition 11.3.1 (Glycosynthase)** A **glycosynthase** is a mutant glycosidase in which the catalytic nucleophile has been replaced by a nonnucleophilic residue (Ala, Gly or Ser) and that uses a glycosyl fluoride of the opposite anomeric configuration as a donor to form glycosidic bonds without hydrolyzing them.

The idea of Withers and coworkers (1998) is to remove the competing reaction by design. The glycosyl fluoride has the configuration of the glycosyl–enzyme intermediate that the enzyme would form, so it fits the active site as if the intermediate had already been made; the acceptor attacks C1 in an SN2 reaction, with inversion, while the remaining acid/base residue (now acting as a base) deprotonates the acceptor, and fluoride leaves. The product has the configuration of the natural glycosidic bond, and since the nucleophile that would be needed to cleave it is missing, it is stable.

![A glycosynthase reaction on a model donor. The mutant enzyme lacks the nucleophilic Glu; the remaining carboxylate (Glu, acid/base) takes the proton of the acceptor hydroxyl group while the oxygen attacks C1 of the glycosyl fluoride from the face opposite fluoride, which leaves (SN2). The glycoside formed cannot be hydrolyzed](./plots/glycosynthase.py)

### 11.3.3. Endoglycosidases and Sugar Oxazolines

**Definition 11.3.2 (Chemoenzymatic Synthesis)** **Chemoenzymatic synthesis** is the preparation of a compound by a sequence in which chemical steps (to make substrates, protected building blocks or activated donors) and enzymatic steps (to form selective bonds) are combined.

The most important chemoenzymatic route to glycoproteins uses the endo-$\beta$-N-acetylglucosaminidases (ENGases), which cleave the chitobiose core between the two GlcNAc residues of N-glycans and so remove most of a glycan, leaving a single GlcNAc (or a core fucosyl-GlcNAc) on the Asn. These enzymes use substrate-assisted catalysis: the carbonyl oxygen of the 2-acetamido group of the sugar being cleaved attacks the anomeric carbon, the same neighboring group participation as in chemical glycosylation ([6.5.32](/6.5.32#sec-32.8.3)), producing a bicyclic oxazolinium intermediate. A synthetic sugar oxazoline, which imitates this intermediate, can therefore be used as the donor. Oxazolines can be prepared from the unprotected reducing sugar in water with 2-chloro-1,3-dimethylimidazolinium chloride, a dehydrating reagent that activates the anomeric hydroxyl group so that the neighboring N-acetyl group closes the ring (Shoda and coworkers), and this is possible without any protecting group precisely because the acetamido group is positioned for the ring closure. With a mutant ENGase that has lost the ability to hydrolyze the product (the Asn of the active site responsible for activating water is replaced), the GlcNAc residue of an acceptor protein attacks the oxazoline at C1, and an intact oligosaccharide is transferred with a $\beta$ linkage.

![Transglycosylation with a sugar oxazoline, drawn on a model with a 2-acetamido group: protonation of the oxazoline nitrogen makes C1 electrophilic; the hydroxyl group of the acceptor opens the ring at C1, and the bond to the former oxazoline oxygen becomes the amide carbonyl. The acceptor adds from the face opposite the nitrogen, which gives the $\beta$ (1,2-trans) glycoside. The mutant enzyme cannot hydrolyze the product, which accumulates](./plots/oxazoline.py)

The approach was introduced by L.-X. Wang and has been applied to the glycoengineering of antibodies. The Fc region of IgG carries one N-glycan at Asn297, whose composition (core fucose, galactose, sialic acid) modulates binding to Fc receptors and complement ([7.15.21](/7.15.21)), and recombinant antibodies are heterogeneous mixtures of glycoforms. After trimming with an endoglycosidase, a homogeneous glycan can be added from an oxazoline, whether chosen to maximize cell-killing or to be anti-inflammatory ([6.6.17](/6.6.17)).

**Definition 11.3.3 (Glycoengineering)** **Glycoengineering** is the modification of the glycans of a glycoprotein, by enzymes, chemistry or the choice of the producing cell, to give a defined glycan structure with a desired property.

## 11.4. Glycopeptides and Glycoproteins

### 11.4.1. Building Blocks for Solid-Phase Synthesis

Glycopeptides are made by solid-phase peptide synthesis ([6.5.33](/6.5.33#sec-33.7.6)) from glycosylated amino acid building blocks, for example Fmoc-Ser/Thr carrying an acetylated GalNAc. For mucin-type O-glycans the key chemical question is how to make the $\alpha$-GalNAc–Ser/Thr bond, which is a 1,2-cis linkage. An N-acetyl group at C2 would participate and give the wrong ($\beta$) anomer. The solution is a 2-azido-2-deoxy donor: the azide is a small, nonparticipating group, so that the anomeric effect and the choice of solvent favor the $\alpha$ product, and later it is reduced and acetylated to give the natural acetamido group. N-Glycopeptides are made either from a building block with an Asn already glycosylated or by the aspartylation approach: the glycan is first converted to a glycosylamine at its reducing end, and the amine is coupled with the activated side chain of an Asp residue within the resin-bound peptide, forming the N-glycosidic amide (Lansbury aspartylation). Because O-glycans are sensitive to $\beta$-elimination in base, and sialic acid linkages to acid, the protecting groups and the cleavage conditions must be chosen around the sugar.

### 11.4.2. Assembly of Glycoproteins

Solid-phase synthesis reaches only about fifty residues, so glycoproteins are assembled from segments by native chemical ligation ([6.5.33](/6.5.33#sec-33.7.7), [6.6.3](/6.6.3)): glycopeptide segments carrying defined glycans are ligated at Cys residues that are either native or introduced and later converted to Ala by desulfurization. Erythropoietin (166 residues, three N-glycans and one O-glycan) was made in this way as a fully synthetic glycoprotein with defined glycans (Danishefsky and coworkers, reported 2013), showing that even a heavily glycosylated hormone can be made chemically, although the preparation was not a routine one. The route is demanding, with dozens of steps. For most targets, three strategies compete:

```mermaid
flowchart TD
    T["Target: homogeneous glycoprotein"] --> A["Express in a glycoengineered host"]
    T --> B["Chemoenzymatic remodeling"]
    T --> C["Total chemical synthesis"]
    A --> A1["Limited control; mixture of glycoforms"]
    B --> B1["1. Trim N-glycan with an endoglycosidase<br/>to a core GlcNAc (or fucosyl-GlcNAc)"]
    B1 --> B2["2. Add a defined glycan from a sugar oxazoline<br/>with a glycosynthase-like mutant"]
    C --> C1["Glycopeptide segments by SPPS<br/>from glycosylated building blocks"]
    C1 --> C2["Native chemical ligation,<br/>desulfurization, folding"]
```

## 11.5. Metabolic Oligosaccharide Engineering

### 11.5.1. Feeding Cells Unnatural Sugars

Glycans cannot be tagged by genetic fusion, and the glycosyltransferases that make them are many. The alternative is to supply the cell with a monosaccharide analog that its own enzymes convert to a nucleotide sugar and install in glycans.

**Definition 11.5.1 (Metabolic Oligosaccharide Engineering)** **Metabolic oligosaccharide engineering** is the incorporation of an unnatural monosaccharide carrying a small chemical reporter, such as an azide or an alkyne, into cellular glycans by the cell's biosynthetic enzymes, followed by selective covalent labeling of the reporter with a probe by a bioorthogonal reaction.

The labeling reaction (copper-catalyzed or strain-promoted azide–alkyne cycloaddition, tetrazine ligation) is discussed in [6.6.2](/6.6.2) and in [6.5.33](/6.5.33#sec-33.8.2). Here the question is how the sugar reaches the glycan. The standard example is peracetylated N-azidoacetylmannosamine ($\mathrm{Ac_4ManNAz}$), the precursor of an azide-bearing sialic acid. ManNAc is the committed precursor of sialic acid biosynthesis; the acetyl groups of the analog mask the polar hydroxyl groups so that it crosses the plasma membrane, and cytosolic esterases remove them. The pathway then accepts the azide: ManNAz is phosphorylated, condensed with phosphoenolpyruvate to azido-sialic acid (SiaNAz), activated as CMP-SiaNAz in the nucleus and transferred by sialyltransferases to the glycans, so that the azide appears at the cell surface on sialic acids. A fluorescent or biotinylated phosphine or cyclooctyne then labels exactly the sialylated glycoconjugates. The same approach was carried out in living mice, a landmark for bioorthogonal chemistry (Bertozzi and coworkers, 2004).

The N-acyl group of ManNAc is chosen as the site for the reporter because the sialic acid pathway is tolerant of changes there, whereas the hydroxyl groups carry the information the enzymes read. Other analogs follow the same logic: $\mathrm{Ac_4GalNAz}$ for mucin-type O-glycans and $\mathrm{Ac_4GlcNAz}$ for N-glycans and O-GlcNAc, and alkynyl or azido fucose analogs for fucosylated glycans. Specificity is limited by metabolic cross-talk. GalNAz is partly epimerized in the cell by the UDP-galactose 4-epimerase to GlcNAz, which means that the same label reaches O-GlcNAc proteins, and a peracetylated analog can also react nonenzymatically with cysteine thiols through an elimination–addition sequence, which has led to variants with fewer acetyl groups and more selective labeling. A metabolic label reports the glycans made during the labeling period, not their absolute abundance, because the analog competes with the natural sugar.

### 11.5.2. Reading Out O-GlcNAc

O-GlcNAc is the case in which chemistry has been most useful because the modification is a single, labile sugar. It is hard to detect by mass spectrometry: in collision-induced dissociation the GlcNAc is lost before the peptide backbone fragments, so that site assignment fails, and electron-based fragmentation or diagnostic oxonium ions of the GlcNAc fragment (the signal at $m/z$ 204) are used to identify and map it ([6.6.5](/6.6.5)). Two chemical strategies enrich the modified proteins. Metabolic labeling with an azido-GlcNAc analog was described above. A chemoenzymatic alternative needs no feeding: a mutant $\beta$-1,4-galactosyltransferase (Y289L) has an enlarged donor pocket and transfers an unnatural galactose (a ketone-bearing or azido-bearing UDP-galactose analog) onto terminal GlcNAc residues in a lysate or in fixed cells; the reporter group is then conjugated to biotin or a fluorophore (Hsieh-Wilson, Qasba and coworkers). O-GlcNAc is thus detected by chemistry that no endogenous enzyme can do, and the same logic carries over to other terminal sugars.

Inhibitors act on the two enzymes of the system. The transition state of the O-GlcNAcase reaction, which also uses neighboring group participation by the acetamido group, resembles the oxazoline of Section 11.3.3, and the GlcNAc-thiazoline derivative Thiamet-G, a stable analog of that intermediate, is a selective, cell-permeable inhibitor of OGA that raises O-GlcNAc levels in cells and in animals (Vocadlo and coworkers). Inhibitors of OGT, the writer, are harder to make because the enzyme has two large, polar substrates.

## 11.6. Reading the Glycome

Glycans are released from proteins chemically or enzymatically before analysis. PNGase F, an amidase, hydrolyzes the bond between Asn and the innermost GlcNAc of N-glycans (and converts Asn to Asp, a mass shift that proves the site of attachment). O-Glycans, for which no enzyme is general, are released by $\beta$-elimination in base, and the addition of borohydride reduces the liberated reducing end to the alditol so that it is not degraded (peeling). The free reducing end is then used for labeling: reductive amination attaches a fluorophore such as 2-aminobenzamide, so that glycans can be separated by hydrophilic interaction chromatography and quantified by fluorescence ([6.4.13](/6.4.13)).

For mass spectrometry ([6.4.15](/6.4.15)), the glycan is often permethylated. Treatment with a strong base and methyl iodide replaces every hydroxyl and N–H hydrogen by methyl and converts sialic acid carboxylates to methyl esters. This makes ionization uniform and efficient, stabilizes sialic acids, and gives cross-ring fragments that reveal linkage positions, because the oxygens engaged in glycosidic bonds are the only ones that carry no methyl group. Glycan-binding proteins are characterized by arrays. In a glycan microarray, chemically or enzymatically defined glycans are printed on a slide and probed with a lectin, an antibody or a whole virus; the array shows which structures bind, and its value depends on the defined glycans that Sections 11.2 and 11.3 supply. Lectin arrays do the reverse and profile an unknown glycome with a panel of well-characterized lectins.

## 11.7. Glycoconjugates as Vaccines and Drugs

### 11.7.1. Conjugate Vaccines

Bacterial capsular polysaccharides are the best antigens for protective immunity against encapsulated bacteria, but they are T-cell-independent antigens. They activate B cells directly, without helper T cells, so they give a weak response in infants, no class switch and no durable memory ([7.15.33](/7.15.33)). The conjugate vaccine, first applied to *Haemophilus influenzae* type b, overcomes this by covalent attachment of the polysaccharide to a carrier protein (a nontoxic mutant of diphtheria toxin, tetanus toxoid): the B cell that recognizes the glycan internalizes the whole conjugate and presents carrier peptides to helper T cells, which provide the help.

**Definition 11.7.1 (Neoglycoconjugate)** A **neoglycoconjugate** is an artificial conjugate of a glycan with a protein, lipid or surface made by chemical coupling through a linker, rather than by biosynthesis.

The chemistry of the coupling is that of bioconjugation ([6.6.2](/6.6.2)). Polysaccharides are activated by periodate oxidation of vicinal diols to aldehydes followed by reductive amination of the carrier's lysines, or by cyanylation of hydroxyl groups, and synthetic oligosaccharides carry a linker with an amine, a thiol or a terminal alkyne installed at the reducing end during synthesis. The synthetic route changes the economics of vaccines: in Cuba, a vaccine against *Haemophilus influenzae* type b with a synthetic oligosaccharide of the capsule was licensed in 2004 (Verez-Bencomo and coworkers). Tumor cells display abnormal glycans, among them the Tn and sialyl-Tn antigens (an unextended GalNAc, and its sialylated form), Globo H and the gangliosides GM2 and GD2. They are poorly immunogenic because they are self antigens, and carrier conjugates (for example to keyhole limpet hemocyanin) and glycopeptide constructs with a T-helper epitope have been examined in clinical trials; none of the first-generation constructs has gained approval, and the design of immunogens that break tolerance remains open.

### 11.7.2. Carbohydrate Drugs

The anticoagulant heparin is a heterogeneous sulfated polysaccharide of animal origin. The synthetic pentasaccharide fondaparinux (approved in 2001), a fragment that carries the specific sequence that binds antithrombin, is made by a multistep chemical synthesis; it replaces a mixture by a single defined compound. Glycosylated natural products, among them the glycopeptide antibiotic vancomycin ([7.11.14](/7.11.14)), depend on their sugars for target binding and solubility, and glycosylation of a therapeutic protein can be used to prolong its life in the circulation, as in hyperglycosylated erythropoietin analogs. The state of the field is the one set out in the beginning: the sequence can be programmed, but the sugar must be built.

## Summary

- Glycans are not templated, cannot be amplified, and give glycoforms (Definition 11.1.1); chemistry is the way to obtain defined structures, tags and readouts.
- Chemical glycosylation requires decisions about every protecting group and every anomeric configuration; armed–disarmed reactivity, one-pot methods and automated glycan assembly reduce the cost, while 1,2-cis glycosides and sialic acid remain hard.
- Glycosyltransferases give perfect regio- and stereocontrol but need expensive donors and narrow acceptors. Glycosynthases (Definition 11.3.1) and endoglycosidase mutants with sugar oxazoline donors transfer intact glycans without hydrolyzing the product (Definition 11.3.2).
- Glycoproteins can be made by total synthesis (SPPS with glycosylated building blocks and ligation) or remodeled chemoenzymatically; 2-azido donors give the $\alpha$-GalNAc–Ser/Thr bond.
- Metabolic oligosaccharide engineering (Definition 11.5.1) puts reporter-bearing sugars into glycans; a mutant galactosyltransferase labels O-GlcNAc chemoenzymatically; transition-state analogs such as Thiamet-G inhibit OGA.
- Glycans are analyzed after release (PNGase F, $\beta$-elimination), derivatization (reductive amination, permethylation), mass spectrometry and glycan arrays; conjugate vaccines (Definition 11.7.1) and defined synthetic carbohydrates are the applications.

## Questions

1. Why does a glycosyl donor with an N-acetyl group at C2 give the $\beta$-glycoside of GlcNAc easily, but the $\alpha$-glycoside of GalNAc on Ser or Thr only with a different C2 substituent?

   **Answer** An acetamido group at C2 takes part in the reaction: its carbonyl oxygen attacks C1 as the leaving group departs and forms a bicyclic oxazolinium ion on one face. The acceptor can then attack only from the other face, which gives the 1,2-trans product, and for GlcNAc (C2 substituent down) this is the $\beta$-glycoside. The $\alpha$ bond to Ser/Thr in the Tn antigen is 1,2-cis and needs a C2 group that cannot participate. The azide is small and nonparticipating, so the stereochemistry is determined by the anomeric effect and the solvent and favors $\alpha$; later reduction and acetylation convert the azide to the acetamide.

2. A group wants to prepare milligram quantities of an antibody with a single homogeneous Fc glycan. Outline the chemoenzymatic route and explain what makes the transfer irreversible.

   **Answer** The antibody is expressed in a host, and an endoglycosidase trims the Asn297 N-glycan to the core GlcNAc or fucosyl-GlcNAc. The desired oligosaccharide is converted to a sugar oxazoline in water. A mutant endoglycosidase (a glycosynthase-like mutant) transfers the oxazoline to the GlcNAc acceptor. The transfer is practically irreversible because the oxazoline is a high-energy donor and the mutant, whose hydrolytic activity toward the product was removed by mutating the residue that activates water, cannot cleave the new glycan.

3. A researcher feeds $\mathrm{Ac_4ManNAz}$ to cells, labels with a fluorescent cyclooctyne and sees staining only at the plasma membrane and Golgi. Explain this pattern and say which glycans are being labeled.

   **Answer** The analog enters the sialic acid pathway, so that azido-sialic acid is made and transferred by sialyltransferases in the Golgi to glycoproteins and glycolipids, which are transported to the surface; the staining is therefore found in the Golgi, where sialylation occurs, and at the plasma membrane, where the sialylated glycans end up. The labeled glycans are sialylated N- and O-glycans and gangliosides. Cytosolic O-GlcNAc is not labeled by ManNAz, in contrast to the GlcNAz and GalNAz analogs.

4. Why are glycans permethylated before analysis by mass spectrometry?

   **Answer** Permethylation replaces all free hydroxyl and amide N–H hydrogens by methyl groups and converts carboxylic acids to methyl esters. All glycans then ionize with similar efficiency regardless of size or sialylation; the labile sialic acid residue is stabilized against loss during ionization; and the fragmentation across the rings gives ions whose masses show which ring positions carry a methyl group and which were attached to another sugar, which gives the linkage information that the mass alone does not.

5. Fondaparinux is a single synthetic pentasaccharide, whereas heparin is a polydisperse polysaccharide. What does this tell you about the value of chemical synthesis for a carbohydrate drug?

   **Answer** Heparin is a mixture of chains of different length and sulfation pattern, with batch-to-batch variability and a supply that depends on animal tissue; only a small fraction of each chain carries the pentasaccharide sequence that activates antithrombin. Chemical synthesis delivers the minimal active structure as a pure compound with reproducible activity, without the risks of the animal source, but at the cost of a long synthesis that is justified only for a high-value compound; here the chemical synthesis solved a problem that biology could not, the production of an exactly defined sulfation pattern.
