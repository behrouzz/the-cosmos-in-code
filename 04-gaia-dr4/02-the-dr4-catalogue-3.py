from astroquery.gaia import Gaia

query = """
SELECT
    source_id, ra, dec, parallax, pmra, pmdec,
    phot_g_mean_mag, bp_rp, ruwe
FROM gaiadr4.gaia_source
WHERE
    CONTAINS(POINT(ra, dec), CIRCLE(56.75, 24.12, 3)) = 1
    AND parallax BETWEEN 6 AND 9
    AND parallax_over_error > 10
"""

stars = Gaia.launch_job_async(query).get_results()
stars.write('pleiades_dr4.ecsv', format='ascii.ecsv', overwrite=True)
print(len(stars))

import numpy as np

dpm = np.hypot(stars['pmra'] - 20.0, stars['pmdec'] + 45.5)
members = stars[dpm < 5]
print(len(members), np.median(members['parallax']))

import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.5))

ax1.scatter(stars['pmra'], stars['pmdec'], s=3, color='0.7',
            label='all')
ax1.scatter(members['pmra'], members['pmdec'], s=3, color='tab:blue',
            label='members')
ax1.set_xlim(-60, 80)
ax1.set_ylim(-100, 40)
ax1.set_xlabel('pmra (mas/yr)')
ax1.set_ylabel('pmdec (mas/yr)')
ax1.legend()

abs_g = members['phot_g_mean_mag'] + 5 * np.log10(members['parallax']) - 10
ax2.scatter(members['bp_rp'], abs_g, s=3, color='tab:blue')
ax2.invert_yaxis()
ax2.set_xlabel('BP - RP (mag)')
ax2.set_ylabel('absolute G (mag)')
plt.show()
