import MDAnalysis as mda
import numpy as np

u = mda.Universe("1IGT.pdb")

fab = u.select_atoms("chainID B and resid 1:230")
hinge = u.select_atoms("chainID B and resid 231:238")
fc = u.select_atoms("chainID B and resid 239:450")

print("Fab COM:", fab.center_of_mass())
print("Hinge COM:", hinge.center_of_mass())
print("Fc COM:", fc.center_of_mass())
