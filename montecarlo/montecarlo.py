import random
import numpy as np
from .bitstring import BitString


class MonteCarlo:
    
    def __init__(self, ham):
        self.ham = ham

    def run(self, T, n_samples, n_burn):
        # E and M needs to be arrays/lists
        # n_samples is number of montecarlo steps
        # n_burn is inital number of steps we will discard at beginning of simulation only start recording values after finishing n_burn steps

        E_values = []
        M_values = []

        number_of_bits = self.ham.G.number_of_nodes()
        alpha = BitString(number_of_bits)
        alpha.set_integer_config(random.randint(0, (2**alpha.N) - 1))
        energy_current = self.ham.energy(alpha)
                                 
                                 
        for step in range(n_samples):
        
            for i in range(number_of_bits):
                alpha.flip_site(i)
                energy_updated = self.ham.energy(alpha)
                delta_E = energy_updated - energy_current

                if delta_E <= 0:
                        energy_current = energy_updated
                else:
                  probability = np.exp((-1/T)*delta_E)

                  if probability > random.random():
                       energy_current = energy_updated
                  else: alpha.flip_site(i)   

            if step >= n_burn:
             E_values.append(energy_current)
             M_values.append(alpha.on() - alpha.off())

        return E_values, M_values
