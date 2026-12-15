"""Macrocyclization chemistry of the RaPID system, drawn on model compounds: an N-chloroacetyl amide (the
chloroacetylated N-terminus of a peptide, N-methyl chloroacetamide here) and a thiolate (the side chain of a
downstream Cys, methanethiolate). The thiolate attacks the CH2Cl carbon in an SN2 reaction, chloride leaves,
and a thioether forms; in the peptide this closes a macrocycle between the N-terminus and the Cys side chain.
The reaction is spontaneous under translation conditions, needs no reagent and is not reversible."""

from wikichem import Scheme

s = Scheme()
y = 0.0
thiol = s.molecule("C[S-]", at=(0.0, y), lone_pairs=[1], rotate=180)
ca = s.molecule("ClCC(=O)NC", at=(5.4, y), lone_pairs=[0])
s.text((0.0, y - 1.8), "Cys thiolate")
s.text((5.4, y - 2.2), "N-chloroacetyl peptide")
s.curly(thiol.atom(1), ca.atom(1), bend=0.4)
s.curly(ca.bond(0, 1), ca.atom(0), bend=0.4)
s.arrow((8.8, y), (10.8, y), above=r"S$_\mathrm{N}$2")
s.molecule("CSCC(=O)NC", at=(13.2, y))
s.plus((15.6, y))
s.molecule("[Cl-]", at=(16.8, y), lone_pairs=True)
s.text((13.2, y - 2.2), "thioether (ring closure)")
s.draw()
