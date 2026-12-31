"""The Cosmos in Code: Chapter 3, Catalogs and databases

Section: Asking questions with ADQL
"""

# %%
import pyvo

url = 'https://gea.esac.esa.int/tap-server/tap'
service = pyvo.dal.TAPService(url)

query = """
SELECT TOP 5 hip, vmag, plx
FROM public.hipparcos
"""
table = service.search(query).to_table()
print(table)


# %%
query = """
SELECT hip, hd, vmag, plx, sptype
FROM public.hipparcos
WHERE vmag < 1
"""
print(service.search(query).to_table())


# %%
query = """
SELECT TOP 8 hip, hd, vmag, plx, sptype
FROM public.hipparcos
WHERE plx > 200
ORDER BY plx DESC
"""
print(service.search(query).to_table())


# %%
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


# %%
query = """
SELECT COUNT(*) AS n_stars
FROM public.hipparcos
WHERE plx > 100
"""
print(service.search(query).to_table())


# %%
query = """
SELECT hvartype, COUNT(*) AS n
FROM public.hipparcos
WHERE hvartype IS NOT NULL
GROUP BY hvartype
ORDER BY n DESC
"""
print(service.search(query).to_table())


# %%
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


# %%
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


# %%
table = service.tables['public.hipparcos']
print(table.description[:70])
for col in table.columns[:5]:
    print(col.name, '|', col.unit, '|', col.description)


# %%
query = """
SELECT table_name, description
FROM TAP_SCHEMA.tables
WHERE schema_name = 'tap_schema'
"""
print(service.search(query).to_table())


# %%
query = """
SELECT column_name, unit, description
FROM TAP_SCHEMA.columns
WHERE table_name = 'public.hipparcos'
    AND unit = 'mas'
"""
print(service.search(query).to_table())


# %%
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
