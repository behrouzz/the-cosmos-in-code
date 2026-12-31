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

near = sep < 1 * u.deg
print(near)
print(stars[near])
