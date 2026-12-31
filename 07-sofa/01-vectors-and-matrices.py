"""The Cosmos in Code: Chapter 7, Standards of Fundamental Astronomy (SOFA)

Section: Vectors and matrices
"""

# %%
import erfa

ra = erfa.tf2a("+", 6, 45, 8.917)       # hours, minutes, seconds
dec = erfa.af2a("-", 16, 42, 58.02)     # degrees, arcmin, arcsec
print(ra, dec)
print(ra * erfa.DR2D, dec * erfa.DR2D)


# %%
sign, hms = erfa.a2tf(3, ra)
print(sign, hms)
sign, dms = erfa.a2af(2, dec)
print(sign, dms)


# %%
d = dms
print(f"{sign.decode()}{d['h']:02d} {d['m']:02d} {d['s']:02d}.{d['f']:02d}")


# %%
p = erfa.s2c(ra, dec)
print(p)

ra2, dec2 = erfa.c2s(p)
print(erfa.anp(ra2) * erfa.DR2D, dec2 * erfa.DR2D)


# %%
RKM = 6375.0        # Earth radius in km

# longitude and latitude of London and Sydney, in radians
lon_l, lat_l = -0.2 * erfa.DD2R, 51.5 * erfa.DD2R
lon_s, lat_s = 151.2 * erfa.DD2R, -33.9 * erfa.DD2R

dist = erfa.seps(lon_l, lat_l, lon_s, lat_s) * RKM
head = erfa.pas(lon_l, lat_l, lon_s, lat_s) * erfa.DR2D
print(f"{dist:.0f} km, {head:.0f} deg")


# %%
r = erfa.ir()                       # identity matrix: no rotation
r = erfa.rz(90 * erfa.DD2R, r)      # turn the axes by 90 deg about z

p_new = erfa.rxp(r, p)              # Sirius in the new axes
ra_new, dec_new = erfa.c2s(p_new)
print(ra_new * erfa.DR2D, dec_new * erfa.DR2D)


# %%
print(r.round(6))


# %%
v = erfa.rm2v(r)
print(v)
