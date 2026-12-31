from astroquery.gaia import Gaia

source_id = 5821630777344691584

dl = Gaia.load_data(ids=[source_id], data_release='Gaia DR4',
                    retrieval_type='EPOCH_PHOTOMETRY',
                    data_structure='DATAMODEL_GAIA',
                    format='ecsv', valid_data=True)

table = dl[next(iter(dl))][0]
table.write(f'epoch_photometry_{source_id}.ecsv', format='ascii.ecsv',
            overwrite=True)

for source_id in [5592257426113535104, 1041396979345990656]:
    dl = Gaia.load_data(ids=[source_id], data_release='Gaia DR4',
                        retrieval_type='EPOCH_ASTROMETRY',
                        data_structure='DATAMODEL_GAIA')
    ea = dl[next(iter(dl))][0].to_table()
    print(source_id, len(ea), 'transits')
    ea.write(f'epoch_astrometry_{source_id}.ecsv', format='ascii.ecsv',
             overwrite=True)
