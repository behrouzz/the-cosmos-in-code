from astroquery.sdss import SDSS

sql = """
SELECT TOP 8 programname, COUNT(*) AS n
FROM spAll
WHERE specprimary = 1
GROUP BY programname
ORDER BY n DESC
"""
print(SDSS.query_sql(sql, data_release=20))
