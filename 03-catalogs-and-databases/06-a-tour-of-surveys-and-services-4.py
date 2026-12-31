from astroquery.ipac.nexsci.nasa_exoplanet_archive import (
    NasaExoplanetArchive)

table = NasaExoplanetArchive.query_criteria(
    table='pscomppars',
    select='pl_name, pl_orbper, pl_rade, pl_eqt',
    where="hostname = 'TRAPPIST-1'",
    order='pl_orbper')
print(table)
