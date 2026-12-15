"""Covalent labeling of the active-site serine of a serine hydrolase by a fluorophosphonate (R is the
rest of the probe: a linker to a biotin or an alkyne; Enz is the enzyme). The serine oxygen, made
nucleophilic by the histidine of the catalytic triad, attacks phosphorus; the pentacoordinate
intermediate expels fluoride, which is a good leaving group, and the stable phosphonate ester that is
formed cannot be hydrolyzed by the enzyme: the serine is blocked for good, as it is by the nerve-agent
and insecticide phosphorus esters the probe imitates."""

from wikichem import Scheme

s = Scheme()
y = 0.0
ser = s.molecule("*CO", at=(0.0, y), labels={0: "Enz"}, lone_pairs=[2])
fp = s.molecule("*P(=O)(F)OC", at=(4.2, y), labels={0: "R"}, lone_pairs=[2])
s.curly(ser.atom(2), fp.atom(1), bend=0.5)
s.curly(fp.bond(1, 2), fp.atom(2), bend=0.6)
s.text((0.0, y - 1.8), "active-site Ser")
s.text((4.2, y - 2.6), "fluorophosphonate")
s.arrow((6.8, y), (8.2, y))
inter = s.molecule("*P([O-])(F)(OC)OC*", at=(11.4, y), labels={0: "R", 8: "Enz"}, lone_pairs=[2])
s.curly(inter.atom(2), inter.bond(1, 2), bend=-0.6)
s.curly(inter.bond(1, 3), inter.atom(3), bend=0.6)
s.text((11.4, y - 2.8), "pentacoordinate intermediate")
s.arrow((14.4, y), (15.8, y), above=r"$-$F$^-$")
s.molecule("*P(=O)(OC)OC*", at=(19.0, y), labels={0: "R", 7: "Enz"})
s.text((19.0, y - 2.6), "phosphonylated Ser")
s.draw()
