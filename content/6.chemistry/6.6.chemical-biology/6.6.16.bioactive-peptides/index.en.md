---
title: Bioactive Peptides, Peptide Drugs and Display Technologies
description: Peptides as drugs (advantages, proteolysis, clearance, permeability; semaglutide as a case of chemical engineering); chemical modification (D-amino acids, N-methylation, cyclization, stapling, beta-peptides, peptoids); selection and display technologies (phage, yeast, ribosome and mRNA display, the RaPID system, SELEX and aptamers); generation of diversity; and macrocyclic, bicyclic and designed peptides.
---

A peptide sits between a small molecule and a protein. It is large enough to cover a surface of several hundred square angstroms and to bind with the selectivity of a protein, which gives it access to the targets of [6.6.15](/6.6.15) that conventional small molecules reach poorly, and small enough to be made by solid-phase synthesis ([6.5.33](/6.5.33#sec-33.7.6)). Its weaknesses are as familiar: peptides are cut by proteases, filtered out by the kidney, and cross membranes poorly. This chapter explains how chemistry has addressed these weaknesses by changing the structure of the peptide (16.1, 16.2), and how, in a complementary approach, selection from huge libraries replaces design (16.3, 16.4). The final section (16.5) describes macrocyclic, bicyclic and computationally designed peptides, in which the two approaches converge.

The synthesis of peptides, native chemical ligation and the semisynthesis of proteins are treated in [6.5.33](/6.5.33) and [6.6.3](/6.6.3), the structure of proteins is in [7.1.5](/7.1.5), and receptor signaling, which is the target of most peptide hormones, in [7.1.14](/7.1.14). The antibody-based therapeutics, which are selected by the same display technologies, are the subject of [6.6.17](/6.6.17), and the general theory of directed evolution is in [6.6.18](/6.6.18).

## 16.1. Peptides as Drugs

### 16.1.1. Advantages and Liabilities

Peptide therapeutics have the following advantages. Because a peptide can make many contacts over a large surface, it often combines high affinity with high selectivity, and many hormones and signaling peptides act on receptors on the cell surface, particularly G-protein-coupled receptors, which are the single largest class of drug targets. The degradation products are amino acids, so that toxicity from reactive metabolites is rare. The number of marketed peptide drugs is of the order of eighty, and more than a hundred are in clinical trials; the market grows at about twice the rate of that of small molecules.

The liabilities are chemical and pharmacokinetic.

| Problem | Cause | Chemical response |
|---|---|---|
| Proteolysis | Plasma and gut proteases cleave specific peptide bonds (dipeptidyl peptidase-4 removes N-terminal X–Ala or X–Pro dipeptides) | D-amino acids, $\alpha$-methyl and N-methyl amino acids, cyclization, backbone replacements (Section 16.2) |
| Renal clearance | Molecules below about 30–60 kDa are filtered by the glomerulus | Binding to albumin through a lipid or acyl chain, PEGylation, fusion to Fc or albumin |
| Membrane permeability | Many polar backbone amides (each N–H is a hydrogen-bond donor to be desolvated) | N-methylation, cyclization with internal hydrogen bonds, stapling; but most peptides are still given by injection |
| Oral absorption | Proteolysis and poor permeability | Absorption enhancers, macrocycles; so far rarely successful |
| Conformational flexibility | A linear peptide pays a large entropic cost on binding | Constraints that fix the bound conformation (Section 16.2) |

### 16.1.2. Case: From GLP-1 to Semaglutide

The incretin hormone glucagon-like peptide-1 (GLP-1) is a 30-residue peptide that stimulates glucose-dependent insulin secretion, and so it should treat type 2 diabetes. Native GLP-1 is however cleared within about two minutes, because dipeptidyl peptidase-4 (DPP-4) removes its N-terminal His–Ala dipeptide and the kidney filters it. The long-acting analogs were made by a short sequence of chemical changes, each addressing one liability.

- *Protection from DPP-4.* Replacement of Ala8, the second residue and the site of cleavage, by $\alpha$-aminoisobutyric acid (Aib, $\alpha$-methylalanine), whose quaternary $\alpha$-carbon prevents the enzyme from binding the peptide bond while the receptor still recognizes the N-terminus.
- *Binding to albumin.* A fatty acid attached through a linker to the side chain of a lysine causes the peptide to bind serum albumin (a noncovalent complex, with a half-life of weeks) and slows both renal filtration and proteolysis. In liraglutide (approved in 2009 in the EU and 2010 in the US) the lysine carries a $\gamma$-glutamic acid spacer and a C16 palmitoyl group; in semaglutide (approved in 2017) the side chain is longer and more polar, a C18 diacid linked through a $\gamma$-Glu and two 8-amino-3,6-dioxaoctanoic acid units, which increases the affinity for albumin and the half-life to about one week, enough for weekly injection.
- *Oral delivery.* An oral formulation of semaglutide (2019) uses the absorption enhancer salcaprozate sodium, which raises the local pH in the stomach and promotes absorption of the peptide across the gastric epithelium; its bioavailability is below 1 %, so the dose is much larger than the injected dose.

```smiles
OC(=O)CCCCCCCCCCCCCCCCC(=O)N[C@@H](CCC(=O)O)C(=O)NCCOCCOCC(=O)NCCOCCOCC(=O)NCCCC[C@H](N)C(=O)O semaglutide side chain on lysine (C18 diacid, γGlu, two OEG units)
```

The sequence illustrates the principle that for peptides, pharmacokinetics is engineered as deliberately as potency; none of the three changes alters the part of the molecule that binds the receptor. Dual agonists of the GLP-1 and the glucose-dependent insulinotropic polypeptide (GIP) receptors, such as tirzepatide (2022), apply the same lipidation to a hybrid sequence.

## 16.2. Chemical Modification of Peptides

### 16.2.1. Backbone and Side-Chain Changes

*D-Amino acids* and *retro-inverso* peptides (reversed sequence of D residues, which keeps the side-chain topology of the original) resist proteases, which are stereospecific; a D residue at the cleavage site usually blocks cleavage, but at a position inside a helix it can destroy the structure. *$\alpha$-Methylation* (Aib and other $\alpha,\alpha$-disubstituted residues) restricts the backbone to helical conformations and blocks proteases. *N-Methylation* replaces a hydrogen-bond donor by a methyl group, which does three things: it removes one amide N–H that must be desolvated for membrane crossing, it blocks the cleavage of the neighbouring bonds by proteases, and it favors the cis amide bond and changes the accessible conformations. Cyclosporin A, a cyclic peptide of eleven residues with seven N-methylated amide nitrogens and a D-alanine, is orally available in spite of a molecular mass of 1203 Da, and a systematic study by Kessler and coworkers (2008) of a cyclic hexapeptide with three N-methyl groups in a particular pattern gave an oral bioavailability of 28 % in rats, showing that the effect depends on the pattern and not on the number of methyl groups.

*Peptide-bond isosteres* replace the amide itself by a group that resists proteases and keeps the geometry: the reduced amide ($\mathrm{CH_2{-}NH}$), the thioamide, an (*E*)-alkene or fluoroalkene, a 1,4-disubstituted 1,2,3-triazole made by click chemistry ([6.6.2](/6.6.2)), and a 1,2,4-oxadiazole. Each changes hydrogen bonding and polarity, and none is a general solution.

### 16.2.2. Cyclization

**Definition 16.2.1 (Macrocyclic Peptide)** A **macrocyclic peptide** is a peptide in which the ends or side chains are joined to form a ring of twelve or more atoms.

Cyclization restricts the conformational freedom of the peptide, reduces the entropic cost of binding, removes the free termini that exopeptidases attack, and can change the permeability. Closure can be made between the termini (head to tail, by lactamization after assembly on resin, or by native chemical ligation; [6.5.33](/6.5.33#sec-33.7.7)), through side chains (a lactam between Lys and Asp or Glu; a disulfide between two Cys, which is reversible in the reducing cytosol; a thioether between a Cys and an electrophile, as in Section 16.3.4), or by a hydrocarbon bridge (Section 16.2.3). Natural cyclic peptides (cyclosporin A, vancomycin, the thiopeptide antibiotics, the cyclotides of plants) show what can be achieved. The cyclization of an N-methylated peptide is often the key to cell permeability: in apolar solvent or in a membrane the cyclic peptide folds so that the polar amide N–H groups are hydrogen-bonded to carbonyl groups inside the ring, and the surface becomes lipophilic, whereas in water the same molecule opens to expose them. This "chameleonic" behavior explains why some macrocycles violate the rule of five ([6.6.14](/6.6.14#sec-14.1.3)) and are permeable.

### 16.2.3. Stapled Peptides

Many protein–protein interactions are mediated by an $\alpha$-helix of one partner that lies in a groove of the other, as the p53 helix does in MDM2 ([6.6.15](/6.6.15#sec-15.4.3)). A short peptide taken from this helix is not helical in solution, because the helix is held by the hydrogen bonds between residues $i$ and $i+4$, which are not enough to stabilize it in an isolated segment of ten to fifteen residues.

**Definition 16.2.2 (Stapled Peptide)** A **stapled peptide** is a peptide in which two side chains on the same face of an $\alpha$-helix, at positions $i$ and $i+4$ (one turn) or $i$ and $i+7$ (two turns), are linked by a covalent bridge (the staple) that locks the helical conformation.

The method of Verdine, Walensky and coworkers uses $\alpha$-methyl, $\alpha$-alkenyl amino acids, synthesized with the olefin on a side chain of the right length (the pentenyl residue S5 for $i, i+4$; the octenyl residue R8 with S5 for $i, i+7$), incorporated by ordinary solid-phase synthesis. While the peptide is still on the resin, ring-closing olefin metathesis with a ruthenium catalyst ([6.5.29](/6.5.29#sec-29.7)) joins the two alkenes and gives a hydrocarbon bridge.

```smiles
C=CCCC[C@@](C)(N)C(=O)O S5, (S)-α-(4-pentenyl)alanine
C[C@](N)(C(=O)O)CCCC=CCCC[C@@](C)(N)C(=O)O i,i+4 staple after ring-closing metathesis (the two residues shown as the bridged amino acid)
```

The $\alpha$-methyl group of the residues itself favors the helix. A stapled peptide is more helical (from about 10 % to 70–90 % by circular dichroism in the best cases), resistant to proteases, and the hydrophobic bridge can make the peptide enter cells, apparently by endocytosis followed by partial release. The position and the stereochemistry of the staple have to be screened, because the bridge can face the binding groove and prevent binding, or fail to stabilize the helix (an $i, i+4$ cross-link neither stabilized nor destabilized the helix in some sequences, whereas $i, i+7$ cross-links gave a range of effects). Stapled peptides against MDM2 and MDMX (ALRN-6924) and against the BH3 groove of BCL-2 family proteins (the BID BH3 helix) have been studied in cells and in patients; their cell permeability is variable and is the main reason why none has reached the market.

### 16.2.4. Peptidomimetics Beyond the $\alpha$-Peptide

**Definition 16.2.3 (Peptidomimetic)** A **peptidomimetic** is a compound that imitates the spatial arrangement of the side chains of a peptide and its interaction with a target, but is not composed of $\alpha$-amino acids joined by natural peptide bonds, at least not entirely.

Two backbone types have been studied in detail. $\beta$-Peptides, oligomers of $\beta$-amino acids that have an additional carbon in the backbone, fold into stable helices with as few as six residues (Gellman, Seebach), resist proteases because no natural enzyme recognizes the backbone, and have been used to mimic the helices that mediate PPIs and to make antimicrobial peptides. Peptoids (poly-N-substituted glycines) move the side chain from the $\alpha$-carbon to the nitrogen.

**Definition 16.2.4 (Peptoid)** A **peptoid** is an oligomer of N-substituted glycines, in which the side chain is attached to the amide nitrogen and not to the $\alpha$-carbon.

```smiles
N[C@@H](C)CC(=O)O β3-homoalanine (a β-amino acid)
CC(=O)N(CC(C)C)CC(=O)N(Cc1ccccc1)CC(=O)NC a peptoid trimer (N-isobutyl, N-benzyl glycine units)
```

Peptoids have no amide N–H and so cannot form backbone hydrogen bonds, and have no stereocenter in the backbone; they are made by the submonomer method of Zuckermann: each cycle acylates the terminal secondary amine with bromoacetic acid (activated as the carbodiimide) and then displaces the bromide with a primary amine, which supplies the side chain. Because several hundred primary amines are available, sidechain diversity is much larger than the twenty proteinogenic ones. Peptoids are protease-resistant and permeable relative to peptides (there is no desolvation penalty from amide N–H groups), and have been developed as antimicrobial peptide mimics, as cell-penetrating transporters of cargo, and as ligands of receptors. Their drawback is that the tertiary amide shows cis and trans isomers in comparable amounts, so that the conformation is less defined, unless chiral side chains are used to induce helices.

Smaller turn mimics, which nucleate $\beta$-hairpins by replacing the two central residues of a turn with a rigid scaffold (a D-Pro–L-Pro pair, Aib, or spirocyclic and polycyclic amino acids), serve the same purpose for sheet-mediated interactions.

## 16.3. Selection and Display

### 16.3.1. From Design to Selection

The modifications of Section 16.2 improve a known sequence. To find a sequence that binds a target at all, the method used in practice is not design but selection from a library, and the principle is that of Darwinian evolution reduced to a test tube: diversification, selection and amplification.

**Definition 16.3.1 (In Vitro Selection)** In an *in vitro* selection a library of molecules is exposed to a target, the members that bind are separated from those that do not, and the bound members are amplified to give a new library enriched in binders. The cycle is repeated, usually with increasing stringency.

For the cycle to work, every member must carry the information that allows it to be amplified and read; for a nucleic acid this is the molecule itself, but for a peptide or a protein, which cannot be copied, a physical link between the **genotype** (the nucleic acid that encodes it) and the **phenotype** (the peptide or protein that binds) is required.

**Definition 16.3.2 (Display Technology)** A **display technology** is a method that links each peptide or protein of a library to the nucleic acid that encodes it, so that a selection for function also selects the coding sequence.

The platforms differ in how the link is made, in library size and in whether the selection takes place in a cell.

| Platform | Link between phenotype and genotype | Library size | Advantages | Limits |
|---|---|---|---|---|
| Phage display | Peptide or protein fused to a coat protein of a filamentous phage (pIII, pVIII), whose genome carries the gene | $10^{9}$–$10^{11}$ | Robust, cheap, stringent washing; the standard for antibodies | Limited by transformation of *Escherichia coli*; only encodable peptides; display must not impair phage assembly |
| Yeast display | Fusion to the cell-wall protein Aga2 | $10^{7}$–$10^{9}$ | Eukaryotic folding and glycosylation; quantitative sorting by flow cytometry with a titrated labeled target | Smaller libraries |
| Bacterial display | Fusion to an outer-membrane or surface protein | $10^{7}$–$10^{10}$ | Fast growth, flow-cytometric sorting | Limited folding of disulfide-rich proteins |
| Ribosome display | The ribosome holds the nascent peptide and its mRNA together in a stalled ternary complex (no stop codon, low temperature and high Mg$^{2+}$) | $10^{11}$–$10^{13}$ | No transformation step; error-prone PCR can be inserted between rounds | The complex is fragile; the RNA is sensitive to RNase |
| mRNA display | Puromycin on the 3′ end of the mRNA enters the ribosome A site and links covalently to the C-terminus of the peptide | $10^{12}$–$10^{14}$ | Covalent link, stringent conditions; compatible with non-natural amino acids | Needs a chemical linking step; in vitro translation |
| SELEX | The library is the nucleic acid | $10^{13}$–$10^{15}$ | Largest library; direct amplification | Only nucleic acids (Section 16.3.5) |

![Typical library sizes of selection and display platforms as ranges on a logarithmic axis, with the number of different peptides of length 7 ($20^7 = 1.3\times10^9$) and 10 ($20^{10} = 1.0\times10^{13}$) shown for comparison. Cell-based displays are limited by the efficiency of transformation, whereas in vitro platforms are limited by the amount of material that can be handled](./plots/library-capacity.py)

### 16.3.2. Phage Display

George Smith showed in 1985 that a foreign peptide can be fused to the coat protein pIII of the filamentous phage M13 and shown on the surface of the particle, so that the phage can be selected by its affinity and amplified by infecting bacteria; Gregory Winter extended the approach to antibody fragments, from which therapeutic antibodies (adalimumab, the first fully human antibody drug) were developed ([6.6.17](/6.6.17)). Smith and Winter shared the 2018 Nobel Prize in Chemistry with Frances Arnold, who received it for the directed evolution of enzymes ([6.6.18](/6.6.18)). In a typical *panning* experiment the library of phage particles is incubated with the target immobilized on a plate or bead, the unbound phage is washed away, the bound phage is eluted (by acid, by competition with a ligand, or by protease cleavage of a linker) and used to infect bacteria; the phage multiplies overnight and the next round starts. After three to five rounds the sequences of individual clones are determined and tested; the power of the method is that all of this uses a single tube and standard molecular biology.

### 16.3.3. Selection and Screening

The two ways of finding a rare active member of a library, *screening* and *selection*, differ in an essential way. A *screen* tests every member separately (in a well, a droplet or a cell sorted by flow cytometry) and gives a quantitative measure of each, but the number that can be tested is limited by the throughput, of the order of $10^6$–$10^8$. A *selection* couples function to survival or to amplification, so that the whole library is processed in parallel, but the readout is binary and the properties other than the selected one are not measured. If $10^{15}$ library members were screened individually at $10^4$ per second, the process would take about 3000 years; one round of selection handles them all at once. The practical consequence is that the library size attainable is decided by the selection method, and quantitative information (the affinity or the kinetics of a clone) is obtained afterward, on selected clones. The two can be combined: yeast display with flow cytometry makes the selection quantitative by sorting on the amount of bound labeled target, and is used to optimize affinity.

### 16.3.4. mRNA Display and the RaPID System

In mRNA display (Roberts and Szostak, 1997) the mRNA is ligated at its 3′ end to a DNA linker with puromycin, an analog of the aminoacyl-tRNA terminus. When the ribosome reaches the end of the coding sequence it stalls, and puromycin enters the A site and is incorporated at the C-terminus of the peptide, so that the peptide is covalently attached to its own mRNA; reverse transcription then gives a cDNA, and after selection PCR of the cDNA regenerates the library. Because the translation takes place in a defined cell-free mixture, the composition can be changed.

This is the basis of the RaPID system (Random non-standard Peptides Integrated Discovery) of Suga and coworkers. A ribozyme (a *flexizyme*) that charges any tRNA with any activated amino acid, whether or not it is natural, makes it possible to reprogram the genetic code: certain codons are assigned to N-methyl amino acids, D-amino acids or other nonproteinogenic building blocks, and the initiating methionine is replaced by an N-chloroacetyl-amino acid. The chloroacetyl group at the N-terminus is attacked by the thiol of a downstream Cys, closing a thioether macrocycle spontaneously during translation (the library is cyclic from the start).

![The ring-closing reaction of the RaPID system on model compounds. The thiolate of a Cys residue attacks the CH$_2$Cl carbon of the N-terminal chloroacetamide in an S$_\mathrm{N}$2 reaction, chloride leaves, and the thioether closes the macrocycle](./plots/chloroacetamide-cyclization.py)

With libraries of $10^{12}$ to $10^{13}$ macrocycles that contain N-methylated and D residues, RaPID selections have produced macrocyclic peptides that bind a ubiquitin ligase (E6AP), kinases and receptors with nanomolar affinity, and the approach has been taken up in industry: zilucoplan, a macrocyclic peptide inhibitor of complement component C5 discovered by mRNA display, was approved in 2023. The design logic is the same as that of the natural product cyclosporin, but the library is sampled in a few days instead of evolving over millions of years.

### 16.3.5. SELEX and Aptamers

**Definition 16.3.3 (Aptamer)** An **aptamer** (from Latin *aptus*, fit) is a single-stranded DNA or RNA oligonucleotide selected to bind a target with high affinity and specificity through its three-dimensional shape.

**SELEX** (Systematic Evolution of Ligands by EXponential enrichment; Tuerk and Gold, and Ellington and Szostak, 1990) is the in vitro selection of aptamers. A synthetic pool of $10^{14}$–$10^{15}$ different sequences, each with a random region of 20 to 100 nucleotides between two constant primer-binding regions, is incubated with the target; bound sequences are separated, amplified by PCR (for RNA, after reverse transcription and followed by transcription) and used for the next round. Counter-selections against the support and against related molecules remove sequences that stick to the wrong things. Since nucleic acids fold into stems, loops, G-quadruplexes and pockets, a random pool contains many shapes, and aptamers with dissociation constants in the picomolar to nanomolar range have been selected against proteins, small molecules, and even whole cells.

Selection is a quantitative process, and the figure follows the expected frequencies in a simple model.

![Expected enrichment during selection in a pool of $10^6$ sequences whose dissociation constants are log-normally distributed around $1\,\mu\mathrm{M}$, containing one sequence with $K_\mathrm{d} = 1$ nM. Left: the frequency of that sequence; right: the mean $\mathrm{p}K_\mathrm{d}$ of the pool. Each round retains a sequence with probability $T/(T + K_\mathrm{d})$ for a free target concentration $T = 10$ nM, plus a background retention $b$ of sequences that stick to the support. A higher background delays the enrichment by one to two rounds](./plots/selection-enrichment.py)

Three features of the plot are general. The best sequence, present at one in a million, takes several rounds to become visible, because each round multiplies its frequency relative to the average by a factor that is limited by the saturation of the target ($T/(T+K_\mathrm{d}) \leq 1$); the background, which does not depend on the sequence, reduces the factor. Next, the enrichment slows when the pool contains many strong binders, because the target concentration is fixed; the practical remedy is to increase stringency in later rounds, by lowering the target concentration, shortening the incubation, or adding a competitor, which selects for the lowest $K_\mathrm{d}$ and, with a long wash, for the lowest $k_\mathrm{off}$ ([6.6.15](/6.6.15#sec-15.1.2)). Finally, because the expected frequencies are used, the plot shows the best case; in a real experiment a rare sequence can be lost in the first round by sampling.

Natural RNA and DNA are degraded by nucleases in serum within minutes, and the chemical modifications of [6.6.4](/6.6.4#sec-4.6.2) (2′-fluoro and 2′-O-methyl sugars, phosphorothioates, a 3′-inverted nucleotide, PEGylation) are introduced either during the selection (with polymerases that accept modified nucleotides) or after it. Pegaptanib (Macugen), a PEGylated RNA aptamer that binds the 165-residue isoform of the vascular endothelial growth factor VEGF, was approved in 2004 for age-related macular degeneration, the first aptamer drug; it has been replaced by antibodies. Two further developments widen the chemistry. *Spiegelmers* are aptamers made from L-ribose, the mirror image of natural RNA: they are selected against the mirror image of the target and, by the symmetry of chirality, bind the natural target while resisting all nucleases. *Base-modified aptamers* (SOMAmers) carry hydrophobic groups (benzyl, naphthyl, indolyl) on the 5-position of uridine, which give the nucleic acid some of the side-chain functionality of proteins and raise the success rate and affinity of selections for proteins; they are the basis of a large-scale proteomic assay.

## 16.4. Generating Diversity

The libraries of Section 16.3 are made by chemical or enzymatic methods that introduce variation at defined positions, and the choice of method controls the library.

*Degenerate codons.* A random peptide library is encoded by synthetic oligonucleotides in which the positions of the random codons are synthesized as mixtures of nucleotides. The codon NNK (N is A, C, G or T; K is G or T) has 32 combinations, encodes all 20 amino acids and one stop codon (TAG), with less bias than NNN, which has 64 combinations with three stop codons. For a peptide of seven residues, the number of different DNA sequences is $32^7 = 3.4\times10^{10}$ and the number of different peptides is $20^7 = 1.3\times10^9$; the former exceeds the capacity of phage display and the latter does not, so that a seven-residue library is covered almost completely, and a ten-residue library ($20^{10} = 1.0\times10^{13}$) only by in vitro methods. Trinucleotide-phosphoramidite synthesis, in which whole codons are added, removes stop codons and allows the composition to be set residue by residue.

*Error-prone PCR.* Replication by a polymerase without proofreading (Taq) under conditions that decrease fidelity (Mn$^{2+}$, unequal dNTP concentrations) introduces a mean of one to five point mutations per kilobase. It is used to diversify an existing binder for affinity maturation, in which a few rounds of mutation and selection with increasing stringency improve the binder by orders of magnitude.

*DNA shuffling.* Fragments of homologous genes produced by DNase I are reassembled by PCR without primers, so that the fragments from different parents recombine (Stemmer, 1994). Shuffling combines beneficial mutations and discards deleterious ones, and requires parents that are similar in sequence. The method and its use in the evolution of enzymes are described in [6.6.18](/6.6.18).

## 16.5. Macrocycles, Bicyclic Peptides and Designed Binders

Natural macrocyclic peptides remain the best guide to what peptides can do. Cyclosporin A, from the fungus *Tolypocladium inflatum*, is an NRPS product ([6.6.14](/6.6.14#sec-14.5.3)) with a molecular mass of 1.2 kDa; it binds cyclophilin A, and the binary complex inhibits the phosphatase calcineurin, in the same logic as FKBP12–FK506 ([6.6.15](/6.6.15#sec-15.5)) and with a similar consequence for the immune response. It crosses membranes by the chameleonic folding of Section 16.2.2, and its oral bioavailability is moderate and variable. Rapamycin and the glycopeptide antibiotics are further examples.

*Bicyclic peptides.* Heinis and coworkers (2009) took a phage library of peptides with three cysteines, reacted them with the trifunctional electrophile 1,3,5-tris(bromomethyl)benzene, and obtained bicyclic peptides in which the aromatic core joins the three Cys residues by thioether bonds and forms two loops. Because each loop is short and the core is rigid, the structure is more constrained than that of a monocyclic peptide, and bicyclic peptides bound targets such as plasma kallikrein with nanomolar affinity and had a high stability in plasma. The technology, with larger and more rigid scaffolds, is developed commercially for oncology targets.

*Cell penetration.* The main obstacle for most peptide drugs is that the targets inside cells cannot be reached. Cell-penetrating peptides (the Tat peptide, polyarginine, amphipathic peptides, cyclic arginine-rich peptides) bring cargo into cells, mostly by endocytosis, but the cargo remains in endosomes unless it escapes, and the cytosolic fraction is often only a few per cent; the same escape problem limits the delivery of oligonucleotides and proteins ([6.6.8](/6.6.8)). Strategies are to increase the hydrophobic surface, to cyclize, to use stapling, and to add endosomolytic motifs.

*Computational design.* The structure-prediction and generative methods of [7.6.15](/7.6.15) have turned the design of binders into a practical alternative to selection: miniature proteins of 50–100 residues that bind a given surface have been designed from the structure of the target alone, with a measurable fraction of the designs working directly, and the design of macrocyclic peptides that bind a target has been reported. Experimental selection and computational design are complementary: design gives an initial binder against a defined epitope without a library, and selection, in particular with mutagenesis libraries around the design, optimizes it. The chemical contribution remains the non-natural building blocks, the cyclization and the pharmacokinetic modifications of Sections 16.1 and 16.2, which a sequence-only method does not supply.

## Summary

- Peptides combine the selectivity of proteins with chemical accessibility, but suffer from proteolysis, renal clearance and poor permeability; each is addressed by a chemical change that leaves the binding epitope alone, as in semaglutide (Aib8 against DPP-4, a lipid chain for albumin binding).
- Backbone and side-chain modification (D-amino acids, N-methylation, $\alpha$-methylation), cyclization (Definition 16.2.1) and stapling (Definition 16.2.2) fix the conformation and protect the peptide; $\beta$-peptides, peptoids (Definition 16.2.4) and other peptidomimetics (Definition 16.2.3) change the backbone altogether.
- In vitro selection (Definition 16.3.1) from display libraries (Definition 16.3.2) replaces design by Darwinian enrichment: phage, yeast, ribosome and mRNA display link a peptide to its gene, with library sizes from $10^7$ to $10^{14}$; selection handles the whole library at once, whereas screening measures each member.
- mRNA display with a reprogrammed genetic code (RaPID) gives libraries of macrocycles with non-natural residues; SELEX gives aptamers (Definition 16.3.3), which are stabilized by modified nucleotides or made as L-RNA (Spiegelmers).
- Diversity is made by degenerate codons (NNK), error-prone PCR and DNA shuffling; a seven-residue peptide library can be covered completely, a ten-residue one only by in vitro platforms.
- Macrocycles, bicyclic peptides and designed miniproteins are the current frontier, and permeability to the cytosol remains the main unsolved problem.

## Questions

1. Why does the replacement of Ala8 of GLP-1 by Aib stop cleavage by DPP-4 but not impair receptor activation, whereas albumin binding by a fatty acid does not affect either? Describe the role of each modification.

   **Answer** DPP-4 cleaves after an N-terminal X–Ala dipeptide and needs to bind the peptide bond to the penultimate Ala in a specific conformation; the quaternary $\alpha$-carbon of Aib (two methyl groups) prevents that conformation and the nucleophilic attack, but the side chain is still small and the N-terminal region fits the receptor. The fatty acid, attached to a lysine far from the N-terminus, acts at the level of distribution: it binds albumin, so that the peptide is not filtered by the kidney and is less accessible to proteases. Aib thus extends the half-life from minutes to hours, and albumin binding from hours to days; neither changes the receptor epitope.

2. A library of seven random residues is encoded by NNK codons and displayed on phage, with $10^9$ transformants. How much of the peptide space is covered, and what would be the result for a library of ten residues?

   **Answer** Seven residues: $20^7 = 1.3\times10^9$ peptides but $32^7 = 3.4\times10^{10}$ DNA sequences, because NNK is degenerate (Leu, Ser and Arg have three codons, Ala, Gly, Pro, Thr and Val two). $10^9$ transformants sample about 3 % of the DNA sequences, and a peptide is present with probability $1 - \mathrm{e}^{-Mw}$, where $w$ is its share of the DNA pool, so that peptides rich in Leu, Ser and Arg are covered well and those made of single-codon residues poorly; averaged over all peptides the coverage is about one third. For ten residues, $20^{10} = 1.0\times10^{13}$ and $32^{10} = 1.1\times10^{15}$: $10^9$ transformants cover about $10^{-4}$ of the peptide space. Only mRNA or ribosome display ($10^{12}$–$10^{13}$ members) approaches that size, and the selected binders are improved by mutagenesis and further rounds.

3. Why does a selection of an aptamer by SELEX often fail to find the best binder in the pool even after many rounds, and how is the experiment adjusted?

   **Answer** At a fixed target concentration the enrichment of a sequence per round is limited by saturation, $T/(T + K_\mathrm{d})$, so that sequences with $K_\mathrm{d} \ll T$ are all retained with a probability close to 1 and are not distinguished; and because an abundant good binder out-multiplies a rare better one, the best sequence, which started at about one in $10^{14}$, can be lost by sampling. The remedies are to reduce the target concentration in later rounds so that $T \lesssim K_\mathrm{d}$ of the best binders, to lengthen the washing so that only slow-dissociating complexes remain, to add a competitor, to keep the pool large enough (at least $10^{12}$ molecules per round), to counter-select against the support and to introduce mutagenesis between rounds.

4. Describe how you would design a cell-permeable macrocycle to bind an intracellular protein using the methods of this chapter, and what controls would show that it reaches the cytosol.

   **Answer** Select by mRNA display with a reprogrammed code that includes N-methyl amino acids and a chloroacetyl-initiated thioether ring (RaPID), with counter-selections against the support and related proteins; then rank hits by affinity (surface plasmon resonance) and refine permeability by changing the number and the position of N-methyl groups, so that internal hydrogen bonds hide the polar amide groups. For permeability, measure the passive permeability in a parallel artificial membrane assay and test the cell-level effect. To show that the compound reaches the cytosol and not only endosomes, use a readout of target engagement that requires cytosolic access (a cellular thermal shift or a reporter whose signal depends on the target inside the cell), compare with an inactive stereoisomer or an N-methyl-free analog as a negative control, and use a chloroalkane-tagged version in a HaloTag-based cytosolic-access assay ([6.6.3](/6.6.3#sec-3.5.3)).
