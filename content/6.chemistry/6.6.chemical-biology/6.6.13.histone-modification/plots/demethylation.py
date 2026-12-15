"""Two chemically different lysine demethylations, drawn on a tertiary amine (trimethylamine, the
simplest model of a dimethyl-lysine, with the lysine chain as the third methyl). Top: LSD1, a flavin
(FAD) amine oxidase. The amine lone pair is needed: it pushes while a hydride is transferred from the
N-CH3 group to FAD, giving an iminium ion that water hydrolyzes to the demethylated amine and
formaldehyde. Because a trimethyl-lysine has no lone pair, LSD1 stops at the dimethyl stage. Bottom:
JmjC enzymes, Fe(II) and 2-oxoglutarate dioxygenases. A ferryl species Fe(IV)=O abstracts a hydrogen
atom from the N-CH3 group, and the radical recombines with the iron-bound hydroxyl (oxygen rebound),
giving a hemiaminal that collapses to the amine and formaldehyde. No lone pair is required, so
trimethyl-lysine is a substrate."""

from wikichem import Scheme

s = Scheme()
y = 0.0
am = s.molecule("CN(C)C", at=(0.0, y), lone_pairs=[1], show_h=[0])
s.text((0.0, y - 2.2), "dimethyl-lysine (model)")
fad = (3.4, y + 1.6)
s.text(fad, "FAD")
s.curly(am.atom(1), am.bond(0, 1), bend=0.4)
h = am.h(0)
mid = (am.xy(0) + h.xy) / 2
s.curly(mid, fad, bend=-0.4)
s.arrow((4.6, y), (6.6, y), above=r"$-\mathrm{FADH^-}$")
s.molecule("C=[N+](C)C", at=(8.6, y))
s.text((8.6, y - 2.2), "iminium ion")
s.arrow((10.6, y), (12.6, y), above=r"H$_2$O")
s.molecule("CNC", at=(14.4, y))
s.plus((16.2, y))
s.molecule("C=O", at=(17.8, y), lone_pairs=[1])
s.text((16.0, y - 2.2), "demethylated amine + formaldehyde")

y2 = -6.4
am2 = s.molecule("CN(C)C", at=(0.0, y2))
s.text((0.0, y2 - 2.2), "trimethyl-lysine (model)")
s.arrow((1.9, y2), (4.1, y2), above=r"Fe(IV)=O", below="C$-$H hydroxylation")
s.molecule("OCN(C)C", at=(6.0, y2))
s.text((6.0, y2 - 2.2), "hemiaminal")
s.arrow((8.0, y2), (10.2, y2), above="collapse")
s.molecule("CNC", at=(12.0, y2))
s.plus((13.8, y2))
s.molecule("C=O", at=(15.4, y2), lone_pairs=[1])
s.draw()
