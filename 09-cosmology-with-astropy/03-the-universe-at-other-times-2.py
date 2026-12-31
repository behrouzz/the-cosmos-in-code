from astropy.cosmology import Planck18 as cosmo

for z in [0, 0.0948, 1, 2.28]:
    print(f'z = {z:6.4f}  H = {cosmo.H(z):.1f}')

for z in [0, 0.0948, 2.28, 1100, 10000]:
    radiation = cosmo.Ogamma(z) + cosmo.Onu(z)
    print(f'z = {z:7g}:  matter {cosmo.Om(z):.3f}, '
          f'dark energy {cosmo.Ode(z):.3f}, radiation {radiation:.3f}')
