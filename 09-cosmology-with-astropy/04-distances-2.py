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
