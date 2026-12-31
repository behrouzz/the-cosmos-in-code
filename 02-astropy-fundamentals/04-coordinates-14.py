import astropy.units as u
from astropy.coordinates import SkyCoord

c = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg, frame='icrs')
print(c)

import numpy as np

ra = np.array([10.0, 10.1, 250.3])
dec = np.array([41.2, 41.3, -12.0])
stars = SkyCoord(ra=ra, dec=dec, unit='deg')
center = SkyCoord(10.68, 41.27, unit='deg')

sep = stars.separation(center)
print(sep.deg.round(3))

from astropy.coordinates import EarthLocation, AltAz
from astropy.time import Time

paris = EarthLocation(lat=48.8575 * u.deg, lon=2.3514 * u.deg,
                      height=35 * u.m)
t = Time('2026-12-18 23:00:00', scale='utc')

times = t - 5 * u.hour + np.arange(0, 13, 2) * u.hour
night = AltAz(obstime=times, location=paris)
alt = c.transform_to(night).alt

for ti, a in zip(times, alt):
    print(ti.iso[11:16], f'{a.deg:6.1f}')
