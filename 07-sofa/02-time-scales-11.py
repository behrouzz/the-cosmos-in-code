import numpy as np
import erfa

# encode the date and time as a two-part Julian Date
utc1, utc2 = erfa.dtf2d("UTC", 2010, 7, 24, 11, 18, 7.318)

# UTC -> TAI -> TT
tai1, tai2 = erfa.utctai(utc1, utc2)
tt1, tt2 = erfa.taitt(tai1, tai2)
print(tt1, tt2)

elon = erfa.af2a("-", 155, 55, 59.6)       # east longitude (negative: west)
phi  = erfa.af2a("+", 19, 28, 52.5)        # latitude
hm   = 0.0                                 # height above the ellipsoid (m)

xyz = erfa.gd2gc(1, elon, phi, hm)         # geocentric position in meters
u = np.hypot(xyz[0], xyz[1]) / 1e3         # distance from the axis (km)
v = xyz[2] / 1e3                           # distance from the equator (km)
print(f"u = {u:.3f} km, v = {v:.3f} km")
