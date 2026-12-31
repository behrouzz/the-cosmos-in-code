import erfa

DD2R, DR2D = erfa.DD2R, erfa.DR2D

ra, dec = 152.092963 * DD2R, 11.967208 * DD2R       # Regulus, ICRS

for year in (2000, 2024):
    tt1, tt2 = erfa.dtf2d("TT", year, 1, 1, 12, 0, 0.0)
    lon, lat = erfa.eqec06(tt1, tt2, ra, dec)
    print(f"{year}: longitude = {lon * DR2D:.4f}, latitude = {lat * DR2D:.4f}")
