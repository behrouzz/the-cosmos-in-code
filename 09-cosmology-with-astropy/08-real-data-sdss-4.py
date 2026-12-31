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

counts, edges = np.histogram(z, bins=np.arange(0, 0.31, 0.05))
for n, z1, z2 in zip(counts, edges[:-1], edges[1:]):
    print(f'{z1:.2f} < z < {z2:.2f}: {n:5d} galaxies')
