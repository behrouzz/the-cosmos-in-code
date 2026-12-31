from astropy.cosmology import Planck18

print(Planck18.H0)
print('Om0     =', Planck18.Om0)
print('Ode0    =', Planck18.Ode0)
print('Ob0     =', Planck18.Ob0)
print('Ogamma0 =', Planck18.Ogamma0)
print('Onu0    =', Planck18.Onu0)
print('Tcmb0   =', Planck18.Tcmb0)
print('Age     =', Planck18.age(0))
