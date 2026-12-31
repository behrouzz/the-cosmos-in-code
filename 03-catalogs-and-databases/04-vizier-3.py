import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.vizier import Vizier

m67 = SkyCoord(ra=132.846, dec=11.814, unit='deg')
vizier = Vizier(columns=['2MASS', 'RAJ2000', 'DEJ2000', 'Jmag', 'Kmag'],
                column_filters={'Kmag': '<9'},
                row_limit=-1)
table = vizier.query_region(m67, radius=15 * u.arcmin,
                            catalog='II/246')[0]
print(len(table))
print(table[:5])
