from astroquery.sdss import SDSS

sql = """
SELECT class, z, dered_u, dered_g, dered_r, dered_i
FROM SpecPhoto
WHERE
    specObjID % 300 = 0
    AND zWarning = 0
    AND dered_r < 19
"""
colors = SDSS.query_sql(sql, data_release=20)
print(len(colors))
print(colors[:5])
