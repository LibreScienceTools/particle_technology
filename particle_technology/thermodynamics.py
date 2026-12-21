

def antoine_equation(temperature, A, B, C):
    '''
    Implementation of Antoine equation for calculating the vapour pressure.
    The function takes the three Antoine parameters A, B, and C. The result (return value) is not the vapour pressure. Depending on how the Antoine parameters were derive, this function return the decadic logarithm or natural logarithm.
    Take water as an example: For water, the vapour pressure is log10(p / bar) = A - (B / ( T + C )). Hence, raise the return value to the 10th power and multiply it by 10^5 to get the vapour pressure in Pa.
    In summary, it is up to the user to get the vapour pressure in SI units. This enables the function to be agnostic of the exact definition of the Antoine equation and its parameters.
    '''
    return A - B / (temperature + C) 