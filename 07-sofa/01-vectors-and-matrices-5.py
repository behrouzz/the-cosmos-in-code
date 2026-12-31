import erfa

ra = erfa.tf2a("+", 6, 45, 8.917)       # hours, minutes, seconds
dec = erfa.af2a("-", 16, 42, 58.02)     # degrees, arcmin, arcsec
print(ra, dec)
print(ra * erfa.DR2D, dec * erfa.DR2D)

RKM = 6375.0        # Earth radius in km

# longitude and latitude of London and Sydney, in radians
lon_l, lat_l = -0.2 * erfa.DD2R, 51.5 * erfa.DD2R
lon_s, lat_s = 151.2 * erfa.DD2R, -33.9 * erfa.DD2R

dist = erfa.seps(lon_l, lat_l, lon_s, lat_s) * RKM
head = erfa.pas(lon_l, lat_l, lon_s, lat_s) * erfa.DR2D
print(f"{dist:.0f} km, {head:.0f} deg")
