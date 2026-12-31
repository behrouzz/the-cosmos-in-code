from astroquery.sdss import SDSS

sql = """
SELECT class, COUNT(*) AS n
FROM spAll
WHERE specprimary = 1
GROUP BY class
"""
print(SDSS.query_sql(sql, data_release=20))
