---
title: "Biocatalysis, Directed Evolution and Synthetic Biology"
description: Enzymes as catalysts for synthesis and the problem of cofactors; rational design, directed evolution (library design, screening versus selection, fitness landscapes), computational and machine-learning-assisted design; new-to-nature reactions of heme proteins, artificial metalloenzymes and photoenzymes; industrial biocatalysis (sitagliptin, statins, acrylamide, islatravir); synthetic biology (genetic circuits, the repressilator, metabolic engineering and artemisinin, minimal and synthetic genomes, ethics).
---

Chemistry and biology meet in this chapter in the opposite direction from the rest of the course. The preceding chapters apply chemical reagents to life: labels, probes, inhibitors, conjugates. Here the cell and its catalysts are used as the tools of chemistry. An enzyme performs reactions at room temperature in water with a selectivity that a synthetic chemist envies, and the cell is a self-replicating reactor that can be programmed with DNA. The engineering of these two systems, the enzyme (Sections 18.1 to 18.4) and the cell (18.5), is the subject of this chapter.

The core of the story is one idea, evolution applied in the test tube. Diversity is created by mutation and recombination, the variants that perform best are selected, and the cycle is repeated ([6.6.17](/6.6.17#sec-17.2.2) used it for binding; here it is applied to catalysis). The Nobel Prize in Chemistry 2018 honored this for enzymes (Arnold) and for display (Smith and Winter), and the 2024 prize honored the computational design of proteins (Baker) and the prediction of their structure (Hassabis and Jumper). The mechanisms of enzymes themselves, their kinetics and the classes of cofactors are treated in [7.1.8](/7.1.8) and [7.1.9](/7.1.9); the dynamics of gene circuits is in [7.6.33](/7.6.33) and [7.9.15](/7.9.15), and gene editing in [7.2.24](/7.2.24). This chapter keeps to what the chemist designs and measures.

## 18.1. Enzymes as Catalysts for Synthesis

An enzyme accelerates a reaction by binding the transition state more tightly than the substrate, by holding the reactants in a reactive arrangement, and by positioning acids, bases and nucleophiles (the catalytic triad of a serine protease is the textbook example; [7.1.8](/7.1.8#sec-8.3)). For the synthetic chemist these principles have practical consequences.

**Definition 18.1.1 (Biocatalysis)** **Biocatalysis** is the use of enzymes or whole cells as catalysts for chemical transformations of non-natural as well as natural substrates, outside their physiological role, usually to make a defined product at preparative scale.

Enzymes offer chemoselectivity (one functional group among many, without protecting groups), regioselectivity (one C–H bond among many), and stereoselectivity (one enantiomer, often above 99 % enantiomeric excess), in water at 20 to 40 °C and neutral pH, which is a principal reason for their adoption in green chemistry. The limitations are as characteristic. The substrate range of a natural enzyme is narrow and does not include the bulky, non-natural intermediates of a drug synthesis; most enzymes are not stable at elevated temperature or in organic solvent, and the substrate and product may inhibit the enzyme; many oxidoreductases and transferases need a cofactor in stoichiometric amount, and some a second, auxiliary enzyme. Each of these limitations can be attacked by changing the enzyme (Sections 18.2 and 18.3), and this has changed the position of enzymes in process chemistry within a decade.

The enzyme classes in preparative use are the following.

| Class | Reaction | Typical use |
|---|---|---|
| Hydrolases (lipases, esterases, proteases, acylases, nitrile hydratases) | acyl transfer, hydrolysis; in organic solvent, esterification and amidation | kinetic resolution of alcohols and amines, desymmetrization, acrylamide from acrylonitrile |
| Ketoreductases and alcohol dehydrogenases | ketone to chiral alcohol (NAD(P)H) | chiral alcohols, statin side chains |
| Transaminases (aminotransferases) | ketone to chiral amine (pyridoxal phosphate) | chiral amines, sitagliptin |
| Imine reductases and amine dehydrogenases | imine or ketone to chiral amine | secondary and tertiary amines |
| Cytochrome P450 and other oxygenases | hydroxylation, epoxidation, Baeyer–Villiger oxidation | late-stage C–H oxidation |
| Aldolases and other lyases | C–C bond formation | sugars, nucleoside analogs |
| Isomerases | aldose–ketose and other isomerizations | glucose isomerase for fructose syrup |

### 18.1.1. Kinetic Resolution and Asymmetric Synthesis

A racemic substrate can be handled in two ways. In a **kinetic resolution**, the enzyme converts one enantiomer faster than the other; the maximum yield of either product is 50 %, and the enantiomeric ratio $E = (k_{\mathrm{cat}}/K_{\mathrm{M}})_{\mathrm{fast}}/(k_{\mathrm{cat}}/K_{\mathrm{M}})_{\mathrm{slow}}$ has to be above about 50 to give useful products at high conversion. In an asymmetric synthesis from a prochiral substrate (a ketone to a chiral alcohol or amine), the theoretical yield is 100 % of one enantiomer, and such routes are preferred whenever the enzyme exists. The two can be combined with an in situ racemization in a dynamic kinetic resolution, which raises the yield of a kinetic resolution to 100 %.

### 18.1.2. The Cofactor Problem

A ketoreductase needs the reduced nicotinamide cofactor NAD(P)H, a molecule that costs far more per mole than any product it makes. The solution is to use it catalytically and to regenerate it in situ, by a second enzyme that oxidizes a cheap sacrificial reductant: glucose dehydrogenase with glucose, formate dehydrogenase with formate, or the alcohol dehydrogenase itself with isopropanol as the reductant, which is converted to acetone.

```smiles
NC(=O)c1ccc[n+](c1)C1OC(CO)C(O)C1O NAD+ (nicotinamide riboside part)
NC(=O)C1=CN(C=CC1)C1OC(CO)C(O)C1O NADH
Cc1ncc(COP(=O)(O)O)c(C=O)c1O PLP
```

(Structures: the oxidized and reduced nicotinamide parts of NAD(P)$^+$/NAD(P)H, the full coenzymes carry an adenosine diphosphate at the 5′ position; and pyridoxal 5′-phosphate, the cofactor of the transaminases. The hydride that is transferred is from the C4 position of the dihydropyridine ring.)

The cost then depends on the total turnover number of the cofactor.

**Example 18.1.1** A process converts a substrate at $0.5\,\mathrm{mol\,L^{-1}}$ (about $100\,\mathrm{g\,L^{-1}}$ for a molecule of $200\,\mathrm{g\,mol^{-1}}$) with the cofactor at $0.5\,\mathrm{mmol\,L^{-1}}$. Each cofactor molecule must then be recycled $0.5/0.0005 = 1000$ times. Reducing the cofactor loading to $0.05\,\mathrm{mmol\,L^{-1}}$ doubles the turnover number demanded to 10,000 per cycle of oxidation and reduction, and the stability of the cofactor in solution (hydrolysis at neutral pH, oxidation of NADPH) becomes the limit.

:::

Pyridoxal phosphate is bound covalently to a lysine of the transaminase as an aldimine, and it is regenerated within the catalytic cycle: the amine donor transfers its amino group to the cofactor to give pyridoxamine phosphate (the first half-reaction), and the pyridoxamine transfers it to the ketone substrate (the second). The organic chemistry of this "ping-pong" mechanism is in [6.5.33](/6.5.33#sec-33.8.3).

## 18.2. Getting a New Enzyme

An enzyme that does what the process needs usually does not exist. Three strategies produce one: rational design, directed evolution, and design with computers, which are increasingly combined.

### 18.2.1. Rational Design

If the structure and the mechanism are known, specific substitutions can be proposed and tested: a residue is made larger to close a pocket, an amino acid is replaced by another to change the nucleophile, or a Cys is replaced by Ser. Site-directed mutagenesis is simple and gives many mechanistic insights. As a method for improving a function it works for small, local changes of a property that is understood. It fails for most of the goals of Table 18.2.1 (activity on a new substrate, stability, selectivity), because the effects of substitutions on catalysis involve dynamics, long-range interactions and the effects of mutations on each other that cannot be predicted from a static structure.

### 18.2.2. Directed Evolution

**Directed evolution**, developed by Arnold from the early 1990s, replaces the prediction with an experiment. A gene is subjected to repeated rounds of three steps: (1) the generation of a library of variants by random mutation or recombination; (2) the expression of the variants and the identification of those with improved properties by screening or selection; (3) the use of the best variants as templates for the next round. It has the same elements as natural evolution (diversification, selection, amplification), with the difference that the investigator defines the fitness. The goals are those of Table 18.2.1.

Typical goals of enzyme engineering, with an example of each.

| Goal | Example |
|---|---|
| Higher activity | Activity on a bulky, non-natural substrate of a drug intermediate |
| Selectivity | Inverting or raising the enantioselectivity; changing the site of hydroxylation |
| Stability | Thermostability (higher process temperature), tolerance of organic solvent or of high substrate concentration |
| Substrate scope | Accepting a substrate similar to the natural one |
| New reaction | A reaction that has no natural analog (Section 18.3) |

In an early demonstration, subtilisin E was evolved for activity in a high concentration of the organic solvent dimethylformamide: after a few rounds of random mutagenesis and screening, the variant was about 250-fold more active than the wild type in 60% dimethylformamide.

*Diversity.* The library is created from the template gene by one of the following methods. Error-prone PCR uses a polymerase without proofreading with manganese ions and unbalanced nucleotide concentrations, which gives one to five amino-acid changes per gene ([7.2.5](/7.2.5) for PCR itself); mutator strains lacking DNA repair (mutS, mutD, mutT) and nucleoside analogs and chemical mutagens are also used. Saturation mutagenesis randomizes chosen positions with degenerate primers, usually with NNK codons (N is any base, K is G or T), which cover all 20 amino acids with 32 codons and one stop codon. DNA shuffling (Stemmer, 1994) fragments homologous genes with DNase, lets the fragments anneal and prime each other, and reassembles chimeric full-length genes by PCR: recombination combines beneficial mutations from different parents and removes harmful ones, and it is therefore an important complement to point mutations; it needs a sequence identity high enough that fragments from different parents pair, and otherwise they anneal with fragments of the same parent.

The library has to be large enough to cover the diversity that is designed. If a library contains $V$ equally likely variants, the number of clones $N$ that must be screened to see any chosen variant with probability $P$ is

**Formula 18.2.1 (Library size for a given coverage)**

$$
N = \frac{\ln(1 - P)}{\ln(1 - 1/V)} \approx V \ln\frac{1}{1-P}.
$$

**Example 18.2.1** For saturation at $k$ positions with NNK codons, $V = 32^k$. For $k = 2$, $V = 1024$ and the coverage of 95 % needs $N \approx 3\,V \approx 3000$ clones, which fits into a few microtiter plates. For $k = 3$, $V = 32{,}768$ and $N \approx 98{,}000$, which requires a high-throughput assay. For $k = 5$, $V = 3.4 \times 10^{7}$ and $N \approx 10^{8}$, beyond any screen based on plates and within the reach only of a selection or of sorting. This is the reason why a large number of positions is changed in a stepwise manner and not all at once.

:::

*Screening and selection.* In a screen, each variant is individually assayed, and in a selection, the property is linked to survival of the cell or to a physical separation of the gene. The difference defines the throughput. Assays in 96- or 384-well plates with a chromogenic or fluorogenic substrate test $10^{3}$ to $10^{4}$ variants a day. Flow cytometry with a fluorescent product that stays in the cell, or droplet microfluidics in which a single cell and its substrate are enclosed in a droplet of an emulsion, reaches $10^{6}$ to $10^{8}$ variants. Selections work on libraries limited only by the efficiency of transformation, for example growth of an auxotroph that needs the product of the reaction, or the display methods of [6.6.16](/6.6.16), in which an mRNA-displayed library of $10^{13}$ to $10^{15}$ molecules is far beyond screening: $10^{15}$ variants tested at $10^{4}$ per second would take 3000 years. The rule, formulated by Arnold, is that one gets what one screens for. A screen on a surrogate substrate (a chromogenic ester in place of the actual compound) often produces an enzyme that is good at the surrogate and unchanged on the target, and the assay should resemble the intended reaction as closely as the throughput permits.

*Fitness landscapes.* The sequence of the enzyme is a point in a space of dimension equal to the number of residues, and fitness is a function on that space. Beneficial mutations are rare, most are neutral or harmful, and the effect of one mutation depends on the others (epistasis). Directed evolution is therefore a walk on a rugged landscape, and a greedy walk by single steps ends at the nearest local optimum. The simulation below uses two abstract coordinates and a landscape of four peaks.

![Directed evolution on a model fitness landscape (see the script for the parameters). (a) Three runs from the same start with a library of 100 variants per round: each follows the first improvement it finds and ends on a different peak. (b) The fraction of 100 independent runs that reach the global peak after 10 rounds grows with the library size.](./plots/fitness-landscape.py)

The practical lessons are those of the experiment: use a good starting point (an enzyme with even a weak activity on the target reaction; evolution improves existing activity much more easily than it creates a new one); the many mutations that stabilize the protein give the room for activity-enhancing, destabilizing mutations later; and combine mutations by recombination or by testing combinations of beneficial single mutants, since the best variants of a round are often not additive. Weak, promiscuous side activities of natural enzymes are therefore natural starting points.

### 18.2.3. Computational Design

If the structure of a catalytic site could be designed, activity could be created from scratch. The approach is to build the transition state of the reaction in a quantum-chemical model, to arrange catalytic groups around it (a theozyme), and to search protein scaffolds in which backbone and side chains can hold this arrangement (Rosetta, Baker and coworkers). Enzymes for the Kemp elimination, a retro-aldol reaction and a Diels–Alder reaction were designed by this method from 2008 onward. The first designs were weak, with catalytic efficiencies $k_{\mathrm{cat}}/K_{\mathrm{M}}$ of only $1$ to $10^{2}\,\mathrm{M^{-1}\,s^{-1}}$, orders of magnitude below the typical natural enzyme ($\sim 10^{5}\,\mathrm{M^{-1}\,s^{-1}}$). They were then improved by directed evolution; the Kemp eliminase HG3.17 reached $2 \times 10^{5}\,\mathrm{M^{-1}\,s^{-1}}$, and its crystal structures showed that the evolved enzyme positions the catalytic base and the substrate more precisely than the design, a statement about the precision that catalysis demands.

Deep learning has changed the field since 2020. The accuracy of structure predictions ([7.6.15](/7.6.15)) allows a designed sequence to be tested computationally before it is made, generative models (diffusion models for backbones, inverse-folding networks for sequences) design scaffolds around a given active-site geometry, and designs of enzymes that are active without laboratory evolution, have been reported (2025). For the Kemp elimination, a first design reached $k_{\mathrm{cat}}/K_{\mathrm{M}} = 1.3\times10^{4}\,\mathrm{M^{-1}\,s^{-1}}$ and exceeded $10^{5}\,\mathrm{M^{-1}\,s^{-1}}$ after one further designed substitution, without library screening (Fleishman and coworkers). Designed serine hydrolases with a Ser–His–Asp triad (Baker and coworkers, 2025) reached $k_{\mathrm{cat}}/K_{\mathrm{M}}$ up to $2\times10^{5}\,\mathrm{M^{-1}\,s^{-1}}$ on an activated ester, with low turnover ($k_{\mathrm{cat}}\approx0.06\,\mathrm{s^{-1}}$) and crystal structures close to the design models; efficient peptide-bond cleavage remains out of reach. The design of a catalyst for a new reaction by computation alone remains a research problem.

### 18.2.4. Machine Learning in the Evolution Cycle

A different use of learning is to make the experimental cycle more efficient. The sequence–activity data from a screened library are used to train a model that predicts the activity of variants that were not tested, usually on top of a representation from a **protein language model** or from the structure. In each round the model proposes the variants that are expected to be best (or whose test is most informative), these are made and measured, the model is retrained, and the cycle repeats ("machine-learning-guided" or "active-learning-assisted" directed evolution). The gain is greatest where epistasis makes the landscape rugged and where the combinations of several mutations are many, because the model can propose a combination of mutations that a greedy walk would not find; it needs far fewer variants per round than an unguided search, but not zero data. A related approach predicts the effects of mutations without any data from the protein under study (zero-shot) from the evolutionary statistics of its natural homologs, which are used to avoid destabilizing substitutions, as in [7.8.17](/7.8.17).

## 18.3. Reactions That Nature Does Not Use

If an enzyme can be evolved to perform a reaction that it does not do in nature, the scope of biocatalysis is limited by the imagination of the chemist. A first approach gives enzymes that catalyze reactions already known in small-molecule chemistry, with a metal or a cofactor, and uses the protein as the environment that controls selectivity.

### 18.3.1. Heme Proteins: Carbene and Nitrene Transfer

The iron of heme is the catalyst in cytochrome P450 for the activation of dioxygen. The same iron porphyrin catalyzes, in small-molecule chemistry, the transfer of a carbene from a diazo compound to an alkene, and the reaction takes place in a protein. The iron attacks the diazo carbon, nitrogen is lost, and an iron carbene results; its carbon is transferred to the C=C bond (cyclopropanation) or inserts into an N–H, S–H or Si–H bond.

![Cyclopropanation by a heme protein. The iron porphyrin (Por) attacks ethyl diazoacetate and nitrogen leaves to give an iron carbene (top); the carbene is transferred to styrene to give the cyclopropane (bottom).](./plots/carbene-transfer.py)

The free heme catalyzes the reaction without selectivity and with few turnovers, because the carbene and the iron are not protected, and water and oxygen interfere. In engineered P450 and myoglobin variants the active site has been reshaped by directed evolution, so that the cyclopropane forms with high diastereo- and enantioselectivity and with many turnovers (Arnold, 2013, with a cytochrome P450 in which the axial cysteine ligand of the iron was replaced by serine, a variant called P411). The reaction was extended to nitrene transfer (intramolecular and intermolecular C–H amination and aziridination), to the formation of carbon–silicon bonds by a cytochrome c (a bond that is not found in biology; Kan, Arnold, 2016) and to carbon–boron bonds. Each of these is a transformation of small-molecule chemistry, and the contribution of the enzyme is the control of the stereochemistry and of the reactive intermediate in a protein pocket.

```smiles
CC1CCC2C(C)C(=O)OC3OC4(C)CCC1C32OO4 artemisinin
Fc1cc(F)c(cc1F)CC(=O)CC(=O)N1CCn2c(C1)nnc2C(F)(F)F prositagliptin ketone
N[C@H](CC(=O)N1CCn2c(C1)nnc2C(F)(F)F)Cc1cc(F)c(F)cc1F sitagliptin
```

### 18.3.2. Artificial Metalloenzymes

Not every metal catalyst of small-molecule chemistry can be built from a heme. Transition-metal catalysts (Rh, Ir, Ru, Pd, Cu; [6.5.29](/6.5.29)) catalyze hydrogenation, metathesis, cross-coupling and C–H functionalization, which no natural enzyme performs.

**Definition 18.3.1 (Artificial Metalloenzyme)** An **artificial metalloenzyme** is a hybrid catalyst of a protein and a non-natural metal cofactor, in which the protein provides a chiral second coordination sphere that controls the activity and selectivity of the metal.

Three anchoring strategies are used. In supramolecular anchoring, the cofactor carries a tight-binding ligand, as in the pair of a biotinylated metal complex and streptavidin first described by Whitesides in 1978 (a rhodium diphosphine in avidin for hydrogenation) and developed by Ward for hydrogenation, transfer hydrogenation and C–H activation with Rh, Ir and Ru cofactors. In covalent anchoring, a reactive group of the ligand (maleimide, haloacetamide) forms a bond to a cysteine of the protein ([6.6.2](/6.6.2#sec-2.2.2)). In dative anchoring, a metal binds directly to side chains, as for the replacement of the heme iron in myoglobin by an iridium porphyrin that catalyzes carbene insertion into C–H bonds (Hartwig, 2016), or a metal-binding non-canonical amino acid such as bipyridylalanine introduced by genetic code expansion ([6.6.3](/6.6.3#sec-3.4)) forms a site at the position wanted (Roelfes). Directed evolution then optimizes the protein around the cofactor, as for the natural enzyme. The expected advantages are the combination of a broad reaction range and an enantioselective environment, and a catalyst for bioorthogonal reactions inside cells. The practical problem is the stability of the cofactor in the cytosol, where glutathione at millimolar concentration deactivates many metal complexes, which has led to work in the periplasm and in vitro.

### 18.3.3. Photoenzymes

Light-driven catalysis can be used to overcome the limit of the ground-state chemistry of the enzyme. Natural photoenzymes are few (DNA photolyase, protochlorophyllide oxidoreductase, and the fatty acid photodecarboxylase of algae, a flavoprotein that converts fatty acids to alkanes with blue light). Flavin-dependent ene-reductases, whose natural function is the reduction of C=C bonds, were found to catalyze radical reactions (dehalogenation, hydroalkylation) when the bound flavin is photoexcited (Hyster, from 2016), with an enantioselectivity set by the protein. A designed photoenzyme with a genetically encoded benzophenone as a triplet sensitizer catalyzes [2+2] photocycloadditions (Green, 2022). The photochemistry is that of [6.3.17](/6.3.17#sec-17.2) and of [6.5.31](/6.5.31), and the protein sets the stereochemistry of the radical or excited-state intermediate that cannot be controlled in solution.

## 18.4. Industrial Biocatalysis

Several applications show how the preceding methods change a process.

*Sitagliptin.* The antidiabetic drug sitagliptin (a DPP-4 inhibitor) is a $\beta$-amino acid derivative with one stereocenter. The original manufacturing process hydrogenated an enamine with a rhodium catalyst at high pressure; the product needed a purification to remove rhodium and to raise the enantiomeric excess. The biocatalytic replacement converts the prochiral ketone directly into the (R)-amine with an $\omega$-transaminase and isopropylamine as the amino donor (Savile, Merck and Codexis, 2010). The starting enzyme, an (R)-selective transaminase, had no detectable activity on the bulky ketone; the pocket was enlarged by structure-guided design, and eleven rounds of directed evolution gave a variant with about two dozen substitutions that works at a substrate concentration of $200\,\mathrm{g\,L^{-1}}$ in 50 % dimethyl sulfoxide at 40 °C and gives the amine with an enantiomeric excess above 99.9 %. The equilibrium constant of a transaminase reaction with isopropylamine is close to 1, so that the conversion is limited unless it is displaced. With $K = 1$ and a donor-to-ketone ratio $r$ the equilibrium conversion is $r/(1+r)$, which is 91 % at $r = 10$; the volatile acetone is removed by a stream of nitrogen, and the conversion approaches completion.

*Statins.* The chiral diol side chain of atorvastatin is made from a ketoreductase (with glucose dehydrogenase to regenerate NADPH) and a halohydrin dehalogenase that installs the nitrile group, both engineered. For simvastatin, the acyltransferase LovD, from the lovastatin pathway, attaches the 2,2-dimethylbutyryl side chain to monacolin J, a step that required protection and deprotection in the chemical route.

*Commodity and fine chemicals.* The nitrile hydratase of *Rhodococcus* converts acrylonitrile to acrylamide, a monomer of polyacrylamide, at a scale of the order of $10^{5}$ tonnes a year and under mild conditions; glucose isomerase produces fructose syrups on a scale of millions of tonnes; penicillin G acylase removes the side chain of penicillin G to give 6-aminopenicillanic acid, the building block of semisynthetic penicillins, and the same enzyme can attach new side chains under kinetic control.

*Cascades.* Several enzymes can be combined in one vessel without isolating intermediates, and the thermodynamics of the later steps can pull the earlier ones. The biocatalytic synthesis of the nucleoside analog islatravir is a cascade of nine enzymes, five of them engineered, that converts an achiral substrate (2-ethynylglycerol) in one pot (Huffman et al., 2019). The measure by which such processes are compared with chemical routes is the mass of waste per mass of product, the E factor, and the usual finding is that the enzymatic route uses fewer steps, no heavy metal, and water as the main solvent.

## 18.5. Synthetic Biology

### 18.5.1. An Engineering View of Biology

The term **synthetic biology** has been used since 1912 (Leduc: the construction of living forms with chemistry and physics) and again since the 1970s for recombinant DNA, but the present field began around 2000, with the first synthetic gene circuits, and had its first international conference in 2004. It is the engineering of biology: the synthesis of biological systems with functions that do not exist in nature, from the design of parts, devices and systems at levels from molecules to cells and organisms. Three aims are usually named. One is to understand: what cannot be built is not understood, and the synthesis of a circuit tests whether the model of a natural network has all the relevant parts. The second is to use cells as machines for production, sensing and therapy. The third is the creation of artificial cells.

Its relation to systems biology is complementary. Systems biology proceeds from the top down, from omics data to a model of an existing system ([7.9.15](/7.9.15)); synthetic biology proceeds from the bottom up, by building a system from characterized components and comparing it with the prediction of the model. The engineering ideal is standardization: characterized parts (promoters, ribosome binding sites, terminators, coding sequences) that can be combined with known behavior, abstraction levels (parts, devices, systems) that let a designer work without the details below, and a cycle of design, build, test and learn. The build step is chemistry and enzymology: oligonucleotides are made by phosphoramidite synthesis ([6.5.33](/6.5.33#sec-33.9.4)) and assembled by enzymes into genes, plasmids and genomes (Gibson assembly uses a 5′ exonuclease, a polymerase and a ligase in one isothermal reaction; Golden Gate assembly uses type IIS restriction enzymes).

### 18.5.2. Genetic Circuits

**Definition 18.5.1 (Genetic Circuit)** A **genetic circuit** is a set of interacting regulatory genes (promoters, repressors or activators, and their targets) that is built in a cell to give a defined relation between inputs (small molecules, light, other proteins) and outputs (the expression of a reporter or of an enzyme).

Two circuits were published in the same issue of *Nature* in January 2000. The **genetic toggle switch** (Gardner, Cantor and Collins) is formed by two repressors that repress each other: either gene is on and the other off, and the state persists until it is reversed by a pulse of an inducer (IPTG, which inactivates the repressor LacI, or a temperature shift); it is a memory element and a switch with two stable states, a consequence of positive feedback through double negative feedback ([7.6.33](/7.6.33)). The **repressilator** (Elowitz and Leibler) is a ring of three repressors, LacI, TetR and the $\lambda$ repressor cI, in which each represses the next. With an odd number of inversions the feedback is negative, and together with the delay from transcription and translation, and with sufficiently steep (cooperative) repression, it gives sustained oscillations. In a dimensionless model of the mRNA concentrations $m_i$ and the protein concentrations $p_i$ of the three genes,

$$
\frac{\mathrm{d}m_i}{\mathrm{d}t} = -m_i + \frac{\alpha}{1 + p_j^{\,n}} + \alpha_0,
\qquad
\frac{\mathrm{d}p_i}{\mathrm{d}t} = -\beta\,(p_i - m_i), \tag{18.1}
$$

with $j$ the repressor of gene $i$, a Hopf bifurcation appears with increasing Hill coefficient $n$ (the biological analysis is in [7.9.16](/7.9.16)). The numerical solution reproduces the oscillations and the bifurcation.

![The repressilator model of Eq. (18.1) with $\alpha = 216$, $\alpha_0 = 0.216$ and $\beta = 0.2$. (a) Protein levels for $n = 2$; the three repressors oscillate in sequence. (b) The amplitude of the oscillation after the transient as a function of the Hill coefficient $n$: below $n \approx 1.5$ the oscillations decay.](./plots/repressilator.py)

In the experiment in *Escherichia coli*, the oscillations of a fluorescent reporter had a period of a few hours, longer than the cell cycle, and were irregular, since the cells oscillated out of phase and the amplitude fluctuated with the noise of gene expression; later oscillators with an added positive feedback were more regular. Logic gates were built from repressors in the same way (a NOR gate is two promoters in parallel that both drive a repressor), and circuit design software now compiles a truth table to a set of repressors in *E. coli*. The sensors in such circuits are chemical: promoters induced by small molecules, quorum-sensing molecules, riboswitches (aptamers, [6.6.16](/6.6.16)) and light-sensitive proteins, so that the tools of [6.6.7](/6.6.7) and [6.6.8](/6.6.8) are the input interface of the cell. In one example, a fusion of a cyanobacterial photoreceptor to a bacterial sensor kinase gave a lawn of bacteria that formed a dark image of a projected pattern (Levskaya, 2005).

Circuits are not modular in the way that electronic components are. Each part draws on the common pool of polymerases and ribosomes (burden), changes the growth rate, interferes with the host, and is affected by the context of the surrounding sequence. A circuit is a population of dividing, mutating cells, and cells that lose the function, being faster, take over the culture.

### 18.5.3. Metabolic Engineering and Artemisinin

**Definition 18.5.2 (Metabolic Engineering)** **Metabolic engineering** is the directed modification of the metabolic network of a cell, by the introduction of heterologous enzymes and the changing of the expression of native ones, to increase the production of a chosen compound or to produce a new one.

Metabolic engineering existed before synthetic biology as the improvement of strains by mutation and screening (the production of citric acid, amino acids, antibiotics). The synthetic-biology approach picks enzymes from different organisms, assembles them as a pathway with standardized parts, and tunes the expression of each step. The case that made the field known is artemisinin, the antimalarial sesquiterpene lactone with an endoperoxide bridge, from the plant *Artemisia annua* (Nobel Prize in Physiology or Medicine 2015 for Tu Youyou). The plant source is limited and variable in content, and the price follows the harvest, while malaria kills hundreds of thousands of people a year.

```mermaid
flowchart LR
  A[Glucose] --> B[Acetyl-CoA]
  B --> C[Mevalonate pathway]
  C --> D[Farnesyl diphosphate]
  D -->|amorphadiene synthase| E[Amorpha-4,11-diene]
  E -->|CYP71AV1 and reductase| F[Artemisinic acid]
  F -->|chemical steps| G[Artemisinin]
  D -.->|squalene synthase, repressed| H[Sterols]
```

The engineered yeast (*Saccharomyces cerevisiae*) overexpresses the enzymes of the mevalonate pathway that supply farnesyl diphosphate (introduced first in *E. coli* from yeast genes by Martin, Keasling and coworkers in 2003), reduces the competing branch to sterols (squalene synthase is expressed from a repressible promoter), and carries the amorphadiene synthase from the plant, which cyclizes farnesyl diphosphate to amorpha-4,11-diene. A plant cytochrome P450, CYP71AV1, with its reductase partner and cofactors, oxidizes the methyl group in three steps to the carboxylic acid. The titer of artemisinic acid rose from about $100\,\mathrm{mg\,L^{-1}}$ in the first strain (2006) to $25\,\mathrm{g\,L^{-1}}$ in an optimized fermentation process (Paddon, 2013). The last stage is chemical: the acid is reduced to dihydroartemisinic acid, which is oxidized by singlet oxygen in a photochemical ene reaction ([6.3.17](/6.3.17#sec-17.2)) to a hydroperoxide that rearranges and reacts with triplet oxygen in an acid-catalyzed cascade to the endoperoxide. Artemisinic acid is more easily made than the endoperoxide, which would require the cell to handle a reactive peroxide.

```smiles
C[C@@H]1CC[C@@H]([C@H]2[C@H]1CCC(=C2)C)C(=C)C(=O)O artemisinic acid
```

The process was transferred to an industrial scale in 2013, but the price of plant-derived artemisinin fell, and the semisynthetic route was no longer competitive and was discontinued: a technical success that illustrates how much of the success of such a process depends on cost.

The comparison with chemical synthesis summarizes the choices.

| | Pathway in a cell | Chemical synthesis |
|---|---|---|
| Steps | many enzymes act in sequence, each highly selective; some steps in one enzyme that would need several reactions | each step chosen independently, protecting groups |
| Intermediates | not isolated, no purification | isolated and purified |
| Starting material | sugar, cheap | petrochemicals or natural products |
| Limits | toxicity of intermediates to the host, balance of cofactors, genetic stability over long fermentations, export of the product | yield loss over many steps, stereocontrol, waste |

Other examples show the range. Bio-based 1,3-propanediol and 1,4-butanediol are produced industrially by engineered bacteria; in 2015, yeast strains that carry some twenty enzymes from plants, bacteria and rats produced thebaine and hydrocodone from sugar at microgram per liter levels, far from a practical process, which prompted a debate on the regulation of such strains. The biosynthetic logic of natural products (polyketide and nonribosomal peptide assembly lines) that provide pathways to engineer is treated in [6.6.14](/6.6.14).

### 18.5.4. Minimal and Synthetic Genomes

How many genes does a cell need? The question motivates three approaches. In the top-down approach, genes of an existing cell are removed until it ceases to grow. The smallest genomes of independent cells are those of mycoplasmas such as *M. genitalium* (about 580 kb, with 482 protein-coding genes). In the bottom-up approach, a cell is assembled from molecules, as in protocells made from lipid vesicles that contain a minimal RNA or a cell-free expression system with purified components. A third approach is to write the genome of an organism chemically.

**Definition 18.5.3 (Minimal Genome)** A **minimal genome** is the smallest set of genes that supports the replication of a cell under defined laboratory conditions; essential genes are identified by systematic disruption (transposon mutagenesis) and confirmed by building a genome that contains only them.

The Venter Institute synthesized the 1.08 Mb genome of *Mycoplasma mycoides* from oligonucleotides, assembled it in yeast from fragments by homologous recombination, and transplanted it into a recipient cell of a related species, whose own genome was lost (JCVI-syn1.0, 2010). A reduced genome designed on the basis of transposon mutagenesis and rebuilt in cycles gave JCVI-syn3.0 (2016), a cell that grows with 473 genes and a genome of 531 kb, of which 149 genes could not be assigned a function: even for the simplest cell, the function of a large part of the genes is unknown. A recoded genome shows what chemical synthesis adds. The *E. coli* strain Syn61 (Fredens et al., 2019) carries a 4 Mb genome synthesized with the redundancy of the genetic code removed: two serine codons and a stop codon were replaced throughout by synonymous codons, so that the cell uses 61 codons. Deleting the cognate tRNAs and release factor gives free codons that can be assigned to non-canonical amino acids ([6.6.3](/6.6.3#sec-3.4.1)) and makes the cell resistant to viruses, which depend on the standard code. The yeast synthetic genome project Sc2.0 has redesigned and built most of the chromosomes of *S. cerevisiae*, with inducible recombination sites for the rearrangement of the genome.

Bottom-up cells are less advanced. Liposomes that contain a reconstituted translation system (the PURE system) express genes but do not yet divide autonomously, and protocells from fatty-acid vesicles and templated RNA replication (Szostak) address the question of how cells originated ([7.2.23](/7.2.23)).

### 18.5.5. Risks and Governance

The ability to write genomes poses questions of safety and governance. A virus (poliovirus, 2002) was made from synthetic DNA following its published sequence, and the knowledge that is useful for therapeutics is also useful for pathogens. Organisms that leave the laboratory may alter ecosystems, and so engineering of biological containment is part of design: dependence on a non-canonical amino acid, which is not found in nature, makes the cell unable to grow outside the laboratory; a recoded genome interrupts the exchange of genes with natural organisms. The synthesis of mirror-image proteins and nucleic acids ([6.6.3](/6.6.3#sec-3.2.4)) has led to a more fundamental concern: in 2024, a group of scientists warned against the construction of bacteria composed of mirror-image biomolecules, which would not be recognized by the immune system or by predators and phages and could not be controlled by existing defenses, and proposed not to build them. Screening of orders for DNA synthesis against sequences of dangerous pathogens, national and institutional review, and education are the instruments in use; these questions are a part of the field, not an addition to it ([7.13.29](/7.13.29) discusses regulation of engineered organisms in agriculture).

## Summary

- Biocatalysis (Definition 18.1.1) offers chemo-, regio- and stereoselectivity in water; its limits are substrate scope, stability and cofactors, and cofactors are used catalytically with a regenerating enzyme (Example 18.1.1). Kinetic resolution is limited to 50 % yield; asymmetric synthesis is not.
- Directed evolution uses diversification (error-prone PCR, saturation mutagenesis, DNA shuffling), screening or selection, and iteration; the library size needed grows exponentially with the number of positions (Formula 18.2.1, Example 18.2.1), and one gets what one screens for. The fitness landscape is rugged, so a greedy walk stops on local optima.
- Computational design creates active sites from scratch but typically needs laboratory evolution to reach natural efficiencies; machine learning reduces the experiments per round and predicts mutational effects from protein language models.
- Enzymes can be made to do reactions that nature does not: carbene and nitrene transfer by heme proteins, artificial metalloenzymes (Definition 18.3.1) with non-natural cofactors, photoenzymes.
- Industrial examples: sitagliptin by an evolved transaminase (equilibrium displaced by removing acetone), statin intermediates, acrylamide, penicillin acylase, the islatravir cascade.
- Synthetic biology builds genetic circuits (Definition 18.5.1) such as the toggle switch and the repressilator (Eq. (18.1)), engineers metabolism (Definition 18.5.2; artemisinic acid in yeast followed by chemical steps), and writes minimal and recoded genomes (Definition 18.5.3); the engineering of living systems raises safety and governance questions that are part of the design.

## Questions

1. A transaminase converts a ketone to an amine with isopropylamine as the donor, and the equilibrium constant is $K \approx 1$. What conversion is reached at equilibrium with a 10-fold and a 50-fold excess of the donor, and how does removal of acetone help?

   **Answer** For $\ce{ketone + iPrNH2 <=> amine + acetone}$ with initial donor-to-ketone ratio $r$ and no product at the start, the conversion $x$ obeys $K = x^{2}/[(1-x)(r-x)]$. For $K = 1$ this gives $x = r/(1+r)$: 91 % for $r = 10$ and 98 % for $r = 50$. A large excess of the cheap donor therefore pushes the reaction, but a ratio of 50 is costly and raises the viscosity and the ionic strength. Acetone is volatile; stripping it with a gas stream or reduced pressure removes a product from the equilibrium, so that the conversion rises above the value for a closed system, to completion if the removal is efficient, with a smaller excess of donor. This is the same principle as the use of an excess of a reagent or the removal of water in the synthesis of an ester.

2. A screen for enantioselective hydrolysis uses the *p*-nitrophenyl ester of the racemic substrate and measures the release of *p*-nitrophenolate in a plate reader. Why is this a poor primary screen for enantioselectivity, and how would you change it?

   **Answer** The absorbance gives the sum of the rates for both enantiomers, so it does not distinguish a more active enzyme from a more selective one. Also, the *p*-nitrophenyl ester has a different leaving group than the real substrate and the rate of the acylation step may differ, so hits can be good only for the surrogate. A better design is to use the two pure enantiomers in separate wells (or pseudo-enantiomers marked with two different reporters, one enantiomer producing a chromophore and the other a fluorophore, in the same well), and to measure the ratio of the rates; the hits are then confirmed with the real substrate by chiral chromatography or mass spectrometry, whose throughput is lower but which measures the selectivity directly.

3. For $k$ positions randomized with NNK codons, how many clones are needed for 95 % coverage? Explain why most protocols randomize two or three positions at a time and iterate.

   **Answer** $N \approx 3 \times 32^{k}$ from Formula 18.2.1: 3000 for $k = 2$, 98,000 for $k = 3$, $3 \times 10^{6}$ for $k = 4$ and $10^{8}$ for $k = 5$. A screen in plates tests thousands of variants, so two positions can be covered completely, three only with an assay that tests $10^{5}$ clones, and more positions are out of reach. A stepwise approach that randomizes a few sites of the active site per round (iterative saturation mutagenesis), takes the best variant as the template for the next sites, and uses reduced codon sets (for example, those that encode only 12 amino acids instead of 20) keeps the library within the screening capacity; the price is that it follows a single path on the landscape and can miss combinations that are good only together (epistasis).

4. Why does the repressilator oscillate while a ring of two mutually repressing genes (the toggle switch) does not? What would change if the repression had a Hill coefficient of 1?

   **Answer** A ring of two repressors is a double negative feedback, which is a positive feedback: it amplifies a difference and settles in one of two stable states. A ring of three has an odd number of repressions, so a change comes around as a negative feedback, which in a system with delay (transcription, translation, protein lifetime) overshoots and gives a limit cycle. The model of Eq. (18.1) shows that the delay alone does not suffice: with a Hill coefficient $n \lesssim 1.5$ the steady state is stable and perturbations decay, since a gradual response to the repressor concentration is not enough to provide the gain around the loop that is needed for the instability. A sigmoidal response with $n \ge 2$ is obtained by cooperative binding of the repressor to the promoter, by multimerization, or by sequestration, and is a design criterion for a repressor.

5. In the production of artemisinic acid in yeast, the titer is limited by the flux through farnesyl diphosphate. Name three engineering measures that raise the flux, and explain why the last step to artemisinin was left to chemistry.

   **Answer** (i) Overexpress the rate-limiting enzymes of the mevalonate pathway (the truncated HMG-CoA reductase) so that more acetyl-CoA reaches farnesyl diphosphate. (ii) Repress the competing branch, squalene synthase, which diverts farnesyl diphosphate into sterols, with a promoter that is switched off during production. (iii) Increase the supply of cofactors and of the P450 partners (the reductase, cytochrome $b_5$) so that the oxidation of amorphadiene to the acid does not become the bottleneck, and balance the expression of the pathway genes by promoter and copy-number tuning to avoid the accumulation of toxic intermediates. The conversion of the acid to artemisinin needs a singlet-oxygen reaction that is easily done with light, a photosensitizer and oxygen in a reactor, but is not a reaction the host can perform without damage to itself; the chemical step is simple and cheap, and so the division between the cell and the flask uses each where it is better.
