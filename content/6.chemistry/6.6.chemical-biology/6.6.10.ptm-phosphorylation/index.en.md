---
title: The Chemistry of Posttranslational Modification and Phosphorylation
description: Posttranslational modification as group transfer from activated cofactors; writers, erasers and readers; phosphomimetics, nonhydrolyzable phosphoamino acid analogs and genetically encoded phosphoserine; the chemistry of phosphoryl transfer by kinases and phosphatases; phosphopeptide enrichment, ATPγS tagging and kinase reporters; ATP-competitive, allosteric and covalent kinase inhibitors; protein lipidation and the Rheb–PDEδ case.
---

The proteome is far larger than the genome, and most of the difference is chemistry done after translation. Almost every protein is modified at one or more side chains once it has been made: a phosphate here, an acetyl or methyl group there, a lipid, a sugar, a whole protein (ubiquitin). These **post-translational modifications** change charge, size, hydrophobicity and hydrogen-bonding pattern at a single residue, and thereby switch activity, localization, stability or binding partners. The biology of signaling built on them is treated in [7.1.15](/7.1.15) and [7.3.18](/7.3.18); this chapter asks the chemical biologist's question instead. What reaction puts the group on, what reaction takes it off, and how can we make a protein carrying exactly one defined modification, detect it, or perturb the enzyme that installs it?

Modifications are difficult to study for a chemical reason. A modified residue is present at partial occupancy, often on a small fraction of the copies of a protein, the group may be labile, and the modifying enzymes act on many substrates at once. Genetics cannot reach the modification itself, only the residue it sits on. The chapter first sets out the common logic of group transfer (Section 10.1), then the tools for making and mimicking modified proteins (10.2), the physical organic chemistry of the most important case, phosphorylation (10.3), the methods for monitoring it (10.4) and the design of kinase inhibitors (10.5). It closes with protein lipidation, where a small case study shows how a synthetic, homogeneous modified protein answers a question that cell biology could not (10.6). Glycosylation, ubiquitination and histone modification each have their own chapter ([6.6.11](/6.6.11), [6.6.12](/6.6.12), [6.6.13](/6.6.13)).

## 10.1. The Chemical Logic of Modification

### 10.1.1. Group Transfer from Activated Cofactors

Nearly all modifications share one mechanism: an enzyme transfers a chemical group from a small, activated cofactor to a nucleophilic side chain. The cofactor supplies the free energy. Adenosine triphosphate ($\ce{ATP}$) donates its $\gamma$-phosphoryl group, acetyl coenzyme A ($\ce{acetyl-CoA}$) an acetyl group through its **thioester**, **S-adenosylmethionine** ($\ce{SAM}$) a methyl group through its sulfonium center, and UDP-sugars a glycosyl group. Because the donor is thermodynamically activated, the transfer is essentially irreversible by itself; removal requires a second enzyme that performs a different reaction (hydrolysis, or an oxidation), which is how cells make a modification reversible and regulated ([7.1.9](/7.1.9#sec-9.5.3)).

| Modification | Donor | Group transferred | Residues | Typical bond formed | Removed by |
|---|---|---|---|---|---|
| Phosphorylation | ATP | $\ce{PO3^2-}$ | Ser, Thr, Tyr (also His, Asp) | phosphate monoester | phosphatases |
| Acetylation | acetyl-CoA | acetyl | Lys $\varepsilon$-N, protein N terminus | amide | deacetylases |
| Methylation | SAM | methyl | Lys, Arg | alkylammonium, guanidinium | oxidative demethylases (Lys) |
| Glycosylation | UDP-sugars, dolichol-linked glycans | glycosyl | Asn, Ser, Thr | N- or O-glycoside | glycosidases |
| Ubiquitination | ATP, then a thioester cascade | ubiquitin | Lys | isopeptide | deubiquitinases |
| Prenylation | farnesyl or geranylgeranyl diphosphate | $\mathrm{C}_{15}$ or $\mathrm{C}_{20}$ isoprenoid | Cys near the C terminus | thioether | (essentially none) |
| Palmitoylation | palmitoyl-CoA | palmitoyl | Cys | thioester | thioesterases |
| Myristoylation | myristoyl-CoA | myristoyl | N-terminal Gly | amide | (essentially none) |
| ADP-ribosylation | $\ce{NAD+}$ | ADP-ribose | Arg, Glu, Ser, others | glycoside | hydrolases |

The table also shows how chemistry limits biology. A thioester such as S-palmitoyl-Cys is labile enough to be removed in minutes to hours by thioesterases and is therefore a *reversible* switch, whereas the thioether of a farnesylated Cys and the amide of N-myristoyl-Gly cannot be hydrolyzed under cellular conditions and act as permanent anchors for the life of the protein. Whether a modification is regulatory or structural often follows from the stability of the bond it forms.

### 10.1.2. Side Chains as Nucleophiles

Group transfer requires a nucleophile at the target residue. The reactivity ranking of side chains is the one set out in [6.5.33](/6.5.33#sec-33.3.5): the thiolate of Cys is by far the best nucleophile at neutral pH ($\mathrm{p}K_\mathrm{a} \approx 8.3$ for the free amino acid, and often much lower in an active site), the $\varepsilon$-amino group of Lys is a good nucleophile only in its small deprotonated fraction ($\mathrm{p}K_\mathrm{a} \approx 10.5$), and the alcohols of Ser, Thr and Tyr are poor nucleophiles that need an enzymatic general base. Two consequences matter for chemical biology. First, Cys is the residue on which both biology (palmitoylation, prenylation, disulfides) and synthetic electrophiles (Section 10.5) converge. Second, an enzyme that modifies Lys must hold it deprotonated in a pocket, a point that returns for acetyltransferases and methyltransferases in [6.6.13](/6.6.13).

### 10.1.3. Writers, Erasers and Readers

**Definition 10.1.1 (Writer, Eraser and Reader)** In a regulatory modification system, an enzyme that installs the modification is a **writer**, an enzyme that removes it is an **eraser**, and a protein domain that binds the modified residue in a sequence context and passes on the signal is a **reader**. Together they form a **writer–eraser–reader** system.

Kinases are writers, phosphatases erasers, and the SH2 domains that bind phosphotyrosine are readers ([7.1.15](/7.1.15#sec-15.3.1)). The terminology is borrowed from chromatin biology, where it is most developed ([6.6.13](/6.6.13)), but it organizes the whole field and also defines the tool kit. Each of the three components can be targeted by a different kind of chemistry:

```mermaid
flowchart LR
    W["Writer<br/>kinase, acetyltransferase, ..."] -->|"installs mark<br/>(cofactor: ATP, acetyl-CoA, SAM)"| M["Modified protein"]
    M -->|"removes mark<br/>(hydrolysis, oxidation)"| E["Eraser<br/>phosphatase, deacetylase, ..."]
    E --> U["Unmodified protein"]
    U --> W
    M -->|"binds mark"| R["Reader domain<br/>(SH2, bromodomain, ...)"]
    R --> O["Downstream output"]
```

Inhibitors, cofactor analogs and engineered enzymes act on writers and erasers; modified peptides, photo-cross-linkers and antibodies act on readers and marks; and defined modified proteins, made by the methods of the next section, let one study all three in vitro. A recurring difficulty is that a modification is identified by its enzyme, but the enzyme has dozens or hundreds of substrates, and a substrate has several modification sites. Assigning an enzyme to its substrates and a site to its function is the central problem of this chapter.

## 10.2. Mimicking and Installing Modifications

### 10.2.1. Phosphomimetic Substitutions

The simplest way to ask what a phosphate does at a site is to change the residue by site-directed mutagenesis. Replacing Ser or Thr with Ala removes the hydroxyl group and thus the possibility of phosphorylation; the phosphorylated state is imitated by replacing it with a carboxylate.

**Definition 10.2.1 (Phosphomimetic)** A **phosphomimetic** is a residue or amino acid analog whose side chain imitates the charge and hydrogen-bonding pattern of a phosphorylated Ser, Thr or Tyr without being a substrate for phosphatases. In its simplest form it is a mutation to Asp or Glu.

The approximation is crude. A phosphate monoester dianion carries two negative charges at physiological pH, a carboxylate only one; the phosphorus atom is tetrahedral and larger, with oxygens in a different geometry and a stronger, bidentate hydrogen-bond and metal-binding pattern; and the side chain is attached through a longer, differently oriented bond. Asp and Glu substitutions therefore reproduce the effect of phosphorylation at some sites and fail at others, and a negative result is uninformative. The alternative is to put in the real thing or a stable analog.

### 10.2.2. Nonhydrolyzable Phosphoamino Acid Analogs

Replacing the bridging oxygen of a phosphate ester by a carbon removes the hydrolytically labile P–O–C bond and gives a phosphonate that phosphatases cannot cleave. For phosphotyrosine this gives 4-phosphonomethylphenylalanine (Pmp). The replacement has an unexpected cost: the second acid dissociation constant of an alkylphosphonate ($\mathrm{p}K_{\mathrm{a2}} \approx 7$) is about one and a half units higher than that of an aryl phosphate ($\approx 5.7$), so that at pH 7.4 a considerable fraction of Pmp carries only one negative charge. Fluorination of the methylene group lowers $\mathrm{p}K_{\mathrm{a2}}$ back to about 5.7 through the strongly electron-withdrawing $\ce{CF2}$ group, and the resulting 4-(difluorophosphonomethyl)phenylalanine (F2Pmp) is the best mimic of phosphotyrosine currently available (Burke and coworkers).

```smiles
N[C@@H](Cc1ccc(OP(=O)([O-])[O-])cc1)C(=O)O pTyr
N[C@@H](Cc1ccc(CP(=O)([O-])[O-])cc1)C(=O)O Pmp
N[C@@H](Cc1ccc(C(F)(F)P(=O)([O-])[O-])cc1)C(=O)O F2Pmp
```

![Fraction of the dianion as a function of pH for phosphotyrosine, the methylene phosphonate Pmp and the difluoromethylene phosphonate F2Pmp (approximate $\mathrm{p}K_{\mathrm{a2}}$ values). The two electronegative fluorines shift the second acid dissociation of the phosphonate down to the value of an aryl phosphate, so F2Pmp is almost fully doubly charged at pH 7.4, as phosphotyrosine is; Pmp is not](./plots/phosphate-mimic-ph.py)

The principle, matching electrostatics and not only geometry, is generally applicable in design of isosteres. It is a design rule rather than a curiosity: peptides with F2Pmp bind SH2 domains and inhibit protein tyrosine phosphatases (PTPs) with affinities close to those of the true phosphopeptides, and as stable analogs they were used to solve structures of such complexes. Phosphoserine and phosphothreonine are harder, because their phosphonate analogs lack the $\beta$-oxygen that takes part in hydrogen bonding, and the phosphoramidates of phosphohistidine are acid-labile (they hydrolyze at the pH of standard peptide handling), which long hindered the field. Stable isosteres in which a triazole replaces the N–P bond (phosphotriazolylalanine) have made phosphohistidine accessible to antibody generation and have shown that this modification is more widespread than assumed.

### 10.2.3. Installing the Real Modification

Synthetic phosphopeptides are made by solid-phase peptide synthesis with phosphorylated building blocks ([6.5.33](/6.5.33#sec-33.7.6)), and long modified proteins by **native chemical ligation** of such a peptide to a recombinant fragment ([6.5.33](/6.5.33#sec-33.7.7)). The ligation chemistry, expressed protein ligation and the logic of splitting a protein into a synthetic and a recombinant part are the subject of [6.6.3](/6.6.3). Genetic code expansion offers a second route. An orthogonal aminoacyl-tRNA synthetase/tRNA pair directs the incorporation of a nonnatural amino acid at an amber stop codon in a living cell ([6.6.3](/6.6.3)). For O-phosphoserine this required three engineering problems to be solved together: a host strain with a high intracellular supply of the amino acid (a deleted phosphoserine phosphatase), an engineered phosphoserine-specific synthetase/tRNA pair, and an elongation factor Tu variant that accepts the strongly negative phosphoserine-tRNA. The first system (Park and coworkers, 2011) produced proteins with phosphoserine at a defined position in *Escherichia coli*, and extensions to phosphothreonine and to phosphotyrosine analogs have followed, though with lower yields. Because the cell does not have the kinase that would normally act at the site, such proteins are homogeneous in a way that kinase treatment in vitro never is (kinase reactions rarely go to completion and are rarely site-specific).

## 10.3. The Chemistry of Phosphoryl Transfer

### 10.3.1. A Kinetically Stable, Thermodynamically Activated Group

A phosphate monoester dianion is among the most unreactive groups of biochemistry. The spontaneous hydrolysis of methyl phosphate dianion at room temperature has a half-life of the order of $10^{12}$ years (Wolfenden), because the doubly charged ester repels the hydroxide ion and the other nucleophiles that would have to attack the phosphorus ([6.5.26](/6.5.26#sec-26.4)). Yet the transfer is thermodynamically downhill when the donor is ATP: the standard Gibbs energy of hydrolysis of ATP to ADP and phosphate is about $-30\,\mathrm{kJ\,mol^{-1}}$, against about $-14\,\mathrm{kJ\,mol^{-1}}$ for a phosphate monoester such as glucose 6-phosphate ([7.1.16](/7.1.16)). A kinase must therefore accelerate an extremely slow reaction by many orders of magnitude, and its selectivity for the right acceptor and donor has to come from binding energy alone. The same kinetic stability makes the phosphate an excellent regulatory mark: a phosphorylated protein stays phosphorylated until a phosphatase removes the group, and no spontaneous hydrolysis erases the signal.

The mechanism of phosphoryl transfer lies between two limits. In a dissociative (SN1-like) path the bond to the leaving group breaks first, producing a metaphosphate-like $\ce{PO3-}$ species, and in an associative (SN2-like, addition–elimination) path the nucleophile adds first to give a pentacoordinate phosphorane. For phosphate monoester dianions in water the transition state is loose and dissociative, with considerable bond breaking and little bond formation, while enzymes may tighten it. Stereochemical experiments with ATP carrying three different oxygen isotopes at the $\gamma$-phosphorus ($^{16}\mathrm{O}$, $^{17}\mathrm{O}$, $^{18}\mathrm{O}$) and a sulfur atom, a chiral phosphorothioate, showed in the 1970s–80s (Knowles) that most kinases invert the configuration at phosphorus: the transfer is a single in-line displacement from ATP directly to the substrate, with no phosphoenzyme intermediate. Where retention was found (two inversions), a covalent phosphoenzyme intermediate was shown to participate.

### 10.3.2. Kinases

Protein kinases share a conserved bilobal fold of about 250 residues; the human genome encodes roughly 500 of them (the kinome). ATP binds in the cleft between the lobes, its adenine ring making hydrogen bonds to the backbone of the hinge that links the lobes. The phosphates are held by a Mg$^{2+}$ pair (one metal bound by the conserved Asp of the DFG motif) and by a conserved Lys. A catalytic Asp, in the catalytic loop, positions and acts as a base for the substrate hydroxyl group, and the nearby Lys and Mg$^{2+}$ stabilize the developing negative charge on the transferring phosphoryl group. Next to the adenine pocket a gatekeeper residue controls access to a back pocket. These details govern selectivity, resistance and the design of inhibitors (Section 10.5). His kinases of two-component systems form a phosphoramidate on His as an intermediate and pass the phosphate to Asp ([7.1.15](/7.1.15#sec-15.5.1)).

### 10.3.3. Phosphatases

Phosphatases fall into three mechanistic groups. Protein tyrosine phosphatases use a nucleophilic Cys in a P-loop (the CX$_5$R motif) that attacks the phosphorus, forms a thiophosphate intermediate and is released by hydrolysis, with an Asp acting as a general acid for the leaving group and later as a base for water. The serine/threonine phosphatases of the PPP and PPM families are metalloenzymes with a binuclear metal center that activates a bound water molecule for direct in-line attack, with no covalent intermediate. The two-step Cys mechanism gives retention at phosphorus (two inversions), the direct metal-activated attack gives inversion, as the isotope experiments mentioned above showed for both. Phosphatases were long regarded as less specific than kinases, but their regulatory subunits and substrate-recruiting motifs supply the specificity, and inhibitors are therefore difficult to make: the active site is a highly charged, shallow pocket that binds anions, a poor target for cell-permeable small molecules (a reason why nonhydrolyzable phosphotyrosine analogs have been tools rather than drugs).

## 10.4. Monitoring Phosphorylation

### 10.4.1. Enrichment of Phosphopeptides

A phosphopeptide is typically present at substoichiometric levels in a proteolytic digest dominated by unmodified peptides. Detection by mass spectrometry ([6.4.15](/6.4.15), [7.9.9](/7.9.9)) therefore begins with a chemical selection step that exploits the phosphate group.

**Definition 10.4.1 (Phosphopeptide Enrichment)** **Phosphopeptide enrichment** is the selective capture of phosphorylated peptides from a complex digest on the basis of the metal-binding properties of the phosphate group.

In immobilized metal affinity chromatography (IMAC), Fe$^{3+}$ or Ga$^{3+}$ held on a chelating matrix such as nitrilotriacetic acid binds the phosphate oxygens; the same principle underlies metal oxide chromatography with $\ce{TiO2}$ and $\ce{ZrO2}$, where the phosphate coordinates the surface titanium atoms in a bidentate manner. The selectivity follows the principle of **hard and soft acids and bases**: the oxygen donors of a phosphate dianion are hard bases and bind strongly to the hard Lewis acids Fe$^{3+}$ and Ti$^{4+}$. The Achilles heel is the carboxylates of Asp, Glu and the peptide C terminus, which are also hard oxygen donors and bind the same metals. They are suppressed by low pH, which protonates carboxylates (pK$_\mathrm{a}$ about 4) but leaves the stronger phosphate acid mostly deprotonated, by competing additives such as lactic acid or 2,5-dihydroxybenzoic acid in the $\ce{TiO2}$ method, or by converting all carboxylates to methyl esters before IMAC. Phosphotyrosine, which is rare (a few percent of phosphosites), is captured separately with antibodies or SH2 domains. In collision-induced fragmentation, phosphoserine and phosphothreonine tend to lose the group as phosphoric acid (a neutral loss of 98 Da) because the ester at an aliphatic hydroxyl is prone to $\beta$-elimination, which is a diagnostic signature but also competes with backbone cleavage; electron-based fragmentation preserves the modification and helps to localize the site.

A classical chemical alternative converts the phosphorylated residue itself. Under strongly basic conditions, phosphoserine and phosphothreonine undergo $\beta$-elimination to dehydroalanine and dehydroaminobutyric acid, which add a thiol in a Michael reaction; with a biotinylated or otherwise tagged thiol the former phosphosite is now captured. The method loses the information on what the group was (O-GlcNAc and other $\beta$-eliminable groups behave the same way) and is largely superseded by enrichment, but it illustrates how a labile group can be replaced by a stable tag.

### 10.4.2. Thiophosphate Tagging and Analog-Sensitive Kinases

Most kinases accept $\mathrm{ATP}\gamma\mathrm{S}$, in which one oxygen of the $\gamma$-phosphate is replaced by sulfur, and transfer a thiophosphate to their substrates. The thiophosphate ester is resistant to phosphatases and, unlike a phosphate, its sulfur is a nucleophile that can be alkylated selectively. Alkylation with *p*-nitrobenzyl mesylate gives a thiophosphate ester that is a new epitope; an antibody against it detects exactly the proteins phosphorylated in the reaction.

```smiles
Nc1ncnc2c1ncn2[C@@H]1O[C@H](COP(=O)([O-])OP(=O)([O-])OP(=O)([O-])[S-])[C@@H](O)[C@H]1O ATPγS
```

The assay is made kinase-specific by enlarging the ATP pocket of one kinase, by mutating its gatekeeper residue to a small one (Gly or Ala), so that it alone accepts a bulky $N^6$-substituted ATP$\gamma$S analog that no wild-type kinase can use. Only the substrates of this analog-sensitive kinase become labeled, even in a lysate that contains hundreds of other kinases. The "bump-and-hole" principle behind it, which also yields analog-sensitive inhibition, belongs to chemical genetics ([6.6.7](/6.6.7)).

### 10.4.3. Kinase Activity Reporters

Fluorescent reporters make kinase activity visible in living cells. Genetically encoded biosensors fuse a substrate peptide, a phospho-binding domain (FHA or SH2) and a FRET pair of fluorescent proteins; phosphorylation of the substrate allows the intramolecular binding that changes the FRET efficiency ([7.1.15](/7.1.15#sec-15.7.2), [6.4.10](/6.4.10)). A chemical alternative is the chelation-enhanced fluorophore: an amino acid whose side chain contains an 8-hydroxyquinoline chelator for Mg$^{2+}$ is placed next to the target residue of a substrate peptide. Phosphorylation increases the affinity of the pendant dye for Mg$^{2+}$ because the new phosphate participates in the chelate, and the fluorescence increases. The probe reports the reaction of a purified kinase in real time, with no antibody or radioactivity.

## 10.5. Kinase Inhibitors

### 10.5.1. Binding Modes

The size of the kinome and the strong conservation of the ATP site make selectivity the central problem of kinase inhibitor design. The inhibitors are classified by binding mode.

- ATP-competitive (type I) inhibitors imitate the adenine ring and form one to three hydrogen bonds to the hinge, with a hydrophobic substituent extending toward the gatekeeper and the back pocket. They bind the active conformation, in which the DFG Asp points into the pocket.
- Type II inhibitors bind the inactive "DFG-out" conformation, using an additional pocket that opens when the Phe of the DFG motif flips; because that pocket is less conserved, selectivity is often higher. The classic case is the ABL inhibitor imatinib (the case study in [6.6.7](/6.6.7) and [6.6.15](/6.6.15)).
- Allosteric inhibitors bind outside the ATP site and give the greatest selectivity: the MEK inhibitors adjacent to ATP, and asciminib, which binds the myristoyl pocket of ABL, a site that physiologically binds the lipid anchor of Section 10.6.

### 10.5.2. Covalent Inhibitors

**Definition 10.5.1 (Covalent Kinase Inhibitor)** A **covalent kinase inhibitor** is an inhibitor that first binds the ATP site reversibly and then forms a covalent bond, usually with a Cys side chain near the pocket, through an electrophilic group (a **warhead**).

Binding is a two-step process: a reversible complex $\mathrm{E{\cdot}I}$ with dissociation constant $K_\mathrm{I}$, then bond formation with first-order rate constant $k_\mathrm{inact}$. For a given inhibitor concentration the observed rate of inactivation is $k_\mathrm{obs} = k_\mathrm{inact}[\mathrm{I}]/(K_\mathrm{I} + [\mathrm{I}])$, and the ratio $k_\mathrm{inact}/K_\mathrm{I}$ is the second-order efficiency that must be optimized ([7.1.9](/7.1.9#sec-9.4.4)); a plain $\mathrm{IC}_{50}$ is time-dependent for such inhibitors and cannot be used to rank them ([7.1.9](/7.1.9#sec-9.4.2)). The warhead must be unreactive until the molecule is bound, and at the right position the effective molarity of the target Cys is enormous. The typical warhead is an acrylamide, whose reactivity toward thiols is low enough to leave glutathione and most protein thiols untouched, but whose Michael addition to a Cys held in proximity is fast.

![Michael addition of a Cys thiolate to an acrylamide warhead (model compounds methanethiolate and N-methylacrylamide). The thiolate attacks the terminal carbon, and the electrons of the C=C and C=O bonds move onto oxygen; protonation of the enolate gives the stable thioether](./plots/cys-acrylamide.py)

Ibrutinib, approved in 2013 for mantle cell lymphoma, targets Cys481 at the edge of the ATP site of Bruton's tyrosine kinase; the third-generation EGFR inhibitor osimertinib targets Cys797 of EGFR. Both place an acrylamide where a cysteine, absent from most other kinases, is located.

```smiles
C=CC(=O)N1CCC[C@H](C1)n1nc(-c2ccc(Oc3ccccc3)cc2)c2c(N)ncnc21 ibrutinib
C=CC(=O)Nc1cc(Nc2nccc(-c3cn(C)c4ccccc34)n2)c(OC)cc1N(C)CCN(C)C osimertinib
```

The covalent strategy has a second advantage, in addition to selectivity from nonconserved Cys residues: a covalently bound inhibitor is not displaced by the high intracellular ATP concentration (about $1$–$5\,\mathrm{mmol\,L^{-1}}$), which is the usual reason why potent biochemical inhibitors lose activity in cells. Reversible covalent warheads, notably cyanoacrylamides, add the possibility that the thioether adduct forms and breaks, avoiding permanent haptenization of off-targets.

### 10.5.3. Resistance

Cancer cells treated with a kinase inhibitor acquire resistance by mutations that eliminate the interaction rather than the kinase activity, and the chemistry of the mutation points back to the design. The gatekeeper mutations (T790M in EGFR, T315I in BCR-ABL) replace a small Thr with a bulky residue; they were first thought to block access sterically and, in EGFR, in addition increase the affinity for ATP, which reduces the potency of every ATP-competitive inhibitor. Irreversible inhibitors designed against the mutant (osimertinib) overcame T790M, but then the mutation of the target Cys itself (C797S) removed the covalent anchor. Each generation is designed to a specific resistance mechanism, in the same way as antibiotics for bacterial resistance ([7.11.15](/7.11.15)), and the inhibitor and the resistance mutations form a chemical co-evolution that is discussed further with drug optimization in [6.6.15](/6.6.15).

## 10.6. Protein Lipidation: A Case Study

### 10.6.1. Chemistry of Lipid Modifications

**Definition 10.6.1 (Protein Lipidation)** **Protein lipidation** is the covalent attachment of a lipid, an acyl or an isoprenoid chain, to a protein, which increases hydrophobicity and anchors the protein to membranes or to hydrophobic binding pockets.

Three families are common (Section 10.1.1). *N*-Myristoylation attaches a $\mathrm{C}_{14}$ acyl group to the N-terminal Gly after removal of the initiator Met. *S*-Palmitoylation forms a thioester between a $\mathrm{C}_{16}$ acyl group and Cys; it is the only reversible lipid modification. *S*-Prenylation forms a thioether between a farnesyl ($\mathrm{C}_{15}$) or geranylgeranyl ($\mathrm{C}_{20}$) group and the Cys of a C-terminal CaaX motif, after which the three terminal residues are cleaved and the new C terminus is methylated.

```smiles
CC(C)=CCC/C(C)=C/CC/C(C)=C/CSC[C@H](N)C(=O)O S-farnesyl-Cys
CCCCCCCCCCCCCCCC(=O)SC[C@H](N)C(=O)O S-palmitoyl-Cys
CCCCCCCCCCCCCC(=O)NCC(=O)O N-myristoyl-Gly
```

The chemical reporters of [6.6.2](/6.6.2) make these modifications visible. Cells are fed fatty acids or isoprenoid alcohols carrying a terminal alkyne or azide, which the enzymes accept in place of the natural lipid; the tagged proteins are then conjugated with a fluorophore or biotin by click chemistry ([6.5.33](/6.5.33#sec-33.8.2)) for in-gel fluorescence or enrichment and identification by mass spectrometry ([6.6.5](/6.6.5)). The reactivity of the thioester gives a second, purely chemical readout, the acyl–biotin exchange: free thiols are first blocked, hydroxylamine then cleaves the thioesters selectively and the newly freed thiols are labeled with a biotinylated thiol-reactive reagent. Only the proteins that were S-acylated are captured.

### 10.6.2. Case: How Does a Farnesylated GTPase Reach Its Membrane?

*The problem.* Rheb, a small GTPase that activates mTORC1, is farnesylated at its CaaX motif. Farnesylation is required for its activity, and farnesyltransferase inhibitors were being developed as anticancer drugs, but it was unclear how a protein with a lipid anchor of that size is delivered to membranes and released. A protein that binds the farnesyl group inside a hydrophobic pocket could shield it in the cytosol: a candidate was PDE$\delta$, a protein of unknown function with a structural resemblance to the GDP dissociation inhibitor of Rho proteins.

*The chemical solution.* To test the hypothesis one needs milligram quantities of homogeneous, correctly folded farnesylated Rheb, a protein that cannot be expressed in this form in bacteria. It was assembled by expressed protein ligation ([6.6.3](/6.6.3)). The N-terminal part of Rheb (lacking the last eleven residues) was expressed as an intein fusion and released as a C-terminal thioester by thiolysis with a thiol such as sodium 2-mercaptoethanesulfonate (MESNA). The C-terminal octapeptide with a farnesylated and methyl-esterified Cys was made by solid-phase synthesis, with an N-terminal Cys to react in a native chemical ligation ([6.5.33](/6.5.33#sec-33.7.7)). The two pieces were joined in the presence of detergent to keep the lipopeptide soluble. The ligated protein was refolded, bound GDP in more than 90 % of the molecules and was active in a nucleotide-dissociation assay, so it could be used in quantitative binding experiments.

*The result.* Fluorescence polarization with a fluorescent GTP analog on Rheb showed that farnesylated Rheb binds PDE$\delta$ with a dissociation constant of about $0.4\,\mu\mathrm{mol\,L^{-1}}$. The farnesyl group is inserted into the hydrophobic pocket of PDE$\delta$. The active, GTP-bound forms of the small GTPases Arl2 and Arl3 bind PDE$\delta$ at a different site and release the cargo, so that Arl2/3-GTP acts as a cargo-release factor, in analogy with the GDI-like transport of Rho proteins (Ismail and coworkers, 2011). The work thus defined an unexpected solubilizing and delivery system for farnesylated proteins, and the pocket became a drug target: small molecules that occupy the PDE$\delta$ prenyl-binding pocket displace K-Ras from its membrane delivery system (deltarasin and successors, discussed in [6.6.15](/6.6.15)).

*What it shows.* The case is typical of chemical biology. The question could not be answered with the protein produced by cells, because the lipidated form is a minor and heterogeneous species, and the answer needed a defined molecule made by ligation chemistry. A second lipidation case illustrates the same logic with a different tool. The sirtuin SIRT6, long considered a poor deacetylase, was found to remove long-chain fatty acyl groups from lysine far more efficiently; using synthetic peptides with acyl chains of different length as substrates identified this "defatty-acylase" activity, and the proposed substrate was the secreted cytokine TNF$\alpha$, whose fatty-acylated lysines are removed by SIRT6 to regulate secretion (the enzymology of sirtuins is in [6.6.13](/6.6.13)).

## Summary

- Posttranslational modifications are group transfers from activated cofactors (ATP, acetyl-CoA, SAM, UDP-sugars) to nucleophilic side chains; the stability of the bond formed determines whether a modification is a reversible switch or a permanent anchor (Section 10.1.1). Writers, erasers and readers (Definition 10.1.1) are the three kinds of targets for chemistry.
- Phosphomimetics (Definition 10.2.1) are crude; F2Pmp matches the charge state of phosphotyrosine because its $\mathrm{p}K_{\mathrm{a2}}$ matches (the figure in Section 10.2.2); genetic code expansion and ligation deliver homogeneous modified proteins.
- A phosphate monoester dianion is kinetically inert and thermodynamically activated when attached to ATP; most kinases transfer the group by a single in-line displacement with inversion at phosphorus (Section 10.3.1).
- Phosphopeptides are enriched by hard Lewis acids (Fe$^{3+}$, $\ce{TiO2}$) with suppression of acidic peptides (Definition 10.4.1); ATP$\gamma$S with alkylation tags thiophosphorylated substrates, and a gatekeeper mutant with a bulky analog makes the labeling specific to one kinase.
- Kinase inhibitors are ATP-competitive, DFG-out or allosteric; covalent inhibitors (Definition 10.5.1) gain selectivity from nonconserved cysteines, are described by $k_\mathrm{inact}/K_\mathrm{I}$, and are defeated by mutation of the target Cys.
- Lipidation (Definition 10.6.1) can be traced with alkyne- or azide-tagged lipids, and defined lipidated proteins made by ligation showed that PDE$\delta$ binds the farnesyl group of Rheb.

## Questions

1. Why is a thioester the right bond for a reversible lipid modification, and a thioether the right bond for a permanent one?

   **Answer** A thioester is an activated acyl derivative: its carbonyl is attacked by water and by thiolates and amines far more readily than that of an oxygen ester or an amide, so thioesterases can hydrolyze S-palmitoyl-Cys on a time scale of minutes to hours, and the modification can be cycled. A thioether has no electrophilic carbonyl; its C–S bonds are not cleaved by any hydrolase under cellular conditions, so a farnesylated protein keeps its anchor until the protein is degraded. Whether a lipid cycles on and off a membrane or stays is therefore a consequence of the functional group chosen by evolution.

2. A researcher mutates a regulatory Ser to Asp and sees no effect on the protein's activity. Why can she not conclude that the phosphorylation of this Ser has no function? Which experiments would address the question better?

   **Answer** An Asp carries one negative charge, a phosphate monoester two; its geometry, hydrogen-bond pattern, metal binding and the distance of the charge from the backbone differ. Phosphorylation may also act by being recognized by a reader domain, which Asp usually is not. A negative result with Asp therefore shows only that Asp is not an adequate mimic. Better experiments install the real modification at the site: by genetic code expansion with phosphoserine, by semisynthesis (ligation of a phosphopeptide), or by in vitro phosphorylation with a kinase followed by verification of stoichiometry by mass spectrometry; the Ala mutant (loss of function) remains useful as the complementary control.

3. A phosphatase-resistant phosphotyrosine mimic is needed for a crystallography experiment with a SH2 domain. Why is F2Pmp preferred to Pmp, and why does the difluoro substitution at that position change binding?

   **Answer** The SH2 pocket recognizes the phosphotyrosine dianion through an Arg and other positively charged groups. Pmp has $\mathrm{p}K_{\mathrm{a2}} \approx 7.1$ and is only partly doubly charged at pH 7.4, so the electrostatic interaction is weaker. The two fluorines of the CF$_2$ group withdraw electrons and bring $\mathrm{p}K_{\mathrm{a2}}$ to about 5.7, the value of the aryl phosphate; the analog is then dianionic, and the fluorines can in addition accept hydrogen bonds at the position of the bridging oxygen.

4. An acrylamide-based kinase inhibitor shows an $\mathrm{IC}_{50}$ that decreases when the enzyme is preincubated for longer. How should the potency of such an inhibitor be reported, and why does the acrylamide warhead need to be weakly reactive?

   **Answer** The potency is $k_\mathrm{inact}/K_\mathrm{I}$, determined from the dependence of $k_\mathrm{obs}$ on $[\mathrm{I}]$ at several times (a single $\mathrm{IC}_{50}$ depends on the incubation time). The warhead should have low intrinsic reactivity toward thiols, such as glutathione in the cell at millimolar concentration and the many exposed cysteines of the proteome, so that bond formation occurs only after the reversible binding step has placed the electrophile next to the target Cys; the reactivity can be tuned by substituents on the acrylamide and measured as a half-life with glutathione.

5. Design an experiment to find the substrates of one kinase in a cell lysate that contains 500 kinases.

   **Answer** Use the analog-sensitive approach. Mutate the gatekeeper residue of the kinase of interest to Gly or Ala, enlarging its ATP pocket (check that the mutant remains active). Add a bulky $N^6$-substituted ATP$\gamma$S analog to the lysate: wild-type kinases cannot use it, so only the mutant transfers its thiophosphate group, and only to its direct substrates. Alkylate the thiophosphate esters with *p*-nitrobenzyl mesylate, enrich them with the anti-thiophosphate-ester antibody and identify the proteins and sites by mass spectrometry. The controls are the same experiment with the wild-type kinase and without the analog.
