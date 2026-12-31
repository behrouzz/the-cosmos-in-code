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

rc2i = erfa.c2i06a(tt1, tt2)
x, y = erfa.bpn2xy(rc2i)
print(rc2i)
print(f"X = {x:.12f}  Y = {y:.12f}")
