"""The Cosmos in Code: Chapter 2, Astropy fundamentals

Section: Units and quantities
"""

# %%
import astropy.units as u

speed = 299792458 * u.m / u.s
print(speed)


# %%
print(speed.value)
print(speed.unit)


# %%
print(speed.to(u.km / u.h))
print(speed.to('km/h'))


# %%
d = 4.25 * u.lyr
print(d.to(u.pc))
print(d.to(u.au))


# %%
v = 20 * u.km / u.s
t = d / v
print(t)
print(t.to(u.yr))


# %%
try:
    print(3 * u.m + 2 * u.s)
except u.UnitConversionError as e:
    print('Error:', e)


# %%
print(3 * u.m + 20 * u.cm)


# %%
from astropy.constants import G
print(G)


# %%
from astropy.constants import G, M_earth, M_sun, au

F = G * M_earth * M_sun / au**2
print(F)
print(F.to('N'))


# %%
from astropy.constants import M_earth

print(M_earth.to(u.M_sun))
print((1 * u.M_sun).to(u.kg))


# %%
import numpy as np

m = 5 * u.kg
v = np.array([0, 25, 50, 75, 100]) * u.m / u.s
E = 0.5 * m * v**2
print(E)
print(E.to(u.J))


# %%
p = 768.07 * u.mas
d = p.to(u.pc, equivalencies=u.parallax())
print(d)


# %%
lam = 6564.6 * u.AA
print(lam.to(u.nm))
print(lam.to(u.THz, equivalencies=u.spectral()))
