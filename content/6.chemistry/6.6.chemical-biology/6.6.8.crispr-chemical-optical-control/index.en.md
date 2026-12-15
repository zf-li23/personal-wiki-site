---
title: CRISPR and the Chemical and Optical Control of Genes
description: "Chemistry applied to genome-editing and gene-control tools: chemically modified and synthesized guide RNAs, lipid nanoparticle delivery, small-molecule and light control of Cas9 (split and ligand-gated Cas9, photocaged guides and amino acids, photoreceptor fusions), and the chemistry of optogenetics and photopharmacology (retinal, chemogenetic receptors, azobenzene ligands), with design rules and limits."
---

CRISPR–Cas9 turned the programming of a nuclease into the writing of a 20-nucleotide sequence ([7.2.24](/7.2.24#sec-24.4)), and the dead-Cas9 variants turned the same address system into a platform for repressing and activating genes ([7.2.24](/7.2.24#sec-24.4.3)). What remains for chemistry is almost everything that is not sequence: the molecule must be made, protected from nucleases, delivered across membranes, and, above all, switched on and off at a chosen time and place. A nuclease that is always active is a poor experimental tool and a worse drug, since the number of off-target cuts grows with exposure time and a gene edited in the wrong tissue cannot be repaired. This chapter sets the design of such controls beside the older logic of chemical genetics ([6.6.7](/6.6.7)): a small molecule or a photon is the input, a protein or nucleic acid is re-engineered to respond, and the readout is a change in gene activity. The biology of CRISPR (discovery, protospacer-adjacent motif, repair pathways, base and prime editing) is in [7.2.24](/7.2.24) and is not repeated; the photochemistry of cages and switches is in [6.5.31](/6.5.31) and [6.3.17](/6.3.17), and this chapter uses what they establish to ask which design is appropriate for which question. Protein-level control by degradation is the subject of [6.6.12](/6.6.12), and the genetic code expansion used to install photocaged amino acids is in [6.6.3](/6.6.3).

## 8.1. The Chemistry of the Guide and Its Delivery

### 8.1.1. A Guide RNA Is a Synthetic Oligonucleotide

The component of the CRISPR system that is made by chemists is the guide. In the commonly used format, a 20-nucleotide spacer that pairs with the target is joined to the scaffold sequence of the trans-activating RNA to form a single guide RNA of about 100 nucleotides; alternatively the system is used as a two-piece guide, a CRISPR RNA of about 40 nucleotides and a trans-activating RNA of about 70, annealed before use. Both formats can be made by solid-phase synthesis with the phosphoramidite method ([6.5.33](/6.5.33#sec-33.9.4)) up to the length where the coupling yield of every cycle becomes limiting, around 100 nucleotides. Synthetic guides are clean (no template DNA, no polymerase side products) and, more importantly for the topic of this chapter, can carry modifications at *any* position, which is impossible for a guide transcribed *in vitro* or in a cell.

The modifications are those of antisense and siRNA drugs ([6.6.9](/6.6.9)), chosen to solve two problems of unmodified RNA: it is degraded by exonucleases within minutes in serum and in cells, and it triggers innate immune sensors (in primary cells, an unmodified 5′-triphosphate or double-stranded structure causes interferon responses and toxicity).

| Modification | Chemistry | Effect on a guide |
|---|---|---|
| 2′-*O*-methyl (2′-OMe) | methyl ether of the ribose 2′-hydroxyl | blocks exonuclease attack and lowers immune sensing; tolerated at the termini and at many sites in the scaffold |
| Phosphorothioate (PS) | one non-bridging phosphate oxygen replaced by sulfur | resistance to nuclease hydrolysis; the linkage is chiral at phosphorus (diastereomeric mixtures) and binds serum proteins |
| 2′-fluoro (2′-F) | fluorine in place of the 2′-hydroxyl | stabilizes the C3′-endo sugar and the duplex, resists nucleases |
| Bridged nucleic acids (LNA and related) | 2′-O, 4′-C methylene bridge locks the sugar | higher affinity for the target strand; used sparingly in the spacer to improve discrimination of mismatches |
| DNA nucleotides in the spacer | 2′-deoxy residues for a few positions | lowers the affinity for off-target sites without affecting the target, so improves specificity |

```smiles
O=c1ccn([C@@H]2O[C@H](CO)[C@@H](O)[C@H]2OC)c(=O)[nH]1 2′-OMe uridine
O=c1ccn([C@@H]2O[C@H](CO)[C@@H](O)[C@H]2F)c(=O)[nH]1 2′-F uridine
```

The standard pattern for guides used in primary human cells is the substitution of the three terminal nucleotides at each end of the guide by 2′-OMe nucleotides with phosphorothioate linkages (the "MS" guide), which raised editing efficiencies in T cells and hematopoietic stem cells severalfold compared with unmodified guides. The ends are chosen because the exonucleases attack there, and because the 5′ end of the spacer that pairs with the seed region of the target and the Cas9-binding scaffold in the interior are the parts most sensitive to modification. Beyond stability, chemistry gives access to functional modifications, which are the basis of Section 8.3: a photolabile group on the guide, a ligand-binding aptamer, or a conjugate for delivery.

### 8.1.2. Delivery: Lipid Nanoparticles

A guide RNA and the mRNA for Cas9 (or the ribonucleoprotein complex) are large, polyanionic and cannot cross a membrane. Lipid nanoparticles (LNPs) are the delivery vehicle that has been validated in humans for RNA, and the chemistry that matters in them is the pH-dependent charge of the ionizable lipid.

An LNP is assembled by rapid mixing of an ethanolic solution of four lipid components with the nucleic acid in a buffer of low pH: an *ionizable* amino lipid, a phospholipid, cholesterol and a lipid conjugated to polyethylene glycol (PEG) that sets the particle size and slows clearance. At the acidic pH of mixing the amine of the ionizable lipid is protonated and binds the phosphate backbone, which encapsulates the cargo inside the particle; at the neutral pH of blood the lipid is largely uncharged, which gives low toxicity and little nonspecific interaction with cells. After uptake by endocytosis ([7.3.10](/7.3.10)), the endosome acidifies; the lipid is protonated again and its cationic head groups pair with anionic lipids of the endosomal membrane, promoting a non-bilayer phase that opens the membrane and releases the cargo. The key parameter is therefore the apparent $\mathrm{p}K_{\mathrm{a}}$ of the particle, optimal at about 6.2–6.5 in the best-studied series, which was found by systematic variation of the head group and tails.

```smiles
CCCCC/C=C\C/C=C\CCCCCCCCC(CCCCCCCC/C=C\C/C=C\CCCCC)OC(=O)CCCN(C)C DLin-MC3-DMA
```

Dimethylaminobutanoate esters like this one (the lipid of the first approved siRNA drug) and the biodegradable ester-containing lipids used in the mRNA vaccines illustrate the design logic: a tertiary amine with a $\mathrm{p}K_{\mathrm{a}}$ in the range of 6–7, hydrophobic double-tailed arms for the phase behavior, and ester linkages that make the lipid hydrolyzable and so less persistent in the liver. LNPs given intravenously accumulate in the liver, because of the adsorption of apolipoprotein E and uptake by the LDL receptor, which defines both the success of liver-directed editing and the difficulty of reaching other organs. The clinical use of ex vivo and in vivo editing is reviewed in [7.2.24](/7.2.24#sec-24.8.2); the chemical conclusion is that delivery, not the editing chemistry, is now the constraint, and that new ionizable lipids and tissue-targeting conjugates are an active chemical problem.

## 8.2. Small-Molecule Control of Cas9

An always-on nuclease fails in three ways: it cuts at off-target sites whenever it persists, it edits before the experimenter wants it to, and in a population of cells it acts at different times in different cells. A small molecule that gates the activity of Cas9 gives temporal control by dosing and, since it is removable, a defined end to the editing window.

**Definition 8.2.1 (Ligand-Gated Cas9)** A Cas9 protein or guide whose activity depends on the presence (or absence) of a small molecule, because a ligand-binding domain or a ligand-responsive RNA element has been built into it, is called **ligand-gated Cas9**. The gating can act on the stability, the cellular location, the assembly or the conformation of the nuclease.

The designs differ in what they gate, and each uses chemistry already met in this part of the course.

| Principle | Construct | Ligand | Remarks |
|---|---|---|---|
| Assembly | Cas9 split into two inactive fragments, each fused to FKBP12 or FRB; the two halves reassemble on dimerization (split Cas9, [6.6.7](/6.6.7#sec-7.5)) | rapamycin (or a rapalog) | conditional on a ternary complex; mTOR inhibition by rapamycin is a side effect |
| Localization | Cas9 fused to a mutated ligand-binding domain of the estrogen receptor ($\mathrm{ER^{T2}}$); sequestered in the cytoplasm until the ligand releases it | 4-hydroxytamoxifen (4-OHT) | the hormone-binding domain is chosen to respond to the synthetic ligand and not to estradiol |
| Stability | Cas9 fused to a destabilizing domain (a mutated FKBP12) that is degraded by the proteasome unless a ligand stabilizes it | Shield-1 and related ligands | the protein is present only when the ligand is; fast removal on washout |
| Conformation (allosteric) | a ligand-binding domain inserted into a surface loop of Cas9 so that ligand binding couples to nuclease activity | 4-OHT | requires screening of insertion sites for those that are tolerated |
| Splicing of the protein | a ligand-dependent intein inserted into Cas9; the protein is spliced to an active form only when the ligand is bound | 4-OHT | irreversible once spliced; exploits protein splicing chemistry ([6.6.3](/6.6.3)); the editing window is short, which reduces off-target editing |
| RNA | a ligand-binding aptamer or riboswitch fused to the guide so that the guide is active only in its folded state | theophylline and others | tunable on and off; limited by RNA structure prediction |
| Inhibition | a small molecule that binds Cas9 and prevents DNA binding | BRD0539 and related compounds | reversible, cell permeable and specific for *S. pyogenes* Cas9; micromolar |

```smiles
CC/C(=C(\c1ccc(O)cc1)c1ccc(OCCN(C)C)cc1)c1ccccc1 (Z)-4-hydroxytamoxifen
```

Three consequences of the chemistry deserve emphasis. First, *irreversible* gating (the intein) and *reversible* gating (all others) are fundamentally different: the former gives the shortest, cleanest pulse of activity, the latter allows repeated switching. Second, the ligands are not inert. Rapamycin inhibits mTORC1 and suppresses the immune system, and 4-OHT is a drug acting on the estrogen receptor, so the experiment must contain a vehicle-treated control *and* a control with the ligand in a cell line lacking the construct. The use of orthogonal pairs (bump-and-hole, [6.6.7](/6.6.7#sec-7.4.1)) is one response. Third, a ligand-gated protein has a leak in the absence of the ligand, which matters for an enzyme that needs only a single molecule to produce a permanent edit; the specification of a switch is therefore the *ratio* of activity with and without ligand, not the activity with ligand alone.

The other, indirect form of control is of the expression of Cas9 itself, using the older inducible promoter systems. A doxycycline-inducible promoter (the tetracycline repressor–operator system) is the most common: the antibiotic binds the repressor, which dissociates from the operator and permits transcription, a conceptually simple switch with a delay of hours before protein accumulates and an equally slow decay. A degradation tag (an auxin-inducible degron or a small-molecule degrader, [6.6.12](/6.6.12)) adds a second, faster off-switch at the level of the protein.

## 8.3. Light Control of CRISPR

Light is the input that chemists can deliver with the best spatial and temporal resolution, and it is orthogonal to the cell's chemistry (provided that the wavelength is chosen to avoid damage). Two families of design have been used, and they follow from two different ways of making a molecule respond to light.

### 8.3.1. Photocages on the Guide or the Protein

A photocage ([6.5.31](/6.5.31#def-31.6.1)) blocks a functional group so that the molecule is inactive until irradiation removes the blocking group. Applied to CRISPR, the cage is placed where it prevents the essential interaction.

- On the protein. An amino acid at a catalytically or structurally critical position is replaced by its photocaged version. Lysine caged as an *o*-nitrobenzyl carbamate at a position of the nuclease required for its activity was incorporated by genetic code expansion ([6.6.3](/6.6.3)); the nuclease was inactive until irradiation at about $365\,\mathrm{nm}$ removed the cage, which gave a light-dependent edit in cells. The method is precise, but requires an orthogonal tRNA–synthetase pair and an exogenous amino acid, so is limited to cells that can be engineered.
- On the guide. The spacer region must pair with the target to allow R-loop formation. Photolabile groups that hinder this pairing can be installed in two ways: nucleobases carrying a caging group on the Watson–Crick face (a caged thymidine or uridine in the spacer), whose caging prevents base pairing until the group is removed, and photocleavable linkers or blocking oligonucleotides that hybridize to the spacer and hold it closed. Because the guide is a synthetic oligonucleotide (Section 8.1.1), the cage can be put at any chosen position, and the position can be optimized by the same kind of experiment that optimizes other modifications.

Both approaches give irreversible activation. For a nuclease, which acts once and permanently, that is an advantage: a pulse of light defines the moment when editing can begin, and the edit is made in the illuminated region.

The cage must satisfy the same practical requirements as for any other photocage. It must be quiet in the dark and release its cargo efficiently on irradiation, with a by-product that is not toxic. The two numbers that decide the practical feasibility are the molar absorption coefficient $\varepsilon$ at the wavelength used and the quantum yield $\Phi$ of release ([6.3.17](/6.3.17#sec-17.2.3)). In an optically dilute thin sample, the release is first-order with a rate constant

$$
k_{\mathrm{p}} = 2.303\,\varepsilon\,\Phi\,I_0,
\tag{8.1}
$$

where $I_0$ is the photon flux density (in einstein per square centimeter and second) and $\varepsilon$ is expressed in $\mathrm{cm^2\,mol^{-1}}$. The product $\varepsilon\Phi$ is therefore the figure of merit: a cage with $\varepsilon\Phi = 300\,\mathrm{L\,mol^{-1}\,cm^{-1}}$ (a typical value for a good nitrobenzyl cage at its absorption maximum) released 90 % of its cargo in about $3.6\,\mathrm{min}$ at $5\,\mathrm{mW\,cm^{-2}}$ (figure), while a tenfold lower product needs tens of minutes, a dose that would damage cells at $365\,\mathrm{nm}$.

![Release of a photocaged compound in a thin sample. Left: fraction released as a function of irradiation time at 5 mW per square centimeter at 365 nm for three values of the product of absorption coefficient and quantum yield; right: time required for 90 percent release as a function of irradiance](./plots/uncaging-kinetics.py)

Equation (8.1) shows the three ways in which the practical performance of a cage can be improved. The first is the photophysics, shifting the absorption to longer wavelength, where light is less damaging and penetrates tissue better. The *o*-nitrobenzyl cage, with its characteristic mechanism ([6.5.31](/6.5.31#def-31.6.1)) absorbs below 400 nm, and the dimethoxy derivatives used most often reach out to about 365 nm; coumarin-4-ylmethyl cages carrying a 7-dialkylamino donor absorb at about 400–450 nm and release the cargo by a different route, heterolysis of the benzylic bond in the excited state to an ion pair, followed by capture of the cation by water. A further advantage of the coumarin cage is that the by-product (a fluorescent coumarin alcohol) is less reactive than the nitrosoaldehyde of the nitrobenzyl cage, which reacts with thiols.

![Release of acetic acid from a 7-diethylaminocoumarin-4-ylmethyl ester: excitation leads to heterolysis of the benzylic carbon–oxygen bond to a contact ion pair of the coumarinylmethyl cation and the carboxylate, and water captures the cation to give the alcohol and the free acid](./plots/coumarin-cage.py)

The second is the irradiation geometry: two-photon excitation, in which two near-infrared photons (at about 700–800 nm) are absorbed together by the cage, confines the excitation to the focal volume of a laser and penetrates tissue better, but needs cages with a large two-photon cross-section, which for most cages is small (of order 1 GM or less) and requires intense pulsed lasers. The third is the dark stability: the caged molecule must show negligible activity before irradiation, and for a potent molecule such as a nuclease the residual leak is the criterion that decides whether the design works.

### 8.3.2. Photoreceptor Fusions

The alternative is not to chemically modify the nucleic acid or protein but to fuse it to a natural photoreceptor whose structure changes on light absorption. The chromophores are small organic molecules that the cell already contains, or can be supplied with, and the signal is a conformational change or an association.

| Photoreceptor | Chromophore | Light | Chemistry and response |
|---|---|---|---|
| LOV domain (and the Vivid-derived Magnets) | flavin mononucleotide (FMN) | blue ($\approx 450\,\mathrm{nm}$) | the excited flavin forms a covalent adduct with a cysteine of the domain; the structural change unfolds a helix or drives dimerization |
| Cryptochrome CRY2 with its partner CIB1 | flavin adenine dinucleotide (FAD) | blue | light-dependent heterodimerization, and oligomerization of CRY2 |
| Phytochrome B with PIF | phycocyanobilin, an open-chain tetrapyrrole (must be supplied in mammalian cells) | red and far-red | red light promotes binding; far-red reverses it; the only system with both switching directions by light |
| UVR8 | tryptophan residues of the protein (no cofactor) | UV-B | light-dependent monomerization of a dimer |

In the designs derived from these, two halves of a split Cas9 are brought together by light (blue-light dimerizers fused to each half), or dCas9 is brought to the promoter by the guide while an activation domain fused to CRY2 is brought to dCas9 in light through CIB1, so that CRISPR activation ([7.2.24](/7.2.24#sec-24.4.3)) is gated. The advantage over caging is reversibility (the proteins revert to the dark state within seconds to minutes) and genetic encodability, so that the entire system can be delivered by a vector. The disadvantages are the background activity in the dark, which in the best constructs is small but never zero, and the need for blue light, which penetrates only a fraction of a millimeter into tissue.

The comparison with ligand gating is useful. Ligand gating (Section 8.2) acts throughout the cell population within minutes to hours and is limited by the pharmacology of the ligand; photocaging gives sub-second timing and micron resolution, but irreversibly; photoreceptor fusions give seconds to minutes and micron resolution, reversibly, in genetically defined cells. The choice among them is determined by the question: a single-cell lineage experiment needs the resolution of light, a therapeutic tissue edit needs a drug-like ligand, and a screen needs neither.

## 8.4. The Chemistry of Optogenetics and Photopharmacology

Light can also control the *products* of genes: channels, receptors and enzymes. Three strategies cover the field, and each is a form of the bump-and-hole or of the photochemistry of this part of the course.

### 8.4.1. Retinal Proteins: the Chromophore of Optogenetics

In optogenetics, a light-gated ion channel or pump is expressed in a defined cell type, and illumination changes the membrane potential. The protein is a microbial rhodopsin, and its function is determined by the chemistry of its chromophore, retinal ([7.6.18](/7.6.18#sec-18.5)).

Retinal is a polyene aldehyde related to vitamin A. In rhodopsins, it is bound to a lysine of the protein as a *protonated Schiff base* (an iminium, [6.5.16](/6.5.16)), which shifts the absorption maximum from the near-UV (retinal itself) to the visible, because the delocalized positive charge and the electrostatic environment of the protein tune the transition energy. Absorption of a photon isomerizes a double bond of the chain with a quantum yield near one in a few hundred femtoseconds, the fastest of the photochemical reactions of biology, and the isomerization is the trigger for the structural change of the protein.

```smiles
CC1=C(C(C)(C)CCC1)/C=C/C(C)=C/C=C/C(C)=C/C=O all-trans-retinal
```

![The retinylidene chromophore of rhodopsin: photoisomerization of the 11-cis protonated Schiff base to the all-trans form](./plots/retinal-isomerization.py)

The difference between animal and microbial rhodopsins is the reason why the latter are used as tools. In animal (vertebrate) rhodopsin the chromophore is 11-cis in the dark and all-trans after the photon; the all-trans retinal is then released from the protein ("bleaching") and must be regenerated in a separate enzymatic visual cycle in another cell, so that a retinal protein of this type in a neuron would work once. In microbial rhodopsins such as channelrhodopsin-2 (a cation channel from the green alga *Chlamydomonas*) the chromophore is all-trans in the dark and is isomerized to the 13-cis form; the chromophore *stays bound* and the cycle returns thermally within milliseconds, so the same protein can be reused indefinitely, without added cofactor, as retinal is available in the tissues of vertebrates (this is why the first opsin experiments could dispense with supplementing the chromophore). The channel opens in the photocycle and closes again; the opening and closing rates are set by the protein and have been tuned by mutation, and variants with other absorption maxima (red-shifted) and ion selectivity (chloride-conducting channels, proton and chloride pumps for silencing) form the toolbox. The biology and the physical properties are treated in [7.6.18](/7.6.18#sec-18.5.2) and [7.3.2](/7.3.2#sec-2.5.3).

### 8.4.2. Chemogenetics: Designer Receptors

The principle of "bump and hole" ([6.6.7](/6.6.7#sec-7.4.1)) applied to a G protein–coupled receptor gives an engineered receptor that responds only to a synthetic ligand. In the receptors known as DREADDs (designer receptors exclusively activated by designer drugs), two point mutations in a muscarinic acetylcholine receptor abolish its response to acetylcholine and make it responsive to clozapine *N*-oxide (CNO), which is otherwise nearly inert in the animal; depending on the receptor subtype, which couples to $\mathrm{G_q}$, $\mathrm{G_i}$ or $\mathrm{G_s}$, the ligand excites or inhibits the neuron ([7.1.14](/7.1.14), [7.16.3](/7.16.3)). The approach is chemogenetics, and its complement to optogenetics is the time scale (minutes to hours, as the ligand persists) and the absence of a light source, which allows long, whole-brain or whole-organ manipulation.

```smiles
C[N+]1([O-])CCN(CC1)C1=Nc2cc(Cl)ccc2Nc2ccccc12 clozapine N-oxide (CNO)
```

The practical chemistry of the ligand is instructive. Clozapine *N*-oxide is slowly reduced in vivo back to clozapine, a potent psychoactive drug that crosses the blood–brain barrier and binds the receptor itself, so that some of the effects first attributed to the receptor are due to the back-conversion. The response was to design ligands that are potent on the designer receptor, are not interconvertible with a drug and are brain-penetrant (for example, deschloroclozapine, compound 21 and others), together with control animals that express no receptor and are treated with the same ligand.

### 8.4.3. Photopharmacology

Where chemogenetics changes the protein, photopharmacology changes the ligand.

**Definition 8.4.1 (Photopharmacology)** The control of the activity of a drug or a ligand with light by a photoswitch built into its structure, so that one photoisomer is active and the other is inactive, is called **photopharmacology**. Ligands whose activity is switched in this way are *photochromic* (freely diffusible) or *photoswitchable tethered* (covalently attached to an engineered protein).

The photoswitch is nearly always an azobenzene ([6.5.31](/6.5.31#sec-31.3.2)): its *E* form is planar and thermally stable, its *Z* form is bent with a dipole moment, so that a ligand that fits a binding site in one geometry fits much less well in the other. The activity is switched by light at two wavelengths, with a thermal relaxation of the *Z* form that may be milliseconds (push–pull azobenzenes) to days (ortho-substituted azobenzenes). The state that is established under irradiation is the photostationary state ([6.3.17](/6.3.17#sec-17.2.7)), and the fraction of the *Z* isomer follows from the absorption coefficients and quantum yields at the irradiation wavelength:

$$
x_{Z} = \frac{\varepsilon_E\,\Phi_{E\to Z}}{\varepsilon_E\,\Phi_{E\to Z} + \varepsilon_Z\,\Phi_{Z\to E}}.
\tag{8.2}
$$

In the parent azobenzene the $\mathrm{n}\to\pi^*$ bands of the two isomers overlap, which limits the photostationary state under visible light to a low *Z* content, and the *E*→*Z* switch requires UV light; ortho substitution with fluorine, chlorine or methoxy groups separates the two bands, so that green light converts the *E* form nearly quantitatively to *Z* and blue light reverses it (figure), which opens the visible window that penetrates tissue.

![Photostationary Z fraction predicted by Eq. (8.2) for a model chromophore with overlapping n to pi-star bands and for one in which the bands of the two isomers are separated by 45 nm; the model spectra are illustrative](./plots/photostationary.py)

Two classes of photoswitchable ligand are in use. A tethered ligand is covalently attached to the receptor through a short linker, so that the azobenzene moves the ligand into or out of the binding site; in the best-known example, a maleimide at one end of an azobenzene reacts with a cysteine introduced near the binding site of a glutamate-gated ion channel, and the glutamate head group at the other end is placed in or out of the pocket by the isomerization. The reactive handle uses thiol chemistry that is the subject of [6.6.2](/6.6.2). A diffusible ligand is a drug whose scaffold contains the switch, for instance an azobenzene analog of combretastatin A-4 (a *cis*-stilbene that inhibits tubulin polymerization, compare myoseverin in [6.6.7](/6.6.7#sec-7.2.2)), in which the *Z* form mimics the active *cis*-stilbene and the *E* form is much less potent; by irradiation locally, the microtubules can be disrupted in the illuminated cells and cell division arrested at the chosen time, and the same photoswitching principle has been applied to enzyme inhibitors, ion channel blockers and antibiotics.

The limits are those of any bivalent design: the azobenzene must be incorporated at a position that does not impair binding in the active form; the activity ratio between the two isomers is rarely more than 10- to 100-fold, because the inactive isomer still binds with some affinity; and the compound is a new molecule whose metabolism, toxicity and selectivity must be established anew.

## 8.5. Scale, Penetration and Honest Limits

All light-based methods are limited by the optics of tissue before they are limited by the chemistry. Biological tissue absorbs ultraviolet and blue light (hemoglobin, melanin, flavins) and scatters light of all wavelengths; the penetration depth is a fraction of a millimeter for UV and blue light and several millimeters in the red and near-infrared, the "optical window" of about 650–900 nm. For cell culture, the zebrafish embryo and the surface of the brain with an implanted fiber, any of the methods of this chapter work; for deep tissue in a large animal, only red-light systems, two-photon excitation or an implanted light source do. Light of 365 nm at the intensities of Section 8.3.1 is itself phototoxic after minutes, so the cage with the higher $\varepsilon\Phi$ at the longer wavelength is the better design.

| Method | Input | Typical timing | Resolution | Reversible |
|---|---|---|---|---|
| Ligand-gated Cas9 (rapamycin, 4-OHT, Shield-1) | drug | minutes to hours | whole population | usually, by washout (not for the intein) |
| Inducible expression (doxycycline) | drug | hours | whole population | slowly |
| Photocaged guide or amino acid | UV or blue light | seconds | micron, single cell | no |
| LOV, CRY2, phytochrome fusions | blue, red light | seconds to minutes | micron, single cell | yes |
| Chemogenetic receptor (DREADD) | synthetic agonist | minutes to hours | genetically defined cells | yes |
| Channelrhodopsin | blue light | milliseconds | genetically defined cells, micron with a laser | yes |
| Photoswitchable ligand | two wavelengths | milliseconds to seconds | micron | yes |

A second consideration, specific to CRISPR, is that any of these controls limits only the *time at which editing begins and ends*. Control cannot reduce the number of cuts that the nuclease makes while it is active, nor repair its off-target cuts, so that gating improves specificity only through the shorter exposure, and does not substitute for specificity engineered into the nuclease or the guide. The most useful conclusion is therefore comparative: a molecular switch should be specified by its on/off ratio, its response time, its reversibility and the unintended effects of the inducer, and its design is a choice among these properties, not a search for the best one.

## Summary

- A guide RNA is a synthetic oligonucleotide of about 100 nucleotides; chemical synthesis allows 2′-OMe, phosphorothioate, 2′-F, bridged and DNA nucleotides at defined positions, which stabilize it against nucleases and immune sensors and can improve specificity (Section 8.1.1).
- Lipid nanoparticles deliver RNA by an ionizable lipid whose $\mathrm{p}K_{\mathrm{a}}$ (about 6–7) makes it neutral in blood and cationic in the endosome; delivery to the liver is solved and delivery elsewhere is the principal limit (Section 8.1.2).
- Ligand-gated Cas9 (Definition 8.2.1) gates assembly, localization, stability, conformation, splicing, or the guide by a small molecule; the specification of a switch is its on/off ratio and the side effects of the ligand.
- Photocages (Eq. (8.1)) release their cargo in a first-order process with rate constant proportional to $\varepsilon\Phi I_0$; cages on the guide or on an amino acid of Cas9 give irreversible light activation, and photoreceptor fusions (LOV, CRY2, phytochrome) give reversible, genetically encoded control.
- Optogenetics is based on the reusable retinal chromophore of microbial rhodopsins; chemogenetics (DREADDs) applies bump-and-hole to a receptor; photopharmacology (Definition 8.4.1) puts an azobenzene into the ligand, with the photostationary state given by Eq. (8.2).
- Penetration of light and phototoxicity limit all light-controlled methods before the chemistry does; the methods differ in speed, resolution and reversibility, and the choice follows from the question.

## Questions

1. A synthetic sgRNA is to be used in primary human T cells. Which positions would you modify, which modifications would you choose and why, and what would you not modify?

   **Answer** The terminal three nucleotides at the 5′ and 3′ ends carry 2′-OMe and phosphorothioate linkages, since exonucleases attack from the ends and the ends are not essential for the structure. Interior positions of the scaffold may take 2′-OMe at sites that tolerate it, determined empirically. The seed region of the spacer (the PAM-proximal nucleotides) and the positions that contact the protein in the Cas9–RNA complex are not modified, since they determine pairing and complex formation. A few DNA nucleotides or LNA in the spacer can be tested for specificity, at the cost of some efficiency.

2. A photocaged guide is to be activated in a culture dish with a $365\,\mathrm{nm}$ lamp delivering $5\,\mathrm{mW\,cm^{-2}}$. Estimate the time for 90 % release for $\varepsilon\Phi = 300$ and $30\,\mathrm{L\,mol^{-1}\,cm^{-1}}$ and say what you conclude.

   **Answer** From Eq. (8.1): a photon of 365 nm has the energy of $3.28\times10^{5}\,\mathrm{J}$ per mole of photons, so $5\,\mathrm{mW\,cm^{-2}}$ is $I_0 = 1.5\times10^{-8}\,\mathrm{einstein\,cm^{-2}\,s^{-1}}$. With $\varepsilon\Phi = 300\,\mathrm{L\,mol^{-1}\,cm^{-1}} = 3\times10^{5}\,\mathrm{cm^2\,mol^{-1}}$: $k_{\mathrm{p}} = 2.303 \times 3\times10^{5} \times 1.5\times10^{-8} \approx 1.0\times10^{-2}\,\mathrm{s^{-1}}$, $t_{90} = \ln 10/k_{\mathrm{p}} \approx 220\,\mathrm{s}$. For $\varepsilon\Phi = 30$ the time is ten times longer, about $37\,\mathrm{min}$. The poor cage would require a dose that is toxic to cells at this wavelength, so a more efficient cage or a longer wavelength should be chosen.

3. Why are the retinal proteins of microbial origin, and not the visual pigments of animals, used for optogenetics in the brain?

   **Answer** After absorbing a photon, animal rhodopsin releases its chromophore (all-trans retinal), which must be regenerated in a visual cycle of other cells; a neuron expressing it would respond once and then be silent. In microbial rhodopsins, the chromophore stays bound and returns thermally to the dark state within milliseconds, so that the same molecule works repeatedly; the retinal required is already present in vertebrate tissue. The channel function is built into the protein, so the light response is direct and fast.

4. Azobenzene A has $\varepsilon_E = 7000$, $\varepsilon_Z = 270$ at the irradiation wavelength with $\Phi_{E\to Z} = 0.2$ and $\Phi_{Z\to E} = 0.5$; azobenzene B has $\varepsilon_E = 450$, $\varepsilon_Z = 20$ at its irradiation wavelength with the same quantum yields. Compute the photostationary Z fraction of both, and explain why the result for B is not the whole story.

   **Answer** From Eq. (8.2): A: $x_Z = 1400/(1400 + 135) = 0.91$; B: $x_Z = 90/(90 + 10) = 0.90$. The photostationary states are equal, but B absorbs 15 times less light, so with the same irradiation it reaches the state much more slowly (the rate constant is proportional to $\varepsilon\Phi I_0$, Eq. (8.1)); on the other hand, visible light is less damaging to cells. The thermal half-life of the Z isomer also matters for whether the state persists after the light is turned off.

5. A neuroscientist wants to inhibit a defined population of neurons for 20 minutes in a freely moving mouse, then restore normal activity. Compare a photoactivated chloride pump (optogenetic), a DREADD with CNO and a photoswitchable ion channel blocker, and recommend one.

   **Answer** The optogenetic pump needs a fiber implant and light for the whole 20 minutes, but the onset and offset are immediate, and the cell-type specificity comes from the promoter. The DREADD needs only an injection of the ligand and no implant; the onset is slower (minutes) and the offset is determined by the pharmacokinetics (hours), so the 20-minute window cannot be controlled, and the ligand (CNO) must be replaced by one that is not converted to clozapine, with a control for the ligand. A photoswitchable blocker would act on all cells that carry the channel and is not genetically targeted unless tethered to an engineered channel, and light must reach the tissue. For a 20-minute reversible inhibition, the optogenetic pump is the recommended choice; the DREADD would be preferred for hours-long, implant-free manipulation of the whole structure.
