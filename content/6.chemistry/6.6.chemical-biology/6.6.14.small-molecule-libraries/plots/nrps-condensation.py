"""Peptide-bond formation by the condensation domain of a nonribosomal peptide synthetase, drawn on model
compounds. Both amino acid residues are held as thioesters (S-methyl here; on the enzyme, thioesters of the
phosphopantetheine arms of two neighboring carrier domains). The amine of the downstream aminoacyl thioester
(glycyl, left) attacks the thioester carbonyl of the upstream peptidyl thioester (N-acetylglycyl, right);
the tetrahedral intermediate collapses with loss of the upstream thiol, and the product is a dipeptidyl
thioester one residue longer, still on the downstream carrier. The upstream thioester is the activated acyl
donor, so no ATP is spent in this step (it was spent in the adenylation domains that loaded the carriers)."""

from wikichem import Scheme

s = Scheme()
y = 0.0
amine = s.molecule("NCC(=O)SC", at=(0.0, y), lone_pairs=[0])
donor = s.molecule("CC(=O)NCC(=O)SC", at=(6.0, y), lone_pairs=[4])
s.text((0.0, y - 2.2), "downstream\naminoacyl thioester")
s.text((6.0, y - 2.6), "upstream\npeptidyl thioester")
s.curly(amine.atom(0), donor.atom(5), bend=-0.5)
s.curly(donor.bond(5, 6), donor.atom(6), bend=0.4)
s.arrow((10.4, y), (12.2, y), above="addition")
s.molecule("CC(=O)NCC([O-])(SC)[NH2+]CC(=O)SC", at=(16.0, y))
s.text((16.0, y - 3.0), "tetrahedral intermediate")
s.arrow((20.4, y), (22.2, y), above=r"$-\mathrm{MeSH}$")
s.molecule("CC(=O)NCC(=O)NCC(=O)SC", at=(27.0, y))
s.text((27.0, y - 2.6), "dipeptidyl thioester")
s.draw()
