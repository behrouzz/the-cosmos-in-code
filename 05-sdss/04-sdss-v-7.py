from astroquery.sdss import SDSS

sql = """
SELECT sdss_id, teff, logg, fe_h
FROM aspcap_apogee_star
WHERE
    flag_bad = 0
    AND snr > 100
    AND sdss_id % 40 = 0
"""
stars = SDSS.query_sql(sql, data_release=20)
print(len(stars))
