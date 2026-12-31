from astroquery.sdss import SDSS

sql = """
SELECT class, COUNT(*) AS n
FROM SpecObj
GROUP BY class
"""
print(SDSS.query_sql(sql, data_release=20))
