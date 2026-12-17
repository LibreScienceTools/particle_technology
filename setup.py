from setuptools import setup, find_packages

setup(
    name="particle_technology",
    version="0.1",
    packages=["particle_technology"],
    package_dir={"particle_technology": "."},
    py_modules=[
        "aerosol_mechanics"
    ]
)