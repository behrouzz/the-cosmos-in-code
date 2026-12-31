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
SELECT TOP 8 hip, hd, vmag, plx, sptype
FROM public.hipparcos
WHERE plx > 200
ORDER BY plx DESC
"""
print(service.search(query).to_table())
