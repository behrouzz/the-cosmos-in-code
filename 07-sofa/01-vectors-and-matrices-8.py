import erfa

ra = erfa.tf2a("+", 6, 45, 8.917)       # hours, minutes, seconds
dec = erfa.af2a("-", 16, 42, 58.02)     # degrees, arcmin, arcsec
print(ra, dec)
print(ra * erfa.DR2D, dec * erfa.DR2D)

p = erfa.s2c(ra, dec)
print(p)

ra2, dec2 = erfa.c2s(p)
print(erfa.anp(ra2) * erfa.DR2D, dec2 * erfa.DR2D)

r = erfa.ir()                       # identity matrix: no rotation
r = erfa.rz(90 * erfa.DD2R, r)      # turn the axes by 90 deg about z

p_new = erfa.rxp(r, p)              # Sirius in the new axes
ra_new, dec_new = erfa.c2s(p_new)
print(ra_new * erfa.DR2D, dec_new * erfa.DR2D)

v = erfa.rm2v(r)
print(v)
