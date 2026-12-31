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

utc1, utc2 = erfa.dtf2d("UTC", 2006, 1, 15, 21, 24, 37.5)

dut = 0.3341                               # UT1-UTC in seconds (from IERS)
ut11, ut12 = erfa.utcut1(utc1, utc2, dut)

print("UTC", show("UTC", utc1, utc2, 6))
print("UT1", show("UT1", ut11, ut12, 6))

tai1, tai2 = erfa.utctai(utc1, utc2)
tt1, tt2   = erfa.taitt(tai1, tai2)
tcg1, tcg2 = erfa.tttcg(tt1, tt2)

print("TAI", show("TAI", tai1, tai2, 6))
print("TT ", show("TT", tt1, tt2, 6))
print("TCG", show("TCG", tcg1, tcg2, 6))

g = 6.24 + 0.017202 * ((tt1 - 2451545.0) + tt2)
print(f"simple formula: {0.001657 * np.sin(g) * 1000:.4f} ms")
