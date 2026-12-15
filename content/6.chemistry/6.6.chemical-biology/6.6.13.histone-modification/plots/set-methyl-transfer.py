"""Lysine methylation by a SET-domain methyltransferase, drawn with methylamine for the deprotonated
epsilon-amino group of the lysine and a model sulfonium for S-adenosylmethionine (Ado is the
5'-deoxyadenosyl group, R the amino acid part). The reaction is a single SN2 displacement: the amine
lone pair attacks the methyl carbon from the side opposite to sulfur, the C-S bond breaks, and the
methylated ammonium ion and S-adenosylhomocysteine form. The enzyme must hold the lysine in a narrow
channel with its amine deprotonated; the size of that channel limits how many methyl groups are added."""

from wikichem import Scheme

s = Scheme()
y = 0.0
lys = s.molecule("CN", at=(0.0, y), rotate=180, lone_pairs=[1])
sam = s.molecule("C[S+](C*)CC*", at=(4.6, y), labels={3: "Ado", 6: "R"}, lone_pairs=[1])
s.text((0.0, y - 2.0), "lysine amine")
s.text((4.6, y - 2.4), "S-adenosylmethionine")
s.curly(lys.atom(1), sam.atom(0), bend=0.35)
s.curly(sam.bond(0, 1), sam.atom(1), bend=0.5)
s.arrow((8.2, y), (10.2, y), above="SET domain")
s.molecule("C[NH2+]C", at=(12.0, y))
s.plus((14.2, y))
s.molecule("*CSCC*", at=(16.8, y), labels={0: "Ado", 5: "R"})
s.text((12.0, y - 2.0), "methyl-lysine")
s.text((16.8, y - 2.0), "S-adenosylhomocysteine")
s.draw()
