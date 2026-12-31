from astroquery.vizier import Vizier

vizier = Vizier(columns=['HIP', 'Vmag', 'B-V', 'Plx'], row_limit=-1)
table = vizier.query_constraints(catalog='I/239/hip_main', Plx='>250')[0]
table.sort('Plx', reverse=True)
print(table[:8])
