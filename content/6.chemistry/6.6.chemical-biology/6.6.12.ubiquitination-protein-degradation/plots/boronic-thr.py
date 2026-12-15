"""Reversible covalent inhibition of the proteasome by a boronic acid, drawn with methanol for the
side-chain hydroxyl group of the N-terminal Thr1, methylamine for its free amino group and methylboronic
acid for the inhibitor. Boron has an empty p orbital; the Thr1 oxygen, activated by the amine acting as
a base, adds to boron, and the adduct is a tetrahedral anionic boronate that mimics the tetrahedral
intermediate of peptide-bond hydrolysis. The adduct is stable but can dissociate again."""

from wikichem import Scheme

s = Scheme()
y = 0.0
thr = s.molecule("CO", at=(0.0, y), rotate=180, lone_pairs=[1], show_h=[1])
amine = s.molecule("CN", at=(-0.2, y + 2.8), rotate=-90, lone_pairs=[1])
bor = s.molecule("CB(O)O", at=(4.4, y), lone_pairs=[2, 3])
s.orbital(bor.atom(1), angle=90)
s.text((0.0, y - 2.0), "Thr1 hydroxyl")
s.text((-0.2, y + 4.6), "Thr1 amine (base)")
s.text((4.4, y - 2.0), "boronic acid warhead")
s.curly(amine.atom(1), thr.h(1), bend=-0.3)
s.curly(thr.bond(0, 1), thr.atom(1), bend=0.3)
s.curly(thr.atom(1), bor.atom(1), bend=-0.3)
s.arrow((7.4, y), (9.4, y), kind="equilibrium")
s.molecule("C[B-](O)(O)OC", at=(12.0, y), lone_pairs=[2, 3])
s.plus((14.8, y))
s.molecule("C[NH3+]", at=(16.4, y))
s.text((12.0, y - 2.2), "tetrahedral boronate adduct")
s.draw()
