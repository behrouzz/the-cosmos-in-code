import numpy as np
import erfa

# encode the date and time as a two-part Julian Date
utc1, utc2 = erfa.dtf2d("UTC", 2010, 7, 24, 11, 18, 7.318)

# UTC -> TAI -> TT
tai1, tai2 = erfa.utctai(utc1, utc2)
tt1, tt2 = erfa.taitt(tai1, tai2)
print(tt1, tt2)

d1, d2 = erfa.cal2jd(2026, 12, 27)
print(d1, d2)

y, m, d, fd = erfa.jd2cal(d1, d2 + 0.75)
print(y, m, d, fd)
