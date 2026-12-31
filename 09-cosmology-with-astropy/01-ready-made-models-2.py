from astropy.cosmology import realizations, WMAP9

print(', '.join(realizations.available))
print(WMAP9.H0, WMAP9.Om0, f'{WMAP9.age(0):.3f}')
