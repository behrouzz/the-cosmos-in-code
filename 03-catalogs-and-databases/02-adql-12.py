import pyvo

url = 'https://gea.esac.esa.int/tap-server/tap'
service = pyvo.dal.TAPService(url)

query = """
SELECT TOP 5 hip, vmag, plx
FROM public.hipparcos
"""
table = service.search(query).to_table()
print(table)

query = """
SELECT COUNT(*) AS n_tables
FROM TAP_SCHEMA.tables
WHERE schema_name = 'gaiadr4'
"""
print(service.search(query).to_table())

query = """
SELECT COUNT(*) AS n_columns
FROM TAP_SCHEMA.columns
WHERE table_name = 'gaiadr4.gaia_source'
"""
print(service.search(query).to_table())
