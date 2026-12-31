import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.ipac.irsa import Irsa

m67 = SkyCoord(ra=132.846, dec=11.814, unit='deg')
table = Irsa.query_region(m67, catalog='allwise_p3as_psd',
                          spatial='Cone', radius=30 * u.arcsec)
print(table['designation', 'w1mpro', 'w2mpro', 'w3mpro', 'w4mpro'])
