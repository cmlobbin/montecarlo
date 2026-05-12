"""Provide the primary functions."""
import numpy as np
import math      
import copy as cp       


class BitString:
    """
    Simple class to implement a config of bits
    """
    def __init__(self, N):
        self.N = N
        self.config = np.zeros(N, dtype=int) 

    def __repr__(self):
        out = ""
        for i in self.config:
            out += str(i)
        return out

    def __eq__(self, other):        
        return all(self.config == other.config)
    
    def __len__(self):
        return len(self.config)

    def on(self):

        'Return number of bits that are on'
       
        number_on = 0
        for i in self.config:
            if i == 1:
                number_on += 1
        return number_on

    def off(self):

        'Return number of bits that are off'
        
        number_off = 0
        for i in self.config:
            if i == 0:
                number_off += 1
        return number_off

    def flip_site(self,i):
        """
        Flip the bit at site i
        """
        if self.config[i] == 1:
            self.config[i] = 0
        else:
            self.config[i] = 1
    
    def integer(self):
        """
        Return the decimal integer corresponding to BitString
        """
        decimal_int = 0
        for i in range(self.N):
            decimal_int += self.config[i]*2**(self.N - 1 - i)
        return decimal_int



    def set_config(self, s:list[int]):
        """
        Set the config from a list of integers
        """
        self.config = s

    def set_integer_config(self, dec:int):
        """
        convert a decimal integer to binary
    
        Parameters
        ----------
        dec    : int
            input integer
            
        Returns
        -------
        Bitconfig
        """
        binary = np.zeros(self.N, dtype=int)
        quotient = dec   
        for i in range(self.N):
            quotient_current = quotient // 2
            remainder = quotient % 2
            binary[self.N - 1 -i ] = remainder
            quotient = quotient_current
        self.config = binary


