import erfa

DD2R, DR2D = erfa.DD2R, erfa.DR2D

ra, dec = 266.416833 * DD2R, -29.007806 * DD2R      # Sgr A*, ICRS
l, b = erfa.icrs2g(ra, dec)
print(f"l = {l * DR2D:.3f}, b = {b * DR2D:.3f}")
