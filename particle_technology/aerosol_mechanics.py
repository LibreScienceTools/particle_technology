import matplotlib.pyplot as plt
import numpy as np
import math

from scipy.interpolate import CubicSpline
from scipy import optimize
from scipy.optimize import curve_fit, fsolve

from . import key_figures

elementary_charge = 1.602176633e-19
air_viscosity = 1.72e-5
boltzmann = 1.38e-23
epsilon_0 = 8.85e-12
avogadro_constant = 6.023e23



#FUNCTION LIST
#A
#B
#C

def calculate_diameter_from_mobility(mobility, d0 = 14e-9, xtol=1e-12, disp=0):

    diameter = optimize.fmin(Z, d0, args=(mobility,), xtol = 1e-12, disp=0)[0]
    return diameter


def calculate_mobility_from_voltage(voltage, sheathflow, DMAType = "3085"):

    radius1 = get_radius1(DMAType)
    radius2 = get_radius2(DMAType)
    slitdistance = get_slitdistance(DMAType)

    return sheathflow/(2*math.pi*voltage*slitdistance)*math.log(radius2/radius1)
    

def calculate_mobility_from_voltage(voltage, sheathflow = 0.00025, DMA="3085"):
    
    if(DMA=="3085"):
        return sheathflow*math.log(1.905/0.937)/(2*math.pi*voltage*0.04987)
    else:
        return sheathflow*math.log(1.961/0.937)/(2*math.pi*voltage*0.44369)
    
def calculate_scantime_constant(minDiameter, maxDiameter, upscantime):

    return upscantime/math.log(maxDiameter/minDiameter)

def calculate_voltage_from_diameter(diameter, sheathflow = 0.00025, DMA="3085"):
    if(DMA=="3085"):
        return diameter*3*air_viscosity*sheathflow*math.log(1.905/0.937)/(2*elementary_charge*0.04987*cunningham_correction(diameter))
    elif(DMA=="3081"):
        return diameter*3*air_viscosity*sheathflow*math.log(1.961/0.937)/(2*elementary_charge*0.44369*cunningham_correction(diameter))
    else:
        return

def calculate_voltage_from_time(measurementTime,
                    minVoltage = 16,
                    maxVoltage = 10000,
                    upscantime=120,
                    DMA="3085"):
    
        if(DMA=="3085"):
            deathtime = 0.34
            residencetime = 0.05
        else:
            deathtime = 1.7
            residencetime = 0.1
    
        
        nom = (measurementTime-deathtime-residencetime)
        denom = (upscantime-deathtime-residencetime)
       
        voltage = minVoltage*(maxVoltage/minVoltage)**(nom/denom)
     
        return voltage    


def charge_fraction(diameter):
    a = [-2.3484, 0.6044, 0.4800, 0.0013, -0.1553, 0.0320]
    exponents = [(a[i] * np.log10(diameter/1e-9) ** i) for i in range(0, len(a))]
    expo_array = np.array(exponents)

    exponents = sum(expo_array)
    f_final = 10 ** exponents  
    return f_final

def cunningham_correction(diameter, meanfreepath = 66*10**(-9)):
           
        return (1 + (meanfreepath/diameter)*(2.514+0.8*np.exp(-0.55*diameter/meanfreepath)))
     


def charge_equilibrium_rate( bipolar_ion_mobility, bipolar_ion_concentration, t):

    '''Equation for calculation the rate iof of an aerosol to reach Boltzmann equlibrium equation.'''

    return np.exp( - elementary_charge * bipolar_ion_concentration * bipolar_ion_mobility * t / epsilon_0 )



def calculate_lowerBorder_mobility_from_voltage(voltage, aerosolflow, sheathflow, DMAType = "3085"):

    radius1 = get_radius1(DMAType)
    radius2 = get_radius2(DMAType)
    slitdistance = get_slitdistance(DMAType)

    return (1-aerosolflow/sheathflow)*sheathflow/(2*math.pi*voltage*slitdistance)*math.log(radius2/radius1)

def calculate_upperBorder_mobility_from_voltage(voltage, aerosolflow, sheathflow, DMAType = "3085"):

    radius1 = get_radius1(DMAType)
    radius2 = get_radius2(DMAType)
    slitdistance = get_slitdistance(DMAType)

    return (1+aerosolflow/sheathflow)*sheathflow/(2*math.pi*voltage*slitdistance)*math.log(radius2/radius1)


def Cut_Off_Diameter(nozzle_diameter, 
                     gas_velocity,
                     gas_viscosity=18.1e-6,
                     particle_density=1000):
    '''
    Calculated the cut-off particle diameter (x_50) for impactors with circular nozzles meeting the design criteria.
    The impactor has to meet Re=300...5000 and distance from nozzle exit to collection plate between 1 and 5.
    
    For round nozzles and impactors meeting the above stated design criteria, the Stk_50=0.24.
    
    Usually, the particle density is assumed to be 1000 kg/m³; hence, x_50 is the aerodynamic diameter.
    
    The equation is based on equation 5.24 in Hinds, 1999 (ISBN: 0-471-19410-7)
    
    All arguments must be passed in SI units!
    '''

    Stk_50 = 0.24
    nominator = 9 * gas_viscosity * nozzle_diameter * Stk_50
    denominator = particle_density * gas_velocity

    C_C_x_50 = (nominator / denominator) ** 0.5

    # Use interpolation to get x_50
    x_interp = np.logspace(-9,-5, 1000)
    slip_correction = cunningham_correction(x_interp)
    y_interp = x_interp * slip_correction ** 0.5

    x_50 = CubicSpline(y_interp, x_interp)(C_C_x_50)

    return x_50

#D

def deposition_parameter_diffusion(diameter,
                            length = 13.97,
                            temperature=298,
                            viscosity=17.2*10**(-6),
                            volumetricFlow=0.000025):


    boltzmannconstant = 1.38064852*10**(-23)
    factor = boltzmannconstant*temperature*length/(3*math.pi*viscosity*volumetricFlow)
    cunningham = 1 + (66*10**(-9)/diameter)*(2.34+1.05*np.exp(-0.39*diameter/66*10**(-9)))
        
    return factor*cunningham/diameter


def deposition_parameter_kappa(particle_diameter, 
            tube_length,
            particle_charge,
            tube_radius,
            gas_velocity,
            gas_viscosity=18.1e-6):
    
    '''Function for calculating the dimensionless parameter for deposition of charged particles in a duct (circular or rectengular)
    pass all arguments in SI units! 
    free mean path of 66nm is assumed
    '''

    nominator = cunningham_correction(particle_diameter) * tube_length * particle_charge ** 2
    denominator = 48 * np.pi ** 2 * epsilon_0 * gas_viscosity * particle_diameter * tube_radius **3 * gas_velocity 
    
    return nominator / denominator


def drag_force_stokes(particle_diameter, fluid_velocity, particle_velocity, fluid_viscosity=1.72e-5):
    
    return -3 * np.pi * fluid_viscosity * particle_diameter * (particle_velocity - fluid_velocity)/ cunningham_correction(particle_diameter) 


#E


def electrical_mobility_from_diameter(diameter, air_viscosity=air_viscosity, number_of_charges=1):
    

    return number_of_charges * elementary_charge *cunningham_correction(diameter) / (3 * np.pi * air_viscosity * diameter)


def evaporation_dx(molecularMass, vapourpressure, kelvineffect, density, temperature, dt):

    '''Free molecular evaporation giving the change of diameter for time step dt'''

    nom = 2 * molecularMass * vapourpressure * kelvineffect
    denom = density * (2 * np.pi * molecularMass * 1.38064852e-23 * temperature) ** (1/2)
    

    return -nom/denom*dt

def evaporation_rate_droplet_diffusion_dxdt(x_droplet, T_droplet, p_droplet, p_ambient, T_ambient, D_v, M, rho_droplet):
    '''
    Implementation of the diffusion limited droplet evaporation. Fuchs correction must be applied externally if necessary.
    The implemented function is dx/dt = 4 * D_v * M / R * rho_droplet * d_droplet * (p_ambient / T_ambient - p_droplet / T_droplet).
    '''    

    fac = 4 * D_v * M / (rho_droplet * 8.314)
    
    return fac / x_droplet * (p_ambient / T_ambient - p_droplet / T_droplet)

def evaporation_rate_droplet_diffusion_dndt(x_droplet, T_droplet, p_droplet, p_ambient, T_ambient, D_v):
    '''
    Implementation of the diffusion limited droplet evaporation. Fuchs correction must be applied externally if necessary.
    The implemented function is dn/dt = 2 * pi * d_d * D_v / k * (p_ambient / T_ambient - p_droplet / T_droplet). Unit is #/s.
    '''    

    fac = 2 * np.pi * D_v / boltzmann  

        
    return fac * x_droplet * (p_ambient / T_ambient - p_droplet / T_droplet)



def evaporation_rate_fm_dxdt(temperature, p_droplet, p_ambient, molar_mass, density, condensation_coefficient=1.0):

    '''
    Evaporation rate of the droplet diameter in the free molecular regime; Hence, the unit of the return value is m/s.
    '''
    nominator = 2 * molar_mass * condensation_coefficient * ( p_ambient - p_droplet )
    denominator = density * avogadro_constant * ( 2 * np.pi * molar_mass * temperature / avogadro_constant * boltzmann )**0.5
    return nominator / denominator


def evaporation_fm_dndt(temperature, p_d, p_ambient, droplet_diameter, molecular_mass, condensation_coefficient=1.0):

    '''Evaporation rate of the droplet diameter in the free molecular regime; Hence, the unit of the return value is #/s'''

    nominator = np.pi * droplet_diameter ** 2 * condensation_coefficient * (p_ambient - p_d)
    denominator = ( 2 * np.pi * molecular_mass * boltzmann * temperature) ** 0.5

    return nominator / denominator

#F

def fuchs_correction_diffusion(diameter, lambda_air = 66e-9):
    
    return ( 2 * lambda_air + diameter) / ( diameter + 5.33 * (lambda_air ** 2/ diameter) + 3.42 * lambda_air)   


def fuchs_sutugin_correction_free_molecular(diameter, freemeanpath = 66e-9):
    
    '''
    This function implemention the Fuchs-Sutugin correction for droplet evaporation in the free molecular evaporation. This equation assumes the condensation coefficient to be unity.
    The implemented function is 1.333 * Kn * ( 1 + Kn ) / ( 1 + 1.71 * Kn + 1.33 * Kn ** 2 ).
    The function can be found in Qu, Davis, 2001, J. Aerosol Sci., doi: 10.1016/S0021-8502(00)00112-9.
    '''
    knudsen_number = 2 * freemeanpath / diameter
    return (1.333 * knudsen_number * (1 + knudsen_number)) / (1 + 1.71 * knudsen_number + 1.33 * knudsen_number ** 2)

#G

def get_slitdistance(DMAType):
    
    if(DMAType == "3085"):
        slitdistance = 0.04987
    else:
        slitdistance = 0.44369

    return slitdistance

def get_radius1(DMAType):
    
    if(DMAType == "3085"):
        radius1 = 0.00937
    else:
        radius1 = 0.00937
    return radius1

def get_radius2(DMAType):

    if(DMAType == "3085"):
        radius2 = 0.01905
    else:
        radius2 = 0.01961
    return radius2



def get_timeacrossDMA(DMAType, sheathflow):

       
    if(DMAType == "3085"):
        radius1 = 0.00937
        radius2 = 0.01905
        slitdistance = 0.04987
    else:
        radius1 = 0.00937
        radius2 = 0.01961
        slitdistance = 0.44369

    timeacrossDMA = (radius2-radius1)**2*np.pi*slitdistance/sheathflow #t_tf
    return timeacrossDMA


#I
#J    
#K

def kelvin_effect(temperature, diameter, surfaceTension, molarMass, density):
    return np.exp(4*surfaceTension*molarMass/(density*8.314*temperature*diameter))

#L
#M
#N

#O


#P
    
def penetration_diffusion(diameter,
                            length = 13.97,
                            temperature=298,
                            viscosity=17.2*10**(-6),
                            volumetricFlow=0.000025):


    boltzmannconstant = 1.38064852*10**(-23)
    factor = boltzmannconstant*temperature*length/(3*math.pi*viscosity*volumetricFlow)
    cunningham = 1 + (66*10**(-9)/diameter)*(2.34+1.05*np.exp(-0.39*diameter/66*10**(-9)))
    dispParameter = factor*cunningham/diameter

    if(dispParameter < 0.009):
        return 1-5.5*dispParameter**(2/3)+3.77*dispParameter
    else:
        return 0.819*math.exp(-11.5*dispParameter)+0.0975*math.exp(-70.1*dispParameter)
 

def penetration_space_charge(particle_concentration, tube_radius, kappa):
    '''
    Calculates the penetration of charged particles which will deposit due to space charge.
    particle_concentration: number particle concentration in #/m³
    tube_radius: Radius of a circular tube in m
    kappa: Dimensionless deposition parameter for charged particles in tubes. Use the kappa function of this module.
    '''

    return 1 - (particle_concentration * tube_radius ** 3 * 4 * kappa) / (1 + particle_concentration * tube_radius ** 3 * 4 * kappa)

def penetration_image_charge(kappa):
    '''
    Calculates the penetration of charged particles which will deposit due to image charge.
    kappa: Dimensionless deposition parameter for charged particles in tubes. Use the kappa function of this module.
    '''

    return 1 - (1-np.exp(-(4 * kappa**0.5 )** (1/(1.74)) ) ) ** (1.74)

#Q

#R

def rayleigh_limit(diameter, gamma = 0.072):
    return np.pi * ( 8 * gamma * 8.85e-12 * diameter ** 3) **0.5



#S


def solve_temperature_depression(                                
                                diffusion_coefficient,
                                molar_mass,
                                enthalpy_of_vaporization,
                                heat_conductivity,
                                p_ambient,
                                T_ambient,
                                droplet_size,
                                surface_tension,
                                density,
                                A=5.40221,
                                B=1838.675,
                                C=-31.737,
                                T_initial_guess = 290):
    def func(T):
            
            return T - T_ambient - temperature_depression(T,
                                                        vapour_pressure(T, A, B, C),
                                                        p_ambient,
                                                        T_ambient,
                                                        diffusion_coefficient,
                                                        molar_mass,
                                                        enthalpy_of_vaporization,
                                                        heat_conductivity = heat_conductivity,
                                                        droplet_size=droplet_size,
                                                        surfaceTension=surface_tension,
                                                        density=density
                                                        )

    T_initial_guess = 290
    T_droplet = fsolve(func, T_initial_guess)[0]
    return T_droplet


#T
def temperature_depression(T_droplet,
                           p_droplet,
                           p_ambient,
                           T_ambient,
                           diffusion_coefficient,
                           molar_mass,
                           enthalpy_of_vaporization,
                           heat_conductivity):
    
    fac = (diffusion_coefficient * molar_mass / ( heat_conductivity * 8.314) )
    
    return fac * enthalpy_of_vaporization * (p_droplet / T_droplet - p_ambient / T_ambient)

#U

#V

def vapour_pressure(T, A, B, C):
    return 10 ** (A - B / (T + C))* 1e5


#W



#X
#Y

#Z

def main():

    print("Aerosol script testing:")

    print("Tesing slip correction:")
    print("Cunningham correction for 1 µm particle is 1.15.")
    cunHam = cunningham_correction(1e-6)
    print(f"Calculated Cunningham correction for 1µm is {cunHam}")
    print("="*80)
    print(f"Testing drage for Stokes region based on example found in Hinds(1999) p. 48...")
    xp = 2.5e-6 #m
    air_viscosity = 1.81e-5 #Pas
    settling_velocity = 9.8e-4 #m/s
    F_d_stokes = drag_force_stokes(xp, 0, particle_velocity=settling_velocity, fluid_viscosity=air_viscosity)
    F_d_stokes_Hinds = -4.18e-13 #N
    deviation = (1-F_d_stokes/F_d_stokes_Hinds)*100
    
    print(f"Drag force on particle with...")
    print(f"Particle diameter\t\t\t=\t{xp*1e6:.2f}\tµm")
    print(f"Cunningham correction:\t\t\t=\t{cunningham_correction(xp):.2f}\t-")
    print(f"Air viscosity\t\t\t\t=\t{air_viscosity*1e6:.2f}\tµPas")
    print(f"(relative) settling velocity\t\t=\t{settling_velocity*1e3:.2f}\tmm/s")
    print(f"Drag force\t\t\t\t=\t{F_d_stokes*1e12:.2f}\tpN")
    print(f"Drag force (Hinds,1999)\t\t\t=\t{F_d_stokes_Hinds*1e12:.2f}\tpN")
    print(f"Deviation\t\t\t\t=\t{deviation:.2f}\t%")    
    print("="*80)
    
    print(f"Ohnesorge number {Ohnesorge(3e-3)}")
    
    print("penetration",penetration_diffusion(10e-9, 1, 273, 17.2e-6, 1.0/60000))
    q = rayleigh_limit(xp)
    kap = deposition_parameter_kappa(particle_diameter = xp, tube_length=1, particle_charge=q, tube_radius=0.001, gas_velocity=1/60000)
    print("penetration space charge:", penetration_space_charge(1e7, tube_radius=0.001, kappa=kap))
    print("penetration image charge:", penetration_image_charge(kappa=kap))


if __name__ =='__main__':
    print("Starting Testing:")
    main()