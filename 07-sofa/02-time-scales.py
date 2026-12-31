"""The Cosmos in Code: Chapter 7, Standards of Fundamental Astronomy (SOFA)

Section: Time scales and calendars
"""

# %%
import numpy as np
import erfa

# encode the date and time as a two-part Julian Date
utc1, utc2 = erfa.dtf2d("UTC", 2010, 7, 24, 11, 18, 7.318)

# UTC -> TAI -> TT
tai1, tai2 = erfa.utctai(utc1, utc2)
tt1, tt2 = erfa.taitt(tai1, tai2)
print(tt1, tt2)


# %%
def show(scale, d1, d2, ndp=3):
    """Format a two-part Julian date as 'YYYY/MM/DD hh:mm:ss.fff'."""
    y, m, d, t = erfa.d2dtf(scale, ndp, d1, d2)
    date = f"{y:04d}/{m:02d}/{d:02d}"
    time = f"{t['h']:02d}:{t['m']:02d}:{t['s']:02d}.{t['f']:0{ndp}d}"
    return date + ' ' + time

print(show("UTC", utc1, utc2))
print(show("TT", tt1, tt2))


# %%
d1, d2 = erfa.cal2jd(2026, 12, 27)
print(d1, d2)

y, m, d, fd = erfa.jd2cal(d1, d2 + 0.75)
print(y, m, d, fd)


# %%
print(erfa.epj(2451545.0, 0.0))

d1, d2 = erfa.epj2jd(2017.5)
print(d1, d2)


# %%
leap = [(2008, 12, 31, 23, 59, 59.0),
        (2008, 12, 31, 23, 59, 60.0),     # the leap second
        (2009,  1,  1,  0,  0,  0.0)]

for t in leap:
    u1, u2 = erfa.dtf2d("UTC", *t)
    a1, a2 = erfa.utctai(u1, u2)
    print("UTC", show("UTC", u1, u2, 0), "  TAI", show("TAI", a1, a2, 0))


# %%
a1, a2 = erfa.dtf2d("TAI", 2009, 1, 1, 0, 0, 33.7)
u1, u2 = erfa.taiutc(a1, a2)
print("TAI", show("TAI", a1, a2))
print("UTC", show("UTC", u1, u2))


# %%
print(erfa.dat(2008, 12, 31, 0.5), erfa.dat(2009, 1, 1, 0.5))


# %%
utc1, utc2 = erfa.dtf2d("UTC", 2006, 1, 15, 21, 24, 37.5)

dut = 0.3341                               # UT1-UTC in seconds (from IERS)
ut11, ut12 = erfa.utcut1(utc1, utc2, dut)

print("UTC", show("UTC", utc1, utc2, 6))
print("UT1", show("UT1", ut11, ut12, 6))


# %%
print(f"Delta T: {32.184 + erfa.dat(2006, 1, 15, 0.0) - dut:.4f} s")


# %%
tai1, tai2 = erfa.utctai(utc1, utc2)
tt1, tt2   = erfa.taitt(tai1, tai2)
tcg1, tcg2 = erfa.tttcg(tt1, tt2)

print("TAI", show("TAI", tai1, tai2, 6))
print("TT ", show("TT", tt1, tt2, 6))
print("TCG", show("TCG", tcg1, tcg2, 6))


# %%
elon = erfa.af2a("-", 155, 55, 59.6)       # east longitude (negative: west)
phi  = erfa.af2a("+", 19, 28, 52.5)        # latitude
hm   = 0.0                                 # height above the ellipsoid (m)

xyz = erfa.gd2gc(1, elon, phi, hm)         # geocentric position in meters
u = np.hypot(xyz[0], xyz[1]) / 1e3         # distance from the axis (km)
v = xyz[2] / 1e3                           # distance from the equator (km)
print(f"u = {u:.3f} km, v = {v:.3f} km")


# %%
# fraction of the day (0..1) in UT1; a Julian Date starts at noon
ut = (np.fmod(ut11, 1.0) + np.fmod(ut12, 1.0) + 0.5) % 1.0

dtr = erfa.dtdb(tt1, tt2, ut, elon, u, v)  # TDB-TT in seconds
tdb1, tdb2 = erfa.tttdb(tt1, tt2, dtr)
tcb1, tcb2 = erfa.tdbtcb(tdb1, tdb2)

print(f"TDB-TT = {dtr * 1000:.4f} ms")
print("TDB", show("TDB", tdb1, tdb2, 6))
print("TCB", show("TCB", tcb1, tcb2, 6))


# %%
g = 6.24 + 0.017202 * ((tt1 - 2451545.0) + tt2)
print(f"simple formula: {0.001657 * np.sin(g) * 1000:.4f} ms")
