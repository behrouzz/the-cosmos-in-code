import numpy as np
import erfa

DD2R, DR2D, DAS2R, DMAS2R = erfa.DD2R, erfa.DR2D, erfa.DAS2R, erfa.DMAS2R

# --- the star ---------------------------------------------------------------
rc = 101.28715533333335 * DD2R              # catalogue RA
dc = -16.71611586111111 * DD2R              # catalogue Dec
pr = -546.01 * DMAS2R / np.cos(dc)          # d(RA)/dt
pd = -1223.07 * DMAS2R
px = 379.21 * 0.001                         # mas -> arcsec
rv = -5.50                                  # km/s

# --- the time ---------------------------------------------------------------
utc1, utc2 = erfa.dtf2d("UTC", 2024, 2, 10, 22, 32, 37.0)
tai1, tai2 = erfa.utctai(utc1, utc2)
tt1, tt2 = erfa.taitt(tai1, tai2)

# --- Earth orientation parameters (IERS) ------------------------------------
dut1 = 0.0024673                            # UT1-UTC (s)
xp = 0.0471543 * DAS2R                      # polar motion
yp = 0.2370922 * DAS2R

# --- the observing site -----------------------------------------------------
elong = 7.744083817548831 * DD2R            # east longitude
phi = 48.58313582900411 * DD2R              # geodetic latitude
hm = 140.0                                  # height (m)
phpa = 987.0                                # pressure (hPa)
tc = 15.0                                   # temperature (C)
rh = 0.92                                   # relative humidity (fraction)
wl = 0.55                                   # wavelength (micrometers)

rca, dca = erfa.atcc13(rc, dc, pr, pd, px, rv, tt1, tt2)
print(f"catalog -> astrometric : {rca * DR2D:.9f}  {dca * DR2D:.9f}")

ri, di, eo = erfa.atci13(rca, dca, 0.0, 0.0, 0.0, 0.0, tt1, tt2)
print(f"astrometric -> CIRS    : {ri * DR2D:.9f}  {di * DR2D:.9f}")

ri, di, eo = erfa.atci13(rc, dc, pr, pd, px, rv, tt1, tt2)
print(f"catalog -> CIRS        : {ri * DR2D:.9f}  {di * DR2D:.9f}")

# topocentric (no refraction: zero pressure, temperature, humidity
# and wavelength)
aot, zot, hot, dot, rot = erfa.atio13(ri, di, utc1, utc2, dut1, elong, phi, hm,
                                      xp, yp, 0.0, 0.0, 0.0, 0.0)
print(f"CIRS -> topocentric    : {rot * DR2D:.9f}  {dot * DR2D:.9f}")

# observed (with refraction)
aob, zob, hob, dob, rob = erfa.atio13(ri, di, utc1, utc2, dut1, elong, phi, hm,
                                      xp, yp, phpa, tc, rh, wl)
print(f"CIRS -> observed       : {rob * DR2D:.9f}  {dob * DR2D:.9f}")
