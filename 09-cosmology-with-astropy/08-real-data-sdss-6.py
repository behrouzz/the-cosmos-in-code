from astroquery.sdss import SDSS

sql = """
SELECT s.z, p.dered_r, p.petroR50_r
FROM SpecObj AS s
JOIN PhotoObj AS p ON s.bestObjID = p.objID
WHERE
    s.class = 'GALAXY'
    AND s.specObjID % 200 = 0
    AND s.zWarning = 0
    AND s.z BETWEEN 0.01 AND 0.3
    AND p.dered_r BETWEEN 0 AND 17.77
    AND p.petroR50_r > 0
"""
galaxies = SDSS.query_sql(sql, data_release=20)
print(len(galaxies))
print(galaxies[:3])

import numpy as np
from astropy.cosmology import Planck18 as cosmo

z = np.array(galaxies['z'])
M = np.array(galaxies['dered_r']) - cosmo.distmod(z).value
print(f'median absolute magnitude: {np.median(M):.2f}')

sql = """
SELECT z
FROM SpecObj
WHERE
    class = 'QSO'
    AND specObjID % 200 = 0
    AND zWarning = 0
"""
quasars = SDSS.query_sql(sql, data_release=20)
zq = np.array(quasars['z'])
print(len(zq), f'{np.median(zq):.2f}', f'{zq.max():.2f}')
