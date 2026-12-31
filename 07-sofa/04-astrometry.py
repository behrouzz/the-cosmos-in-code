"""The Cosmos in Code: Chapter 7, Standards of Fundamental Astronomy (SOFA)

Section: Astrometry
"""

# %%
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


# %%
aob, zob, hob, dob, rob, eo = erfa.atco13(
    rc, dc, pr, pd, px, rv, utc1, utc2, dut1,
    elong, phi, hm, xp, yp, phpa, tc, rh, wl)

print(f"Azimuth                 : {aob * DR2D:.6f} deg")
print(f"Zenith distance         : {zob * DR2D:.6f} deg")
print(f"Hour angle              : {hob * DR2D:.6f} deg")
print(f"Declination             : {dob * DR2D:.6f} deg")
print(f"Right ascension (CIO)   : {rob * DR2D:.6f} deg")


# %%
rca, dca = erfa.atcc13(rc, dc, pr, pd, px, rv, tt1, tt2)
print(f"catalog -> astrometric : {rca * DR2D:.9f}  {dca * DR2D:.9f}")


# %%
ri, di, eo = erfa.atci13(rca, dca, 0.0, 0.0, 0.0, 0.0, tt1, tt2)
print(f"astrometric -> CIRS    : {ri * DR2D:.9f}  {di * DR2D:.9f}")

ri, di, eo = erfa.atci13(rc, dc, pr, pd, px, rv, tt1, tt2)
print(f"catalog -> CIRS        : {ri * DR2D:.9f}  {di * DR2D:.9f}")


# %%
# topocentric (no refraction: zero pressure, temperature, humidity
# and wavelength)
aot, zot, hot, dot, rot = erfa.atio13(ri, di, utc1, utc2, dut1, elong, phi, hm,
                                      xp, yp, 0.0, 0.0, 0.0, 0.0)
print(f"CIRS -> topocentric    : {rot * DR2D:.9f}  {dot * DR2D:.9f}")

# observed (with refraction)
aob, zob, hob, dob, rob = erfa.atio13(ri, di, utc1, utc2, dut1, elong, phi, hm,
                                      xp, yp, phpa, tc, rh, wl)
print(f"CIRS -> observed       : {rob * DR2D:.9f}  {dob * DR2D:.9f}")


# %%
aob, zob, hob, dob, rob, eo = erfa.atco13(
    rc, dc, pr, pd, px, rv, utc1, utc2, dut1,
    elong, phi, hm, xp, yp, phpa, tc, rh, wl)
print(f"ICRS -> observed       : {rob * DR2D:.9f}  {dob * DR2D:.9f}")


# %%
ri, di, eo = erfa.atci13(rc, dc, pr, pd, px, rv, tt1, tt2)
print(f"atci13        : {ri * DR2D:.9f}  {di * DR2D:.9f}")

astrom, eo = erfa.apci13(tt1, tt2)
ri2, di2 = erfa.atciq(rc, dc, pr, pd, px, rv, astrom)
print(f"apci13+atciq  : {ri2 * DR2D:.9f}  {di2 * DR2D:.9f}")


# %%
# the context for our site, date and weather (done only once)
astrom, eo = erfa.apco13(utc1, utc2, dut1, elong, phi, hm, xp, yp,
                         phpa, tc, rh, wl)

# three stars: Sirius, Vega and Gliese 555
stars_rc = np.array([101.28715533, 279.23473479, 218.57004859]) * DD2R
stars_dc = np.array([-16.71611586, 38.78368896, -12.51955958]) * DD2R
pmra = np.array([-546.01, 200.94, -355.138])            # mas/yr
stars_pr = pmra * DMAS2R / np.cos(stars_dc)
stars_pd = np.array([-1223.07, 286.23, 593.04]) * DMAS2R
stars_px = np.array([379.21, 130.23, 159.9225]) * 0.001  # arcsec
stars_rv = np.array([-5.50, -20.60, -1.28])              # km/s

# all three at once: ICRS -> CIRS -> observed
ri, di = erfa.atciq(stars_rc, stars_dc, stars_pr, stars_pd,
                    stars_px, stars_rv, astrom)
aob, zob, hob, dob, rob = erfa.atioq(ri, di, astrom)

names = ["Sirius", "Vega", "Gliese 555"]
for i in range(3):
    print(f"{names[i]:10s}: azimuth = {aob[i] * DR2D:9.5f} deg, "
          f"zenith distance = {zob[i] * DR2D:9.5f} deg")


# %%
# Sirius: CIRS position, done once
i = 0
ri, di = erfa.atciq(stars_rc[i], stars_dc[i], stars_pr[i], stars_pd[i],
                    stars_px[i], stars_rv[i], astrom)

# one hour later: update only the Earth rotation angle in the context
utc1b, utc2b = erfa.dtf2d("UTC", 2024, 2, 10, 23, 32, 37.0)
ut11, ut12 = erfa.utcut1(utc1b, utc2b, dut1)
astrom_later = erfa.aper13(ut11, ut12, astrom)
quick = erfa.atioq(ri, di, astrom_later)

# the full computation, for comparison
full = erfa.atco13(stars_rc[i], stars_dc[i], stars_pr[i], stars_pd[i],
                   stars_px[i], stars_rv[i], utc1b, utc2b, dut1,
                   elong, phi, hm, xp, yp, phpa, tc, rh, wl)

q, f = quick[0] * DR2D, full[0] * DR2D
print(f"azimuth:           quick {q:.6f}  full {f:.6f} deg")
q, f = quick[1] * DR2D, full[1] * DR2D
print(f"zenith distance:   quick {q:.6f}  full {f:.6f} deg")
print(f"difference in azimuth: {abs(quick[0] - full[0]) / DAS2R:.3f} arcsec")


# %%
ep1 = (2451545.0, 0.0)                 # J2000.0
ep2 = (2451545.0 + 36525.0, 0.0)       # J2100.0
ra2, dec2, pr2, pd2, px2, rv2 = erfa.pmsafe(rc, dc, pr, pd, px, rv, *ep1, *ep2)

shift = (ra2 - rc) * np.cos(dc) / DAS2R
print(f"shift in ra  * cos(dec): {shift:8.2f} arcsec")
print(f"shift in dec           : {(dec2 - dc) / DAS2R:8.2f} arcsec")
