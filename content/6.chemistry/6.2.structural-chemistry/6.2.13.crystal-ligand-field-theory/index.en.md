---
title: Crystal Field and Ligand Field Theory
source_hash: 989bd249a84d
---

The color, magnetism, structural distortions, and thermodynamic stability of transition metal complexes are mostly determined by the partly filled d shell of the central metal. [6.1.5](/6.1.5#sec-5.5) gave a qualitative picture based on crystal field theory: the ligands split the originally fivefold degenerate d orbitals, and the competition between the splitting energy and the electron pairing energy decides between high spin and low spin. This chapter adds two layers of theory on that basis. The first is symmetry: how the d orbitals split is determined entirely by the point group of the complex and follows directly from the characters and reduction formula of [6.2.10](/6.2.10)–[6.2.11](/6.2.11). The second is molecular orbitals: ligand field theory combines ligand orbitals with metal orbitals into molecular orbitals, a three-dimensional counterpart of the [Hückel method](/6.2.12#sec-12.4), which explains where the splitting comes from and accounts for the order of the spectrochemical series. The last two sections discuss the intermediate region of strong electron correlation (Tanabe–Sugano diagrams) and the geometric instability of degenerate electronic states (the Jahn–Teller effect).

## 13.1. Crystal Field Theory

### 13.1.1. Basic Idea

**Crystal field theory** was proposed by Bethe and Van Vleck in the 1930s and was later widely applied to transition metal complexes. It has three essential points:

- the interaction between the central metal and the ligands is regarded as electrostatic, like that between cations and anions in an ionic crystal; the ligands are treated as point charges or point dipoles, and the electric field they produce is called the crystal field;
- in a crystal field that lacks spherical symmetry, the valence d orbitals of the central atom split in energy;
- when the d shell is partly filled, the splitting of the d orbitals and the redistribution of the d electrons give the complex extra stabilization energy, which determines its stability and properties.

How the d orbitals split follows from symmetry alone, without computing the electrostatic potential explicitly. The potential field of the complex is invariant under its point group, so by Theorem 11.1.1 of [6.2.11](/6.2.11) the five d orbitals form a five-dimensional representation of the point group, which reduces into several irreducible representations, each corresponding to a set of degenerate levels. Only the relative energies and spacings of the sets require a physical model.

### 13.1.2. The Octahedral Field

In the character table of $O_{\mathrm{h}}$ the quadratic functions $(z^2, x^2 - y^2)$ belong to $E_{\mathrm{g}}$ and $(xy, yz, zx)$ to $T_{2\mathrm{g}}$, so the d orbitals split into two sets:

$$
\Gamma_{\mathrm{d}} = E_{\mathrm{g}} + T_{2\mathrm{g}}, \qquad e_{\mathrm{g}}:\ (\mathrm{d}_{z^2}, \mathrm{d}_{x^2-y^2}), \qquad t_{2\mathrm{g}}:\ (\mathrm{d}_{xy}, \mathrm{d}_{yz}, \mathrm{d}_{zx}).
$$
The result can also be obtained without the table. Under a rotation through angle $\varphi$ about any axis, orbitals of angular momentum $l$ have the character

$$
\chi_l(\varphi) = \sum_{m=-l}^{l}\mathrm{e}^{\mathrm{i}m\varphi} = \frac{\sin\big((l + \frac12)\varphi\big)}{\sin(\varphi/2)} ,
$$
so for $l = 2$, $\chi(E) = 5$, $\chi(C_3) = -1$, $\chi(C_2) = 1$, and $\chi(C_4) = -1$. Reduction in the pure rotational subgroup $O$ gives $E + T_2$; since d orbitals are even under inversion ($\chi(i) = 5$), they carry the subscript g in $O_{\mathrm{h}}$. The same method shows that in an octahedral field the s orbital belongs to $A_{1\mathrm{g}}$ and the p orbitals to $T_{1\mathrm{u}}$, neither splitting, while the f orbitals split into $A_{2\mathrm{u}} + T_{1\mathrm{u}} + T_{2\mathrm{u}}$.

Which set lies higher depends on the positions of the orbitals relative to the ligands. The six ligands sit on the $\pm x$, $\pm y$, and $\pm z$ axes. The lobes of the two $e_{\mathrm{g}}$ orbitals point directly at the ligands, so electrons in them are strongly repelled and their energy rises; the lobes of the three $t_{2\mathrm{g}}$ orbitals point between the ligands, the repulsion is weaker, and their energy is lower. The energy difference between the two sets is the **crystal field splitting energy** $\Delta_{\mathrm{o}}$ of the octahedral field (the subscript o stands for octahedral).

The splitting arises from interactions within the complex. Taking the energy of the d level in a spherical field as zero, the total energy (the degeneracy-weighted average) is unchanged by the splitting. This is the barycenter rule:

$$
E(e_{\mathrm{g}}) - E(t_{2\mathrm{g}}) = \Delta_{\mathrm{o}}, \qquad 2E(e_{\mathrm{g}}) + 3E(t_{2\mathrm{g}}) = 0 ,
$$
which gives $E(e_{\mathrm{g}}) = +0.6\Delta_{\mathrm{o}}$ and $E(t_{2\mathrm{g}}) = -0.4\Delta_{\mathrm{o}}$.

### 13.1.3. The Tetrahedral Field

In $T_{\mathrm{d}}$, $(z^2, x^2 - y^2)$ belongs to $E$ and $(xy, yz, zx)$ to $T_2$, so the d orbitals again split into two sets. In contrast to the octahedron, the four ligands occupy four mutually nonadjacent vertices of a cube: the lobes of the $e$ orbitals point to the face centers of the cube, farther from the ligands, while the lobes of the $t_2$ orbitals point to the edge midpoints, closer to the ligands, so $t_2$ lies higher. No d orbital points directly at a ligand, and there are only 4 ligands, so the tetrahedral splitting $\Delta_{\mathrm{t}}$ is much smaller than $\Delta_{\mathrm{o}}$. In the point charge model, for identical ligands at the same metal–ligand distance,

$$
\Delta_{\mathrm{t}} = \tfrac49\Delta_{\mathrm{o}} \approx 0.44\Delta_{\mathrm{o}}, \qquad E(t_2) = +0.4\Delta_{\mathrm{t}}, \quad E(e) = -0.6\Delta_{\mathrm{t}} .
$$
A tetrahedron has no center of symmetry, so its irreducible representations carry no g or u subscripts.

### 13.1.4. Square Planar and Other Geometries

In $D_{4\mathrm{h}}$ the five d orbitals belong to four irreducible representations: $a_{1\mathrm{g}}$ ($\mathrm{d}_{z^2}$), $b_{1\mathrm{g}}$ ($\mathrm{d}_{x^2-y^2}$), $b_{2\mathrm{g}}$ ($\mathrm{d}_{xy}$), and the doubly degenerate $e_{\mathrm{g}}$ ($\mathrm{d}_{xz}, \mathrm{d}_{yz}$). This can also be understood starting from the octahedron: as the two ligands on the $z$ axis are gradually pulled away, the symmetry is lowered from $O_{\mathrm{h}}$ to $D_{4\mathrm{h}}$ and the irreducible representations of $O_{\mathrm{h}}$ decompose according to the correlation,

$$
e_{\mathrm{g}} \to a_{1\mathrm{g}} + b_{1\mathrm{g}}, \qquad t_{2\mathrm{g}} \to b_{2\mathrm{g}} + e_{\mathrm{g}} ,
$$
and when the ligands are removed completely the complex is square planar. The energy order is as follows: $\mathrm{d}_{x^2-y^2}$, which points straight at the four ligands, is highest; $\mathrm{d}_{xy}$, which lies in the ligand plane but between the ligands, comes next; $\mathrm{d}_{z^2}$, whose main part is perpendicular to the ligand plane with only the ring in the plane, follows; $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$, which both stick out of the plane, are lowest. The point charge model gives (in units of $\Delta_{\mathrm{o}}$, with the same ligands and bond lengths as in the octahedron)

| Orbital | $\mathrm{d}_{x^2-y^2}$ | $\mathrm{d}_{xy}$ | $\mathrm{d}_{z^2}$ | $\mathrm{d}_{xz}, \mathrm{d}_{yz}$ |
|---|---|---|---|---|
| $E/\Delta_{\mathrm{o}}$ | $1.228$ | $0.228$ | $-0.428$ | $-0.514$ |

The difference between the highest and lowest is $\Delta_{\mathrm{sp}} \approx 1.74\Delta_{\mathrm{o}}$ (the subscript sp stands for square planar), so $\Delta_{\mathrm{t}} < \Delta_{\mathrm{o}} < \Delta_{\mathrm{sp}}$. $\mathrm{d}^8$ ions ($\ce{Ni^2+}$, $\ce{Pd^2+}$, $\ce{Pt^2+}$, $\ce{Au^3+}$) form square planar complexes with strong-field ligands precisely because all 8 electrons can fill the four lower orbitals and leave the very high $\mathrm{d}_{x^2-y^2}$ empty.

![Splitting of the d orbitals in octahedral ($O_{\mathrm{h}}$), tetrahedral ($T_{\mathrm{d}}$), and square planar ($D_{4\mathrm{h}}$) crystal fields (point charge model, energies in units of $\Delta_{\mathrm{o}}$, zero at the d level in a spherical field; same ligands and metal–ligand distance)](./plots/d-splitting.py)

For other geometries (trigonal bipyramid, square pyramid, trigonal prism, and so on), the grouping can likewise be determined from the point group and the order then estimated qualitatively from the positions of the orbitals relative to the ligands.

## 13.2. The Splitting Energy and the Spectrochemical Series

The splitting energy is determined jointly by the central ion and the ligands. It is usually measured from the d–d absorption spectrum of the complex ([6.1.5](/6.1.5#sec-5.5.7)) and expressed in wavenumbers.

The influence of the central ion follows two rules:

- for the same element and ligands, the higher the oxidation state, the larger $\Delta$. For example, $\Delta_{\mathrm{o}} \approx 14\,000\,\mathrm{cm^{-1}}$ for $[\ce{Fe(H2O)6}]^{3+}$ and about $10\,400\,\mathrm{cm^{-1}}$ for $[\ce{Fe(H2O)6}]^{2+}$. The higher the charge, the closer the ligands are drawn and the stronger their effect on the d orbitals;
- within a group, for the same ligands and oxidation state, $\Delta$ increases in the order $3\mathrm{d} < 4\mathrm{d} < 5\mathrm{d}$, by about 30%–50% for each period down. For example, $\Delta_{\mathrm{o}}$ for $[\ce{Co(NH3)6}]^{3+}$, $[\ce{Rh(NH3)6}]^{3+}$, and $[\ce{Ir(NH3)6}]^{3+}$ is about $22\,900$, $34\,100$, and $40\,000\,\mathrm{cm^{-1}}$. The more extended 4d and 5d orbitals interact more strongly with the ligands, so complexes of 4d and 5d metals are almost all low spin.

The influence of the ligands is summarized by the **spectrochemical series**. For a given central ion, $\Delta$ increases with the ligand roughly in the order

$$
\ce{I-} < \ce{Br-} < \ce{S^2-} < \ce{SCN-} < \ce{Cl-} < \ce{NO3-} < \ce{N3-} < \ce{F-} < \ce{OH-} < \ce{C2O4^2-} < \ce{H2O} < \ce{NCS-} < \ce{CH3CN} < \mathrm{py} < \ce{NH3} < \mathrm{en} < \mathrm{bipy} < \mathrm{phen} < \ce{NO2-} < \ce{PPh3} < \ce{CN-} < \ce{CO}
$$
($\ce{SCN-}$ coordinates through S and $\ce{NCS-}$ through N; $\ce{NO2-}$ coordinates through N; py is pyridine, en ethylenediamine, bipy 2,2′-bipyridine, and phen 1,10-phenanthroline.) The order is almost independent of the central ion. Looking at the donor atom alone, roughly $\mathrm{I} < \mathrm{Br} < \mathrm{Cl} < \mathrm{S} < \mathrm{F} < \mathrm{O} < \mathrm{N} < \mathrm{C}$. A purely electrostatic crystal field model cannot explain this order: the negatively charged halide ions give the smallest splitting and neutral CO the largest. Section 13.4.2 explains why in terms of the π orbitals of the ligands.

## 13.3. High Spin and Low Spin

The spectrochemical series allows a rough prediction of the electron configuration: strong-field ligands such as CO and $\ce{CN-}$ make $\Delta$ large, so the d electrons fill the low-lying $t_{2\mathrm{g}}$ orbitals in pairs as far as possible, forming a **low-spin complex**; weak-field ligands such as halide ions make $\Delta$ small, so the electrons occupy the orbitals singly according to Hund's rule, forming a **high-spin complex**. A quantitative judgment must also consider the **pairing energy** $P$: putting two electrons into the same orbital increases the Coulomb repulsion and, compared with occupying two orbitals with parallel spins, forfeits the stabilization from the exchange integral (Section 5.6.2 of [6.2.5](/6.2.5)), so pairing raises the energy by $P > 0$.

The energies of configurations are compared by the **crystal field stabilization energy**. We use the form that includes the pairing energy:

$$
\mathrm{CFSE} = E_{\mathrm{LF}} - E_{\mathrm{IF}} ,
$$
where $E_{\mathrm{LF}}$ and $E_{\mathrm{IF}}$ are the energies of the same electron configuration in the ligand field and in a spherical field (all d orbitals degenerate, electrons arranged by Hund's rule), built from the orbital energies $-0.4\Delta_{\mathrm{o}}$ and $+0.6\Delta_{\mathrm{o}}$ and the number of pairs times $P$.

**Example 13.3.1** Octahedral $\mathrm{d}^7$ complexes. High-spin $t_{2\mathrm{g}}^5e_{\mathrm{g}}^2$ has 2 electron pairs, the same as in a spherical field:

$$
E_{\mathrm{LF}} = 5(-0.4\Delta_{\mathrm{o}}) + 2(0.6\Delta_{\mathrm{o}}) + 2P = -0.8\Delta_{\mathrm{o}} + 2P, \qquad \mathrm{CFSE}_{\mathrm{hs}} = -0.8\Delta_{\mathrm{o}} .
$$
Low-spin $t_{2\mathrm{g}}^6e_{\mathrm{g}}^1$ has 3 pairs:

$$
E_{\mathrm{LF}} = 6(-0.4\Delta_{\mathrm{o}}) + 0.6\Delta_{\mathrm{o}} + 3P = -1.8\Delta_{\mathrm{o}} + 3P, \qquad \mathrm{CFSE}_{\mathrm{ls}} = -1.8\Delta_{\mathrm{o}} + P .
$$
$\mathrm{CFSE}_{\mathrm{hs}} - \mathrm{CFSE}_{\mathrm{ls}} = \Delta_{\mathrm{o}} - P$: low spin for $\Delta_{\mathrm{o}} > P$ (strong field), high spin for $\Delta_{\mathrm{o}} < P$ (weak field). The same criterion applies to $\mathrm{d}^4$–$\mathrm{d}^7$.

:::

**Example 13.3.2** $\ce{Fe^2+}$ ($\mathrm{d}^6$), using the free-ion value $P \approx 17\,600\,\mathrm{cm^{-1}}$ from [6.1.5](/6.1.5#sec-5.5.5). High-spin $t_{2\mathrm{g}}^4e_{\mathrm{g}}^2$ has only 1 pair, the same as in a spherical field, so $\mathrm{CFSE}_{\mathrm{hs}} = 4(-0.4\Delta) + 2(0.6\Delta) = -0.4\Delta$; low-spin $t_{2\mathrm{g}}^6$ has 3 pairs, so $\mathrm{CFSE}_{\mathrm{ls}} = -2.4\Delta + 2P$.

- $[\ce{Fe(H2O)6}]^{2+}$, $\Delta_{\mathrm{o}} \approx 10\,400\,\mathrm{cm^{-1}}$: $\mathrm{CFSE}_{\mathrm{hs}} = -4\,160\,\mathrm{cm^{-1}}$ and $\mathrm{CFSE}_{\mathrm{ls}} = +10\,240\,\mathrm{cm^{-1}}$, so it is high spin (paramagnetic, 4 unpaired electrons).
- $[\ce{Fe(CN)6}]^{4-}$, $\Delta_{\mathrm{o}} \approx 33\,000\,\mathrm{cm^{-1}}$: $\mathrm{CFSE}_{\mathrm{hs}} = -13\,200\,\mathrm{cm^{-1}}$ and $\mathrm{CFSE}_{\mathrm{ls}} = -44\,000\,\mathrm{cm^{-1}}$, so it is low spin (diamagnetic).

:::

Similarly, $[\ce{CoF6}]^{3-}$ (weak-field $\ce{F-}$, $\Delta < P$) is a high-spin paramagnetic complex, and $[\ce{Co(CN)6}]^{3-}$ (strong-field $\ce{CN-}$, $\Delta > P$) is a low-spin diamagnetic complex. Since $\Delta_{\mathrm{t}} \approx 0.44\Delta_{\mathrm{o}}$, tetrahedral complexes are almost always high spin. The pairing energy is roughly constant for a given ion, while $\Delta$ varies with the ligand, so knowing $\Delta$ and $P$ allows a quantitative assignment of the configuration and hence an understanding of the complex's magnetism (**effective magnetic moment**), structural distortion (Section 13.6), thermodynamic stability (such as the double-humped curve of hydration enthalpies), and color.

Crystal field theory treats the ligands as point charges and ignores their orbitals altogether. The ligand field theory below remedies this.

## 13.4. Ligand Field Theory

### 13.4.1. The σ Ligand Field

The success of the [Hückel method](/6.2.12#sec-12.4) lies in this: the symmetry of the molecule determines the composition of the orbitals, the number of nodes determines the order of the levels, and a few parameters suffice to express the levels. Transition metal complexes share these features.

**Definition 13.4.1 (Ligand Field Theory)** The theory that takes the valence orbitals of the central metal ($n\mathrm{s}$, $n\mathrm{p}$, $(n-1)\mathrm{d}$) together with the valence orbitals of the ligands as basis, combines them according to symmetry into molecular orbitals of the complex, and describes the structure, spectra, magnetism, and thermodynamic properties of the complex with the energy difference between the mainly-d molecular orbitals (the ligand field splitting energy $\Delta$) as its central parameter is called **ligand field theory** (LFT).

Consider the octahedral complex $\ce{ML6}$. Ligand $i$ supplies a σ-type orbital $\lambda_i^\sigma$ directed along the M–L bond toward the metal (such as the s, p, or hybrid orbital holding a lone pair); the ligands are numbered 1, 2 on $\pm x$, 3, 4 on $\pm y$, and 5, 6 on $\pm z$. The characters of the six σ orbitals are

| $O_{\mathrm{h}}$ | $E$ | $8C_3$ | $6C_2$ | $6C_4$ | $3C_2$ | $i$ | $6S_4$ | $8S_6$ | $3\sigma_{\mathrm{h}}$ | $6\sigma_{\mathrm{d}}$ |
|---|---|---|---|---|---|---|---|---|---|---|
| $\Gamma_\sigma$ | $6$ | $0$ | $0$ | $2$ | $2$ | $0$ | $0$ | $0$ | $4$ | $2$ |

which reduces to $\Gamma_\sigma = A_{1\mathrm{g}} + E_{\mathrm{g}} + T_{1\mathrm{u}}$. The projection operators give the ligand SALCs:

$$
\begin{aligned}
a_{1\mathrm{g}}&:\ \tfrac{1}{\sqrt6}(\lambda_1 + \lambda_2 + \lambda_3 + \lambda_4 + \lambda_5 + \lambda_6),\\
e_{\mathrm{g}}&:\ \tfrac{1}{\sqrt{12}}(2\lambda_5 + 2\lambda_6 - \lambda_1 - \lambda_2 - \lambda_3 - \lambda_4), \quad \tfrac12(\lambda_1 + \lambda_2 - \lambda_3 - \lambda_4),\\
t_{1\mathrm{u}}&:\ \tfrac{1}{\sqrt2}(\lambda_1 - \lambda_2), \quad \tfrac{1}{\sqrt2}(\lambda_3 - \lambda_4), \quad \tfrac{1}{\sqrt2}(\lambda_5 - \lambda_6)
\end{aligned}
$$
(the superscript σ is omitted). On the metal side, $n\mathrm{s}$ belongs to $A_{1\mathrm{g}}$, $n\mathrm{p}$ to $T_{1\mathrm{u}}$, and $(n-1)\mathrm{d}$ to $E_{\mathrm{g}} + T_{2\mathrm{g}}$. Orbitals of the same symmetry combine,

$$
\psi(a_{1\mathrm{g}}) = c_1\phi_{\mathrm{s}} + c_2\psi_\lambda(a_{1\mathrm{g}}), \quad \psi(t_{1\mathrm{u}}) = c_1\phi_{\mathrm{p}} + c_2\psi_\lambda(t_{1\mathrm{u}}), \quad \psi(e_{\mathrm{g}}) = c_1\phi_{\mathrm{d}}(e_{\mathrm{g}}) + c_2\psi_\lambda(e_{\mathrm{g}}),
$$
each giving a set of bonding and a set of antibonding orbitals. The ligands have no σ combination of $T_{2\mathrm{g}}$ symmetry, so $t_{2\mathrm{g}}$ is a nonbonding orbital on the metal. The ligand σ orbitals (lone pairs) lie lower in energy than the metal valence orbitals, so the $a_{1\mathrm{g}}$, $t_{1\mathrm{u}}$, and $e_{\mathrm{g}}$ bonding orbitals are mainly ligand in character and the antibonding orbitals mainly metal.

![Ligand field molecular orbital energy-level diagrams of an octahedral complex (schematic). Left: σ interactions only, $t_{2\mathrm{g}}$ is a nonbonding metal orbital and $\Delta_{\mathrm{o}}$ is the gap between $t_{2\mathrm{g}}$ and the antibonding $e_{\mathrm{g}}^*$; middle: π-donor ligands (occupied low-lying π orbitals), $t_{2\mathrm{g}}$ becomes antibonding and $\Delta_{\mathrm{o}}$ decreases; right: π-acceptor ligands (empty high-lying π\* orbitals), $t_{2\mathrm{g}}$ becomes bonding and $\Delta_{\mathrm{o}}$ increases](./plots/ligand-field-mo.py)

The six ligands supply 12 σ electrons, exactly filling the 6 bonding orbitals ($a_{1\mathrm{g}} + e_{\mathrm{g}} + t_{1\mathrm{u}}$); the metal's $n$ d electrons enter the nonbonding $t_{2\mathrm{g}}$ and antibonding $e_{\mathrm{g}}^*$ orbitals. The ligand field splitting energy is defined as

$$
\Delta_{\mathrm{o}} = E(e_{\mathrm{g}}^*) - E(t_{2\mathrm{g}}) .
$$
Both $e_{\mathrm{g}}^*$ and $t_{2\mathrm{g}}$ are mainly metal d orbitals, so the $\Delta$ of ligand field theory is essentially the same as that of crystal field theory, and all the conclusions of crystal field theory about high and low spin and CFSE carry over. The difference is that ligand field theory shows that $e_{\mathrm{g}}$ rises mainly not because of electrostatic repulsion but because it forms an antibonding combination with the ligand σ orbitals. A large $\Delta$ means a strong field, with electrons preferentially filling $t_{2\mathrm{g}}$ (low spin); a small $\Delta$ means a weak field, where high spin dominates.

### 13.4.2. The π Ligand Field and the Spectrochemical Series

The ligands may also have π-type orbitals $\lambda_i^\pi$ perpendicular to the M–L bonds (two per ligand, 12 in all). Their characters are 12 under $E$ and $-4$ under $3C_2$ ($C_4^2$), and zero for all other classes, which reduces to

$$
\Gamma_\pi = T_{1\mathrm{g}} + T_{2\mathrm{g}} + T_{1\mathrm{u}} + T_{2\mathrm{u}} .
$$
The $T_{2\mathrm{g}}$ combinations can interact with the metal's formerly nonbonding $t_{2\mathrm{g}}$ orbitals (the $T_{1\mathrm{u}}$ combinations can also interact with the metal $n\mathrm{p}$ orbitals, but the effect is small; $T_{1\mathrm{g}}$ and $T_{2\mathrm{u}}$ remain nonbonding). By the general rules for the interaction of two orbitals of different energies ([6.2.8](/6.2.8)), there are two cases:

- *π-donor ligands*, such as $\ce{Cl-}$, $\ce{Br-}$, $\ce{I-}$, $\ce{OH-}$, and $\ce{O^2-}$: $\lambda^\pi$ is an occupied orbital of relatively low energy. After it interacts with the metal $t_{2\mathrm{g}}$, the bonding combination is mainly ligand and filled by ligand electrons; the mainly metal $t_{2\mathrm{g}}$ becomes antibonding, its energy rises, and $\Delta_{\mathrm{o}}$ decreases.
- *π-acceptor ligands*, such as CO, $\ce{CN-}$, $\ce{PR3}$, bipy, and phen: $\lambda^\pi$ is an empty $\pi^*$ orbital of relatively high energy. The mainly metal $t_{2\mathrm{g}}$ becomes bonding, its energy falls, and $\Delta_{\mathrm{o}}$ increases; metal d electrons are partly transferred into the ligand $\pi^*$ orbitals, which is **π back-bonding**.

This explains the spectrochemical series: π donors (halide ions, $\ce{OH-}$) $<$ weak π donors ($\ce{H2O}$) $<$ σ interaction only ($\ce{NH3}$, en) $<$ π acceptors (bipy, $\ce{CN-}$, CO). CO is the strongest-field ligand not because it carries a charge or has a large dipole but because π back-bonding between the metal and CO lowers $t_{2\mathrm{g}}$ markedly.

## 13.5. Tanabe–Sugano Diagrams

So far we have described complexes by configurations of one-electron orbitals (such as $t_{2\mathrm{g}}^me_{\mathrm{g}}^{m'}$). This is a good approximation in the limits of very large or very small $\Delta$, but in between, the repulsion among d electrons is as important as the ligand field splitting, the electron correlation within a configuration is strong, and many-electron states must be considered.

In the weak-field limit the ligand field is a perturbation of the free ion: we start from the term symbols of the free ion and see how they split in the point group $O_{\mathrm{h}}$. Take $\mathrm{d}^2$ as an example. The free-ion **term symbols** are $^3\mathrm{F}$, $^1\mathrm{D}$, $^3\mathrm{P}$, $^1\mathrm{G}$, and $^1\mathrm{S}$. In terms of the Racah parameters $B$ and $C$, their energies are $-8B$ for $^3\mathrm{F}$, $-3B + 2C$ for $^1\mathrm{D}$, $7B$ for $^3\mathrm{P}$, $4B + 2C$ for $^1\mathrm{G}$, and $14B + 7C$ for $^1\mathrm{S}$ (up to a common constant). For $C \approx 4B$ the order is $^3\mathrm{F} < {}^1\mathrm{D} < {}^3\mathrm{P} < {}^1\mathrm{G} < {}^1\mathrm{S}$, and the ground state $^3\mathrm{F}$ obeys **Hund's rule**. By the method of Section 13.1.2 ($L$ has the same rotational characters as $l$),

$$
{}^3\mathrm{F} \to {}^3A_{2\mathrm{g}} + {}^3T_{1\mathrm{g}} + {}^3T_{2\mathrm{g}}, \qquad {}^3\mathrm{P} \to {}^3T_{1\mathrm{g}} .
$$

In the strong-field limit we first fill the one-electron orbitals and then consider electron repulsion. The triplet configurations of $\mathrm{d}^2$ are

$$
t_{2\mathrm{g}}^2:\ {}^3T_{1\mathrm{g}}; \qquad t_{2\mathrm{g}}^1e_{\mathrm{g}}^1:\ {}^3T_{1\mathrm{g}} + {}^3T_{2\mathrm{g}}; \qquad e_{\mathrm{g}}^2:\ {}^3A_{2\mathrm{g}} ,
$$
with energies (relative to the spherical field) of $-8Dq$, $+2Dq$, and $+12Dq$ respectively ($10Dq = \Delta_{\mathrm{o}}$).

Connecting states of the same symmetry in the two limits gives the variation of the electronic state energies with $\Delta_{\mathrm{o}}$ in the intermediate region. Two states of the same symmetry do not cross (the noncrossing rule) but mix and repel each other: the energies of the two $^3T_{1\mathrm{g}}$ states (from $^3\mathrm{F}$ and $^3\mathrm{P}$) are given by the secular determinant

$$
\begin{vmatrix} -8B - 6Dq - E & 4Dq \\ 4Dq & 7B - E \end{vmatrix} = 0 ,
$$
which reduces to $^3\mathrm{F}$ and $^3\mathrm{P}$ as $Dq \to 0$ and to $-8Dq$ and $+2Dq$ as $Dq \to \infty$.

**Definition 13.5.1 (Tanabe–Sugano Diagram)** A plot of the energies of all the term states of a $\mathrm{d}^n$ ion in an octahedral field, with $\Delta_{\mathrm{o}}/B$ as abscissa and the energy $E/B$ of each state relative to the ground state as ordinate (at a fixed value of $C/B$), is called a **Tanabe–Sugano diagram**.

![Tanabe–Sugano diagram of the triplet states of a $\mathrm{d}^2$ ion in an octahedral field (computed from the ligand field matrices; the ordinate is the energy relative to the ground state $^3T_{1\mathrm{g}}(\mathrm{F})$). At the left are the free-ion $^3\mathrm{F}$ and $^3\mathrm{P}$; toward the right the states approach the strong-field configurations $t_{2\mathrm{g}}^2$, $t_{2\mathrm{g}}^1e_{\mathrm{g}}^1$, and $e_{\mathrm{g}}^2$; the two $^3T_{1\mathrm{g}}$ curves repel and do not cross. Singlets are omitted](./plots/tanabe-sugano-d2.py)

Taking the ground state as zero makes the diagram convenient for reading spectra: the intersections of a vertical line $\Delta_{\mathrm{o}}/B = $ constant with the curves are the energies of spin-allowed or spin-forbidden transitions. For an octahedral $\mathrm{d}^2$ complex (such as $[\ce{V(H2O)6}]^{3+}$) we expect two fairly strong spin-allowed absorption bands, $^3T_{2\mathrm{g}} \leftarrow {}^3T_{1\mathrm{g}}$ and $^3T_{1\mathrm{g}}(\mathrm{P}) \leftarrow {}^3T_{1\mathrm{g}}$; $^3A_{2\mathrm{g}} \leftarrow {}^3T_{1\mathrm{g}}$ corresponds in the strong-field picture to the simultaneous transition of two electrons and is very weak. From the positions and ratio of the two bands both $\Delta_{\mathrm{o}}$ and $B$ can be read off the diagram. $B$ is smaller than in the free ion, showing that the d electron cloud in the complex has expanded and the interelectronic repulsion has weakened (the nephelauxetic effect), which is also evidence for a covalent component of the metal–ligand bond. d–d transitions are parity forbidden (Laporte rule, [6.2.17](/6.2.17)), so they are weak and the colors of complexes are often pale.

In the Tanabe–Sugano diagrams of $\mathrm{d}^4$–$\mathrm{d}^7$, the ground state changes from high spin to low spin at a certain $\Delta_{\mathrm{o}}/B$, shown as a vertical dividing line; complexes with $\Delta$ close to this value may undergo spin crossover with temperature, pressure, or light. The commonly used diagrams for $\mathrm{d}^2$–$\mathrm{d}^8$ can be found in inorganic chemistry textbooks and handbooks and serve as tools for analyzing the spectra of complexes.

## 13.6. The Jahn–Teller Effect

Experiments show that some six-coordinate complexes are not regular octahedra but distorted octahedra elongated or compressed along one axis; for example, $\ce{Cu^2+}$ ($\mathrm{d}^9$) complexes are almost all elongated. In 1937 Jahn and Teller proved a general theorem:

**Theorem 13.6.1 (Jahn–Teller Theorem)** A nonlinear molecule in an orbitally degenerate electronic state (not counting Kramers degeneracy) always has some nuclear displacement that removes the degeneracy and lowers the energy of the system; such a configuration is therefore unstable and spontaneously distorts to a configuration of lower symmetry in which the degeneracy is removed.

This spontaneous distortion is called the Jahn–Teller distortion (the **Jahn–Teller effect**). In octahedral complexes the d orbitals split into the degenerate $t_{2\mathrm{g}}$ and $e_{\mathrm{g}}$ sets; if a set is unevenly occupied, the electronic state is degenerate and a Jahn–Teller distortion may occur.

**Example 13.6.1** High-spin $\mathrm{d}^4$ (such as $\ce{Cr^2+}$ and $\ce{Mn^3+}$), configuration $t_{2\mathrm{g}}^3e_{\mathrm{g}}^1$: one electron can choose either of the two degenerate $e_{\mathrm{g}}$ orbitals, so the electronic state is doubly degenerate. On elongation along the $z$ axis the symmetry is lowered to $D_{4\mathrm{h}}$ and the ligands along $z$ move away; $e_{\mathrm{g}}$ splits into a lower $\mathrm{d}_{z^2}$ (lowered by $\delta_1/2$) and a higher $\mathrm{d}_{x^2-y^2}$ (raised by $\delta_1/2$), and $t_{2\mathrm{g}}$ splits into lower $\mathrm{d}_{xz}, \mathrm{d}_{yz}$ (each lowered by $\delta_2/3$) and a higher $\mathrm{d}_{xy}$ (raised by $2\delta_2/3$), both splittings obeying the barycenter rule. The $e_{\mathrm{g}}$ electron enters $\mathrm{d}_{z^2}$, lowering the energy by $\delta_1/2$; the three $t_{2\mathrm{g}}^3$ electrons occupy one orbital each, $2(-\delta_2/3) + 2\delta_2/3 = 0$, for no net change. So elongation lowers the total energy by $\delta_1/2$. On compression along $z$ the order is reversed, the electron enters $\mathrm{d}_{x^2-y^2}$, and the energy is likewise lowered by $\delta_1/2$.

:::

![Jahn–Teller distortion of a high-spin $\mathrm{d}^4$ octahedral complex: the regular octahedron in the middle, compression along the $z$ axis on the left, and elongation along the $z$ axis on the right (level spacings schematic; each splitting obeys the barycenter rule). Both distortions put the single $e_{\mathrm{g}}$ electron into a lowered orbital](./plots/jahn-teller.py)

It follows that:

- the Jahn–Teller theorem only says that a distortion must occur, not whether it is elongation or compression. In practice elongation is far more common, which stems from higher-order factors such as anharmonicity and mixing of the metal $4\mathrm{s}$ and $3\mathrm{d}_{z^2}$ orbitals;
- the $e_{\mathrm{g}}$ orbitals point at the ligands, so their uneven occupation (high-spin $\mathrm{d}^4$, low-spin $\mathrm{d}^7$, $\mathrm{d}^9$) causes strong Jahn–Teller distortion, with axial and equatorial bond lengths differing by up to tens of pm (about $40\,\mathrm{pm}$ in $[\ce{Cu(H2O)6}]^{2+}$); the $t_{2\mathrm{g}}$ orbitals point between the ligands, so their uneven occupation (such as $\mathrm{d}^1$, $\mathrm{d}^2$, low-spin $\mathrm{d}^5$) causes only very weak distortion, often masked by thermal motion or spin–orbit coupling;
- the electronic states of $\mathrm{d}^3$, high-spin $\mathrm{d}^5$, low-spin $\mathrm{d}^6$, and $\mathrm{d}^8$ are nondegenerate, so there is no Jahn–Teller distortion;
- the square planar geometry may be regarded as Jahn–Teller elongation taken to the limit, which is one reason why four-coordinate planar configurations are common for $\ce{Cu^2+}$.

The Jahn–Teller effect is not confined to coordination complexes: the distortion of square planar cyclobutadiene into a rectangle (Question 6 of [6.2.12](/6.2.12)) and the distortion of $\ce{CH4+}$ from $T_{\mathrm{d}}$ (which broadens and splits the $1t_2$ ionization band in the photoelectron spectrum of $\ce{CH4}$) are examples of the same theorem.

## Summary

- Symmetry determines the grouping, and a physical model determines the order and spacing:

  | Geometry | Point group | d orbital sets (low to high) | Splitting energy (point charge model) |
  |---|---|---|---|
  | Octahedral | $O_{\mathrm{h}}$ | $t_{2\mathrm{g}}$ ($-0.4\Delta_{\mathrm{o}}$), $e_{\mathrm{g}}$ ($+0.6\Delta_{\mathrm{o}}$) | $\Delta_{\mathrm{o}}$ |
  | Tetrahedral | $T_{\mathrm{d}}$ | $e$ ($-0.6\Delta_{\mathrm{t}}$), $t_2$ ($+0.4\Delta_{\mathrm{t}}$) | $\Delta_{\mathrm{t}} = \frac49\Delta_{\mathrm{o}}$ |
  | Square planar | $D_{4\mathrm{h}}$ | $e_{\mathrm{g}}$, $a_{1\mathrm{g}}$, $b_{2\mathrm{g}}$, $b_{1\mathrm{g}}$ | $\Delta_{\mathrm{sp}} \approx 1.74\Delta_{\mathrm{o}}$ |

- $\Delta$ increases with the oxidation state of the central ion and down a group ($3\mathrm{d} < 4\mathrm{d} < 5\mathrm{d}$), and with the ligand along the spectrochemical series.
- High versus low spin is decided by the competition between $\Delta$ and $P$, with $\mathrm{CFSE} = E_{\mathrm{LF}} - E_{\mathrm{IF}}$ including pairing energy; octahedral $\mathrm{d}^4$–$\mathrm{d}^7$ are low spin when $\Delta_{\mathrm{o}} > P$; tetrahedral complexes are almost always high spin.
- Ligand field theory (Definition 13.4.1): the ligand σ orbitals $\Gamma_\sigma = A_{1\mathrm{g}} + E_{\mathrm{g}} + T_{1\mathrm{u}}$ bond with the metal $\mathrm{s}$, $\mathrm{p}$, and $e_{\mathrm{g}}$ orbitals, $t_{2\mathrm{g}}$ is nonbonding, and $\Delta_{\mathrm{o}} = E(e_{\mathrm{g}}^*) - E(t_{2\mathrm{g}})$; the $T_{2\mathrm{g}}$ part of the ligand π orbitals $\Gamma_\pi = T_{1\mathrm{g}} + T_{2\mathrm{g}} + T_{1\mathrm{u}} + T_{2\mathrm{u}}$ interacts with the metal $t_{2\mathrm{g}}$: π donors decrease $\Delta$ and π acceptors increase it, which explains the spectrochemical series.
- Tanabe–Sugano diagrams (Definition 13.5.1): connect the many-electron state energies of the weak-field (splitting of free-ion terms) and strong-field ($t_{2\mathrm{g}}^me_{\mathrm{g}}^{m'}$ configurations) limits, with states of the same symmetry not crossing; used to obtain $\Delta_{\mathrm{o}}$ and $B$ from d–d spectra.
- Jahn–Teller theorem (Theorem 13.6.1): orbitally degenerate nonlinear molecules distort spontaneously; uneven $e_{\mathrm{g}}$ occupation (high-spin $\mathrm{d}^4$, low-spin $\mathrm{d}^7$, $\mathrm{d}^9$) gives strong distortion, and both elongation and compression lower the energy.

## Questions

1. Use the rotational character formula of Section 13.1.2 to find the splitting of the f orbitals ($l = 3$) in an octahedral field.

   **Answer** $\chi_3(\varphi) = \sin(7\varphi/2)/\sin(\varphi/2)$: 7 under $E$; under $C_3$ ($\varphi = 2\pi/3$), $\sin(7\pi/3)/\sin(\pi/3) = 1$; under $C_2$, $\sin(7\pi/2)/1 = -1$; under $C_4$, $\sin(7\pi/4)/\sin(\pi/4) = -1$; under $C_4^2$, $-1$. Reduce in $O$ ($h = 24$; the classes of the character table of $O$ are $E, 8C_3, 6C_2, 6C_4, 3C_4^2$): $a_{A_1} = \frac{1}{24}(7 + 8 - 6 - 6 - 3) = 0$, $a_{A_2} = \frac{1}{24}(7 + 8 + 6 + 6 - 3) = 1$, $a_E = \frac{1}{24}(14 - 8 + 0 + 0 - 6) = 0$, $a_{T_1} = \frac{1}{24}(21 + 0 + 6 - 6 + 3) = 1$, $a_{T_2} = \frac{1}{24}(21 + 0 - 6 + 6 + 3) = 1$. The f orbitals are odd under inversion, so they split into $A_{2\mathrm{u}} + T_{1\mathrm{u}} + T_{2\mathrm{u}}$.

2. Calculate the CFSE (orbital energy part only, in units of $\Delta_{\mathrm{o}}$) of the high-spin octahedral $\mathrm{d}^1$–$\mathrm{d}^{10}$ configurations, and use it to explain the "double-humped" curve of the hydration enthalpies of the first transition series $\ce{M^2+}$ ions as a function of d electron count.

   **Answer** At high spin the number of pairs equals that in a spherical field, so the CFSE consists only of the orbital energy part: for $\mathrm{d}^0$–$\mathrm{d}^{10}$ it is $0, -0.4, -0.8, -1.2, -0.6, 0, -0.4, -0.8, -1.2, -0.6, 0$. $\ce{H2O}$ is a weak-field ligand, so all $\ce{M(H2O)6^2+}$ ions are high spin. Without the crystal field effect, the magnitude of the hydration enthalpy should increase smoothly as the ionic radius decreases (a smooth curve through $\mathrm{d}^0$, $\mathrm{d}^5$, and $\mathrm{d}^{10}$). The CFSE is largest at $\mathrm{d}^3$ and $\mathrm{d}^8$, making the actual curve deviate upward (more negative hydration enthalpy) at these two points and form two humps.

3. Why are tetrahedral complexes almost all high spin? How do the magnetic properties of $\ce{[NiCl4]^2-}$ (tetrahedral) and $\ce{[Ni(CN)4]^2-}$ differ?

   **Answer** $\Delta_{\mathrm{t}} \approx 0.44\Delta_{\mathrm{o}}$ rarely exceeds the pairing energy $P$. $\ce{[NiCl4]^2-}$ is tetrahedral, with a $\mathrm{d}^8$ configuration $e^4t_2^4$ having 2 unpaired electrons, so it is paramagnetic. In $\ce{[Ni(CN)4]^2-}$, $\ce{CN-}$ is a strong-field π-acceptor ligand and the complex is square planar; the 8 d electrons fill the four lower orbitals ($\mathrm{d}_{xz}, \mathrm{d}_{yz}, \mathrm{d}_{z^2}, \mathrm{d}_{xy}$) and $\mathrm{d}_{x^2-y^2}$ is empty, so it is diamagnetic.

4. Use ligand field theory to compare $\Delta_{\mathrm{o}}$ in $[\ce{CrF6}]^{3-}$ and $[\ce{Cr(CO)6}]$ ($\mathrm{Cr^0}$), and explain why $[\ce{Cr(CO)6}]$ is especially stable when it satisfies the 18-electron rule.

   **Answer** $\ce{F-}$ is a σ donor and also a π donor; the π interaction raises $t_{2\mathrm{g}}$, so $\Delta_{\mathrm{o}}$ is fairly small (of order $15\,000\,\mathrm{cm^{-1}}$). CO is a strong π acceptor, $t_{2\mathrm{g}}$ forms a bonding combination with the CO $\pi^*$ orbitals and is lowered, and $\Delta_{\mathrm{o}}$ is very large. In $[\ce{Cr(CO)6}]$ the 6 valence electrons of Cr plus 12 σ electrons from the 6 CO ligands make 18, exactly filling the 6 σ bonding orbitals and the 3 bonding $t_{2\mathrm{g}}$ orbitals, while the $e_{\mathrm{g}}^*$ and other antibonding orbitals are all empty and the HOMO–LUMO gap is large. This is the molecular orbital explanation of the 18-electron rule.

5. Set $B = 0$ in the $\mathrm{d}^2$ $^3T_{1\mathrm{g}}$ secular determinant and verify that the eigenvalues are the energies of the strong-field configurations $t_{2\mathrm{g}}^2$ and $t_{2\mathrm{g}}^1e_{\mathrm{g}}^1$; set $Dq = 0$ and verify that the free-ion terms are recovered.

   **Answer** $B = 0$: $\begin{vmatrix} -6Dq - E & 4Dq \\ 4Dq & -E \end{vmatrix} = E^2 + 6DqE - 16Dq^2 = 0$, so $E = -8Dq$ or $2Dq$, exactly $2 \times (-4Dq)$ and $-4Dq + 6Dq$. $Dq = 0$: the matrix is the diagonal $\operatorname{diag}(-8B, 7B)$, the energies of $^3\mathrm{F}$ and $^3\mathrm{P}$.

6. For which octahedral $\mathrm{d}^n$ configurations is strong Jahn–Teller distortion expected? Why is the d–d absorption band of $[\ce{Cu(H2O)6}]^{2+}$ broad and asymmetric?

   **Answer** Those with uneven $e_{\mathrm{g}}$ occupation: high-spin $\mathrm{d}^4$ ($t_{2\mathrm{g}}^3e_{\mathrm{g}}^1$), low-spin $\mathrm{d}^7$ ($t_{2\mathrm{g}}^6e_{\mathrm{g}}^1$), and $\mathrm{d}^9$ ($t_{2\mathrm{g}}^6e_{\mathrm{g}}^3$). $[\ce{Cu(H2O)6}]^{2+}$ is $\mathrm{d}^9$ and undergoes elongation Jahn–Teller distortion; $e_{\mathrm{g}}$ and $t_{2\mathrm{g}}$ each split further, turning the single $e_{\mathrm{g}} \leftarrow t_{2\mathrm{g}}$ transition into several transitions of similar energy that overlap. Together with the dynamic switching of the distortion direction among the three axes, this makes the band broad and asymmetric.
