import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.simbad import Simbad

center = SkyCoord(ra=101.28717, dec=-16.71611, unit='deg')   # Sirius
simbad = Simbad()
simbad.add_votable_fields('otype', 'V')
table = simbad.query_region(center, radius=2 * u.deg,
                            criteria="otype = 'V*..' AND V < 9")
table['V'].info.format = '.2f'
print(table['main_id', 'otype', 'V'])
