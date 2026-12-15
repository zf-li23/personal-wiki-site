"""Activation of the C-terminal carboxylate of ubiquitin by E1, drawn with acetate for the Gly76
carboxylate and a phosphate group for ATP (Ad is adenosine, PP the beta and gamma phosphates). Top:
the carboxylate attacks the alpha phosphorus of ATP and inorganic pyrophosphate leaves, giving the
mixed anhydride ubiquitin adenylate. Bottom: the thiolate of the E1 active-site Cys attacks the
adenylate carbonyl, AMP leaves, and the ubiquitin thioester forms. The thioester is an activated acyl
donor: it passes the ubiquitin on to E2 by transthioesterification and finally to a lysine amine."""

from wikichem import Scheme

s = Scheme()
y = 0.0
ac = s.molecule("CC(=O)[O-]", at=(-1.0, y), rotate=60, lone_pairs=[3])
atp = s.molecule("*OP(=O)([O-])O*", at=(4.6, y), labels={0: "Ad", 6: "PP"}, lone_pairs=[1])
s.text((-1.0, y - 2.2), "Gly76 carboxylate")
s.text((4.6, y - 2.2), "ATP (alpha phosphate)")
s.curly(ac.atom(3), atp.atom(2), bend=0.3)
s.curly(atp.bond(2, 5), atp.atom(5), bend=0.5)
s.arrow((7.8, y), (9.8, y), above=r"$-\ \mathrm{PP_i}$")
adn = s.molecule("CC(=O)OP(=O)([O-])O*", at=(12.8, y), labels={8: "Ad"})
s.text((12.8, y - 2.2), "ubiquitin adenylate")

y2 = -5.6
th = s.molecule("C[S-]", at=(-1.0, y2), lone_pairs=[1])
adn2 = s.molecule("CC(=O)OP(=O)([O-])O*", at=(4.0, y2), labels={8: "Ad"})
s.text((-1.0, y2 - 2.2), "E1 active-site Cys")
s.text((4.0, y2 - 2.2), "ubiquitin adenylate")
s.curly(th.atom(1), adn2.atom(1), bend=0.3)
s.curly(adn2.bond(1, 3), adn2.atom(3), bend=0.6)
s.arrow((7.8, y2), (9.8, y2), above=r"$-\ \mathrm{AMP}$")
s.molecule("CC(=O)SC", at=(12.8, y2))
s.text((12.8, y2 - 2.2), "E1~ubiquitin thioester")
s.draw()
