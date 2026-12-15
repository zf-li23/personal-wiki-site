"""The acyl shift that links inteins and native chemical ligation. An amide N-acyl cysteine (left)
and the thioester (right) interconvert through the same five-membered cyclic tetrahedral
intermediate (centre). Protein splicing and the formation of the intein thioester run left to right
(N to S shift); the last step of native chemical ligation runs right to left (S to N shift)."""

from wikichem import Scheme

s = Scheme()
s.molecule("*C(=O)NC(CS)C(*)=O", at=(0, 0), labels={0: "R", 8: "R'"})
s.arrow((3.4, 0), (5.2, 0), kind="equilibrium")
s.molecule("*C1(O)SCC(C(*)=O)N1", at=(8.2, 0), labels={0: "R", 7: "R'"})
s.arrow((11.2, 0), (13.0, 0), kind="equilibrium")
thio = s.molecule("*C(=O)SCC(N)C(*)=O", at=(16.2, 0), labels={0: "R", 8: "R'"}, lone_pairs=[6])
s.curly(thio.atom(6), thio.atom(1), bend=0.5)
s.curly(thio.bond(1, 2), thio.atom(2), bend=-0.6)
s.text((0, -3.4), "amide (N-acyl Cys)", size=10)
s.text((8.2, -3.4), "cyclic tetrahedral intermediate", size=10)
s.text((16.2, -3.4), "thioester", size=10)
s.text((4.3, 2.3), "intein: N to S", size=10)
s.text((12.1, 2.3), "NCL: S to N", size=10)
s.draw()
