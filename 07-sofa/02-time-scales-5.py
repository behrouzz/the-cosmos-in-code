import numpy as np
import erfa

# encode the date and time as a two-part Julian Date
utc1, utc2 = erfa.dtf2d("UTC", 2010, 7, 24, 11, 18, 7.318)

# UTC -> TAI -> TT
tai1, tai2 = erfa.utctai(utc1, utc2)
tt1, tt2 = erfa.taitt(tai1, tai2)
print(tt1, tt2)

def show(scale, d1, d2, ndp=3):
    """Format a two-part Julian date as 'YYYY/MM/DD hh:mm:ss.fff'."""
    y, m, d, t = erfa.d2dtf(scale, ndp, d1, d2)
    date = f"{y:04d}/{m:02d}/{d:02d}"
    time = f"{t['h']:02d}:{t['m']:02d}:{t['s']:02d}.{t['f']:0{ndp}d}"
    return date + ' ' + time

print(show("UTC", utc1, utc2))
print(show("TT", tt1, tt2))

leap = [(2008, 12, 31, 23, 59, 59.0),
        (2008, 12, 31, 23, 59, 60.0),     # the leap second
        (2009,  1,  1,  0,  0,  0.0)]

for t in leap:
    u1, u2 = erfa.dtf2d("UTC", *t)
    a1, a2 = erfa.utctai(u1, u2)
    print("UTC", show("UTC", u1, u2, 0), "  TAI", show("TAI", a1, a2, 0))
