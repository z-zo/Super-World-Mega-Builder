'Perlin noise for procedural generation'

import numpy as np
from perlin_noise import PerlinNoise

class worldChef:
    def __init__ (self, size: int = 256, seed: int = None):
        #args: size = size of the map (size x size)
        #seed = seed generator (for reproduce in future)

        self.sizee = size
        self.seed = seed if seed is not None else np.random.randint(0,100000)
        np.random.seed(self.seed)

        #now the noise

        self.noise1 = PerlinNoise(octave=1, seed=self.seed) # wide detail, fine noise
        self.noise2 = PerlinNoise(octave=5, seed=self.seed +1) #mid plane noise
        self.noise3 = PerlinNoise(octave=10, seed=self.seed +2) # sharp detail, also fine noise

