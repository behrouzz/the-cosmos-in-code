import astropy.units as u
from astropy.cosmology import Planck18 as cosmo, z_at_value

print(z_at_value(cosmo.age, 1 * u.Gyr))
print(z_at_value(cosmo.lookback_time, 10 * u.Gyr))
print(z_at_value(cosmo.luminosity_distance, 1000 * u.Mpc))

print(f'{cosmo.age(-0.5):.2f}')
