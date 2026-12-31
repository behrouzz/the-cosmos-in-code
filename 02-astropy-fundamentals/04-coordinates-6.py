import astropy.units as u
from astropy.coordinates import SkyCoord

c = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg, frame='icrs')
print(c)

print(c.to_string('hmsdms'))
print(c.to_string('hmsdms', sep=':', precision=1))
