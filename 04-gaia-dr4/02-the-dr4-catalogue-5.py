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

query = """
SELECT TOP 6
    gaia_black_hole_name, source_id, period, m1, m2, phot_g_mean_mag
FROM gaiadr4.bh_two_body_orbit
WHERE gaia_black_hole_name IS NOT NULL
ORDER BY m2 DESC
"""
job = Gaia.launch_job_async(query, output_format='csv')
bh = job.get_results()
bh.round(2)
print(bh)
