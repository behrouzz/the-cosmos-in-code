import astropy.units as u
from astropy.cosmology import Planck18 as cosmo

size = 10 * u.kpc                      # the size of the galaxy
for z in (1, 1.6, 5, 10):
    dc = cosmo.comoving_distance(z)
    da = cosmo.angular_diameter_distance(z)
    angle = (size / da).to(u.arcsec, u.dimensionless_angles())
    print(f'z = {z:4}:  D_C = {dc:5.0f},  D_A = {da:5.0f},  '
          f'angle = {angle:.2f}')
