"""The Cosmos in Code: Chapter 5, The Sloan Digital Sky Survey

Section: Images and photometry
"""

# %%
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


# %%
import requests

url = ('https://skyserver.sdss.org/dr20/'
       'SkyServerWS/ImgCutout/getjpeg')
params = dict(ra=179.68929, dec=-0.45438, scale=0.2,
              width=400, height=400)
response = requests.get(url, params=params, timeout=120)
with open('galaxy.jpg', 'wb') as f:
    f.write(response.content)


# %%
from astropy.coordinates import SkyCoord
from astroquery.sdss import SDSS

c = SkyCoord(ra=179.68929, dec=-0.45438, unit='deg')
images = SDSS.get_images(coordinates=c, band='r',
                         data_release=17)
hdu = images[0][0]
print(len(images), hdu.data.shape)
print(hdu.header['RUN'], hdu.header['CAMCOL'])
