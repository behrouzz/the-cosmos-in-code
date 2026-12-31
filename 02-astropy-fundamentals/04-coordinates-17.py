import astropy.units as u
from astropy.coordinates import SkyCoord

c = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg, frame='icrs')
print(c)

from astropy.coordinates import Distance

sirius = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg,
                  distance=Distance(parallax=379.21 * u.mas))
print(sirius.distance)
print(sirius.distance.to(u.lyr))

print(sirius.galactocentric.x.to(u.kpc))
