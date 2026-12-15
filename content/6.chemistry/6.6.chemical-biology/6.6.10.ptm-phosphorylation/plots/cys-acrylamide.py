"""Michael addition of a cysteine thiolate to an acrylamide warhead, the bond-forming step of a
covalent kinase inhibitor, drawn with methanethiolate and N-methylacrylamide. The thiolate lone
pair attacks the beta carbon (the terminal CH2), the C=C pi bond moves to the alpha carbon, and the
C=O pi bond takes up the negative charge, giving an enolate (amide enolate). Protonation of the
alpha carbon, by solvent or a nearby general acid, gives the stable thioether."""

from wikichem import Scheme

s = Scheme()
y = 0.0
thiol = s.molecule("C[S-]", at=(0.0, y), lone_pairs=[1])
acr = s.molecule("C=CC(=O)NC", at=(4.2, y + 0.3), rotate=0, lone_pairs=[3])
s.text((0.0, y - 1.9), "cysteine thiolate")
s.text((4.2, y - 1.9), "acrylamide warhead")
s.curly(thiol.atom(1), acr.atom(0), bend=0.35)
s.curly(acr.bond(0, 1), acr.bond(1, 2), bend=0.6)
s.curly(acr.bond(2, 3), acr.atom(3), bend=0.7)
s.arrow((7.0, y), (8.6, y), above="Michael addition")
s.molecule("CSCC=C([O-])NC", at=(11.0, y + 0.2))
s.text((11.0, y - 1.9), "amide enolate")
s.arrow((13.9, y), (15.5, y), above=r"H$^+$")
s.molecule("CSCCC(=O)NC", at=(17.9, y + 0.2))
s.text((17.9, y - 1.9), "thioether (irreversible)")
s.draw()
