"""The Cosmos in Code: Chapter 2, Astropy fundamentals

Section: Time
"""

# %%
from astropy.time import Time

t = Time('2024-03-20 09:37:11', scale='utc')
print(repr(t))


# %%
print(t.jd)
print(t.mjd)
print(t.decimalyear)
print(t.isot)


# %%
t1 = Time('2026-12-18 21:30:00', scale='utc')
print(f'JD  = {t1.jd:.4f}')
print(f'MJD = {t1.mjd:.4f}')


# %%
t2 = Time(2460389.9008217594, format='jd', scale='utc')
print(t2.iso)
t3 = Time(61392.89583333, format='mjd', scale='utc')
print(t3.iso)


# %%
e = Time('J2017.5')
print(repr(e))
print(e.iso)


# %%
times = Time(['2024-03-20 09:37:11', '2024-06-21 00:00:00'],
             scale='utc')
print(times.mjd)
print(times[0])


# %%
print('UTC:', t.utc.iso)
print('TAI:', t.tai.iso)
print('TT: ', t.tt.iso)
print('TDB:', t.tdb.iso)
print('UT1:', t.ut1.iso)


# %%
import astropy.units as u

t1 = Time('2024-03-20 09:37:11', scale='utc')
t2 = Time('2024-12-25 00:00:00', scale='utc')
dt = t2 - t1
print(repr(dt))


# %%
print(dt.to(u.day))
print(dt.to(u.h))


# %%
t3 = t1 + 100 * u.day
print(t3.iso)


# %%
import numpy as np

years = np.arange(2014, 2020)
dates = [f'{y}-01-01' for y in years]
jan1 = Time(dates, scale='utc')
lengths = jan1[1:] - jan1[:-1]
for year, days in zip(years, lengths.jd):
    print(year, f'{days:.8f}')
