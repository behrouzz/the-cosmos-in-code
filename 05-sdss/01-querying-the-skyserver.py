"""The Cosmos in Code: Chapter 5, The Sloan Digital Sky Survey

Section: Querying the SkyServer
"""

# %%
from astroquery.sdss import SDSS

sql = """
SELECT TOP 5 objID, type, u, g, r, i, z
FROM PhotoObj
WHERE r BETWEEN 15 AND 15.01
"""

table = SDSS.query_sql(sql, data_release=20)
print(table)


# %%
from astroquery.sdss import SDSS

sql = """
SELECT p.objID, p.type, p.r, n.distance
FROM dbo.fGetNearbyObjEq(179.68929, -0.45438, 0.5) AS n
JOIN PhotoObj AS p ON p.objID = n.objID
ORDER BY n.distance
"""
table = SDSS.query_sql(sql, data_release=20)
table['distance'].info.format = '.3f'
print(table)
