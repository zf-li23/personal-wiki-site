---
title: Small-Molecule Libraries, Combinatorial Chemistry, DOS and Natural Products
description: Compound libraries as samples of chemical space; combinatorial chemistry (split-and-pool synthesis, one-bead-one-compound libraries, encoding, DNA-encoded libraries); target-oriented versus diversity-oriented synthesis and biology-oriented synthesis; the chemical logic of natural products (polyketide synthases, nonribosomal peptide synthetases, terpene cyclization), genome mining and combinatorial biosynthesis; natural products as probes and drugs.
---

Every small-molecule method in this part of the course starts from a collection of compounds: a forward chemical genetic screen ([6.6.7](/6.6.7)), the search for a covalent warhead or an inhibitor ([6.6.10](/6.6.10), [6.6.15](/6.6.15)), a ligand for an E3 ligase ([6.6.12](/6.6.12)). The collection determines what can be found. A library of a million flat aromatic amides can be screened with great efficiency and will still contain nothing that binds a protein–protein interface or a protein whose pocket needs a three-dimensional ligand. This chapter is about how such collections are designed and made: how combinatorial chemistry multiplies a few building blocks into a library and keeps track of each member, how diversity-oriented and biology-oriented synthesis ask for different kinds of compounds, and how evolution has been making bioactive small molecules for far longer than chemists have.

The chapter follows the progression of ideas. Section 14.1 asks what a library is a sample of; Section 14.2 covers combinatorial synthesis from solid-phase peptide libraries to DNA-encoded libraries; Section 14.3 and Section 14.4 cover the two design philosophies that replaced "more compounds" by "better compounds"; Section 14.5 explains the chemistry of the main classes of natural products, the logic of their biosynthetic assembly lines, and how it is read and reprogrammed; and Section 14.6 closes with the use of natural products as probes and drugs. Screening, optimization and the physical chemistry of binding are in [6.6.15](/6.6.15), and the engineering of biosynthetic pathways in cells is in [6.6.18](/6.6.18).

## 14.1. Libraries as Samples of Chemical Space

### 14.1.1. What a Library Is

A compound library is a collection of stored chemicals, each with a record of its structure, purity, quantity and physical properties, held to be screened. Industrial collections hold hundreds of thousands to a few million compounds; they come from the company's own past projects, purchased compounds, natural product extracts and fractions, and synthesis designed for the purpose. Academic screening centers use collections of $10^5$ to $10^6$ compounds. What matters for the design of a library is not its size but the probability that a screen of it will give a hit, and how useful the hit is as a starting point.

### 14.1.2. Chemical Space

**Definition 14.1.1 (Chemical Space)** **Chemical space** is the abstract space whose points are all possible molecules, with axes given by molecular descriptors (mass, lipophilicity, polarity, number of rings, three-dimensional shape and so on). A compound collection occupies a region of this space.

The number of stable organic molecules of up to 30 heavy atoms is estimated at $10^{60}$ or more, so that every collection ever made is a vanishingly small sample. The relevant question is therefore which region is sampled. The figure shows the occupied regions in a simple case: a small enumerated library of amides made by coupling six carboxylic acids to six amines, a set of marketed drugs and a set of natural products, placed on the two principal components of ten computed descriptors.

![A principal-component map of ten computed descriptors (molecular weight, cLogP, polar surface area, hydrogen-bond donors and acceptors, rotatable bonds, fraction of sp$^3$ carbons, stereocenters, rings, aromatic rings) for eleven marketed drugs, eleven natural products and 36 amides enumerated from six acids and six amines. The library collapses into two tight clusters; the natural products occupy a broader region, with rapamycin far outside it](./plots/chemical-space.py)

A combinatorial library made from one reaction occupies a small region, because the product of 36 couplings shares one functional group and varies only in the building blocks. Natural products are more spread, with more stereocenters, more sp$^3$ carbons, more rings and more oxygen. The point of the method in Sections 14.3 and 14.4 is to place compounds in the regions that a first-generation library leaves empty.

Chemists describe diversity in four ways (Section 14.3): appendage (building-block) diversity, variation of functional groups, stereochemical diversity, and skeletal (scaffold) diversity. Libraries made by combinatorial coupling have high appendage diversity and almost no skeletal or stereochemical diversity.

### 14.1.3. Drug-Likeness and Its Limits

A collection meant for drug discovery is usually restricted to compounds with properties that predict oral absorption. The best known rule, the rule of five of Lipinski (1997), states that poor absorption or permeation is likely when a compound has more than five hydrogen-bond donors, more than ten hydrogen-bond acceptors, a molecular mass above 500 Da or a calculated octanol–water partition coefficient above 5. The rule is derived from the statistics of orally active drugs; it is not a law of chemistry, and a large and informative class of compounds lies outside it. Cyclosporin A, rapamycin, macrolide antibiotics and many natural products and targeted degraders ([6.6.12](/6.6.12)) violate it and are nevertheless active, often because they can hide polar groups by internal hydrogen bonds in the membrane (the "chameleon" behaviour discussed in [6.6.16](/6.6.16)). The practical meaning of the rule is that libraries designed only for it will not contain the ligands that targets with large, flat or featureless binding sites need.

## 14.2. Combinatorial Chemistry

### 14.2.1. The Idea and Its Origins

**Definition 14.2.1 (Combinatorial Chemistry)** **Combinatorial chemistry** is a synthetic strategy that generates a large set of compounds at the same time, under the same reaction conditions, by combining all members of a set of building blocks in a systematic way. The resulting collection is a combinatorial library.

Its roots are in solid-phase peptide synthesis, introduced by Merrifield in 1963 (Nobel Prize 1984): when a peptide is built on an insoluble resin, excess reagents can be removed by filtration, and one reaction vessel can be manipulated at many positions at once ([6.5.33](/6.5.33#sec-33.7.6)). Geysen's pins (1984) synthesized hundreds of peptides in parallel on the tips of polyethylene rods, and Houghten's "tea-bag" method (1985) put resin in porous packets that could be sorted among different coupling solutions. Both are parallel synthesis: one compound per position, and the identity of each is known from where it is. The decisive step was to give up the position-to-identity mapping and mix compounds, which Furka devised in 1982 as the split-and-pool method (published 1988–1991).

### 14.2.2. Split-and-Pool Synthesis

**Definition 14.2.2 (Split-and-Pool Synthesis)** In **split-and-pool synthesis** (split-mix synthesis), a batch of solid-support beads is divided into $n$ portions, a different building block is coupled to each portion, the portions are recombined and mixed, and the cycle is repeated $k$ times. After $k$ cycles, the batch contains $n^k$ different compounds, each bead carrying only one of them.

```mermaid
flowchart LR
  A["Resin beads"] --> B["Split into n portions"]
  B --> C["Couple a different building block to each portion"]
  C --> D["Pool and mix"]
  D --> E{"k cycles done?"}
  E -->|"no"| B
  E -->|"yes"| F["n^k compounds, one per bead"]
```

The method is efficient because the work grows linearly with the number of steps but the library grows exponentially. With 20 amino acids and five cycles, one makes $20^5 = 3.2\times10^6$ pentapeptides in $20 \times 5 = 100$ coupling reactions; making them separately would require $5 \times 3.2\times 10^6$ couplings.

![Library size $n^k$ against the number of coupling steps for $n=5$, $10$ and $20$ building blocks per step (left), and the number of coupling reactions required by split-and-pool synthesis ($nk$, solid) and by synthesizing each compound separately ($kn^k$, dashed) (right)](./plots/split-pool-growth.py)

Two statistical properties set the practical limits. First, one bead carries one compound only because the beads are never mixed within a cycle; but a random distribution of beads over portions means that a library of $N$ compounds on $M$ beads contains a given compound with probability $1 - \mathrm{e}^{-M/N}$ (Poisson statistics), so that about three beads per compound ($M = 3N$) are needed to cover 95 % of the library. Second, the amount of compound on a bead is of the order of 100 pmol, enough for a binding assay or a structure determination but not for most chemistry on the bead.

**Definition 14.2.3 (One-Bead-One-Compound Library)** A **one-bead-one-compound** (OBOC) library is a split-and-pool library in which each bead carries copies of a single compound, so that a bead can be used both as the sample in a screen and as the carrier from which the identity of the active compound is determined.

Lam and coworkers (1991) screened OBOC peptide libraries by incubating the beads with a labeled target protein (a streptavidin or antibody conjugated to an enzyme or a fluorophore); beads that bound the target turned color or fluoresced, were picked out under a microscope, and the peptide on a single bead was sequenced by the Edman degradation ([6.5.33](/6.5.33#sec-33.6.2)). This is possible only while the compound can be sequenced.

### 14.2.3. Encoding and Deconvolution

A compound that is not a peptide or an oligonucleotide cannot be read from a bead. Two solutions exist.

*Deconvolution* works on sublibraries. Pools in which one position is fixed to a known building block and the other positions are mixtures are tested for activity; the position of the most active sublibrary is fixed, and the cycle is repeated for the next position (iterative deconvolution). It requires no encoding but is affected by synergy between inactive components and by the dilution of an active compound in a pool.

*Encoding* attaches a readable tag to each bead that records its synthetic history. Still and coworkers (1993) used binary-coded mixtures of electron-capture tags, small aromatic ethers that can be cleaved from the bead and read by gas chromatography with electron-capture detection; each building block-incorporation step adds a combination of tags, so the identity of an active bead is read from its tags. Peptide tags and oligonucleotide tags work on the same principle. The requirement is that the tagging chemistry must not interfere with the chemistry that builds the compound, so the two sets of reactions must be orthogonal ([6.6.2](/6.6.2)).

Solid-phase organic synthesis made combinatorial libraries of nonpeptide, drug-like scaffolds possible: the 1992 synthesis by Bunin and Ellman of arrays of 1,4-benzodiazepin-2-ones from 2-aminobenzophenones, amino acids and alkylating agents on a resin showed that a pharmaceutically meaningful scaffold could be built in parallel. Three to four such coupling steps at about 90 % yield each give crude mixtures in which the target is formed in about 70 % yield, and the early libraries suffered for this reason: the combinatorial effort was spent on purity, not on diversity.

### 14.2.4. DNA-Encoded Libraries

**Definition 14.2.4 (DNA-Encoded Library)** A **DNA-encoded library** (DEL) is a collection of compounds each covalently attached to a DNA oligonucleotide whose sequence records the building blocks and the order in which they were added.

The idea was proposed in 1992 by Brenner and Lerner. A DNA-encoded library is made by split-and-pool synthesis in solution: after each chemical coupling, the portion receives a building-block-specific DNA tag by enzymatic ligation ([6.6.4](/6.6.4#sec-4.6.3)), and the portions are pooled. Three cycles with 1000 building blocks each give $10^9$ compounds in a single tube, in picomole total amounts.

The selection then proceeds as in directed evolution ([6.6.18](/6.6.18)): the whole library is incubated with the target protein, which is immobilized on beads or carries an affinity tag; unbound members are washed away; the bound members are eluted; and the DNA tags are amplified by PCR and read by high-throughput sequencing ([6.6.4](/6.6.4#sec-4.2.3)). The building-block combinations that are enriched over the starting library, and over control selections without target or with a competitor, identify the hits. Hits are then resynthesized without the DNA and measured in a standard assay.

The difficulties are chemical. The reactions have to proceed in water at low concentrations on the tethered substrate and must not damage DNA, and so limit the reaction repertoire (acylation, reductive amination, palladium-catalyzed cross-coupling and cycloadditions have been adapted; strongly acidic or oxidizing conditions cannot be used). Incomplete reactions give truncated products that carry a tag for the full-length compound and are indistinguishable in the sequencing readout. The DNA itself, a large polyanion, may contribute to binding or may cover part of the compound, and a hit from the library may lose activity once the tag is removed. Despite these problems, DELs have produced potent ligands for many targets, among them the inhibitors of the kinase RIP1 that began as a benzoxazepinone hit and led to a clinical candidate, and DEL screening is now routine in industry. A similar principle is used in DNA-templated synthesis (Liu), in which the DNA sequence also directs the chemistry, and in selection from libraries of encoded macrocyclic peptides ([6.6.16](/6.6.16)).

## 14.3. Target-Oriented and Diversity-Oriented Synthesis

### 14.3.1. Two Kinds of Questions

A synthetic chemist who works on a defined target plans backward from the molecule by retrosynthetic analysis; the product is a single compound, or a focused library of analogs that vary a known pharmacophore. Schreiber called this *target-oriented synthesis* (TOS). A library for a screen has a different aim: the compounds that will bind a protein not yet chosen cannot be specified, so the library itself has to vary in the properties that decide binding.

**Definition 14.3.1 (Diversity-Oriented Synthesis)** **Diversity-oriented synthesis** (DOS) is the synthesis of a collection of structurally complex and diverse small molecules from simple building blocks by a planned pathway, designed so that the compounds differ in skeleton and stereochemistry and not only in their substituents.

| | Target-oriented synthesis | Diversity-oriented synthesis |
|---|---|---|
| Starting point | a defined target, planned by retrosynthesis | simple building blocks, planned by forward analysis |
| Output | one compound or a focused library | many compounds with different skeletons |
| Goal | the specified structure in high yield | coverage of structure, shape and stereochemistry |
| Diversity | small (appendage) | skeletal, stereochemical, functional-group and appendage |
| Typical use | drug candidate, natural product | probe discovery for new or "undruggable" targets |

### 14.3.2. The Four Kinds of Diversity

The four kinds of diversity named in Section 14.1.2 differ in how hard they are to create and how much they matter. *Appendage diversity* varies the groups around a common skeleton and is the cheapest to produce; *functional-group diversity* varies the groups able to make contact with a protein; *stereochemical diversity* varies the orientation of those groups in space, and because proteins are chiral and bind by complementarity, stereoisomers of one compound often bind differently and sometimes bind different proteins; and *skeletal diversity*, the presence of many different ring systems and shapes, is the hardest and gives the greatest range of overall shapes. A library that includes all stereoisomers of each scaffold also carries structure–selectivity information in itself: the activity pattern across a set of stereoisomers is a stereochemical structure–activity relationship.

### 14.3.3. Complexity-Generating Reactions and the Build/Couple/Pair Strategy

A DOS pathway needs reactions that raise complexity quickly. The key design uses *pairs of complexity-generating reactions*, in which the product of one reaction is the substrate of the next, so that one set of reagents gives structure that is richer than the sum of the parts. An example is an intramolecular Diels–Alder reaction ([6.5.12](/6.5.12)) that makes a bicyclic skeleton and places stereocenters, followed by alkylation of the amides it contains, followed by ring closure that depends on the alkylation. Ring-closing metathesis ([6.5.29](/6.5.29#sec-29.7)) is a frequent final step, because it closes rings of different sizes depending on how the precursor was assembled.

The build/couple/pair strategy of Nielsen and Schreiber (2008) formalizes this. *Build*: prepare enantiopure building blocks, each with two or more reactive groups arranged so that they can react later with each other. *Couple*: join the building blocks in all possible combinations by robust intermolecular reactions (amide formation, alkylation, Mitsunobu reaction), so that stereochemistry and appendages are varied. *Pair*: let functional groups within one molecule react with one another in intramolecular reactions (metathesis, cycloaddition, lactamization), so that different pairings in the same intermediate give different skeletons. Because each product retains functional groups from the earlier steps, further variation is possible.

The strategy has been used with solid-phase split-and-pool synthesis and encoding to make libraries of hundreds of thousands to millions of compounds and with solution-phase synthesis for smaller collections. In several cases the compounds found by screening acted by new mechanisms. Robotnikinin was discovered as a binder of the extracellular Sonic hedgehog protein, a protein not previously targeted by a small molecule; uretupamine acted on a yeast protein, Ure2p, and modulated the glucose-response pathway; and BRD7929, a bicyclic azetidine from a DOS collection, was found in a phenotypic screen to kill the malaria parasite by inhibiting its cytoplasmic phenylalanyl-tRNA synthetase. A common conclusion of these cases is that DOS compounds are more likely to hit targets that are difficult for conventional libraries, but with a lower overall hit rate.

## 14.4. Biology-Oriented Synthesis

### 14.4.1. Where Bioactivity Concentrates

Diversity maximizes variation, but most of chemical space does not bind proteins. Waldmann and coworkers proposed instead to ask where bioactive compounds are found, and to use that region as the guide.

**Definition 14.4.1 (Biology-Oriented Synthesis)** **Biology-oriented synthesis** (BIOS) is the design and synthesis of compound collections that are built around scaffolds selected for their biological relevance, taken from natural products or other compounds with known activity, so that the library is enriched in bioactivity and can be small.

The method has two related tools. The *structural classification of natural products* (SCONP) arranges the scaffolds of known natural products in a hierarchical tree, a *scaffold tree*: the scaffold is repeatedly simplified by removing the ring whose loss does the least damage to the structure, so that each complex scaffold connects to progressively simpler parents, and the branches show which simpler scaffolds have been used by nature and which have not been explored. *Protein structure similarity clustering* (PSSC) groups protein domains by the similarity of their ligand-binding sites; ligands for one member of a cluster are likely to bind to others, so the scaffold of a known ligand is a hypothesis for the whole cluster.

The idea underneath is that nature has performed a selection: the scaffolds of natural products have been tested over evolution for interaction with proteins, and the protein folds themselves are a limited set. A library based on such a scaffold then does not have to be large. The libraries of BIOS typically contain 200–500 compounds and give hit rates of 0.2–1.5 %, far above the rates of random screens of large libraries. A typical case used the marine natural product dysidiolide, an inhibitor of the Cdc25A phosphatase, as the guide: a library built on the related scaffold gave inhibitors of Cdc25A and of several other protein phosphatases, which have related active sites.

### 14.4.2. Beyond Natural Products

The criterion of BIOS is biological relevance and not occurrence in nature, and the method therefore includes non-natural scaffolds that a century of medicinal chemistry has shown to be biologically active. A later extension, *pseudo-natural products*, combines fragments of natural products in arrangements that nature has not used; the products are not natural, but each part has biological pre-validation, and screening of such compounds has given modulators of signaling pathways with new mechanisms. The contrast with DOS is useful: DOS treats chemical space as unknown and tries to cover it; BIOS treats the explored part of it as informative and searches there first.

## 14.5. The Chemistry of Natural Products

### 14.5.1. What Natural Products Are

**Definition 14.5.1 (Natural Product)** A **natural product** is a small molecule produced by a living organism, in practice usually one of the secondary metabolites, which are not needed for the growth of the cell under laboratory conditions but confer an advantage in the environment (defense, signaling, competition).

Natural products are classified by the building blocks and the biosynthetic logic: **polyketide**s (built from acetate and propionate units), nonribosomal peptides (built from amino acids by enzymes, not by the ribosome), terpenoids (**isoprenoid**s, from isopentenyl diphosphate), **alkaloid**s (nitrogenous compounds derived mostly from amino acids), and hybrids of these. Three principles from chemistry organize the class.

- Few reactions, many compounds. A small number of C–C and C–N bond-forming reactions (Claisen condensation, amide formation, carbocation cyclization, Michael and Mannich reactions) are applied repeatedly to a few kinds of building block, then decorated by oxidation, reduction, methylation, glycosylation and halogenation.
- Assembly lines. The enzymes for a pathway are encoded next to each other in a *biosynthetic gene cluster*, and the large modular enzymes behave like assembly lines that pass the growing chain from one active site to the next on a carrier.
- Thioesters as the common currency. Chains are held as thioesters on the thiol of a phosphopantetheine arm of a carrier protein; the thioester carbonyl is a strong acylating agent and its $\alpha$ carbon forms an enolate readily ([6.5.19](/6.5.19#sec-19.9.1), [6.5.26](/6.5.26#sec-26.8.5)).

### 14.5.2. Polyketide Synthases

Polyketide biosynthesis is fatty acid synthesis with the reduction steps made optional. In the **fatty acid synthase** ([7.1.26](/7.1.26#sec-26.1.2)) the cycle of condensation, ketoreduction, dehydration and enoyl reduction is applied in full each time, giving a saturated chain. The decarboxylative Claisen condensation that forms each C–C bond is the one of [6.5.22](/6.5.22#sec-22.10.2): the malonyl unit on the **acyl carrier protein** loses $\ce{CO2}$, and the resulting enolate attacks the acyl thioester on the ketosynthase, which makes the condensation irreversible.

**Definition 14.5.2 (Polyketide Synthase)** A **polyketide synthase** (PKS) is an enzyme or enzyme complex that builds a carbon chain by repeated decarboxylative Claisen condensations of an acyl starter unit with malonyl-CoA or methylmalonyl-CoA extender units, and in which the oxidation state of each newly formed $\beta$-carbon is set by an optional set of reducing domains.

In a *modular type I PKS*, such as 6-deoxyerythronolide B synthase (DEBS), which makes the aglycone of erythromycin, each module carries the domains for one round of extension: a ketosynthase (KS) that holds the chain and catalyzes the condensation, an acyltransferase (AT) that selects the extender unit, and an ACP that carries the new extender. Beyond these, the optional domains decide the oxidation state of the new $\beta$-position: a ketoreductase (KR) gives a hydroxyl, adding a dehydratase (DH) gives an alkene, and adding an enoylreductase (ER) gives a methylene. With all three absent the $\beta$-ketone remains. DEBS has three proteins and six modules, which assemble one propionyl starter and six methylmalonyl extenders into a 14-membered lactone, released and cyclized by a thioesterase domain (TE). The sequence of modules and the domains in each module determine the structure, which is why the product can be predicted from the gene sequence. Type II synthases (aromatic polyketides such as tetracyclines) use a set of iterated enzymes for each condensation, and type III synthases (plant chalcone synthase) work on CoA thioesters directly, without ACP.

```smiles
CC[C@@H]1[C@H]([C@@H]([C@H](C(=O)[C@@H](C[C@@H]([C@@H]([C@H]([C@@H]([C@H](C(=O)O1)C)O)C)O)C)C)O)C)O 6-deoxyerythronolide B
```

### 14.5.3. Nonribosomal Peptide Synthetases

**Definition 14.5.3 (Nonribosomal Peptide Synthetase)** A **nonribosomal peptide synthetase** (NRPS) is a modular enzyme that assembles a peptide from amino acids, including nonproteinogenic ones, without a ribosome or mRNA: each module selects, activates and incorporates one residue.

A module has three core domains. The adenylation (A) domain selects an amino acid and activates it as the aminoacyl adenylate with ATP, as aminoacyl-tRNA synthetases do ([7.2.5](/7.2.5)); the thiolation (T, or peptidyl carrier protein) domain carries a 4′-phosphopantetheine arm to whose thiol the aminoacyl group is transferred, giving a thioester; and the condensation (C) domain forms the peptide bond between the peptidyl thioester of the upstream module and the aminoacyl thioester of its own. The arm itself has to be installed on the T domain after translation, by a phosphopantetheinyl transferase using coenzyme A, a step that is also the basis of enzymatic protein labeling ([6.6.3](/6.6.3)). The condensation is an acyl substitution at a thioester by an amine, in which the upstream thioester is the activated acyl donor.

![Peptide-bond formation by an NRPS condensation domain, drawn on model thioesters. The amine of the downstream aminoacyl thioester adds to the carbonyl of the upstream peptidyl thioester; the tetrahedral intermediate collapses with loss of the upstream thiol and gives a dipeptidyl thioester carried by the downstream module](./plots/nrps-condensation.py)

Because the A domain selects the amino acid, NRPS can include D-amino acids (by epimerization domains), N-methylated residues (cyclosporin A has seven), hydroxy acids and nonproteinogenic residues such as ornithine or hydroxyphenylglycine. A terminal TE domain either hydrolyzes the product or cyclizes it, giving cyclic peptides such as gramicidin S, and tailoring enzymes glycosylate, halogenate or cross-link the side chains, as in the glycopeptide antibiotic vancomycin. The tripeptide precursor of penicillin and cephalosporin, $\delta$-(L-$\alpha$-aminoadipoyl)-L-cysteinyl-D-valine, is also an NRPS product. Hybrid PKS–NRPS enzymes use the two machineries in one chain: rapamycin and the bleomycins are examples.

### 14.5.4. Terpenoids and Alkaloids

Terpenoids are built from the five-carbon units isopentenyl diphosphate and dimethylallyl diphosphate ([7.1.26](/7.1.26#sec-26.6.2)), which are joined head-to-tail by prenyltransferases to linear polyprenyl diphosphates (geranyl, farnesyl, geranylgeranyl). The step that creates the diversity is carried out by terpene cyclases: ionization of the diphosphate generates an allylic carbocation, which is held in a hydrophobic active site in a conformation that sets the course of a cascade of cyclizations, hydride and methyl shifts and a final quenching by proton loss or capture of water. The substrate is the same for hundreds of different skeletons; the cyclase decides the product by folding the chain. Paclitaxel (Taxol) is formed from geranylgeranyl diphosphate through taxadiene, and artemisinin from farnesyl diphosphate through amorphadiene, followed in each case by a series of oxidations by cytochrome P450 enzymes.

Alkaloids start mostly from amino acids: decarboxylation, then oxidative or Mannich-type coupling, builds the polycyclic nitrogen-containing frameworks (the Pictet–Spengler reaction of tryptamine with an aldehyde is the entry to the indole alkaloids; [6.5.23](/6.5.23#sec-23.1.3)).

### 14.5.5. Decoration and Radical SAM Enzymes

The core scaffolds of all these classes are modified by oxidation (cytochrome P450 and Fe(II)/2-oxoglutarate enzymes), methylation (**S-adenosylmethionine**), glycosylation and halogenation, and the decoration often decides the biological activity: removal of the sugars of an erythromycin abolishes antibiotic activity. A further class, the radical SAM enzymes, uses an iron–sulfur cluster to reduce SAM to a 5′-deoxyadenosyl radical, which abstracts a hydrogen atom from an unreactive C–H bond of the substrate and begins reactions that polar chemistry cannot perform, such as methylation of unactivated carbons and the formation of C–S bonds in thiopeptide and ribosomal peptide natural products.

### 14.5.6. Genome Mining and Combinatorial Biosynthesis

For decades, natural products were discovered by growing an organism, extracting it and testing the extract for activity, which finds mainly the compounds that are abundant under laboratory conditions and rediscovers known ones. The sequencing of the genome of *Streptomyces coelicolor* (2002) showed that an organism for which a handful of compounds were known contained more than twenty biosynthetic gene clusters. Most are silent in the laboratory. *Genome mining* turns the observation into a method: clusters are found by searching genomes for the genes of PKS, NRPS and terpene cyclases (programs such as antiSMASH do this), the product structure is predicted from the domain composition, and the cluster is activated by changing the culture conditions, by replacing its promoter, or by expressing it in a heterologous host that grows well.

The modular organization suggests that assembly lines can be reprogrammed, and this is the idea of *combinatorial biosynthesis*. Methods range from the easy to the difficult:

- *Precursor-directed biosynthesis and mutasynthesis*: an organism is fed an analog of a building block, or a mutant that cannot make the natural building block is fed a synthetic substitute; the enzymes accept it if it is similar enough. Halogenated or alkyne-bearing analogs, which allow later click chemistry ([6.6.2](/6.6.2)), have been introduced this way.
- *Tailoring-enzyme swaps*: a different glycosyltransferase or oxidase is introduced into the pathway, and new derivatives are formed.
- *Module and domain engineering*: AT domains are swapped to change the extender unit, or modules are deleted, inserted or exchanged to change the chain length and oxidation pattern. Many early experiments gave inactive or low-yield enzymes, because the interfaces between modules, which must hand over a chain, are as much part of the design as the modules; the successful experiments fused modules at junctions chosen to preserve these interfaces.

The metabolic engineering of a pathway in a production host, as for artemisinic acid in yeast, is the subject of [6.6.18](/6.6.18).

## 14.6. Natural Products as Probes and Drugs

Natural products are the largest single source of bioactive scaffolds. A large fraction of the small-molecule drugs approved over the last four decades are natural products, their derivatives, or compounds designed from one, and they dominate anti-infective and anticancer drugs: penicillins and cephalosporins, macrolides, tetracyclines, glycopeptides, taxanes, camptothecins, vinca alkaloids, artemisinin, the statins and the immunosuppressants cyclosporin, FK506 and rapamycin. Their value as chemical probes is greater still, because many of them act on protein targets that are difficult to approach otherwise and by unusual mechanisms.

- Rapamycin and FK506 are the standard example of molecular glues. Each binds the immunophilin FKBP12 first, and the binary complex then binds a second protein, FRB of mTOR for rapamycin and calcineurin for FK506. The natural product creates a protein–protein interface that neither partner has alone ([6.6.7](/6.6.7#sec-7.5), [6.6.15](/6.6.15)).
- Trapoxin gave the first histone deacetylase by affinity chromatography ([6.6.13](/6.6.13)); the epoxomicin family and lactacystin gave the proteasome its first selective inhibitors ([6.6.12](/6.6.12)); brefeldin A and many others revealed components of membrane trafficking by their phenotypes.
- Artemisinin has an endoperoxide that is activated by heme iron and generates carbon-centred radicals; the mechanism explains its selectivity for parasite-infected red cells, which contain the iron in high concentration. Its discovery from a Chinese herbal remedy was recognized by the 2015 Nobel Prize in Physiology or Medicine.

```smiles
C[C@@H]1CC[C@H]2[C@H](C)C(=O)O[C@@H]3O[C@@]4(C)CC[C@@H]1[C@]23OO4 artemisinin
CC1(C)S[C@@H]2[C@H](NC(=O)Cc3ccccc3)C(=O)N2[C@H]1C(=O)O penicillin G
CCC1(O)C(=O)OCc2c1cc1-c3nc4ccccc4cc3Cn1c2=O camptothecin
```

The difficulty of using natural products is practical. The compound may be available only in milligram amounts from a slow-growing organism, its total synthesis may require dozens of steps, its structure may be unsuitable for oral use, and its target is unknown. Each of these is a motivation for the methods of this chapter: BIOS and DOS simplify the scaffold, genome mining finds new producers, combinatorial biosynthesis and the engineering of Chapter [6.6.18](/6.6.18) improve production, and the target identification of [6.6.7](/6.6.7) and [6.6.5](/6.6.5) finds what the compound acts on.

## Summary

- A compound library is a sample of chemical space (Definition 14.1.1), and which region it samples decides which targets can be hit. Libraries from a single coupling reaction have large appendage diversity and little skeletal or stereochemical diversity (Section 14.1.2); the rule of five describes oral drugs and is not a limit on bioactivity (Section 14.1.3).
- Split-and-pool synthesis (Definition 14.2.2) gives $n^k$ compounds in $nk$ reactions; a library on beads needs about three beads per compound to cover 95 % of its members, and an OBOC library (Definition 14.2.3) of non-peptides needs encoding. DNA-encoded libraries (Definition 14.2.4) move the whole process into solution, with $10^9$ or more compounds in one tube, at the cost of a restricted reaction repertoire.
- Diversity-oriented synthesis (Definition 14.3.1) uses complexity-generating reactions and the build/couple/pair strategy to vary skeleton and stereochemistry. Biology-oriented synthesis (Definition 14.4.1) uses scaffolds from natural products and other bioactive compounds, and small libraries with hit rates of 0.2–1.5 %.
- Natural products are made by assembly-line enzymes using few reactions: polyketide synthases (Definition 14.5.2) by decarboxylative Claisen condensation, nonribosomal peptide synthetases (Definition 14.5.3) by amide formation from thioesters, and terpene cyclases by cationic cascades. Genome mining and combinatorial biosynthesis read and rewrite these pathways.
- Natural products are probes of unusual mechanisms (molecular glues, affinity targets) and the source of many drugs; their limits are supply, synthesis and unknown targets.

## Questions

1. A split-and-pool library is made with 30 building blocks in each of three steps. How many compounds does it contain, how many coupling reactions are needed, and how many beads should be used to have each compound present with 95 % probability?

   **Answer** $30^3 = 27\,000$ compounds; $30 \times 3 = 90$ coupling reactions (against $3 \times 27\,000 = 81\,000$ if each is made separately). With $M$ beads and $N = 27\,000$ compounds the probability that a given compound is absent is $\mathrm{e}^{-M/N}$; setting $\mathrm{e}^{-M/N} = 0.05$ gives $M = N\ln 20 \approx 3N \approx 8\times10^4$ beads.

2. Why is a library of 36 amides prepared from six acids and six amines a poor sample of chemical space for finding a ligand of a protein–protein interface, even though it is easily made in high purity?

   **Answer** All members share one functional group and a flat, aromatic, achiral shape and vary only at the periphery, so they cover a small region (Figure of Section 14.1.2). A protein–protein interface needs a large, three-dimensional, hydrophobic and often charged contact surface, which requires stereocenters, rings and complex shape; those features are present in natural products and in DOS compounds but not in a one-reaction library.

3. A DNA-encoded library selection against a kinase gives a strongly enriched building-block combination, but the resynthesized compound without DNA is inactive. List three chemical explanations and one experiment for each.

   **Answer** (i) The DNA tag took part in binding or its linker held the compound in the right orientation: resynthesize the compound with a short DNA stub or with the same linker attached to a small group. (ii) The enriched tag came from a truncated product of an incomplete reaction, not from the intended compound: check which structure is made on-DNA by mass spectrometry, and resynthesize the truncated species. (iii) The hit bound a different site (the affinity matrix or an impurity of the protein): repeat the selection with a competitor of the active site and with an unrelated control protein.

4. The product of a type I PKS module has a hydroxyl group on its $\beta$-carbon. Which domains were active in that module, and what would the product have if an ER domain were also active?

   **Answer** KS and AT for the condensation, an ACP to carry the extender, and a KR that reduces the $\beta$-ketone to the hydroxyl; DH and ER are inactive. If DH and ER were both active, the hydroxyl would be eliminated to an alkene (DH) and the alkene reduced (ER), so the $\beta$-carbon would be a methylene group.

5. (Design) Explain which of DOS or BIOS you would choose for (a) a new target with no known ligands, (b) a new member of a family of phosphatases for which several ligands are known, and what library size you would plan for each.

   **Answer** (a) DOS: there is no information to guide scaffold selection, so the library should cover many skeletons and stereoisomers; a few $10^4$ to $10^5$ compounds, as hit rates are low. (b) BIOS: the known ligands define scaffolds with prior validation, and the active-site similarity within the family (PSSC) suggests that they will transfer; a few hundred compounds suffice, with a hit rate of the order of 1 %.
