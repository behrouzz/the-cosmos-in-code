import astropy.units as u

speed = 299792458 * u.m / u.s
print(speed)

from astropy.constants import M_earth

print(M_earth.to(u.M_sun))
print((1 * u.M_sun).to(u.kg))
