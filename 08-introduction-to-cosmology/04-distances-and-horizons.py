"""The Cosmos in Code: Chapter 8, Introduction to cosmology

Section: Distances and horizons
"""

# %%
import numpy as np
from scipy.integrate import quad

c = 299792.458                         # speed of light, km/s
H0 = 67.66                             # km/s/Mpc
Om, Ode, Or = 0.3097, 0.6889, 0.000091

def E(z):
    return np.sqrt(Or * (1 + z)**4 + Om * (1 + z)**3 + Ode)

def comoving_distance(z):
    integral, error = quad(lambda x: 1 / E(x), 0, z)
    return c / H0 * integral           # Mpc

def light_travel_distance(z):
    f = lambda a: 1 / np.sqrt(Or / a**2 + Om / a + Ode * a**2)
    integral, error = quad(f, 1 / (1 + z), 1)
    return c / H0 * integral           # Mpc

for z in (0.0948, 2.28):
    dc = comoving_distance(z)
    dl, da = dc * (1 + z), dc / (1 + z)
    dt = light_travel_distance(z)
    print(f'z = {z}')
    print(f'    cz/H0 = {c * z / H0:6.0f} Mpc,  D_C = {dc:6.0f} Mpc')
    print(f'    D_L   = {dl:6.0f} Mpc,  D_A = {da:6.0f} Mpc')
    print(f'    light-travel distance = {dt:6.0f} Mpc')


# %%
mpc_to_glyr = 3.2616e-3                # 1 Mpc in billions of light years
horizon = comoving_distance(np.inf)
print(f'particle horizon: {horizon:.0f} Mpc '
      f'= {horizon * mpc_to_glyr:.1f} billion light years')
