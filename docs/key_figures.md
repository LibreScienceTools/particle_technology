# Documentation of the Key Figures submodule

This module provides calculations for dimensionless numbers commonly used in aerosol science and fluid dynamics. These dimensionless parameters are essential for characterizing particle behavior, flow regimes, and atomization processes.

---

## List of Functions

### Dimensionless Numbers

| Function | Description |
|----------|-------------|
| [`Ohnesorge(nozzle_diameter, surface_tension, density, viscosity)`](#ohnesorge) | Calculates the Ohnesorge number, which characterizes the relationship between viscous, inertial, and surface tension forces |
| [`Reynolds(v, diameter, fluid_density, air_viscosity)`](#reynolds) | Calculates the Reynolds number, which characterizes the ratio of inertial to viscous forces in a flow |
| [`Weber(velocity, nozzle_diameter, density, surface_tension)`](#weber) | Calculates the Weber number, which characterizes the ratio of inertial to surface tension forces |
| [`Knudsen(particle_diameter, free_mean_path)`](#knudsen) | Calculates the Knudsen number, which characterizes the ratio of the molecular mean free path to particle diameter |

---

## Detailed Function Documentation

### Dimensionless Numbers

#### <a id="ohnesorge"></a>`Ohnesorge(nozzle_diameter, surface_tension=0.072, density=1000, viscosity=0.001)`

**Purpose:** Calculates the Ohnesorge number (Oh).

**Parameters:**
- `nozzle_diameter`: Diameter of the nozzle or orifice (m)
- `surface_tension`: Surface tension of the fluid (default: 0.072 N/m for water)
- `density`: Density of the fluid (default: 1000 kg/m³ for water)
- `viscosity`: Dynamic viscosity of the fluid (default: 0.001 Pa·s for water)

**Returns:** Ohnesorge number (dimensionless)

**Description:** The Ohnesorge number is a dimensionless number that relates the viscous forces to inertial and surface tension forces. It is particularly important in atomization and droplet formation processes.

**Formula:**
Oh = μ / √(σ × ρ × D)

where:
- μ: dynamic viscosity (Pa·s)
- σ: surface tension (N/m)
- ρ: density (kg/m³)
- D: nozzle diameter (m)

**Applications:**
- Characterizing atomization quality
- Determining droplet size distributions
- Predicting spray regimes

**Typical ranges:**
- Oh < 0.1: Inertia-dominated atomization (good atomization)
- 0.1 < Oh < 1: Viscous effects become important
- Oh > 1: Viscous forces dominate (poor atomization)

---

#### <a id="reynolds"></a>`Reynolds(v, diameter, fluid_density=1.2, air_viscosity=1.72e-5)`

**Purpose:** Calculates the Reynolds number (Re).

**Parameters:**
- `v`: Characteristic velocity (m/s)
- `diameter`: Characteristic length scale, typically particle or tube diameter (m)
- `fluid_density`: Density of the fluid (default: 1.2 kg/m³ for air at STP)
- `air_viscosity`: Dynamic viscosity of the fluid (default: 1.72e-5 Pa·s for air)

**Returns:** Reynolds number (dimensionless)

**Description:** The Reynolds number is one of the most fundamental dimensionless numbers in fluid dynamics. It represents the ratio of inertial forces to viscous forces and is used to predict flow patterns in different fluid flow situations.

**Formula:**
Re = ρ × v × D / μ

where:
- ρ: fluid density (kg/m³)
- v: velocity (m/s)
- D: characteristic length (m)
- μ: dynamic viscosity (Pa·s)

**Flow regimes:**
- Re < 1: Stokes (creeping) flow - viscous forces dominate
- 1 < Re < 1000: Laminar flow
- 1000 < Re < 4000: Transitional flow
- Re > 4000: Turbulent flow

**Note:** For aerosol particles, the Reynolds number based on particle diameter is typically very small (Re << 1), indicating Stokes flow regime where viscous forces dominate.

---

#### <a id="weber"></a>`Weber(velocity, nozzle_diameter, density=1000, surface_tension=0.072)`

**Purpose:** Calculates the Weber number (We).

**Parameters:**
- `velocity`: Characteristic velocity (m/s)
- `nozzle_diameter`: Diameter of the nozzle or droplet (m)
- `density`: Density of the fluid (default: 1000 kg/m³ for water)
- `surface_tension`: Surface tension of the fluid (default: 0.072 N/m for water)

**Returns:** Weber number (dimensionless)

**Description:** The Weber number represents the ratio of inertial forces to surface tension forces. It is particularly important in studying droplet deformation, breakup, and coalescence.

**Formula:**
We = ρ × v² × D / σ

where:
- ρ: density (kg/m³)
- v: velocity (m/s)
- D: characteristic length (m)
- σ: surface tension (N/m)

**Applications:**
- Droplet breakup and atomization
- Bubble dynamics
- Impact and coalescence of droplets

**Regimes:**
- We << 1: Surface tension dominates - droplets remain spherical
- We ~ 1: Balance between inertia and surface tension
- We >> 12: Inertia dominates - droplets break up

**Critical value:** For droplet breakup, the critical Weber number is typically around 12-14, above which the droplet will fragment due to aerodynamic forces.

---

#### <a id="knudsen"></a>`Knudsen(particle_diameter, free_mean_path=66e-9)`

**Purpose:** Calculates the Knudsen number (Kn).

**Parameters:**
- `particle_diameter`: Diameter of the particle (m)
- `free_mean_path`: Mean free path of gas molecules (default: 66 nm for air at STP)

**Returns:** Knudsen number (dimensionless)

**Description:** The Knudsen number represents the ratio of the molecular mean free path to a characteristic length scale (particle diameter). It is crucial for determining whether continuum fluid dynamics can be applied or if molecular effects must be considered.

**Formula:**
Kn = 2 × λ / D

where:
- λ: mean free path of gas molecules (m)
- D: particle diameter (m)

**Flow regimes:**
- Kn < 0.01: Continuum regime - standard fluid dynamics apply
- 0.01 < Kn < 0.1: Slip flow regime - Cunningham correction needed
- 0.1 < Kn < 10: Transition regime - complex models required
- Kn > 10: Free molecular regime - molecular dynamics apply

**Applications in aerosol science:**
- Determining when slip correction (Cunningham correction) is needed
- Characterizing particle behavior in gases
- Assessing the validity of continuum assumptions

**Example:** For a 100 nm particle in air (λ = 66 nm), Kn ≈ 1.32, placing it in the transition regime where both continuum and molecular effects are important.

---

## Usage Notes

### Units

All functions expect SI units:
- Diameters: meters (m)
- Velocities: meters per second (m/s)
- Densities: kilograms per cubic meter (kg/m³)
- Viscosities: Pascal-seconds (Pa·s)
- Surface tensions: Newtons per meter (N/m)

### Default Values

The module provides sensible defaults for common fluids:
- **Water properties:** density = 1000 kg/m³, viscosity = 0.001 Pa·s, surface_tension = 0.072 N/m
- **Air properties:** density = 1.2 kg/m³, viscosity = 1.72e-5 Pa·s
- **Mean free path:** 66 nm (for air at standard temperature and pressure)

### Typical Applications

These dimensionless numbers are commonly used together:

1. **Atomization and spray processes:** Ohnesorge and Weber numbers
2. **Particle motion in gases:** Reynolds and Knudsen numbers
3. **Droplet dynamics:** Weber and Reynolds numbers
4. **Aerosol behavior:** Knudsen number is particularly important

### Dependencies

The module requires:
- NumPy (for numerical operations)

---

## References

- Ohnesorge, W. (1936). "Die Zerstaubung von Flussigkeiten durch Gase." *Zeitschrift fur angewandte Mathematik und Mechanik*, 16(4), 355-358.
- Reynolds, O. (1883). "An experimental investigation of the circumstances which determine whether the motion of water shall be direct or sinuous, and of the law of resistance in parallel channels." *Philosophical Transactions of the Royal Society of London*, 174, 935-982.
- Weber, M. (1931). "Zur Dynamik der tropfbaren Flussigkeiten." *Zeitschrift fur angewandte Mathematik und Mechanik*, 11(2), 136-153.
- Knudsen, M. (1909). "Die Molekularstromung der Gase durch Rohren." *Annalen der Physik*, 333(10), 75-98.
- Hinds, W. C. (1999). *Aerosol Technology: Properties, Behavior, and Measurement of Airborne Particles*. John Wiley & Sons.

---

*Documentation generated for particle_technology key_figures module*