"""The Cosmos in Code: Chapter 2, Astropy fundamentals

Section: Coordinates
"""

# %%
import astropy.units as u
from astropy.coordinates import SkyCoord

c = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg, frame='icrs')
print(c)


# %%
c2 = SkyCoord('06h45m08.92s', '-16d42m58.0s', frame='icrs')
print(c2)


# %%
c3 = SkyCoord(101.28717, -16.71611, unit='deg')
print(c3)


# %%
print(c.ra, c.dec)


# %%
print(c.ra.deg, c.dec.deg)
print(c.ra.hour)


# %%
print(c.to_string('hmsdms'))
print(c.to_string('hmsdms', sep=':', precision=1))


# %%
g = c.galactic
print(g)
print(g.l.deg, g.b.deg)


# %%
betelgeuse = SkyCoord(88.79294, 7.40706, unit='deg')
rigel = SkyCoord(78.63447, -8.20164, unit='deg')
sep = betelgeuse.separation(rigel)
print(sep)
print(sep.deg)


# %%
import numpy as np

ra = np.array([10.0, 10.1, 250.3])
dec = np.array([41.2, 41.3, -12.0])
stars = SkyCoord(ra=ra, dec=dec, unit='deg')
center = SkyCoord(10.68, 41.27, unit='deg')

sep = stars.separation(center)
print(sep.deg.round(3))


# %%
near = sep < 1 * u.deg
print(near)
print(stars[near])


# %%
s = SkyCoord.from_name('Sirius')
print(s)


# %%
from astropy.coordinates import EarthLocation, AltAz
from astropy.time import Time

paris = EarthLocation(lat=48.8575 * u.deg, lon=2.3514 * u.deg,
                      height=35 * u.m)
t = Time('2026-12-18 23:00:00', scale='utc')


# %%
frame = AltAz(obstime=t, location=paris)
aa = c.transform_to(frame)
print(f'Altitude: {aa.alt.deg:.2f} deg')
print(f'Azimuth:  {aa.az.deg:.2f} deg')


# %%
times = t - 5 * u.hour + np.arange(0, 13, 2) * u.hour
night = AltAz(obstime=times, location=paris)
alt = c.transform_to(night).alt

for ti, a in zip(times, alt):
    print(ti.iso[11:16], f'{a.deg:6.1f}')


# %%
from astropy.coordinates import Distance

sirius = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg,
                  distance=Distance(parallax=379.21 * u.mas))
print(sirius.distance)
print(sirius.distance.to(u.lyr))


# %%
print(sirius.cartesian)


# %%
print(sirius.galactocentric.x.to(u.kpc))


# %%
barnard = SkyCoord(
    ra=269.4521 * u.deg, dec=4.6934 * u.deg,
    distance=Distance(parallax=547.0 * u.mas),
    pm_ra_cosdec=-801.6 * u.mas / u.yr,
    pm_dec=10362.4 * u.mas / u.yr,
    radial_velocity=-110.5 * u.km / u.s,
    obstime=Time('J2000.0'))


# %%
import warnings
from erfa import ErfaWarning

with warnings.catch_warnings():
    warnings.simplefilter('ignore', ErfaWarning)
    later = barnard.apply_space_motion(new_obstime=Time('J2100.0'))

print(f'RA  {later.ra.deg:.4f} deg')
print(f'Dec {later.dec.deg:.4f} deg')


# %%
print(f'Moved {barnard.separation(later).arcmin:.2f} arcmin')
print(f'Distance {barnard.distance:.4f} -> {later.distance:.4f}')
print(f'Space velocity {barnard.velocity.norm():.1f}')
