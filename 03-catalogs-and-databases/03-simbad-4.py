import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.simbad import Simbad

center = SkyCoord(ra=101.28717, dec=-16.71611, unit='deg')   # Sirius
table = Simbad.query_region(center, radius=0.5 * u.deg)
print(len(table))
print(table['main_id', 'ra', 'dec'][:5])
