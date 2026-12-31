"""The Cosmos in Code: Chapter 4, Gaia DR4

Section: Epoch data and spectra
"""

# %%
from astroquery.gaia import Gaia

source_id = 5821630777344691584

dl = Gaia.load_data(ids=[source_id], data_release='Gaia DR4',
                    retrieval_type='EPOCH_PHOTOMETRY',
                    data_structure='DATAMODEL_GAIA',
                    format='ecsv', valid_data=True)

table = dl[next(iter(dl))][0]
table.write(f'epoch_photometry_{source_id}.ecsv', format='ascii.ecsv',
            overwrite=True)


# %%
from astropy.table import Table
from astropy.time import Time

ep = Table.read('epoch_photometry_5821630777344691584.ecsv',
                format='ascii.ecsv')
t = Time(ep['g_obs_time'] + 2455197.5, format='jd', scale='tcb')
print(t.utc.iso[[0, -1]])


# %%
query = """
SELECT frequency, 1/frequency AS period, reference_time
FROM gaiadr4.vari_eclipsing_binary
WHERE source_id = 5821630777344691584
"""
eb = Gaia.launch_job_async(query).get_results()
for col in eb.colnames:
    print(f'{col:16s} {eb[col][0]!s}')


# %%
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


# %%
for source_id in [5592257426113535104, 1041396979345990656]:
    dl = Gaia.load_data(ids=[source_id], data_release='Gaia DR4',
                        retrieval_type='EPOCH_ASTROMETRY',
                        data_structure='DATAMODEL_GAIA')
    ea = dl[next(iter(dl))][0].to_table()
    print(source_id, len(ea), 'transits')
    ea.write(f'epoch_astrometry_{source_id}.ecsv', format='ascii.ecsv',
             overwrite=True)


# %%
from gaiaxpy import calibrate

source_id = 5401795662560500352
dl = Gaia.load_data(ids=[source_id], data_release='Gaia DR4',
                    retrieval_type='MEAN_SPECTRUM_XP',
                    data_structure='DATAMODEL_GAIA')
xp = dl[next(iter(dl))][0].to_table()
xp.write(f'xp_mean_{source_id}.ecsv', format='ascii.ecsv', overwrite=True)

xp = Table.read(f'xp_mean_{source_id}.ecsv', format='ascii.ecsv')
spectra, sampling = calibrate(xp.to_pandas(), release='dr4', save_file=False)
print(spectra.columns.tolist())
print(len(sampling), sampling[0], sampling[-1])


# %%
flux = spectra['flux'].iloc[0]
flux_error = spectra['flux_error'].iloc[0]

fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(sampling, flux, lw=1.5)
ax.fill_between(sampling, flux - flux_error, flux + flux_error, alpha=0.3)
ax.set_xlabel('Wavelength (nm)')
ax.set_ylabel('Flux (W nm$^{-1}$ m$^{-2}$)')
ax.grid(alpha=0.3)
plt.show()
