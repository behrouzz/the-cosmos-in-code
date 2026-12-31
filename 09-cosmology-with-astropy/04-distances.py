"""The Cosmos in Code: Chapter 9, Cosmology with Astropy

Section: Distances
"""

# %%
import astropy.units as u
from astropy.cosmology import Planck18 as cosmo

size = 10 * u.kpc                      # the size of the galaxy
for z in (1, 1.6, 5, 10):
    dc = cosmo.comoving_distance(z)
    da = cosmo.angular_diameter_distance(z)
    angle = (size / da).to(u.arcsec, u.dimensionless_angles())
    print(f'z = {z:4}:  D_C = {dc:5.0f},  D_A = {da:5.0f},  '
          f'angle = {angle:.2f}')


# %%
import astropy.units as u
from astropy.cosmology import Planck18 as cosmo

z = 0.09484                       # our example galaxy
r_mag = 16.77                     # dereddened r magnitude (Chapter 5)

dl = cosmo.luminosity_distance(z)
dm = cosmo.distmod(z)
M = r_mag - dm.value
da = cosmo.angular_diameter_distance(z)
scale = cosmo.kpc_proper_per_arcmin(z)
size = 15 * u.arcsec * scale

print(f'luminosity distance       : {dl:.1f}')
print(f'distance modulus          : {dm:.2f}')
print(f'absolute magnitude M_r    : {M:.2f}')
print(f'angular diameter distance : {da:.1f}')
print(f'scale                     : {scale:.1f}')
print(f'size of 15 arcsec         : {size.to(u.kpc):.1f}')


# %%
import numpy as np
from astropy.cosmology import Planck18 as cosmo

horizon = cosmo.comoving_distance(np.inf)
print(f'{horizon:.0f} = {horizon.to("Glyr"):.1f}')
print(f'{cosmo.comoving_distance(1100).to("Glyr"):.1f}')
