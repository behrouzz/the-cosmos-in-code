"""The Cosmos in Code: Chapter 9, Cosmology with Astropy

Section: Volumes
"""

# %%
import astropy.units as u
from astropy.cosmology import Planck18 as cosmo

for z in [0.1, 0.2, 0.5, 1, 2.28, 6]:
    dc = cosmo.comoving_distance(z)
    v = cosmo.comoving_volume(z).to(u.Gpc**3)
    print(f'z = {z:4}: distance = {dc:4.0f}, volume = {v:7.2f}')


# %%
area = 10000 * u.deg**2                # a typical survey
dz = 0.01                              # width of the slice

for z in [0.05, 0.1, 0.5, 1, 2.28, 4, 6]:
    dv = cosmo.differential_comoving_volume(z) * area * dz
    t = cosmo.comoving_distance(z + dz) - cosmo.comoving_distance(z)
    print(f'z = {z:4}: thickness = {t:4.1f}, '
          f'volume = {dv.to(u.Gpc**3):.3f}')
