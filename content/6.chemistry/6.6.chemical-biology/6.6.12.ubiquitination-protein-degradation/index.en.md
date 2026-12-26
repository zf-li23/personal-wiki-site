---
title: The Chemistry of Ubiquitination and Targeted Protein Degradation
description: The three-enzyme ubiquitin cascade as acyl-transfer chemistry (adenylate, thioesters, isopeptide), E3 types and deubiquitinases; chemical tools (fluorogenic substrates, activity-based probes, defined chains, GlyGly remnant proteomics); proteasome inhibitors (boronic acid, epoxyketone); PROTACs, ternary complexes and the hook effect; molecular glues and lysosome-targeting chimeras.
---

Ubiquitin is a 76-residue protein that cells attach to other proteins, one copy at a time or as chains, to mark them for degradation or to change their interactions. The biology of this system, which controls the cell cycle, signaling and quality control, is the subject of [7.1](/7.1), [7.3.11](/7.3.11) and [7.3.20](/7.3.20). For a chemist it is a cascade of acyl-transfer reactions built from steps familiar from [6.5.19](/6.5.19) (anhydrides, thioesters, amides), carried out by more than 600 enzymes with a hierarchy of specificities: a few E1 enzymes, tens of E2 enzymes and hundreds of E3 ligases. That hierarchy, in which few enzymes feed many specific ones, is what makes the system both a rich source of tools and a drug target.

The chemical questions are the usual ones of this part of the course. How does the reaction work, so that intermediates can be trapped (Section 12.1)? Which probes and reagents detect the enzymes and the products, and how can defined ubiquitin conjugates be made (12.2)? Which small molecules block the endpoint of the pathway, the proteasome (12.3)? And, since the cell has a degradation machine that destroys whatever it is directed to, can a drug direct it to a protein that has so far been "undruggable" (12.4)? The last question has been one of the most productive in drug discovery of the past decade, and it uses the same chemistry in a new way: instead of inhibiting a target, a small molecule can make the cell remove it.

## 12.1. The Chemistry of the Ubiquitin Cascade

### 12.1.1. Adenylate, Thioester, Isopeptide

Ubiquitin is attached through its C-terminal carboxylate (Gly76) in three steps, each by a different class of enzyme, and each step is a nucleophilic acyl substitution in which the acyl group is passed to an increasingly weaker but more selective nucleophile.

1. E1 (activating enzyme). The carboxylate attacks the $\alpha$-phosphorus of ATP, expelling pyrophosphate, to give a ubiquitin adenylate (a mixed carboxylic–phosphoric anhydride, a very reactive acyl donor). A Cys in the E1 active site then attacks the adenylate carbonyl and releases AMP, and the product is an E1~ubiquitin thioester. The E1 binds two ubiquitins at once, one as the adenylate and one as the thioester.
2. E2 (conjugating enzyme). The ubiquitin is passed from E1 to the active-site Cys of an E2 by transthioesterification, a thiolate attacking a thioester to exchange one thioester for another ([6.5.26](/6.5.26#sec-26.8.5)).
3. E3 (ligase). The E3 brings E2~ubiquitin and the substrate together. The $\varepsilon$-amino group of a substrate Lys attacks the thioester carbonyl and forms an amide between the Lys side chain and Gly76, the isopeptide bond.

![Activation of the ubiquitin C terminus by E1, drawn with acetate for the carboxylate of Gly76 and a phosphate group for ATP (Ad is adenosine, PP the $\beta$ and $\gamma$ phosphates). Top: the carboxylate attacks the $\alpha$ phosphorus and pyrophosphate leaves, giving the mixed anhydride ubiquitin adenylate. Bottom: the thiolate of the E1 active-site Cys attacks the adenylate carbonyl and AMP leaves, giving the E1~ubiquitin thioester, the activated acyl donor of the following steps](./plots/e1-activation.py)

The thermodynamics is the same as in other acyl-activating pathways: the energy of ATP (hydrolysis to AMP and pyrophosphate, followed by hydrolysis of the pyrophosphate) is converted into the high acyl-transfer potential of a thioester, which is then spent in the final amide formation. The isopeptide bond is an ordinary amide and is stable; the conjugate is removed only by enzymes. The nucleophile in the last step is the difficulty. A Lys $\varepsilon$-ammonium group is protonated at physiological pH ($\mathrm{p}K_\mathrm{a} \approx 10.5$), and only the neutral amine can attack, so that the E2–E3 complex has to hold the Lys in a position and environment that favor deprotonation.

### 12.1.2. Three Types of E3

**Definition 12.1.1 (E3 Ubiquitin Ligase)** An **E3 ubiquitin ligase** is an enzyme or enzyme complex that binds a specific substrate and an E2~ubiquitin conjugate and promotes transfer of ubiquitin to a substrate Lys (or other nucleophile). The E3 determines the substrate specificity of the system.

The three structural classes of E3 differ chemically in whether they form a covalent intermediate with ubiquitin. RING E3s, by far the most numerous (including the cullin–RING ligases, which have a modular substrate receptor), never bind ubiquitin covalently. They act as scaffolds that bring the thioester of E2~ubiquitin close to the substrate and hold it in a closed, reactive conformation, so that the Lys attacks the E2 thioester directly. HECT E3s have a catalytic Cys of their own: ubiquitin is passed from E2 to the E3 by a second transthioesterification and then from the E3 to the substrate. RING-between-RING (RBR) E3s combine the two: a RING domain binds E2~ubiquitin, and ubiquitin is passed to a Cys in a second RING domain before the transfer to the substrate. The consequence for tools is that HECT and RBR ligases have a nucleophilic active-site Cys that electrophilic probes can react with (Section 12.2.2), and RING ligases have none.

### 12.1.3. Chain Types and Their Removal

A ubiquitin has seven Lys residues and an N-terminal amino group, and all eight can themselves be ubiquitinated, so chains of different linkage (Lys6, 11, 27, 29, 33, 48, 63 or Met1-linked "linear" chains), branched chains and single ubiquitins exist. The linkage determines the shape and the readers: Lys48-linked chains are the principal signal for proteasomal degradation, Lys63-linked chains act in signaling and repair, and others have their own functions. From the point of view of chemistry, the chain type is simply a question of which of eight amines is acylated, and any experiment that wants to attribute a function to a linkage must be able to make that specific chain (Section 12.2.3).

Ubiquitin is removed by deubiquitinases.

**Definition 12.1.2 (Deubiquitinase)** A **deubiquitinase** (DUB) is a protease that cleaves the isopeptide or peptide bond between ubiquitin and its substrate or between ubiquitin molecules of a chain.

About one hundred human DUBs fall into seven families. Six (USP, UCH, OTU, MJD, MINDY and ZUFSP) are cysteine proteases with a Cys–His–Asp/Asn catalytic triad: the Cys thiolate attacks the carbonyl of the isopeptide bond, a tetrahedral intermediate collapses to an acyl–enzyme thioester with the C-terminal Gly76 of ubiquitin, and water hydrolyzes it, in a sequence closely analogous to that of the serine protease chymotrypsin ([7.1.8](/7.1.8#sec-8.4.1)). The seventh family, JAMM/MPN+, uses a Zn$^{2+}$ ion to activate a bound water for direct attack, so is unreactive toward the electrophiles that trap cysteine DUBs.

## 12.2. Chemical Tools for Ubiquitin

### 12.2.1. Fluorogenic Substrates

DUB activity is measured with substrates in which the cleaved bond releases a fluorophore ([6.6.6](/6.6.6)). The simplest, Ub–AMC, has the amine of 7-amino-4-methylcoumarin acylated by the C-terminal Gly76. In the amide the coumarin is weakly fluorescent; the DUB cleaves the Gly76–AMC amide, and the free aminocoumarin fluoresces strongly, allowing the kinetics to be followed in real time. Rhodamine 110 conjugates are used where a longer wavelength and a higher signal are needed. These substrates report the cleavage of a C-terminal amide, not of an isopeptide bond to another ubiquitin, so they miss the linkage specificity that is the point of many DUBs; for that, diubiquitins carrying a fluorophore–quencher pair or a polarization label are used, which change signal when the chain is cleaved.

### 12.2.2. Activity-Based Probes

A DUB with a catalytic Cys can be trapped by a ubiquitin whose C-terminal carboxyl group has been replaced by an electrophile that mimics the transition state of the cleavage. Such an electrophile reacts only with the active-site thiolate, which is much more reactive than other cysteines of the protein, and only when the protein is folded and active; this is the principle of activity-based protein profiling, treated in [6.6.5](/6.6.5). Three generations illustrate the design.

- Ub–VS has a vinyl sulfone (a Michael acceptor, as in Section 10.5.2) on the C-terminal Gly in place of the carboxylic acid; it reacts irreversibly with the Cys of active DUBs and was the first probe that labeled the active DUBs of a cell lysate.
- Ub–PA (propargylamide) has a terminal alkyne instead. The alkyne is unreactive toward thiols in solution, but in the active site the DUB Cys adds to it to give a vinyl thioether adduct; the reaction depends on the precise positioning produced by the specific recognition of ubiquitin, which makes the probe highly selective for DUBs.
- Ub–Dha carries dehydroalanine, an electrophile that reacts with the active-site Cys of E1, E2 and HECT or RBR E3 enzymes in turn, and thus follows the three steps of the cascade in a single reaction (Ovaa and coworkers).

These probes are made by semisynthesis ([6.6.3](/6.6.3)): ubiquitin truncated at Gly75 is expressed as an intein fusion and cleaved with a nucleophile that carries the warhead (for example a glycine vinyl sulfone or propargylamine), which replaces the thioester by an amide. A bioorthogonal handle or a fluorophore at the N terminus then allows detection or enrichment.

### 12.2.3. Making Defined Ubiquitin Chains

Cells produce mixtures. To study what a particular chain does, one needs milligrams of exactly one linkage, with the sites of ubiquitin that are not to be connected blocked. Enzymatic assembly uses E2 enzymes with an intrinsic linkage preference: UBE2K (or Cdc34) for Lys48, UBE2S for Lys11, and the UBE2N/UBE2V1 pair for Lys63 chains. Mutating the acceptor lysines of the proximal and distal ubiquitins to Arg, or blocking the C terminus of the acceptor, controls the length of the chain.

Chemical routes give access to linkages for which no selective enzyme exists. A protected Lys can be incorporated at a chosen position by genetic code expansion ([6.6.3](/6.6.3)), the protecting group removed afterward, and the free amine acylated with an activated ubiquitin. Alternatively, native chemical ligation ([6.5.33](/6.5.33#sec-33.7.7)) is carried out with a lysine bearing a thiol, so that ligation forms the native isopeptide and the thiol is then removed by desulfurization; the same logic has permitted the total chemical synthesis of ubiquitin itself and of chains of defined linkage. A third approach selects ubiquitin variants by phage display for tight binding to a particular E3 or DUB, which gives inhibitors and activators with a selectivity beyond that of small molecules ([6.6.16](/6.6.16)).

### 12.2.4. Finding Ubiquitinated Proteins and Sites

Mass spectrometry finds ubiquitination sites through a chemical accident of the digest. Trypsin cleaves after Arg74 of ubiquitin, leaving a Gly–Gly dipeptide (a mass increase of 114.04 Da) attached to the modified Lys of the substrate peptide; since trypsin does not cleave at a modified Lys, the site is marked by a missed cleavage as well. Antibodies that recognize the $\varepsilon$-GlyGly-lysine epitope enrich these remnant peptides from a complete digest with such efficiency that tens of thousands of ubiquitination sites could be catalogued from a single cell type ([6.6.5](/6.6.5)). The method has a limitation: the related modifiers NEDD8 and ISG15 leave the same remnant, so the remnant identifies a site but not the modifier.

Ubiquitinated proteins can also be isolated intact. Tandem ubiquitin-binding entities (TUBEs), several ubiquitin-binding domains fused in a chain, bind polyubiquitin with high affinity and, in a lysate, protect the chains from DUBs and the proteasome, so that a labile modification survives the isolation. Epitope-tagged ubiquitin expressed in cells allows the purification of all conjugates under denaturing conditions, which removes bound partners that are not covalently linked.

## 12.3. The Proteasome and Its Inhibitors

### 12.3.1. A Threonine Protease

The 26S proteasome unfolds and degrades ubiquitinated proteins ([7.3.20](/7.3.20)); its 20S core particle contains three proteolytic sites per half, the $\beta1$ (caspase-like), $\beta2$ (trypsin-like) and $\beta5$ (chymotrypsin-like) subunits. They are N-terminal nucleophile hydrolases: the nucleophile is the side-chain hydroxyl group of the N-terminal Thr1 of the mature subunit, whose own free $\alpha$-amino group acts as the base (through a bridging water) to activate it. This is the same covalent catalysis by an alcohol that a serine protease uses ([7.1.8](/7.1.8#sec-8.4.1)): the Thr1 oxygen adds to the carbonyl of a peptide bond, giving a tetrahedral intermediate and then an acyl–enzyme ester.

**Definition 12.3.1 (Proteasome Inhibitor)** A **proteasome inhibitor** is a molecule, usually a short peptide with an electrophilic group at one end, that binds the active sites of the 20S proteasome and forms a reversible or irreversible covalent bond with the nucleophilic Thr1.

### 12.3.2. Boronic Acid and Epoxyketone Warheads

Bortezomib, a dipeptide with a C-terminal boronic acid, was the first proteasome inhibitor to be used as a drug (approved in 2003 for multiple myeloma). Boron has an empty p orbital and is a **Lewis acid**; the Thr1 oxygen adds to it to give a tetrahedral, anionic boronate that mimics the tetrahedral intermediate of peptide hydrolysis. Because the adduct is a transition-state analog, the binding is tight (low nanomolar), but it can dissociate, so the inhibition is slowly reversible. The peptide part directs the warhead to the chymotrypsin-like site.

![Reversible covalent inhibition of the proteasome by a boronic acid (model compounds methanol, methylamine and methylboronic acid). The free amino group of Thr1 removes the proton from the hydroxyl group, whose oxygen adds to the empty p orbital of boron; the tetrahedral boronate that results imitates the tetrahedral intermediate of peptide hydrolysis](./plots/boronic-thr.py)

Carfilzomib, an approved tetrapeptide with an $\alpha',\beta'$-epoxyketone, is selective for the same site in a different way. The Thr1 hydroxyl group adds to the ketone to form a hemiketal, and the Thr1 amine then opens the epoxide at the terminal $\beta'$ carbon, so that both the oxygen and the nitrogen of the same residue are bonded to the inhibitor and a cyclic adduct is formed. The six-membered morpholine ring first proposed from the yeast epoxomicin structure was revised by structures of the human 20S proteasome (Schrader et al., *Science* 2016): the ring is a seven-membered 1,4-oxazepane. Only an N-terminal nucleophile with both a hydroxyl and an amino group can complete this double reaction, so epoxyketones barely react with other proteases, including serine and cysteine proteases that have an oxygen or sulfur nucleophile only. The adduct is irreversible. Ixazomib is an orally available drug that is a boronic acid in the form of its citrate ester, which hydrolyzes to the active acid in plasma.

```smiles
CC(C)C[C@@H](B(O)O)NC(=O)[C@H](Cc1ccccc1)NC(=O)c1cnccn1 bortezomib
CC(C)C[C@@H](C(=O)[C@]1(CO1)C)NC(=O)[C@H](Cc1ccccc1)NC(=O)[C@H](CC(C)C)NC(=O)[C@H](CCc1ccccc1)NC(=O)CN1CCOCC1 carfilzomib
```

### 12.3.3. Inhibiting the Cascade at the Top

Mechanism-based inhibitors have also been designed for the E1 enzymes. Pevonedistat (MLN4924), an adenosine analog in which the phosphate is replaced by a sulfamate, is an inhibitor of the NEDD8-activating enzyme. It is accepted by the E1 as if it were AMP, and its sulfamate nitrogen attacks the NEDD8 thioester that has formed on the E1 Cys; a covalent NEDD8–inhibitor adduct results, which mimics the NEDD8 adenylate and stays in the active site (substrate-assisted inhibition). Cullin–RING ligases need neddylation to be active, so the inhibitor blocks degradation of the large set of their substrates; it is also a useful control for degraders, as will be seen. The corresponding compound for the ubiquitin E1 (TAK-243) forms an adduct with ubiquitin.

## 12.4. Targeted Protein Degradation

### 12.4.1. PROTACs

An inhibitor needs a binding pocket that affects function, and many disease-causing proteins (scaffolds, transcription factors) have none. A degrader replaces inhibition by removal, and only requires a ligand that binds the target somewhere.

**Definition 12.4.1 (PROTAC)** A **proteolysis-targeting chimera** (PROTAC) is a heterobifunctional small molecule that consists of a ligand for a protein of interest, a ligand for an E3 ubiquitin ligase, and a linker between them. It induces the formation of a ternary complex, the ubiquitination of the target by the E3 and its degradation by the proteasome.

The concept was demonstrated in 2001 by Sakamoto, Crews and Deshaies with a peptide that recruited a target to an SCF ligase; the use of small-molecule E3 ligands began with ligands of MDM2 (nutlins) and developed rapidly after ligands for two E3 ligases were found that work in cells and that are small enough for drug-like molecules. The von Hippel–Lindau (VHL) ligands were designed from the hydroxyproline-containing degron of HIF-1$\alpha$ that VHL recognizes after prolyl hydroxylation (a minimal peptidomimetic is VH032); cereblon (CRBN) is bound by thalidomide and its analogs pomalidomide and lenalidomide. A bromodomain ligand (JQ1, [6.6.13](/6.6.13)) joined to either gives a BET protein degrader (dBET1 with a CRBN ligand, MZ1 with VH032).

```smiles
CC(=O)N[C@H](C(=O)N1C[C@H](O)C[C@H]1C(=O)NCc1ccc(-c2scnc2C)cc1)C(C)(C)C VH032
O=C1CCC(N2C(=O)c3ccccc3C2=O)C(=O)N1 thalidomide
Cc1sc2c(c1C)C(=N[C@@H](CC(=O)OC(C)(C)C)c1nnc(C)n1-2)c1ccc(Cl)cc1 JQ1
```

The pharmacology is event-driven, not occupancy-driven. A conventional inhibitor works only while it occupies the target, so it must be present at a concentration that saturates it. A PROTAC is released after ubiquitination and can act again on another target molecule, so substoichiometric amounts degrade the target; the effect lasts until the protein is resynthesized, and it removes all functions of the target, scaffolding included. The first PROTACs to enter clinical trials (2019) target the androgen receptor (ARV-110, bavdegalutamide) and the estrogen receptor (ARV-471, vepdegestrant); the latter was approved by the FDA in 2026 for ESR1-mutated breast cancer, the first PROTAC drug.

### 12.4.2. The Ternary Complex and the Hook Effect

The unit of action is the ternary complex, and its stability depends on more than the affinities of the two ends. Let target P and E3 ligase E bind the degrader L with dissociation constants $K_P$ and $K_E$. In the ternary complex, E may bind PL more tightly (positive cooperativity, because protein–protein contacts have been created between the two proteins) or less tightly than free L. The cooperativity factor is

$$
\alpha = \frac{K_E}{K_{E}^{\mathrm{ternary}}},
$$

where $K_{E}^{\mathrm{ternary}}$ is the dissociation constant of E from the binary PL complex; $\alpha > 1$ means the complex is stabilized. Crystal structures of MZ1 with VHL and the second bromodomain of BRD4 showed new protein–protein contacts that give positive cooperativity, and this explains why MZ1 degrades BRD4 in preference to BRD2 and BRD3, though its warhead JQ1 binds all three: the selectivity is created by the ternary complex, not by the ligand.

The same equilibria produce a distinctive dose–response behavior.

**Definition 12.4.2 (Hook Effect)** The **hook effect** of a bifunctional degrader is the decrease of the extent of degradation (and of ternary complex formation) at high degrader concentration, which gives a bell-shaped dose–response curve.

At low concentration, each added degrader molecule links one P to one E and the ternary complex increases. At high concentration the degrader saturates each protein separately: most P is present as PL and most E as EL, and a molecule of PL can only meet E if there is no free L on E; the binary complexes compete with the ternary complex. The calculation of the three-body equilibrium (the script solves the mass balances numerically) gives the bell-shaped curves of the figure, whose height and width increase with the cooperativity $\alpha$.

![Ternary complex as a fraction of total target as a function of degrader concentration, from the equilibrium of the three-body system (total target and E3 10 nM, both binary dissociation constants 100 nM). The ternary complex passes through a maximum and then falls as binary complexes take over (hook effect). Positive cooperativity ($\alpha > 1$) makes the maximum higher and broader; with negative cooperativity almost no ternary complex forms](./plots/hook-effect.py)

The practical consequences are that a degrader has to be tested over a wide concentration range (a high concentration that is meant to be "more active" can show no activity) and that the linker, which fixes the geometry of the ternary complex, is not a passive spacer. Its length, rigidity and attachment point (exit vector) decide which protein–protein contacts are possible, and with them the cooperativity; small changes in linker length can switch selectivity or abolish activity. The molecules, with molecular weights of 700–1100, fall outside the usual rules for oral drugs ([6.6.15](/6.6.15)), and permeability and solubility are the main constraints of development.

### 12.4.3. Molecular Glues

**Definition 12.4.3 (Molecular Glue)** A **molecular glue** is a small molecule that induces or stabilizes the interaction between two proteins that would not otherwise interact (or would do so weakly), and that has no separate ligand for each.

A glue is smaller than a PROTAC because it has a single binding site, on one protein, and alters its surface so that the second protein binds. The paradigm is thalidomide. In the 2010s it was found to bind CRBN, the substrate receptor of the CRL4 ligase, and to change what CRBN recognizes. The glutarimide ring of thalidomide, lenalidomide and pomalidomide sits in a pocket formed by three Trp residues of CRBN, and the part of the molecule that projects from the pocket creates a new surface that recruits "neosubstrates": the transcription factors IKZF1 and IKZF3 (the basis of the activity of lenalidomide in multiple myeloma), casein kinase 1$\alpha$ (lenalidomide in myelodysplastic syndrome with a 5q deletion) and, with other compounds, GSPT1. The neosubstrates share a structural motif, a $\beta$-hairpin loop with a critical Gly (the "G-loop"), that fits the new surface. The aryl sulfonamide indisulam acts in a similar way and links the splicing factor RBM39 to the ligase receptor DCAF15. Plants use the same principle: the hormone auxin is a molecular glue between its receptor TIR1 and the Aux/IAA repressors, which are then ubiquitinated and degraded ([7.1.15](/7.1.15#sec-15.5.2)). The related immunophilin-based stabilizers (FKBP–rapamycin–FRB) are discussed in [6.6.15](/6.6.15).

```smiles
Nc1cccc2c1CN(C2=O)C1CCC(=O)NC1=O lenalidomide
```

Glues were discovered by chance, and their mechanism was understood only after their clinical use. Because a PROTAC has two ligands whose properties can be optimized separately, it is more amenable to design, while a glue has more favorable drug-like properties; systematic discovery of glues, through screens for compounds that reduce a target in cells followed by mechanistic deconvolution, or through chemistry of ligands that bind E3 receptors covalently, is now being developed.

### 12.4.4. Other Routes and Evaluation

The ubiquitin–proteasome system is not the only machinery that can be recruited. Lysosome-targeting chimeras (LYTACs) are bifunctional molecules in which an antibody or ligand for an extracellular or membrane protein is connected to a glycopeptide ligand of the cation-independent mannose 6-phosphate receptor; the receptor internalizes the complex and delivers it to the lysosome ([7.3.11](/7.3.11)), which brings secreted and membrane proteins, outside the reach of PROTACs, into range. Related approaches recruit the autophagy machinery.

The evidence that a compound is a degrader and acts by the intended mechanism is assembled from several kinds of experiments. Degradation is quantified by the half-maximal degradation concentration $\mathrm{DC}_{50}$ and the maximal extent $D_{\max}$, with the time course; selectivity is assessed by quantitative proteomics of the whole cell ([6.6.5](/6.6.5)). Mechanism is tested by rescue: free E3 ligand or an inactive epimer (for VHL, the cis-hydroxyproline diastereomer) as a competitor, a proteasome inhibitor, and an inhibitor of neddylation (pevonedistat) all prevent degradation if the compound works as designed. Ternary complex formation is measured in vitro by time-resolved FRET, AlphaLISA, surface plasmon resonance or calorimetry, from which cooperativity is obtained ([7.6.8](/7.6.8)).

## Summary

- The ubiquitin cascade is acyl-transfer chemistry: carboxylate to adenylate (E1), thioester to thioester (E2), amide (isopeptide, E3). RING E3s are scaffolds, HECT and RBR E3s form thioesters (Definition 12.1.1); deubiquitinases (Definition 12.1.2) are cysteine proteases or Zn metalloproteases.
- Fluorogenic substrates (Ub–AMC) measure DUB activity; Ub–VS, Ub–PA and Ub–Dha are activity-based probes that react with active-site Cys residues; defined chains are made enzymatically or by chemical ligation; the GlyGly remnant antibody identifies sites.
- The proteasome is an N-terminal Thr hydrolase. Boronic acids (bortezomib) form reversible tetrahedral adducts and epoxyketones (carfilzomib) irreversible cyclic (1,4-oxazepane) adducts with Thr1 (Definition 12.3.1); sulfamate adenylate analogs trap E1 enzymes.
- PROTACs (Definition 12.4.1) link a target ligand to an E3 ligand; their activity depends on the ternary complex and its cooperativity $\alpha$, and the dose–response curve is bell-shaped (Definition 12.4.2).
- Molecular glues (Definition 12.4.3) such as lenalidomide change the surface of an E3 receptor to recruit neosubstrates; LYTACs extend degradation to extracellular proteins.

## Questions

1. Why does a RING E3 ligase need no active-site Cys, while HECT and RBR ligases do, and what does this mean for choosing a probe?

   **Answer** A RING ligase acts as a scaffold: it binds E2~ubiquitin and the substrate in a geometry in which the substrate Lys attacks the thioester of the E2 directly, so ubiquitin is never bound to the E3. HECT and RBR ligases pass ubiquitin through a thioester on their own Cys (transthioesterification from the E2), and then to the Lys. An electrophilic probe that traps a nucleophilic Cys, such as Ub–Dha, therefore labels HECT and RBR enzymes in an activity-dependent manner but will not report the activity of RING ligases; for these, one has to follow the product (chains, GlyGly sites) or use probes that detect the E2~ubiquitin conjugate.

2. Carfilzomib reacts with the proteasome and hardly at all with other proteases. Explain with the chemistry of the warhead.

   **Answer** The $\alpha',\beta'$-epoxyketone reacts with Thr1 in two steps: the hydroxyl group adds to the ketone to give a hemiketal, and the free $\alpha$-amino group of the same residue opens the epoxide to give a seven-membered 1,4-oxazepane ring (originally described as a six-membered morpholine). Both the oxygen and the nitrogen of a single N-terminal residue are needed, and only N-terminal nucleophile hydrolases such as the proteasome have this arrangement. Serine and cysteine proteases have only one nucleophilic heteroatom and can form the hemiketal or hemithioketal reversibly but cannot complete the second step; the cooperative double reaction explains both the irreversibility and the selectivity.

3. A PROTAC degrades its target in cells at 100 nM but shows less degradation at 10 $\mu$M. The target is correctly ubiquitinated at 100 nM. Explain, and describe a control showing that the loss at 10 $\mu$M is not toxicity.

   **Answer** This is the hook effect: at 10 $\mu$M the PROTAC saturates the target and the E3 ligase separately, so that most of the target is in the binary complex PL and most of the ligase in EL; the ternary complex needs a free partner and therefore falls. Toxicity can be excluded by a dose–response curve over a wider range, by showing that the degrader at the same concentration does not affect unrelated proteins (proteomics) and by showing that a mixture of the two separate ligands at a high concentration also prevents degradation by competition, as expected for the binary-complex mechanism.

4. Lenalidomide does not degrade proteins in cells that lack CRBN. What does this show about its mechanism, and why would a simple CRBN inhibitor not do the same?

   **Answer** The compound does not act through its target protein's function but through a gain of function of CRBN: by binding in the Trp pocket it changes the surface of the CRL4$^\mathrm{CRBN}$ ligase so that proteins such as IKZF1/3 become substrates. Without CRBN there is no ligase to redirect. A competitive ligand that occupies the pocket without creating a new surface blocks the ligase instead of redirecting it and, in fact, antagonizes the glue; the activity is a property of the complex (drug plus receptor), which also explains why glues are difficult to find by binding assays.

5. How would you show, using the reagents of this chapter, that a protein is degraded by a cullin–RING ligase in a ubiquitin- and proteasome-dependent manner after treatment with a compound?

   **Answer** Pretreat cells with a proteasome inhibitor (bortezomib): if degradation requires the proteasome, the protein is stabilized, and ubiquitinated species accumulate (visible with an anti-ubiquitin antibody or a TUBE pull-down). Pretreat with pevonedistat, which blocks neddylation and so inactivates all cullin–RING ligases: rescue indicates a CRL. Use an E1 inhibitor (TAK-243) for the dependence on ubiquitination in general. The identity of the receptor is tested by knock-out of the candidate (for example CRBN or VHL), and ubiquitination sites on the target can be mapped by GlyGly remnant proteomics before and after treatment.
