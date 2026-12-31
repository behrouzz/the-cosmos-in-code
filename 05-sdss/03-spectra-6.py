from astroquery.sdss import SDSS

spectra = SDSS.get_spectra(plate=285, mjd=51930, fiberID=184,
                           data_release=20)
hdul = spectra[0]
print(len(hdul))
for i, hdu in enumerate(hdul[:4]):
    print(i, hdu.name, type(hdu).__name__)

from astropy.table import Table

lines = Table(hdul[3].data)
lines = lines[lines['LINEAREA'] > 5 * lines['LINEAREA_ERR']]
lines.sort('LINEAREA', reverse=True)
lines = lines['LINENAME', 'LINEWAVE', 'LINEZ', 'LINEEW'][:6]
lines['LINEWAVE'].info.format = '.1f'
lines['LINEZ'].info.format = '.5f'
lines['LINEEW'].info.format = '.1f'
print(lines)
