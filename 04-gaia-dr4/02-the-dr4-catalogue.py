"""The Cosmos in Code: Chapter 4, Gaia DR4

Section: The DR4 catalogue
"""

# %%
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


# %%
import numpy as np

dpm = np.hypot(stars['pmra'] - 20.0, stars['pmdec'] + 45.5)
members = stars[dpm < 5]
print(len(members), np.median(members['parallax']))


# %%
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


# %%
query = """
SELECT
    source_id, best_classification, pf, p1_o,
    peak_to_peak_g, int_average_g
FROM gaiadr4.vari_rrlyrae
WHERE int_average_g < 16
"""
rr = Gaia.launch_job_async(query).get_results()
print(len(rr))

ab = rr[rr['best_classification'] == 'RRab']
c = rr[rr['best_classification'] == 'RRc']

fig, ax = plt.subplots(figsize=(9, 5.5))
ax.scatter(ab['pf'], ab['peak_to_peak_g'], s=1, alpha=0.3,
           label='RRab (period pf)')
ax.scatter(c['p1_o'], c['peak_to_peak_g'], s=1, alpha=0.3,
           label='RRc (period p1_o)')
ax.set_xlim(0.2, 1.0)
ax.set_ylim(0, 1.6)
ax.set_xlabel('Period (days)')
ax.set_ylabel('Peak-to-peak amplitude in G (mag)')
ax.legend(markerscale=10)
plt.show()


# %%
query = """
SELECT TOP 6
    gaia_black_hole_name, source_id, period, m1, m2, phot_g_mean_mag
FROM gaiadr4.bh_two_body_orbit
WHERE gaia_black_hole_name IS NOT NULL
ORDER BY m2 DESC
"""
job = Gaia.launch_job_async(query, output_format='csv')
bh = job.get_results()
bh.round(2)
print(bh)


# %%
query = """
SELECT objid, ra, dec, r
FROM external.sdssdr13_photoprimary
WHERE
    CONTAINS(POINT(ra, dec), CIRCLE(179.689, -0.454, 0.0333)) = 1
"""
sdss = Gaia.launch_job_async(query).get_results()
sdss['objid'] = sdss['objid'].astype(str)
print(len(sdss))


# %%
query = """
SELECT
    s.objid, g.source_id,
    DISTANCE(POINT(s.ra, s.dec), POINT(g.ra, g.dec)) * 3600 AS sep
FROM tap_upload.sdss AS s
JOIN gaiadr4.gaia_source AS g
    ON DISTANCE(POINT(s.ra, s.dec), POINT(g.ra, g.dec)) < 1.0 / 3600
"""
match = Gaia.launch_job_async(query, upload_resource=sdss,
                              upload_table_name='sdss').get_results()
print(len(match), np.median(match['sep']))
