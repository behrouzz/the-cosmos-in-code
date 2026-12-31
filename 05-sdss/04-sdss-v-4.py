from astroquery.sdss import SDSS

sql = """
SELECT TOP 5 sdss_id, field, mjd, catalogid, z, sn_median_all
FROM spAll
WHERE
    class = 'QSO'
    AND subclass = 'BROADLINE'
    AND z BETWEEN 2.2 AND 2.4
    AND zwarning = 0
    AND specprimary = 1
ORDER BY sn_median_all DESC
"""
quasars = SDSS.query_sql(sql, data_release=20)
quasars['sn_median_all'].info.format = '.1f'
print(quasars)
