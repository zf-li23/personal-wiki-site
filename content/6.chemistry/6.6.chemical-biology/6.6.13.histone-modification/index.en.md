---
title: The Chemistry of Histone Modification
description: The chemical classes of histone marks (acetylation, methylation, other acylations, phosphorylation, ubiquitination); the mechanisms of acetyltransferases, zinc-dependent deacetylases, sirtuins, SET-domain methyltransferases, LSD1 and JmjC demethylases; inhibitors and probes (SAHA, romidepsin, JQ1, SAM analogs); the preparation of homogeneous modified histones by ligation, methyllysine analogs and genetic code expansion; the recognition chemistry of reader domains; cofactor metabolism and disease.
---

The DNA of a eukaryotic cell is wrapped around octamers of histone proteins ([7.2.4](/7.2.4)), and the flexible N-terminal tails of the histones protrude from the nucleosome and carry the largest density of post-translational modifications known. Acetyl, methyl, phosphoryl and other groups are added to and removed from specific residues, and each mark changes the chromatin around it, directly by altering charge and packing and indirectly by recruiting proteins that recognize it ([7.2.15](/7.2.15)). The biology, the **histone code** hypothesis and its limits are in the chapters just cited; this chapter explains what these marks are as chemistry, how the enzymes that write and erase them work, and how chemical tools turn the system into something experiments can control.

Histone modifications are the best-developed example of the general scheme of [6.6.10](/6.6.10): each mark has a writer, an eraser and a reader, the cofactors (acetyl-CoA, **S-adenosylmethionine**, NAD$^+$, 2-oxoglutarate, FAD) come from central metabolism, and the questions that chemistry can answer are mechanism, inhibition, preparation of defined modified proteins and recognition. The chapter follows that order: classification of marks (13.1), catalytic mechanisms (13.2), inhibitors and probes (13.3), homogeneous modified histones (13.4), reader recognition (13.5), and the connection to metabolism and disease (13.6).

## 13.1. A Chemical Classification of Histone Marks

### 13.1.1. Lysine, Arginine and Serine/Threonine

The marks fall into a small number of chemical types, each of which changes the side chain in a different way.

| Mark | Residue | Change in the side chain | Example |
|---|---|---|---|
| Acetylation | Lys | $\ce{-NH3+}$ becomes an amide: charge neutralized, size increases | H3K9ac, H3K27ac, H4K16ac |
| Methylation, 1–3 methyl groups | Lys | amine remains basic and charged, but gains size and hydrophobicity; hydrogen-bond donors are lost one by one | H3K4me3 (active promoters), H3K9me3 (heterochromatin), H3K27me3 (Polycomb repression) |
| Methylation, mono, symmetric or asymmetric di | Arg | guanidinium stays charged; hydrogen-bond donors are lost | H4R3me2 |
| Other acylations (propionyl, butyryl, crotonyl, succinyl, malonyl, $\beta$-hydroxybutyryl, lactyl) | Lys | amide with a longer, branched, unsaturated or negatively charged acyl group | H3K9cr, H3K18la |
| Phosphorylation | Ser, Thr | adds two negative charges | H3S10ph in mitosis |
| Ubiquitination | Lys | adds a 76-residue protein | H2AK119ub1, H2BK120ub1 |

```smiles
CC(=O)NCCCC[C@H](N)C(=O)O Nε-acetyllysine
CNCCCC[C@H](N)C(=O)O Nε-monomethyllysine
C[N+](C)(C)CCCC[C@H](N)C(=O)O Nε-trimethyllysine
C/C=C/C(=O)NCCCC[C@H](N)C(=O)O Nε-crotonyllysine
```

Acetylation and methylation differ fundamentally. Acetylation removes the positive charge of the lysine, weakens the electrostatic attraction between the histone tails and the DNA phosphate backbone and creates an amide that can be recognized by specific domains. Methylation does not change the charge at all, and its effect is therefore almost entirely one of recognition: the three methylation states of one lysine are three different chemical entities, each read by different proteins, because each loses a hydrogen-bond donor and adds bulk and hydrophobicity (Section 13.5). The reversibility of both marks is chemical in nature: an amide can be hydrolyzed (acetylation, by hydrolases), whereas a C–N bond to a methyl group is chemically inert and can only be removed by oxidation (Section 13.2.3), which is why demethylation required an unusual kind of enzyme and was discovered late.

### 13.1.2. Metabolites as Cofactors

The acyl marks show how metabolism is written into chromatin. Each acyl group is delivered as an acyl-CoA, the thioester of coenzyme A ([6.5.26](/6.5.26#sec-26.8.5)): acetyl-CoA from glucose and fatty-acid oxidation, propionyl-CoA and butyryl-CoA from fatty acids and amino acids, crotonyl-CoA from fatty-acid and amino-acid oxidation, succinyl-CoA from the citric acid cycle, and the $\beta$-hydroxybutyryl and lactyl groups from ketone body and lactate metabolism. The extent of a mark depends on the concentration of its donor, and because the acyltransferases are promiscuous, the cell's metabolic state is reflected in the composition of acylation. This coupling of chromatin to metabolism is revisited in Section 13.6 and has been a major motivation for the study of non-acetyl acylations. The bond that forms is the same amide in each case, and the mechanisms below apply to all.

## 13.2. Catalytic Mechanisms of Writers and Erasers

### 13.2.1. Acetyltransferases and Deacetylases

Histone acetyltransferases ([7.2.15](/7.2.15)) are of three main kinds. In the GNAT family (Gcn5, PCAF) acetyl-CoA and the histone peptide bind in a ternary complex, a conserved Glu acts as a general base to deprotonate the $\varepsilon$-ammonium group of the lysine, and the free amine attacks the carbonyl of the thioester directly: a tetrahedral intermediate collapses with release of coenzyme A thiolate and the acetylated lysine. MYST enzymes (Esa1, Tip60) form instead an acetyl–Cys intermediate, in a ping-pong mechanism in which the acetyl group is first passed to an active-site Cys, and p300/CBP use a "hit-and-run" mechanism with an unusually loose ternary complex. All use the same activated donor: the thioester carbonyl is a better acyl donor than an amide or ester, and the leaving group is the stabilized thiolate of CoA.

Histone deacetylases come in two chemically unrelated families, which is why inhibitors of one do not touch the other. The class I, II and IV enzymes (**histone deacetylase**s, HDAC1–11) are zinc-dependent amidohydrolases. A Zn$^{2+}$ ion at the bottom of a narrow channel polarizes the carbonyl of the acetyl-lysine and activates a bound water molecule; His–Asp charge-relay pairs act as general base and acid. The nucleophilic water adds to the amide carbonyl to give a tetrahedral intermediate stabilized by the zinc and a nearby Tyr, which collapses to lysine and acetate. The reaction is thermodynamically driven by the hydrolysis of the amide, which in water is not a favored reaction, and is therefore kinetically slow without catalyst.

**Definition 13.2.1 (Sirtuin)** A **sirtuin** is a member of the family of NAD$^+$-dependent protein deacylases (SIRT1–7 in humans). The enzyme uses $\ce{NAD+}$ as a cosubstrate: it cleaves the nicotinamide from NAD$^+$ and transfers the acyl group of the substrate lysine to the ADP-ribose that remains.

The sirtuin mechanism is a chemical surprise, because it consumes a molecule of NAD$^+$ per deacylation. The carbonyl oxygen of the acyl-lysine attacks C1′ of the nicotinamide riboside in an SN1- or SN2-like reaction, so that nicotinamide departs and a positively charged O-alkylimidate (peptidyl imidate) intermediate forms. The 2′-hydroxyl group of the ribose then attacks the imidate carbon, a water adds, and the tetrahedral intermediate collapses to the deacylated lysine and 2′-O-acyl-ADP-ribose. Nicotinamide is a product inhibitor, because it can attack the intermediate and re-form NAD$^+$ (base exchange), a connection between sirtuin activity and the cellular NAD$^+$ balance. Sirtuins differ in the acyl groups they prefer. SIRT1–3 are efficient deacetylases, SIRT5 removes negatively charged acyl groups (succinyl, malonyl and glutaryl), and SIRT6, which is a poor deacetylase, removes long-chain fatty acyl groups with much greater efficiency, as already seen for TNF$\alpha$ in [6.6.10](/6.6.10#sec-10.6.2).

### 13.2.2. Lysine Methyltransferases

**Definition 13.2.2 (Lysine Methyltransferase)** A **lysine methyltransferase** is an enzyme that transfers the methyl group of S-adenosylmethionine to the $\varepsilon$-amino group of a lysine, forming mono-, di- or trimethyl-lysine and S-adenosylhomocysteine.

The chemistry is a plain nucleophilic substitution ([6.5.8](/6.5.8)). The sulfonium ion in SAM has three bonds to S$^+$, and a nucleophile can attack any of the three carbons; in the active site only the methyl group is exposed, and the reaction is an SN2 displacement with the sulfide as the leaving group, the best of any biological methyl donors because the cationic sulfur makes the methyl carbon strongly electrophilic ([6.5.26](/6.5.26#sec-26.8.3)). The enzyme has two tasks: to position the lysine nitrogen opposite the C–S bond, and to supply the nucleophile as a free amine, since a lysine with a $\mathrm{p}K_\mathrm{a}$ of 10.5 is more than 99.9 % protonated in water. Lysine enters a narrow channel in the SET domain from the surface, passes the cofactor-binding site and is deprotonated in the buried part, with the help of a network of hydrogen bonds with water and conserved residues.

![Methylation of lysine by a SET-domain methyltransferase (model compounds methylamine and a sulfonium for SAM, where Ado is 5′-deoxyadenosine and R the amino-acid part). The lysine lone pair attacks the methyl carbon from the face opposite sulfur, the C–S bond breaks with sulfur taking the pair, and the methylated ammonium ion and S-adenosylhomocysteine are formed in one SN2 step](./plots/set-methyl-transfer.py)

How many methyl groups are added is set by the geometry of the channel. In some enzymes the channel contains a Phe or Tyr whose side chain blocks the addition of a third methyl; replacing a single such residue converts a mono- or dimethylase into a trimethylase and the reverse (the Phe/Tyr switch), which shows that product specificity is a matter of the volume of the cavity, not of a different chemistry. Arginine methylation is carried out by the PRMT family with a different fold and a different base, and one enzyme without a SET domain, DOT1L, methylates H3K79 within the histone fold, which lies on the surface of the nucleosome rather than in a tail, and depends on a modification elsewhere (ubiquitin on H2BK120, Section 13.4).

### 13.2.3. Demethylases: Two Ways to Break a C–N Bond

A methyl group on nitrogen cannot be hydrolyzed. It has to be oxidized so that the carbon becomes an electrophile, and the cell uses two different oxidations, one of which has a chemical limit.

**Definition 13.2.3 (Histone Demethylase)** A **histone demethylase** is an oxidative enzyme that removes a methyl group from a methylated lysine or arginine of a histone, by hydroxylating or dehydrogenating the N-methyl group so that it leaves as formaldehyde.

The first histone demethylase to be discovered (LSD1, now KDM1A, in 2004) is a flavin-dependent amine oxidase of the monoamine-oxidase type. FAD removes the equivalent of a hydride from the N–CH$_3$ carbon, with the lone pair of the nitrogen pushing, so that the amine is oxidized to an iminium ion; water adds to the iminium carbon, and the hemiaminal falls apart into the demethylated amine and formaldehyde. The reduced flavin is reoxidized by oxygen, giving $\ce{H2O2}$. The mechanism requires a lone pair on the nitrogen, so that LSD1 can demethylate mono- and dimethyl-lysine but not trimethyl-lysine, which is a quaternary ammonium ion and cannot give an iminium ion.

The JmjC enzymes (KDM2–7 families) overcome this limit with a different oxidant. They are non-heme Fe(II)- and 2-oxoglutarate-dependent dioxygenases. 2-Oxoglutarate and $\ce{O2}$ bound to the iron are converted to succinate and $\ce{CO2}$ and a ferryl species Fe(IV)=O, a very strong hydrogen-atom abstractor, which takes an H atom from the N-methyl group; recombination of the carbon radical with the iron-bound hydroxyl (oxygen rebound) gives a hydroxymethyl group. The hemiaminal decomposes spontaneously to formaldehyde and the demethylated amine. Because no lone pair is needed for the reaction, the same chemistry removes the methyl groups of trimethyl-lysine, and the JmjC enzymes are the erasers of the stable marks H3K9me3 and H3K36me3. The same oxygenase chemistry underlies the TET enzymes that oxidize methylated cytosine in DNA ([6.6.9](/6.6.9)).

![Two oxidative demethylations drawn on tertiary-amine models. Top: LSD1 transfers a hydride from the N–CH$_3$ group to FAD while the nitrogen lone pair pushes, giving an iminium ion that is hydrolyzed to the amine and formaldehyde; with no lone pair, trimethyl-lysine is not a substrate. Bottom: a JmjC enzyme hydroxylates the N–CH$_3$ group by the Fe(IV)=O species with 2-oxoglutarate and oxygen; the hemiaminal collapses to the amine and formaldehyde, and no lone pair is needed](./plots/demethylation.py)

## 13.3. Inhibitors and Probes

### 13.3.1. Deacetylase Inhibitors

The first inhibitors of a histone-modifying enzyme came from natural products. Trapoxin, a cyclic tetrapeptide with an epoxyketone, was shown to cause histone hyperacetylation, and it binds irreversibly to the target by a covalent bond. In 1996, Taunton, Hassig and Schreiber attached trapoxin to a solid support, passed a cell extract over it and isolated the bound protein, which proved to be the first known histone deacetylase (HDAC1). This is a classical example of forward chemical genetics: a small molecule with an effect on a phenotype is used as an affinity reagent to find its target ([6.6.7](/6.6.7)).

HDAC inhibitors of the zinc-dependent enzymes have a common three-part pharmacophore. A zinc-binding group enters the channel and coordinates the Zn$^{2+}$ ion, a linker, usually a chain of five or six carbons, imitates the lysine side chain and fills the channel, and a cap group contacts the surface of the protein. The hydroxamic acid vorinostat (SAHA, approved in 2006 for cutaneous T-cell lymphoma) binds the zinc in a bidentate manner through the carbonyl and hydroxyl oxygens, whereas the benzamides (entinostat, and the approved chidamide) are slow, tight-binding inhibitors that prefer class I enzymes.

```smiles
ONC(=O)CCCCCCC(=O)Nc1ccccc1 SAHA (vorinostat)
```

Romidepsin (FK228), a bicyclic depsipeptide from a bacterium, shows how a natural product disguises its warhead. The intact molecule has a disulfide bridge and does not bind zinc; inside the cell, glutathione reduces the disulfide, and the free thiol that is released is the zinc-binding group. It is a prodrug whose activation depends on the reducing environment of the cytosol (approved in 2009). Hydroxamates are effective but have poor selectivity among the eleven zinc-dependent isozymes and are often rapidly metabolized, so alternatives to the zinc-binding group are an active field.

### 13.3.2. Inhibitors of Writers and Readers

Methyltransferase inhibitors use the cofactor pocket. The SAM-competitive inhibitors of EZH2 (the catalytic subunit of the Polycomb complex PRC2; tazemetostat, approved in 2020 for epithelioid sarcoma) and of DOT1L (pinometostat, which entered clinical trials for MLL-rearranged leukemias) are cofactor mimics, often with an adenosine- or deaza-nucleoside-like part, that exploit the difference between the SAM sites of the individual enzymes. LSD1 is inhibited by mechanism-based compounds derived from the antidepressant tranylcypromine, in which oxidation by FAD opens the cyclopropane ring to a reactive species that forms a covalent adduct with the flavin cofactor; derivatives of this scaffold have been in clinical trials.

```smiles
N[C@@H]1C[C@H]1c1ccccc1 tranylcypromine
```

The bromodomain, a reader, has a hydrophobic pocket that binds acetyl-lysine, and a small molecule could therefore mimic the acetyl-lysine side chain. JQ1 (Filippakopoulos and coworkers, 2010) and the closely related I-BET762 are triazolodiazepines in which the methyl-triazole imitates acetyl-lysine: its nitrogen accepts a hydrogen bond from a conserved Asn of the bromodomain, in the position of the acetyl carbonyl oxygen, and its methyl group occupies the pocket of the acetyl methyl group. JQ1 has a useful property that illustrates good practice in chemical biology: the $S$-enantiomer (+)-JQ1 is active, while the $R$-enantiomer is inactive, and gives an exactly matched negative control that has the same physical properties and the same potential for off-target effects, which are the reasons why experiments with JQ1 are interpretable. JQ1 is also the target ligand of the degraders of [6.6.12](/6.6.12).

### 13.3.3. Cofactor Analogs

If a writer accepts a modified cofactor, the group it transfers can carry a tag. SAM analogs in which the methyl group is replaced by an allyl or propargyl group (the transferred group is attached to the sulfonium, so a more reactive allylic or propargylic carbon makes the analog a better alkylating agent) are accepted by some methyltransferases, which then label their substrates with a terminal alkyne or alkene; the alkyne is conjugated by click chemistry to biotin or a fluorophore ([6.6.2](/6.6.2)) and the labeled substrates are identified by mass spectrometry ([6.6.5](/6.6.5)). The analogs are chemically labile, so that selenium analogs (ProSeAM) that are more stable have been developed. For selectivity, a methyltransferase can be given an enlarged cofactor pocket by mutation of a bulky residue, so that only the mutant accepts a bulky analog and labels the substrates of that single enzyme, the "bump-and-hole" principle of [6.6.7](/6.6.7) and of the kinase work in [6.6.10](/6.6.10). The same idea with acyl-CoA analogs carrying an alkyne labels the substrates of acetyltransferases.

## 13.4. Preparing Homogeneous Modified Histones

### 13.4.1. Why Chemistry Is Needed

Histones isolated from cells carry a heterogeneous mixture of modifications, and enzymatic modification in vitro is rarely complete, rarely site-specific and cannot install combinations. Chromatin biochemistry needs histones with one defined mark, or two, at precise positions, to be reconstituted into nucleosomes ([7.2.4](/7.2.4)) and to be tested in the enzymatic and binding assays above.

### 13.4.2. Ligation and Semisynthesis

The tail is only about 35 residues long, so synthetic peptides can carry any mark, and expressed protein ligation ([6.6.3](/6.6.3)) can join them to the recombinant folded core. A synthetic N-terminal peptide thioester with the modifications is ligated to a recombinant histone fragment with an N-terminal Cys, and the Cys is converted to the native Ala after ligation by radical desulfurization ([6.5.33](/6.5.33#sec-33.7.7)), which makes the ligation site traceless. This gives histones with acetylation, methylation (including all three states) and phosphorylation at defined positions, and combinations of them.

A key result of this approach concerned crosstalk. Using semisynthetic H2B ubiquitinated at Lys120, McGinty, Muir and coworkers showed that the methyltransferase DOT1L methylates H3K79 efficiently on a nucleosome only if H2BK120 carries ubiquitin: the modification of one histone controls the enzyme that acts on another. This kind of conclusion, a trans-histone dependency, cannot be obtained from cell experiments, where the marks occur together.

### 13.4.3. Methyllysine Analogs, Genetic Encoding and Dehydroalanine

**Definition 13.4.1 (Methyllysine Analog)** A **methyllysine analog** is a mimic of a methylated lysine made chemically on a protein by alkylating a Cys that has replaced the lysine: S-(2-aminoethyl)cysteine derivatives carry the amine in the same position as the $\varepsilon$-nitrogen of lysine, with 0 to 3 methyl groups.

The method of Simon, Shokat, Allis and coworkers (2007) mutates the target Lys to Cys in a recombinant histone and alkylates the thiol with a 2-bromoethylammonium reagent, such as (2-bromoethyl)trimethylammonium bromide for the trimethyl analog. The product has a sulfur in place of the $\gamma$-methylene of lysine (a 4-thialysine); the C–S bonds are longer than C–C bonds, so that the analog is slightly different in geometry, but it carries the same positively charged ammonium and the same number of methyl groups, and many readers bind it with affinities close to those of the true residue. A limitation is that the analog is not a substrate of the demethylases and of the methyltransferases in the same way, and the geometric difference must be considered when the result of an experiment depends on fine recognition.

```smiles
C[N+](C)(C)CCSC[C@H](N)C(=O)O trimethyllysine analog (4-thialysine)
```

Genetic code expansion ([6.6.3](/6.6.3)) places the genuine residue. An engineered pyrrolysyl-tRNA synthetase/tRNA pair directs the incorporation of N$^\varepsilon$-acetyl-lysine at an amber codon of a histone gene in *Escherichia coli* (Neumann, Chin and coworkers, 2008), so that proteins with true acetyl-lysine are obtained; the deacetylase of the host must be inhibited, because it removes the acetyl group. Crotonyl-lysine and other acyl-lysines have been encoded in the same way. Monomethyl-lysine can be encoded as a protected precursor, and di- and trimethyl-lysine require the chemical methods above, because the cationic amino acids are poor substrates of the translation machinery.

A third route uses dehydroalanine as a hub. A Cys of a histone is converted to dehydroalanine (a bis-alkylation followed by elimination), and thiols or thiyl radicals add to its electrophilic double bond (as in the Michael addition of [6.6.10](/6.6.10#sec-10.5.2)), so that a single precursor gives many analogs of methylated and acylated lysine (Davis and coworkers, 2016), including residues with different methylation states.

## 13.5. How Marks Are Read

### 13.5.1. Recognition Chemistry

A reader domain distinguishes a modified residue from its unmodified relative by forming a pocket complementary to the new chemical group, and each mark has its own recognition mode.

- *Methylammonium.* Domains such as the chromodomain of HP1 (which binds H3K9me3), Tudor and PHD fingers (H3K4me3) bind methyl-lysine in a cage of two to four aromatic residues (Phe, Tyr, Trp). The positive charge of the ammonium group is stabilized by cation–$\pi$ interactions with the faces of the aromatic rings, with little desolvation penalty because the charge is delocalized over the methyl groups. The three methylation states are distinguished by the size of the cage and by a negatively charged residue (usually Asp or Glu) that hydrogen bonds to the N–H of the mono- and dimethyl states: the trimethyl-lysine has no N–H and binds to a tight cage without that carboxylate.
- *Acetyl-lysine.* The bromodomain ([7.2.15](/7.2.15)) is a left-handed bundle of four helices with a deep hydrophobic pocket in which acetyl-lysine is bound; the acetyl carbonyl accepts a hydrogen bond from a conserved Asn, and a network of ordered water molecules at the bottom of the pocket is part of the recognition (and is what small-molecule inhibitors imitate, Section 13.3.2). YEATS domains bind acetyl- and crotonyl-lysine by sandwiching the planar amide and the C=C double bond between aromatic rings, a preference for planar acyl groups.
- *Phosphoserine.* Binding of phosphorylated histone tails by 14-3-3 proteins uses the same arginine-rich recognition of a phosphate dianion as the SH2 domains of [6.6.10](/6.6.10).

The recognition is combinatorial. A reader often needs the mark in its neighbors' context: the neighboring residues, other marks on the same tail (an adjacent phosphorylation can displace a reader) and, for multidomain proteins, several marks at once. The identity of the readers is the subject of experiments of the next subsection.

### 13.5.2. Finding Readers

Peptide arrays and pull-down experiments, in which a synthetic histone peptide carrying a defined mark is immobilized and exposed to a nuclear extract or to purified domains, identify binders. In the quantitative version, peptides with and without the mark are used to capture proteins from extracts that have been differentially labeled with stable isotopes, so that specific binders show a ratio different from one in the mass spectrometer ([6.6.5](/6.6.5)). Because many reader–mark interactions are weak (dissociation constants in the micromolar range) and transient, they are often lost in washing. The remedy is covalent capture: a photoreactive group (a diazirine or benzophenone) is built into the peptide or into the lysine analog itself, and irradiation converts a transient complex into a covalent one that survives denaturing washes and can be identified. Designing such lysine analogs (photo-lysine) that are accepted by the cell as a lysine and carry a diazirine on the side chain is one of the ways in which chemical biology has extended the reach of proteomics to weak interactions. Genomic mapping of where each mark lies on chromatin belongs to genomics ([7.9.8](/7.9.8)).

## 13.6. Metabolism, Mutation and Disease

The cofactors of the chromatin enzymes are also metabolites, which creates a direct link between the metabolic state of a cell and its chromatin state. S-Adenosylmethionine is produced from methionine and ATP, and a change of the SAM:SAH ratio can change the methylation capacity (SAH, the product, is itself a methyltransferase inhibitor). NAD$^+$ levels influence sirtuins; acetyl-CoA levels the extent of acetylation; and 2-oxoglutarate and oxygen are required by the JmjC enzymes ([7.1.17](/7.1.17)).

The clearest case in which a change in metabolism becomes a change in epigenetics is the mutation of isocitrate dehydrogenase, found in gliomas and acute myeloid leukemia ([7.3.26](/7.3.26)). The mutant enzymes reduce 2-oxoglutarate to (*R*)-2-hydroxyglutarate (2-HG), which accumulates to millimolar concentrations. 2-HG has the same shape as 2-oxoglutarate, with a hydroxyl group in place of the ketone, and binds to the 2-oxoglutarate site of Fe(II) dioxygenases without being able to be oxidatively decarboxylated, so it competitively inhibits the JmjC demethylases and the TET enzymes and causes the hypermethylation of histones and DNA that is seen in these tumors. This explanation is chemical at its core: a metabolite that mimics a cofactor inhibits the enzymes that need it. Inhibitors of the mutant IDH enzymes (ivosidenib, enasidenib) were approved in 2017–2018.

```smiles
OC(=O)CC[C@@H](O)C(=O)O (R)-2-hydroxyglutarate
OC(=O)CCC(=O)C(=O)O 2-oxoglutarate
```

Other histone-modifier diseases follow the same pattern of a change of the catalytic activity. Recurrent mutations of EZH2 in lymphoma (Y641) alter its substrate preference and increase conversion of H3K27me2 to H3K27me3; the oncohistone mutation H3K27M, found in pediatric gliomas, makes the histone tail an inhibitor of PRC2; and the amplification of LSD1 in some cancers supports the use of the inhibitors of Section 13.3.2.

## Summary

- Histone marks are chemically distinct: acetylation neutralizes charge, methylation keeps it and changes only recognition, other acylations extend the range of acyl groups and tie chromatin to metabolites (Section 13.1). Writers, erasers and readers are the three kinds of targets (Definition 10.1.1).
- GNAT acetyltransferases use a general base and the thioester of acetyl-CoA; zinc-dependent HDACs hydrolyze the amide with a Zn-activated water; sirtuins (Definition 13.2.1) consume NAD$^+$ and proceed through an imidate intermediate.
- Lysine methyltransferases (Definition 13.2.2) carry out an SN2 transfer from SAM, and the cavity size sets the number of methyl groups; histone demethylases (Definition 13.2.3) oxidize the N-methyl group: LSD1 by FAD through an iminium ion (needs a lone pair) and JmjC enzymes by Fe(IV)=O and 2-oxoglutarate (can remove all three methyl groups).
- Trapoxin identified HDAC1; HDAC inhibitors have a zinc-binding group, a linker and a cap; SAM mimics inhibit methyltransferases; JQ1 imitates acetyl-lysine and has an inactive enantiomer as a control; SAM and acyl-CoA analogs tag substrates.
- Homogeneous modified histones come from ligation, methyllysine analogs (Definition 13.4.1), genetic code expansion and dehydroalanine chemistry, and have shown trans-histone dependencies (H2BK120ub and DOT1L).
- Readers recognize marks by an aromatic cage with cation–$\pi$ contacts (methyl-lysine) or by a hydrogen bond to a conserved Asn (bromodomain); mutated IDH makes 2-hydroxyglutarate, an analog of 2-oxoglutarate that inhibits JmjC demethylases and TET enzymes.

## Questions

1. Why can LSD1 demethylate H3K4me2 but not H3K4me3, whereas JmjC enzymes can remove all three methyl groups?

   **Answer** LSD1 oxidizes the amine to an iminium ion, with the nitrogen lone pair pushing electrons into the forming C=N bond while a hydride leaves the N-methyl carbon. Trimethyl-lysine is a quaternary ammonium ion with no lone pair, so it cannot be converted to an iminium ion. JmjC demethylases hydroxylate the N-methyl carbon with a ferryl species by hydrogen-atom abstraction and oxygen rebound, which does not require a lone pair; the resulting hemiaminal (or its ammonium equivalent) collapses to formaldehyde, so the enzymes accept me1, me2 and me3 substrates.

2. A group wants to know whether the effect of H3K27me3 on a reporter gene is due to the methylation or to the lysine residue. Why is a K27R mutant not enough, and which histones would you prepare?

   **Answer** K27R removes the possibility of any modification of the residue (acetylation, methylation) and does not distinguish between the loss of methylation and the loss of acetylation; moreover, Arg is not an analog of any state. To test the effect of the trimethyl state, nucleosomes should be reconstituted with histones carrying the true mark or its analog (the methyllysine analog K27C-alkylated to the trimethyl analog, or semisynthetic H3 with trimethyl-lysine), with an unmodified and, as a negative control, a K27C-alkylated version without methyl groups (the dimethylaminoethyl or aminoethyl analog), and compared in the assay.

3. JQ1 is used to study BET bromodomains. Why is it important to use (−)-JQ1 as a control, and what would the comparison show if both enantiomers had the same effect in cells?

   **Answer** (−)-JQ1 is chemically identical to (+)-JQ1 in all achiral properties (solubility, permeability, lipophilicity, reactivity) but does not fit the chiral bromodomain pocket, so any effect of (+)-JQ1 that is absent for (−)-JQ1 is due to binding to the bromodomain. If both enantiomers gave the same effect, the effect would not be caused by the specific binding to the target but by an off-target or nonspecific action of the scaffold (or the effect would be due to an impurity or toxicity), and the experiment would not support the conclusion that the BET proteins are involved.

4. Explain, with the chemistry of the cofactor-binding pocket, why SAM-competitive inhibitors of one methyltransferase can be selective over the many others, although they all bind SAM.

   **Answer** All methyltransferases bind the same cofactor, but the adjacent substrate-binding channel and the shape and electrostatics of the surrounding pocket differ widely. An inhibitor that combines an adenosine-like cofactor mimic with a group that extends into the substrate channel (or into a pocket that exists only in the enzyme in a particular conformation, for example the one induced by the inhibitor) makes interactions that other methyltransferases cannot make. In addition, mimics that replace the sulfonium by a neutral group avoid the charge and reactivity of SAM that is common to all enzymes, and the nonconserved parts of the substrate peptide channel are the source of selectivity.

5. 2-Hydroxyglutarate accumulates in IDH-mutant tumors. Design an experiment to test whether it causes histone hypermethylation by inhibiting JmjC demethylases directly.

   **Answer** In vitro, measure the activity of a recombinant JmjC demethylase (for example KDM4) with a trimethylated histone peptide, 2-oxoglutarate and Fe(II), with increasing (*R*)-2-HG, and determine whether the inhibition is competitive with 2-oxoglutarate (the $\mathrm{IC}_{50}$ should rise with the concentration of 2-oxoglutarate); (*S*)-2-HG and a structural analog lacking the hydroxyl as controls. In cells, add a membrane-permeable ester of (*R*)-2-HG to IDH-wild-type cells and see whether histone methylation increases, and add an IDH-mutant inhibitor to mutant cells and see whether the methylation decreases; rescue by overexpression of the demethylase or addition of excess 2-oxoglutarate ester supports the mechanism.
