"""Covalent catalysis of cytosine C5 methylation by a DNA methyltransferase, and why 5-azacytosine traps it.
Top (cytosine): a cysteine thiolate of the enzyme (CH3S- here) adds to C6 in a conjugate addition; the
resulting enolate-like C5 attacks the methyl group of S-adenosylmethionine (the sulfonium CH3-S+ is
drawn as trimethylsulfonium); a base removes H5 and the C6-S bond breaks (E1cB elimination), releasing
5-methylcytosine and the free enzyme. Bottom (5-azacytosine): the ring nitrogen at position 5 is methylated
in the same way, but it carries no hydrogen, so the elimination cannot take place and the enzyme stays
bound to the DNA. R is the deoxyribose of DNA."""

from wikichem import Scheme

s = Scheme()
y = 0.0
# cytosine: 0 R, 1 N1, 2 C6, 3 C5, 4 C4, 5 NH2, 6 N3, 7 C2, 8 O
c = s.molecule("*N1C=CC(N)=NC1=O", at=(0.0, y), labels={0: "R"})
th = s.molecule("C[S-]", at=(-1.9, y + 2.9), lone_pairs=[1])
s.curly(th.atom(1), c.atom(2), bend=0.4)
s.curly(c.bond(2, 3), c.bond(3, 4), bend=0.4)
s.text((0.0, y - 3.2), "cytosine")
s.arrow((2.4, y), (3.8, y), above="Cys-S$^-$")
d = s.molecule("*N1C(SC)[CH-]C(N)=NC1=O", at=(6.4, y), labels={0: "R"}, lone_pairs=[5])
s.text((6.4, y + 3.6), "C5 carbanion (enolate-like)")
x5, y5 = d.xy(5)
sam = s.molecule("C[S+](C)C", at=(x5 + 0.4, y5 - 3.4))
s.text((x5 + 0.4, y5 - 5.9), "SAM (model)")
s.curly(d.atom(5), sam.atom(0), bend=0.5)
s.curly(sam.bond(0, 1), sam.atom(1), bend=0.5)
s.arrow((8.8, y), (10.2, y))
m = s.molecule("*N1C(SC)C(C)C(N)=NC1=O", at=(13.2, y), labels={0: "R"})
s.text((13.2, y - 3.4), "5-methyl-5,6-dihydro adduct")
s.arrow((16.0, y), (17.4, y), above="base", below=r"$-$H$^+$")
s.molecule("*N1C=C(C)C(N)=NC1=O", at=(20.0, y), labels={0: "R"})
s.text((20.0, y - 3.2), "5-methylcytosine")
s.plus((22.7, y))
s.molecule("C[S-]", at=(24.2, y), lone_pairs=True)
y2 = -12.0
az = s.molecule("*N1C(SC)N(C)C(N)=NC1=O", at=(13.2, y2), labels={0: "R"})
s.text((13.2, y2 - 3.2), "N5-methyl adduct of 5-azacytosine")
s.arrow((16.0, y2), (17.6, y2), above="no H on N5", below="elimination blocked")
s.text((22.0, y2), "enzyme trapped on DNA")
s.draw()
