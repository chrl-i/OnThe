import numpy as np

Fab = np.array([11.7180039, -57.28065626, 44.63814924])     
Hinge = np.array([3.96661693, -17.63437238, 19.78712402])  
Fc = np.array([7.1778593, -25.78528597, -26.76735226])      

v1 = Fab - Hinge
v2 = Fc - Hinge

cos_theta = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
theta = np.degrees(np.arccos(cos_theta))

print("Fc–Fab angle:", theta)