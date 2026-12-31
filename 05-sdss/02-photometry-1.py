from astroquery.sdss import SDSS

sql = """
SELECT
    objID, type, run, rerun, camcol, field,
    psfMag_r, modelMag_r, cModelMag_r, extinction_r, dered_r
FROM PhotoObj
WHERE objID = 1237648720693755918
"""
t = SDSS.query_sql(sql, data_release=20)
for name in t.colnames:
    print(f'{name:12s} {t[name][0]}')
