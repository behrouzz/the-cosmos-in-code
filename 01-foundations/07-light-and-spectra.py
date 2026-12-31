"""The Cosmos in Code: Chapter 1, Foundations

Section: What light tells us: spectra
"""

# %%
b = 2.898e-3        # Wien's constant, metre kelvin

for name, T in [('Betelgeuse', 3600), ('Sun', 5772), ('Sirius', 9940)]:
    peak_nm = b / T * 1e9
    print(f'{name:10s} T = {T:5d} K  peak at {peak_nm:4.0f} nm')


# %%
lam_emit = 6564.6       # H-alpha in the laboratory, angstrom
lam_obs = 7187.4        # H-alpha in the spectrum of a galaxy, angstrom

z = (lam_obs - lam_emit) / lam_emit
print(f'Redshift z = {z:.4f}')
print(f'Velocity  v = c z = {299792.458 * z:,.0f} km/s')
