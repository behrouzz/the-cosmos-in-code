from astroquery.sdss import SDSS

sql = """
SELECT
    specObjID, bestObjID, plate, mjd, fiberID,
    class, subClass, z, zErr, zWarning
FROM SpecObj
WHERE bestObjID = 1237648720693755918
"""
t = SDSS.query_sql(sql, data_release=20)
for name in t.colnames:
    print(f'{name:10s} {t[name][0]}')
