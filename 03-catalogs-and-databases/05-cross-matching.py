"""The Cosmos in Code: Chapter 3, Catalogs and databases

Section: Combining catalogues: cross-matching
"""

# %%
import numpy as np
import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.vizier import Vizier
from astroquery.gaia import Gaia

m67 = SkyCoord(ra=132.846, dec=11.814, unit='deg')

# 2MASS: positions and the date of observation
vizier = Vizier(columns=['2MASS', 'RAJ2000', 'DEJ2000', 'Kmag', 'Date'],
                column_filters={'Kmag': '<12'}, row_limit=-1)
tmass = vizier.query_region(m67, radius=10 * u.arcmin,
                            catalog='II/246')[0]

# Gaia DR4: positions at J2017.5, with proper motions
query = """
SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag
FROM gaiadr4.gaia_source
WHERE
    CONTAINS(POINT('ICRS', ra, dec),
             CIRCLE('ICRS', 132.846, 11.814, 0.1667)) = 1
    AND phot_g_mean_mag < 14
    AND pmra IS NOT NULL
"""
gaia = Gaia.launch_job_async(query).get_results()

print(len(tmass), 'stars in 2MASS,', len(gaia), 'stars in Gaia')
print(np.unique(tmass['Date']))


# %%
c_tmass = SkyCoord(ra=tmass['RAJ2000'], dec=tmass['DEJ2000'], unit='deg')
c_gaia = SkyCoord(ra=gaia['ra'], dec=gaia['dec'], unit='deg')

idx, sep, _ = c_tmass.match_to_catalog_sky(c_gaia)
good = sep < 1 * u.arcsec
print(f'{good.sum()} of {len(tmass)} 2MASS stars have a Gaia match')
print(f'median separation: {np.median(sep[good].to(u.arcsec)):.3f}')


# %%
import warnings
from astropy.time import Time
from erfa import ErfaWarning

c_gaia = SkyCoord(ra=gaia['ra'], dec=gaia['dec'], unit='deg',
                  pm_ra_cosdec=gaia['pmra'], pm_dec=gaia['pmdec'],
                  obstime=Time('J2017.5'))
with warnings.catch_warnings():
    warnings.simplefilter('ignore', ErfaWarning)
    c_gaia_1997 = c_gaia.apply_space_motion(new_obstime=Time('1997-11-16'))

idx, sep, _ = c_tmass.match_to_catalog_sky(c_gaia_1997)
good = sep < 1 * u.arcsec
print(f'{good.sum()} of {len(tmass)} 2MASS stars have a Gaia match')
print(f'median separation: {np.median(sep[good].to(u.arcsec)):.3f}')
