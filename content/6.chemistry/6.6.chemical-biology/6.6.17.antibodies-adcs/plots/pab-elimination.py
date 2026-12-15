"""Self-immolative release of an amine drug from a p-aminobenzyl carbamate (PABC) spacer, drawn with
methylamine standing for the drug. Once a protease has cleaved the anilide bond (here: the amide to the
dipeptide has become a free aniline), the nitrogen lone pair pushes electrons through the ring
(1,6-elimination), the benzylic C-O bond breaks, and the carbamate anion leaves as aza-p-quinone
methide is formed. The carbamate loses carbon dioxide to give the free amine, and water traps the
quinone methide. The spacer is a methylene unit that cannot be cut by the protease directly: the
protease only has to remove the amide, and the chemistry does the rest."""

from wikichem import Scheme

s = Scheme()
y = 0.0
a = s.molecule("Nc1ccc(COC(=O)NC)cc1", at=(2.0, y), lone_pairs=[0])
s.text((3.2, y - 3.0), "free aniline after\nprotease cleavage", size=10)
s.curly(a.atom(0), a.bond(0, 1), bend=0.4)
s.curly(a.bond(1, 2), a.bond(2, 3), bend=0.4)
s.curly(a.bond(3, 4), a.bond(4, 5), bend=0.4)
s.curly(a.bond(5, 6), a.atom(6), bend=0.5)
s.arrow((6.2, y), (8.4, y), above="1,6-elimination")
q = s.molecule("[NH2+]=C1C=CC(=C)C=C1", at=(10.4, y))
s.plus((13.2, y))
c = s.molecule("[O-]C(=O)NC", at=(15.6, y), lone_pairs=[0])
s.text((10.4, y - 3.0), "aza-p-quinone methide\n(trapped by water)", size=10)
s.text((15.6, y - 3.0), "carbamate", size=10)
s.arrow((17.8, y), (20.0, y), above=r"$-\ \mathrm{CO_2}$")
s.molecule("CN", at=(22.0, y))
s.text((22.0, y - 3.0), "drug amine", size=10)
s.draw()
