import zipfile
from astropy.utils.data import download_file

url = ('https://esahubble.org/static/projects/fits_liberator/'
       'datasets/eagle/656nmos.zip')
path = download_file(url, cache=True)
zipfile.ZipFile(path).extractall()

from astropy.io import fits

hdul = fits.open('656nmos.fits')
print(len(hdul))
for i, hdu in enumerate(hdul):
    print(i, hdu.name, type(hdu).__name__, len(hdu.header))
hdul.close()

import numpy as np

with fits.open('656nmos.fits') as hdul:
    img = hdul[0].data

print(type(img))
print(img.shape, img.dtype)

hdu = fits.PrimaryHDU(np.zeros((10, 10), dtype='float32'))
hdu.header['OBJECT'] = ('Test', 'name of the target')
hdu.writeto('test.fits', overwrite=True)

print(fits.getheader('test.fits')['OBJECT'])
print(fits.getdata('test.fits').shape)
