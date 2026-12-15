"""Cyclopropanation by an engineered heme protein. The iron porphyrin (Por, the heme cofactor, with the
axial protein ligand omitted) attacks the diazo carbon of ethyl diazoacetate (EDA) and N2 leaves, which gives
an iron carbene (Fe=CH-CO2Et). The carbene carbon is transferred to the C=C bond of styrene in one
concerted step with a three-membered transition state, giving ethyl 2-phenylcyclopropane-1-carboxylate and
regenerating the resting iron. The protein pocket around the heme decides which of the diastereomers and
enantiomers is formed."""

from wikichem import Scheme

s = Scheme()
y = 0.0
s.molecule("*[Fe]", at=(0.0, y), labels={0: "Por"})
s.plus((2.8, y))
s.molecule("[N-]=[N+]=CC(=O)OCC", at=(7.0, y), rotate=180)
s.text((0.0, y - 2.0), "heme iron", size=10)
s.text((7.0, y - 2.0), "ethyl diazoacetate", size=10)
s.arrow((10.4, y), (12.8, y), above=r"$-\ \mathrm{N_2}$")
s.molecule("*[Fe]=CC(=O)OCC", at=(16.4, y), labels={0: "Por"})
s.text((16.4, y - 2.0), "iron carbene", size=10)

y2 = -6.0
s.molecule("*[Fe]=CC(=O)OCC", at=(0.0, y2), labels={0: "Por"})
s.plus((4.4, y2))
s.molecule("C=Cc1ccccc1", at=(7.2, y2))
s.arrow((10.6, y2), (13.0, y2))
s.molecule("O=C(OCC)C1CC1c1ccccc1", at=(17.0, y2))
s.plus((21.2, y2))
s.molecule("*[Fe]", at=(23.6, y2), labels={0: "Por"})
s.text((7.2, y2 - 2.2), "styrene", size=10)
s.text((17.0, y2 - 2.8), "cyclopropane", size=10)
s.draw()
