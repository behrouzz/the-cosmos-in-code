import erfa

ra = erfa.tf2a("+", 6, 45, 8.917)       # hours, minutes, seconds
dec = erfa.af2a("-", 16, 42, 58.02)     # degrees, arcmin, arcsec
print(ra, dec)
print(ra * erfa.DR2D, dec * erfa.DR2D)

sign, hms = erfa.a2tf(3, ra)
print(sign, hms)
sign, dms = erfa.a2af(2, dec)
print(sign, dms)

d = dms
print(f"{sign.decode()}{d['h']:02d} {d['m']:02d} {d['s']:02d}.{d['f']:02d}")
