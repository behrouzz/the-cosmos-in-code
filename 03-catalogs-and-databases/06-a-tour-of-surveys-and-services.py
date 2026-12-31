"""The Cosmos in Code: Chapter 3, Catalogs and databases

Section: A tour of surveys and services
"""

# %%
import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.ipac.irsa import Irsa

m67 = SkyCoord(ra=132.846, dec=11.814, unit='deg')
table = Irsa.query_region(m67, catalog='allwise_p3as_psd',
                          spatial='Cone', radius=30 * u.arcsec)
print(table['designation', 'w1mpro', 'w2mpro', 'w3mpro', 'w4mpro'])


# %%
from astroquery.mast import Catalogs

table = Catalogs.query_criteria(
    coordinates='M67', radius=0.05, catalog='Panstarrs',
    data_release='dr2', table='mean',
    columns=['objID', 'gMeanPSFMag', 'rMeanPSFMag', 'iMeanPSFMag'],
    rMeanPSFMag=[('lte', 14)], nDetections=[('gte', 10)])
for c in ['gMeanPSFMag', 'rMeanPSFMag', 'iMeanPSFMag']:
    table[c].info.format = '.3f'
print(len(table))
print(table[:5])


# %%
from astroquery.ipac.ned import Ned

table = Ned.query_object('M87')
print(table['Object Name', 'RA', 'Dec', 'Phys Type', 'Redshift (z)'])


# %%
from astroquery.ipac.nexsci.nasa_exoplanet_archive import (
    NasaExoplanetArchive)

table = NasaExoplanetArchive.query_criteria(
    table='pscomppars',
    select='pl_name, pl_orbper, pl_rade, pl_eqt',
    where="hostname = 'TRAPPIST-1'",
    order='pl_orbper')
print(table)


# %%
from astroquery.jplhorizons import Horizons

mars = Horizons(id='499', location='500',
                epochs={'start': '2027-01-01', 'stop': '2027-01-05',
                        'step': '1d'})
eph = mars.ephemerides()
eph['RA'].info.format = '.4f'
eph['DEC'].info.format = '.4f'
eph['delta'].info.format = '.4f'
print(eph['datetime_str', 'RA', 'DEC', 'V', 'delta'])
