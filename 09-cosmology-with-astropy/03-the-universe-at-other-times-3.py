from astropy.cosmology import Planck18 as cosmo

for z in [0, 0.0948, 1, 2.28]:
    print(f'z = {z:6.4f}  H = {cosmo.H(z):.1f}')

import astropy.units as u

print(f'CMB temperature at z = 1100: {cosmo.Tcmb(1100):.0f}')
for z in [0, 2.28]:
    rho = cosmo.critical_density(z).to(u.kg / u.m**3)
    print(f'critical density at z = {z}: {rho:.2e}')
