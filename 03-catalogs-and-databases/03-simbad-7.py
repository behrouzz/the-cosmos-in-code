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
