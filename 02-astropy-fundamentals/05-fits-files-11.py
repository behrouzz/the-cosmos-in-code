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

from astropy.table import Table

with fits.open('656nmos.fits') as hdul:
    t = Table(hdul[1].data)

print(len(t.colnames))
print(t['CRVAL1', 'CRVAL2', 'CRPIX1', 'CRPIX2'])

t = Table.read('656nmos.fits', hdu=1)
