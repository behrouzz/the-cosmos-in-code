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
