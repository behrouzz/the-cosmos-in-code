from astroquery.simbad import Simbad

ids = Simbad.query_objectids('Sirius')
print(len(ids))
print(ids[:8])
