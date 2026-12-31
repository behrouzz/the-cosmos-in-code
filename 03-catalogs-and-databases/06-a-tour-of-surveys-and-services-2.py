from astroquery.mast import Catalogs

table = Catalogs.query_criteria(
    coordinates='M67', radius=0.05, catalog='Panstarrs',
    data_release='dr2', table='mean',
    columns=['objID', 'gMeanPSFMag', 'rMeanPSFMag', 'iMeanPSFMag'],
    rMeanPSFMag=[('lte', 14)], nDetections=[('gte', 10)])
for c in ['gMeanPSFMag', 'rMeanPSFMag', 'iMeanPSFMag']:
    table[c].info.format = '.3f'
print(len(table))
print(table[:5])
