from astroquery.sdss import SDSS

sql = """
SELECT class, z, dered_u, dered_g, dered_r, dered_i
FROM SpecPhoto
WHERE
    specObjID % 300 = 0
    AND zWarning = 0
    AND dered_r < 19
"""
colors = SDSS.query_sql(sql, data_release=20)
print(len(colors))
print(colors[:5])

import matplotlib.pyplot as plt

for cls, color in [('GALAXY', 'tab:green'), ('STAR', 'tab:red'),
                   ('QSO', 'tab:blue')]:
    s = colors[colors['class'] == cls]
    plt.scatter(s['dered_g'] - s['dered_r'], s['dered_u'] - s['dered_g'],
                s=2, alpha=0.5, color=color, label=cls)
plt.xlim(-0.6, 2.0)
plt.ylim(-0.6, 3.5)
plt.xlabel('g − r')
plt.ylabel('u − g')
plt.legend(markerscale=6)
plt.show()
