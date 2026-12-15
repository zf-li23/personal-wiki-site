"""Amine labeling with an NHS ester: the same activated ester is consumed by the amine of the
biomolecule (productive path, top) and by water (competing path, bottom). Both release
N-hydroxysuccinimide."""

from wikichem import Scheme

s = Scheme()
ester = s.molecule("*C(=O)ON1C(=O)CCC1=O", at=(0, 0), labels={0: "R"})
s.arrow((2.6, 0.5), (4.6, 2.0), above="")
s.arrow((2.6, -0.5), (4.6, -2.0), above="")
s.text((2.2, 2.35), r"$\mathrm{R'NH_2}$ (neutral amine)", size=10)
s.text((2.3, -2.55), r"$\mathrm{H_2O}$ / $\mathrm{OH^-}$", size=10)
s.molecule("*C(=O)NC", at=(7.0, 2.0), labels={0: "R", 4: "R'"})
s.plus((8.8, 2.0))
s.molecule("O=C1CCC(=O)N1O", at=(10.6, 2.0))
s.text((7.0, 3.5), "stable amide", size=10)
s.molecule("*C(=O)O", at=(7.0, -2.0), labels={0: "R"})
s.plus((8.6, -2.0))
s.molecule("O=C1CCC(=O)N1O", at=(10.4, -2.0))
s.text((7.0, -3.5), "carboxylic acid (dead reagent)", size=10)
s.draw()
