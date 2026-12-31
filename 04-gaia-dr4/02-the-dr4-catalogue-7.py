from astroquery.gaia import Gaia

query = """
SELECT
    source_id, ra, dec, parallax, pmra, pmdec,
    phot_g_mean_mag, bp_rp, ruwe
FROM gaiadr4.gaia_source
WHERE
    CONTAINS(POINT(ra, dec), CIRCLE(56.75, 24.12, 3)) = 1
    AND parallax BETWEEN 6 AND 9
    AND parallax_over_error > 10
"""

stars = Gaia.launch_job_async(query).get_results()
stars.write('pleiades_dr4.ecsv', format='ascii.ecsv', overwrite=True)
print(len(stars))

import numpy as np

dpm = np.hypot(stars['pmra'] - 20.0, stars['pmdec'] + 45.5)
members = stars[dpm < 5]
print(len(members), np.median(members['parallax']))

query = """
SELECT objid, ra, dec, r
FROM external.sdssdr13_photoprimary
WHERE
    CONTAINS(POINT(ra, dec), CIRCLE(179.689, -0.454, 0.0333)) = 1
"""
sdss = Gaia.launch_job_async(query).get_results()
sdss['objid'] = sdss['objid'].astype(str)
print(len(sdss))

query = """
SELECT
    s.objid, g.source_id,
    DISTANCE(POINT(s.ra, s.dec), POINT(g.ra, g.dec)) * 3600 AS sep
FROM tap_upload.sdss AS s
JOIN gaiadr4.gaia_source AS g
    ON DISTANCE(POINT(s.ra, s.dec), POINT(g.ra, g.dec)) < 1.0 / 3600
"""
match = Gaia.launch_job_async(query, upload_resource=sdss,
                              upload_table_name='sdss').get_results()
print(len(match), np.median(match['sep']))
