import pyvo

url = 'https://gea.esac.esa.int/tap-server/tap'
service = pyvo.dal.TAPService(url)

query = """
SELECT TOP 5 hip, vmag, plx
FROM public.hipparcos
"""
table = service.search(query).to_table()
print(table)

table = service.tables['public.hipparcos']
print(table.description[:70])
for col in table.columns[:5]:
    print(col.name, '|', col.unit, '|', col.description)
