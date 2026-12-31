import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.vizier import Vizier

m67 = SkyCoord(ra=132.846, dec=11.814, unit='deg')
result = Vizier.query_region(m67, radius=1 * u.arcmin, catalog='II/246')
print(result)
table = result[0]
print(table.colnames[:7])
