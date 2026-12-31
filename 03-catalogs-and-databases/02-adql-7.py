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
SELECT hip,
    DISTANCE(POINT(ra, de), POINT(56.75, 24.12)) AS dist,
    CONTAINS(POINT(ra, de), CIRCLE(56.75, 24.12, 1)) AS in_1,
    CONTAINS(POINT(ra, de), CIRCLE(56.75, 24.12, 0.1)) AS in_01
FROM public.hipparcos
WHERE hip = 17702
"""
table = service.search(query).to_table()
table['dist'].info.format = '.3f'
print(table)
