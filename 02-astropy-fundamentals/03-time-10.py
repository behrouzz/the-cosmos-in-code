from astropy.time import Time

t = Time('2024-03-20 09:37:11', scale='utc')
print(repr(t))

import astropy.units as u

t1 = Time('2024-03-20 09:37:11', scale='utc')
t2 = Time('2024-12-25 00:00:00', scale='utc')
dt = t2 - t1
print(repr(dt))

t3 = t1 + 100 * u.day
print(t3.iso)
