"""The Cosmos in Code: Chapter 8, Introduction to cosmology

Section: The expanding universe
"""

# %%
import numpy as np
import astropy.units as u
from astropy.constants import G, m_p

H0 = 67.66 * u.km / u.s / u.Mpc
rho_c = 3 * H0**2 / (8 * np.pi * G)
print(f'critical density: {rho_c.to(u.kg / u.m**3):.2e}')
n = (rho_c / m_p).to(u.m**-3).value
print(f'protons per cubic metre: {n:.1f}')


# %%
import numpy as np
from scipy.integrate import quad

hubble_time = 14.45                    # 1/H0 in billions of years
Om, Ode, Or = 0.3097, 0.6889, 0.000091

def integrand(a):
    return 1 / np.sqrt(Or / a**2 + Om / a + Ode * a**2)

age, error = quad(integrand, 0, 1)
print(f'Age of the Universe: {age * hubble_time:.2f} billion years')
