import erfa

DD2R, DR2D = erfa.DD2R, erfa.DR2D

elong, phi, height = 7.744084 * DD2R, 48.583136 * DD2R, 140.0
xyz = erfa.gd2gc(erfa.WGS84, elong, phi, height)
print("position (km):", (xyz / 1000).round(3))
print(f"distance from the centre: {erfa.pm(xyz) / 1000:.3f} km")
