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
SELECT hip, vmag, b_v,
    DISTANCE(POINT(ra, de), POINT(56.75, 24.12)) AS dist
FROM public.hipparcos
WHERE
    CONTAINS(POINT(ra, de), CIRCLE(56.75, 24.12, 1)) = 1
    AND vmag < 6
ORDER BY vmag
"""
table = service.search(query).to_table()
table['dist'].info.format = '.3f'
print(table)
