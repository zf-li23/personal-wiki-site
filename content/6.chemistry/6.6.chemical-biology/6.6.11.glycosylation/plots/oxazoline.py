"""Transglycosylation by an endo-beta-N-acetylglucosaminidase with a sugar oxazoline, drawn on a
tetrahydropyran model with a 2-acetamido group. During hydrolysis these enzymes use substrate-assisted
catalysis: the N-acetyl carbonyl oxygen attacks the anomeric carbon from the face opposite the leaving
group, giving a bicyclic oxazolinium ion. A pre-formed sugar oxazoline imitates this intermediate;
protonated by an active-site acid, it is opened at C1 by the hydroxyl group of the acceptor (the
GlcNAc residue of a glycoprotein), which adds from the face opposite the C2 nitrogen and so gives the
1,2-trans glycoside. In an engineered mutant that cannot hydrolyze the product, it accumulates."""

from wikichem import Scheme

s = Scheme()
y = 0.0
acc = s.molecule("CO", at=(0.0, y), rotate=180, lone_pairs=[1])
ox = s.molecule("CC1=[NH+]C2CCCOC2O1", at=(4.2, y), lone_pairs=[2])
s.text((0.0, y - 2.0), "acceptor R-OH")
s.text((4.2, y - 2.6), "oxazolinium ion")
s.curly(acc.atom(1), ox.atom(8), bend=0.3)
s.curly(ox.bond(8, 9), ox.bond(9, 1), bend=0.5)
s.curly(ox.bond(1, 2), ox.atom(2), bend=0.5)
s.arrow((7.6, y), (9.6, y), above="mutant", below=r"$-$H$^+$")
s.molecule("COC1OCCCC1NC(C)=O", at=(12.0, y))
s.text((12.0, y - 2.6), "N-acetamido glycoside")
s.draw()
