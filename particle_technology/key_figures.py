import numpy as np


def Ohnesorge(nozze_diameter, surface_tension = 0.072, density = 1000, viscosity = 0.001):

    return viscosity / (surface_tension * density * nozze_diameter) ** 0.5


def Reynolds(v, diameter, fluid_density=1.2, air_viscosity=1.72e-5):
    return fluid_density * v * diameter / air_viscosity


def Weber(velocity, nozzel_diameter, density = 1000, surface_tension = 0.072):
    
    return velocity ** 2 * nozzel_diameter * density / surface_tension


def Knudsen(particle_diameter, free_mean_path=66e-9):

    return 2 * free_mean_path / particle_diameter