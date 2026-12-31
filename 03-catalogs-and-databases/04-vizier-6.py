import pyvo

url = 'https://tapvizier.cds.unistra.fr/TAPVizieR/tap'
vizier_tap = pyvo.dal.TAPService(url)

query = """
SELECT
    "2MASS", Jmag, Kmag,
    Jmag - Kmag AS j_k
FROM "II/246/out"
WHERE
    CONTAINS(POINT(RAJ2000, DEJ2000),
             CIRCLE(132.846, 11.814, 0.25)) = 1
    AND Kmag < 9
ORDER BY Kmag
"""
table = vizier_tap.search(query).to_table()
table['j_k'].info.format = '.3f'
print(len(table))
print(table[:8])
