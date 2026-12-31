lam_emit = 6564.6       # H-alpha in the laboratory, angstrom
lam_obs = 7187.4        # H-alpha in the spectrum of a galaxy, angstrom

z = (lam_obs - lam_emit) / lam_emit
print(f'Redshift z = {z:.4f}')
print(f'Velocity  v = c z = {299792.458 * z:,.0f} km/s')
