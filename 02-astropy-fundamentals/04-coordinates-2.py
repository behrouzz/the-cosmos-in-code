import astropy.units as u
from astropy.coordinates import SkyCoord

c = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg, frame='icrs')
print(c)

c2 = SkyCoord('06h45m08.92s', '-16d42m58.0s', frame='icrs')
print(c2)
