"""The Cosmos in Code: Chapter 8, Introduction to cosmology

Section: A short history of the Universe
"""

# %%
import numpy as np
from scipy.integrate import quad

hubble_time = 14.45                    # 1/H0 in billions of years
Om, Ode, Or = 0.3097, 0.6889, 0.000091
T0 = 2.7255                            # K

def age(z):
    a = 1 / (1 + z)
    f = lambda x: 1 / np.sqrt(Or / x**2 + Om / x + Ode * x**2)
    integral, error = quad(f, 0, a)
    return integral * hubble_time      # billions of years

for z in (3400, 1100, 20, 6, 2.28, 0.0948, 0):
    print(f'z = {z:7.4g}: age = {age(z) * 1000:8.2f} million years, '
          f'T = {T0 * (1 + z):7.1f} K')
