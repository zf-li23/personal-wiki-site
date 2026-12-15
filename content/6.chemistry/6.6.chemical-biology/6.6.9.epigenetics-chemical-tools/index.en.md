---
title: "Chemical Tools for Epigenetics: DNA Methylation and Noncoding RNA"
description: "The chemistry of covalent marks on DNA and RNA and of the tools built on it: DNA methyltransferase and TET catalysis, the covalent trap of azacytidine, chemical and enzymatic conversion methods that read 5-methyl and 5-hydroxymethylcytosine and RNA m6A, antisense, LNA, PNA and siRNA oligonucleotide chemistry, and sequence-specific DNA-binding polyamides."
---

Genetic information is written in four letters, but the letters carry chemistry: a methyl group at C5 of cytosine, a hydroxymethyl, formyl or carboxyl group derived from it, a methyl on N6 of adenine in messenger RNA. These marks change nothing about base pairing, so every ordinary tool of molecular biology (PCR, hybridization, sequencing) is blind to them. The chemical biology of this layer therefore has two problems that mirror each other. To *read* a mark, one needs a chemical or enzymatic reaction that treats a modified base differently from an unmodified one and converts the difference into a different letter, which is a problem of reaction selectivity. To *control* what the marks do, one needs molecules that inhibit the enzymes that write them, or that bind nucleic acids with sequence specificity, which is a problem of oligonucleotide design. This chapter treats DNA and RNA; the same two problems for proteins (histone modifications) are the subject of [6.6.13](/6.6.13). The biology of DNA methylation and RNA silencing is in [7.2.15](/7.2.15#sec-15.7) and [7.2.18](/7.2.18); the sequencing platforms that carry out the reading are in [6.6.4](/6.6.4); here the question is what chemistry makes the read-out possible and what its limits are.

## 9.1. Chemical Marks as an Information Layer

The common modified bases are small substituents on the bases of the canonical alphabet.

```smiles
Nc1cc[nH]c(=O)n1 C
Cc1c[nH]c(=O)nc1N 5mC
OCc1c[nH]c(=O)nc1N 5hmC
O=Cc1c[nH]c(=O)nc1N 5fC
OC(=O)c1c[nH]c(=O)nc1N 5caC
CNc1ncnc2[nH]cnc12 m6A
```

| Mark | Where | Added by | Removed by | Chemical property used for detection |
|---|---|---|---|---|
| 5-methylcytosine (5mC) | DNA, mainly at CpG | DNA methyltransferases (DNMT), SAM | oxidation by TET and base excision, or dilution by replication | resists deamination by bisulfite; resists TET-dependent oxidation after protection |
| 5-hydroxymethylcytosine (5hmC) | DNA | TET oxidation of 5mC | further oxidation, or replication | forms a stable sulfonate adduct with bisulfite; accepts glucosylation |
| 5-formyl- and 5-carboxylcytosine (5fC, 5caC) | DNA | TET oxidation | thymine DNA glycosylase and base excision | lose the formyl or carboxyl group on treatment with bisulfite; reactive aldehyde of 5fC |
| $N^6$-methyladenosine (m6A) | mRNA and other RNA | METTL3–METTL14 and related methyltransferases | demethylases (FTO, ALKBH5) | resists deamination of adenosine; recognized by antibodies and reader domains |

All four marks sit in the major groove (the methyl group of 5mC points into it) or on a ring position that does not take part in the Watson–Crick pairing, so a polymerase copies the base as an ordinary cytosine or adenine. The task of any readout method is therefore to find a reaction or a recognition event that is sensitive to the substituent: a reaction that proceeds at cytosine and fails at 5mC, a protecting group that is installed on one oxidation state and not on another, a protein that binds a particular mark. The remainder of the chapter follows this scheme.

## 9.2. The Catalytic Chemistry of Writing and Erasing

### 9.2.1. DNA Methyltransferases: Covalent Catalysis at Cytosine

The C5 position of cytosine is not nucleophilic: the ring is electron-poor, and an attack by the S-adenosylmethionine (SAM) methyl group on carbon would need an enolate-like nucleophile. DNA methyltransferases create it by *covalent catalysis*. A cysteine thiolate of the enzyme adds to C6 of the cytosine, which is a Michael addition to the C5=C6 double bond activated by the C4=N3 imine, and generates an enamine-like carbanion at C5. This carbon attacks the sulfonium methyl of SAM in an $\mathrm{S_N2}$ reaction ([6.5.8](/6.5.8), [6.5.26](/6.5.26)), and the product is a 5-methyl-5,6-dihydrocytosine covalently bound to the enzyme. A base removes the proton from C5, and the C6–S bond breaks in an E1cB elimination ([6.5.9](/6.5.9)); this releases 5-methylcytosine and the free enzyme.

![Covalent catalysis of cytosine methylation: addition of an enzyme thiolate to C6, methyl transfer from S-adenosylmethionine to the C5 carbanion, and elimination of the thiolate after removal of H5. Bottom: with 5-azacytosine the ring nitrogen N5 is methylated but cannot lose a proton, so the elimination is blocked and the enzyme remains bound](./plots/dnmt-mechanism.py)

The same covalent intermediate is the weak point that chemists have exploited.

### 9.2.2. Azacytidine and Decitabine: A Covalent Trap

**Definition 9.2.1 (Hypomethylating Agent)** A cytidine analog that is incorporated into DNA (or RNA) and that forms an irreversible covalent complex with DNA methyltransferases, so that the enzyme is removed from the pool and the methylation level of newly replicated DNA falls, is called a **hypomethylating agent**.

The two clinically used hypomethylating agents are azacitidine (5-azacytidine) and decitabine (5-aza-2′-deoxycytidine). In both, the carbon at position 5 of the ring is replaced by nitrogen.

```smiles
Nc1ncn([C@@H]2O[C@H](CO)[C@@H](O)[C@H]2O)c(=O)n1 5-azacytidine
Nc1ncn([C@H]2C[C@H](O)[C@@H](CO)O2)c(=O)n1 5-aza-2′-deoxycytidine (decitabine)
```

The change is small but, with the mechanism above, decisive. Once the analog has been phosphorylated and built into DNA, the enzyme adds its thiolate to C6, and N5, which carries the electron pair that C5 had in cytosine, attacks the methyl group of SAM. The methylated adduct cannot undergo the elimination because N5 has no proton: the thiol–C6 bond stays, and the enzyme is trapped on the DNA (bottom row of the scheme). The covalent DNA–protein adducts are removed by proteolysis and repair, which depletes the enzyme (DNMT1 particularly) and causes the loss of methylation in the next rounds of replication. This is a mechanism-based inhibitor in the sense of [7.1.9](/7.1.9#sec-9.4.4): the target enzyme performs its own chemistry up to the point where the substrate analog diverges.

Two practical points follow from the chemistry. The effect requires DNA replication, because the analog must be incorporated and the methyl pattern is lost by dilution: it is slow (days), non-selective for loci and cytotoxic at high dose, which is why low doses are used clinically in myelodysplastic syndromes (azacitidine was approved in 2004 and decitabine in 2006). And the nucleoside itself is unstable in water: the ring of 5-azacytosine is attacked by water at C6 and opens, so that the half-life in aqueous solution at neutral pH is hours, which complicates the handling of the compounds and the interpretation of cell experiments. Azacitidine is mostly incorporated into RNA (it is a ribonucleoside) and only to a small part into DNA after reduction by ribonucleotide reductase, while decitabine goes into DNA only, so the two do not have the same mechanism of action beyond demethylation. More recently, non-nucleoside and reversible inhibitors of DNMT1, which avoid the DNA damage caused by trapping, have been described, and they test whether demethylation without covalent trapping has the same biological effect.

### 9.2.3. TET Enzymes: Iterative Oxidation

The reverse reaction is chemically harder, since removing a methyl group from an sp² carbon is not a feasible hydrolysis or elimination. Cells solve it by oxidizing the methyl group stepwise until it can be removed as part of a good leaving group. The TET dioxygenases (ten-eleven translocation proteins) are iron(II) and $\alpha$-ketoglutarate-dependent enzymes that use dioxygen to form an Fe(IV)=O species, which abstracts a hydrogen atom from the methyl group of 5mC; the resulting carbon radical recombines with the hydroxyl on iron ("radical rebound"), the chemistry that the JmjC histone demethylases of [6.6.13](/6.6.13) use for the same purpose on methylated lysine.

```mermaid
graph LR
  C["C"] -->|DNMT, SAM| M["5mC"]
  M -->|TET| H["5hmC"]
  H -->|TET| F["5fC"]
  F -->|TET| A["5caC"]
  F -->|TDG, base excision repair| C
  A -->|TDG, base excision repair| C
  H -.->|replication, passive dilution| C
```

5hmC is a stable mark in some tissues (it is abundant in the brain), whereas 5fC and 5caC are excised by thymine DNA glycosylase, a glycosylase that cleaves the base from the sugar, and base excision repair then restores an unmodified cytosine. The result is *active demethylation* by a chemical pathway of oxidation and excision, in contrast to *passive* demethylation by replication without maintenance.

## 9.3. Reading the Marks: Conversion Chemistry

All methods that read 5mC and its oxidation products have the same architecture: a reaction treats the bases of interest differently from the others, the product is a base with a different pairing behavior, and PCR amplification followed by sequencing converts the difference into a different letter. They differ in the reaction.

### 9.3.1. Bisulfite Sequencing

**Definition 9.3.1 (Bisulfite Sequencing)** The method that treats DNA with sodium bisulfite, which deaminates cytosine to uracil and leaves 5-methylcytosine unchanged, and that identifies methylated positions as cytosines remaining after amplification and sequencing (while unmethylated cytosines are read as thymine), is called **bisulfite sequencing**.

The mechanism of the conversion (addition of bisulfite to C6 of the protonated cytosine, hydrolytic deamination of the dihydro adduct and elimination of bisulfite in base) is given in [6.5.33](/6.5.33#sec-33.9) and is not repeated here. The selectivity has a simple basis: the methyl group at C5 slows the conjugate addition to C6 by orders of magnitude, so that under conditions where cytosine is converted completely, 5mC is practically unchanged. 5hmC behaves differently: it adds bisulfite and forms a stable cytosine-5-methylenesulfonate, which resists deamination and reads as C, whereas 5fC and 5caC are deaminated after losing their substituent and read as T. Standard bisulfite sequencing thus reports the sum of 5mC and 5hmC.

The method has intrinsic problems that follow from the chemistry. The conditions (acidic pH, elevated temperature for hours) cleave DNA at depurination sites, and most of the input is lost or fragmented, which is a limit for samples such as cell-free DNA or single cells. A conversion that is incomplete produces false positives, because unconverted cytosine reads as methylated; a non-conversion rate of $\nu$ adds $(1-m-h)\nu$ to the apparent methylation, and it must be measured by spike-in controls. After conversion, the genome has a three-letter alphabet (C is almost absent in the converted strand), which lowers the complexity of the library and makes alignment harder.

### 9.3.2. Distinguishing 5mC from 5hmC

Two refinements differentiate the two marks by adding a selective chemical step in front of bisulfite.

- Oxidative bisulfite sequencing (oxBS-seq). Potassium perruthenate oxidizes the hydroxymethyl group of 5hmC to the formyl group of 5fC, without touching 5mC. In the subsequent bisulfite treatment 5fC is deaminated, so that only 5mC remains as C. The difference between a standard and an oxidative bisulfite experiment on the same DNA gives the 5hmC.
- TET-assisted bisulfite sequencing (TAB-seq). The hydroxymethyl groups of 5hmC are first protected by enzymatic glucosylation (a $\beta$-glucosyltransferase transfers glucose from UDP-glucose to the hydroxyl group, giving 5-glucosyloxymethylcytosine, 5gmC); recombinant TET then oxidizes all 5mC to 5caC, which bisulfite deaminates; at the end only the original 5hmC, protected as 5gmC, remains as C. This is a direct, positive measurement of 5hmC.

Because the 5hmC level in most tissues is a few percent of that of 5mC, the oxBS method has a quantitative problem. With a true methylation fraction $m$, hydroxymethylation fraction $h$ and a non-conversion rate $\nu$, the fractions of reads that remain C are

$$
a_{\mathrm{BS}} = m + h + (1-m-h)\,\nu,
\tag{9.1}
$$

$$
a_{\mathrm{ox}} = m + (1-m-h)\,\nu,
\tag{9.2}
$$

so $\hat h = \hat a_{\mathrm{BS}} - \hat a_{\mathrm{ox}}$ estimates $h$ without bias as long as the oxidation is complete. If each fraction is estimated from $N$ reads, the variance of the difference is $[a_{\mathrm{BS}}(1-a_{\mathrm{BS}}) + a_{\mathrm{ox}}(1-a_{\mathrm{ox}})]/N$, which for a site with $m = 0.6$ and $h = 0.05$ gives a standard deviation of about $0.12$ at $N = 30$ and about $0.02$ at $N = 1000$ (figure). A difference of two large numbers requires depth that few experiments have at each site, so that the method is used on pooled regions, not on single sites, and the direct measurement of TAB-seq is statistically more efficient when 5hmC is the target.

![Estimates of the 5hmC fraction (true value 0.05) at a site with 60 percent 5mC, obtained by subtraction of oxidative bisulfite from standard bisulfite sequencing, for three read depths; at 30 reads the estimate is zero or negative at 40 percent of sites](./plots/hmc-subtraction.py)

### 9.3.3. Gentler Conversions: Enzymatic and Borane Methods

The damage by bisulfite is the main reason for newer methods, which replace the harsh step by milder chemistry.

| Method | Reaction | Read as C | Read as T | Advantage |
|---|---|---|---|---|
| Bisulfite | bisulfite deamination of C | 5mC, 5hmC | C, 5fC, 5caC | established; harsh |
| oxBS | oxidation of 5hmC to 5fC, then bisulfite | 5mC | C, 5hmC, 5fC, 5caC | separates 5mC from 5hmC |
| TAB | glucosylation of 5hmC, TET oxidation, bisulfite | 5hmC | all others | direct 5hmC |
| EM-seq | TET2 oxidation and glucosylation protect modified C; APOBEC3A deaminates the unprotected C | 5mC, 5hmC | C | no DNA damage; same information as bisulfite |
| TAPS | TET oxidation of 5mC and 5hmC to 5caC, then reduction by pyridine borane to dihydrouracil | (unmodified C) | 5mC, 5hmC | mild; the modified bases are converted, so the minority is the signal; keeps sequence complexity |

In the enzymatic method (EM-seq) the deamination is carried out by a cytidine deaminase of the APOBEC family acting on single-stranded DNA; the modified cytosines are protected from it by the preceding oxidation and glucosylation. TAPS inverts the logic. It converts the *modified* cytosines (a minority: about 4 % of all cytosines in the human genome are 5mC, mostly at CpG) to a base read as thymine, by oxidation by TET to 5caC and the reduction of 5caC to dihydrouracil by pyridine borane ([6.5.17](/6.5.17)); the unmodified cytosines, which are the great majority, remain untouched, so that the DNA stays intact and the library retains four letters. A variant with prior glucosylation of 5hmC reads only 5mC. Third-generation sequencers read the modifications directly from the polymerase kinetics or from the current through a nanopore, with no chemical conversion ([6.6.4](/6.6.4)); the price is the need to train a model and a lower accuracy for rare marks.

### 9.3.4. RNA Modifications: m6A

For RNA, the pioneer methods used antibodies. An antibody against m6A enriches the fragments that carry it (MeRIP- or m6A-seq), which maps the modification to a window of about 100 nucleotides; cross-linking of the antibody to the RNA with UV light, followed by the reverse transcriptase reading through the cross-link with a characteristic mutation, narrows it to the single nucleotide (miCLIP). Antibodies cross-react and give variable enrichment, which is the motivation for chemistry. Three principles have been used: an *enzymatic* one, in which a fusion of an APOBEC cytidine deaminase to the m6A-binding YTH domain deaminates cytosines near m6A sites and marks them by a C-to-U change (DART-seq); an *editing* one, in which an engineered adenosine deaminase converts adenosine to inosine but not m6A; and a *chemical* one, in which glyoxal protects guanosine and nitrite deaminates unmodified adenosine to inosine (read as G) while m6A is resistant (GLORI), which gives the stoichiometry of the modification at each site. The last two are the RNA counterpart of bisulfite: a deamination that fails at the methylated base.

## 9.4. Noncoding RNA and the Chemistry of Antisense

### 9.4.1. Why Unmodified Oligonucleotides Do Not Work

An oligonucleotide used as a drug or a tool must pair with its target with high affinity, resist the serum and cellular nucleases that hydrolyze phosphodiester bonds within minutes, avoid the innate immune receptors for foreign nucleic acids, and enter cells. A natural DNA or RNA fails all four tests, and the solution has been the chemical modification of the three components of the nucleotide.

**Definition 9.4.1 (Antisense Oligonucleotide)** A single-stranded, chemically modified oligonucleotide of 12–30 nucleotides that is complementary to a target RNA and acts by Watson–Crick pairing with it, either by recruiting RNase H to cleave the RNA of the hybrid or by blocking sterically the binding of a protein or ribosome, is called an **antisense oligonucleotide** (ASO).

| Modification | Component | Effect |
|---|---|---|
| Phosphorothioate (PS) | backbone: a non-bridging oxygen replaced by sulfur | nuclease resistance, binding to plasma proteins that prolongs circulation; lowers affinity slightly; $R_{\mathrm{P}}$ and $S_{\mathrm{P}}$ diastereomers at each linkage |
| 2′-*O*-methyl, 2′-*O*-methoxyethyl (MOE), 2′-F | sugar | higher affinity for RNA (the sugar adopts the C3′-endo conformation of A-form duplexes), nuclease resistance; the hybrid with the RNA is *not* a substrate of RNase H |
| Locked nucleic acid (LNA) | sugar: a methylene bridge from 2′-O to 4′-C | maximal affinity ($\Delta T_{\mathrm{m}}$ of several degrees per modification), but toxicity of some sequences |
| Morpholino (PMO) and peptide nucleic acid (PNA) | the entire backbone | neutral backbone, no RNase H; steric block only |
| 5-methylcytosine (for C) | base | increases affinity and lowers the immune stimulation by CpG |

```smiles
COCCO[C@@H]1[C@H](O)[C@@H](CO)O[C@H]1n1cc(C)c(=O)[nH]c1=O 2′-O-methoxyethyl thymidine (MOE-T)
Cc1cn(C2OC3(CO)COC2C3O)c(=O)[nH]c1=O LNA thymidine
```

**Definition 9.4.2 (Locked Nucleic Acid)** A nucleic acid analog in which the ribose is constrained in the C3′-endo (RNA-like) conformation by a methylene bridge that connects the 2′-oxygen with the 4′-carbon is called a **locked nucleic acid** (LNA). Each LNA residue raises the melting temperature of a duplex with RNA by several degrees.

The design depends on the mechanism. A gapmer has a central stretch of 8–10 DNA nucleotides (with PS linkages) that forms a DNA–RNA hybrid, which is the substrate of RNase H1 and is cleaved at the RNA strand, flanked by "wings" of 2′-modified nucleotides (MOE or LNA) that raise affinity and stability; the wings themselves do not support RNase H. A *steric-block* oligonucleotide is modified throughout, cannot recruit RNase H and so only occupies the target; it is used to change the splicing of a pre-mRNA by covering a splice site or splicing enhancer. The best known example is nusinersen, a fully 2′-MOE phosphorothioate 18-mer that promotes the inclusion of an exon in *SMN2* transcripts in spinal muscular atrophy (approved 2016). Tofersen, a gapmer against *SOD1* mRNA, was approved for a genetic form of amyotrophic lateral sclerosis (2023). The same logic applies to long noncoding RNAs, which can be depleted by gapmers (including those in the nucleus, where RNAi is less efficient) or blocked sterically at functional motifs ([7.2.18](/7.2.18#sec-18.8)).

**Definition 9.4.3 (Peptide Nucleic Acid)** A DNA analog in which the sugar–phosphate backbone is replaced by repeating $N$-(2-aminoethyl)glycine units to which the nucleobases are attached by methylenecarbonyl linkers is called a **peptide nucleic acid** (PNA).

```smiles
NCCN(CC(=O)O)C(=O)Cn1cc(C)c(=O)[nH]c1=O PNA thymine monomer
```

The backbone of PNA is uncharged and achiral. Without the electrostatic repulsion between two polyanionic strands, PNA binds complementary DNA and RNA more tightly than DNA does, and the binding is almost independent of salt concentration; mismatches destabilize the duplex more than in DNA–DNA duplexes. It resists nucleases and proteases and is not a substrate of RNase H. A PNA can invade double-stranded DNA at suitable sequences (homopyrimidine tracts), and is used as a probe (fluorescent PNA probes for telomeres), a clamp that blocks amplification of one allele in PCR, and a steric antisense agent. Its weaknesses are the poor aqueous solubility of longer purine-rich sequences and the poor uptake by cells, which is addressed by conjugation to cell-penetrating peptides, and these two properties prevented PNA from becoming a drug.

### 9.4.2. siRNA: Chemistry and Targeted Delivery

The RNA interference machinery ([7.2.18](/7.2.18#sec-18.5)) uses a double-stranded RNA of 21–23 base pairs with two-nucleotide 3′ overhangs, and the *small interfering RNA* (siRNA) tool is synthetic duplexes of that design, whose antisense strand is loaded into the RNA-induced silencing complex. The same problems of stability and delivery were solved for siRNA by chemistry in two steps. First, the pattern of modification: alternating 2′-fluoro and 2′-*O*-methyl nucleotides along both strands, with phosphorothioate linkages at the ends, increases the half-life from minutes to days, avoids the interferon response and, when the pattern is chosen so that the antisense strand keeps the positions the enzyme needs, retains full activity. Second, delivery: the first siRNA drug, patisiran (approved 2018), is encapsulated in a lipid nanoparticle of the type described in [6.6.8](/6.6.8#sec-8.1.2). The later drugs (givosiran, lumasiran, inclisiran, vutrisiran, approved 2019–2022) use a conjugate instead: a triantennary cluster of $N$-acetylgalactosamine (GalNAc) attached to the 3′ end of the sense strand.

```smiles
CC(=O)N[C@@H]1[C@@H](O)[C@@H](O)[C@@H](CO)O[C@@H]1O N-acetylgalactosamine (GalNAc)
```

The reason is a receptor: the asialoglycoprotein receptor of hepatocytes binds terminal galactose and GalNAc residues and is internalized with its ligand, recycling to the surface within minutes. A single GalNAc residue binds with micromolar affinity, but three residues in the right geometry bind in the nanomolar range, orders of magnitude more tightly, a case of *multivalency* in which the spacing of the sugars is matched to the spacing of the receptor subunits. The conjugate is given subcutaneously, accumulates in the liver, and one injection acts for months because the modified siRNA is stable and the RISC is long-lived. As with the lipid nanoparticles, the limit is the tissue: the strategy works for hepatocytes and for the few other cell types for which a receptor and a ligand are known.

### 9.4.3. Capturing the RNA–Protein Contacts of Noncoding RNAs

The function of a noncoding RNA is usually that of a scaffold to which proteins bind, and the map of the contacts is as important as the sequence. The chemistry used is a photocrosslink. Irradiation with UV light of 254 nm creates covalent bonds between nucleobases and amino acid side chains in direct contact ("zero-length" crosslinks); the protein is immunoprecipitated, the RNA is trimmed and reverse transcribed, and the crosslinked residue is read as a truncation or mutation of the cDNA (CLIP and its variants). Photoactivatable nucleosides such as 4-thiouridine, incorporated into cellular RNA, crosslink at 365 nm with a much higher yield and give a characteristic $\mathrm{T}\to\mathrm{C}$ conversion at the site (PAR-CLIP). The principle is the photoaffinity labeling of [6.5.31](/6.5.31#def-31.6.2) applied to RNA. In the reverse direction, RNA-targeted small molecules (the splicing modifier risdiplam, approved in 2020 for the same disease as nusinersen) show that RNA structures can also be addressed by drug-like compounds, though much less predictably than by oligonucleotides.

## 9.5. Sequence-Specific Recognition of Duplex DNA by Small Molecules

Antisense and siRNA address RNA by Watson–Crick pairing. DNA in the cell is double-stranded and packaged, and its sequence is read by proteins that insert helices into the major groove. A small molecule that reads the sequence of double-stranded DNA would be a programmable transcription-factor competitor, and the chemical solution predates CRISPR by two decades.

**Definition 9.5.1 (DNA-Binding Polyamide)** A synthetic oligomer of *N*-methylpyrrole, *N*-methylimidazole and *N*-methyl-3-hydroxypyrrole carboxamides that binds the minor groove of duplex DNA as an antiparallel side-by-side pair of chains, and that recognizes base pairs by the pairing of its heterocycles, is called a **DNA-binding polyamide** (a pyrrole–imidazole polyamide).

The design started from two natural products, distamycin A and netropsin: crescent-shaped oligopeptides of pyrrole rings, with a cationic tail, that bind AT-rich stretches of the minor groove, either singly or as an antiparallel 2:1 complex.

```smiles
Cn1cc(NC(=O)c2cc(NC(=O)c3cc(NC=O)cn3C)cn2C)cc1C(=O)NCCC(=N)N distamycin A
```

The two key advances were the replacement of pyrrole by imidazole in one chain, and the covalent linking of the two chains. An imidazole nitrogen accepts a hydrogen bond from the exocyclic amino group of guanine, which sits in the minor groove and has no counterpart in A·T pairs; an imidazole/pyrrole side-by-side pair therefore recognizes G·C, and a pyrrole/imidazole pair C·G, while pyrrole/pyrrole pairs bind A·T and T·A without distinction, and a 3-hydroxypyrrole opposite a pyrrole distinguishes T·A from A·T through a hydrogen bond to the thymine O2 and the fit of the hydroxyl group in the cleft beside adenine. Linking the two chains with a turn unit (an aminobutyric acid) gives a *hairpin*, which binds with the affinity of a natural transcription factor.

| Pair (side by side, N→C against C→N) | Base pair recognized |
|---|---|
| imidazole / pyrrole | G·C |
| pyrrole / imidazole | C·G |
| hydroxypyrrole / pyrrole | T·A |
| pyrrole / hydroxypyrrole | A·T |
| pyrrole / pyrrole | A·T or T·A |

The code is simple, and its limits are chemical. A match is distinguished from a single mismatch by about a factor of 10, and sometimes more; the recognition length of a polyamide cannot be extended beyond 6–7 base pairs because the curvature of a longer oligoamide no longer fits the helical pitch of B-DNA, so that a ligand covers one short motif and not a sequence unique in the genome. The cell uptake depends on the whole sequence and on the tail, and not all compounds enter the nucleus; it was found, for instance, that an aromatic carboxamide tail improved uptake in particular cases. A hairpin polyamide dimer bound to nucleosomal DNA was crystallized, showing that accessible minor groove sites are targetable even in chromatin.

The biological applications follow the logic of a competitive transcription-factor inhibitor. A polyamide against the hypoxia response element, to which the hypoxia-inducible factor binds, competes with the transcription factor for the element and reduces the expression of its target genes, which could be useful against tumors that rely on hypoxia signaling; the selectivity of acting at the promoter rather than upstream is what motivated it. By the same principle, a polyamide that covers the binding site of a repressor *increases* expression, as shown for the human cytomegalovirus immediate-early promoter and for the integrated HIV-1 long terminal repeat, where it blocks the cellular factor LSF. Conjugation of the polyamide to a recruiting group (a peptide that binds a transcriptional coactivator, or a fluorophore pair for detection of double-stranded sequences) adds activation and sensing functions. The comparison with dCas9 ([7.2.24](/7.2.24#sec-24.4.3), [6.6.8](/6.6.8)) is instructive: a guide RNA programs 20 base pairs and is made of RNA, a polyamide programs 6–7 and is made by solid-phase synthesis, so that the polyamide is a small, protein-free, orally conceivable molecule that reads only a short, nonunique motif.

## Summary

- The marks on DNA and RNA (5mC, 5hmC, 5fC, 5caC, m6A) do not change base pairing, so reading them needs a reaction or recognition event sensitive to the substituent and convertible into a changed letter (Section 9.1).
- DNMTs methylate cytosine by covalent catalysis: thiolate addition to C6, methylation of the C5 carbanion by SAM and E1cB elimination. In 5-azacytosine the elimination is blocked, so hypomethylating agents (Definition 9.2.1) trap the enzyme; TET enzymes oxidize 5mC stepwise to 5hmC, 5fC and 5caC, which base excision repair removes (Section 9.2).
- Bisulfite sequencing (Definition 9.3.1) reads 5mC and 5hmC as C; oxidative bisulfite and TAB-seq separate them; the estimate by subtraction (Eqs. (9.1) and (9.2)) needs high read depth; enzymatic (EM-seq) and borane (TAPS) methods avoid the damage. RNA m6A is read by antibodies, by deaminases and by chemical deamination that fails at the methylated base.
- Antisense oligonucleotides (Definition 9.4.1) are made nuclease-resistant and high-affinity by PS, 2′-MOE and LNA (Definition 9.4.2) modifications; gapmers recruit RNase H and steric blockers change splicing; PNA (Definition 9.4.3) has a neutral backbone. siRNA drugs use alternating 2′-F/2′-OMe patterns with PS ends and are delivered by lipid nanoparticles or by triantennary GalNAc conjugates.
- DNA-binding polyamides (Definition 9.5.1) read the minor groove by pairing rules (Im/Py for G·C); their recognition length is limited to 6–7 base pairs, and they act as transcription-factor competitors.

## Questions

1. Explain why 5-azacytidine inhibits DNA methyltransferases irreversibly while an inhibitor that is simply a poor substrate would inhibit only reversibly.

   **Answer** The enzyme methylates by addition of its cysteine to C6, methylation of C5 (or, in the analog, N5), and E1cB elimination that needs a proton at that position. 5-Azacytosine, built into DNA, proceeds through the first two steps (the enzyme believes it has a normal substrate), but N5 has no hydrogen, so the elimination that would release the enzyme cannot occur: the covalent enzyme–DNA adduct is permanent. The inhibition is thus the consequence of the normal catalytic mechanism diverging at the last step (mechanism-based inhibition). A poor substrate is turned over slowly and dissociates, so that it is competitive and reversible. The cost of the irreversible mechanism is the incorporation into DNA, which requires replication, and the DNA–protein adducts, which are toxic.

2. A bisulfite sequencing experiment gives 62 % C at a CpG site, and an oxidative bisulfite experiment on the same DNA gives 55 %. The non-conversion rate was measured as 0.5 % on unmethylated spike-in DNA. Estimate the 5mC and 5hmC fractions of the site and say how reliable the 5hmC value is with 200 reads for each method.

   **Answer** Correcting for the non-conversion with Eqs. (9.1) and (9.2), $a - \nu \approx (1-\nu)(\text{signal})$: $m + h \approx (0.62 - 0.005)/0.995 = 0.618$ and $m \approx (0.55 - 0.005)/0.995 = 0.548$, so $h \approx 0.07$ and $m \approx 0.55$. The variance of the difference is $[0.62 \times 0.38 + 0.55 \times 0.45]/200 = 2.4 \times 10^{-3}$, a standard deviation of $0.049$, so $h = 0.07 \pm 0.05$ is barely different from zero; at least 1000 reads per method, or a pooling of neighboring sites or replicates, would be needed.

3. Why is an unmodified siRNA unsuitable as a drug, and which chemical features of the GalNAc–siRNA conjugates solve the problems?

   **Answer** An unmodified duplex is hydrolyzed by serum nucleases within minutes, is recognized by innate immune sensors of double-stranded RNA, is cleared by the kidney (it is small and polyanionic) and cannot cross membranes. The modification pattern (2′-F and 2′-OMe, PS at the ends) gives stability and immune silence while keeping activity with the RNA-induced silencing complex; the triantennary GalNAc cluster provides multivalent binding (nanomolar rather than micromolar) to the hepatocyte asialoglycoprotein receptor and receptor-mediated uptake, so that uptake into the liver is efficient from a subcutaneous injection without a lipid carrier. The limitation is that only tissues with such a receptor are reachable.

4. For a hairpin polyamide with six ring pairs (twelve rings in all), estimate how often its recognition sequence occurs in the human genome, and discuss whether it can be specific for one site in the human genome.

   **Answer** Six ring pairs read 6 base pairs ($4^6 = 4096$ possible sequences, fewer if degenerate pairs are used). In a genome of $3\times10^9$ base pairs each 6-bp motif occurs about $3\times10^9/4096 \approx 7\times10^5$ times on one strand, so the ligand cannot be unique to a site by sequence alone. Specificity in cells must come from chromatin accessibility, from the competition with a transcription factor that is bound at a few sites only, and from the combination of the binding of the polyamide with a second event (a conjugate or a recruited protein), not from the recognition sequence.

5. Design a chemical strategy to measure the 5hmC level of a rare cell population available as 1 ng of DNA, and discuss the choice of method.

   **Answer** One nanogram is a few hundred genome equivalents, so a method that destroys most of the DNA (bisulfite, oxBS) loses the sample, and a subtraction between two experiments is out of the question: the second aliquot halves the input and the difference needs depth. A direct, mild and positive method is better: protection of 5hmC by glucosylation followed by TET oxidation of 5mC and borane reduction (TAPS-type chemistry with the order of the steps chosen so that 5hmC remains the signal), which converts only a few percent of the cytosines and leaves the DNA intact; or the enzymatic EM-seq-type treatment combined with a 5hmC-specific protection step. A spike-in of known 5hmC and 5mC controls is added to measure the conversion efficiency, and low-input library preparation is used.
