"""Photoisomerization of the retinylidene chromophore. Retinal is bound to a lysine of the opsin as a
protonated Schiff base (iminium). In animal rhodopsins, light converts 11-cis retinal into the all-trans
isomer (top to bottom), after which the chromophore is released and has to be regenerated; in microbial
rhodopsins such as channelrhodopsins the chromophore is all-trans in the dark and is isomerized
to the 13-cis form, from which it relaxes thermally, so that the protein can be reused."""

from wikichem import Scheme

s = Scheme()
cis = s.molecule("CC1=C(C(C)(C)CCC1)/C=C/C(C)=C/C=C\\C(C)=C\\C=[NH+]*", at=(0.0, 0.0), labels={21: "Lys"})
s.text((0.0, -3.4), "11-cis retinylidene (animal rhodopsin, dark)")
s.arrow((0.0, -4.6), (0.0, -6.6), above=r"$h\nu$", kind="forward")
trans = s.molecule("CC1=C(C(C)(C)CCC1)/C=C/C(C)=C/C=C/C(C)=C/C=[NH+]*", at=(0.0, -10.2), labels={21: "Lys"})
s.text((0.0, -13.6), "all-trans retinylidene")
s.draw()
