import astropy.units as u
from astropy.cosmology import Planck18 as cosmo

for z in [0.1, 0.2, 0.5, 1, 2.28, 6]:
    dc = cosmo.comoving_distance(z)
    v = cosmo.comoving_volume(z).to(u.Gpc**3)
    print(f'z = {z:4}: distance = {dc:4.0f}, volume = {v:7.2f}')
