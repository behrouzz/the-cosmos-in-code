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
