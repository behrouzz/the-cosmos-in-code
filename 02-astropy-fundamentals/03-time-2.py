from astropy.time import Time

t = Time('2024-03-20 09:37:11', scale='utc')
print(repr(t))

print(t.jd)
print(t.mjd)
print(t.decimalyear)
print(t.isot)
