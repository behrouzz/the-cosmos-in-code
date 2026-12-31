import pyvo

url = 'https://tapvizier.cds.unistra.fr/TAPVizieR/tap'
vizier_tap = pyvo.dal.TAPService(url)

query = """
SELECT COUNT(*) AS n_stars
FROM "I/239/hip_main"
WHERE Plx > 100
"""
print(vizier_tap.search(query).to_table())
