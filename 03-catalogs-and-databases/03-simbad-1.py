from astroquery.simbad import Simbad

table = Simbad.query_object('M31')
print(table['main_id', 'ra', 'dec'])
