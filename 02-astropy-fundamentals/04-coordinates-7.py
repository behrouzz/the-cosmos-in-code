import astropy.units as u
from astropy.coordinates import SkyCoord

c = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg, frame='icrs')
print(c)

g = c.galactic
print(g)
print(g.l.deg, g.b.deg)
