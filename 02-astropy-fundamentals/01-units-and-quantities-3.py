import astropy.units as u

speed = 299792458 * u.m / u.s
print(speed)

print(speed.to(u.km / u.h))
print(speed.to('km/h'))
