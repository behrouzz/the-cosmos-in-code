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

import matplotlib.pyplot as plt

zz = np.linspace(0.01, 0.3, 100)
plt.scatter(z, M, s=1, alpha=0.3)
plt.plot(zz, 17.77 - cosmo.distmod(zz).value, color='tab:red',
         label='limit r = 17.77')
plt.plot(0.09484, -21.49, '*', color='k', ms=12,
         label='our example galaxy')
plt.gca().invert_yaxis()
plt.xlabel('Redshift z')
plt.ylabel('Absolute magnitude M_r')
plt.legend()
plt.show()
