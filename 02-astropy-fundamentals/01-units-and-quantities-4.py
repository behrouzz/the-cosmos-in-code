import astropy.units as u

speed = 299792458 * u.m / u.s
print(speed)

d = 4.25 * u.lyr
print(d.to(u.pc))
print(d.to(u.au))
