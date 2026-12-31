"""The Cosmos in Code: Chapter 5, The Sloan Digital Sky Survey

Section: Spectra of the first four phases
"""

# %%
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


# %%
from astroquery.sdss import SDSS

sql = """
SELECT class, COUNT(*) AS n
FROM SpecObj
GROUP BY class
"""
print(SDSS.query_sql(sql, data_release=20))


# %%
from astroquery.sdss import SDSS

spectra = SDSS.get_spectra(plate=285, mjd=51930, fiberID=184,
                           data_release=20)
hdul = spectra[0]
print(len(hdul))
for i, hdu in enumerate(hdul[:4]):
    print(i, hdu.name, type(hdu).__name__)


# %%
coadd = hdul[1].data
print(coadd.columns.names)
print(len(coadd))


# %%
import matplotlib.pyplot as plt

wavelength = 10**coadd['loglam']        # angstrom
plt.plot(wavelength, coadd['flux'], color='0.6', lw=0.6, label='flux')
plt.plot(wavelength, coadd['model'], color='k', lw=1,
         label='best-fit model')
plt.xlabel('Observed wavelength (Å)')
plt.ylabel('Flux (10⁻¹⁷ erg s⁻¹ cm⁻² Å⁻¹)')
plt.legend()
plt.show()


# %%
from astropy.table import Table

lines = Table(hdul[3].data)
lines = lines[lines['LINEAREA'] > 5 * lines['LINEAREA_ERR']]
lines.sort('LINEAREA', reverse=True)
lines = lines['LINENAME', 'LINEWAVE', 'LINEZ', 'LINEEW'][:6]
lines['LINEWAVE'].info.format = '.1f'
lines['LINEZ'].info.format = '.5f'
lines['LINEEW'].info.format = '.1f'
print(lines)


# %%
import numpy as np

flux = coadd['flux']

# the H-alpha line: the highest point between 7100 and 7300 angstrom
window = (wavelength > 7100) & (wavelength < 7300)
peak = wavelength[window][np.argmax(flux[window])]
z = (peak - 6564.6) / 6564.6
print(f'H-alpha observed at {peak:.1f} A, z = {z:.4f}')


# %%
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


# %%
import matplotlib.pyplot as plt

for cls, color in [('GALAXY', 'tab:green'), ('STAR', 'tab:red'),
                   ('QSO', 'tab:blue')]:
    s = colors[colors['class'] == cls]
    plt.scatter(s['dered_g'] - s['dered_r'], s['dered_u'] - s['dered_g'],
                s=2, alpha=0.5, color=color, label=cls)
plt.xlim(-0.6, 2.0)
plt.ylim(-0.6, 3.5)
plt.xlabel('g − r')
plt.ylabel('u − g')
plt.legend(markerscale=6)
plt.show()
