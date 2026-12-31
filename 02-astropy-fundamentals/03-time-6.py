from astropy.time import Time

t = Time('2024-03-20 09:37:11', scale='utc')
print(repr(t))

times = Time(['2024-03-20 09:37:11', '2024-06-21 00:00:00'],
             scale='utc')
print(times.mjd)
print(times[0])
