from astropy.time import Time

t = Time('2024-03-20 09:37:11', scale='utc')
print(repr(t))

print('UTC:', t.utc.iso)
print('TAI:', t.tai.iso)
print('TT: ', t.tt.iso)
print('TDB:', t.tdb.iso)
print('UT1:', t.ut1.iso)
