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
SELECT column_name, unit, description
FROM TAP_SCHEMA.columns
WHERE table_name = 'public.hipparcos'
    AND unit = 'mas'
"""
print(service.search(query).to_table())
