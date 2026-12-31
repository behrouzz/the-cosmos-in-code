"""The Cosmos in Code: Chapter 9, Cosmology with Astropy

Section: Ages and lookback times
"""

# %%
from astropy.cosmology import Planck18 as cosmo

for z in [0.0948, 1, 2.28, 6]:
    a = cosmo.scale_factor(z)
    age = cosmo.age(z).value
    lookback = cosmo.lookback_time(z).value
    print(f'z = {z:6.4f}  a = {a:.4f}  age = {age:6.3f} Gyr'
          f'  lookback = {lookback:6.3f} Gyr')

print(f'z = 1100: age = {cosmo.age(1100).to("kyr"):.0f}')
