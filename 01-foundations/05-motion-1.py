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
