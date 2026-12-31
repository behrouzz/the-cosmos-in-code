import astropy.units as u
from astropy.coordinates import SkyCoord

c = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg, frame='icrs')
print(c)

betelgeuse = SkyCoord(88.79294, 7.40706, unit='deg')
rigel = SkyCoord(78.63447, -8.20164, unit='deg')
sep = betelgeuse.separation(rigel)
print(sep)
print(sep.deg)
