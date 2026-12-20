# Documentation of the Aerosol Mechanics submodule

This module provides a comprehensive set of functions for aerosol particle mechanics calculations, including electrical mobility, particle deposition, evaporation, and impactor analysis.

## Constants

The module defines the following physical constants:
- `elementary_charge`: 1.602176633e-19 C
- `air_viscosity`: 1.72e-5 Pa·s
- `boltzmann`: 1.38e-23 J/K
- `epsilon_0`: 8.85e-12 F/m

---

## List of Functions

### Electrical Mobility and DMA Functions

| Function | Description |
|----------|-------------|
| [`calculate_diameter_from_mobility(mobility, d0, xtol, disp)`](#calculate-diameter-from-mobility) | Calculates particle diameter from electrical mobility using optimization |
| [`calculate_mobility_from_voltage(voltage, sheathflow, DMAType)`](#calculate-mobility-from-voltage-v1) | Calculates electrical mobility from DMA voltage and sheath flow (version 1) |
| [`calculate_mobility_from_voltage(voltage, sheathflow, DMA)`](#calculate-mobility-from-voltage-v2) | Calculates electrical mobility from DMA voltage with simplified parameters (version 2) |
| [`calculate_voltage_from_diameter(diameter, sheathflow, DMA)`](#calculate-voltage-from-diameter) | Calculates DMA voltage required for a given particle diameter |
| [`calculate_voltage_from_time(measurementTime, minVoltage, maxVoltage, upscantime, DMA)`](#calculate-voltage-from-time) | Calculates DMA voltage based on measurement time |
| [`calculate_scantime_constant(minDiameter, maxDiameter, upscantime)`](#calculate-scantime-constant) | Calculates the scan time constant for DMA voltage scanning |
| [`electrical_mobility_from_diameter(diameter, air_viscosity, number_of_charges)`](#electrical-mobility-from-diameter) | Calculates electrical mobility directly from particle diameter |
| [`calculate_lowerBorder_mobility_from_voltage(voltage, aerosolflow, sheathflow, DMAType)`](#calculate-lowerborder-mobility-from-voltage) | Calculates lower boundary mobility considering aerosol flow |
| [`calculate_upperBorder_mobility_from_voltage(voltage, aerosolflow, sheathflow, DMAType)`](#calculate-upperborder-mobility-from-voltage) | Calculates upper boundary mobility considering aerosol flow |

### DMA Geometry Functions

| Function | Description |
|----------|-------------|
| [`get_slitdistance(DMAType)`](#get-slitdistance) | Returns the slit distance for a given DMA type |
| [`get_radius1(DMAType)`](#get-radius1) | Returns the inner radius for a given DMA type |
| [`get_radius2(DMAType)`](#get-radius2) | Returns the outer radius for a given DMA type |
| [`get_timeacrossDMA(DMAType, sheathflow)`](#get-timeacrossdma) | Calculates the time for particles to cross the DMA |

### Particle Size and Correction Functions

| Function | Description |
|----------|-------------|
| [`cunningham_correction(diameter, meanfreepath)`](#cunningham-correction) | Calculates the Cunningham slip correction factor for non-continuum effects |
| [`charge_fraction(diameter)`](#charge-fraction) | Calculates the fraction of particles with a single charge |
| [`fuchs_correction(diameter, freemeanpath)`](#fuchs-correction) | Calculates the Fuchs correction factor for diffusion |
| [`fuchs_correction_diffusion(diameter, lambda_air)`](#fuchs-correction-diffusion) | Alternative Fuchs correction for diffusion-controlled processes |

### Deposition Functions

| Function | Description |
|----------|-------------|
| [`deposition_parameter_diffusion(diameter, length, temperature, viscosity, volumetricFlow)`](#deposition-parameter-diffusion) | Calculates deposition parameter for diffusional deposition |
| [`deposition_parameter_kappa(particle_diameter, tube_length, particle_charge, tube_radius, gas_velocity, gas_viscosity)`](#deposition-parameter-kappa) | Calculates dimensionless deposition parameter for charged particles in tubes |
| [`penetration_diffusion(diameter, length, temperature, viscosity, volumetricFlow)`](#penetration-diffusion) | Calculates penetration efficiency for diffusional deposition |
| [`penetration_space_charge(particle_concentration, tube_radius, kappa)`](#penetration-space-charge) | Calculates penetration considering space charge effects |
| [`penetration_image_charge(kappa)`](#penetration-image-charge) | Calculates penetration considering image charge effects |

### Evaporation and Droplet Functions

| Function | Description |
|----------|-------------|
| [`droplet_evaporation_diffusion(x_droplet, T_droplet, p_droplet, p_ambient, T_ambient, D_v, M, rho_droplet)`](#droplet-evaporation-diffusion) | Calculates droplet evaporation rate controlled by diffusion |
| [`evaporation_dx(molecularMass, vapourpressure, kelvineffect, density, temperature, dt)`](#evaporation-dx) | Calculates diameter change due to free molecular evaporation |
| [`evaporation_fm_dndt(temperature, p_d, p_ambient, droplet_diameter, molecular_mass, condensation_coefficient)`](#evaporation-fm-dndt) | Calculates net rate of molecular arrival for free molecular evaporation |
| [`temperature_depression(T_droplet, p_droplet, p_ambient, T_ambient, diffusion_coefficient, molar_mass, enthalpy_of_vaporization, heat_conductivity, droplet_size, surfaceTension, density)`](#temperature-depression) | Calculates temperature depression due to evaporation |
| [`solve_temperature_depression(diffusion_coefficient, molar_mass, enthalpy_of_vaporization, heat_conductivity, p_ambient, T_ambient, droplet_size, surface_tension, density, A, B, C, T_initial_guess)`](#solve-temperature-depression) | Solves for droplet temperature considering depression |
| [`vapour_pressure(T, A, B, C)`](#vapour-pressure) | Calculates vapor pressure using Antoine equation |
| [`kelvin_effect(temperature, diameter, surfaceTension, molarMass, density)`](#kelvin-effect) | Calculates Kelvin effect for droplet vapor pressure |

### Force and Charge Functions

| Function | Description |
|----------|-------------|
| [`drag_force_stokes(particle_diameter, fluid_velocity, particle_velocity, fluid_viscosity)`](#drag-force-stokes) | Calculates Stokes drag force on a particle |
| [`charge_equilibrium_rate(bipolar_ion_mobility, bipolar_ion_concentration, t)`](#charge-equilibrium-rate) | Calculates rate of approach to Boltzmann charge equilibrium |
| [`rayleigh_limit(diameter, gamma)`](#rayleigh-limit) | Calculates Rayleigh limit for maximum charge on a droplet |

### Impactor Functions

| Function | Description |
|----------|-------------|
| [`Cut_Off_Diameter(nozzle_diameter, gas_velocity, gas_viscosity, particle_density)`](#cut-off-diameter) | Calculates cut-off diameter (x50) for impactors with circular nozzles |

### Data Processing Functions

| Function | Description |
|----------|-------------|
| [`convertPSD(targetindex, currentindex, xVector, yVector)`](#convertpsd) | Converts particle size distribution between different representations (incomplete) |
| [`interpolateDiameter(xVector, yVector, numberOfPoints)`](#interpolatediameter) | Interpolates diameter values using logarithmic spacing |
| [`fillSpectra(spectra)`](#fillspectra) | Fills spectra arrays to equal length with zeros |
| [`refineSMPSSpectra(spectra)`](#refinesmpsspectra) | Refines SMPS spectra by removing invalid entries |

### Utility Functions

| Function | Description |
|----------|-------------|
| [`dummy(x, y)`](#dummy) | Simple dummy function returning x² + y² |
| [`Z(d, z)`](#z) | Objective function for mobility-to-diameter optimization |
| [`main()`](#main) | Test function demonstrating various calculations |

---

## Detailed Function Documentation

### Electrical Mobility and DMA Functions

#### <a id="calculate-diameter-from-mobility"></a>`calculate_diameter_from_mobility(mobility, d0=14e-9, xtol=1e-12, disp=0)`

**Purpose:** Calculates the particle diameter corresponding to a given electrical mobility.

**Parameters:**
- `mobility`: Electrical mobility of the particle (m²/(V·s))
- `d0`: Initial guess for diameter (default: 14 nm)
- `xtol`: Tolerance for optimization (default: 1e-12)
- `disp`: Display flag for optimization (default: 0, no display)

**Returns:** Particle diameter in meters

**Description:** This function uses numerical optimization (scipy.optimize.fmin) to find the particle diameter that produces the given electrical mobility. It solves the inverse problem of electrical_mobility_from_diameter. The function is particularly useful when the slip correction (Cunningham correction) is significant, which occurs for particles smaller than approximately 1 μm.

**Note:** The optimization uses the Z function as the objective function.

---

#### <a id="calculate-mobility-from-voltage-v1"></a>`calculate_mobility_from_voltage(voltage, sheathflow, DMAType="3085")` (Version 1)

**Purpose:** Calculates the electrical mobility corresponding to a given DMA voltage.

**Parameters:**
- `voltage`: Voltage applied to the DMA (V)
- `sheathflow`: Sheath air flow rate through the DMA (m³/s)
- `DMAType`: Type of Differential Mobility Analyzer (default: "3085")

**Returns:** Electrical mobility (m²/(V·s))

**Description:** This version uses the full DMA geometry parameters by calling get_radius1, get_radius2, and get_slitdistance for the specified DMA type. The electrical mobility is calculated using the formula:

Z = (Q_sheath / (2π V L)) * ln(r2/r1)

where Q_sheath is the sheath flow, V is the voltage, L is the slit distance, and r1, r2 are the inner and outer radii.

---

#### <a id="calculate-mobility-from-voltage-v2"></a>`calculate_mobility_from_voltage(voltage, sheathflow=0.00025, DMA="3085")` (Version 2)

**Purpose:** Simplified version for calculating electrical mobility from DMA voltage.

**Parameters:**
- `voltage`: Voltage applied to the DMA (V)
- `sheathflow`: Sheath air flow rate (default: 0.00025 m³/s = 0.25 L/s)
- `DMA`: DMA type, either "3085" or "3081" (default: "3085")

**Returns:** Electrical mobility (m²/(V·s))

**Description:** This simplified version has hardcoded geometry values for the two DMA types:
- For DMA 3085: r2/r1 = 1.905/0.937, L = 0.04987 m
- For DMA 3081: r2/r1 = 1.961/0.937, L = 0.44369 m

**Note:** This function has the same name as Version 1, which will cause the second definition to override the first in Python. This is a duplicate function definition that should be resolved.

---

#### <a id="calculate-voltage-from-diameter"></a>`calculate_voltage_from_diameter(diameter, sheathflow=0.00025, DMA="3085")`

**Purpose:** Calculates the DMA voltage required to select particles of a given diameter.

**Parameters:**
- `diameter`: Particle diameter (m)
- `sheathflow`: Sheath air flow rate (default: 0.00025 m³/s)
- `DMA`: DMA type, either "3085" or "3081" (default: "3085")

**Returns:** Voltage (V)

**Description:** Calculates the voltage needed to classify particles of a specific diameter in a DMA. The calculation includes the Cunningham correction factor to account for slip effects, which is particularly important for sub-micron particles. For DMA 3085 and 3081, different geometry parameters are used.

**Formula:**
V = (d × 3 × η × Q_sheath × ln(r2/r1)) / (2 × e × L × C_c(d))

where:
- d: particle diameter
- η: air viscosity
- Q_sheath: sheath flow rate
- e: elementary charge
- L: slit distance
- C_c(d): Cunningham correction factor

---

#### <a id="electrical-mobility-from-diameter"></a>`electrical_mobility_from_diameter(diameter, air_viscosity=air_viscosity, number_of_charges=1)`

**Purpose:** Calculates the electrical mobility of a particle based on its diameter.

**Parameters:**
- `diameter`: Particle diameter (m)
- `air_viscosity`: Viscosity of air (default: module constant 1.72e-5 Pa·s)
- `number_of_charges`: Number of elementary charges on the particle (default: 1)

**Returns:** Electrical mobility (m²/(V·s))

**Description:** Direct calculation of electrical mobility from particle diameter using the Stokes-Millikan equation with slip correction:

Z = (n × e × C_c(d)) / (3π × η × d)

where:
- n: number of charges
- e: elementary charge
- C_c(d): Cunningham correction factor
- η: air viscosity
- d: particle diameter

---

#### <a id="calculate-voltage-from-time"></a>`calculate_voltage_from_time(measurementTime, minVoltage=16, maxVoltage=10000, upscantime=120, DMA="3085")`

**Purpose:** Calculates the DMA voltage corresponding to a specific measurement time during a scan.

**Parameters:**
- `measurementTime`: Time since start of scan (s)
- `minVoltage`: Minimum voltage for the scan (default: 16 V)
- `maxVoltage`: Maximum voltage for the scan (default: 10000 V)
- `upscantime`: Total up-scan time (default: 120 s)
- `DMA`: DMA type (default: "3085")

**Returns:** Voltage (V)

**Description:** Converts measurement time to voltage during a DMA scan. The relationship is exponential to achieve logarithmic scaling of particle sizes. The function accounts for dead time and residence time in the DMA:
- For DMA 3085: dead time = 0.34 s, residence time = 0.05 s
- For other DMAs: dead time = 1.7 s, residence time = 0.1 s

**Formula:**
V = V_min × (V_max / V_min)^((t - t_dead - t_res) / (t_up - t_dead - t_res))

---

#### <a id="calculate-scantime-constant"></a>`calculate_scantime_constant(minDiameter, maxDiameter, upscantime)`

**Purpose:** Calculates the scan time constant for DMA voltage scanning.

**Parameters:**
- `minDiameter`: Minimum particle diameter for scan (m)
- `maxDiameter`: Maximum particle diameter for scan (m)
- `upscantime`: Total up-scan time (s)

**Returns:** Time constant (s)

**Description:** Simple calculation of the time constant for a logarithmic scan:

tau = t_up / ln(d_max / d_min)

This constant characterizes how quickly the voltage changes during the scan.

---

#### <a id="calculate-lowerborder-mobility-from-voltage"></a>`calculate_lowerBorder_mobility_from_voltage(voltage, aerosolflow, sheathflow, DMAType="3085")`

**Purpose:** Calculates the lower boundary of electrical mobility considering aerosol flow effects.

**Parameters:**
- `voltage`: DMA voltage (V)
- `aerosolflow`: Aerosol sample flow rate (m³/s)
- `sheathflow`: Sheath flow rate (m³/s)
- `DMAType`: DMA type (default: "3085")

**Returns:** Lower boundary electrical mobility (m²/(V·s))

**Description:** Accounts for the aerosol flow rate when calculating mobility. The aerosol flow affects the effective mobility range in the DMA.

**Formula:**
Z_lower = (1 - Q_aerosol/Q_sheath) × Q_sheath / (2π V L) × ln(r2/r1)

---

#### <a id="calculate-upperborder-mobility-from-voltage"></a>`calculate_upperBorder_mobility_from_voltage(voltage, aerosolflow, sheathflow, DMAType="3085")`

**Purpose:** Calculates the upper boundary of electrical mobility considering aerosol flow effects.

**Parameters:**
- `voltage`: DMA voltage (V)
- `aerosolflow`: Aerosol sample flow rate (m³/s)
- `sheathflow`: Sheath flow rate (m³/s)
- `DMAType`: DMA type (default: "3085")

**Returns:** Upper boundary electrical mobility (m²/(V·s))

**Description:** Similar to calculate_lowerBorder_mobility_from_voltage but calculates the upper boundary.

**Formula:**
Z_upper = (1 + Q_aerosol/Q_sheath) × Q_sheath / (2π V L) × ln(r2/r1)

---

### DMA Geometry Functions

#### <a id="get-slitdistance"></a>`get_slitdistance(DMAType)`

**Purpose:** Returns the slit distance for a given DMA type.

**Parameters:**
- `DMAType`: DMA type string (e.g., "3085")

**Returns:** Slit distance in meters

**Description:** Returns hardcoded slit distances:
- DMA 3085: 0.04987 m
- Other DMAs: 0.44369 m

---

#### <a id="get-radius1"></a>`get_radius1(DMAType)`

**Purpose:** Returns the inner radius for a given DMA type.

**Parameters:**
- `DMAType`: DMA type string

**Returns:** Inner radius in meters

**Description:** Returns the inner radius of the DMA classifier. Currently returns 0.00937 m for all DMA types (note: this appears to be incomplete as it doesn't differentiate between types).

---

#### <a id="get-radius2"></a>`get_radius2(DMAType)`

**Purpose:** Returns the outer radius for a given DMA type.

**Parameters:**
- `DMAType`: DMA type string

**Returns:** Outer radius in meters

**Description:** Returns the outer radius:
- DMA 3085: 0.01905 m
- Other DMAs: 0.01961 m

---

#### <a id="get-timeacrossdma"></a>`get_timeacrossDMA(DMAType, sheathflow)`

**Purpose:** Calculates the time for particles to cross the DMA classification region.

**Parameters:**
- `DMAType`: DMA type string
- `sheathflow`: Sheath flow rate (m³/s)

**Returns:** Time in seconds

**Description:** Calculates the transit time for particles through the DMA. This is important for understanding the residence time distribution.

**Formula:**
t = (r2 - r1)² × π × L / Q_sheath

where L is the slit distance.

---

### Particle Size and Correction Functions

#### <a id="cunningham-correction"></a>`cunningham_correction(diameter, meanfreepath=66e-9)`

**Purpose:** Calculates the Cunningham slip correction factor.

**Parameters:**
- `diameter`: Particle diameter (m)
- `meanfreepath`: Mean free path of gas molecules (default: 66 nm for air)

**Returns:** Slip correction factor (dimensionless)

**Description:** The Cunningham correction factor accounts for the fact that particles smaller than the mean free path of the gas molecules experience less drag than predicted by Stokes' law. This is crucial for accurate calculations involving sub-micron particles.

**Formula:**
C_c(d) = 1 + (λ/d) × (2.514 + 0.8 × exp(-0.55 × d/λ))

where λ is the mean free path.

**Note:** For particles with d ≈ 1 μm, C_c ≈ 1.15. For larger particles, C_c approaches 1.

---

#### <a id="charge-fraction"></a>`charge_fraction(diameter)`

**Purpose:** Calculates the fraction of particles carrying a single charge.

**Parameters:**
- `diameter`: Particle diameter (m)

**Returns:** Fraction of singly-charged particles (dimensionless)

**Description:** Uses a polynomial fit to experimental data to estimate the fraction of particles with a single elementary charge. The function uses coefficients fitted to data for particles in the nanometer to micron size range.

**Formula:**
f = 10^Σ(a_i × (log10(d/1nm))^i) for i = 0 to 5

with coefficients: a = [-2.3484, 0.6044, 0.4800, 0.0013, -0.1553, 0.0320]

---

#### <a id="fuchs-correction"></a>`fuchs_correction(diameter, freemeanpath=66e-9)`

**Purpose:** Calculates the Fuchs correction factor for non-continuum effects.

**Parameters:**
- `diameter`: Particle diameter (m)
- `freemeanpath`: Mean free path (default: 66 nm)

**Returns:** Correction factor (dimensionless)

**Description:** Alternative correction factor based on the Knudsen number for use in diffusion and other transport calculations.

**Formula:**
C_f = (1.33 × Kn × (1 + Kn)) / (1 + 1.71 × Kn + 1.33 × Kn²)

where Kn = 2λ/d is the Knudsen number.

---

#### <a id="fuchs-correction-diffusion"></a>`fuchs_correction_diffusion(diameter, lambda_air=66e-9)`

**Purpose:** Calculates the Fuchs correction for diffusion-controlled processes.

**Parameters:**
- `diameter`: Particle diameter (m)
- `lambda_air`: Mean free path in air (default: 66 nm)

**Returns:** Correction factor (dimensionless)

**Description:** Specific correction for diffusion processes, particularly useful for evaporation and condensation calculations.

**Formula:**
C_diff = (2λ + d) / (d + 5.33 × (λ²/d) + 3.42 × λ)

---

### Deposition Functions

#### <a id="deposition-parameter-diffusion"></a>`deposition_parameter_diffusion(diameter, length=13.97, temperature=298, viscosity=17.2e-6, volumetricFlow=0.000025)`

**Purpose:** Calculates the dimensionless deposition parameter for diffusional deposition.

**Parameters:**
- `diameter`: Particle diameter (m)
- `length`: Characteristic length (default: 13.97 m)
- `temperature`: Temperature (default: 298 K)
- `viscosity`: Gas viscosity (default: 17.2e-6 Pa·s)
- `volumetricFlow`: Volumetric flow rate (default: 0.000025 m³/s = 25 L/s)

**Returns:** Dimensionless deposition parameter

**Description:** Calculates a parameter that characterizes the importance of diffusional deposition in a flow system. This parameter can be used to estimate penetration efficiency.

**Formula:**
δ_diff = (k_B × T × L) / (3π × η × Q × d) × C_c(d)

where k_B is Boltzmann's constant.

---

#### <a id="deposition-parameter-kappa"></a>`deposition_parameter_kappa(particle_diameter, tube_length, particle_charge, tube_radius, gas_velocity, gas_viscosity=18.1e-6)`

**Purpose:** Calculates the dimensionless deposition parameter for charged particles in tubes.

**Parameters:**
- `particle_diameter`: Particle diameter (m)
- `tube_length`: Length of the tube (m)
- `particle_charge`: Charge on the particle (C)
- `tube_radius`: Radius of the tube (m)
- `gas_velocity`: Gas velocity (m/s)
- `gas_viscosity`: Gas viscosity (default: 18.1e-6 Pa·s)

**Returns:** Dimensionless parameter κ

**Description:** This parameter characterizes the importance of electrostatic deposition of charged particles in tubular flows. It is used as input to penetration functions for space charge and image charge effects.

**Formula:**
κ = (C_c(d) × L × q²) / (48π² × ε_0 × η × d × r³ × v)

where q is the particle charge and r is the tube radius.

**Note:** Assumes a mean free path of 66 nm.

---

#### <a id="penetration-diffusion"></a>`penetration_diffusion(diameter, length=13.97, temperature=298, viscosity=17.2e-6, volumetricFlow=0.000025)`

**Purpose:** Calculates the penetration efficiency for diffusional deposition.

**Parameters:**
- `diameter`: Particle diameter (m)
- `length`: Characteristic length (default: 13.97 m)
- `temperature`: Temperature (default: 298 K)
- `viscosity`: Gas viscosity (default: 17.2e-6 Pa·s)
- `volumetricFlow`: Volumetric flow rate (default: 0.000025 m³/s)

**Returns:** Penetration efficiency (dimensionless, 0 to 1)

**Description:** Estimates what fraction of particles will penetrate through a system without depositing due to diffusion. Uses the deposition parameter calculated by deposition_parameter_diffusion.

**Formulas:**
- For δ < 0.009: P = 1 - 5.5δ^(2/3) + 3.77δ
- For δ ≥ 0.009: P = 0.819exp(-11.5δ) + 0.0975exp(-70.1δ)

---

#### <a id="penetration-space-charge"></a>`penetration_space_charge(particle_concentration, tube_radius, kappa)`

**Purpose:** Calculates penetration efficiency considering space charge effects.

**Parameters:**
- `particle_concentration`: Number concentration of particles (#/m³)
- `tube_radius`: Radius of the tube (m)
- `kappa`: Dimensionless deposition parameter from deposition_parameter_kappa

**Returns:** Penetration efficiency (dimensionless)

**Description:** Estimates the reduction in penetration due to space charge effects, which occur when high concentrations of charged particles create electric fields that affect each other's trajectories.

**Formula:**
P = 1 - (N × r³ × 4 × κ) / (1 + N × r³ × 4 × κ)

where N is the particle concentration.

---

#### <a id="penetration-image-charge"></a>`penetration_image_charge(kappa)`

**Purpose:** Calculates penetration efficiency considering image charge effects.

**Parameters:**
- `kappa`: Dimensionless deposition parameter from deposition_parameter_kappa

**Returns:** Penetration efficiency (dimensionless)

**Description:** Estimates the reduction in penetration due to image charge effects, where charged particles are attracted to their induced image charges in conductive tube walls.

**Formula:**
P = 1 - (1 - exp(-(4 × √κ)^(1/1.74))) ^ 1.74

---

### Evaporation and Droplet Functions

#### <a id="droplet-evaporation-diffusion"></a>`droplet_evaporation_diffusion(x_droplet, T_droplet, p_droplet, p_ambient, T_ambient, D_v, M, rho_droplet)`

**Purpose:** Calculates the rate of droplet diameter change due to diffusion-controlled evaporation.

**Parameters:**
- `x_droplet`: Droplet diameter (m)
- `T_droplet`: Droplet temperature (K)
- `p_droplet`: Vapor pressure at droplet surface (Pa)
- `p_ambient`: Ambient vapor pressure (Pa)
- `T_ambient`: Ambient temperature (K)
- `D_v`: Diffusion coefficient of vapor (m²/s)
- `M`: Molar mass of vapor (kg/mol)
- `rho_droplet`: Density of droplet (kg/m³)

**Returns:** dx/dt - rate of diameter change (m/s)

**Description:** Calculates the evaporation rate assuming diffusion through the gas phase is the rate-limiting step. This is appropriate for larger droplets where diffusion controls the evaporation process.

**Formula:**
dx/dt = (4 × D_v × M) / (ρ × R) × (p_ambient/T_ambient - p_droplet/T_droplet) × C_fuchs / x

where R is the gas constant and C_fuchs is the Fuchs correction for diffusion.

---

#### <a id="evaporation-dx"></a>`evaporation_dx(molecularMass, vapourpressure, kelvineffect, density, temperature, dt)`

**Purpose:** Calculates diameter change due to free molecular evaporation over a time step.

**Parameters:**
- `molecularMass`: Molar mass of evaporating substance (kg/mol)
- `vapourpressure`: Vapor pressure at droplet surface (Pa)
- `kelvineffect`: Kelvin effect factor (dimensionless)
- `density`: Density of droplet (kg/m³)
- `temperature`: Temperature (K)
- `dt`: Time step (s)

**Returns:** Change in diameter (m)

**Description:** Calculates diameter change assuming evaporation occurs in the free molecular regime, where molecules evaporate independently without collision in the gas phase. This is appropriate for very small droplets.

**Formula:**
Δx = - (2 × M × p × K) / (ρ × √(2π × M × k_B × T)) × dt

where K is the Kelvin effect factor.

---

#### <a id="evaporation-fm-dndt"></a>`evaporation_fm_dndt(temperature, p_d, p_ambient, droplet_diameter, molecular_mass, condensation_coefficient=1.0)`

**Purpose:** Calculates net rate of molecular arrival for free molecular evaporation.

**Parameters:**
- `temperature`: Temperature (K)
- `p_d`: Vapor pressure at droplet surface (Pa)
- `p_ambient`: Ambient vapor pressure (Pa)
- `droplet_diameter`: Droplet diameter (m)
- `molecular_mass`: Molecular mass (kg)
- `condensation_coefficient`: Accommodation coefficient (default: 1.0)

**Returns:** Net rate of molecular arrival (#/s)

**Description:** Calculates the net number of molecules arriving at the droplet surface per second in the free molecular regime.

**Formula:**
dN/dt = (π × d² × α × (p_ambient - p_d)) / √(2π × m × k_B × T)

where α is the condensation coefficient.

---

#### <a id="temperature-depression"></a>`temperature_depression(T_droplet, p_droplet, p_ambient, T_ambient, diffusion_coefficient, molar_mass, enthalpy_of_vaporization, heat_conductivity, droplet_size, surfaceTension, density)`

**Purpose:** Calculates the temperature depression of a droplet due to evaporation.

**Parameters:**
- `T_droplet`: Droplet temperature (K)
- `p_droplet`: Vapor pressure at droplet surface (Pa)
- `p_ambient`: Ambient vapor pressure (Pa)
- `T_ambient`: Ambient temperature (K)
- `diffusion_coefficient`: Diffusion coefficient (m²/s)
- `molar_mass`: Molar mass (kg/mol)
- `enthalpy_of_vaporization`: Enthalpy of vaporization (J/mol)
- `heat_conductivity`: Thermal conductivity of gas (W/(m·K))
- `droplet_size`: Droplet diameter (m)
- `surfaceTension`: Surface tension (N/m)
- `density`: Droplet density (kg/m³)

**Returns:** Temperature depression ΔT (K)

**Description:** Calculates how much the droplet temperature is depressed below the ambient temperature due to the latent heat of evaporation. This is important for accurate modeling of evaporating droplets.

**Formula:**
ΔT = (D × M / (k × R)) × h_vap × (p_d × K / T_d - p_ambient / T_ambient)

where K is the Kelvin effect factor, h_vap is the enthalpy of vaporization, and k is the thermal conductivity.

---

#### <a id="solve-temperature-depression"></a>`solve_temperature_depression(diffusion_coefficient, molar_mass, enthalpy_of_vaporization, heat_conductivity, p_ambient, T_ambient, droplet_size, surface_tension, density, A=5.40221, B=1838.675, C=-31.737, T_initial_guess=290)`

**Purpose:** Solves for the droplet temperature considering evaporation depression.

**Parameters:**
- `diffusion_coefficient`: Diffusion coefficient (m²/s)
- `molar_mass`: Molar mass (kg/mol)
- `enthalpy_of_vaporization`: Enthalpy of vaporization (J/mol)
- `heat_conductivity`: Thermal conductivity (W/(m·K))
- `p_ambient`: Ambient vapor pressure (Pa)
- `T_ambient`: Ambient temperature (K)
- `droplet_size`: Droplet diameter (m)
- `surface_tension`: Surface tension (N/m)
- `density`: Droplet density (kg/m³)
- `A, B, C`: Antoine equation coefficients (default: for water)
- `T_initial_guess`: Initial guess for droplet temperature (default: 290 K)

**Returns:** Droplet temperature T_d (K)

**Description:** Iteratively solves for the droplet temperature that satisfies the energy balance considering both the temperature depression due to evaporation and the vapor pressure dependence on temperature. Uses fsolve from scipy.optimize.

---

#### <a id="vapour-pressure"></a>`vapour_pressure(T, A, B, C)`

**Purpose:** Calculates vapor pressure using the Antoine equation.

**Parameters:**
- `T`: Temperature (K)
- `A, B, C`: Antoine equation coefficients

**Returns:** Vapor pressure (Pa)

**Description:** Calculates the saturation vapor pressure using the Antoine equation, which is a semi-empirical relationship commonly used for vapor pressure calculations.

**Formula:**
p = 10^(A - B/(T + C)) × 10^5 Pa

**Note:** The default coefficients A=5.40221, B=1838.675, C=-31.737 are for water.

---

#### <a id="kelvin-effect"></a>`kelvin_effect(temperature, diameter, surfaceTension, molarMass, density)`

**Purpose:** Calculates the Kelvin effect factor for droplet vapor pressure.

**Parameters:**
- `temperature`: Temperature (K)
- `diameter`: Droplet diameter (m)
- `surfaceTension`: Surface tension (N/m)
- `molarMass`: Molar mass (kg/mol)
- `density`: Droplet density (kg/m³)

**Returns:** Kelvin effect factor (dimensionless)

**Description:** The Kelvin effect describes how the vapor pressure over a curved surface (droplet) is higher than over a flat surface. This is crucial for understanding the equilibrium of small droplets.

**Formula:**
K = exp(4 × σ × M / (ρ × R × T × d))

where σ is surface tension, M is molar mass, ρ is density, R is the gas constant, T is temperature, and d is diameter.

---

### Force and Charge Functions

#### <a id="drag-force-stokes"></a>`drag_force_stokes(particle_diameter, fluid_velocity, particle_velocity, fluid_viscosity=1.72e-5)`

**Purpose:** Calculates the Stokes drag force on a spherical particle.

**Parameters:**
- `particle_diameter`: Particle diameter (m)
- `fluid_velocity`: Velocity of the fluid (m/s)
- `particle_velocity`: Velocity of the particle (m/s)
- `fluid_viscosity`: Fluid viscosity (default: 1.72e-5 Pa·s for air)

**Returns:** Drag force (N)

**Description:** Calculates the drag force on a spherical particle in the Stokes regime (Re << 1) using the Stokes-Millikan equation, which includes the Cunningham correction.

**Formula:**
F_d = - (3π × η × d × (v_p - v_f)) / C_c(d)

where the negative sign indicates that the force opposes the relative motion.

**Example:** For a 2.5 μm particle settling in air with velocity 9.8e-4 m/s, the drag force is approximately -4.18e-13 N.

---

#### <a id="charge-equilibrium-rate"></a>`charge_equilibrium_rate(bipolar_ion_mobility, bipolar_ion_concentration, t)`

**Purpose:** Calculates the rate of approach to Boltzmann charge equilibrium.

**Parameters:**
- `bipolar_ion_mobility`: Mobility of bipolar ions (m²/(V·s))
- `bipolar_ion_concentration`: Concentration of bipolar ions (#/m³)
- `t`: Time (s)

**Returns:** Fraction of equilibrium charge (dimensionless)

**Description:** Describes how quickly an aerosol population approaches Boltzmann charge equilibrium through ion attachment. This is important for understanding charging processes in atmospheric and industrial aerosol systems.

**Formula:**
f(t) = exp(-e × N × Z_ion × t / ε_0)

where e is the elementary charge, N is the ion concentration, and Z_ion is the ion mobility.

---

#### <a id="rayleigh-limit"></a>`rayleigh_limit(diameter, gamma=0.072)`

**Purpose:** Calculates the maximum charge a droplet can hold before electrostatic disruption (Rayleigh limit).

**Parameters:**
- `diameter`: Droplet diameter (m)
- `gamma`: Surface tension (default: 0.072 N/m for water)

**Returns:** Maximum charge (C)

**Description:** The Rayleigh limit is the maximum charge a droplet can hold before electrostatic forces overcome surface tension, causing the droplet to become unstable and emit charged droplets (electrospray).

**Formula:**
q_max = π × √(8 × γ × ε_0 × d³)

where γ is surface tension and ε_0 is the permittivity of free space.

---

### Impactor Functions

#### <a id="cut-off-diameter"></a>`Cut_Off_Diameter(nozzle_diameter, gas_velocity, gas_viscosity=18.1e-6, particle_density=1000)`

**Purpose:** Calculates the cut-off diameter (x50) for impactors with circular nozzles.

**Parameters:**
- `nozzle_diameter`: Diameter of the impactor nozzle (m)
- `gas_velocity`: Gas velocity through the nozzle (m/s)
- `gas_viscosity`: Gas viscosity (default: 18.1e-6 Pa·s)
- `particle_density`: Particle density (default: 1000 kg/m³)

**Returns:** Cut-off diameter x50 (m)

**Description:** Calculates the particle diameter at which 50% of particles are collected (x50) for an impactor with circular nozzles. This is based on the Stokes number criterion Stk_50 = 0.24, which is appropriate for impactors meeting specific design criteria.

**Design Criteria:**
- Reynolds number: 300 < Re < 5000
- Distance from nozzle exit to collection plate: 1-5 nozzle diameters

**Formula:**
C_C_x50 = √(9 × η × D × Stk_50 / (ρ_p × v))

where Stk_50 = 0.24, and the cut-off diameter is found by interpolating the relationship between x and x × √C_c(x).

**Note:** The returned diameter is the aerodynamic diameter when particle density is 1000 kg/m³.

**Reference:** Based on equation 5.24 in Hinds, 1999 (Aerosol Technology, ISBN: 0-471-19410-7).

---

### Data Processing Functions

#### <a id="convertpsd"></a>`convertPSD(targetindex, currentindex, xVector, yVector)`

**Purpose:** Converts particle size distribution between different representations.

**Parameters:**
- `targetindex`: Target exponent for PSD representation
- `currentindex`: Current exponent for PSD representation
- `xVector`: Size bin edges or centers
- `yVector`: Current PSD values

**Returns:** Converted PSD values

**Description:** This function appears to be incomplete (the implementation is cut off). It is intended to convert between different forms of particle size distributions, such as converting between number, surface area, and volume distributions.

**Note:** The function is not fully implemented in the current code.

---

#### <a id="interpolatediameter"></a>`interpolateDiameter(xVector, yVector, numberOfPoints=97)`

**Purpose:** Interpolates diameter values using logarithmic spacing.

**Parameters:**
- `xVector`: Original diameter values
- `yVector`: Corresponding values at original diameters
- `numberOfPoints`: Number of points in interpolated result (default: 97)

**Returns:** Interpolated values at log-spaced diameters

**Description:** Creates a log-spaced grid of diameters and interpolates the corresponding y-values using cubic interpolation with extrapolation.

**Note:** The function prints the lengths of the input and output arrays during execution.

---

#### <a id="fillspectra"></a>`fillSpectra(spectra)`

**Purpose:** Fills spectra arrays to equal length with zeros.

**Parameters:**
- `spectra`: List of spectra arrays

**Returns:** List of filled spectra arrays

**Description:** Ensures all spectra in a list have the same length by appending zeros to shorter arrays. This is useful for combining or comparing multiple spectra.

---

#### <a id="refinesmpsspectra"></a>`refineSMPSSpectra(spectra)`

**Purpose:** Refines SMPS (Scanning Mobility Particle Sizer) spectra by removing invalid entries.

**Parameters:**
- `spectra`: List of SMPS data strings

**Returns:** List of refined spectra

**Description:** Filters SMPS data to remove entries containing "OK", "-1", or "-". This is used for cleaning raw SMPS output data.

**Note:** The function has a bug - it checks for invalid entries but doesn't actually modify the strings (missing assignment after replace calls).

---

### Utility Functions

#### <a id="dummy"></a>`dummy(x, y)`

**Purpose:** Simple test function.

**Parameters:**
- `x`: First value
- `y`: Second value

**Returns:** x² + y²

**Description:** A simple function for testing purposes.

---

#### <a id="z"></a>`Z(d, z)`

**Purpose:** Objective function for mobility-to-diameter optimization.

**Parameters:**
- `d`: Particle diameter (m)
- `z`: Target electrical mobility (m²/(V·s))

**Returns:** Squared error between calculated and target mobility

**Description:** This function is used as the objective function for the optimization in calculate_diameter_from_mobility. It calculates the difference between the electrical mobility corresponding to diameter d and the target mobility z.

**Formula:**
Error² = (n × e × C_c(d) / (3π × η × d) - z)²

where n=1 (single charge), e is elementary charge, C_c is Cunningham correction, and η is air viscosity.

---

#### <a id="main"></a>`main()`

**Purpose:** Test function demonstrating various calculations.

**Description:** Contains example calculations for:
- Cunningham correction for 1 μm particle
- Drag force on a particle based on example from Hinds (1999)
- Ohnesorge number
- Penetration calculations for diffusion, space charge, and image charge

**Note:** References Ohnesorge function which is not defined in the current file (may be imported from key_figures module or missing).

---

## Usage Notes

### Units

All functions expect SI units unless otherwise specified:
- Diameters: meters (m)
- Voltages: volts (V)
- Flows: cubic meters per second (m³/s)
- Viscosities: Pascal-seconds (Pa·s)
- Temperatures: Kelvin (K)
- Pressures: Pascals (Pa)

### DMA Types

The module supports two types of TSI Differential Mobility Analyzers:
- **DMA 3085**: Nanometer DMA (NDMA), for particles ~3-160 nm
- **DMA 3081**: Long DMA, for particles ~10-600 nm

### Dependencies

The module requires:
- NumPy
- SciPy (for optimization and interpolation)
- Matplotlib (imported but not used in current functions)

---

## References

- Hinds, W. C. (1999). *Aerosol Technology: Properties, Behavior, and Measurement of Airborne Particles*. John Wiley & Sons.
- Fuchs, N. A. (1964). *The Mechanics of Aerosols*. Pergamon Press.
- Seinfeld, J. H., & Pandis, S. N. (2006). *Atmospheric Chemistry and Physics: From Air Pollution to Climate Change*. John Wiley & Sons.

---