# Particle Technology Repository

## Description

This repository contains a library of functions, which implement equation useful in particle technology. For example, in the submodule "aerosol_mechanics" the function "drag_force_stokes" implements the equation for the Stoke's drag of a particle. Also necessary and common key figures like the (particle) Reynolds or Weber number are implemented within the "key_figures" submodule.

I wrote this code during my PhD. Because I use a lot of open source software during my PhD and privately, this repository is my contribution to the open source community.

The repository is structured as follows: In the "particle_technolgy" you find the submodules containing the implementation of particle related equations. The root directory contains the files necessary to install this repository as a editable python module. For this reason, the root directory contains a "setup.py" file for the installation with the python module "setuptools". Additionally, you find a installation script called "install_package.ps1" in the root directory.

The installation as editable module allows you to edit the modules and all changes applied and can be used without having to install the module for every change. Hence, this repository can be used and changed quickly to fit your needs.

The documentation for the functions (equations) of each submodule are found in [/docs](docs/). In this README there is only an overview and description of the submodules.

## Installation

Run the installation script

`./install_package.ps1`

if you have a windows machine or run

`pip install -e . --config-setting editable_mode=strict`

After succesfull installation, you can use the module in any python file with

`import particle_technology`

or use the submodule directly with

`import particle_technology.aerosol_mechanics`.

Instead of "aerosol_mechanics", you can use any other submodule.

All functions are tested when implemented by comparing the results with examples or data found in the related literature.

## Submodules

## Overview

- aerosol_mechanics
- key_figures

The "aerosol_mechanics" contains implementation of aerosol related equations like Stoke's drag, particle/droplet evaporation for free molecular as well as continous regime. A lot of equation are taken form Hinds' Book "Aerosol Technology" (ISBN: 0471194107). Find a full documentation in [/docs/aerosol_mechanics.md](./docs/aerosol_mechanics.md).

The "key_figures" submodule contains implementation of key figures like Reynolds number or Weber number. Find the documentation in [/docs/key_figures.md](/docs/key_figures.md)