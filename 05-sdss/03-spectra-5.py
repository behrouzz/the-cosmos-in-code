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

import matplotlib.pyplot as plt

wavelength = 10**coadd['loglam']        # angstrom
plt.plot(wavelength, coadd['flux'], color='0.6', lw=0.6, label='flux')
plt.plot(wavelength, coadd['model'], color='k', lw=1,
         label='best-fit model')
plt.xlabel('Observed wavelength (Å)')
plt.ylabel('Flux (10⁻¹⁷ erg s⁻¹ cm⁻² Å⁻¹)')
plt.legend()
plt.show()
