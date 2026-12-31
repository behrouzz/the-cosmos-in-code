import astropy.units as u

speed = 299792458 * u.m / u.s
print(speed)

p = 768.07 * u.mas
d = p.to(u.pc, equivalencies=u.parallax())
print(d)
