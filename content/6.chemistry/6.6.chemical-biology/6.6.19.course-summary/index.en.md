---
title: "Course Summary: Four Questions and Four Toolkits"
description: How the chapters of chemical biology answer the four questions of life science (existence, function, mechanism, regulation), the design principles and reactions they share, the limits common to all chemical tools, and where the field is going.
---

Chapter [6.6.1](/6.6.1) began with four questions that research on living matter asks of its molecules, and promised that each part of the course would supply the chemistry for one of them. This chapter collects the result. It does not introduce new techniques or new definitions; it reads the preceding eighteen chapters across, asking which question each technique answers, which chemical ideas keep returning, where every method fails in the same way, and what the field is likely to need next.

## 19.1. Four Questions and Four Toolkits

### 19.1.1. The Map

The four parts of the course are not four lists of techniques but four ways of getting an answer, each with its own kind of evidence. Existence is answered by measurements that must identify and count molecules, function by perturbations whose effect is read as a phenotype, mechanism by building a defined molecule and watching what that exact change does, regulation by active molecules whose design is itself the answer.

```mermaid
flowchart LR
  Q1["Existence\nwhat is there?"] --> T1["Chemical analysis\nreagents that turn identity\ninto a signal"]
  Q2["Function\nwhat does it do?"] --> T2["Genetic control\nperturbation by compound,\nguide, light"]
  Q3["Mechanism\nhow does it work?"] --> T3["Chemical reconstruction\ndefined modified molecules\nand their enzymes"]
  Q4["Regulation\ncan we control it?"] --> T4["Active molecules\nselected or designed\nbinders"]
  L["Labeling toolbox\n6.6.2, 6.6.3"] --> T1
  L --> T3
  T1 -->|"targets and states"| T2
  T3 -->|"validated switches"| T4
  T2 -->|"targets worth drugging"| T4
```

### 19.1.2. From Question to Technique

| Question | Technique | Chemistry that makes it work | Readout | Chapter |
|---|---|---|---|---|
| Existence | Sequencing | Reversible terminators removed by the Staudinger reduction; barcodes built by split-and-pool synthesis | Fluorescence per cycle, or current | [6.6.4](/6.6.4#sec-4.2) |
| Existence | Structure of RNA | Acylation of 2′-OH (SHAPE) and methylation of unpaired bases, recoded as mutations | Mutation profile of reads | [6.6.4](/6.6.4#sec-4.5) |
| Existence | Quantitative proteomics | Isobaric tags on amines; cross-linkers; cleavable enrichment handles | Reporter ions; linked peptides | [6.6.5](/6.6.5#sec-5.2) |
| Existence | Activity and reactivity of proteins | Mechanism-based warheads and photoaffinity probes; thermal stabilization | Enriched peptides, competition ratios | [6.6.5](/6.6.5#sec-5.5) |
| Existence | Imaging | Push–pull fluorophores, spirocyclization, paramagnetic chelates, $^{18}\mathrm{F}$ by displacement | Photons, relaxivity, decay events | [6.6.6](/6.6.6#sec-6.3) |
| Function | Chemical genetics | Compound replaces mutation; bump-and-hole pairs; induced dimerization | Phenotype, resistance mutation | [6.6.7](/6.6.7#sec-7.1) |
| Function | CRISPR and optical control | Modified guide RNAs, lipid nanoparticles, photocages, azobenzene ligands | Editing outcome, light-dependent activity | [6.6.8](/6.6.8#sec-8.3) |
| Function | Epigenetic marks | Covalent trapping of DNMTs, bisulfite and enzymatic conversion, antisense chemistry | Converted bases in reads | [6.6.9](/6.6.9#sec-9.3) |
| Mechanism | Phosphorylation | Phosphoryl transfer from ATP, phosphomimetics, ATP analogs for substrate tagging | Enriched phosphopeptides | [6.6.10](/6.6.10#sec-10.4) |
| Mechanism | Glycosylation | Glycosyl donors, glycosynthases, metabolic reporters | Released glycans by MS, arrays | [6.6.11](/6.6.11#sec-11.3) |
| Mechanism | Ubiquitination | Thioester probes, activity-based ubiquitin probes, defined chains | Gel shifts, GlyGly remnant | [6.6.12](/6.6.12#sec-12.2) |
| Mechanism | Histone marks | Writer and eraser mechanisms, SAM and acyl-CoA analogs, semisynthetic histones | Activity on defined nucleosomes | [6.6.13](/6.6.13#sec-13.4) |
| Regulation | Libraries and natural products | Split-and-pool, DNA encoding, diversity-oriented synthesis, biosynthesis | Hits from screens | [6.6.14](/6.6.14#sec-14.2) |
| Regulation | Small molecules | Fragments, covalent warheads, hot-spot mimics | $K_\mathrm{d}$, residence time, selectivity | [6.6.15](/6.6.15#sec-15.2) |
| Regulation | Peptides | Cyclization, stapling, display and selection | Enrichment from display | [6.6.16](/6.6.16#sec-16.3) |
| Regulation | Antibodies and conjugates | Site-selective conjugation, self-immolative linkers | Drug-to-antibody ratio | [6.6.17](/6.6.17#sec-17.4) |
| Regulation | Enzymes and cells | Directed evolution, genetic circuits | Fitness in a screen | [6.6.18](/6.6.18#sec-18.2) |

The table is deliberately about chemistry rather than biology: a technique is listed by the reaction or molecular design that gives it its selectivity, because that is what transfers from one question to the next. The labeling toolbox ([6.6.2](/6.6.2), [6.6.3](/6.6.3)) is in none of the rows because it is in all of them: handles installed by metabolism, by genetic code expansion or by enzymes serve imaging, enrichment, sequencing and modification studies alike.

The boundaries between the rows are porous in practice. Chemical genetics is a perturbation but is also how targets are identified for the small molecules of [6.6.15](/6.6.15); a covalent kinase inhibitor ([6.6.10](/6.6.10#sec-10.5)) is a mechanistic tool and a drug; ubiquitin probes ([6.6.12](/6.6.12#sec-12.2)) belong to mechanism but are used with the proteomics of [6.6.5](/6.6.5#sec-5.6). The map orders ideas; it does not partition experiments.

## 19.2. The Chemistry That Recurs

### 19.2.1. Design Principles

Four demands set by the cell, stated in [Section 1.4](/6.6.1#sec-1.4), decide whether a reaction or molecule works. Each has a characteristic form in the later chapters.

| Principle | What it asks | Where it decided the design |
|---|---|---|
| Selectivity | One group, one site, one protein among thousands | Acylation by NHS esters competes with hydrolysis ([6.6.2](/6.6.2#sec-2.1)); a covalent kinase inhibitor reaches a nonconserved cysteine ([6.6.10](/6.6.10#sec-10.5)); cross-linkers give only upper bounds on distance ([6.6.5](/6.6.5#sec-5.3)); a transcription-factor mimic reads only 6–7 base pairs ([6.6.9](/6.6.9#sec-9.5)) |
| Orthogonality | Never meet the native chemistry, and add a channel the cell lacks | Bioorthogonal reporters ([6.6.2](/6.6.2#sec-2.3)); orthogonal synthetase–tRNA pairs ([6.6.3](/6.6.3#sec-3.4)); bump-and-hole kinases ([6.6.7](/6.6.7#sec-7.4)); DREADDs ([6.6.8](/6.6.8#sec-8.4)) |
| Rate against concentration | Finish within the experiment at the concentration the cell tolerates | Formula 1.4.1 sets the tetrazine ligation against the Staudinger ligation; $k_\mathrm{inact}/K_\mathrm{I}$ replaces $\mathrm{IC}_{50}$ for covalent compounds ([6.6.5](/6.6.5#sec-5.6)); residence time distinguishes equal affinities ([6.6.15](/6.6.15#sec-15.1)) |
| Readout | Turn a molecular event into a number above background | Mass tags, barcodes, fluorogenicity, conversion of a mark into a base change, selection by enrichment |

Two refinements recur. The first is that selectivity is almost always bought in two steps: a reversible recognition event (binding of a ligand, hybridization of a guide, fit of a warhead in a pocket) followed by an irreversible or slow chemical step, so that selectivity multiplies and potency comes from the second. Covalent drugs, activity-based probes, affinity labels, photoaffinity probes and proximity labeling are all this construction. The second is that rate and concentration do not simply grow together: the bimolecular argument of Formula 1.4.1 favors high concentrations, but ternary complexes (rapamycin-induced dimerization, [6.6.7](/6.6.7#sec-7.5), and PROTACs, [6.6.12](/6.6.12#sec-12.4)) give bell-shaped dose–response curves, because excess ligand saturates each partner separately. The optimum is a concentration, not a maximum.

### 19.2.2. A Few Reactions, Many Uses

The same small set of reactions answers different questions in different chapters.

| Reaction | Role in the cell or flask | Appearances |
|---|---|---|
| Azide–alkyne and tetrazine cycloadditions | Fast, orthogonal ligation | Reporters and metabolic labels ([6.6.2](/6.6.2#sec-2.3)); grafting of flow cells ([6.6.4](/6.6.4#sec-4.2)); fluorogenic labeling ([6.6.6](/6.6.6#sec-6.3)); glycan reporters ([6.6.11](/6.6.11#sec-11.5)); pretargeting for PET and conjugate release ([6.6.17](/6.6.17#sec-17.5)) |
| Thioester chemistry | Acyl transfer with a tunable energy | Native chemical ligation and inteins ([6.6.3](/6.6.3#sec-3.2)); ubiquitin cascade ([6.6.12](/6.6.12#sec-12.1)); acetyl-CoA and histone acetylation ([6.6.13](/6.6.13#sec-13.2)); polyketide and peptide assembly lines ([6.6.14](/6.6.14#sec-14.5)) |
| Michael addition to a cysteine | Covalent capture of a nucleophile | Maleimide conjugation ([6.6.2](/6.6.2#sec-2.2)); acrylamide kinase inhibitors ([6.6.10](/6.6.10#sec-10.5)); ubiquitin vinyl sulfones ([6.6.12](/6.6.12#sec-12.2)); cysteine profiling ([6.6.5](/6.6.5#sec-5.5)); KRAS G12C ([6.6.15](/6.6.15#sec-15.6)) |
| Nucleophilic cysteine in an enzyme | Catalysis that a warhead can trap | DNA methyltransferases and hypomethylating agents ([6.6.9](/6.6.9#sec-9.2)); deubiquitinases ([6.6.12](/6.6.12#sec-12.1)); activity-based probes ([6.6.5](/6.6.5#sec-5.6)) |
| Group transfer from an activated cofactor (ATP, SAM, acyl-CoA, UDP-sugar) | Writing a mark | Phosphorylation ([6.6.10](/6.6.10#sec-10.3)); glycosylation ([6.6.11](/6.6.11#sec-11.3)); histone methylation and acetylation ([6.6.13](/6.6.13#sec-13.2)); analogs of the cofactors as inhibitors and tags |
| Photochemistry | Control in time and place | Photoaffinity probes, photocages, photoclick, azobenzene switches, light-gated Cas9 ([6.6.5](/6.6.5#sec-5.5), [6.6.8](/6.6.8#sec-8.3)) |

Reading the table by rows, one sees how a technique is transferred: an inhibitor design that exploits a cysteine nucleophile becomes, with an alkyne added, an activity-based probe, and, in a competition format, a selectivity screen. Reading it by columns, one sees why some problems wait for a reaction to be discovered; selective glycan labeling had to wait for the metabolic reporter, and efficient sequencing for the removable terminator.

### 19.2.3. Covalent and Reversible

Throughout the course the choice between a covalent and a reversible event is a choice about what is to be measured. Covalent capture survives denaturation and so allows analysis by mass spectrometry or sequencing, but it records a history and perturbs the system irreversibly. A reversible interaction can be washed out and dosed, but is invisible after sample preparation. Photoaffinity probes, cross-linkers, activity-based probes and covalent fragments are ways of converting the second kind of event into the first for the length of an experiment; photocages and click-to-release reagents ([6.6.2](/6.6.2#sec-2.5)) do the reverse, turning an irreversible chemical event into a controllable perturbation.

## 19.3. Choosing a Tool

### 19.3.1. Small Molecule, Peptide, Antibody or Gene

The final part of the course offers four kinds of active molecule, and a fifth way of intervening, at the gene. They differ in what they can reach and in how their design proceeds.

| Modality | Reaches | Strengths | Characteristic limit |
|---|---|---|---|
| Small molecule ([6.6.15](/6.6.15)) | Intracellular and extracellular targets with a pocket; oral dosing | Permeable, cheap, tunable kinetics, reversible or covalent | Flat interfaces are hard; selectivity must be earned |
| Peptide and macrocycle ([6.6.16](/6.6.16)) | Large surfaces, extracellular targets | Selectivity of a protein, made by synthesis or selection | Proteolysis, clearance, cytosolic permeability |
| Antibody and conjugate ([6.6.17](/6.6.17)) | Surface and secreted proteins | Specificity, long half-life, a carrier for payloads | Size, extracellular targets only |
| Oligonucleotide and guide ([6.6.8](/6.6.8), [6.6.9](/6.6.9)) | Any sequence that is transcribed or edited | Design from sequence alone | Delivery outside the liver |
| Engineered enzyme or cell ([6.6.18](/6.6.18)) | Chemistry that no small molecule performs | Catalysis, programmable behavior | Safety, regulation, and the cost of evolution |

The decision follows the target before it follows the chemist's preference. An intracellular protein–protein interaction with a hot spot suggests a small molecule that mimics the key side chains ([6.6.15](/6.6.15#sec-15.4)) or a stabilized macrocycle; a receptor on a tumor cell suggests an antibody, and if killing is the goal, an antibody–drug conjugate; a protein without any pocket suggests either a covalent route to a cryptic pocket or a degrader that needs only a binder and not an inhibitor ([6.6.12](/6.6.12#sec-12.4)).

### 19.3.2. From a Disease Protein to a Drug

A single example shows how the toolkits are chained. KRAS G12C, treated in [Section 15.6](/6.6.15#sec-15.6), had no pocket that a small molecule could occupy, and for decades was called undruggable.

```mermaid
flowchart TD
  A["Existence: the mutant is found\nby sequencing 6.6.4"] --> B["Function: the dependence is shown\nby chemical genetics and CRISPR\n6.6.7, 6.6.8"]
  B --> C["Mechanism: the switch of GDP and GTP\nand its covalent trapping 6.6.15"]
  C --> D["Hit: covalent tethering finds\na hidden pocket 6.6.15, 6.6.14"]
  D --> E["Optimization: affinity, ADME,\nbioisosteres 6.6.15"]
  E --> F["Engagement and selectivity\nin cells: competitive ABPP 6.6.5"]
  F --> G["Imaging and pharmacokinetics\nwith a tracer 6.6.6"]
```

Each step uses a different toolkit and answers a different question. Sequencing and proteomics say that the mutant is there; the perturbation experiments say that it matters; the chemistry of the nucleotide switch and of the cysteine says how it might be trapped; tethering finds the hit, structure-guided optimization turns it into a drug; competitive profiling says what else the compound touches in a living cell; a labeled tracer says where it goes. The story ends with a drug because the last toolkit and the first are the same one: the chemical probe that identifies a target is the starting point of the compound that treats it. The same chain with a different last link gives other drugs: a degrader for a target without an active site ([6.6.12](/6.6.12#sec-12.4)), an antibody–drug conjugate for a surface antigen ([6.6.17](/6.6.17#sec-17.4)), a stapled or macrocyclic peptide for a large interface ([6.6.16](/6.6.16#sec-16.5)).

## 19.4. Limits and Prospects

### 19.4.1. Limits That All Methods Share

Chemistry confers precision, but the same few limits reappear whatever the method.

- Selectivity is never complete. Every inhibitor, probe and reporter has off-targets, and the evidence that a phenotype follows from a given target is the convergence of independent experiments (a second chemotype, a resistance mutation, a genetic knockdown), not the compound alone ([6.6.7](/6.6.7#sec-7.2)).
- The tool perturbs what it measures. A fluorescent tag, a genetically encoded amino acid or a metabolic reporter changes the molecule; labeling reports flux rather than abundance ([6.6.2](/6.6.2#sec-2.4)); proximity labeling gives a radius set by the lifetime of the reactive species ([6.6.3](/6.6.3#sec-3.5)).
- Delivery is a chemical problem that the reaction does not solve. Lipid nanoparticles work for the liver and little else ([6.6.8](/6.6.8#sec-8.1)); macrocycles rarely reach the cytosol ([6.6.16](/6.6.16#sec-16.5)); light does not penetrate tissue ([6.6.8](/6.6.8#sec-8.5)); radionuclides decay before a slow molecule has arrived ([6.6.6](/6.6.6#sec-6.7)).
- Readouts are indirect and averaged. Bisulfite sequencing infers a modification from a changed base, and a difference of two measurements needs depth ([6.6.9](/6.6.9#sec-9.3)); a drug-to-antibody ratio is the mean of a distribution ([6.6.17](/6.6.17#sec-17.4)); proteomic quantification is compressed by co-isolated peptides.
- Yields multiply. Per-cycle yields limit read length and the length of synthesis ([6.6.4](/6.6.4#sec-4.2)); the yield of incorporating a non-canonical amino acid falls as a power of the number of sites ([6.6.3](/6.6.3#sec-3.4)); sampling limits library size, and selection finds only what is selected for ([6.6.18](/6.6.18#sec-18.2)).
- Cells are not test tubes. Selectivity measured against purified enzymes changes in cytoplasm; potency in cells depends on permeability and efflux; and rules (the rule of five) describe what has worked, not what is possible ([6.6.14](/6.6.14#sec-14.1)).

### 19.4.2. Where the Field Is Going

The following directions follow from the limits above and are already visible in the chapters.

1. Better choices from data. Machine learning predicts the effects of mutations and guides directed evolution ([6.6.18](/6.6.18#sec-18.2)); structure prediction and generative design are entering binder and miniprotein design ([6.6.16](/6.6.16#sec-16.5)); the data that train them come from the large screens and selections of [6.6.14](/6.6.14) and [6.6.16](/6.6.16).
2. Single-cell and spatial resolution. Barcoding chemistry already attaches an address to each molecule ([6.6.4](/6.6.4#sec-4.4)); the same idea applied to proteins, modifications and glycans would let existence be asked per cell, which the omics data analysis of [7.9](/7.9) already presumes.
3. Control in space and time. Photocages, red-shifted switches and light-gated systems ([6.6.8](/6.6.8)), tools that report on one organelle ([6.6.6](/6.6.6)), and compounds that act only where a second molecule is present, are all attempts to make a perturbation as local as the biology it studies.
4. Induced proximity. Degraders and molecular glues ([6.6.12](/6.6.12#sec-12.4)), and compounds that stabilize an interaction ([6.6.15](/6.6.15#sec-15.5)), generalize from inhibition to the creation of new interactions, and widen what counts as a target.
5. Hard classes of molecule. Glycans are still analyzed rather than read ([6.6.11](/6.6.11#sec-11.6)); intracellular delivery of large molecules is open; and engineered organisms ([6.6.18](/6.6.18#sec-18.5)) add safety questions that belong to the design.

## 19.5. Connections

The course draws on, and gives back to, the rest of the chemistry and biology of the site. Its reactions come from organic chemistry: acyl substitution ([6.5.19](/6.5.19)), cycloadditions ([6.5.12](/6.5.12)), azides ([6.5.24](/6.5.24)), sugars ([6.5.32](/6.5.32)), amino acids and nucleic acids ([6.5.33](/6.5.33)). Its kinetics come from physical chemistry ([6.3](/6.3)), its instruments from analytical chemistry, in particular fluorescence ([6.4.10](/6.4.10)) and mass spectrometry ([6.4.15](/6.4.15)). It depends on the biology of biomolecules and enzymes ([7.1](/7.1)), the flow and editing of genetic information ([7.2](/7.2)), the cell ([7.3](/7.3)), antibodies and vaccines ([7.15](/7.15)), and the analysis of omics data ([7.9](/7.9)). In return, the measurements and perturbations described here are the experimental language in which many of those chapters are written.

## Summary

- The four questions of [6.6.1](/6.6.1) map onto four toolkits: existence onto chemical analysis (sequencing, mass spectrometry, imaging), function onto genetic control (chemical genetics, CRISPR, epigenetic tools), mechanism onto chemical reconstruction (phosphorylation, glycosylation, ubiquitination, histone marks), and regulation onto active molecules (small molecules, peptides, antibodies, enzymes and cells). The labeling toolbox serves all four (table of Section 19.1.2).
- Every chemical tool meets the same four demands (selectivity, orthogonality, adequate rate at tolerable concentration, readout); selectivity is usually obtained in two steps, reversible recognition and then a chemical step, and bell-shaped dose–response curves show that the optimum concentration is not the highest.
- A few reactions (cycloadditions, thioester chemistry, Michael addition and cysteine catalysis, cofactor group transfer, photochemistry) recur across all four toolkits.
- Modality is chosen by the target: small molecules for pockets, peptides and macrocycles for large surfaces, antibodies for extracellular antigens, oligonucleotides where sequence suffices, engineered enzymes for new chemistry. A drug discovery chain such as KRAS G12C uses each toolkit once.
- The shared limits are incomplete selectivity, perturbation by the tool, delivery, indirect and averaged readouts, compounding yields, and the gap between test tube and cell; the main directions are data-driven design, single-cell and spatial chemistry, local control, induced proximity and the hard classes (glycans, cytosolic delivery).

## Questions

1. A kinase is found by sequencing to be mutated in many tumors of one type. Describe, using the toolkits of this course, a sequence of experiments to decide whether it is a drug target, and say what each experiment can and cannot prove.

   **Answer** Existence is already given by sequencing; function comes next. A knockdown or knockout by CRISPR ([6.6.8](/6.6.8)) tests whether the cells depend on the kinase. An analog-sensitive allele ([6.6.7](/6.6.7#sec-7.4)) gives a faster, reversible version of the same perturbation. Because both act on the whole protein, neither shows that the catalytic activity matters; a covalent or reversible inhibitor with a resistance mutation of the gatekeeper does, since a mutation that removes binding but keeps activity must reverse the effect ([6.6.7](/6.6.7#sec-7.2)). Competitive ABPP or chemoproteomics ([6.6.5](/6.6.5#sec-5.5)) then shows what else the compound binds in cells, and phosphoproteomics ([6.6.10](/6.6.10#sec-10.4)) which substrates change. None of these proves the compound will be safe or that the target matters in a patient; they argue for the target through convergence of independent evidence.

2. For each of the following targets, choose a modality and justify the choice by the chemistry: (a) the extracellular domain of a receptor on a cancer cell, (b) an intracellular protein–protein interaction with a well-defined hot spot, (c) an intracellular transcript of known sequence, (d) a protein with no known pocket.

   **Answer** (a) An antibody, or an antibody–drug conjugate if the aim is to kill, because the target is extracellular and long half-life and specificity are available ([6.6.17](/6.6.17)). (b) A small molecule that mimics the key side chains or a stabilized or macrocyclic peptide; the choice depends on whether permeability or the size of the interface dominates ([6.6.15](/6.6.15#sec-15.4), [6.6.16](/6.6.16#sec-16.5)). (c) An antisense oligonucleotide or an siRNA, because the design needs only the sequence; the real limit is delivery ([6.6.9](/6.6.9#sec-9.4)). (d) Covalent tethering to find a cryptic pocket, as for KRAS G12C ([6.6.15](/6.6.15#sec-15.6)), or a degrader, which needs only a binder and an E3 ligase ligand and not inhibition ([6.6.12](/6.6.12#sec-12.4)).

3. You want to know which newly synthesized proteins a cell makes in the first ten minutes after a stimulus, and which of them are also phosphorylated. Design a labeling and detection scheme, choosing reactions for their rate and orthogonality, and name two controls.

   **Answer** Pulse the cells with a methionine surrogate carrying an azide (azidohomoalanine), which new proteins incorporate ([6.6.2](/6.6.2#sec-2.4)), and detect it after lysis by a copper-free or copper-catalyzed cycloaddition to an alkyne–biotin ([6.6.2](/6.6.2#sec-2.3)); because the reaction takes place after lysis, the copper toxicity is irrelevant and the faster CuAAC can be chosen. A cleavable linker releases the proteins gently from streptavidin ([6.6.5](/6.6.5#sec-5.4)), and phosphopeptides are enriched on titanium dioxide or iron and identified by mass spectrometry ([6.6.10](/6.6.10#sec-10.4)); isobaric tags compare stimulated with unstimulated samples ([6.6.5](/6.6.5#sec-5.2)). Controls: cells without azidohomoalanine, which report the background of nonspecific enrichment, and cells pretreated with a translation inhibitor, which show that the signal comes from new synthesis. Ten minutes is short against the labeling half-life only if the azidohomoalanine concentration and uptake are sufficient; incorporation is not complete, and the result reports flux, not abundance.
