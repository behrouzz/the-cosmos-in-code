import astropy.units as u

speed = 299792458 * u.m / u.s
print(speed)

try:
    print(3 * u.m + 2 * u.s)
except u.UnitConversionError as e:
    print('Error:', e)
