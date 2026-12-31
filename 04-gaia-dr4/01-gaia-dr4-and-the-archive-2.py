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

query = """
SELECT
    phot_variable_flag,
    phot_variable_score,
    phot_variable_best_class
FROM gaiadr4.gaia_source
WHERE source_id = 5821630777344691584
"""
print(Gaia.launch_job_async(query).get_results())
