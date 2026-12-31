from astroquery.sdss import SDSS

sql = """
SELECT TOP 5 objID, type, u, g, r, i, z
FROM PhotoObj
WHERE r BETWEEN 15 AND 15.01
"""

table = SDSS.query_sql(sql, data_release=20)
print(table)
