from astroquery.sdss import SDSS

sql = """
SELECT TOP 5 sdss_id, telescope, snr, teff, logg, fe_h
FROM aspcap_apogee_star
WHERE
    flag_bad = 0
    AND snr > 100
"""
stars = SDSS.query_sql(sql, data_release=20)
stars['snr'].info.format = '.0f'
stars['teff'].info.format = '.0f'
stars['logg'].info.format = '.2f'
stars['fe_h'].info.format = '.2f'
print(stars)
