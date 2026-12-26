---
title: The Chemistry of Sequencing and Nucleic-Acid Probing
description: The molecular design behind DNA and RNA sequencing and nucleic-acid probing, from Maxam–Gilbert chemistry and reversible terminators to single-molecule and single-cell methods, SHAPE and DMS structure probing, metabolic RNA labeling, and the synthesis and modification of oligonucleotides.
---

A sequencer is a chemistry experiment with a computer attached. Every method that reads a nucleic acid has to answer the same chemical question: how can the identity of one nucleotide in a polymer be converted into a signal that an instrument can record, and how can this be repeated hundreds of millions of times in parallel without the errors of one step spoiling the next? The answers (a blocking group that can be removed under mild conditions, a fluorophore on a cleavable linker, a surface to which a primer is attached covalently, a reagent that tags a particular atom of a base) are small-molecule design problems of exactly the kind this part of the course is about. Why sequences are read, and what is done with the data, belongs to molecular biology ([7.2.6](/7.2.6)) and bioinformatics ([7.8.9](/7.8.9)); this chapter covers the reagents.

The chapter follows the molecule. [Section 4.1](#sec-4.1) goes back to the chemical cleavage method that preceded enzymatic sequencing. [Section 4.2](#sec-4.2) treats the reversible terminator, the central invention of modern short-read sequencing, with its surface chemistry. [Section 4.3](#sec-4.3) turns to single-molecule readers, [Section 4.4](#sec-4.4) to the barcoding chemistry that makes single-cell and spatial sequencing possible, and [Section 4.5](#sec-4.5) to reagents that report on RNA structure and RNA synthesis rather than on sequence. [Section 4.6](#sec-4.6) closes with the chemistry of making and modifying the oligonucleotides on which all of this depends.

## 4.1. Chemical Roots: Cleaving DNA at One Base

### 4.1.1. Maxam–Gilbert Sequencing

The first DNA sequences were read with chemistry alone (Maxam and Gilbert, 1977). A DNA fragment is labeled at one 5′ end with $^{32}\mathrm{P}$. Portions of it are then treated with reagents that modify one kind of base, partially (about one modification per molecule), and the strand is cut at each modified position by piperidine. Separating the labeled fragments by length on a denaturing gel gives a ladder in which each band marks a position of the chosen base:

| Reagent | Modifies | Result after piperidine |
|---|---|---|
| Dimethyl sulfate (DMS) at neutral pH | N7 of guanine | cleavage at G |
| Formic acid | purines: protonation of N7 weakens the glycosidic bond | cleavage at A and G |
| Hydrazine | pyrimidine rings: ring opening at C4 and C6 | cleavage at C and T |
| Hydrazine with 1.5 M NaCl | cytosine only; high salt suppresses the reaction of thymine | cleavage at C |

```smiles
COS(=O)(=O)OC dimethyl sulfate
NN hydrazine
C1CCNCC1 piperidine
```

The chemistry of the cleavage step is the same in all four reactions. Methylation of the N7 of guanine places a positive charge on the imidazole ring of the base, which weakens the glycosidic bond; the methylated base is lost, or its ring opens under alkali, and the resulting abasic site is cleaved by piperidine through $\beta$-elimination of the 3′ and 5′ phosphates. A pyrimidine that has been opened by hydrazine is lost in the same manner. Four reactions in four lanes read all four bases.

Maxam–Gilbert sequencing lost to chain termination ([7.2.6](/7.2.6#sec-6.7.1)) because it needs radioactivity, hazardous reagents (hydrazine, DMS) and a separate manual reaction per base, and it does not scale. Its reagents live on in two other roles: in the footprinting experiments of [7.2.6](/7.2.6#sec-6.5.2), where a protein protects its binding site from methylation, and in the chemical probing of RNA ([Section 4.5](#sec-4.5)), where the same reagents are used to ask whether a nucleotide is paired or free.

### 4.1.2. Chain Termination Revisited

**Sanger sequencing** replaced chemical cleavage with an enzymatic reaction and a different kind of chemical block ([7.2.6](/7.2.6#sec-6.7.1)). A 2′,3′-dideoxynucleotide lacks the 3′-OH that is the nucleophile of the polymerization step: the 3′-hydroxyl attacks the $\alpha$-phosphorus of the next triphosphate ([7.2.7](/7.2.7)), so a chain that has taken up a dideoxynucleotide can no longer grow.

```smiles
Nc1ncnc2c1ncn2[C@H]1CC[C@@H](COP(=O)(O)OP(=O)(O)OP(=O)(O)O)O1 ddATP
```

The termination is irreversible by design, and this has a consequence that shaped the next generation of methods. A dideoxy terminator yields exactly one piece of information per molecule, the identity of the last base, so reading a sequence needs many fragments of different length and a size separation, one capillary at a time. To read many molecules in parallel without separating them by size, one needs a terminator that can be taken off again.

## 4.2. Reversible Terminators and Sequencing by Synthesis

### 4.2.1. Design Requirements

The payoff of replacing irreversible by reversible termination was a fall in the cost of sequencing a human genome by more than five orders of magnitude within two decades, much faster than the halving every two years that is usually called Moore's-law pace.

![Approximate cost of sequencing one human genome (rounded from public estimates; order of magnitude only), with a reference line for a halving of the cost every two years from the 2001 value.](./plots/sequencing-cost.py)

The **reversible terminator** ([7.2.6](/7.2.6#def-6.7.4)) is a nucleotide that stops the polymerase after one addition and then restarts it on command. Four requirements have to be met at once:

1. The block is small enough, and sits at a position tolerated by the active site, that an engineered **DNA polymerase** still incorporates the modified nucleotide quickly and faithfully.
2. The block blocks completely: a polymerase that adds two bases in one cycle destroys the one-base-per-cycle logic.
3. The block is removed in water, near neutral pH and at moderate temperature, in a few minutes and with a yield above $99\%$ per cycle; any DNA damage, depurination for example, accumulates over hundreds of cycles.
4. The fluorophore that identifies the base is removed in the same step, and what remains on the base is small enough that the next nucleotide is still accepted.

Two families have been used at scale. In one, the 3′-OH carries a small ether, the 3′-O-azidomethyl group (developed for the Solexa/Illumina chemistry, with parallel work by Ju and coworkers), removed by a water-soluble phosphine. In the other, an allyl group on the 3′-oxygen is removed by a palladium(0) catalyst in water (Ju and coworkers). In both the fluorophore sits on the nucleobase, attached through a linker that is cut by the same reagent. Other approaches leave the 3′-OH free but make the base so bulky that the next addition is blocked.

### 4.2.2. The Azidomethyl Block and Its Removal

The 3′-O-azidomethyl group is a masked hemiaminal ether, $\mathrm{R{-}O{-}CH_2{-}N_3}$, and the reagent that unmasks it is tris(2-carboxyethyl)phosphine (TCEP):

```smiles
Cc1cn([C@H]2C[C@H](OCN=[N+]=[N-])[C@@H](COP(=O)(O)OP(=O)(O)OP(=O)(O)O)O2)c(=O)[nH]c1=O 3'-O-azidomethyl dTTP
OC(=O)CCP(CCC(O)=O)CCC(O)=O TCEP
```

The azide is stable to the polymerase, the buffer and the light of the imaging step. TCEP reduces it by the **Staudinger reduction** ([6.5.26](/6.5.26#sec-26.5.5)): the phosphine attacks the terminal nitrogen of the azide, dinitrogen is lost, and the iminophosphorane that results is hydrolyzed to an amine and the phosphine oxide. Here the amine is on a carbon that also carries an oxygen, an $N,O$-hemiaminal, and such a compound is unstable. It breaks down to the free 3′-hydroxyl and formaldimine, which hydrolyzes to formaldehyde and ammonia.

![Removal of the 3′-O-azidomethyl block with TCEP. The phosphine attacks the terminal azide nitrogen and dinitrogen leaves, giving an iminophosphorane (aza-ylide); water hydrolyzes it to the 3′-O-aminomethyl ether and the phosphine oxide; the hemiaminal ether collapses to the free 3′-hydroxyl and formaldimine, which gives formaldehyde and ammonia (R is the rest of the nucleotide, PR$_3$ is TCEP).](./plots/azidomethyl-deprotection.py)

TCEP is the right tool for this job because it is water soluble, odorless, effective from acidic to neutral pH, and does not react with DNA. The same reagent cleaves the disulfide or azide-based linker that holds the dye in several commercial chemistries, so one reagent removes both the block and the label. After this step, a short remnant of the linker stays on the nucleobase (the "scar"). Its cumulative effect on polymerase activity and on DNA stability over many cycles is one of the limits to read length, and linker design for smaller scars is an active area.

### 4.2.3. The Cycle and Where It Fails

Each cycle has the same four chemical operations, shown below for the dominant short-read format:

```mermaid
flowchart LR
  A["Add polymerase and four labeled, 3′-blocked nucleotides"] --> B["Exactly one base is incorporated per cluster strand"]
  B --> C["Wash away free nucleotides"]
  C --> D["Image: the color of each cluster gives the base"]
  D --> E["Cleave the dye and remove the 3′ block with TCEP"]
  E --> F["Wash"]
  F --> A
```

Because exactly one base is added per cycle, errors are mostly substitutions, and runs of the same base cause no particular difficulty. The imperfection of each step is what determines how far one can read. A fraction of strands retains its block and falls one base behind (phasing); a smaller fraction carries nucleotides that have lost their block and runs one base ahead (pre-phasing). The signal of a cluster is therefore a mixture of neighboring positions, and the base-calling software must deconvolute it with a model of these rates. The arithmetic of cumulative phasing is given in [7.2.6](/7.2.6#sec-6.7.2) and is the same as the product of per-step yields in solid-phase peptide synthesis ([6.5.33](/6.5.33#sec-33.7.6)): in every method that builds or reads a polymer one residue at a time, the chemical yield per cycle, raised to the power of the number of cycles, sets the length that can be reached.

Two-color systems encode the four bases with two dyes (one base in each channel, one in both, one in neither), which halves the imaging and shortens the cycle at the cost of a base that is called by the absence of signal. Reading both ends of each fragment (**paired-end sequencing**) is done by regenerating the second strand on the surface and repeating the cycle from the other primer.

### 4.2.4. Surface Chemistry: Making and Reading Clusters

A single DNA molecule is too faint to image through a cycle of cleavage and washing with ordinary fluorophores, so the sequence is read from clonal clusters. The surface chemistry that creates them is organic chemistry on glass.

The flow cell is coated with a thin hydrogel of an azide-bearing acrylamide copolymer to which two kinds of primers (complementary to the two adapters of the library) are grafted at their 5′ ends by a cycloaddition of the same kind as the bioorthogonal reactions of [6.6.2](/6.6.2). Library molecules hybridize to the first primer type and are copied by the polymerase. The original is washed away, and the covalently bound copy bends over and hybridizes to a neighboring primer of the second type, which the polymerase extends: this is bridge amplification. Cycles of extension and denaturation (the surface-bound strands are separated with formamide or heat rather than by flushing) produce a cluster of about a thousand copies in both orientations. One primer type carries a cleavable site (a diol cut by periodate, or a deoxyuridine removed enzymatically, depending on the product) so that, after amplification, only one orientation of strand remains for the first read.

On patterned flow cells the hydrogel is confined to nanowells. Template molecules are loaded in an amplification mix containing a recombinase, and the first molecule to reach a well is copied so fast that it excludes later arrivals (kinetic exclusion), so that nearly every well holds a single clone. This avoids the clusters of mixed origin that occur on a random lawn.

### 4.2.5. Other Short-Read Chemistries

Several other schemes read short DNA with different chemical logic.

- Sequencing by ligation: a DNA ligase joins a fluorescent probe to the primer only if its bases pair with the template, so the specificity comes from the ligase fidelity rather than from the polymerase. Two-base-encoding probes read each position twice, which gives a built-in error check. It is now largely historical for short reads but survives in in situ sequencing ([Section 4.4.3](#sec-4.4.3)).
- DNA nanoballs: a circularized fragment is copied by rolling-circle replication into a ball of tandem copies of about 200 nm that is deposited on a patterned surface, and read by probe-anchor ligation or polymerase-based chemistries. Amplification by rolling circle avoids the compounding of copying errors that exponential amplification gives.
- Sequencing by binding and avidity sequencing: in these methods the readout step is separated from the incorporation step. Labeled nucleotides, or multivalent assemblies of nucleotides on a fluorescent scaffold, bind to the polymerase–template complex and are imaged before being washed away, and extension is done afterwards with an unlabeled terminator. This avoids the scar of a dye left on every incorporated base, and the multivalent binding makes it possible to image at much lower reagent concentrations. These are recent commercial systems (Pacific Biosciences' Onso and Element Biosciences' AVITI).
- Sequencing by expansion: a 2025 announcement (Roche; the Xpandomer approach) describes a method that converts each template into a longer surrogate polymer in which every base is represented by a reporter-bearing unit spaced far enough apart to be resolved easily, and reads the surrogate with a nanopore sensor.

## 4.3. Single-Molecule Reading

### 4.3.1. Terminal-Phosphate Labeled Nucleotides and the Zero-Mode Waveguide

The strategy of [Section 4.2](#sec-4.2) amplifies the template to get enough photons. **Single-molecule real-time sequencing** (SMRT) is the opposite design: one polymerase, one template, observed continuously ([7.2.6](/7.2.6#sec-6.7.3)). Its chemistry is chosen to make the label disappear by itself. The fluorophore is attached to the terminal phosphate of the nucleotide (through a linker, in practice with a polyphosphate chain longer than the usual triphosphate), not to the base. When the polymerase forms the phosphodiester bond, it releases the terminal phosphates together with the dye. The strand is therefore natural DNA after every step, and there is no scar and no cleavage reagent.

The optical part of the design depends on surface chemistry as well. The wells, about 100 nm across, are cut into aluminum on a fused-silica plate. A polymerase has to be placed at the bottom of each well and not on the walls, which is achieved by treating the two materials with different chemistry: the aluminum is passivated with a phosphonate polymer, and the silica bottom is functionalized so that the biotinylated enzyme binds through streptavidin. Only the polymerase seen in the bottom volume of about a zeptoliter counts.

The limits of SMRT are chemical as well: the laser light generates reactive oxygen species and the polymerase is damaged during long reads, which is mitigated by additives that quench triplet states and scavenge oxygen. Circularizing the template and reading it several times, so that random errors average out, gives consensus reads of high accuracy. The polymerase kinetics slow at modified bases, so methylation can be read from the timing of pulses with no chemical treatment of the DNA, although the signal for 5-methylcytosine is weak unless it is first oxidized to a form that slows the polymerase more ([6.6.9](/6.6.9)).

### 4.3.2. Nanopores

In **nanopore sequencing** no label at all is used, and chemistry enters in three places. First, the DNA or RNA is prepared by attaching adapters carrying a motor enzyme that controls the speed at which the strand is pulled through the pore, which is done by enzymatic ligation or by a transposase that cuts and attaches adapters in one step. Second, the sequence is decoded from the ionic current, which depends on the several nucleotides in the narrowest part of the pore at one time, so that each position is represented in a number of overlapping levels, not one. Third, any chemical difference in a base that changes its size, charge distribution or hydrogen bonding alters the current, so that modified bases are visible without any chemical conversion. RNA can be read directly, without reverse transcription, and modifications of RNA (such as $N^6$-methyladenosine) are accessible from the same run.

![A toy model of a nanopore signal (k = 3; level means drawn at random, so values are illustrative). A: the current for a sequence as a series of levels with random dwell times. B: the same strand with one adenine replaced by a modified base, which shifts the levels of the three k-mers that cover it; whether the shift is found depends on its size against noise and on the levels of the neighbors. C: a homopolymer run gives a single plateau whose length has to be estimated from the dwell time.](./plots/nanopore-current.py)

The weak points are chemical as well: the signal for a homopolymer has no steps to count, and the 64 or more $k$-mers whose levels are close to each other have to be separated by the base caller, which today is a neural network trained on strands of known sequence and modification.

## 4.4. Barcoding Chemistry: Single Cells and Space

A sequencing read carries no memory of where its molecule came from. Single-cell and spatial methods solve this by attaching to every molecule, in the chemical step that makes cDNA, a short synthetic tag that records its origin.

### 4.4.1. Beads and Droplets

In droplet methods a microfluidic device encapsulates one cell and one barcoded bead in each droplet of water in oil. Each bead carries about $10^8$ copies of an oligonucleotide with four segments: a PCR handle, a **cell barcode** (the same on all oligonucleotides of that bead), a **unique molecular identifier** (a different random sequence on each oligonucleotide) and a poly(dT) tail. Cell lysis releases the mRNA, which is captured through its poly(A) tail on the poly(dT) of the bead. A reverse transcriptase then copies it, so that the barcode and the identifier become part of the cDNA. The synthetic basis of the beads is split-and-pool phosphoramidite chemistry ([6.5.33](/6.5.33#sec-33.9.4)): the beads are divided into four portions, each receives one nucleotide at a position, the portions are mixed again, and so on. After twelve such rounds, the beads number about $4^{12} \approx 1.7 \times 10^7$ different barcodes, and each bead has only one, since each bead went through exactly one portion in each round.

The transcript is made full length by **template switching**: when a Moloney murine leukemia virus **reverse transcriptase** reaches the 5′ end of the template, it adds a few cytosines with no template, and an oligonucleotide ending in three riboguanosines anneals to them; the enzyme then switches templates and copies the oligonucleotide, which attaches a second PCR handle to the 3′ end of the cDNA without any ligation step. The identifier allows the molecules to be counted, because all PCR copies of one cDNA share the same identifier and are collapsed to one count, which corrects the amplification bias that PCR adds ([7.9.5](/7.9.5)).

### 4.4.2. Combinatorial Indexing

An alternative that needs no droplets uses the fixed cells themselves as the reaction compartments. Cells are distributed into the wells of a plate, where an oligonucleotide index is attached to the transcripts inside the cell (by reverse transcription primed with an indexed primer, or by ligation); the cells are pooled, redistributed, and indexed a second time and a third time. A cell is identified by the combination of indices, so that $96^3 \approx 9 \times 10^5$ combinations are enough to label several hundred thousand cells with a very low chance that two cells share a label, with no equipment other than pipettes. The chemistry is the same enzymatic ligation or priming reaction, repeated in situ, and fixation has to preserve RNA while letting enzymes enter the cell.

### 4.4.3. Where in the Tissue

**Spatial transcriptomics** attaches the barcode to a position instead of a cell. In capture-array methods, a glass slide or a bead array carries poly(dT) oligonucleotides with a barcode that encodes the coordinates of the spot (spot diameters range from about 55 μm down to the sub-micrometer features of patterned DNA-nanoball chips). A permeabilized tissue section is placed on the slide, the mRNA diffuses a short distance down onto the capture oligonucleotides, and the position of every read is recovered from its barcode. The competing demands are chemical: permeabilization must release enough RNA without letting it diffuse sideways, which limits the resolution.

In situ sequencing reads the RNA where it is. In one design, a padlock probe, a linear oligonucleotide whose two ends hybridize next to each other on a cDNA, is joined into a circle by a DNA ligase only if both ends match perfectly, which provides sequence discrimination at the ligation junction. The circle is copied by $\varphi 29$ DNA polymerase by rolling-circle amplification into a ball of hundreds of tandem copies that stays at its location and can then be sequenced by ligation or synthesis directly in the tissue. In another design, cDNA is made with an amine-modified nucleotide, and its amino groups are cross-linked to the surrounding matrix of the cell by a bifunctional NHS ester, so that the sequencing reagents can be washed over it without the molecules moving. Hybridization-based methods in which each RNA is given a binary code read through successive rounds of fluorescent probes follow the same logic of encoding position and identity chemically ([7.9.6](/7.9.6)).

## 4.5. Chemical Probing of Nucleic Acids

Sequencing reports on a sequence. A second set of methods uses small-molecule reagents to report on something else about a nucleic acid: how it is folded, or when it was made. The principle is shared. A reagent reacts with an atom in a way that depends on the property of interest, and the adduct is converted into a signal that the sequencer can read as a base change or a stop.

### 4.5.1. Probing RNA Structure: SHAPE and DMS

An RNA of any size is folded into helices and loops that determine its function ([7.2.18](/7.2.18)), and a sequence alone cannot reveal the fold with certainty. Reagents that distinguish paired from unpaired nucleotides give experimental constraints for structure prediction.

**Definition 4.5.1 (SHAPE)** The method in which an RNA is treated with an electrophilic reagent that acylates the 2′-hydroxyl group of the ribose preferentially in conformationally flexible nucleotides, and the positions of the resulting adducts are read out from the stops or mutations they cause in reverse transcription, is called **SHAPE** (selective 2′-hydroxyl acylation analyzed by primer extension; Merino, Weeks and coworkers, 2005).

The reagents are cyclic anhydrides and activated esters. N-methylisatoic anhydride (NMIA) reacts with the hydroxyl, releasing carbon dioxide and leaving a 2′-O-ester of $N$-methylanthranilic acid:

```smiles
OC[C@H]1O[C@@H](n2ccc(=O)[nH]c2=O)[C@H](O)[C@@H]1O.Cn1c(=O)oc(=O)c2ccccc12>>OC[C@H]1O[C@@H](n2ccc(=O)[nH]c2=O)[C@H](OC(=O)c3ccccc3NC)[C@@H]1O.O=C=O
Cn1c(=O)oc(=O)c2ccc([N+](=O)[O-])cc12 1M7
```

The reagent attacks the 2′-OH of every nucleotide, whatever its base (the reactive group is on the sugar). Its reactivity is governed by the local conformation: in a constrained, base-paired helix the 2′-OH is held in an orientation and an environment that are unfavorable for acylation, while in a flexible, unpaired nucleotide it is much more reactive. The method therefore reports the flexibility of the backbone and not the identity or hydrogen bonding of the base, and it covers all four nucleotides at once. Faster reagents hydrolyze in water on a time scale of seconds and so give a short pulse of reaction (1M7, shown above), while slower ones are useful where the reagent must diffuse into cells or into a large complex. Cell-permeable reagents based on an acylimidazole (such as NAI) probe RNA inside living cells, and the version carrying an azide (NAI-N$_3$) allows the modified RNAs to be enriched by a click reaction with a biotin alkyne before sequencing, which removes the unmodified background ([6.6.2](/6.6.2)).

In the original experiment the adducts were read by primer extension: **reverse transcriptase** stops at an acylated 2′-oxygen, and the lengths of the cDNA fragments, measured by capillary electrophoresis, locate the adducts. In mutational profiling (SHAPE-MaP) the reverse transcription is run in the presence of manganese, which lowers the fidelity of the enzyme: it reads through the adduct and inserts a wrong base, so each adduct becomes a mutation in a full-length read. The count of mutations per position, corrected for the background of an untreated control, is the reactivity. Because whole molecules are read, the data show which positions are modified together on the same molecule, from which alternative conformations can be resolved.

Dimethyl sulfate gives complementary information with a smaller reagent. It methylates the N1 of adenine and the N3 of cytosine, atoms that take part in Watson–Crick pairing, so only unpaired A and C are modified, and the data cover two of the four bases. The N7 of guanine, in contrast, is on the other face of the base, the major-groove face, and is methylated whether the guanine is paired or not; this is why DMS in Maxam–Gilbert sequencing cleaved at every G regardless of pairing, and why a protein contacting the N7 is seen as a footprint ([7.2.6](/7.2.6#sec-6.5.2)). Adducts at N1 of A and N3 of C also block the base-pairing face directly and cause read-through mutations without manganese, which makes DMS convenient for mutational profiling in cells, where the reagent permeates quickly. Other reagents extend the toolbox: kethoxal and glyoxals react with unpaired guanine at the N1 and N2 positions, and the psoralen derivatives intercalate in helices and cross-link pyrimidines on opposite strands under ultraviolet light, which captures base pairs between distant parts of the RNA, as proximity-ligation experiments then reveal.

### 4.5.2. Metabolic RNA Labeling

A steady-state RNA-seq experiment measures how much RNA there is, which is the net result of synthesis and decay. To separate the two, RNA that has been made in a defined time window must be recognized chemically.

**Definition 4.5.2 (Metabolic RNA Labeling)** The introduction of a nucleoside analog with a chemically distinctive group into cells, where the salvage pathway converts it into the triphosphate and RNA polymerases incorporate it into newly made RNA, so that the new RNA can be separated from or identified among the old, is called **metabolic RNA labeling**.

The two analogs in common use differ in the group they offer to chemistry:

```smiles
OC[C@H]1O[C@@H](n2ccc(=S)[nH]c2=O)[C@H](O)[C@@H]1O 4-thiouridine (4sU)
C#Cc1cn([C@@H]2O[C@H](CO)[C@@H](O)[C@H]2O)c(=O)[nH]c1=O 5-ethynyluridine (5-EU)
```

- 4-Thiouridine (4sU) is a uridine in which one carbonyl oxygen is replaced by sulfur. It is accepted by the uridine–cytidine kinases and by RNA polymerases, and the thione is a soft nucleophile that is absent from natural RNA.
- 5-Ethynyluridine (5-EU) carries a terminal alkyne, a handle for CuAAC with an azide–biotin or azide–fluorophore ([6.6.2](/6.6.2)). Since the ribonucleoside is not converted to a deoxyribonucleotide, it labels RNA and not DNA, in contrast to its deoxy analog EdU.

For 4sU there are two families of readouts. In the first, the thiol is made to react with a biotin reagent, such as a pyridyldithio–biotin that forms a disulfide by thiol–disulfide exchange, and the labeled RNA is captured with streptavidin and released with a reducing agent. This physically separates old from new RNA but suffers from losses and from the background of unlabeled RNA that sticks to the beads.

In the second, chemical recoding, the thiol is converted into a base that the reverse transcriptase reads as another one, so that new RNA is marked in the sequence itself. Alkylation with iodoacetamide turns 4sU into an S-carboxyamidomethyl derivative that pairs with guanine, so a T is read as a C (SLAM-seq). Oxidation with periodate in the presence of 2,2,2-trifluoroethylamine converts 4sU to a cytidine derivative by an oxidation followed by nucleophilic aromatic substitution at C4 (TimeLapse-seq), and osmium tetroxide with ammonia gives cytidine itself (TUC-seq):

```smiles
OC[C@H]1O[C@@H](n2ccc(SCC(N)=O)nc2=O)[C@H](O)[C@@H]1O S-carboxyamidomethyl-4sU (SLAM-seq product)
OC[C@H]1O[C@@H](n2ccc(NCC(F)(F)F)nc2=O)[C@H](O)[C@@H]1O N4-trifluoroethylcytidine (TimeLapse-seq product)
```

The recoding idea is the same as that of bisulfite sequencing, in which cytosine, but not 5-methylcytosine, is converted to uracil ([6.5.33](/6.5.33#sec-33.9.2); [6.6.9](/6.6.9)): a chemical difference that the sequencer cannot see is turned into a sequence difference that it can.

The arithmetic of the experiment is simple. For a transcript at steady state with decay constant $k = \ln 2 / t_{1/2}$, the fraction made during a pulse of length $t$ is $f = 1 - \mathrm{e}^{-kt}$. Measuring $f$ at one time gives the half-life, $t_{1/2} = -t\ln 2 / \ln(1-f)$. A read is called "new" if it carries at least one T>C conversion, and the probability of this depends on the number $n$ of uridines in the read and on the product $\varepsilon$ of the 4sU incorporation fraction and the conversion efficiency: $P = 1 - (1-\varepsilon)^n$. The incorporation is low, typically one or a few percent of uridines, so that reads with few uridines cannot be classified, which is why 3′-end sequencing, with its high uridine content and uniform coverage, works well here. Conversions must also be distinguished from sequencing errors and single-nucleotide variants of the cell line, for which an unlabeled control is processed in parallel.

![Quantitative logic of metabolic labeling. A: the fraction of a transcript made during a pulse, as a function of its half-life, for 1 h and 4 h pulses; stable transcripts show little new RNA, unstable ones nearly all. B: the probability that a read from a newly made transcript carries at least one T>C conversion, as a function of its number of uridines, for per-uridine conversion probabilities of 0.02 and 0.05.](./plots/slam-kinetics.py)

Several caveats come from the chemistry. At high concentrations or long exposures, 4sU is toxic, inhibits the processing of ribosomal RNA and triggers a nucleolar stress response, so the lowest dose that still gives a signal must be used, with a control for the effect of the label on the cell. Uridine kinases differ between cell types, and the nucleotide pools compete with the unlabeled uridine of the medium. Cell-type-specific labeling uses the chemical-genetic strategy of introducing an enzyme that exists only in the cells of interest: uracil phosphoribosyltransferase from a parasite converts the free base 4-thiouracil, which mammalian cells cannot use, into the nucleotide, so only cells that express the enzyme label their RNA.

## 4.6. Oligonucleotides as Reagents

Primers, adapters, barcoded beads, capture probes, padlock probes and the guide RNAs of gene editing are all made by chemical synthesis. The **phosphoramidite method** ([6.5.33](/6.5.33#sec-33.9.4)) is the basis, with its yield per cycle that limits the chain length to a few hundred nucleotides. This section adds the aspects that matter for the uses of this chapter.

### 4.6.1. Pools and Arrays

When many different sequences are needed, as in target-enrichment baits ([7.2.6](/7.2.6#sec-6.8.2)) or libraries of padlock probes, they are made in parallel on a surface. Photolithographic synthesis removes the 5′-protecting group only where light falls through a mask, or a photogenerated acid does the same work, so that every spot receives its own sequence; inkjet and electrochemical methods deliver the reagents or the deprotecting acid to individual sites. Pools of $10^4$ to $10^6$ different oligonucleotides of 100 to 300 nucleotides can be cleaved from the surface together. The compromise is quality: the error rate per base, about one in a few hundred to one in a thousand, is high enough that a majority of long oligonucleotides contain an error, which has to be accepted in the pool or removed by error-correcting enzymes in assembling genes.

### 4.6.2. Backbone and Sugar Modifications

Modified building blocks change two properties that matter for probes and primers: the strength of binding and the resistance to nucleases.

| Modification | Chemical change | Main effect |
|---|---|---|
| Phosphorothioate | one non-bridging oxygen of the phosphate replaced by sulfur | resists nucleases; a chiral phosphorus, so a mixture of diastereomers unless made stereodefined; binding slightly weakened |
| 2′-O-methyl, 2′-fluoro | substituent on the ribose 2′-oxygen or in place of it | the sugar favors the C3′-endo conformation of RNA: stronger binding to RNA, nuclease resistance |
| 2′-O-methoxyethyl | longer ether on the 2′-oxygen | stronger binding and better nuclease resistance than 2′-O-methyl |
| Locked nucleic acid (LNA) | a methylene bridge from the 2′-oxygen to the 4′-carbon fixes the sugar in the C3′-endo form | raises the melting temperature by several degrees per modification; short probes of high specificity |

```smiles
Cc1cn([C@@H]2O[C@]3(CO)CO[C@@H]2[C@@H]3O)c(=O)[nH]c1=O locked nucleic acid thymidine
```

Pre-organizing the sugar in the conformation that fits the helix lowers the entropic cost of binding, which is how LNA gains its stability. The consequences for probe design are practical: an LNA-containing probe of modest length can bind as tightly as a longer unmodified one, so that short, specific probes can be used for small RNAs. Therapeutic uses of these modifications (antisense oligonucleotides and siRNA) are treated in [6.6.9](/6.6.9).

### 4.6.3. Handles, Click Ligation and Enzymatic Synthesis

At synthesis, an oligonucleotide can be given a 5′ amino, thiol, azide or alkyne group, a biotin, or a fluorophore–quencher pair; the amine, for example, is coupled to an NHS ester and the alkyne to an azide ([6.6.2](/6.6.2)). All of the surface grafting of [Section 4.2.4](#sec-4.2.4) depends on such handles.

Handles also allow a different way of joining oligonucleotides. In a template-directed click ligation, a 5′-azide on one oligonucleotide and a 3′-alkyne on its neighbor are brought together by the template and joined by CuAAC into a triazole that replaces a phosphodiester linkage in the backbone. The triazole is a poor structural mimic of a phosphodiester, yet DNA polymerases read through it, and a gene of several hundred nucleotides assembled from fragments with triazole linkages has been shown to function in *E. coli* (Brown and coworkers). The method allows the synthesis of long or cyclic DNA without the enzymes of ligation, and gives a stable and chemically distinctive junction.

The same reversible-terminator logic of [Section 4.2](#sec-4.2) also appears in the opposite direction: **terminal deoxynucleotidyl transferase** adds one nucleotide to a 3′ end without a template, so a 3′-blocked nucleotide gives one controlled addition per cycle, after which the block is removed. Enzymatic de novo synthesis of this kind, performed in water without the phosphoramidite chemistry's organic solvents and acid, is being developed commercially and has produced oligonucleotides of a few hundred nucleotides; the yield per cycle remains the number that decides how long a chain can be.

## Summary

- The identity of one base can be turned into a signal in different ways: chemical cleavage at a base-specific modification (Maxam–Gilbert, [Section 4.1.1](#sec-4.1.1)), enzymatic chain termination (Sanger, [Section 4.1.2](#sec-4.1.2)), or one reversible incorporation per cycle with a cleavable label ([Section 4.2](#sec-4.2)). A terminator that can be removed is what makes massively parallel reading possible.
- The 3′-O-azidomethyl block is removed by the Staudinger reduction followed by collapse of a hemiaminal ether, under conditions that leave DNA intact; the dye is removed in the same step. The product of the per-cycle yields over all cycles limits the read length, as in peptide and oligonucleotide synthesis.
- Clusters are made by bridge amplification on a hydrogel grafted with primers by cycloaddition; single-molecule methods avoid amplification and instead choose a label that leaves with the pyrophosphate (SMRT) or no label at all (nanopore, where modifications alter the current).
- Single-cell and spatial methods attach a synthetic barcode and a molecular identifier during reverse transcription; the barcodes are built by split-and-pool phosphoramidite synthesis or by in situ ligation, and spatial methods fix them to a position or fix the product in a matrix.
- SHAPE acylates the 2′-OH of flexible nucleotides and DMS methylates the Watson–Crick face of unpaired A and C; reverse transcription with manganese turns each adduct into a mutation. Metabolic labeling with 4sU or 5-EU followed by chemical recoding (SLAM-seq and related methods) marks newly made RNA in the sequence; for a pulse of length $t$ the new fraction is $1 - \mathrm{e}^{-kt}$.
- Oligonucleotide chemistry gives probes and primers with higher affinity (LNA, 2′-modifications), stability (phosphorothioates) and reactive handles; the click ligation and enzymatic synthesis extend what can be made.

## Questions

1. Why must the block of a reversible terminator be removed under conditions in which the fluorophore is removed too, and what limits the number of cycles if the removal is $99.5\%$ efficient each time?

   **Answer** A dye that stays on the incorporated base is a bulky group in the helix and in the polymerase active site: it can slow the next incorporation, give signal from earlier cycles and, if left in place on the strand, quench or confuse the signal at the next position, so the label has to be removed as well as the block, preferably in a single step, so that no cycle is lengthened. With a yield of $0.995$ per cycle, the fraction of strands in step after $n$ cycles is $0.995^n$, which is about $47\%$ at $n = 150$ and falls to about $8\%$ at $n = 500$; before that the base caller can no longer separate the signal of the correct base from that of the out-of-phase strands, which sets the practical read length of a few hundred cycles. A yield of $0.999$ would extend it by a factor of five.

2. A 1 h pulse with 4sU gives a new-RNA fraction of $f = 0.20$ for a transcript. Estimate its half-life, and say which assumption is most likely to fail.

   **Answer** With $f = 1 - \mathrm{e}^{-kt}$ we have $k = -\ln(1 - 0.20)/1\,\mathrm{h} = 0.223\,\mathrm{h^{-1}}$ and $t_{1/2} = \ln 2/k \approx 3.1\,\mathrm{h}$. The calculation assumes steady state and a labeling pool of constant specific activity that appears immediately; in practice 4sU enters the nucleotide pool over some tens of minutes and the label is diluted by unlabeled uridine, so a correction for the lag of labeling raises the estimate for short pulses. A transcript whose synthesis changes during the pulse (a stress response, for example) violates steady state altogether.

3. Why does DMS modify only unpaired A and C in an RNA, but modify G in both paired and unpaired positions, and which experiment uses the latter fact?

   **Answer** DMS methylates ring nitrogens that are nucleophilic and accessible. The N1 of A and the N3 of C are the acceptor sites of the Watson–Crick pair, so a Watson–Crick pair hides them. The N7 of G faces the major groove and is not part of the Watson–Crick face, so it is methylated whether or not the base is paired. The latter fact was used in Maxam–Gilbert sequencing and is used in footprinting, where a protein that touches the N7 of a guanine (or the N3 of an adenine in the minor groove) changes its methylation, so that the contacts of a protein with its DNA site can be mapped.

4. In SHAPE the reagent acylates the 2′-OH of each nucleotide, whereas DMS reports on the bases. What does each approach tell you that the other cannot?

   **Answer** SHAPE reacts at the ribose of all four nucleotides, so a single experiment gives a reactivity for every position, and it reports local flexibility of the backbone, including nucleotides that are unpaired but stacked or constrained by tertiary contacts. DMS reacts at the base pairing face of A and C only, and so tells directly whether this face is free, which is the question of Watson–Crick pairing, but leaves G and U unmeasured; its small size lets it enter structures and cells easily. The two together cover more of the RNA and test whether a predicted structure agrees with both kinds of constraint.

5. Suggest why a split-and-pool synthesis of barcodes on beads gives each bead a single barcode and how many beads are needed to avoid duplicates among $10^4$ cells.

   **Answer** In each round a bead is in one portion only and receives exactly one nucleotide, so all the oligonucleotides on one bead have the same sequence at that position, and over twelve rounds the bead has one barcode out of $4^{12} \approx 1.7 \times 10^7$. If $m$ cells receive barcodes at random, the expected number of pairs sharing a barcode is about $m^2/(2 \cdot 1.7 \times 10^7)$, which for $m = 10^4$ is $5 \times 10^7 / 1.7 \times 10^7 \approx 3$ pairs, so a few collisions occur; they are rare enough to be handled by dropping barcodes with unusual numbers of reads, and a 16-nucleotide barcode reduces the expected number of collisions to nearly zero.
