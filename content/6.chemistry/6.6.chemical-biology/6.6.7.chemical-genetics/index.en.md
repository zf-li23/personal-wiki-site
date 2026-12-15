---
title: Chemical Genetics
description: "Using small molecules as perturbations to study protein function: forward and reverse chemical genetics, phenotypic screens and target identification, the imatinib story, bump-and-hole engineering of kinases, chemically induced dimerization and the quantitative side of academic high-throughput screening (Z′ factor, selectivity windows, PAINS and probe criteria)."
---

Classical genetics asks what a gene does by breaking it and watching what happens. Chemical genetics asks the same question of a *protein* and replaces the mutation by a molecule: a compound that binds a protein and changes its activity acts on a time scale of minutes, can be removed again, can be dosed continuously and does not require the organism to survive without the protein for weeks. The price is that nature does not hand out selective ligands as it hands out mutants: every compound must be found, characterized and distrusted. This chapter is about the chemistry and the logic of that exchange. It opens the second block of the course, in which the perturbation tools are used to *intervene* in cells after the analytical tools of [6.6.4](/6.6.4)–[6.6.6](/6.6.6) have shown what is there. The biological background (how genetic screens are designed, what a kinase does in a signaling cascade) is in [7.4.1](/7.4.1), [7.4.19](/7.4.19) and [7.1.15](/7.1.15); here the questions are what a small molecule can and cannot establish, how a compound is tied to its target, how the protein can be engineered to fit the molecule, and how to avoid being fooled by a screen. Libraries and their design are the subject of [6.6.14](/6.6.14), and the optimization of hits into drugs that of [6.6.15](/6.6.15); the proteomic methods that identify targets are developed in [6.6.5](/6.6.5).

## 7.1. From Genetic to Chemical Perturbation

### 7.1.1. What a Compound Offers

A mutation is a perturbation applied to the genome: it changes every later copy of the protein, in every cell, from the moment it is made. A small molecule that binds the protein perturbs the protein itself. The two kinds of perturbation differ in ways that determine which questions each can answer.

**Definition 7.1.1 (Chemical Genetics)** The use of small molecules to perturb the function of proteins in cells or organisms and to infer biological function from the resulting phenotype, in the way classical genetics uses mutations, is called **chemical genetics**. The compound plays the role of the allele, its target that of the gene, and the dose that of the allelic series.

| Property | Genetic perturbation (mutation, knockout, knockdown) | Chemical perturbation (small molecule) |
|---|---|---|
| Acts on | gene, transcript or protein level (removes the protein) | the protein as it is, usually one activity of it |
| Onset | hours to days (protein turnover, compensation) | seconds to minutes (diffusion and binding) |
| Reversibility | permanent or slowly reversible | reversible by washout (unless the compound is covalent) |
| Dose control | all or nothing, or a few alleles | continuous, a full **dose–response** curve |
| Redundant genes | each paralog must be removed separately | a ligand that fits a conserved site hits several paralogs at once |
| Domains | removes all functions of the protein, including scaffolding | removes catalytic or binding activity only, the protein stays |
| Applicable to | organisms with genetic tools | any cells, tissues, animals, including patients |
| Main weakness | genetic compensation, lethality, slow | selectivity: every compound binds more than one protein |

The first three rows explain why the approach is attractive for processes that are fast (a phosphorylation wave, a mitotic spindle) or essential (the protein whose loss kills the cell before one can look at it). The comparison of the last two rows is the one to remember: a genetic perturbation is selective by construction and ambiguous in its effect, a chemical perturbation is clean in its effect and ambiguous in its target. Everything in this chapter follows from that.

Chemical genetics is therefore not a replacement for genetics but a complement, and the best arguments combine both: a compound produces a phenotype, deleting its putative target reproduces it, and a mutation in the target abolishes the response to the compound (Section 7.2.3).

### 7.1.2. Forward and Reverse

Genetics runs in two directions ([7.4.1](/7.4.1#sec-1.2)). In the *forward* direction one starts from a phenotype and searches for the gene; in the *reverse* direction one starts from a gene and looks for its phenotype. Chemical genetics has the same two directions, and the difference lies in what is held fixed in the screen.

**Definition 7.1.2 (Forward and Reverse Chemical Genetics)** In **forward chemical genetics**, a collection of compounds is screened for the ability to produce a defined phenotype in cells or organisms; the protein through which an active compound acts is identified afterwards. In **reverse chemical genetics**, a protein of interest is chosen first, compounds are screened for binding to it or inhibition of it in a defined assay, and the phenotype of treating cells with the active compounds is studied afterwards.

```mermaid
flowchart LR
  subgraph F[Forward]
    direction LR
    F1[Compound library] --> F2[Phenotypic assay in cells] --> F3[Active compound] --> F4[Target identification] --> F5[Target validated]
  end
  subgraph R[Reverse]
    direction LR
    R1[Protein of interest] --> R2[Binding or activity assay] --> R3[Active compound] --> R4[Cellular phenotype] --> R5[Function of the protein]
  end
```

The two directions have mirror-image risks. A forward screen cannot fail to find something biologically relevant, because relevance is built into the assay, but it ends with an unknown target. A reverse screen has a known target from the start, but gives no guarantee that modulating it matters in a cell. The standard remedy in both cases is the same: connect the compound to the protein *and* the protein to the phenotype with independent experiments.

## 7.2. Forward Chemical Genetics

### 7.2.1. Designing a Phenotypic Screen

**Definition 7.2.1 (Phenotypic Screen)** A **phenotypic screen** tests each compound of a library in a cell-based or organismal assay whose readout is a defined, quantifiable property of the whole system (cell morphology, differentiation marker, reporter-gene expression, viability, localization of a protein) without specifying a molecular target in advance.

A forward chemical genetic project needs three components: a library of compounds, an assay with a quantifiable phenotypic output and a strategy to find the target of the active compounds. The library may be natural products, a collection produced by diversity-oriented synthesis, or a commercial collection ([6.6.14](/6.6.14)). The assay determines the whole outcome; four design decisions matter most.

1. Readout. A reporter (luciferase or fluorescent protein under a pathway-specific promoter) is cheap and robust but reports one pathway. High-content imaging records dozens of morphological features per cell and permits profiling: compounds with the same target or mechanism cluster by their feature vectors, so that a new compound can be assigned a probable mechanism by similarity before any target is known. Cell viability is the least informative readout and the most common source of artifacts.
2. Cell model. The phenotype must be reproduced in the cells used. Differentiation of a cell line, fusion of myoblasts, survival of a cancer line carrying a given driver mutation or the response of a patient-derived organoid are examples. An immortalized line that never expressed the relevant pathway is a screen for nothing.
3. Window and controls. Positive and negative controls fix the dynamic range (Section 7.6.1), and a counter-screen against an unrelated readout removes compounds that are simply toxic or that interfere with the detection chemistry.
4. Concentration. Screens are run at one concentration (typically in the low micromolar range). Compounds active only at far higher concentration are almost always nonspecific, whereas a compound whose activity occurs in the nanomolar range is more likely to be acting on a single high-affinity target.

### 7.2.2. Case: Myoseverin and the Reversal of Muscle Differentiation

Skeletal muscle forms when mononucleated myoblasts stop dividing and fuse into multinucleated myotubes. In regenerating limbs of amphibians, the process runs backwards: myotubes break up into mononucleated fragments that re-enter the cell cycle. A search for small molecules that could induce the same cellular fission in mammalian myotubes screened a library of 2,6,9-trisubstituted purines, built by solid-phase combinatorial synthesis, for compounds that disassembled myotubes derived from a mouse cell line differentiated *in vitro*. One compound caused the fission of the myotubes into mononucleated fragments and was named myoseverin.

```smiles
Cn1cnc2c(NC)nc(NC)nc12 2,6,9-trisubstituted purine (scaffold; the three substituents were varied)
```

The target was found in two steps, which illustrate the economy of forward chemical genetics. Imaging after treatment with myoseverin showed that the microtubule network of the myotubes was disrupted, while the nuclei and other cytoskeletal structures were intact. This suggested tubulin or a microtubule-associated protein. The hypothesis was then tested in a purified system: myoseverin prevented the assembly of microtubules from purified tubulin ([7.3.14](/7.3.14)). The compound is thus an antimitotic of the same general kind as the tubulin binders colchicine and nocodazole, but its effect on myotubes was reversible, and the fragmented cells could be followed after washout. Two lessons carry over. A phenotype can be diagnostic of a pathway (a collapse of the microtubule network points to the cytoskeleton), which reduces the target search from the proteome to a short list of candidates, and a *reversible* phenotype is a property of the chemical approach that has no genetic counterpart.

Monastrol is the other textbook case. It was selected in a screen of a diverse library for compounds that arrest cells in mitosis *without* disrupting the microtubules, and the cells it produced had monopolar spindles. Pursuing the target led to the motor protein Eg5 (a kinesin-5), which pushes the two spindle poles apart; monastrol inhibits it by binding an allosteric pocket. Because the compound arrests mitosis at a defined stage without touching the microtubules, it was the first tool with which the role of Eg5 could be studied acutely, something that tubulin poisons cannot do.

```smiles
CCOC(=O)C1=C(C)NC(=S)NC1c1cccc(O)c1 monastrol
```

**Example 7.2.1 (A synergy screen: the death-receptor agonist bioymifi)** Death receptor 5 (DR5) is a receptor for the cytokine TRAIL that triggers the extrinsic pathway of apoptosis ([7.3.25](/7.3.25#sec-25.4.1)). Some cancer cells resist TRAIL, so that a small molecule that activates DR5 or sensitizes cells to it would be of therapeutic interest. In a screen designed around synergy, a chemical library was tested for compounds that killed cancer cells *in combination with* a Smac mimetic (a compound that antagonizes the inhibitors of apoptosis proteins), because the mimetic lowers the threshold for caspase activation. The active compound, called bioymifi, killed cells by a DR5-dependent extrinsic pathway: cells lacking DR5 or caspase-8 were resistant. The target assignment rested on three kinds of evidence: depletion of the receptor abolished the effect, the compound bound the extracellular domain of DR5 directly, and treatment caused DR5 to aggregate on the cell surface, as TRAIL does. Two lessons are worth drawing out: the assay was designed around a *combination* phenotype, a case of the general principle that the screen can be built to select the biology of interest, and the chain of evidence, each link independent of the previous, is the template for target validation.

:::

### 7.2.3. Target Identification and Validation

An active compound is a hypothesis about a protein. Chemical genetics treats it as one: the target is *proposed* by an identification method and *accepted* only after validation. The methods fall into three families.

- Affinity-based. The compound (or an analog carrying a linker) is immobilized, or carries a handle such as biotin or a photoreactive group; proteins that bind are captured from a cell lysate or from live cells and identified by mass spectrometry. This is the oldest approach (the immunophilin FKBP12 was found as the binding partner of FK506 this way) and the one that most depends on the chemistry: the position of the linker must not interfere with binding, which requires a structure–activity relationship (SAR) known in advance. The chemistry of capture, photo-crosslinking and the quantitative proteomic strategies that separate specific from nonspecific binders is developed in [6.6.5](/6.6.5).
- Without modifying the compound. Binding changes the stability of the protein: thermal proteome profiling and related stability assays detect the target by its shift in melting behavior in cell lysates or intact cells, and need no chemical derivatization ([6.6.5](/6.6.5)).
- Genetic. Resistance is the strongest genetic evidence. Cells are propagated under selective pressure of the compound; resistant clones are sequenced, and a mutation in a single gene that confers resistance identifies the target, often with the binding site, since the mutations that reduce binding without destroying function cluster around the pocket. Genome-wide CRISPR screens do the same without waiting for mutations to arise: knockout of the target or of an activating enzyme confers resistance, knockout of a buffering pathway confers hypersensitivity ([7.2.24](/7.2.24#sec-24.7)).

The criteria for accepting a target are the same in each family and are summarized below.

| Evidence | What it shows | What it cannot show |
|---|---|---|
| Direct binding (affinity capture, thermal shift, biophysics) | the compound engages the protein | that this engagement causes the phenotype |
| Structure–activity relationship parallels binding | potency in cells follows potency on the protein | that no second protein follows the same SAR |
| Inactive close analog does not bind and does not act | the effect is chemotype-specific | on-target action (the analog may also lack permeability) |
| Knockdown or knockout phenocopies the compound | the protein is required for the phenotype | that the compound acts through it |
| Resistance mutation in the target abolishes the response | the compound acts *through* this protein | the mechanism downstream |
| A structurally unrelated compound for the same target phenocopies | the effect is not chemotype-specific | |

No single line suffices, and the argument is strongest when a mutation that blocks binding also blocks the phenotype. This is the logic by which imatinib's resistance mutations later proved its target (Section 7.3.2).

## 7.3. Reverse Chemical Genetics

### 7.3.1. Starting from the Protein

In reverse chemical genetics, the protein is chosen first, usually because a prior genetic or clinical observation implicates it. Compounds are screened for binding or inhibition in a defined assay; the assay may be biochemical (purified enzyme with a fluorogenic substrate, fluorescence polarization or FRET readout for binding, [6.4.10](/6.4.10)) or cell-based (a reporter for the activity of the protein). The screening hits are then optimized for potency and selectivity and finally used in cells ([6.6.15](/6.6.15)). What makes the approach *chemical genetics* rather than drug discovery is the use made of the result: the compound is not an end in itself but a probe with which one asks what the protein does.

Three considerations decide whether a biochemical hit is useful in cells. Its potency on the isolated protein must be matched by activity in cells at a concentration a few-fold above $\mathrm{IC_{50}}$ (Section 7.6.2), which requires permeability and metabolic stability. The competition of the compound with the physiological ligand matters: an ATP-competitive kinase inhibitor with $\mathrm{IC_{50}}$ of $10\,\mathrm{nM}$ measured at micromolar ATP concentration may lose more than a hundred-fold in potency at the millimolar ATP concentrations of a cell ([7.1.9](/7.1.9#sec-9.4.2)). And the selectivity profile determines which conclusions can be drawn at all.

### 7.3.2. Case: Imatinib

Chronic myeloid leukemia (CML) is driven by the Philadelphia chromosome, the product of the reciprocal translocation $\mathrm{t(9;22)}$, which fuses the *BCR* gene to the *ABL1* tyrosine kinase gene ([7.3.26](/7.3.26#sec-26.6.2), [7.4.21](/7.4.21)). The fusion protein BCR–ABL is a constitutively active **protein kinase**; leukemic cells depend on it. That a single activity is both necessary and sufficient made it an ideal target for the reverse approach.

The path to imatinib shows how a screening hit becomes a selective inhibitor by chemistry. A 2-phenylaminopyrimidine lead identified in a protein kinase C screen was a weak inhibitor of several kinases. Medicinal chemistry modified it stepwise: a 3′-pyridyl group at the pyrimidine improved cellular activity; a methyl group *ortho* to the anilino nitrogen reduced the activity against protein kinase C (an increase in selectivity obtained by a single carbon); a benzamide introduced activity against ABL and the receptor kinase PDGFR; and the *N*-methylpiperazine appended to the benzamide improved solubility and oral bioavailability. The final compound inhibited ABL, PDGFR and KIT, but few other kinases, and was approved in 2001.

```smiles
Cc1ccc(NC(=O)c2ccc(CN3CCN(C)CC3)cc2)cc1Nc1nccc(-c2cccnc2)n1 imatinib
```

Structural work later explained the selectivity. Imatinib binds the ATP site of ABL when the kinase is in an *inactive* conformation, with the activation loop folded so that the Asp–Phe–Gly (DFG) motif points out of its active position; this conformation is less conserved among kinases than the active one, and the inhibitor exploits the difference. The relevance for chemical genetics is that selectivity may reside in the conformational state of the protein rather than in the shape of the ATP pocket alone, so that screens against the active form can miss selective inhibitors.

Resistance mutations finished the case from the other side. In patients who relapsed, the leukemic clone often carried a mutation in the ABL kinase domain, the most common at the *gatekeeper* residue, a threonine at position 315 changed to a bulkier isoleucine (T315I). The mutation preserves the catalytic activity and blocks the access of the inhibitor to a pocket behind the gatekeeper. Each such mutation is a genetic proof that the drug acts through ABL, and the pattern recurs in other kinase targets. Second-generation inhibitors (nilotinib, dasatinib) were designed to bind other mutants, and a later compound (ponatinib) was designed for T315I.

## 7.4. Making the Protein Fit the Molecule

Reverse chemical genetics breaks down when the protein belongs to a family of hundreds of closely related members, as the more than five hundred human protein kinases do: no inhibitor is selective against all of them, but an experiment needs to inhibit exactly one. One response is to improve the inhibitor; the other, which turned out to be much more general, is to engineer the protein so that only the engineered version is affected.

### 7.4.1. Bump and Hole

The idea is to introduce a complementary change in both partners, a bump on the ligand and a hole in the protein, so that the engineered pair interacts while neither partner interacts with its natural counterpart.

**Definition 7.4.1 (Analog-Sensitive Kinase)** A **protein kinase** in which a conserved large hydrophobic residue of the ATP-binding pocket (the gatekeeper residue) has been mutated to a small one (glycine or alanine), so that the enlarged pocket accepts a bulky ATP analog or a bulky derivative of a kinase inhibitor that wild-type kinases cannot bind, is called an **analog-sensitive kinase** (as-kinase).

In protein kinases, the gatekeeper (Phe, Met, Thr, or another residue, depending on the kinase) lies at the back of the ATP pocket and controls access to an adjacent hydrophobic pocket. Mutating it to glycine or alanine creates the hole. The *bump* is installed on a general, promiscuous kinase inhibitor such as the pyrazolopyrimidine PP1: a large aromatic group (naphthyl, naphthylmethyl) at position 3 makes 1NM-PP1 and 1NA-PP1, which fit into the enlarged pocket of the as-kinase but clash with the gatekeeper of every wild-type kinase.

```smiles
CC(C)(C)n1nc(-c2ccc(C)cc2)c2c(N)ncnc21 PP1
CC(C)(C)n1nc(Cc2cccc3ccccc23)c2c(N)ncnc21 1NM-PP1
```

The result is a protein–ligand pair that is orthogonal to the rest of the kinome. The same engineered kinase serves two quite different purposes.

1. Inhibition. The cells express the as-allele *instead* of the wild-type allele (by gene replacement, or by CRISPR knock-in at the endogenous locus). Adding the bumped inhibitor inhibits only this kinase, within minutes, and the effect disappears after washout. This produces the "acute, selective loss of one kinase" that a knockout cannot give. The inhibitor does not affect cells carrying the wild-type allele, which provide the control.
2. Substrate identification. The pocket accepts a bulky ATP analog (an $N^6$-substituted ATP, such as $N^6$-benzyl-ATP or $N^6$-furfuryl-ATP) that wild-type kinases cannot use. If the analog carries a labelled $\gamma$-phosphate (radioactive, or a $\gamma$-thiophosphate that is later alkylated to give a handle), the as-kinase labels *its own* substrates in a lysate or a permeabilized cell, in the presence of all the endogenous kinases and the cellular ATP. This is the only general method that assigns a phosphorylation site to one kinase rather than to the family. The chemistry of thiophosphate labelling and enrichment of phosphopeptides is taken up in [6.6.10](/6.6.10).

A bumped covalent variant uses an inhibitor with an electrophile and a kinase in which a nucleophilic cysteine has been introduced near the pocket, so that the pair is selective through the covalent reaction as well as through shape. The design principles are those of covalent inhibition ([7.1.9](/7.1.9#sec-9.4.4)).

The weak point of bump-and-hole engineering is the mutation. Reducing the size of a residue at the center of the ATP site can reduce the stability or the catalytic activity of the kinase, and kinases differ in how well they tolerate it. The rescuing mutations that restore function must be found for each kinase; they are usually located in the N-terminal lobe and compensate for the loss of the large residue. The first attempt on Abl was successful only after the N-terminal lobe of Abl was replaced by that of Src, and later work found that a single compensating mutation, chosen by comparing the pocket of the kinase of interest with its relatives, usually suffices. A second limitation is that the engineered kinase may still bind ATP (so that labelling experiments have a background), which was addressed by additional pocket mutations that reduce the affinity for ATP but not for the bulky analog.

### 7.4.2. Resistance as a Tool

The reverse of an engineered hole is a mutation that confers resistance. In a forward project, a mutation in a candidate target that abolishes binding but leaves function intact is a decisive control: if the cell expressing the mutant is resistant to the compound, the compound acts through that protein. The gatekeeper mutants that appear in patients treated with kinase inhibitors are the clinical version of the same experiment (Section 7.3.2).

## 7.5. Chemically Induced Dimerization

Many cellular events begin when two proteins meet: a receptor kinase dimerizes, a transcription factor binds its partner, a protein is recruited to a membrane. A molecule with two binding sites can bring two proteins together *on demand*.

**Definition 7.5.1 (Chemically Induced Dimerization)** The reversible association of two proteins that is brought about by a small molecule that binds both of them, either simultaneously or by binding one protein and thereby creating a surface for the other, is called **chemically induced dimerization** (CID). The molecule is a *dimerizer*; homodimerizers bring two copies of one protein together, heterodimerizers join two different proteins.

The first dimerizers were synthetic homodimers of FK506 (FK1012), which binds the 12 kDa immunophilin FKBP12: fusing a signaling domain to FKBP12 made its activity depend on the added dimerizer. The rapamycin system is more widely used. Rapamycin is a macrolide of *Streptomyces* that binds FKBP12 with sub-nanomolar affinity; the FKBP12–rapamycin complex then binds the FRB domain of mTOR (about 90 residues), while rapamycin itself binds FRB only with micromolar or weaker affinity. The affinity of the second step is therefore raised by orders of magnitude by the first: the drug creates a composite surface, and the dimerization is *cooperative*.

```smiles
C[C@@H]1CC[C@H]2C[C@@H](/C(=C/C=C/C=C/[C@H](C[C@H](C(=O)[C@@H]([C@@H](/C(=C/[C@H](C(=O)C[C@H](OC(=O)[C@@H]3CCCCN3C(=O)C(=O)[C@@]1(O2)O)[C@H](C)C[C@@H]4CC[C@H]([C@@H](C4)OC)O)C)/C)O)OC)C)C)/C)OC rapamycin
```

For a bivalent inducer $L$ that binds protein $A$ with dissociation constant $K_1$ and protein $B$ with $K_2$, and that binds the second protein with an affinity enhanced by the factor $\alpha$ once the first is bound, the equilibrium amount of ternary complex is

$$
[ALB] = \alpha\,\frac{[A]\,[B]\,[L]}{K_1 K_2},
\tag{7.1}
$$

in which the concentrations are those of the free species. Solving the mass balances gives the curves of the figure. Two features have practical consequences. The ternary complex is formed only in a window of inducer concentration, because at high concentration every protein is saturated by its own molecule of inducer (the hook effect), and the more cooperative the system, the broader and higher the peak. Consequently the concentration of the dimerizer must be titrated, not simply maximized, and the same consideration applies to the bifunctional degraders of [6.6.12](/6.6.12).

![Ternary complex as a function of inducer concentration for four values of the cooperativity factor, with 100 nM of each protein and binary dissociation constants of 10 nM; the complex forms in a window of concentration and falls again at high inducer concentration](./plots/ternary-hook.py)

The use of rapamycin has one drawback: it is itself a potent inhibitor of the mTOR pathway and an immunosuppressant. Two solutions were found by the bump-and-hole principle (Section 7.4.1). *Rapalogs* carry a bump at a position of rapamycin that contacts FRB, and the FRB domain carries a compensating mutation, so that the engineered pair dimerizes while the drug no longer binds mTOR; alternatively the bump is placed to disfavor FKBP12 and an FKBP12 variant with an enlarged pocket (F36V) is used. Other inducible pairs borrow receptors from plants: abscisic acid and the plant hormone gibberellin each induce heterodimerization of their receptors with partner proteins, and have no counterpart in mammalian cells.

CID is used to switch on a protein by bringing it to the membrane or to its substrate, to reconstitute a split enzyme or a transcription factor, to relocate a protein to an organelle and to control the stability of a protein. It is the conceptual predecessor of the chemogenetic methods of [6.6.8](/6.6.8).

### 7.5.1. Chemical Complementation

The three-hybrid arrangement of CID can be turned into a selection: if a hybrid molecule of two ligands (methotrexate joined to dexamethasone, for example) brings together a DNA-binding fusion and an activation-domain fusion, a reporter gene is expressed and the yeast grows. If the linker of the hybrid is cleaved or formed by an enzyme, the reporter changes; the activity of an enzyme becomes the growth of a cell. This *chemical complementation* allows enzymes (glycosidases, lactamases, glycosyltransferases and others) to be screened or evolved by selection, with a library of $10^{7}$ or more variants ([6.6.18](/6.6.18)).

## 7.6. Screening in an Academic Setting

### 7.6.1. Assays and the Z′ Factor

Pharmaceutical screening focuses on targets with large markets and on targets that are fully validated. A target important to biology but without a market (an orphan disease, a tropical disease, a basic regulatory protein) will have no selective ligand unless academic groups discover it; this is the argument for academic screening of $10^4$ to $10^6$ compounds, usually in 384- or 1536-well plates with automated liquid handling.

The assay is the critical element. Formats fall into two groups.

| Format | Typical readouts | Strengths | Weaknesses |
|---|---|---|---|
| Biochemical (purified protein) | fluorescence intensity, fluorescence polarization, time-resolved FRET, absorbance, luminescence | direct, mechanism known, low variance | does not report permeability or cellular context |
| Cell-based reporter | luciferase, $\beta$-galactosidase, fluorescent protein | whole pathway in context, permeability included | indirect; reporter inhibitors score as hits |
| High-content imaging | morphology, translocation, neurite outgrowth, apoptosis | many features per well, profiling possible | expensive, slow analysis |

The quality of an assay is judged by its dynamic range relative to its noise.

**Definition 7.6.1 (Z′ Factor)** For a plate that contains positive-control wells (mean $\mu_{\mathrm{p}}$, standard deviation $\sigma_{\mathrm{p}}$) and negative-control wells ($\mu_{\mathrm{n}}$, $\sigma_{\mathrm{n}}$), the **Z′-factor** is

$$
Z' = 1 - \frac{3(\sigma_{\mathrm{p}} + \sigma_{\mathrm{n}})}{\lvert \mu_{\mathrm{p}} - \mu_{\mathrm{n}} \rvert}.
\tag{7.2}
$$

Equation (7.2) is the ratio of the separation band of the two control populations to the distance between their means: three standard deviations on each side of the mean enclose 99.7 % of a normal population, and $Z'$ is the fraction of the gap that remains between these bands. By convention, $Z' > 0.5$ marks an assay suitable for screening, values between 0 and 0.5 are marginal and a value near zero means the control populations touch. The measure uses only the controls, not the test compounds, so it can be computed before a screen is committed; the screening statistic itself is the deviation of a well from the negative-control distribution (in standard deviations or percent inhibition) and the hit threshold is usually set at three standard deviations, corresponding to a false positive rate of a few per thousand wells, which sets the size of the confirmation effort.

![Control-well distributions for three simulated screening plates with Z′ of about 0.8, 0.5 and 0; the same standard deviations, with the means moved closer together](./plots/zprime.py)

A good Z′ is necessary and not sufficient. It says that the assay can discriminate its controls; it does not say that the controls resemble the hits, nor that the hits are real.

### 7.6.2. Potency, Selectivity and the Usable Window

A confirmed hit is characterized by a dose–response curve, from which the potency ($\mathrm{IC_{50}}$ or $\mathrm{EC_{50}}$, [7.1.9](/7.1.9#sec-9.4.2)) is read by fitting a **Hill equation**. For one site, the fractional occupancy of the target by a ligand at free concentration $c$ is

$$
\theta = \frac{c}{c + K_{\mathrm{d}}}.
\tag{7.3}
$$

Selectivity is the ratio of the dissociation constants for the unintended and the intended target. It is often reported as a bare number ("30-fold selective") but what it means depends on the concentration used. The occupancy of the target is at least $90\,\%$ for $c \ge 9K_{\mathrm{d,on}}$, and the occupancy of the off-target remains below $10\,\%$ for $c \le K_{\mathrm{d,off}}/9$. A concentration with both properties exists only if

$$
\frac{K_{\mathrm{d,off}}}{K_{\mathrm{d,on}}} \ge 81.
\tag{7.4}
$$

Selectivity of $40$-fold, which would be described as good in many papers, leaves no concentration at which the target is nearly saturated and the off-target is nearly free; $1000$-fold leaves a window of more than two orders of magnitude (figure). The threshold in Eq. (7.4) is for the two chosen occupancies; the conclusion that a "selective" compound is selective only in a concentration window is general. It is also the reason why dose–response experiments in cells matter: effects seen only at concentrations much higher than the cellular $\mathrm{IC_{50}}$ cannot be attributed to the target.

![Occupancy of a target (dissociation constant 50 nM) and an off-target as a function of free compound concentration; for 40-fold selectivity no concentration separates the two, for 1000-fold selectivity there is a usable window](./plots/selectivity-window.py)

### 7.6.3. False Positives

Most hits of a primary screen are not what they appear to be. The common mechanisms of artifacts are worth knowing because each is a chemical property of the compound.

- Aggregation. Many organic compounds with high hydrophobicity form colloidal particles of hundreds of nanometers at micromolar concentration, which adsorb proteins and inhibit them nonspecifically. The signature is a steep dose–response and loss of activity in the presence of a small amount of nonionic detergent.
- Interference with the readout. Colored compounds absorb the excitation or emission of a fluorescent assay (the inner-filter effect) and fluorescent compounds raise the background; in a reporter assay the compound may inhibit luciferase itself or stabilize it, which *raises* the signal.
- Reactivity and redox cycling. Electrophiles (Michael acceptors, activated halides, quinones) alkylate cysteines of any protein; compounds such as quinones and catechols generate hydrogen peroxide in reducing buffers and oxidize cysteine residues of the enzyme. The substructures that repeatedly produce such hits across unrelated assays are called pan-assay interference compounds (PAINS), and filters based on them are applied to libraries and hit lists, although a PAINS alert is a warning and not a verdict.
- Impurities and metal contamination. A hit that loses activity when the compound is resynthesized from scratch was an impurity.

The confirmation cascade used against these is standard: resynthesis or repurchase of fresh material, full dose–response, an orthogonal assay with a different detection principle, a counter-screen against an unrelated target with the same readout, and SAR from a few analogs. Compounds that fail any step are discarded.

### 7.6.4. What Makes a Chemical Probe

The last point is a standard of use. A compound used to ask a biological question needs more evidence than a lead compound. The criteria that have been proposed for a chemical probe include: potency of at most about $100\,\mathrm{nM}$ in a biochemical assay and below about $1\,\mu\mathrm{M}$ in cells; at least thirty-fold selectivity within the family of the target, with broader profiling; evidence of target engagement in cells; and use at the lowest effective concentration together with a *structurally related inactive control* and, ideally, an unrelated compound for the same target. The two controls answer different questions. An inactive analog shares the chemotype but not the target activity, so any effect it still produces is an off-target or chemistry-related effect of the scaffold. A second, structurally unrelated compound for the same target shares the target but not the scaffold, so an effect that both produce is more likely to be due to the target. Reports that used a poor probe, such as a compound with a broad kinase profile used at tens of micromolar, have repeatedly produced conclusions that did not survive better tools. The conclusion of the chapter is thus methodological: chemical genetics earns its conclusions by the number of independent lines of evidence that agree.

## Summary

- Chemical genetics (Definition 7.1.1) replaces a mutation by a compound; it gives fast, reversible, dose-dependent perturbations at the price of unknown or incomplete selectivity (table of Section 7.1.1).
- Forward chemical genetics (Definition 7.1.2) screens for a phenotype and then identifies the target (Section 7.2.3); reverse chemical genetics starts from a protein and ends in a phenotype. Evidence for a target is the convergence of independent experiments, and the strongest is a resistance mutation in the target.
- Myoseverin, monastrol and bioymifi show forward projects; imatinib shows a reverse project, in which selectivity can come from the conformational state of the target and resistance mutations (T315I) prove the target.
- Bump-and-hole engineering (Definition 7.4.1) creates an orthogonal protein–ligand pair: an as-kinase can be inhibited by itself, or can label its own substrates with a bulky ATP analog.
- Chemically induced dimerization (Definition 7.5.1) brings two proteins together on demand; cooperativity makes the rapamycin–FKBP12–FRB system efficient, and the ternary complex curve (Eq. (7.1)) is bell-shaped.
- Academic screening needs a robust assay ($Z' > 0.5$, Eq. (7.2)), a confirmation cascade against aggregators, interference compounds and reactive hits, and a selectivity argument that respects the concentration window (Eq. (7.4)).

## Questions

1. A forward screen on cells yields a compound that arrests mitosis. List the experiments, in order, by which you would decide whether it acts on tubulin, on a mitotic kinesin or on a mitotic kinase.

   **Answer** First the morphology: a microtubule network disrupted or not, and the spindle phenotype (multipolar, monopolar, bipolar with misaligned chromosomes), which separates tubulin binders (microtubules gone or bundled, as with myoseverin) from motor inhibitors (monopolar spindles with intact microtubules, as with monastrol) and from kinase inhibitors (usually bipolar spindles with defects). Then a cell-free test with purified tubulin in a polymerization assay. Then profiling by a panel of purified motors and kinases, and, in parallel, the resistance route: select resistant clones and sequence. Finally validation by knockdown or knockout of the candidate and by an inactive analog.

2. A kinase inhibitor with $\mathrm{IC_{50}} = 20\,\mathrm{nM}$ against the intended kinase and $\mathrm{IC_{50}} = 400\,\mathrm{nM}$ against an off-target is used on cells at $1\,\mu\mathrm{M}$. Assuming that the $\mathrm{IC_{50}}$ values are close to the dissociation constants, estimate the occupancy of both kinases and decide whether the observed phenotype can be assigned to the intended kinase.

   **Answer** From Eq. (7.3): $\theta_{\text{on}} = 1000/(1000 + 20) \approx 98\,\%$, $\theta_{\text{off}} = 1000/(1000+400) \approx 71\,\%$. Both targets are largely inhibited, so the phenotype cannot be assigned to either. The selectivity of 20-fold is below the factor of 81 of Eq. (7.4). A lower concentration (for example $100\,\mathrm{nM}$: 83 % and 20 %) is better, but even then a control with a structurally unrelated inhibitor or an as-allele is needed.

3. Why can an as-kinase with a bumped ATP analog label the substrates of a single kinase in a lysate that contains the whole kinome and millimolar ATP, but a wild-type kinase cannot? What can still go wrong?

   **Answer** The analog does not fit the pocket of any wild-type kinase, so it is not a substrate for them, regardless of how much natural ATP is present; the mutant, with its enlarged pocket, accepts it. The remaining problems are: the engineered kinase still uses natural ATP (background, compounded by the high ATP concentration in cells), reduced activity or altered specificity of the mutant relative to the wild type, and substrates that the mutant kinase phosphorylates in the lysate but not in the cell because it has lost its scaffold or compartment.

4. In a rapamycin-induced dimerization experiment the effect is largest at about $10\,\mathrm{nM}$ rapamycin and decreases at $10\,\mu\mathrm{M}$, although more drug is present. Explain and describe how the cooperativity of the system changes the position and height of the optimum.

   **Answer** At high inducer concentration the proteins are saturated separately (A·L and L·B) and the ternary complex disappears: the hook effect of Eq. (7.1) with free $L$ large. With strong positive cooperativity ($\alpha \gg 1$) the ternary complex is stabilized relative to the binary complexes, so the peak is higher and broader and the decline sets in at a higher concentration; with $\alpha \lesssim 1$ the peak is low and narrow (figure of Section 7.5). In practice the concentration must be titrated.

5. A hit from a fluorescence-based biochemical screen has a steep dose–response (Hill slope $> 2$), is active against five unrelated enzymes and is colored. Which tests would you apply before investing in chemistry, and what do you expect?

   **Answer** Retest with $0.01\,\%$ nonionic detergent (aggregators lose activity), check the absorption spectrum against the excitation and emission wavelengths of the assay (inner filter), repeat in an orthogonal format (a label-free or luminescence readout) and test for reactivity with a thiol such as glutathione or for redox cycling with a peroxide-detection assay. The steep slope, the promiscuity and the color make an artifact (aggregation or interference) the most probable explanation. If all tests are negative, resynthesize, and then test a few close analogs for a SAR.
