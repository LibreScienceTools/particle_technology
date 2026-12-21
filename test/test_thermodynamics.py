import numpy as np
import particle_technology.thermodynamics as thermodynamics
import matplotlib.pyplot as plt
import test_util
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

def test_antoine_equation():

    # Data set for validation from Stull, 1947, doi: https://doi.org/10.1021/ie50448a022
    temperature_Stull_water = np.array([-17.3, 1.2, 11.3, 22.2, 34.1, 41.6, 51.6, 66.5,83.0,100.0]) + 273 #in K
    bar_per_mmHg = 0.00133322

    vapour_pressure_Stull_water = np.array([1, 5, 10, 20,40,60,100, 200,400,760]) * bar_per_mmHg


    A=4.6543
    B=1435.264
    C=-64.848
    #antoine parameters from "https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=4&Type=ANTOINE&Plot=on" (Stull, 1947)
    
    vapour_pressure = thermodynamics.antoine_equation(temperature=temperature_Stull_water, A=A,B=B,C=C)
    
    vapour_pressure = 10 ** vapour_pressure  # vapour pressure in bar

    return test_util.r2_test(vapour_pressure_Stull_water, vapour_pressure)


def test_diffusion_coefficient_in_air():

    A = -0.29890 
    B = 1.6253e-3
    C = 7.500e-7

    temperature = np.array([200, 298, 1500])

    D_air_Yawls = np.array([0.0562, 0.2523, 3.8265]) * 1e-4

    D_air = thermodynamics.diffusion_coefficient_in_air(temperature, A,B,C)

    plt.plot(temperature, D_air_Yawls *1e4)
    plt.plot(temperature, D_air*1e4)
    plt.show()
    return test_util.r2_test(D_air_Yawls, D_air)


if __name__=="__main__":

    logger.info("Testing Antoine equation...")
    logger.info(f"Test successful = {test_antoine_equation()}")

    logger.info("Testing Diffusion coefficient...")
    logger.info(f"Test successful = {test_diffusion_coefficient_in_air()}")