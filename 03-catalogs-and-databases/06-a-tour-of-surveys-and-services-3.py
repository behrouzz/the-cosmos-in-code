from astroquery.ipac.ned import Ned

table = Ned.query_object('M87')
print(table['Object Name', 'RA', 'Dec', 'Phys Type', 'Redshift (z)'])
