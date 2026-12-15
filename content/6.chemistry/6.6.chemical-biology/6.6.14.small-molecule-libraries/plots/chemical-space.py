"""Chemical space as a principal-component map of ten computed descriptors (molecular weight, cLogP, TPSA,
hydrogen-bond donors and acceptors, rotatable bonds, fraction of sp3 carbons, stereocenters, rings and
aromatic rings). Three small illustrative sets: eleven marketed drugs, eleven natural products, and a
36-member amide library enumerated here from six acids and six amines (the kind of product a first-generation
combinatorial library gives). The point is the shape of the occupied regions, not the exact coordinates."""

import itertools

import matplotlib.pyplot as plt
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors, Crippen, rdMolDescriptors

drugs = {
    "imatinib": "Cc1ccc(NC(=O)c2ccc(CN3CCN(C)CC3)cc2)cc1Nc1nccc(-c2cccnc2)n1",
    "gefitinib": "COc1cc2ncnc(Nc3ccc(F)c(Cl)c3)c2cc1OCCCN1CCOCC1",
    "sildenafil": "CCCc1nn(C)c2c1nc([nH]c2=O)-c1cc(ccc1OCC)S(=O)(=O)N1CCN(C)CC1",
    "celecoxib": "Cc1ccc(cc1)-c1cc(nn1-c1ccc(cc1)S(N)(=O)=O)C(F)(F)F",
    "diazepam": "CN1C(=O)CN=C(c2ccccc2)c2cc(Cl)ccc12",
    "ibuprofen": "CC(C)Cc1ccc(cc1)C(C)C(=O)O",
    "losartan": "CCCCc1nc(Cl)c(CO)n1Cc1ccc(cc1)-c1ccccc1-c1nnn[nH]1",
    "sitagliptin": "N[C@@H](CC(=O)N1CCn2c(C1)nnc2C(F)(F)F)Cc1cc(F)c(F)cc1F",
    "propranolol": "CC(C)NCC(O)COc1cccc2ccccc12",
    "metformin": "CN(C)C(=N)NC(N)=N",
    "atenolol": "CC(C)NCC(O)COc1ccc(CC(N)=O)cc1",
}
natural = {
    "morphine": "CN1CC[C@]23[C@@H]4[C@H]1Cc1ccc(O)c(O[C@H]2[C@@H](O)C=C4)c13",
    "quinine": "COc1ccc2nccc([C@@H](O)[C@H]3C[C@@H]4CCN3C[C@@H]4C=C)c2c1",
    "artemisinin": "C[C@@H]1CC[C@H]2[C@H](C)C(=O)O[C@@H]3O[C@@]4(C)CC[C@@H]1[C@]23OO4",
    "lovastatin": "CC[C@H](C)C(=O)O[C@H]1C[C@@H](C)C=C2C=C[C@H](C)[C@H](CC[C@@H]3C[C@@H](O)CC(=O)O3)[C@H]21",
    "penicillin G": "CC1(C)S[C@@H]2[C@H](NC(=O)Cc3ccccc3)C(=O)N2[C@H]1C(=O)O",
    "camptothecin": "CCC1(O)C(=O)OCc2c1cc1-c3nc4ccccc4cc3Cn1c2=O",
    "galanthamine": "COc1ccc2c3c1O[C@H]1C[C@@H](O)C=C[C@]31CCN(C)C2",
    "cholesterol": "C[C@H](CCCC(C)C)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC=C4[C@@]3(CC[C@@H](C4)O)C)C",
    "rapamycin": "C[C@@H]1CC[C@H]2C[C@@H](/C(=C/C=C/C=C/[C@H](C[C@H](C(=O)[C@@H]([C@@H](/C(=C/[C@H](C(=O)C[C@H](OC(=O)[C@@H]3CCCCN3C(=O)C(=O)[C@@]1(O2)O)[C@H](C)C[C@@H]4CC[C@H]([C@@H](C4)OC)O)C)/C)O)OC)C)C)/C)OC",
    "yohimbine": "COC(=O)[C@H]1[C@H](O)CC[C@H]2CN3CCc4c([nH]c5ccccc45)[C@@H]3C[C@H]12",
}

acids = ["OC(=O)c1ccccc1", "OC(=O)c1ccc(Cl)cc1", "OC(=O)c1cccnc1", "OC(=O)c1cccs1", "OC(=O)Cc1ccccc1", "OC(=O)c1ccc(OC)cc1"]
amines = ["Nc1ccccc1", "NCc1ccccc1", "Nc1ccc(F)cc1", "N1CCCCC1", "N1CCOCC1", "Nc1cccnc1"]
rxn = AllChem.ReactionFromSmarts("[C:1](=[O:2])[OH].[N;!$(N-C=O):3]>>[C:1](=[O:2])[N:3]")
lib = {}
for a, b in itertools.product(acids, amines):
    prods = rxn.RunReactants((Chem.MolFromSmiles(a), Chem.MolFromSmiles(b)))
    m = prods[0][0]
    Chem.SanitizeMol(m)
    lib[Chem.MolToSmiles(m)] = Chem.MolToSmiles(m)


def desc(m):
    return [
        Descriptors.MolWt(m), Crippen.MolLogP(m), rdMolDescriptors.CalcTPSA(m),
        rdMolDescriptors.CalcNumHBD(m), rdMolDescriptors.CalcNumHBA(m),
        rdMolDescriptors.CalcNumRotatableBonds(m), rdMolDescriptors.CalcFractionCSP3(m),
        len(Chem.FindMolChiralCenters(m, includeUnassigned=True)),
        rdMolDescriptors.CalcNumRings(m), rdMolDescriptors.CalcNumAromaticRings(m),
    ]


sets = [("Marketed drugs", drugs, "#2563eb", "o"), ("Natural products", natural, "#16a34a", "^"),
        ("Enumerated amide library", lib, "#dc2626", "s")]
rows, labels, meta = [], [], []
for name, d, col, mk in sets:
    for k, smi in d.items():
        m = Chem.MolFromSmiles(smi)
        assert m is not None, k
        rows.append(desc(m))
        labels.append(k)
        meta.append(name)
X = np.array(rows, dtype=float)
Z = (X - X.mean(0)) / X.std(0)
U, S, Vt = np.linalg.svd(Z, full_matrices=False)
pc = Z @ Vt[:2].T
var = S**2 / np.sum(S**2)

fig, ax = plt.subplots(figsize=(6.4, 4.6))
meta = np.array(meta)
for name, d, col, mk in sets:
    sel = meta == name
    ax.scatter(pc[sel, 0], pc[sel, 1], s=38, color=col, marker=mk, alpha=0.8, label=name, edgecolor="none")
for i, l in enumerate(labels):
    if l in ("rapamycin", "cholesterol", "artemisinin", "metformin", "morphine"):
        ax.annotate(l, pc[i], xytext=(4, 4), textcoords="offset points", fontsize=8)
ax.set_xlabel(f"PC1 ({var[0]*100:.0f} % of variance)")
ax.set_ylabel(f"PC2 ({var[1]*100:.0f} % of variance)")
ax.legend(fontsize=8, loc="best")
fig.tight_layout()
