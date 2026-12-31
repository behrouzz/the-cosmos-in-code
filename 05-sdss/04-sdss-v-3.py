from astroquery.sdss import SDSS

sql = """
SELECT class, COUNT(*) AS n
FROM spAll
WHERE
    specprimary = 1
    AND programname NOT LIKE 'ops%'
    AND programname != 'open_fiber'
GROUP BY class
"""
print(SDSS.query_sql(sql, data_release=20))
