import numpy as np

ra0, dec0 = 269.4521, 4.6934      # Barnard's star at epoch 2000.0, deg
pmra, pmdec = -801.6, 10362.4     # mas/yr

years = 100
dra = pmra * years / 3.6e6 / np.cos(np.radians(dec0))   # deg
ddec = pmdec * years / 3.6e6                            # deg

print(f'In {years} years: RA {ra0:.4f} -> {ra0 + dra:.4f} deg')
print(f'               Dec {dec0:.4f} -> {dec0 + ddec:.4f} deg')
print(f'It moved {np.hypot(pmra, pmdec) * years / 6e4:.1f} arcminutes')
