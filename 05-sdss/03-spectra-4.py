from astroquery.sdss import SDSS

spectra = SDSS.get_spectra(plate=285, mjd=51930, fiberID=184,
                           data_release=20)
hdul = spectra[0]
print(len(hdul))
for i, hdu in enumerate(hdul[:4]):
    print(i, hdu.name, type(hdu).__name__)

coadd = hdul[1].data
print(coadd.columns.names)
print(len(coadd))
