from astropy.time import Time

t = Time('2024-03-20 09:37:11', scale='utc')
print(repr(t))

import numpy as np

years = np.arange(2014, 2020)
dates = [f'{y}-01-01' for y in years]
jan1 = Time(dates, scale='utc')
lengths = jan1[1:] - jan1[:-1]
for year, days in zip(years, lengths.jd):
    print(year, f'{days:.8f}')
