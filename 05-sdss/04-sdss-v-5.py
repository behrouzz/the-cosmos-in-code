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
