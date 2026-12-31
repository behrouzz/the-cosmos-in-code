"""The Cosmos in Code: Chapter 3, Catalogs and databases

Section: VizieR: the library of catalogues
"""

# %%
from astroquery.vizier import Vizier

catalogs = Vizier.find_catalogs('2MASS point sources')
for name, cat in catalogs.items():
    print(name, ':', cat.description)


# %%
import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.vizier import Vizier

m67 = SkyCoord(ra=132.846, dec=11.814, unit='deg')
result = Vizier.query_region(m67, radius=1 * u.arcmin, catalog='II/246')
print(result)
table = result[0]
print(table.colnames[:7])


# %%
import astropy.units as u
from astropy.coordinates import SkyCoord
from astroquery.vizier import Vizier

m67 = SkyCoord(ra=132.846, dec=11.814, unit='deg')
vizier = Vizier(columns=['2MASS', 'RAJ2000', 'DEJ2000', 'Jmag', 'Kmag'],
                column_filters={'Kmag': '<9'},
                row_limit=-1)
table = vizier.query_region(m67, radius=15 * u.arcmin,
                            catalog='II/246')[0]
print(len(table))
print(table[:5])


# %%
from astroquery.vizier import Vizier

vizier = Vizier(columns=['HIP', 'Vmag', 'B-V', 'Plx'], row_limit=-1)
table = vizier.query_constraints(catalog='I/239/hip_main', Plx='>250')[0]
table.sort('Plx', reverse=True)
print(table[:8])


# %%
import pyvo

url = 'https://tapvizier.cds.unistra.fr/TAPVizieR/tap'
vizier_tap = pyvo.dal.TAPService(url)


# %%
query = """
SELECT
    "2MASS", Jmag, Kmag,
    Jmag - Kmag AS j_k
FROM "II/246/out"
WHERE
    CONTAINS(POINT(RAJ2000, DEJ2000),
             CIRCLE(132.846, 11.814, 0.25)) = 1
    AND Kmag < 9
ORDER BY Kmag
"""
table = vizier_tap.search(query).to_table()
table['j_k'].info.format = '.3f'
print(len(table))
print(table[:8])


# %%
query = """
SELECT COUNT(*) AS n_stars
FROM "I/239/hip_main"
WHERE Plx > 100
"""
print(vizier_tap.search(query).to_table())
