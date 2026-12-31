from astroquery.simbad import Simbad

simbad = Simbad()
simbad.add_votable_fields('otype', 'sp_type', 'parallax', 'V')
stars = ['Betelgeuse', 'Rigel', 'Bellatrix', 'Saiph']
table = simbad.query_objects(stars)
table['V'].info.format = '.2f'
print(table['main_id', 'otype', 'sp_type', 'plx_value', 'V'])
