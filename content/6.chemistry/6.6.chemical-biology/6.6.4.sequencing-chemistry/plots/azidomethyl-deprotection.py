"""Removal of the 3'-O-azidomethyl block of a reversible terminator with TCEP (R = the rest of the
nucleotide, drawn as the 3'-oxygen only). The phosphine attacks the terminal nitrogen of the azide
(Staudinger reaction) and N2 leaves, giving an iminophosphorane (aza-ylide). Water hydrolyzes the
P=N bond, which releases the phosphine oxide and a 3'-O-aminomethyl ether. This N,O-hemiaminal is
unstable: it collapses to the free 3'-OH and formaldimine, which hydrolyzes to formaldehyde and
ammonia. TCEP stands for tris(2-carboxyethyl)phosphine, abbreviated PR3 in the scheme."""

from wikichem import Scheme

s = Scheme()
y = 0.0
az = s.molecule("*OCN=[N+]=[N-]", at=(0.0, y), labels={0: "R"})
ph = s.molecule("*P(*)*", at=(3.6, y + 1.8), labels={0: "R", 2: "R", 3: "R"}, lone_pairs=[1])
s.curly(ph.atom(1), az.atom(5), bend=-0.5)
s.text((0.0, y - 1.9), "3$'$-O-azidomethyl")
s.text((3.6, y + 3.6), "TCEP (PR$_3$)")
s.arrow((5.0, y), (6.4, y), above=r"$-$N$_2$")
im = s.molecule("*OCN=P(*)(*)*", at=(9.6, y), labels={0: "R", 5: "R", 6: "R", 7: "R"})
s.text((9.6, y - 1.9), "iminophosphorane")
s.arrow((12.2, y), (13.8, y), above=r"H$_2$O", below=r"$-$O=PR$_3$")
am = s.molecule("*OCN", at=(16.4, y), labels={0: "R"})
s.text((16.4, y - 1.9), "3$'$-O-aminomethyl")
y2 = -5.4
s.arrow((0.0, y2), (1.6, y2), above="collapse")
s.text((3.6, y2), "R$-$OH")
s.text((3.6, y2 - 1.2), "free 3$'$-OH")
s.plus((5.4, y2))
s.text((7.2, y2), r"CH$_2$=NH")
s.text((7.2, y2 - 1.2), "formaldimine")
s.arrow((9.0, y2), (10.6, y2), above=r"H$_2$O")
s.text((13.2, y2), r"CH$_2$O + NH$_3$")
s.draw()
