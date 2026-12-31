from astropy.cosmology import Planck18 as cosmo

for z in [0, 0.0948, 1, 2.28]:
    print(f'z = {z:6.4f}  H = {cosmo.H(z):.1f}')
