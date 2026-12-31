import astropy.units as u

speed = 299792458 * u.m / u.s
print(speed)

lam = 6564.6 * u.AA
print(lam.to(u.nm))
print(lam.to(u.THz, equivalencies=u.spectral()))
