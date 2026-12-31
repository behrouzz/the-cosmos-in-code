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
SELECT COUNT(*) AS n_stars
FROM public.hipparcos
WHERE plx > 100
"""
print(service.search(query).to_table())
