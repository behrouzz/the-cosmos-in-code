from astroquery.simbad import Simbad

tables = Simbad.list_tables()
for row in tables[:10]:
    print(f"{row['table_name']:12s} {row['description'][:60]}")
