montecarlo
==============================
[//]: # (Badges)
[![GitHub Actions Build Status](https://github.com/REPLACE_WITH_OWNER_ACCOUNT/montecarlo/workflows/CI/badge.svg)](https://github.com/REPLACE_WITH_OWNER_ACCOUNT/montecarlo/actions?query=workflow%3ACI)
[![codecov](https://codecov.io/gh/REPLACE_WITH_OWNER_ACCOUNT/montecarlo/branch/main/graph/badge.svg)](https://codecov.io/gh/REPLACE_WITH_OWNER_ACCOUNT/montecarlo/branch/main)


A Python package to implement montecarlo simulations.

Instructions:
To use this package, clone the repository and ensure that the BitString class, Ising Hamiltonian class, and MonteCarlo class are all installed. Note that the MonteCarlo class uses the BitString class and the Ising Hamiltonian class, so all three classes will need to be installed.

The classes also usually use the following packages:

numpy, networkx, matplotlib.pyplot (for graphing), and montecarlo (for when you are doing your montecarlo simulation)

You can use your BitString class to read a bitstring and return the number of bits that are on, the number of bits that are off, flip the bit at various sites, return the decimal integer that corresponds with the bitstring, set the configuration from a list of integers, and conver a decimal integer to binary.

Example code:

Here is some code that uses the BitString class and returns the energy in a graph.

def energy(bs: BitString, G: nx.Graph):
   energy = 0
    
    for e in G.edges:
        i = e[0]
        j = e[1]

        if bs.config[i] == 1:
            s_i = 1
        else: s_i = -1

        if bs.config[j] == 1:
            s_j = 1
        else: s_j = -1

        energy_contribution = G.edges[e]['weight'] * s_i * s_j

        energy += energy_contribution
        
    return energy


Here is an example command for using the montecarlo package:

run_T_scan(ham, conf, Tstep=.1, Tmax=10, n_mc_steps=2000, n_burn=100)

In your code, you will need to ensure that the proper packages are installed. From there, you can define your graph, provide the code with the amount of samples you'd like, and then run the montecarlo simulation. You can graph your results at the end, as well.

This code works with energy calculations and magnetization calculations.


### Copyright

Copyright (c) 2026, Christina Lobbin


#### Acknowledgements
 
Project based on the 
[Computational Molecular Science Python Cookiecutter](https://github.com/molssi/cookiecutter-cms) version 1.11.
