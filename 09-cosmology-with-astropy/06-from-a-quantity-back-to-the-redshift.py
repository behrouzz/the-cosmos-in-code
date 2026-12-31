"""The Cosmos in Code: Chapter 9, Cosmology with Astropy

Section: From a quantity back to the redshift
"""

# %%
import astropy.units as u
from astropy.cosmology import Planck18 as cosmo, z_at_value

print(z_at_value(cosmo.age, 1 * u.Gyr))
print(z_at_value(cosmo.lookback_time, 10 * u.Gyr))
print(z_at_value(cosmo.luminosity_distance, 1000 * u.Mpc))


# %%
print(f'{cosmo.age(-0.5):.2f}')


# %%
for n in (0, 1, 2, 3, 10):
    a1, a2 = 2**n, 2**(n + 1)
    dt = cosmo.age(1 / a2 - 1) - cosmo.age(1 / a1 - 1)
    print(f'from {a1:4} to {a2:4} times its size today: {dt:.2f}')
