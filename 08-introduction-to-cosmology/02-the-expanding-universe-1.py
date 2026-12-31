import numpy as np
import astropy.units as u
from astropy.constants import G, m_p

H0 = 67.66 * u.km / u.s / u.Mpc
rho_c = 3 * H0**2 / (8 * np.pi * G)
print(f'critical density: {rho_c.to(u.kg / u.m**3):.2e}')
n = (rho_c / m_p).to(u.m**-3).value
print(f'protons per cubic metre: {n:.1f}')
