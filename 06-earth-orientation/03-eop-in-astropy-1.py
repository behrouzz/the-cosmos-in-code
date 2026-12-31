from astropy.time import Time

t = Time('2026-08-01 23:00:00', scale='utc')
print(t.delta_ut1_utc)
print(t.ut1.iso)
