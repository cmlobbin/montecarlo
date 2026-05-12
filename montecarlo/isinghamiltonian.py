import networkx as nx
import numpy as np
from .bitstring import BitString


class IsingHamiltonian:
    def __init__(self, G):
        self.G = G
        self.mus = np.zeros(G.number_of_nodes())

    def energy(self, bs: BitString):
        energy = 0
        
        for e in self.G.edges:
            i = e[0]
            j = e[1]

            if bs.config[i] == 1:
                s_i = 1
            else: s_i = -1

            if bs.config[j] == 1:
                s_j = 1
            else: s_j = -1

            energy_contribution = self.G.edges[e]['weight'] * s_i * s_j

            energy += energy_contribution

        for i in self.G.nodes:
            if bs.config[i] == 1:
                s_i = 1
            else: s_i = -1
            energy_contribution = self.mus[i] * s_i

            energy += energy_contribution

        return energy
    
    def set_mu(self, mus:np.array):
        self.mus = mus


    def compute_average_values(self, T:int):
        E  = 0.0
        M  = 0.0
        Z  = 0.0
        EE = 0.0
        MM = 0.0
        bs = BitString(self.G.number_of_nodes())

        for i in range(0, 2**bs.N):
            bs.set_integer_config(i)
            E += np.exp((-1/T)*self.energy(bs))*self.energy(bs)
            Z += np.exp((-1/T)*self.energy(bs))
            m = bs.on() - bs.off()
            M += np.exp((-1/T)*self.energy(bs))*m
            EE += np.exp((-1/T)*self.energy(bs))*(self.energy(bs)**2)
            MM += np.exp((-1/T)*self.energy(bs))*(m**2)
        E = E/Z
        M = M/Z
        EE = EE/Z
        MM = MM/Z
        HC = (EE - (E**2))*(T**(-2))
        MS = (MM - (M**2))*(T**(-1))
        


        return E, M, HC, MS
    
