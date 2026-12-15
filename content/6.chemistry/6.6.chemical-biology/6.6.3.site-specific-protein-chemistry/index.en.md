---
title: "Site-Specific Protein Chemistry: Ligation, Genetic Encoding and Enzymatic Tags"
description: Why a defined site of modification matters; protein chemical synthesis and ligation beyond native chemical ligation (thioester access, desulfurization, KAHA and Ser/Thr ligation, kinetic control); semisynthesis with inteins and enzymatic ligases; genetic code expansion with orthogonal synthetase–tRNA pairs; and enzymatic tags, self-labeling proteins and proximity labeling.
---

Chapter [6.6.2](/6.6.2) ended with a limitation: chemistry that targets a natural functional group labels every copy of that group, and a protein with twenty lysines labeled to one label per molecule is a mixture in which a third of the molecules are unlabeled (Example 2.1.1). For many questions this heterogeneity is acceptable. For others it destroys the experiment: a FRET measurement needs exactly one donor and one acceptor at known positions, a study of the effect of a phosphate needs the phosphate at one serine and nowhere else, and a therapeutic conjugate must have a fixed drug load. This chapter treats the three families of methods that give a protein that is modified at a chosen position: building it chemically from peptides, joining a chemically made piece to a recombinant protein, and making the cell insert the modification during synthesis or attach it afterwards by enzyme catalysis.

The proteins themselves (structure, folding, synthesis on the ribosome) are the subject of [7.1.5](/7.1.5) and [7.2.19](/7.2.19), and the basic chemistry of solid-phase peptide synthesis and native chemical ligation is in [6.5.33](/6.5.33#sec-33.7.6); here these are recalled only as far as needed. The chapter concentrates on what each route can and cannot install, and at what cost in effort and yield.

## 3.1. Why a Defined Site

Three routes lead to a site-specifically modified protein, and each has a characteristic range.

| Route | Principle | Size limit | What can be installed | Practical limit |
|---|---|---|---|---|
| Total chemical synthesis | Peptide segments are made by solid-phase synthesis and joined by ligation | About 100 to 300 residues in the best cases | Anything that can be made by synthesis: D-amino acids, modified backbone, glycans, any number of ncAAs | Effort and yield; folding of the product; milligram scale |
| Semisynthesis | A recombinant protein fragment is joined to a synthetic peptide | The protein can be large; the synthetic part is a peptide of up to about 50 residues | Modifications in the synthetic part (usually near a terminus) | The site must be near an end, or in an intein-accessible position |
| Genetic or enzymatic installation | The cell incorporates a non-canonical amino acid at an amber codon, or an enzyme modifies a recognition tag | No limit in principle | One or a few chosen positions; a limited set of modifications | Yield of the incorporated protein; the tag or amino acid must be tolerated |

The first two routes give the chemist complete control over the chemical nature of the modification but limited access to cells; the third works inside living cells and with proteins of any size but is limited in the chemistry it permits. They are complementary, and the best studies combine them, for example by encoding a ligation handle genetically and attaching a synthetic part to it.

## 3.2. Chemical Synthesis and Ligation

### 3.2.1. Reach and Limits of Synthesis

Solid-phase peptide synthesis gives reliable access to peptides of up to about 50 residues, because the fraction of full-length chains falls exponentially with length (the plot in [6.5.33](/6.5.33#sec-33.7.6)). Larger proteins are therefore assembled from segments joined by **native chemical ligation**, in which a peptide with a C-terminal thioester and a peptide with an N-terminal cysteine give a native amide bond at a Xaa–Cys junction ([6.5.33](/6.5.33#sec-33.7.7)). The design of a synthesis is then a retrosynthetic problem in segments: where to cut, how to make each piece, and how to join them in the right order. A well-designed cut lies at a junction that can be ligated, divides the target into segments that can be made with good purity and are soluble, and leaves no site-specific side reactions (aspartimide, oxidation of Met or Trp) in the pieces.

### 3.2.2. Making the Thioester and Controlling the Order

NCL needs a peptide thioester, and its preparation is the first practical problem, because the thioester does not survive the piperidine used to remove the Fmoc group. Several solutions have been developed.

- In Boc-based synthesis, the thioester can be built directly on a resin from which the peptide is cleaved with strong acid; this was the original route.
- In Fmoc-based synthesis, the peptide is made as a stable precursor and converted to the thioester at the end. In the peptide hydrazide method, the peptide is released from a hydrazine resin as a C-terminal hydrazide, oxidized by nitrite at low pH to the acyl azide, and then converted by thiolysis into the thioester; the hydrazide survives all of the Fmoc chemistry. Other precursors are 3,4-diaminobenzoyl (Dbz) linkers, which are cyclized after synthesis to an N-acylurea (Nbz) that is displaced by a thiol to give the thioester, and sulfonamide "safety-catch" linkers that are activated by alkylation.
- Recombinant proteins obtain a thioester biologically, from an intein (Section 3.3).

With peptide segments that each carry both an N-terminal cysteine and a C-terminal thioester, ligation proceeds in a controlled direction only if one of the two groups is masked or if the rates differ. Two strategies are used. In a C-to-N sequential strategy, the N-terminal Cys of the middle segment is protected as a thiazolidine (Thz) or with an acetamidomethyl group (Acm) while the segment is ligated through its C-terminal thioester to the next segment, and the protecting group is removed to unmask the next ligation site. In an N-to-C strategy, the middle segment carries a latent thioester (a hydrazide or Dbz) that is activated only after its N-terminal Cys has reacted. In kinetically controlled ligation, the segments are designed so that the aryl thioester of one reacts much faster than the alkyl thioester of the middle segment, so no polymerization occurs without a protecting group. Thiol additives (typically an aryl thiol such as 4-mercaptophenylacetic acid) catalyze the reaction by converting the alkyl thioester into the more reactive aryl thioester in situ.

### 3.2.3. Ligation at Residues Other than Cysteine

Cysteine accounts for only about 1 % of residues, so the number of possible ligation sites in a protein is small. Three developments widen the choice.

Desulfurization. After ligation, the thiol of the cysteine at the junction can be removed by radical desulfurization (initially with Raney nickel, and now more often by a phosphine-mediated radical chain reaction in water), which converts Cys into alanine, the most common residue. A thiol-bearing analogue of another amino acid ($\beta$-mercaptovaline, $\gamma$-mercaptolysine, $\beta$-mercaptophenylalanine and others) can likewise be ligated and desulfurized to give Val, Lys, Phe and so on. Native cysteines that must be kept are protected with Acm during the desulfurization. The effect is that almost any Xaa–Ala, Xaa–Val and similar junction becomes available for ligation.

Auxiliaries. A removable thiol-bearing group attached to the N-terminal nitrogen of a peptide imitates the cysteine in the S-to-N shift and is cleaved after ligation, which gives a traceless product. It works best at glycine junctions, since larger residues make the shift slow.

Ligations without a thiol. In the $\alpha$-ketoacid–hydroxylamine (KAHA) ligation, a peptide with a C-terminal $\alpha$-ketoacid reacts with a peptide bearing an N-terminal hydroxylamine, with loss of carbon dioxide, to give an amide; with the cyclic hydroxylamine 5-oxaproline the junction is first an ester, which rearranges by O-to-N acyl shift to a homoserine amide. No cysteine is needed, and the reaction is chemoselective in water, but the junction residue is not always native. In serine/threonine ligation, a peptide with a C-terminal salicylaldehyde ester reacts with a peptide whose N-terminus is Ser or Thr, forms an N,O-benzylidene acetal and is converted to the native peptide by acidolysis; Ser and Thr are far more abundant than Cys.

### 3.2.4. Chemical Synthesis in Practice: Homogeneous Glycoproteins and Mirror-Image Proteins

Chemical synthesis is the only route that gives a glycoprotein carrying a defined glycan. A cell makes erythropoietin (166 residues) as a mixture of dozens of glycoforms, whose composition affects its half-life, and a recombinant source cannot control it. In 2003, Kent and coworkers prepared a homogeneous synthetic erythropoiesis protein in which a polymer replaced the glycans; in 2013 Danishefsky and coworkers completed a synthesis of the glycosylated protein by joining glycopeptide and peptide segments by ligation and desulfurization. Both projects were motivated by the same chemical point: the glycoform could be specified rather than suffered.

A second capability of total synthesis is the use of D-amino acids. The D-enantiomer of a protein folds into the mirror image of the natural structure and has the same physical properties but reverses its interactions with chiral partners. The synthetic D-enantiomer of HIV-1 protease cleaved only D-peptide substrates (Kent, 1992), a proof of the symmetry of the folding and catalytic mechanism; D-proteins are also immune to proteases and are used in mirror-image screening, in which a library of natural L-peptides or phage-displayed proteins is screened against a synthetic D-protein target and the hits are re-synthesized as D-versions that bind the natural L-target ([6.6.16](/6.6.16)).

## 3.3. Semisynthesis and Enzymatic Ligation

### 3.3.1. Inteins and Expressed Protein Ligation

Recombinant expression makes proteins of any size but with only the 20 amino acids. Semisynthesis combines it with chemistry: a recombinant protein is joined to a chemically made peptide. The key reagent is the intein.

**Definition 3.3.1 (Intein)** An intein is a protein segment that excises itself from a precursor protein and joins the flanking sequences (the exteins) by a peptide bond, a process called protein splicing.

Splicing proceeds through a chain of acyl-transfer steps catalyzed by the intein. The first step, in many inteins, is an N-to-S acyl shift: the thiol of the cysteine (or the hydroxyl of a serine) at the first position of the intein attacks the carbonyl of the preceding peptide bond and exchanges the amide for a thioester. Subsequent steps (transesterification to the first residue of the C-terminal extein and cyclization of the terminal asparagine of the intein) complete the splicing. The first step is the reverse of the final step of native chemical ligation, and the same five-membered cyclic intermediate connects the two.

![The acyl shift in inteins and in native chemical ligation. The amide of an N-acyl cysteine (left) and the thioester (right) interconvert through a five-membered cyclic tetrahedral intermediate (centre). The thioester formation at the intein runs from left to right (N to S); in native chemical ligation the final step runs from right to left (S to N), irreversibly, because an amide is far more stable than a thioester.](./plots/acyl-shift.py)

At an intein, the shift towards the thioester is made possible by the strain imposed by the folded protein, which uses the binding energy of the fold to push an unfavorable equilibrium. In the laboratory the intein is engineered so that splicing stops after the first step.

**Definition 3.3.2 (Expressed protein ligation)** Expressed protein ligation (EPL) is the semisynthesis in which a protein fused to an engineered intein is converted into a C-terminal thioester by thiolysis of the intein, and the thioester is ligated with a synthetic peptide carrying an N-terminal cysteine by native chemical ligation.

In practice, the target protein is expressed as a fusion with the intein (and an affinity domain, for purification on a resin); the intein forms the thioester, and added thiol (an alkyl or aryl thiol such as sodium 2-mercaptoethanesulfonate) cleaves it from the resin to give the protein $\alpha$-thioester; this reacts with the Cys-peptide.

```mermaid
flowchart LR
  A["Protein–intein–affinity domain\n(recombinant, on resin)"] -->|"N to S shift\nthioester on resin"| B["Protein–thioester\n(on intein)"]
  B -->|"thiolysis with\nexogenous thiol"| C["Protein α-thioester\n(released)"]
  P["Synthetic peptide\nwith N-terminal Cys\nand modification"] --> D
  C --> D["Native chemical\nligation"]
  D --> E["Semisynthetic protein\nwith modification at C-terminus"]
```

The mirror strategy builds a protein with an N-terminal cysteine from the recombinant side: an N-terminal Cys is exposed by cleavage with a protease that tolerates Cys at the position after the scissile bond (for example TEV protease), or in some proteins by the removal of the initiator methionine, and ligation with a synthetic thioester peptide then modifies the N-terminus. A three-piece (double) ligation puts the synthetic peptide in the middle. EPL has been used to install phosphoserine, acetyllysine, methylated lysine and ubiquitin chains at defined positions of proteins ([6.6.10](/6.6.10), [6.6.12](/6.6.12), [6.6.13](/6.6.13)), to insert fluorophores and spin labels near a terminus, and to prepare cyclic proteins.

Split inteins, in which the two halves of the intein are on separate polypeptides that find each other and splice, extend the idea. The fast-splicing split inteins join two expressed protein halves in a cell or on a surface (protein trans-splicing) and are used to restore a protein from fragments, to join the two halves of a large protein that exceeds the capacity of a delivery vector, and, with one half made synthetically, to attach a modified peptide.

### 3.3.2. Ligases and Transpeptidases

Enzymes that cleave and rejoin peptide bonds can serve as ligation catalysts if the equilibrium is shifted. The best-known example is **sortase** A from *Staphylococcus aureus*, which recognizes the motif LPXTG, cuts between Thr and Gly with its cysteine to form a thioacyl-enzyme intermediate, and transfers the acyl group to the amino group of an oligoglycine nucleophile. A protein with a C-terminal LPXTG motif can thereby be ligated to any molecule that carries an N-terminal glycine stretch (a peptide, a fluorophore, a lipid, another protein), and the reverse, N-terminal modification, is possible if the protein carries glycines at the N-terminus. The method is also used to close linear proteins into rings and to attach drugs to antibodies. The reaction is reversible, since the released glycine competes as a nucleophile; it is driven by an excess of the nucleophile, by depsipeptide substrates whose leaving group cannot attack back, or by engineered sortases with higher activity.

Other ligases have complementary properties. Subtiligase, an engineered subtilisin that works with a peptide ester as the acyl donor, joins peptides in water and was used to tag the free N-termini of cellular proteins with a biotinylated ester for N-terminomics. Plant asparaginyl endopeptidases such as butelase-1 recognize a short Asn/Asp–His–Val motif and are among the fastest known peptide ligases, which suits macrocyclization and labeling at low concentration.

## 3.4. Genetic Code Expansion

### 3.4.1. The Principle

The cell reads codons with aminoacyl-tRNAs that are made by 20 aminoacyl-tRNA synthetases, each of which pairs a tRNA with its amino acid with high accuracy ([7.2.19](/7.2.19)). To add a 21st amino acid, the cell needs a new codon, a new tRNA that reads it and a new synthetase that attaches the new amino acid to that tRNA and to no other.

**Definition 3.4.1 (Genetic code expansion)** Genetic code expansion is the engineering of a cell so that a non-canonical amino acid (ncAA) is incorporated, at a position specified by a reassigned codon, during ribosomal protein synthesis.

The reassigned codon is most often the amber stop codon UAG, which is the rarest in many genomes. The machinery consists of two parts that must not interfere with the host.

**Definition 3.4.2 (Orthogonal aminoacyl-tRNA synthetase)** An orthogonal aminoacyl-tRNA synthetase/tRNA pair is a synthetase and a tRNA that function together but do not cross-react with any host synthetase or tRNA: the orthogonal tRNA is not aminoacylated by host synthetases, and the orthogonal synthetase does not aminoacylate host tRNAs and does not charge any canonical amino acid.

Such pairs are taken from another domain of life, because the identity elements by which a synthetase recognizes its tRNA differ between archaea, bacteria and eukaryotes. The pair derived from tyrosyl-tRNA synthetase of the archaeon *Methanocaldococcus jannaschii* with its tRNA works in *Escherichia coli*; the pyrrolysyl-tRNA synthetase and tRNA$^{\mathrm{Pyl}}$ of methanogenic archaea, whose natural function is to read UAG as the 22nd amino acid pyrrolysine, are orthogonal in bacteria, yeast, mammalian cells and animals, and their tolerance for a variety of substrates makes them the dominant platform. The tRNA is mutated so that its anticodon reads UAG (tRNA$_{\mathrm{CUA}}$).

```mermaid
flowchart LR
  N["non-canonical amino acid\n(supplied in the medium)"] --> S["orthogonal synthetase"]
  S -->|"charges"| T["orthogonal tRNA with CUA anticodon"]
  T --> R["ribosome reads the UAG codon\nin the mRNA"]
  R --> P["full-length protein\nwith the ncAA at that position"]
  F["release factor 1"] -.->|"competes: terminates\nat UAG"| R
```

### 3.4.2. Evolving a Synthetase

The synthetase has to be changed so that it accepts the ncAA and rejects the 20 canonical amino acids. This is done by directed evolution in the cell: the residues of the amino acid binding pocket are randomized to give a library of synthetase variants, which is passed through alternating selections. In a positive selection, cells survive only if the synthetase charges some amino acid (canonical or not) onto the suppressor tRNA, because a UAG codon placed in an antibiotic resistance gene is then read through. In a negative selection, grown without the ncAA, the cells die if the synthetase charges any canonical amino acid, because the UAG codon in a toxin gene is then read through. The survivors of both selections use the ncAA only. For the pyrrolysyl system the pocket is already permissive, and a modest number of mutations changes its specificity.

### 3.4.3. What Can Be Installed

More than a hundred ncAAs have been incorporated.

```smiles
N[C@@H](Cc1ccc(cc1)C(=O)c1ccccc1)C(=O)O 1
N[C@@H](Cc1ccc(cc1)N=[N+]=[N-])C(=O)O 2
N[C@@H](CCCCNC(=O)OCC#C)C(=O)O 3
N[C@@H](CCCCNC(C)=O)C(=O)O 4
```

(Structures 1 to 4: p-benzoylphenylalanine, p-azidophenylalanine, a propargyl carbamate of lysine and acetyllysine.)

The following examples show the principle of choosing one.

- Photocrosslinkers. p-Benzoylphenylalanine (Bpa, structure 1) is excited at about 350 to 365 nm to a triplet diradical that abstracts a hydrogen from a nearby C–H bond and forms a C–C bond; p-azidophenylalanine (AzF, structure 2) gives a nitrene on photolysis, and diazirine-bearing lysines serve the same purpose. Placed at a chosen position of a protein, they capture the binding partners that lie within the reach of the group, and map interfaces residue by residue ([6.6.5](/6.6.5)). AzF also serves as an azide handle for the click reactions of [6.6.2](/6.6.2), but it is partly reduced to the aniline in cells.
- Bioorthogonal handles. Lysine derivatives with an alkyne (propargyloxycarbonyl-lysine, structure 3), an azide, a strained cyclooctyne or trans-cyclooctene are incorporated by pyrrolysyl systems, and are labeled in the cell at a single site by SPAAC or tetrazine ligation. This is a more precise route than a metabolic precursor (Section 2.4), because a single site rather than a class of molecules carries the label. The propargyl carbamate also serves as a palladium-cleavable cage (Section 2.5): a lysine that is essential for activity is installed in the protected form and released on demand.
- Post-translational modifications. Acetyllysine (structure 4), methylated lysines, phosphoserine, sulfotyrosine and other modified residues can be incorporated, so that a protein carries the modification at the chosen site in a cell, without the need for the writer enzyme. For phosphoserine, the problem is that the phosphate group is charged and is hydrolyzed in cells, so the synthetase and the elongation factor had to be engineered to handle it. Such proteins let one ask what a single modification does, without the heterogeneity of enzymatic modification ([6.6.10](/6.6.10), [6.6.13](/6.6.13)).
- Photocaged amino acids. Residues whose side chain carries an o-nitrobenzyl group are inactive until light removes the group, and give optical control over the activity of an enzyme or a signaling protein ([6.6.8](/6.6.8)).
- Spectroscopic probes. Small fluorescent amino acids, which are much smaller than a fluorescent protein, and amino acids with an $^{19}\mathrm{F}$ or other NMR-active group or with an infrared-active nitrile or azide report on the environment of a single residue ([6.4.12](/6.4.12)).

### 3.4.4. Yield and Limits

Incorporation competes with termination: at a UAG codon the ribosome binds either the suppressor tRNA charged with the ncAA, or release factor 1, which terminates translation and releases a truncated protein. If the suppression efficiency at a single site is $s$, and the sites behave independently, a protein with $n$ amber codons is produced in full length with efficiency about $s^{n}$.

**Example 3.4.1** With $s = 0.3$, which is typical of an unoptimized system, a protein with one amber site is full length in about 30 % of the translation events, but one with two sites in 9 % and one with three in 2.7 %. The loss is made worse by the fact that the truncated products are often toxic or must be removed. Doubly modified proteins (for example a FRET pair) therefore require a more efficient system.

:::

Several strategies raise the efficiency: deletion of release factor 1, which is possible in an engineered strain in which all UAG codons of the genome were first replaced by the synonymous UAA, so that the codon is free for the ncAA; engineered elongation factors and ribosomes; and more efficient tRNA and synthetase expression. Each additional demand reduces the margin: the ncAA must be supplied at millimolar concentration in the medium (the cell membrane limits uptake), the synthetase and tRNA must be expressed, and the product must be checked by mass spectrometry for misincorporation of canonical amino acids at the amber site. Incorporation also depends on the sequence context of the codon.

The codon space is expanded further in two ways. Quadruplet codons, read by tRNAs with a four-base anticodon and by ribosomes engineered to translate them (orthogonal ribosomes), provide a number of additional blank codons that can be used simultaneously with the amber codon to encode two different ncAAs. Unnatural base pairs go one step further: a hydrophobic pair (dNaM–d5SICS) that is replicated by cellular polymerases was kept in a bacterium that stored the six-letter information in a plasmid and, in a later study, used it to produce a protein with an ncAA, and the "hachimoji" system of eight letters shows that even the Watson–Crick structure can be extended in vitro. These developments are at the boundary of what is practical, and routine work uses the amber codon.

## 3.5. Enzymatic Tags and Self-Labeling Proteins

Genetic code expansion places the label at a residue. A second approach attaches the label to a short sequence or a protein domain fused to the protein of interest, and uses a reaction that is selective for that tag. The tag is usually larger than an ncAA but far smaller or more flexible than a fluorescent protein. For comparison, the **green fluorescent protein** is a barrel of 238 residues and about 27 kDa ([6.4.10](/6.4.10#sec-10.5)); it is genetically encoded and needs no reagent, but its size can perturb the fused protein, and it cannot label glycans, lipids or nucleic acids.

### 3.5.1. A Small Peptide Tag with a Small-Molecule Ligand

The first generation of such tags used the ability of arsenic(III) to bind pairs of thiols. The reagents FlAsH and ReAsH are biarsenical derivatives of fluorescein and resorufin, supplied as the ethanedithiol complexes. They are nonfluorescent, and become fluorescent when the two arsenic atoms bind a tetracysteine motif, Cys-Cys-Pro-Gly-Cys-Cys, in which the proline and glycine turn arranges the four thiols. The tag has only six residues, the dye is fluorogenic, and the label forms in minutes in living cells. The disadvantages are the toxicity of arsenic, the background binding to cysteine-rich cellular proteins (which is minimized by excess dithiol, long washing and optimized sequences such as FLNCCPGCCMEP), and the reducing conditions that the tag needs. FlAsH was an early landmark of labeling in living cells with a small-molecule/peptide-tag pair.

### 3.5.2. Tags Modified by an Enzyme

Enzymes with narrow sequence specificity can attach a probe to a short tag, and the probe can be an unnatural substrate that carries a reporter. The catalytic action ensures that one tag gives one label.

| Enzyme | Tag recognized | What the enzyme attaches | Use |
|---|---|---|---|
| Biotin ligase (BirA) | A 15-residue acceptor peptide with one lysine | Biotin, or a ketone analogue of biotin that is labeled by a hydrazine probe | Biotinylation of a defined site; cell-surface labeling |
| Lipoic acid ligase (LplA) | A 13-residue acceptor peptide | Lipoic acid or engineered analogues with an azide, alkyne or fluorophore | Site-specific labeling; with engineered enzymes (PRIME), labeling of interacting proteins |
| Formylglycine-generating enzyme | The motif CxPxR | Oxidizes the Cys to formylglycine, an aldehyde | An aldehyde handle for oxime or hydrazine ligation without a reagent; used for conjugates of defined drug load |
| Farnesyltransferase | The C-terminal CaaX box | A farnesyl group, or an analogue with an azide or alkyne | Labeling of C-terminal CaaX tags |
| Transglutaminase | A glutamine in an exposed peptide | A primary amine donor with a probe | Labeling and antibody conjugation |
| Sortase | LPXTG | An oligoglycine nucleophile with a probe | Section 3.3.2 |

Each system has a trade-off. The enzymes are specific and their reactions are in water at pH 7 and room temperature, but they need to be added to the cell or expressed in it, and their rate is often modest. The formylglycine tag deserves a note, because the enzyme installs the handle inside the cell during expression (the cell converts the cysteine of the tag as the protein is made), so that no ncAA and no reagent is added, and a bioorthogonal aldehyde is available for the carbonyl chemistry of Section 2.3.5.

```smiles
ClCCCCCCOCCOCCNC(C)=O 5
Nc1nc2[nH]cnc2c(OCc2ccccc2)n1 6
Nc1ccnc(OCc2ccccc2)n1 7
COc1cc(Cc2cnc(N)nc2N)cc(OC)c1OC 8
```

(Structures 5 to 8: the chloroalkane ligand fragment of HaloTag, O$^6$-benzylguanine (SNAP-tag), O$^2$-benzylcytosine (CLIP-tag) and trimethoprim (TMP-tag), each shown without the attached dye.)

### 3.5.3. Self-Labeling Protein Tags

**Definition 3.5.1 (Self-labeling protein tag)** A self-labeling protein tag is a protein domain, fused to the protein of interest, that reacts covalently and selectively with a small-molecule ligand and thereby attaches to itself a label carried by that ligand.

Two principles are in use, both converting an enzyme into a reagent-binding domain.

In the SNAP-tag, the human DNA repair protein $O^6$-alkylguanine-DNA alkyltransferase, which removes alkyl groups from guanine by transferring them irreversibly to its own cysteine, was engineered to react with $O^6$-benzylguanine derivatives (structure 6): the benzyl group, with a label attached at the para position, is transferred to the active-site cysteine, and the guanine leaves. A mutant with different specificity (CLIP-tag) reacts with $O^2$-benzylcytosines (structure 7), so two proteins can be labeled in the same cell with two colors. The tag has about 20 kDa and the ligands are cell permeable.

In the HaloTag, a bacterial haloalkane dehalogenase was engineered to stop at an intermediate of its natural reaction. The dehalogenase attacks a primary alkyl chloride with an aspartate carboxylate by an $\mathrm{S_N2}$ displacement and then hydrolyzes the resulting ester with a histidine-activated water. A mutation of the histidine blocks the hydrolysis, so that the alkyl ester stays covalently attached. Ligands are therefore chloroalkanes with a polyethylene glycol linker (structure 5) attached to a dye. HaloTag labels faster than SNAP-tag for most dyes, with apparent rate constants that are of the order of $10^{4}$ to above $10^{6}\,\mathrm{L\,mol^{-1}\,s^{-1}}$ depending on the dye, and has become the standard for single-molecule imaging. A modern refinement is the use of fluorogenic rhodamine dyes that exist in equilibrium between a dark closed lactone and a bright open zwitterion: binding to the protein pocket shifts the equilibrium to the open form and turns on the fluorescence ([6.6.6](/6.6.6)).

A different strategy uses affinity instead of an enzymatic step. *E. coli* dihydrofolate reductase binds the antibiotic trimethoprim (structure 8) with a dissociation constant of about 1 nmol L$^{-1}$, whereas the mammalian enzyme binds it a thousand-fold or more weaker (micromolar). A fusion of the bacterial enzyme is therefore labeled specifically in mammalian cells by trimethoprim derivatives, and covalent versions have been made in which a reactive group on the ligand reacts with a nearby engineered nucleophile of the protein once it is bound (proximity-induced reaction). The common feature of all these tags, and the reason for the efficiency of the second step, is that binding places the reagent next to the reactive group of the tag, which raises the effective concentration enormously.

### 3.5.4. Proximity Labeling

The enzymes of this section label a tag that has been chosen by the experimenter. If a labeling enzyme is fused to a bait protein and generates a short-lived reactive species, the species labels whatever lies within a short distance, and the identity of the labeled neighbors reports on the environment of the bait in the living cell: its interaction partners, the composition of an organelle, the proteins at a membrane contact site. This approach is called **proximity labeling**.

The chemistry decides the radius. The reactive species diffuses from the enzyme and is consumed by reactions with water, buffer components and proteins; the distance it covers scales as $\sqrt{D\tau}$, with $D$ the diffusion coefficient and $\tau$ the effective lifetime. Three families differ mainly in this lifetime.

- Biotin ligases: the promiscuous BirA mutant of BioID releases the activated biotinoyl-5'-adenylate before it is attached to a substrate, and the reactive mixed anhydride acylates lysine residues of neighbors. It is long-lived and labels slowly (many hours), which makes it suitable for a stable complex but poor for fast processes. TurboID, the product of directed evolution in yeast, is an order of magnitude or more faster and labels in minutes, at the cost of background labeling and the need to control the biotin supply.
- Peroxidases: the engineered ascorbate peroxidase APEX oxidizes biotin-phenol with hydrogen peroxide to a phenoxyl radical, which reacts with tyrosine and other electron-rich side chains within a short distance, in a labeling pulse of about a minute. This temporal resolution allows the study of fast processes such as signaling and receptor trafficking, but hydrogen peroxide is toxic and the reagents do not enter all cell types easily.
- Photocatalytic systems: an iridium or organic photocatalyst coupled to an antibody or bait converts a diazirine-biotin reagent into a carbene by energy transfer when irradiated with blue light. The carbene has a lifetime of nanoseconds, labels only the closest molecules and is switched with light.

![Schematic of proximity labeling. A bait protein (blue) carries the enzyme or catalyst; the labeling radius is governed by the lifetime of the reactive species. Radii are drawn to show the ordering and are not to scale.](./plots/proximity-radius.py)

The measurement is a profile, not a list of binding partners: the labeled proteins are those that lie near the bait, directly or not, and are identified by streptavidin enrichment and mass spectrometry ([6.6.5](/6.6.5)). Controls are essential: bait-free enzyme to find the background, and a spatial reference. Which proteins are real neighbors is decided by comparing the enrichment with the controls statistically, not by the presence of a protein in the list.

## Summary

- Random labeling gives a mixture (Example 2.1.1); defined sites come from three routes, which differ in what they can install and in the size of the protein: total synthesis and ligation, semisynthesis, and cellular installation by genetic encoding or enzymes.
- Chemical protein synthesis joins peptide segments by native chemical ligation; the practical points are access to thioesters (hydrazide, Dbz, intein), control of the order (Thz and Acm protection, kinetic control), and extension to non-cysteine junctions (desulfurization, auxiliaries, KAHA, Ser/Thr ligation). Its unique products are homogeneous glycoproteins and D-proteins.
- An intein (Definition 3.3.1) uses the N-to-S acyl shift that native chemical ligation uses in reverse; expressed protein ligation (Definition 3.3.2) attaches synthetic peptides to termini of recombinant proteins. Sortase, subtiligase and butelase are enzymatic alternatives.
- Genetic code expansion (Definition 3.4.1, with the orthogonal pair of Definition 3.4.2) reassigns the amber codon to an ncAA by an orthogonal synthetase–tRNA pair evolved by positive and negative selection. It installs photocrosslinkers, handles, photocages and real modifications at chosen positions of proteins in living cells; the yield falls as $s^{n}$ for $n$ sites (Example 3.4.1).
- Enzyme-modified peptide tags (BirA, LplA, FGE, FTase, transglutaminase) and self-labeling proteins (Definition 3.5.1: SNAP, CLIP, Halo, TMP-tag) attach labels with the selectivity of an enzyme or an affinity interaction; proximity labeling turns a labeling enzyme into a reporter of the neighborhood of a bait, with a radius set by the lifetime of the reactive species.

## Questions

1. A 120-residue protein contains Ala at positions 30, 60 and 90 and a single cysteine at position 95 that must remain free. Outline a strategy that makes it by chemical synthesis in three segments of about 40 residues, and explain what each step achieves.

   **Answer** Use alanine ligation sites. Make segment 1 (1–29) as a C-terminal thioester, segment 2 (30–59) with an N-terminal Cys in place of Ala30 and a C-terminal thioester, and segment 3 (60–120) with an N-terminal Cys in place of Ala60. Mask the N-terminal Cys of segment 2 as a thiazolidine (Thz), so that segment 2 cannot cyclize or polymerize through its own thioester. Ligate the thioester of segment 2 to segment 3 first (C-to-N direction), unmask the Cys with methoxyamine at mildly acidic pH, and ligate the product to the thioester of segment 1. The native Cys95 is protected as Acm in segment 3 throughout. After assembly, radical desulfurization converts the two ligation-site cysteines to alanines, and the Acm group, which resists the desulfurization, is removed last to give the free Cys95. Positions 30 and 60 were chosen because Ala is common and the Cys-to-Ala conversion restores the native sequence.

2. A protein needs a photocrosslinker at one position of its binding surface and must be studied in living mammalian cells. Which route do you use, and which three controls establish that the crosslinks come from the ncAA?

   **Answer** Genetic code expansion with an orthogonal pyrrolysyl synthetase/tRNA pair that is specific for Bpa (or a diazirine-lysine), amber codon at the chosen position, because chemical synthesis and semisynthesis cannot work in the cell. Controls: (a) cells grown without the ncAA, which should yield truncated protein and no crosslinked product; (b) cells with the ncAA but without UV, to show that crosslinking needs light; (c) a protein with the amber codon at a position far from the interface, or a mutated interface, to show that the pattern of crosslinks depends on the position. Mass spectrometry must also confirm that the ncAA, and not a canonical amino acid, is present at the site.

3. The labeling of a cell-surface protein with a SNAP-tag and with HaloTag differ in how the label is transferred. Describe the difference and state why the HaloTag reaction needs no cofactor and is not catalytic.

   **Answer** In SNAP-tag the substituted benzyl group of $O^6$-benzylguanine is transferred to the active-site cysteine of the alkyltransferase (an $\mathrm{S_N2}$ reaction at the benzylic carbon), and the guanine is the leaving group; the dye is on the benzyl group and so stays on the protein. In HaloTag, the dye is attached to a chloroalkane that is attacked by an aspartate of the dehalogenase to give a covalent alkyl ester, which remains because the histidine required for its hydrolysis is mutated. Neither reaction needs a cofactor because each is a single covalent transfer to a residue of the tag. Neither is catalytic in the ligand: the tag is consumed stoichiometrically (it is a "suicide" reaction), and each tag carries one label, which is what makes the stoichiometry well defined.

4. (Open question) Compare BioID/TurboID and APEX for mapping the proteins at the mitochondrial outer membrane of a cell in the 10 min after a drug is added.

   **Answer** Sketch: TurboID is fast enough for labeling in minutes but has a long-lived reactive species and background labeling before and after the pulse, since biotin availability controls the labeling window and there is some activity without added biotin; APEX gives a labeling pulse of about 1 min (set by the addition and removal of hydrogen peroxide) and a short-lived radical, so it better resolves the response to the drug, but peroxide is toxic and the biotin-phenol must penetrate the cell. For a 10 min response, APEX is better matched to the time scale; BioID with its multi-hour labeling is not suitable. Both need a bait-free control and a comparison with and without the drug, quantified by isotope or tandem-mass-tag labels ([6.6.5](/6.6.5)).
