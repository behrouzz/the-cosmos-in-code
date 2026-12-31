from astropy.coordinates import SkyCoord
from astroquery.sdss import SDSS

c = SkyCoord(ra=179.68929, dec=-0.45438, unit='deg')
images = SDSS.get_images(coordinates=c, band='r',
                         data_release=17)
hdu = images[0][0]
print(len(images), hdu.data.shape)
print(hdu.header['RUN'], hdu.header['CAMCOL'])
