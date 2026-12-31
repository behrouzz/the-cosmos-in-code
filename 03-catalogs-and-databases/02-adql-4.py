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
SELECT
    hip, vmag, plx,
    1000 / plx AS dist_pc,
    vmag + 5 * LOG10(plx / 100) AS abs_mag
FROM public.hipparcos
WHERE hip IN (32349, 27989, 24436, 11767)
"""
table = service.search(query).to_table()
table.round(2)            # only to print shorter numbers
print(table)
