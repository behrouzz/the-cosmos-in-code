"""The Cosmos in Code: Chapter 9, Cosmology with Astropy

Section: Ready-made models
"""

# %%
from astropy.cosmology import Planck18

print(Planck18.H0)
print('Om0     =', Planck18.Om0)
print('Ode0    =', Planck18.Ode0)
print('Ob0     =', Planck18.Ob0)
print('Ogamma0 =', Planck18.Ogamma0)
print('Onu0    =', Planck18.Onu0)
print('Tcmb0   =', Planck18.Tcmb0)
print('Age     =', Planck18.age(0))


# %%
from astropy.cosmology import realizations, WMAP9

print(', '.join(realizations.available))
print(WMAP9.H0, WMAP9.Om0, f'{WMAP9.age(0):.3f}')


# %%
from astropy.cosmology import Planck18 as cosmo
