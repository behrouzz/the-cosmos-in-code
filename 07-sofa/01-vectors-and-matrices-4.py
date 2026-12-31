import erfa

ra = erfa.tf2a("+", 6, 45, 8.917)       # hours, minutes, seconds
dec = erfa.af2a("-", 16, 42, 58.02)     # degrees, arcmin, arcsec
print(ra, dec)
print(ra * erfa.DR2D, dec * erfa.DR2D)

p = erfa.s2c(ra, dec)
print(p)

ra2, dec2 = erfa.c2s(p)
print(erfa.anp(ra2) * erfa.DR2D, dec2 * erfa.DR2D)
