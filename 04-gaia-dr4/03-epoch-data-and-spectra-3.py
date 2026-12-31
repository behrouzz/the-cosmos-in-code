from astroquery.gaia import Gaia

source_id = 5821630777344691584

dl = Gaia.load_data(ids=[source_id], data_release='Gaia DR4',
                    retrieval_type='EPOCH_PHOTOMETRY',
                    data_structure='DATAMODEL_GAIA',
                    format='ecsv', valid_data=True)

table = dl[next(iter(dl))][0]
table.write(f'epoch_photometry_{source_id}.ecsv', format='ascii.ecsv',
            overwrite=True)

query = """
SELECT frequency, 1/frequency AS period, reference_time
FROM gaiadr4.vari_eclipsing_binary
WHERE source_id = 5821630777344691584
"""
eb = Gaia.launch_job_async(query).get_results()
for col in eb.colnames:
    print(f'{col:16s} {eb[col][0]!s}')
