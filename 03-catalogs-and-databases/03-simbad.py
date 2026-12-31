"""The Cosmos in Code: Chapter 3, Catalogs and databases

Section: SIMBAD: the who's who of the sky
"""

# %%
from astroquery.simbad import Simbad

table = Simbad.query_object('M31')
print(table['main_id', 'ra', 'dec'])


# %%
from astroquery.simbad import Simbad

simbad = Simbad()
simbad.add_votable_fields('otype', 'sp_type', 'parallax', 'V')
stars = ['Betelgeuse', 'Rigel', 'Bellatrix', 'Saiph']
table = simbad.query_objects(stars)
table['V'].info.format = '.2f'
print(table['main_id', 'otype', 'sp_type', 'plx_value', 'V'])


# %%
from astroquery.simbad import Simbad

ids = Simbad.query_objectids('Sirius')
print(len(ids))
print(ids[:8])


# %%
import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.simbad import Simbad

center = SkyCoord(ra=101.28717, dec=-16.71611, unit='deg')   # Sirius
table = Simbad.query_region(center, radius=0.5 * u.deg)
print(len(table))
print(table['main_id', 'ra', 'dec'][:5])


# %%
import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.simbad import Simbad

center = SkyCoord(ra=101.28717, dec=-16.71611, unit='deg')   # Sirius
simbad = Simbad()
simbad.add_votable_fields('otype', 'V')
table = simbad.query_region(center, radius=2 * u.deg,
                            criteria="otype = 'V*..' AND V < 9")
table['V'].info.format = '.2f'
print(table['main_id', 'otype', 'V'])


# %%
from astroquery.simbad import Simbad

tables = Simbad.list_tables()
for row in tables[:10]:
    print(f"{row['table_name']:12s} {row['description'][:60]}")


# %%
from astroquery.simbad import Simbad

query = """
SELECT TOP 8 main_id, otype, sp_type, plx_value
FROM basic
WHERE
    plx_value > 300
    AND otype != 'Pl'
    AND otype != 'Pl?'
ORDER BY plx_value DESC
"""
print(Simbad.query_tap(query))
