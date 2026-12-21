

def antoine_equation(temperature, A, B, C):
    '''
    Implementation of Antoine equation for calculating the vapour pressure.
    The function takes the three Antoine parameters A, B, and C. The result (return value) is not the vapour pressure. Depending on how the Antoine parameters were derive, this function return the decadic logarithm or natural logarithm.
    Take water as an example: For water, the vapour pressure is log10(p / bar) = A - (B / ( T + C )). Hence, raise the return value to the 10th power and multiply it by 10^5 to get the vapour pressure in Pa.
    In summary, it is up to the user to get the vapour pressure in SI units. This enables the function to be agnostic of the exact definition of the Antoine equation and its parameters.
    '''
    return A - B / (temperature + C) 

def diffusion_coefficient_in_air(temperature, A, B, C):
    '''
    Implementation for a empirical equation for calculation the diffusion coefficient in air.
    The implemented equation is: D_air = ( A + BT + CT^2 ) 1e-4 in m²/s.
    Coefficients A, B, and C are tabulated in Yaws, 2014, doi: 10.1016/B978-0-323-28658-9.00011-1
    '''
    return (A + B * temperature + C * temperature ** 2) * 1e-4