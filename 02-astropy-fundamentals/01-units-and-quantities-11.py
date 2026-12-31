import astropy.units as u

speed = 299792458 * u.m / u.s
print(speed)

import numpy as np

m = 5 * u.kg
v = np.array([0, 25, 50, 75, 100]) * u.m / u.s
E = 0.5 * m * v**2
print(E)
print(E.to(u.J))
