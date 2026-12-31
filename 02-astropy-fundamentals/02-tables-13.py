from astropy.table import MaskedColumn, Table

rv = MaskedColumn([12.3, 0.0, -45.1], unit='km/s',
                  mask=[False, True, False])
stars = Table({'star': ['A', 'B', 'C'], 'rv': rv})
print(stars)

print(stars['rv'].mask)
print(stars['rv'].mask.sum())
