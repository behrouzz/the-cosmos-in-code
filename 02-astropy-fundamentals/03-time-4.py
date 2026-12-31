from astropy.time import Time

t = Time('2024-03-20 09:37:11', scale='utc')
print(repr(t))

t2 = Time(2460389.9008217594, format='jd', scale='utc')
print(t2.iso)
t3 = Time(61392.89583333, format='mjd', scale='utc')
print(t3.iso)
