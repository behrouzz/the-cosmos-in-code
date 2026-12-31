from astroquery.gaia import Gaia

source_id = 5821630777344691584

dl = Gaia.load_data(ids=[source_id], data_release='Gaia DR4',
                    retrieval_type='EPOCH_PHOTOMETRY',
                    data_structure='DATAMODEL_GAIA',
                    format='ecsv', valid_data=True)

table = dl[next(iter(dl))][0]
table.write(f'epoch_photometry_{source_id}.ecsv', format='ascii.ecsv',
            overwrite=True)

from astropy.table import Table
from astropy.time import Time

ep = Table.read('epoch_photometry_5821630777344691584.ecsv',
                format='ascii.ecsv')
t = Time(ep['g_obs_time'] + 2455197.5, format='jd', scale='tcb')
print(t.utc.iso[[0, -1]])

query = """
SELECT frequency, 1/frequency AS period, reference_time
FROM gaiadr4.vari_eclipsing_binary
WHERE source_id = 5821630777344691584
"""
eb = Gaia.launch_job_async(query).get_results()
for col in eb.colnames:
    print(f'{col:16s} {eb[col][0]!s}')

import matplotlib.pyplot as plt

frequency = eb['frequency'][0]            # orbits per day
reference_time = eb['reference_time'][0]  # days

phase = ((ep['g_obs_time'] - reference_time) * frequency) % 1.0

fig, ax = plt.subplots(figsize=(10, 4.5))
ax.scatter(phase, ep['g_mag'], s=10, color='tab:green')
ax.scatter(phase + 1, ep['g_mag'], s=10, color='tab:green', alpha=0.35)
ax.invert_yaxis()
ax.set_xlim(0, 2)
ax.set_xlabel('Phase')
ax.set_ylabel('G (mag)')
ax.grid(alpha=0.3)
plt.show()
