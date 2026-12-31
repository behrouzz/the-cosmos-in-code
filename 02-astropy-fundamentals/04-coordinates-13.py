import astropy.units as u
from astropy.coordinates import SkyCoord

c = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg, frame='icrs')
print(c)

from astropy.coordinates import EarthLocation, AltAz
from astropy.time import Time

paris = EarthLocation(lat=48.8575 * u.deg, lon=2.3514 * u.deg,
                      height=35 * u.m)
t = Time('2026-12-18 23:00:00', scale='utc')

frame = AltAz(obstime=t, location=paris)
aa = c.transform_to(frame)
print(f'Altitude: {aa.alt.deg:.2f} deg')
print(f'Azimuth:  {aa.az.deg:.2f} deg')
