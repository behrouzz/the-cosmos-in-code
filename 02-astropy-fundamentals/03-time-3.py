from astropy.time import Time

t = Time('2024-03-20 09:37:11', scale='utc')
print(repr(t))

t1 = Time('2026-12-18 21:30:00', scale='utc')
print(f'JD  = {t1.jd:.4f}')
print(f'MJD = {t1.mjd:.4f}')
