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
SELECT hvartype, COUNT(*) AS n
FROM public.hipparcos
WHERE hvartype IS NOT NULL
GROUP BY hvartype
ORDER BY n DESC
"""
print(service.search(query).to_table())
