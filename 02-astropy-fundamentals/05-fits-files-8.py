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

from astropy.wcs import WCS

with fits.open('656nmos.fits') as hdul:
    wcs = WCS(hdul[0].header)

print(wcs.pixel_to_world(800, 800))
