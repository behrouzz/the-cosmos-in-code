import astropy.units as u
from astropy.coordinates import SkyCoord

c = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg, frame='icrs')
print(c)

from astropy.coordinates import EarthLocation, AltAz
from astropy.time import Time

paris = EarthLocation(lat=48.8575 * u.deg, lon=2.3514 * u.deg,
                      height=35 * u.m)
t = Time('2026-12-18 23:00:00', scale='utc')

from astropy.coordinates import Distance

sirius = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg,
                  distance=Distance(parallax=379.21 * u.mas))
print(sirius.distance)
print(sirius.distance.to(u.lyr))

barnard = SkyCoord(
    ra=269.4521 * u.deg, dec=4.6934 * u.deg,
    distance=Distance(parallax=547.0 * u.mas),
    pm_ra_cosdec=-801.6 * u.mas / u.yr,
    pm_dec=10362.4 * u.mas / u.yr,
    radial_velocity=-110.5 * u.km / u.s,
    obstime=Time('J2000.0'))

import warnings
from erfa import ErfaWarning

with warnings.catch_warnings():
    warnings.simplefilter('ignore', ErfaWarning)
    later = barnard.apply_space_motion(new_obstime=Time('J2100.0'))

print(f'RA  {later.ra.deg:.4f} deg')
print(f'Dec {later.dec.deg:.4f} deg')

print(f'Moved {barnard.separation(later).arcmin:.2f} arcmin')
print(f'Distance {barnard.distance:.4f} -> {later.distance:.4f}')
print(f'Space velocity {barnard.velocity.norm():.1f}')
