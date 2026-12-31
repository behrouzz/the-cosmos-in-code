import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.gaia import Gaia

Gaia.MAIN_GAIA_TABLE = 'gaiadr4.gaia_source'

c = SkyCoord(ra=202.96, dec=55.19, unit='deg')
job = Gaia.cone_search_async(
    coordinate=c, radius=1*u.arcmin,
    columns=['source_id', 'ra', 'dec', 'phot_g_mean_mag'])
table = job.get_results()
table.round(6)
print(table)

from astropy.table import Table

ids = [5592257426113535104, 1041396979345990656, 5821630777344691584,
       5401795662560500352, 2206847865632483072]
labels = ['hot subdwarf', 'SB1 binary', 'eclipsing binary',
          'young star', 'bright star']
mine = Table([ids, labels], names=['id', 'label'])

query = """
SELECT m.id, m.label, g.phot_g_mean_mag, g.parallax
FROM tap_upload.mine AS m
JOIN gaiadr4.gaia_source AS g ON g.source_id = m.id
"""

job = Gaia.launch_job_async(query, upload_resource=mine,
                            upload_table_name='mine')
print(job.get_results())
