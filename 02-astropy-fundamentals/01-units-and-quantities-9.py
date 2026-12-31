from astropy.constants import G, M_earth, M_sun, au

F = G * M_earth * M_sun / au**2
print(F)
print(F.to('N'))
