from setuptools import setup, find_packages

setup(
    name="particle_technology",
    version="0.1",
    packages=find_packages(),
    package_dir={"particle_technology": "./particle_technology"},
    py_modules=[
        "aerosol_mechanics",
        "key_figures",
        "thermodynamics"
    ]
)