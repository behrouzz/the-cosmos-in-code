"""The Cosmos in Code: Chapter 4, Gaia DR4

Section: Gaia DR4 and the Gaia Archive
"""

# %%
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


# %%
query = """
SELECT
    phot_variable_flag,
    phot_variable_score,
    phot_variable_best_class
FROM gaiadr4.gaia_source
WHERE source_id = 5821630777344691584
"""
print(Gaia.launch_job_async(query).get_results())


# %%
ra, dec = 202.96, 55.19

query = f"""
SELECT
    source_id, ra, dec, parallax, radial_velocity,
    DISTANCE(POINT(ra, dec), POINT({ra}, {dec})) AS dist
FROM gaiadr4.gaia_source
WHERE
    radial_velocity IS NOT NULL
    AND parallax > 50
    AND CONTAINS(POINT(ra, dec), CIRCLE({ra}, {dec}, 10)) = 1
ORDER BY dist
"""

job = Gaia.launch_job_async(query)
table = job.get_results()
table.round(4)
print(table)


# %%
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
