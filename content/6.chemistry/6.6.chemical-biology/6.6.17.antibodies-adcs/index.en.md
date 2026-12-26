---
title: "Antibodies: Engineering and Antibody–Drug Conjugates"
description: The antibody as a chemical object (size, reactive handles, Fc); discovery and in vitro affinity maturation by display and selection; chimeric, humanized, bispecific and single-domain formats and Fc engineering; antibody–drug conjugates (linker chemistry, self-immolative spacers, payloads, conjugation routes, drug-to-antibody ratio, bystander effect); radiolabeling for immuno-PET and radioimmunotherapy; non-antibody scaffolds.
---

An antibody is the most successful addressing system in medicine and in the laboratory. It binds one target out of thousands with dissociation constants in the nanomolar to picomolar range, it lives in the circulation for weeks, and it can be produced to order against almost any extracellular molecule. These properties have made monoclonal antibodies a large share of the best-selling drugs of the past two decades, and they are the reagents behind imaging, ELISA and immunoprecipitation. For a chemist the antibody is also a molecule of 150 kDa with a known, repetitive set of reactive groups, and this chapter treats it as such: an object that is discovered by directed evolution, reshaped by protein engineering, and decorated by the conjugation chemistry of [6.6.2](/6.6.2) and [6.6.3](/6.6.3).

The immune system that makes antibodies, the structure of immunoglobulins and the B-cell biology behind them are the subjects of [7.15.9](/7.15.9), [7.15.19](/7.15.19) and [7.15.20](/7.15.20); the experimental use of antibodies (immunoblotting, ELISA) is in [7.15.34](/7.15.34). Here we ask the chemical questions. How are binders found and improved in the test tube (Section 17.2)? Which engineering steps change what an antibody does without changing what it binds (17.3)? How is a cytotoxic small molecule attached so that it stays on the antibody in the blood and leaves it inside the target cell (17.4)? How are metals and radionuclides attached for imaging and therapy (17.5)? And when is an antibody the wrong tool (17.6)?

## 17.1. The Antibody as a Chemical Object

An immunoglobulin G (IgG) consists of two heavy chains and two light chains joined by disulfide bonds into a Y-shaped molecule of about 150 kDa. The two arms are the **Fab fragments**, which carry the antigen-binding sites; the stem is the Fc region, which binds Fc receptors and the **neonatal Fc receptor** and thus determines effector functions and serum half-life ([7.15.21](/7.15.21)). Each binding site is formed by six loops, the **complementarity-determining regions** (CDRs), three from the heavy-chain and three from the light-chain variable domain; the framework below them is conserved. The loops can be changed almost without limit while the molecule remains folded, which is what makes antibodies a platform: the chemistry of recognition resides in a few tens of residues of a scaffold that is otherwise constant.

The features that matter for chemistry are these.

- *Size and charge.* A molecule of 150 kDa and a hydrodynamic radius of about $5\,\mathrm{nm}$ does not cross membranes. Antibodies act on the cell surface, on secreted proteins and, after internalization, in endosomes and lysosomes; they do not reach the cytosol unless engineered to.
- *Reactive groups.* An IgG1 carries on the order of 80 to 90 lysines, of which several tens are accessible; four interchain disulfide bonds (two in the hinge between the heavy chains, two between each heavy and light chain); and one N-glycan on each heavy chain at Asn297 in the Fc region. These are the handles of the conjugation chemistries in Section 17.4.
- *Half-life.* Human IgG1 persists in serum for about three weeks. It is taken up into endosomes by every cell it meets and binds the neonatal Fc receptor at the acidic endosomal pH; the receptor returns it to the surface, where the neutral pH releases it, and so it escapes degradation ([7.3.10](/7.3.10)).
- *Production.* Antibodies are made in mammalian cells (usually Chinese hamster ovary cells) in a form that carries a defined type of glycan. They cannot be made by chemical synthesis, and the cost of goods is much greater than for a small molecule.

The comparison with other modalities shows what an antibody offers and what it costs.

| | Small molecule | Peptide | Antibody |
|---|---|---|---|
| Mass | below $1\,\mathrm{kDa}$ | $1$ to $5\,\mathrm{kDa}$ | $150\,\mathrm{kDa}$ |
| Targets | pockets, mostly inside the cell | surfaces and some pockets | extracellular, cell surface |
| Specificity | moderate, off-target effects are common | high with large surfaces | very high |
| Half-life | hours | minutes to hours (days with modification, [6.6.16](/6.6.16)) | weeks |
| Delivery | oral, cell-permeable | injection | injection or infusion |
| Tuning by chemistry | free | free | limited to conjugation and protein engineering |

The difference in size explains why antibodies are also attractive carriers. They bring a payload that cannot find its target to a cell that displays a defined antigen, as in the antibody–drug conjugates of Section 17.4 and the radiolabeled antibodies of 17.5.

## 17.2. Finding and Improving Antibodies

### 17.2.1. From Hybridomas to Display

The first technology for antibodies of defined specificity was the **hybridoma**, introduced by Köhler and Milstein in 1975 (Nobel Prize 1984): B cells from an immunized mouse are fused with myeloma cells to give immortal clones, each making one **monoclonal antibody**. Mouse antibodies are recognized as foreign by the human immune system, and the first therapeutic antibody of this kind (muromonab-CD3, approved in 1986) provoked antibodies against itself in most patients. The need for human antibodies led to two routes.

Transgenic mice in which the mouse immunoglobulin loci were replaced by human gene segments produce fully human antibodies on immunization, and the antibodies are recovered by the hybridoma technique. This route gave, for example, panitumumab.

In **phage display** a library of antibody fragments is displayed on the surface of filamentous phage, each particle carrying the gene for the fragment it displays (the principle and mechanics are in [6.6.16](/6.6.16)). A single-chain Fv fragment (the heavy- and light-chain variable domains connected by a flexible peptide linker, of about 27 kDa) or a Fab fragment is fused to a phage coat protein. Binders to an immobilized antigen are retained, the rest is washed away, and the retained phage are amplified in bacteria for the next round. The method was introduced for antibodies by McCafferty, Winter and coworkers in 1990 and its inventors shared the 2018 Nobel Prize in Chemistry (Smith and Winter with Arnold). Libraries are built from the variable-gene repertoires of human donors (naive libraries) or with synthetic diversity concentrated in the CDRs, the loops that contact the antigen; they contain $10^{10}$ to $10^{11}$ members, enough to find binders to most targets without immunization. Adalimumab, approved in 2002 and a blockbuster in autoimmune disease, was the first fully human antibody drug discovered by phage display.

In yeast display, introduced by Boder and Wittrup in 1997, an antibody fragment is fused to the Aga2 protein that attaches to the yeast cell wall. Libraries are smaller ($10^7$ to $10^9$), but the format allows quantitative selection by flow cytometry. The cells are stained with the labeled antigen and with a second dye against a tag on the fragment, and sorted on the ratio of the two signals. The ratio corrects for different expression levels, so that cells with the highest binding per displayed molecule are collected, and a sorting gate can be set to demand slow dissociation (Section 17.2.2). Display on bacteria and on mammalian cells is used where proper folding, disulfide formation or glycosylation of the fragment is critical, and single B cells can be sorted and their antibody genes cloned directly.

### 17.2.2. Affinity Maturation in the Test Tube

An antibody from a naive library or a first immunization usually binds with a dissociation constant in the range of 10 to 100 nM. In the body, somatic hypermutation and selection in germinal centers raise it by up to three orders of magnitude (**affinity maturation**, [7.15.20](/7.15.20)). In the laboratory the same cycle is repeated, and the three steps are those of directed evolution ([6.6.18](/6.6.18)): diversify (error-prone PCR over the whole gene, or randomization of selected CDR positions with degenerate oligonucleotides), display, and select.

The selection pressure is chemical, and its logic comes from the binding equilibrium. For a clone with dissociation constant $K_{\mathrm{D}}$ in the presence of free antigen at concentration $c$, the fraction of the displayed molecules that is bound is

**Formula 17.2.1 (Fraction bound)**

$$
\theta = \frac{c}{c + K_{\mathrm{D}}}.
$$

If the antigen concentration is far below the dissociation constants of the competing clones, $\theta \approx c/K_{\mathrm{D}}$, and the enrichment of one clone over another in one round is the ratio of their $K_{\mathrm{D}}$ values. At a high antigen concentration all clones are saturated and nothing is selected, so the stringency has to be tightened round by round.

**Example 17.2.1** A clone with $K_{\mathrm{D}} = 1\,\mathrm{nM}$ competes with a clone with $K_{\mathrm{D}} = 10\,\mathrm{nM}$ at an antigen concentration of $0.1\,\mathrm{nM}$. The bound fractions are $0.091$ and $0.0099$, an enrichment of 9.2 in one round, and about 780 after three rounds. At $c = 100\,\mathrm{nM}$ the fractions are 0.99 and 0.91, and the enrichment per round is only 1.1.

:::

Two further tools raise the stringency. The first is competition with an excess of unlabeled antigen after the binding step: a clone that dissociates quickly is displaced, and only clones with a slow off-rate keep the labeled antigen. This is off-rate selection, and it is the reason why most of the gain in affinity comes from slower dissociation. The association rate constant of a protein–protein pair is limited by diffusion and by the orientation of the binding surfaces to about $10^6$ to $10^7\,\mathrm{M^{-1}\,s^{-1}}$ for typical antibodies (up to about $10^9$ with favorable electrostatic steering), so the dissociation rate constant $k_{\mathrm{off}}$ is the variable that can be changed over orders of magnitude: $K_{\mathrm{D}} = k_{\mathrm{off}}/k_{\mathrm{on}}$. The second tool is the choice of the target of the selection: negative selections against related antigens (or against the same protein in a different species) remove cross-reactive clones. Yeast-display maturation of an anti-fluorescein single-chain fragment reached femtomolar affinity ($K_{\mathrm{D}} \approx 48\,\mathrm{fM}$), a limit above which the practical benefit disappears because the interaction is then limited by the rate of antigen binding at the cell, not by its off-rate.

An improvement in affinity is not always an improvement in the drug. Very tight binding to a tumor antigen can keep the antibody on the first cells it meets and impede penetration into the tissue (the binding-site barrier), and the properties that make an antibody developable (low aggregation, solubility, absence of polyreactivity) are not selected by affinity alone and are measured on the hits.

## 17.3. Engineering the Antibody

### 17.3.1. From Mouse to Human

The nonproprietary names of antibody drugs encode the origin, which follows the history of the field. Murine antibodies end in *-omab*. A **chimeric antibody** combines the mouse variable domains with human constant domains (*-ximab*: rituximab, infliximab) and is about 65 % human. In a **humanized antibody** (*-zumab*: trastuzumab, bevacizumab) only the six CDRs are grafted from the mouse antibody onto a human framework, as shown by Jones, Winter and coworkers in 1986 for an early example. Grafting alone often lowers affinity, because a few framework residues beneath the loops position the CDRs, and the design therefore keeps selected mouse residues as back-mutations. Human antibodies from transgenic mice or from phage and yeast display end in *-umab*. None of these steps removes immunogenicity completely, since the loops are still foreign and the patient may make antibodies against the drug; its assessment is a routine part of development.

### 17.3.2. Engineering the Fc Region

The Fc region sets the effector function and the half-life, and both can be changed by protein and glycan engineering.

- *Effector function.* For an antibody against a tumor cell, killing by **antibody-dependent cell-mediated cytotoxicity** (ADCC) is useful, and it depends on binding of the Fc to the receptor FcγRIIIa on natural killer cells. This binding is strengthened by removing the core fucose of the Asn297 glycan (afucosylated antibodies such as obinutuzumab, made in cell lines lacking the fucosyltransferase) or by amino-acid substitutions in the CH2 domain. For an antibody that should only block a target, the interaction is removed by substitutions (such as the Leu234Ala/Leu235Ala pair) or by deglycosylation. The chemoenzymatic remodeling of the Fc glycan, described in [6.6.11](/6.6.11#sec-11.3.3) (**glycoengineering**), is the chemist's route to defined glycoforms.
- *Half-life.* The pH-dependent binding to the neonatal Fc receptor can be tuned. Substitutions such as Met252Tyr/Ser254Thr/Thr256Glu or Met428Leu/Asn434Ser strengthen the binding at the endosomal pH of 6 and lengthen the half-life from weeks to several months, which allows seasonal dosing of an antiviral antibody.

### 17.3.3. Bispecific Antibodies

A **bispecific antibody** carries two different binding sites. The motive may be to bridge two cells (a tumor cell and a T cell, so that the T cell kills without recognizing the tumor through its own receptor), to block two receptors or two epitopes at once, or to bring two proteins together (emicizumab, which binds coagulation factors IXa and X and replaces the missing cofactor in hemophilia A). The chemistry problem is one of assembly. Two different heavy chains and two different light chains can in principle form ten combinations, only one of which is the wanted one. Several solutions have been found.

- *Knobs-into-holes*: a large side chain is introduced into the CH3 domain of one heavy chain (a knob, Thr366Trp) and a cavity into the other (a hole, a set of three substitutions at Thr366, Leu368 and Tyr407), so that heterodimers are strongly favored. This is shape complementarity in a protein–protein interface used as a design tool.
- *Light-chain pairing*: both arms share a common light chain, or the constant domains of one arm are swapped (the CrossMab format), or the correct pairing is enforced by charge pairs.
- *Controlled Fab-arm exchange*: two antibodies with complementary CH3 mutations are mixed and the disulfides in the hinge are reduced and reoxidized, so that heterodimers form under thermodynamic control.
- *Fragments without Fc*: two single-chain Fv fragments joined by a short linker (bispecific T-cell engagers; blinatumomab, CD19 × CD3, approved in 2014). They are small, 55 kDa, and cleared within hours, and therefore they are given by continuous infusion.

The CD3-binding bispecific antibodies are an example of the principle that the distance between the two cells and the geometry of the synapse, which the format determines, matter as much as the affinity. Chimeric antigen receptor T cells use the same targeting idea with an antibody fragment built into a receptor ([7.15.30](/7.15.30)).

### 17.3.4. Fragments and Single Domains

Fragments allow a trade between size and half-life. Fab fragments (50 kDa) and single-chain Fv fragments lack the Fc and penetrate tissue faster and are cleared faster. The smallest binder from the immunoglobulin family is the **nanobody** (single-domain antibody, VHH): camelids, in addition to normal antibodies, make heavy-chain-only antibodies, in which the antigen-binding site consists of a single domain of about 15 kDa. It is stable and can be made in bacteria or yeast, folds again after heating, and its long CDR3 loop reaches into clefts and active sites that are inaccessible to the flat paratopes of conventional antibodies. Caplacizumab, a bivalent nanobody against von Willebrand factor, was the first nanobody drug (approved 2018 in the European Union). In the laboratory, nanobodies are used as crystallization chaperones that fix flexible receptors in one conformation, as intracellular binders and as tags for super-resolution microscopy; a C-terminal tag with a single reactive group (a cysteine or an LPETG motif for sortase, [6.6.3](/6.6.3#sec-3.3.2)) makes them easy to label at one position.

## 17.4. Antibody–Drug Conjugates

### 17.4.1. The Idea and Its History

Many compounds kill cells at picomolar concentrations (microtubule poisons, DNA alkylators, topoisomerase inhibitors) but cannot be given systemically at effective doses, because normal cells are killed together with the tumor. An antibody that binds an antigen enriched on the tumor cell, and is internalized after binding, can deliver such a compound selectively.

**Definition 17.4.1 (Antibody–Drug Conjugate)** An **antibody–drug conjugate** (ADC) is a conjugate of a monoclonal antibody with a cytotoxic small molecule (the payload) through a chemical linker. The antibody binds a cell-surface antigen, the conjugate is internalized, and the payload is released inside the cell, where it acts on its intracellular target.

A cell displays on the order of $10^4$ to $10^6$ copies of a good target antigen, and only a small fraction of an injected dose reaches the tumor. The payload therefore has to be active at sub-nanomolar concentrations. Three parts are designed independently and must work together: the antibody (antigen, internalization, Fc properties), the linker (stable in the blood, cleavable in the cell) and the payload (potency, permeability, hydrophobicity). The first ADC, gemtuzumab ozogamicin (anti-CD33, with the enediyne calicheamicin attached through an acid-labile hydrazone and a hindered disulfide), was approved in 2000, withdrawn in 2010 when a trial showed no benefit and a higher rate of toxicity, and approved again in 2017 at a lower, fractionated dose. Brentuximab vedotin (2011, anti-CD30, auristatin payload) and trastuzumab emtansine (T-DM1, 2013, anti-HER2, maytansinoid payload) showed that the concept works, and trastuzumab deruxtecan (2019) with a topoisomerase I inhibitor payload and a high loading extended the use to tumors with low antigen density. About fifteen ADCs are approved by the FDA (2026).

### 17.4.2. Linkers

The linker must satisfy two contradictory conditions: it must not release the payload in the blood (pH 7.4, albumin, plasma proteases, a few micromolar glutathione), and it must release it completely after internalization, in an environment that differs in acidity (endosome and lysosome, pH 4.5 to 6), protease content (cathepsins) or reducing power (cytosolic glutathione, 1 to 10 mM). Chemical designs follow these differences.

| Linker | Trigger | Examples | Remarks |
|---|---|---|---|
| Acyl hydrazone | acid hydrolysis in endosomes and lysosomes | gemtuzumab, inotuzumab ozogamicin | slow hydrolysis at pH 7.4 gives premature release; largely abandoned |
| Disulfide | thiol–disulfide exchange with glutathione | SPDB–DM4 conjugates | methyl groups next to the sulfur hinder exchange and tune the stability |
| Dipeptide Val–Cit (or Val–Ala) with a p-aminobenzyl carbamate spacer | cathepsin B in the lysosome | brentuximab vedotin, polatuzumab vedotin, enfortumab vedotin | the most used design; see below |
| Tetrapeptide Gly–Gly–Phe–Gly | lysosomal cathepsins | trastuzumab deruxtecan | more hydrophilic, allows a higher loading |
| Non-cleavable thioether (from SMCC) | degradation of the antibody in the lysosome | T-DM1 | the metabolite lysine–linker–drug is charged and stays in the cell |
| Carbonate | hydrolysis, partly in the serum | sacituzumab govitecan (SN-38) | release in the tumor environment, not only in the cell |

Hydrazones are the classical acid-labile bond (the equilibrium and the pH dependence of imine hydrolysis are in [6.5.16](/6.5.16)); they are simple but unstable enough that the half-life in plasma is measured in days. The dipeptide linker, introduced by Dubowchik and Senter in 2002, relies on the specificity of a lysosomal protease: cathepsin B cleaves an amide bond to a Val–Cit unit, and the plasma, which contains almost no such activity, leaves it intact. Two caveats apply. Rodent plasma contains a carboxylesterase that cleaves the Val–Cit linker prematurely, so that mouse studies can underestimate stability in humans, and neutrophil elastase can also cleave it, a proposed cause of neutropenia. The alternative dipeptide Val–Ala, or substitutions at the N-terminus of the dipeptide, tune these properties.

```smiles
O=C1C=CC(=O)N1CCCCCC(=O)NC(C(C)C)C(=O)NC(CCCNC(N)=O)C(=O)Nc1ccc(COC(=O)NC)cc1 1
O=C1C=CC(=O)N1CC1CCC(CC1)C(=O)ON1C(=O)CCC1=O 2
CC(=NNC(=O)c1ccccc1)c1ccc(OC)cc1 3
```

(Structures 1 to 3: the maleimidocaproyl–Val–Cit–PABC unit of the vedotin conjugates with a methyl carbamate in place of the drug; the heterobifunctional crosslinker SMCC, whose NHS ester acylates antibody lysines and whose maleimide reacts with a thiol on the payload ([6.6.2](/6.6.2#sec-2.2.3)); and a model acyl hydrazone.)

A direct bond between a bulky payload and the dipeptide would not be cleaved efficiently, because the protease needs the substrate to fit in its active site, and a released payload that still carries a fragment of the linker is often inactive. The solution is a spacer that falls apart after cleavage.

**Definition 17.4.2 (Self-Immolative Linker)** A **self-immolative linker** is a spacer between a trigger group and a payload that, when the trigger is removed or cleaved, undergoes a spontaneous fragmentation (usually an elimination or cyclization) that releases the payload in its unmodified form and leaves only small molecules (carbon dioxide and a quinone methide or a cyclic compound) behind.

The standard example is the p-aminobenzyl carbamate (PABC). The payload amine is attached to the benzylic position as a carbamate, and the aniline nitrogen is acylated by the dipeptide. As long as the nitrogen is an amide, its lone pair is delocalized in the carbonyl group and the benzylic carbamate is stable. Cathepsin B cleaves the anilide, which gives a free aniline with a strong electron-donating nitrogen. It pushes electrons through the ring, and the benzylic C–O bond breaks (1,6-elimination) to form an aza-*p*-quinone methide and the carbamate of the payload, which loses carbon dioxide to give the free amine.

![The self-immolative release of an amine from the p-aminobenzyl carbamate spacer. A free aniline pushes electrons through the ring, the benzylic C–O bond breaks (1,6-elimination), and the carbamate decarboxylates to the free amine; methylamine stands for the drug.](./plots/pab-elimination.py)

The quinone methide is an electrophile and is trapped by water (and, to a minor extent, by cell nucleophiles). The design works because each step is irreversible, the trigger and the release are chemically separate, and the same unit can be changed to carry alcohols, phenols or amines.

### 17.4.3. Payloads

The payloads of the approved ADCs fall into three classes by their target.

- *Tubulin binders*: the auristatins monomethyl auristatin E (MMAE) and F (MMAF), synthetic analogs of the marine peptide dolastatin 10, and the maytansinoids DM1 and DM4, derivatives of the ansamitocin family of macrolides, which prevent microtubule assembly and arrest cells in mitosis. They are active at pico- to nanomolar concentrations.
- *DNA-damaging agents*: calicheamicin (the enediyne that generates a diradical and cleaves the DNA backbone), the duocarmycins (DNA minor-groove alkylators) and pyrrolobenzodiazepine dimers (DNA cross-linkers).
- *Topoisomerase I inhibitors*: SN-38 (the active metabolite of irinotecan) and exatecan derivatives such as deruxtecan. They stabilize the cleavable complex between topoisomerase I and DNA and are active in all phases of the cell cycle, which makes them effective against slowly dividing tumor cells.

```smiles
CC[C@H](C)[C@@H]([C@@H](CC(=O)N1CCC[C@H]1[C@@H]([C@@H](C)C(=O)N[C@@H](C)[C@H](C2=CC=CC=C2)O)OC)OC)N(C)C(=O)[C@H](C(C)C)NC(=O)[C@H](C(C)C)NC MMAE
CCC1=C2C=C(O)C=CC2=NC2=C1CN1C(=O)C3=C(C=C12)C(O)(CC)C(=O)OC3 SN-38
```

A payload needs a point at which the linker can be attached without losing activity (the secondary amine of the N-terminal residue in MMAE, the hydroxyl at C-20 or C-10 in the camptothecins), sufficient stability in the blood, and a solubility compatible with conjugation. Hydrophobicity is a particular constraint: many potent payloads are poorly soluble, and a conjugate with many hydrophobic molecules aggregates and is cleared quickly by the liver. Hydrophilic linkers (peptides with charged residues, polyethylene glycol, sulfonates) allow higher loadings.

Permeability decides what happens to neighboring cells. A neutral, membrane-permeable payload such as MMAE or deruxtecan leaves the cell in which it is released and kills neighbors, including antigen-negative cells in a heterogeneous tumor (the bystander effect). A charged payload or metabolite, such as the lysine adduct of T-DM1 or MMAF with its carboxylate, cannot cross the membrane and kills only the cell that internalized the conjugate. The bystander effect is advantageous when antigen expression varies within a tumor, and a disadvantage where neighboring healthy cells are exposed; the choice of linker and payload determines it.

### 17.4.4. Conjugation and the Drug-to-Antibody Ratio

The attachment of the linker–payload to the antibody is bioconjugation ([6.6.2](/6.6.2)), and the main question is how many molecules, and where.

**Definition 17.4.3 (Drug-to-Antibody Ratio)** The **drug-to-antibody ratio** (DAR) of an ADC is the average number of payload molecules per antibody, $\mathrm{DAR} = \sum_k k\,f_k$, where $f_k$ is the fraction of antibody molecules that carry $k$ payloads.

The conjugation chemistries differ in how well they control $f_k$.

| Route | Chemistry | Result | Examples |
|---|---|---|---|
| Lysine acylation | NHS ester on the linker acylates surface lysines | random sites, broad distribution, DAR 0 to 8 | T-DM1, gemtuzumab ozogamicin |
| Reduced interchain cysteines | partial or complete reduction of the four interchain disulfides, then maleimide | even DAR values 0 to 8, antibody structure weakened | brentuximab vedotin (DAR about 4), trastuzumab deruxtecan (about 8) |
| Engineered cysteines | an extra Cys at a chosen position, freed from capping thiols, then maleimide (the THIOMAB approach) | DAR 2, site chosen for stability | clinical candidates |
| Disulfide re-bridging | bis-alkylating reagents (dibromomaleimides, pyridazinediones) re-form a two-carbon bridge between the two cysteines of a reduced disulfide | the structure is preserved, a defined DAR of 4 | clinical candidates |
| Non-canonical amino acid | genetic code expansion places a ketone or azide ([6.6.3](/6.6.3#sec-3.4.3)), reacted by oxime formation or click chemistry | exactly one payload per site | clinical candidates |
| Glycan remodeling | trimming the Fc N-glycan and attaching an azide-bearing sugar by a glycosyltransferase or endoglycosidase, then strain-promoted azide–alkyne cycloaddition ([6.6.11](/6.6.11)) | two payloads at the glycan | preclinical, clinical |
| Enzymatic tags | transglutaminase on an engineered or exposed glutamine, sortase on an LPETG tag ([6.6.3](/6.6.3#sec-3.5.2)) | defined sites | preclinical, clinical |

The average hides the distribution. If $n$ sites react independently and each with probability $p$, the number of payloads per molecule is binomially distributed, as for any random labeling ([6.6.2](/6.6.2#sec-2.1.3)):

$$
f_k = \binom{n}{k}\,p^k (1-p)^{n-k}, \qquad \mathrm{DAR} = np. \tag{17.1}
$$

**Example 17.4.1** Take $n = 40$ accessible lysines and a mean DAR of 3.5, so $p = 0.0875$. Then 2.6 % of the antibody is unconjugated (DAR 0), and 13 % of the molecules have six or more payloads. The standard deviation is 1.8. Conjugation to the four reduced interchain disulfides, each opened with probability 0.5, gives the same mean at DAR 4 but only even values, and the engineered cysteine at two sites gives 90 % DAR 2 at a conjugation yield of 95 % per site.

:::

![Drug-to-antibody ratio distribution for three conjugation strategies, from the binomial models described in the script (all parameters assumed): random lysine acylation at a mean of 3.5, partial reduction of the four interchain disulfides, and two engineered cysteines.](./plots/dar-distribution.py)

The distribution matters for three reasons. First, the molecules with a DAR of 0 compete for the antigen with the active conjugates and do not kill. Second, those with a high DAR are different drugs: with hydrophobic payloads, species with six or eight payloads aggregate more, are cleared faster and are more toxic, while the species with low DAR are less potent. Third, the batch properties (potency, the distribution of the PK) change with the exact conditions of the reaction, so that a heterogeneous product is difficult to control. The practical optimum for a classical hydrophobic payload is a DAR of 2 to 4; with a hydrophilic linker and a payload of moderate potency, as in trastuzumab deruxtecan, a DAR of 8 is acceptable and gives a higher payload delivery to a target with few antigens. The distribution is measured by hydrophobic-interaction chromatography, reversed-phase chromatography of the reduced chains and native mass spectrometry ([6.4.15](/6.4.15)).

The stability of the linkage between linker and antibody is a separate issue. Thiosuccinimides from the Michael addition of a cysteine to a maleimide can reverse, and the payload is transferred to serum albumin (the retro-Michael reaction, [6.6.2](/6.6.2#sec-2.2.2)); the competing hydrolysis of the ring gives a stable ring-opened product. The stability therefore depends on the local environment of the cysteine, since a nearby basic group accelerates the hydrolysis, and "self-hydrolyzing" maleimides, whose ring opens quickly after conjugation, address the problem. The linkages from the other routes in the table (oxime, triazole, amide) are stable.

### 17.4.5. What Limits ADCs

The target antigen must be present at a sufficient density on the tumor and with little expression on essential normal tissues. After internalization, the payload has to be released efficiently, and the tumor cell may expel it by efflux pumps (a reason for the use of payloads that are poor substrates for the multidrug transporter) or lose the antigen. The toxicities seen in the clinic are mostly payload-related and independent of the antigen, such as peripheral neuropathy and neutropenia with the auristatins, ocular toxicity with MMAF and thrombocytopenia with the maytansinoids; interstitial lung disease is a recognized risk of trastuzumab deruxtecan. These effects explain the interest in new classes of payloads and in other kinds of conjugates (antibody–oligonucleotide conjugates, antibodies that carry a degrader, [6.6.12](/6.6.12), and immunostimulatory agents).

## 17.5. Radiolabeled Antibodies

An antibody can carry a radionuclide as well as a drug. For imaging, the nuclide has to be a positron emitter whose half-life matches the time an antibody needs to accumulate in the tumor and clear from the blood, which is several days. The radiometal $^{89}\mathrm{Zr}$ ($t_{1/2} = 78.4\,\mathrm{h}$) is chelated by desferrioxamine (DFO), a hexadentate siderophore, which is attached to the antibody by a bifunctional chelator (typically an isothiocyanate that reacts with lysines to give thioureas) ([6.6.6](/6.6.6#sec-6.7.3)). Images taken three to seven days after the injection of the conjugate show the distribution of the antigen in the patient (immuno-PET) and can be used to select patients or to measure the dose in the tumor. The DFO complex of zirconium is not completely stable in vivo, and free zirconium is taken up by bone, a reason for octadentate chelators that satisfy the eight-coordinate preference of the Zr(IV) ion better.

For therapy, the nuclides are $\beta$-emitters ($^{90}\mathrm{Y}$, $^{177}\mathrm{Lu}$, $^{131}\mathrm{I}$) or $\alpha$-emitters ($^{225}\mathrm{Ac}$), whose short-range ionizing radiation kills the cell that carries the antibody and some neighbors (a crossfire effect similar to the bystander effect of the chemical payloads). Ibritumomab tiuxetan, an anti-CD20 antibody carrying $^{90}\mathrm{Y}$ through the DTPA-derived chelator tiuxetan, was approved in 2002. The metal and the chelator must be matched: DOTA binds lutetium and actinium very stably, but it needs heat to bind, and heating destroys the antibody, so that acyclic or flexible chelators that bind at room temperature are being developed for these metals. Pretargeting, in which an antibody that carries a trans-cyclooctene is given first and, after the antibody has cleared from the blood, a small radiolabeled tetrazine, avoids the long circulation of the radioactive antibody ([6.6.6](/6.6.6#sec-6.7.4)).

## 17.6. Beyond Immunoglobulins: Scaffolds

If recognition needs a stable framework with variable loops or surfaces, immunoglobulins are not the only choice. Engineered non-antibody scaffolds are made by randomizing a set of surface residues of a small, stable protein, followed by display and selection as in Section 17.2.

| Scaffold | Origin | Size | Notes |
|---|---|---|---|
| Affibody | the Z domain of staphylococcal protein A, three helices | 6 kDa | no disulfides; can be made by peptide synthesis with a C-terminal Cys for one label; used in HER2 imaging |
| DARPin | designed ankyrin repeat proteins | 14 to 18 kDa | repeats of a stable module, a concave binding surface; expressed in the bacterial cytosol |
| Monobody (Adnectin) | the tenth fibronectin type III domain | 10 kDa | an immunoglobulin-like fold with three loops, no disulfide |
| Anticalin | lipocalin | 20 kDa | binds small molecules and proteins in a cup-shaped pocket |
| Knottin | cystine-knot peptides | 3 to 4 kDa | extreme stability from three disulfides, can be synthesized |

The attraction of these scaffolds is the small size, which gives rapid tissue penetration, a simple production in bacteria and the possibility of site-specific labeling at a single added cysteine. The price is the same: without an Fc and with a mass below the renal cutoff of about 60 kDa, the half-life is minutes to hours, which is useful for imaging with short-lived radionuclides and is overcome for therapy by fusion to an albumin-binding domain or by attachment of polyethylene glycol. Peptide and miniprotein binders, made by chemical synthesis or by in vitro selection from mRNA display, occupy the neighboring space and are the subject of [6.6.16](/6.6.16).

## Summary

- An antibody is a 150 kDa carrier with a defined set of handles (lysines, four interchain disulfides, one Fc glycan per heavy chain), a stable scaffold with six variable loops, and a half-life of weeks that depends on the neonatal Fc receptor. Its use as a drug or carrier is limited to extracellular and surface targets.
- Binders are found by immunization and hybridomas, by transgenic mice, or by display on phage and yeast. In vitro affinity maturation follows the equilibrium of Formula 17.2.1: stringency is increased by lowering the antigen concentration and by competing with unlabeled antigen to select for slow dissociation (Example 17.2.1).
- Engineering moves from chimeric to humanized and human antibodies, changes effector function and half-life through Fc mutations and glycans, builds bispecific formats by controlling heavy- and light-chain pairing, and reduces size to fragments and nanobodies.
- An ADC (Definition 17.4.1) has three parts. Linkers are cleaved by acid, glutathione or lysosomal proteases, with a self-immolative spacer (Definition 17.4.2) such as p-aminobenzyl carbamate releasing the payload unmodified; the non-cleavable thioether releases a charged metabolite that stays in the cell. Payloads are tubulin binders, DNA-damaging agents or topoisomerase inhibitors, and their permeability decides the bystander effect.
- The drug-to-antibody ratio (Definition 17.4.3) is an average over a distribution that follows from the conjugation chemistry (Eq. (17.1), Example 17.4.1). Random lysine conjugation is broad, interchain-cysteine conjugation is even-valued, and site-specific routes (engineered cysteines, non-canonical amino acids, glycans, enzymatic tags) give defined products.
- Radiolabeled antibodies use chelators for $^{89}\mathrm{Zr}$ (immuno-PET) and for therapeutic metals; small non-antibody scaffolds trade half-life for penetration and synthetic access.

## Questions

1. A conjugate with DAR 8 contains twice as much payload as one with DAR 4, but is not twice as good. Give the chemical and pharmacokinetic reasons, and say when a high DAR is justified.

   **Answer** With hydrophobic payloads (MMAE, maytansinoids) the hydrophobic surface of the antibody increases with the number of payloads, which promotes aggregation and recognition and uptake in the liver, so that the high-DAR species are cleared faster and the effective exposure of the tumor falls. They are also more toxic, since high-DAR species release more drug per unit of antigen binding in normal tissues. High loading is justified when the target has a low copy number (little payload can be delivered per cell), when the payload has moderate potency, and when the linker and payload are made hydrophilic to compensate; trastuzumab deruxtecan combines a hydrophilic tetrapeptide linker with a payload of only moderate potency and a permeable, rapidly cleared metabolite.

2. Why does the Val–Cit linker carry a p-aminobenzyl carbamate spacer instead of attaching the drug directly to citrulline?

   **Answer** There are two reasons. A bulky payload directly attached to the dipeptide does not fit into the active site of cathepsin B, and the protease then cleaves slowly or not at all. And even if cleavage occurs, the product is the payload with a citrulline residue (an amide on an amine payload), which is usually much less active than the free drug and cannot leave the cell. The PABC spacer positions the cleavage site away from the drug; the aniline that is released triggers the 1,6-elimination and decarboxylation, which give the unmodified payload and carbon dioxide (Definition 17.4.2).

3. A tumor expresses the target antigen in only a part of its cells. Choose a linker, a payload and a conjugation route, and justify the choice.

   **Answer** A bystander effect is needed so that antigen-negative neighbors are killed: use a cleavable linker (Val–Cit–PABC or the GGFG tetrapeptide) which releases an uncharged, membrane-permeable payload (MMAE or a topoisomerase I inhibitor such as deruxtecan), not a non-cleavable thioether, whose charged lysine metabolite stays in the cell. Because the number of antigen molecules is limited, a higher loading helps, so the interchain cysteines or a site-specific route with a high DAR combined with a hydrophilic linker would be chosen, and a site-specific route is preferred to random lysine acylation since it gives a homogeneous product. The price is a risk to normal tissue near the tumor, which has to be weighed by the expression of the antigen in healthy tissue.

4. A phage library contains one clone with $K_{\mathrm{D}} = 0.1\,\mathrm{nM}$ in $10^{9}$ clones whose average dissociation constant is $100\,\mathrm{nM}$. Estimate with Formula 17.2.1 how many rounds of selection at $0.05\,\mathrm{nM}$ antigen are needed, and explain why the antigen concentration is lowered in later rounds.

   **Answer** The bound fractions are $0.05/(0.05 + 0.1) = 0.33$ for the best clone and about $0.05/100 = 5\times 10^{-4}$ for the average clone, an enrichment of about 670 per round. Going from $10^{-9}$ to a frequency near one needs a factor of $10^{9}$, which is $\ln 10^{9}/\ln 670 \approx 3.2$, so three to four rounds if the background of non-specifically retained phage is negligible. In practice a background of $10^{-5}$ to $10^{-4}$ retained per round (phage that stick to the plastic or the beads) limits the enrichment, and the recovered pool then contains many non-binders. Lowering the antigen concentration in later rounds keeps the pressure on: once the pool is dominated by good binders, an antigen concentration near or above their $K_{\mathrm{D}}$ saturates them all, and the best clones are no longer enriched over the good ones. At $c \ll K_{\mathrm{D}}$ the enrichment between two clones is again the ratio of their $K_{\mathrm{D}}$ values, and combined with competition by unlabeled antigen it separates binders that differ by only a few fold.

5. For $^{89}\mathrm{Zr}$-labeled antibodies the images are recorded days after injection, whereas $^{18}\mathrm{F}$ tracers are imaged within an hour. Explain the choice of the nuclide in terms of the properties of the carrier.

   **Answer** An intact IgG distributes into the tissue by convection and extravasation over days and is cleared from the blood with a half-life of weeks, so that the contrast between tumor and blood becomes good only after two to seven days. A radionuclide must still be active then: $^{18}\mathrm{F}$ ($t_{1/2} = 110\,\mathrm{min}$) is gone, while the half-life of $^{89}\mathrm{Zr}$ of 78 h matches the time scale. The nuclide must also be bound stably (DFO chelation, which has to survive for days in the blood), and its residualizing character (a metal ion that remains trapped in the cell after the antibody is degraded in the lysosome) preserves the signal at the tumor. For small scaffolds and peptides that clear within hours, short-lived nuclides such as $^{18}\mathrm{F}$ or $^{68}\mathrm{Ga}$ are appropriate instead.
