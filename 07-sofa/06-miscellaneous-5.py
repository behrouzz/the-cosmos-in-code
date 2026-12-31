import erfa

DD2R, DR2D = erfa.DD2R, erfa.DR2D

tt1, tt2 = erfa.dtf2d("TT", 2024, 1, 3, 12, 0, 0.0)

pvh, pvb = erfa.epv00(tt1, tt2)       # the Earth, from the Sun
moon = erfa.moon98(tt1, tt2)          # the Moon, from the Earth
jupiter = erfa.plan94(tt1, tt2, 5)    # Jupiter, from the Sun

print(f"Earth-Sun  : {erfa.pm(pvh['p']):.4f} au")
print(f"Earth-Moon : {erfa.pm(moon['p']) * erfa.DAU / 1000:,.0f} km")
print(f"Sun-Jupiter: {erfa.pm(jupiter['p']):.3f} au")
