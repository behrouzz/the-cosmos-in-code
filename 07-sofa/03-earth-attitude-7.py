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

xp = 0.0471543 * DAS2R              # polar motion (arcsec -> rad)
yp = 0.2370922 * DAS2R

dx06 = 0.3552 * DMAS2R              # corrections to the CIP (mas -> rad)
dy06 = -0.1954 * DMAS2R

x, y, s = erfa.xys06a(tt1, tt2)
x, y = x + dx06, y + dy06                       # add corrections to the CIP

rc2i = erfa.c2ixys(x, y, s)                     # GCRS -> CIRS
era = erfa.era00(ut11, ut12)                    # Earth rotation angle
rc2ti = erfa.rz(era, rc2i)                      # CIRS -> TIRS

sp = erfa.sp00(tt1, tt2)                        # TIO locator
rpom = erfa.pom00(xp, yp, sp)                   # polar motion matrix
rc2it = erfa.rxr(rpom, rc2ti)                   # TIRS -> ITRS

print(rc2it)

ra  = 101.287154 * DD2R                         # Sirius, ICRS
dec = -16.716117 * DD2R

v_gcrs = erfa.s2c(ra, dec)                      # unit vector in the GCRS
v_itrs = erfa.rxp(rc2it, v_gcrs)                # the same in the ITRS

lon, lat = erfa.c2s(v_itrs)
lon = erfa.anpm(lon)                            # between -180 and +180 deg

print(f"Sirius is at the zenith at longitude {lon * DR2D:.3f} deg (east), "
      f"latitude {lat * DR2D:.3f} deg")
