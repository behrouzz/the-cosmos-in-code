from astropy.time import Time

t = Time('2024-03-20 09:37:11', scale='utc')
print(repr(t))

e = Time('J2017.5')
print(repr(e))
print(e.iso)
