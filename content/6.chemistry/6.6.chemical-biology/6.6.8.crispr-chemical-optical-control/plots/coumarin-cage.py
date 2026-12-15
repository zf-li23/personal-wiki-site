"""Release of acetic acid from a 7-diethylaminocoumarin-4-ylmethyl (DEACM) ester, a visible-light photocage.
The excited coumarin cleaves the benzylic C-O bond heterolytically (the donor amino group pushes electrons
through the ring into the carbonyl, so that the carbon becomes a stabilized cation) to give a contact ion pair
of the coumarinylmethyl cation and the carboxylate; water captures the cation. Unlike the o-nitrobenzyl cage,
no nitroso aldehyde is formed, and the coumarin by-product is fluorescent."""

from wikichem import Scheme

s = Scheme()
y = 0.0
a = s.molecule("CCN(CC)c1ccc2c(COC(C)=O)cc(=O)oc2c1", at=(0.0, y))
s.curly(a.bond(10, 11), a.atom(11), bend=0.5)
s.text((0.0, y - 4.2), "DEACM acetate")
s.arrow((3.6, y), (6.0, y), above=r"$h\nu$", below="heterolysis")
c = s.molecule("CCN(CC)c1ccc2c([CH2+])cc(=O)oc2c1", at=(10.2, y))
s.plus((13.4, y + 0.6))
s.molecule("CC(=O)[O-]", at=(15.2, y + 0.6), lone_pairs=True)
s.text((11.6, y - 4.2), "contact ion pair")
y2 = -7.8
s.arrow((0.4, y2), (2.4, y2), above=r"H$_2$O")
s.molecule("CCN(CC)c1ccc2c(CO)cc(=O)oc2c1", at=(6.2, y2))
s.text((6.2, y2 - 3.6), "4-hydroxymethylcoumarin")
s.plus((9.6, y2))
s.molecule("CC(=O)O", at=(11.4, y2))
s.text((11.4, y2 - 2.0), "acetic acid")
s.draw()
