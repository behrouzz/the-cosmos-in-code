"""The Cosmos in Code: Chapter 2, Astropy fundamentals

Section: FITS files
"""

# %%
import zipfile
from astropy.utils.data import download_file

url = ('https://esahubble.org/static/projects/fits_liberator/'
       'datasets/eagle/656nmos.zip')
path = download_file(url, cache=True)
zipfile.ZipFile(path).extractall()


# %%
from astropy.io import fits

hdul = fits.open('656nmos.fits')
print(len(hdul))
for i, hdu in enumerate(hdul):
    print(i, hdu.name, type(hdu).__name__, len(hdu.header))
hdul.close()


# %%
with fits.open('656nmos.fits') as hdul:
    header = hdul[0].header

print(repr(header[:8]))


# %%
print(header['NAXIS1'], header['NAXIS2'])
print(header['INSTRUME'], header['FILTNAM1'], header['TARGNAME'])
print(header['EXPTIME'], header.comments['EXPTIME'])


# %%
import numpy as np

with fits.open('656nmos.fits') as hdul:
    img = hdul[0].data

print(type(img))
print(img.shape, img.dtype)


# %%
print(f'min    {np.nanmin(img):.3f}')
print(f'max    {np.nanmax(img):.1f}')
print(f'median {np.nanmedian(img):.3f}')


# %%
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

plt.imshow(img, cmap='gray', norm=LogNorm(), origin='lower')
plt.xlabel('x (pixel)')
plt.ylabel('y (pixel)')
plt.show()


# %%
from astropy.wcs import WCS

with fits.open('656nmos.fits') as hdul:
    wcs = WCS(hdul[0].header)

print(wcs.pixel_to_world(800, 800))


# %%
import astropy.units as u

ax = plt.subplot(projection=wcs)
ax.imshow(img, cmap='gray', norm=LogNorm(), origin='lower')

ra = ax.coords['ra']
dec = ax.coords['dec']
ra.set_major_formatter('hh:mm:ss')
dec.set_major_formatter('dd:mm:ss')
ra.set_ticks(spacing=30 * u.arcsec)
dec.set_ticks(spacing=30 * u.arcsec)
ra.set_axislabel('Right ascension')
dec.set_axislabel('Declination')

ax.coords.grid(color='lightblue', ls='dotted')
plt.show()


# %%
from astropy.table import Table

with fits.open('656nmos.fits') as hdul:
    t = Table(hdul[1].data)

print(len(t.colnames))
print(t['CRVAL1', 'CRVAL2', 'CRPIX1', 'CRPIX2'])


# %%
t = Table.read('656nmos.fits', hdu=1)


# %%
hdu = fits.PrimaryHDU(np.zeros((10, 10), dtype='float32'))
hdu.header['OBJECT'] = ('Test', 'name of the target')
hdu.writeto('test.fits', overwrite=True)


# %%
print(fits.getheader('test.fits')['OBJECT'])
print(fits.getdata('test.fits').shape)
