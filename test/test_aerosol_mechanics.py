import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve
import particle_technology.aerosol_mechanics as aerosol_mechanics
from particle_technology.thermodynamics import antoine_equation

target_tolerance = 0.05

def test_Cut_Off_Diameter():
    

    x_50 = aerosol_mechanics.Cut_Off_Diameter(nozzle_diameter=0.001,
                                       gas_velocity=21.26)

    print(f"Calculated x_50 = {x_50} m")
    print(f"Comparing result to result of ex. in Hinds, 1999,p. 127, which ist 1.26µm")
    x_50_target = 1.26e-6
    tol = abs(1 - x_50 / x_50_target)
    test_successful = (tol < target_tolerance)
    print(f"Deviation from result is {tol*100:.2f}. Test successful: {test_successful}.\n5% deviation is allowed")
    return test_successful


if __name__=="__main__":

    print("="*60)
    print("Testing Cut_Off_Diameter function...")
    
    print(f"Test of Cut_Off_Diameter successful: {test_Cut_Off_Diameter()}")
