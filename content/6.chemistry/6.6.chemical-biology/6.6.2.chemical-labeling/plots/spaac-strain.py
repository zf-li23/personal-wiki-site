"""Strain-promoted azide-alkyne cycloaddition: the bent, strained alkyne of a cyclooctyne reacts
with an azide without a catalyst, and the strain is released in the triazole. DBCO is shown as
a typical dibenzocyclooctyne."""

from wikichem import Scheme

s = Scheme()
s.molecule("C1c2ccccc2C#Cc2ccccc2N1C(C)=O", at=(0, 0))
s.text((0, -3.0), "DBCO (strained alkyne)", size=10)
s.plus((4.3, 0))
s.molecule("*N=[N+]=[N-]", at=(6.7, 0), labels={0: "R"})
s.arrow((9.0, 0), (11.6, 0), above="no catalyst", below="strain release")
s.molecule("C1c2ccccc2-c2nnn(*)c2-c2ccccc2N1C(C)=O", at=(15.4, 0), labels={11: "R"})
s.text((15.4, -4.3), "triazole (regioisomers)", size=10)
s.draw()
