"""The fluorescence switch of a rhodamine (here the dimethylamino rhodamine with a 2-carboxyphenyl
group, as in tetramethylrhodamine). In the closed spirolactone the central carbon is sp3, the
xanthene chromophore is broken into two separate anilines and the dye is colorless, nonfluorescent
and neutral enough to cross membranes. In the open zwitterion the carboxylate has left, the carbon is
sp2 and the whole xanthene is conjugated (a push-pull iminium system) and the dye absorbs and emits
in the visible. Electron-withdrawing groups, silicon in place of the bridging oxygen, and polar or
acidic surroundings shift the equilibrium; binding to a protein or DNA that favors the open form
turns the dye on."""

from wikichem import Scheme

s = Scheme()
closed = s.molecule("CN(C)c1ccc2c(c1)Oc1cc(N(C)C)ccc1C21OC(=O)c2ccccc21", at=(0.0, 0.0))
s.arrow((6.2, 0.0), (8.6, 0.0), kind="equilibrium", above="polar medium,", below="target binding")
opened = s.molecule("CN(C)c1ccc2c(c1)oc1cc(=[N+](C)C)ccc1c2-c1ccccc1C(=O)[O-]", at=(15.0, 0.0))
s.text((0.0, -5.4), "closed spirolactone (dark)")
s.text((15.0, -5.4), "open zwitterion (fluorescent)")
s.draw()
