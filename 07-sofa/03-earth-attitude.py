"""The Cosmos in Code: Chapter 7, Standards of Fundamental Astronomy (SOFA)

Section: The orientation of the Earth
"""

# %%
import numpy as np
import erfa

np.set_printoptions(precision=12, suppress=True)

DD2R, DR2D = erfa.DD2R, erfa.DR2D
DAS2R, DMAS2R = erfa.DAS2R, erfa.DMAS2R

# the date: UTC -> TAI -> TT, and UTC -> UT1
utc1, utc2 = erfa.dtf2d("UTC", 2024, 2, 10, 22, 32, 37.0)
tai1, tai2 = erfa.utctai(utc1, utc2)
tt1, tt2 = erfa.taitt(tai1, tai2)

dut1 = 0.0024673                    # UT1-UTC in seconds (IERS)
ut11, ut12 = erfa.utcut1(utc1, utc2, dut1)


# %%
era = erfa.era00(ut11, ut12)
print(f"ERA = {era * DR2D:.9f} deg")


# %%
rc2i = erfa.c2i06a(tt1, tt2)
x, y = erfa.bpn2xy(rc2i)
print(rc2i)
print(f"X = {x:.12f}  Y = {y:.12f}")


# %%
xp = 0.0471543 * DAS2R              # polar motion (arcsec -> rad)
yp = 0.2370922 * DAS2R

dx06 = 0.3552 * DMAS2R              # corrections to the CIP (mas -> rad)
dy06 = -0.1954 * DMAS2R


# %%
x, y, s = erfa.xys06a(tt1, tt2)
x, y = x + dx06, y + dy06                       # add corrections to the CIP

rc2i = erfa.c2ixys(x, y, s)                     # GCRS -> CIRS
era = erfa.era00(ut11, ut12)                    # Earth rotation angle
rc2ti = erfa.rz(era, rc2i)                      # CIRS -> TIRS

sp = erfa.sp00(tt1, tt2)                        # TIO locator
rpom = erfa.pom00(xp, yp, sp)                   # polar motion matrix
rc2it = erfa.rxr(rpom, rc2ti)                   # TIRS -> ITRS

print(rc2it)


# %%
print(erfa.c2t06a(tt1, tt2, ut11, ut12, xp, yp))


# %%
ra  = 101.287154 * DD2R                         # Sirius, ICRS
dec = -16.716117 * DD2R

v_gcrs = erfa.s2c(ra, dec)                      # unit vector in the GCRS
v_itrs = erfa.rxp(rc2it, v_gcrs)                # the same in the ITRS

lon, lat = erfa.c2s(v_itrs)
lon = erfa.anpm(lon)                            # between -180 and +180 deg

print(f"Sirius is at the zenith at longitude {lon * DR2D:.3f} deg (east), "
      f"latitude {lat * DR2D:.3f} deg")


# %%
import erfa

DD2R, DR2D = erfa.DD2R, erfa.DR2D

for epoch in (2000.0, 14000.0):
    pole = erfa.ltpequ(epoch)
    ra_p, dec_p = erfa.c2s(pole)
    ra_h = ra_p * DR2D / 15 % 24
    print(f"year {epoch:7.1f}: RA = {ra_h:6.3f} h, "
          f"Dec = {dec_p * DR2D:+7.3f} deg")

# bright star Vega, ICRS
ra_v  = 279.234583 * DD2R
dec_v = 38.783694 * DD2R
ra_p, dec_p = erfa.c2s(erfa.ltpequ(14000.0))
sep = erfa.seps(ra_p, dec_p, ra_v, dec_v) * DR2D
print(f"distance from Vega: {sep:.1f} deg")
