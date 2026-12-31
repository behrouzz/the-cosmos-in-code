"""The Cosmos in Code: Chapter 5, The Sloan Digital Sky Survey

Section: SDSS-V: robots, quasars and the stars of the Milky Way
"""

# %%
from astroquery.sdss import SDSS

sql = """
SELECT class, COUNT(*) AS n
FROM spAll
WHERE specprimary = 1
GROUP BY class
"""
print(SDSS.query_sql(sql, data_release=20))


# %%
from astroquery.sdss import SDSS

sql = """
SELECT TOP 8 programname, COUNT(*) AS n
FROM spAll
WHERE specprimary = 1
GROUP BY programname
ORDER BY n DESC
"""
print(SDSS.query_sql(sql, data_release=20))


# %%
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


# %%
from astroquery.sdss import SDSS

sql = """
SELECT TOP 5 sdss_id, field, mjd, catalogid, z, sn_median_all
FROM spAll
WHERE
    class = 'QSO'
    AND subclass = 'BROADLINE'
    AND z BETWEEN 2.2 AND 2.4
    AND zwarning = 0
    AND specprimary = 1
ORDER BY sn_median_all DESC
"""
quasars = SDSS.query_sql(sql, data_release=20)
quasars['sn_median_all'].info.format = '.1f'
print(quasars)


# %%
from astropy.io import fits
from astropy.utils.data import download_file

field, mjd, catalogid = 104646, 59844, 27021597926478872
url = ('https://data.sdss.org/sas/dr20/spectro/boss/redux/v6_2_1/'
       f'spectra/daily/lite/{field // 1000:03d}XXX/{field:06d}/{mjd}/'
       f'spec-{field:06d}-{mjd}-{catalogid}.fits')
path = download_file(url, cache=True)

hdul = fits.open(path)
print([hdu.name for hdu in hdul])
info = hdul[2].data
print(info['CLASS'][0], info['SUBCLASS'][0], info['Z'][0])


# %%
from astroquery.sdss import SDSS

sql = """
SELECT TOP 5 sdss_id, telescope, snr, teff, logg, fe_h
FROM aspcap_apogee_star
WHERE
    flag_bad = 0
    AND snr > 100
"""
stars = SDSS.query_sql(sql, data_release=20)
stars['snr'].info.format = '.0f'
stars['teff'].info.format = '.0f'
stars['logg'].info.format = '.2f'
stars['fe_h'].info.format = '.2f'
print(stars)


# %%
from astroquery.sdss import SDSS

sql = """
SELECT sdss_id, teff, logg, fe_h
FROM aspcap_apogee_star
WHERE
    flag_bad = 0
    AND snr > 100
    AND sdss_id % 40 = 0
"""
stars = SDSS.query_sql(sql, data_release=20)
print(len(stars))


# %%
# -9999 is used for 'no value': keep only real measurements
good = (stars['logg'] > -100) & (stars['fe_h'] > -100)
stars = stars[good]
print(len(stars))


# %%
import matplotlib.pyplot as plt

plt.scatter(stars['teff'], stars['logg'], c=stars['fe_h'], s=2,
            vmin=-1.5, vmax=0.4)
plt.gca().invert_xaxis()
plt.gca().invert_yaxis()
plt.xlabel('Effective temperature (K)')
plt.ylabel('Surface gravity, log g')
plt.colorbar(label='[Fe/H]')
plt.show()
