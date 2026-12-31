"""The Cosmos in Code: Chapter 7, Standards of Fundamental Astronomy (SOFA)

Section: Other tools
"""

# %%
import erfa

DD2R, DR2D = erfa.DD2R, erfa.DR2D


# %%
ra, dec = 152.092963 * DD2R, 11.967208 * DD2R       # Regulus, ICRS

for year in (2000, 2024):
    tt1, tt2 = erfa.dtf2d("TT", year, 1, 1, 12, 0, 0.0)
    lon, lat = erfa.eqec06(tt1, tt2, ra, dec)
    print(f"{year}: longitude = {lon * DR2D:.4f}, latitude = {lat * DR2D:.4f}")


# %%
ra, dec = 266.416833 * DD2R, -29.007806 * DD2R      # Sgr A*, ICRS
l, b = erfa.icrs2g(ra, dec)
print(f"l = {l * DR2D:.3f}, b = {b * DR2D:.3f}")


# %%
elong, phi, height = 7.744084 * DD2R, 48.583136 * DD2R, 140.0
xyz = erfa.gd2gc(erfa.WGS84, elong, phi, height)
print("position (km):", (xyz / 1000).round(3))
print(f"distance from the centre: {erfa.pm(xyz) / 1000:.3f} km")


# %%
tt1, tt2 = erfa.dtf2d("TT", 2024, 1, 3, 12, 0, 0.0)

pvh, pvb = erfa.epv00(tt1, tt2)       # the Earth, from the Sun
moon = erfa.moon98(tt1, tt2)          # the Moon, from the Earth
jupiter = erfa.plan94(tt1, tt2, 5)    # Jupiter, from the Sun

print(f"Earth-Sun  : {erfa.pm(pvh['p']):.4f} au")
print(f"Earth-Moon : {erfa.pm(moon['p']) * erfa.DAU / 1000:,.0f} km")
print(f"Sun-Jupiter: {erfa.pm(jupiter['p']):.3f} au")
