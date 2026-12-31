"""The Cosmos in Code: Chapter 7, Standards of Fundamental Astronomy (SOFA)

Section: High-precision astrometry
"""

# %%
import erfa
from math import cos, sqrt

DD2R, DR2D, DAS2R, DMAS2R = erfa.DD2R, erfa.DR2D, erfa.DAS2R, erfa.DMAS2R

# --- the star ---------------------------------------------------------------
rc = 101.28715533333335 * DD2R              # catalogue RA
dc = -16.71611586111111 * DD2R              # catalogue Dec
pr = -546.01 * DMAS2R / cos(dc)             # pmra
pd = -1223.07 * DMAS2R                      # pmdec
px = 379.21 * 0.001                         # parallax
rv = -5.50                                  # radial velocity

# --- the time ---------------------------------------------------------------
utc1, utc2 = erfa.dtf2d("UTC", 2024, 2, 10, 22, 32, 37.0)
tai1, tai2 = erfa.utctai(utc1, utc2)
tt1, tt2 = erfa.taitt(tai1, tai2)

# --- Earth orientation parameters (IERS) ------------------------------------
dut1 = 0.0024673                            # UT1-UTC (s)
xp = 0.0471543 * DAS2R                      # polar motion
yp = 0.2370922 * DAS2R
dx = 0.3552 * DMAS2R                        # corrections to the CIP
dy = -0.1954 * DMAS2R

# --- the observing site -----------------------------------------------------
elong = 7.744083817548831 * DD2R            # east longitude
phi = 48.58313582900411 * DD2R              # geodetic latitude
hm = 140.0                                  # height (m)
phpa = 987.0                                # pressure (hPa)
tc = 15.0                                   # temperature (C)
rh = 0.92                                   # relative humidity (fraction)
wl = 0.55                                   # wavelength (micrometers)


# %%
def show(p, text):
    w, d = erfa.c2s(p)
    r = erfa.anp(w)
    print(f"{text}:\nra = {r*DR2D:.8f}, dec = {d*DR2D:.8f}")
    return r, d


# %%
pvh, pvb = erfa.epv00(tt1, tt2)

# Sun-observer distance (au) and unit vector
em, eh = erfa.pn(pvh["p"])

# barycentric velocity in units of c
v = erfa.sxp(erfa.AULT / erfa.DAYSEC, pvb["v"])
bm1 = sqrt(1.0 - erfa.pdp(v, v))


# %%
# time since J2000.0 in Julian years
pmt = ((tt1 - erfa.DJ00) + tt2) / erfa.DJY
pco = erfa.pmpx(rc, dc, pr, pd, px, rv, pmt, pvb["p"])
show(pco, "BCRS (after proper motion and parallax)")


# %%
pnat = erfa.ldsun(pco, eh, em)
show(pnat, "BCRS (after light deflection)")


# %%
ppr = erfa.ab(pnat, v, em, bm1)
show(ppr, "GCRS (after aberration)")


# %%
r = erfa.c2i06a(tt1, tt2)
x, y = erfa.bpn2xy(r)
x, y = x + dx, y + dy
s = erfa.s06(tt1, tt2, x, y)

bpn = erfa.c2ixys(x, y, s)       # GCRS -> CIRS


# %%
pi_vec = erfa.rxp(bpn, ppr)
ri, di = show(pi_vec, "CIRS")


# %%
# observed: with refraction
aob, zob, hob, dob, rob = erfa.atio13(ri, di, utc1, utc2, dut1, elong,
                                      phi, hm, xp, yp, phpa, tc, rh, wl)
print(f"Az = {aob * DR2D:.8f}, Alt = {90-zob*DR2D:.8f}")


# %%
aob2, zob2, hob2, dob2, rob2, eo2 = erfa.atco13(
    rc, dc, pr, pd, px, rv, utc1, utc2, dut1,
    elong, phi, hm, xp, yp, phpa, tc, rh, wl)
print(f"Az = {aob2 * DR2D:.8f}, Alt = {90-zob2*DR2D:.8f}")
print(f"difference: {abs(aob - aob2) / DMAS2R:.2f} mas in azimuth, "
      f"{abs(zob - zob2) / DMAS2R:.2f} mas in altitude")
