"""The Cosmos in Code: Chapter 1, Foundations

Section: How stars move
"""

# %%
import numpy as np

# Barnard's star (approximate values)
pmra = -801.6         # mas/yr, already multiplied by cos(dec)
pmdec = 10362.4       # mas/yr
parallax = 547.0      # mas
rv = -110.5           # km/s (negative: coming towards us)

mu = np.hypot(pmra, pmdec)          # total proper motion, mas/yr
v_tan = 4.74 * mu / parallax        # km/s
v_space = np.hypot(v_tan, rv)       # km/s

print(f'Total proper motion: {mu / 1000:.2f} arcsec per year')
print(f'Tangential velocity: {v_tan:.1f} km/s')
print(f'Space velocity:      {v_space:.1f} km/s')


# %%
import numpy as np

ra0, dec0 = 269.4521, 4.6934      # Barnard's star at epoch 2000.0, deg
pmra, pmdec = -801.6, 10362.4     # mas/yr

years = 100
dra = pmra * years / 3.6e6 / np.cos(np.radians(dec0))   # deg
ddec = pmdec * years / 3.6e6                            # deg

print(f'In {years} years: RA {ra0:.4f} -> {ra0 + dra:.4f} deg')
print(f'               Dec {dec0:.4f} -> {dec0 + ddec:.4f} deg')
print(f'It moved {np.hypot(pmra, pmdec) * years / 6e4:.1f} arcminutes')
