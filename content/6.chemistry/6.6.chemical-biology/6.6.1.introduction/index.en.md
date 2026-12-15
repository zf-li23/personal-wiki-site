---
title: "Introduction: Chemistry as the Methodology of Life Science"
description: What chemical biology is and how it differs from biochemistry; the four questions of life science (existence, function, mechanism, regulation) and the omics world they arise from; the Nobel Prizes in Chemistry 2001–2025 as a map of methods and discoveries; the requirements every chemical tool must meet; and the layout of the course.
---

Life science asks a small number of questions about a very large object. A human body contains tens of trillions of cells, each running on a few thousand active genes, and every cell is a mixture of proteins, nucleic acids, sugars, lipids and small molecules whose amounts change in time and space. Observing this mixture, and then changing it on purpose, requires measurements and interventions at the level of single molecules. Those are the things chemists know how to design: a reagent that reacts with one functional group and no other, a probe that lights up only when it meets its target, a molecule that binds one protein among twenty thousand. This chapter explains why such tools are needed, what we mean by chemical biology, and how the rest of the course is organized.

The course is deliberately not a second course in biochemistry. The structures of biomolecules, the flow of genetic information and the kinetics of enzymes are treated in the biology chapters ([7.1](/7.1), [7.2](/7.2), [7.3](/7.3)), and the instruments that appear later are treated in analytical chemistry ([6.4](/6.4)). What belongs here is the chemistry of the tools: which reactions are used in water and in living cells, how selectivity and speed limit what can be done, how the result is read out, and what the result does and does not prove.

## 1.1. The Questions of Life Science

### 1.1.1. Four Questions

Whatever the organism, research on living matter can be reduced to four questions about its molecules.

| Question | Meaning | Typical tasks |
|---|---|---|
| Existence | What are we made of? | Which genes, transcripts, proteins, metabolites, glycans are present, in which cell, at which location? |
| Function | What does each component do? | What happens when a gene or protein is removed, changed or inhibited? |
| Mechanism | How does it work? | By which chemical steps (bond changes, modifications, interactions) does a component act? |
| Regulation | How can it be perturbed or controlled? | Can the activity be switched on or off, in a chosen cell, at a chosen time? |

Each question needs its own kind of method, and chemistry contributes to every one. Existence needs analytical methods that can identify and count molecules. Function needs perturbations that are specific and, ideally, reversible. Mechanism needs the ability to build or modify a biomolecule in a defined way and to watch what that modification does. Regulation needs active molecules (small molecules, peptides, antibodies) that engage a target and change what it does. Section 1.5 shows that the four parts of this course correspond one-to-one to these four questions.

### 1.1.2. The Omics World

The molecular inventory of a cell is described at several levels, each with a name ending in "-omics". The levels differ greatly in how easily they can be measured, and the differences explain most of the methodology of the later chapters.

- Genomics: the DNA sequence (the **genome**). Genomes can be read directly and cheaply: sequencing a human genome now costs well under a thousand US dollars, and, apart from somatic mutations, every cell of a person carries nearly the same genome. The sequence tells us what a cell could do, and which variants raise the risk of disease, but not what it does at a given moment. Reading DNA is treated in [6.6.4](/6.6.4) and, from the biological side, in [7.2.6](/7.2.6).
- Transcriptomics: which RNAs are present and how many. RNA can be copied into DNA and amplified, so single-cell measurements are routine.
- **Proteomics**: which proteins are present, in which amounts and in which chemically modified forms. Proteins cannot be amplified, their abundances span many orders of magnitude, and the same gene product can exist in many modified forms. This is the hardest of the three, and is the subject of [6.6.5](/6.6.5).
- Metabolomics, glycomics, lipidomics: the complete sets of small-molecule metabolites, of glycan structures and of lipid structures. Glycans and lipids have no template and no amplification step, so their "sequence" is hard to read; the "sugar code" is a particular challenge ([6.6.11](/6.6.11)).
- Interactomics: which molecules touch which, and in which complexes (the **interactome**).

A human cell uses only a fraction of the roughly twenty thousand protein-coding genes of the genome, of the order of six to ten thousand in a given cell type, and the human body contains hundreds of cell types. Cataloguing which proteins are present in which cell type and compartment is a large-scale measurement problem, which international projects such as the Human Cell Atlas address by single-cell methods.

The key observation for chemical biology is that these levels are not tightly coupled. The amount of an mRNA predicts the amount of its protein only roughly, because translation rates and protein lifetimes differ between genes. More importantly, the presence of a protein is not the same as its activity: an enzyme can be present and inhibited, a kinase can be present and unphosphorylated, a receptor can sit in the wrong membrane compartment. Activity is controlled by modification, binding partners, small-molecule ligands and location, and none of these is written in the genome. Methods that report activity, rather than abundance, are therefore a central theme (proteomics is extended to chemoproteomics in [6.6.5](/6.6.5)).

### 1.1.3. From Existence to Function

Once the parts list is known, the next step is to find what each part does. Three kinds of approach are used, and they correspond to the logic of this course.

1. Computational inference from sequence and structure, comparing an unknown protein with relatives of known function. The structure itself comes from X-ray crystallography, NMR spectroscopy or **cryo-electron microscopy** ([7.6.10](/7.6.10), [7.6.13](/7.6.13), [7.6.14](/7.6.14)).
2. Genetic perturbation: delete or silence the gene and look at the phenotype. This is powerful but slow, acts at the level of the whole gene product, and cannot be applied within minutes.
3. Chemical perturbation: add a small molecule or a designed reagent that changes one activity, and look at the response. It acts in minutes, can be dosed and washed out, can target one domain or one modification of a protein, and can be applied to any organism, including a patient. This is the approach that gives the field its character, and it is developed in [6.6.7](/6.6.7).

Knowing which protein is involved in a disease is also the starting point of drug discovery: a drug is a chemical perturbation chosen for therapeutic effect. For this reason the boundary between chemical tools for research and chemical medicines is thin, and the last part of the course ([6.6.15](/6.6.15) to [6.6.17](/6.6.17)) treats active molecules as both.

## 1.2. What Chemical Biology Is

### 1.2.1. Definition

The term "chemical biology" became widespread in the middle of the 1990s, when it began to appear in the names of academic departments, research institutes and journals (*Chemistry & Biology* in 1994, *Nature Chemical Biology* in 2005), and when training programs and faculty positions were created under that name. Its roots are in bio-organic chemistry, biochemistry, cell biology and pharmacology; what is new is the combination of these roots with an emphasis on invention.

**Definition 1.2.1 (Chemical biology)** Chemical biology is the use and invention of chemical techniques and tools (analytical, synthetic and functional) for the study and manipulation of biological systems.

The goal is both to understand a system and to change it in a controlled way, with applications in medicine and agriculture. An early and often-quoted formulation contrasts it with molecular biology: molecular biology changes the function of a biomolecule by mutating the gene, whereas chemical biology changes it directly by chemical means, for example with a small molecule that binds the protein. A decade later the definition was widened from "small molecules acting on macromolecules" to the study and control of pathways, networks, cells and whole organisms.

### 1.2.2. Chemical Biology and Neighboring Fields

Two neighboring fields are often confused with chemical biology.

- Biochemistry studies the chemical processes of living organisms. They involve relatively few classes of reactions, mediated by enzymes, and the aim is to explain how life works. Biochemistry is a biological science that uses chemical language.
- Bio-organic chemistry applies synthetic and physical organic chemistry to biological questions, for example by studying enzyme mechanisms with model compounds. It is an extension of organic chemistry towards biology.

Chemical biology differs from both in its direction. It does not primarily ask how living matter works, but how chemical technology can be used to answer the questions of the life sciences. A biochemist who purifies an enzyme and measures its kinetics is doing biochemistry; a chemist who designs a probe that labels all active members of an enzyme family in a living cell, or a molecule that switches one of them off, is doing chemical biology, even though the biological question is the same. The organizing concept of this course is therefore the method, not the biomolecule: the chapters are named after techniques (labeling, sequencing, imaging, screening), not after classes of compounds. This also explains why this course sits in chemistry rather than in biology: the product is a better set of tools, and the criteria of success (selectivity, yield, rate, readout) are chemical.

Thomas Cech, who shared the 1989 Nobel Prize in Chemistry for the catalytic activity of RNA, summarized what chemists add: they are quantitative, they think in terms of structure, energetics and kinetics, and they know how to analyze a problem in those terms.

## 1.3. Chemistry in the Nobel Prizes, 2001–2025

The Nobel Prizes in Chemistry of the 25 years from 2001 to 2025 give a convenient map of how chemistry and the life sciences have approached each other. They can be sorted by two criteria: whether the prize honors the understanding of a phenomenon (a discovery) or the invention of a method, and whether the object is living or non-living matter.

![Nobel Prizes in Chemistry 2001–2025, sorted into prizes for understanding and prizes for methods, and by living and non-living subject matter. The classification is a judgement made for this course; GFP appears in both rows because it was a discovery and became a method.](./plots/nobel-timeline.py)

Four groups result.

| | Living matter | Non-living matter |
|---|---|---|
| Understanding (discovery) | Ion channels, ubiquitin-mediated degradation, eukaryotic transcription, GFP, the ribosome, GPCRs, DNA repair (2003, 2004, 2006, 2008, 2009, 2012, 2015): the territory of biochemistry | Surface chemistry, quasicrystals, quantum dots, metal-organic frameworks (2007, 2011, 2023, 2025) |
| Method (invention) | NMR and soft-ionization MS for biomolecules, GFP as a tool, multiscale models, super-resolution microscopy, cryo-EM, directed evolution and phage display, genome editing, click and bioorthogonal chemistry, protein design and structure prediction (2002, 2008, 2013, 2014, 2017, 2018, 2020, 2022, 2024): the territory of chemical biology | Asymmetric catalysis, olefin metathesis, Pd cross-coupling, molecular machines, Li-ion batteries, organocatalysis (2001, 2005, 2010, 2016, 2019, 2021) |

Two observations follow. First, the lower-left cell is biochemistry in the sense of Section 1.2: understanding what life does. The upper-left cell is the subject of this course, and it is the busiest: most of the prizes after 2013 in the life-science area are for methods (a resolution revolution in microscopy, structure determination, evolution in the test tube, programmable editing, bioorthogonal chemistry, computational design). Second, the upper-right cell is the supply of reactions and materials on which the upper-left cell draws. Palladium cross-coupling and metathesis make the building blocks of drugs and probes, asymmetric catalysis makes enantiopure ones, organocatalysis shows that small organic molecules can mimic enzymes, and the molecular machines of 2016 are a reminder that designed molecules can perform tasks. The distinction between the two columns is not strict: the click chemistry of 2022 originated in non-living chemistry (the azide–alkyne cycloaddition of [6.5.24](/6.5.24)) and was made into a tool for living matter by making the reaction bioorthogonal ([6.6.2](/6.6.2)).

Several prizes in the upper-left cell correspond directly to later chapters: super-resolution microscopy and GFP to imaging ([6.6.6](/6.6.6)), mass spectrometry to proteomics ([6.6.5](/6.6.5)), genome editing to the control of genes ([6.6.8](/6.6.8)), directed evolution and phage display to the selection of peptides and antibodies ([6.6.16](/6.6.16), [6.6.17](/6.6.17), [6.6.18](/6.6.18)), and bioorthogonal chemistry to the labeling of biomolecules ([6.6.2](/6.6.2)).

## 1.4. What a Chemical Tool Must Do

### 1.4.1. Probes and Perturbations

Chemical tools for biology fall into two functional classes, and the distinction is useful throughout the course.

- A probe reports. It reacts with, binds or labels a molecule and produces a signal (a fluorescence change, a mass shift, a sequencing read, a handle for enrichment) without, ideally, changing the system. Fluorescent sensors, labeling reagents, isotope tags and activity-based probes belong here.
- A perturbation changes. It switches an activity on or off, changes a modification, or alters expression, and the experimenter reads the consequence. Inhibitors, photocaged compounds, chemically induced dimerizers and degraders belong here.

Many of the most useful tools are both: a covalent inhibitor with an alkyne handle perturbs its target and, after a click reaction, reports where it went. The question "what does the tool do to the system?" must always be asked together with "what does it tell me?".

### 1.4.2. Requirements

A reagent that works well in a flask in organic solvent can fail in a cell in many ways. The following requirements recur in every chapter.

| Requirement | Meaning | Why it is hard in biology |
|---|---|---|
| Chemoselectivity and site selectivity | React with one functional group, and with one position in a molecule of thousands of equivalent groups | A protein has dozens of lysines and cysteines; a cell contains millions of nucleophiles |
| Bioorthogonality | Do not react with, and do not be consumed by, any native functional group or metabolite | Water, thiols (glutathione at millimolar concentration), amines, phosphates and redox partners are everywhere |
| Rate | Complete within the time scale of the experiment at the concentration that can be used | Labeling reagents can seldom be used above the micromolar range; biological processes of interest take seconds to hours |
| Mild conditions | Neutral pH, aqueous medium, $37\,^\circ\mathrm{C}$, no reagent that destroys the sample | Many classical synthetic reactions fail one of these conditions |
| Delivery and stability | Reach the compartment, and survive long enough | Membranes exclude charged molecules; esterases, proteases and metabolism destroy reagents |
| Readout | Convert the event into something that can be measured, with a good signal-to-background ratio | The signal comes from a few molecules among a huge excess of unlabeled ones |

The requirement on rate can be stated quantitatively. When a labeling reagent is present at concentration $[\mathrm{B}]$, much larger than that of its target, the reaction is pseudo-first-order in the target, and the time for half of the target to react depends on the second-order rate constant $k_2$.

**Formula 1.4.1 (Half-life of a labeling reaction)** For a bimolecular reaction of rate constant $k_2$ with a reagent in large excess at concentration $[\mathrm{B}]$,

$$
t_{1/2} = \frac{\ln 2}{k_2[\mathrm{B}]}.
$$

With $[\mathrm{B}] = 10\,\mu\mathrm{mol\,L^{-1}}$, a reaction with $k_2 = 1\,\mathrm{L\,mol^{-1}\,s^{-1}}$, a typical value for a moderately fast reaction in organic chemistry, has $t_{1/2} \approx 19\,\mathrm{h}$, which is useless for a cell experiment lasting an hour, while $k_2 = 10^4\,\mathrm{L\,mol^{-1}\,s^{-1}}$ gives $t_{1/2} \approx 7\,\mathrm{s}$. The need for reactions that are fast at micromolar concentrations, in water, and unreactive towards everything else is what drove the development of bioorthogonal chemistry, treated in [6.6.2](/6.6.2). The same rate argument explains why enzymes and binding events can be exploited to bring a reaction partner close to the target (proximity effects, covalent probes that first bind and then react, [6.6.5](/6.6.5)).

### 1.4.3. The Chemical Toolbox in Brief

Because the same few problems recur, the same few solutions recur too. Four ideas will appear again and again.

1. Handles. Install a small, unreactive functional group on a biomolecule (by metabolism, by a genetically encoded amino acid, or by an enzyme), and attach the reporter afterwards in a second step ([6.6.2](/6.6.2), [6.6.3](/6.6.3)). The two-step strategy separates the demands on size and on reactivity.
2. Covalent capture. Convert a transient, noncovalent event (binding, proximity, an enzyme turnover) into a permanent covalent bond that survives denaturation and can be analyzed afterwards by mass spectrometry or by sequencing ([6.6.5](/6.6.5)).
3. Triggers. Hold a molecule inactive until light, a second reagent or an enzyme releases it, so that the perturbation has a defined time and place ([6.6.8](/6.6.8), [6.6.17](/6.6.17)).
4. Selection. When design is impossible, generate a vast library of molecules, make each one physically linked to the information that encodes it, and select the good ones ([6.6.14](/6.6.14), [6.6.16](/6.6.16), [6.6.18](/6.6.18)).

## 1.5. Map of the Course

The four questions of Section 1.1.1 define four parts, each a relatively independent set of techniques. Chapters 6.6.2 and 6.6.3 form a common toolbox that is placed at the beginning of the first part, because imaging, mass spectrometry and the study of modifications all use it.

| Question | Part | Chapters |
|---|---|---|
| Existence | Chemical analysis | Sequencing ([6.6.4](/6.6.4)); mass spectrometry and chemical proteomics ([6.6.5](/6.6.5)); molecular imaging ([6.6.6](/6.6.6)); preceded by the labeling toolbox ([6.6.2](/6.6.2), [6.6.3](/6.6.3)) |
| Function | Genetic control | Chemical genetics ([6.6.7](/6.6.7)); CRISPR and its chemical and optical control ([6.6.8](/6.6.8)); epigenetics, DNA methylation and noncoding RNA ([6.6.9](/6.6.9)) |
| Mechanism | Chemical reconstruction | Phosphorylation ([6.6.10](/6.6.10)), glycosylation ([6.6.11](/6.6.11)), ubiquitination and degradation ([6.6.12](/6.6.12)), histone modification ([6.6.13](/6.6.13)) |
| Regulation | Active molecules | Libraries and natural products ([6.6.14](/6.6.14)); small molecules ([6.6.15](/6.6.15)); peptides ([6.6.16](/6.6.16)); antibodies and ADCs ([6.6.17](/6.6.17)); biocatalysis and synthetic biology ([6.6.18](/6.6.18)) |

The final chapter ([6.6.19](/6.6.19)) returns to the four questions and collects what each toolkit can and cannot answer. The dependence between the chapters is shown below.

```mermaid
flowchart TD
  I["6.6.1 Introduction"] --> T["Labeling toolbox\n6.6.2, 6.6.3"]
  T --> A["Chemical analysis\n6.6.4 to 6.6.6"]
  T --> R["Chemical reconstruction\n6.6.10 to 6.6.13"]
  I --> G["Genetic control\n6.6.7 to 6.6.9"]
  A --> G
  R --> M["Active molecules\n6.6.14 to 6.6.18"]
  G --> M
  M --> S["Summary 6.6.19"]
```

Background from other courses is used as follows. The reactions come from organic chemistry: acyl substitution ([6.5.19](/6.5.19)), cycloadditions ([6.5.12](/6.5.12)), azides and click chemistry ([6.5.24](/6.5.24)), carbohydrate chemistry ([6.5.32](/6.5.32)), and the chemistry of amino acids, peptides and nucleic acids, including a first outline of bioorthogonal reactions ([6.5.33](/6.5.33)). Rates come from physical chemistry ([6.3](/6.3)), and detection from analytical chemistry: fluorescence ([6.4.10](/6.4.10)) and mass spectrometry ([6.4.15](/6.4.15)). The biology, which is not repeated here, is in [7.1](/7.1) (biomolecules and enzymes), [7.2](/7.2) (nucleic acids, sequencing, gene editing), [7.3](/7.3) (cells) and [7.9](/7.9) (omics data).

## Summary

- Life science asks four questions of molecules: existence, function, mechanism, regulation. Each part of this course supplies the chemical methods for one of them.
- The omics levels are not equally measurable (genomics is routine, proteomics is hard), and mRNA abundance or protein presence does not determine activity. Reporting and controlling activity is where chemical tools are indispensable.
- Definition 1.2.1 makes chemical biology the invention and use of chemical tools for biology; it differs from biochemistry in direction (tools for questions, not explanations of life) and from bio-organic chemistry in aim.
- Nobel Prizes of 2001–2025 show that most recent awards at the chemistry–life science interface are for methods.
- Every chemical tool must be selective, bioorthogonal, fast enough (Formula 1.4.1), mild, deliverable and readable. Four design ideas recur: handles, covalent capture, triggers and selection.

## Questions

1. Why is a good measurement of mRNA level not enough to decide whether a drug candidate that targets an enzyme will work in cells? Name the kinds of chemical information that could close the gap.

   **Answer** The mRNA level determines the protein level only partly (translation, protein lifetime), and the protein level does not determine activity. An enzyme can be inhibited by a natural ligand, held inactive by the absence of a modification, sequestered in a complex or located in the wrong compartment. The relevant chemical information is therefore the activity state (does an activity-based probe still label the active site?), the modification state (phosphorylation, ubiquitination, glycosylation) and the engagement of the drug with its target in the living cell, for example by competition with a probe ([6.6.5](/6.6.5)).

2. A fluorescent label is to be attached to a protein in living cells at a reagent concentration of at most $5\,\mu\mathrm{mol\,L^{-1}}$, and the labeling must be 90 % complete within 10 min. What minimal $k_2$ is required?

   **Answer** For 90 % completion in the pseudo-first-order regime, $\mathrm{e}^{-k_2[\mathrm{B}]t} = 0.1$, so $k_2[\mathrm{B}]t = \ln 10 = 2.30$. With $[\mathrm{B}] = 5\times10^{-6}\,\mathrm{mol\,L^{-1}}$ and $t = 600\,\mathrm{s}$, $k_2 \ge 2.30/(5\times10^{-6}\times600) \approx 7.7\times10^{2}\,\mathrm{L\,mol^{-1}\,s^{-1}}$. Only the fastest bioorthogonal reactions reach this range; slower reactions need a higher reagent concentration (limited by toxicity and background) or a longer time.

3. (Open question) A research group wants to know which proteins a new antibiotic binds in bacteria. Classify the possible experiments as "probe" or "perturbation", and discuss which of the four design ideas of Section 1.4.3 they use.

   **Answer** Sketch: (a) Resistance-mutant mapping and gene knockdown are genetic perturbations. (b) A derivative of the antibiotic carrying a small handle (an alkyne) and a photoreactive or electrophilic group is a probe: it binds, covalently captures its target (covalent capture), and after a click reaction with a biotin reporter (handles) the target is enriched and identified by mass spectrometry. (c) Treating cells with the unmodified antibiotic and measuring which proteins become more resistant to heat or protease is a label-free approach that reports binding without a handle. The probe must retain the activity of the parent compound, so a control with a competing unmodified antibiotic is required.
