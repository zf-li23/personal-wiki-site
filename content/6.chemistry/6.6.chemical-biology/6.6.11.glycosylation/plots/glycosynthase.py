"""A glycosynthase reaction, drawn on tetrahydropyran-2-yl fluoride as the simplest model of a
glycosyl fluoride. In the mutant retaining glycosidase the catalytic nucleophile (Glu to Ala or Ser)
is gone, so the enzyme cannot form the glycosyl-enzyme intermediate; the glycosyl fluoride, which has
the anomeric configuration the glycosidase normally produces, is attacked directly by the acceptor
hydroxyl group in an SN2 reaction with inversion at C1, while the remaining carboxylate (the acid/base
residue) removes the proton from the acceptor. Fluoride leaves. The product glycoside has the
configuration of the natural substrate and cannot be hydrolyzed, because the nucleophile that would
cleave it is missing."""

from wikichem import Scheme

s = Scheme()
y = 0.0
don = s.molecule("FC1CCCCO1", at=(0.0, y), rotate=-90, lone_pairs=[0])
acc = s.molecule("CO", at=(4.2, y - 0.2), rotate=0, lone_pairs=[1], show_h=[1])
base = s.molecule("CC(=O)[O-]", at=(6.4, y + 2.6), rotate=-120, lone_pairs=[1])
s.text((0.0, y - 2.2), "glycosyl fluoride")
s.text((4.4, y - 1.6), "acceptor R-OH")
s.text((6.6, y + 4.2), "Glu (acid/base)")
s.curly(base.atom(1), acc.h(1), bend=0.3)
s.curly(acc.bond(0, 1), acc.atom(1), bend=0.3)
s.curly(acc.atom(1), don.atom(1), bend=0.3)
s.curly(don.bond(0, 1), don.atom(0), bend=0.5)
s.arrow((9.0, y), (11.0, y), above="E358A", below=r"$-$F$^-$")
s.molecule("COC1CCCCO1", at=(13.2, y))
s.text((13.2, y - 2.2), "glycoside (not hydrolyzed)")
s.draw()
