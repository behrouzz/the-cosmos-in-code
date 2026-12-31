from astropy.cosmology import FlatLambdaCDM, Planck18

matter_only = FlatLambdaCDM(H0=67.66, Om0=1.0)
print(matter_only.Om0, matter_only.Ode0)
print(f'{matter_only.age(0):.2f}')

from astropy.cosmology import Flatw0waCDM

desi_like = Flatw0waCDM(H0=67.66, Om0=0.31, w0=-0.75, wa=-0.86)
for z in [0.5, 1, 2.28]:
    d1 = Planck18.luminosity_distance(z)
    d2 = desi_like.luminosity_distance(z)
    print(f'z = {z:4}: D_L changes by {100 * (d2 / d1 - 1):+.1f} %')
print(f'age: {Planck18.age(0):.2f} and {desi_like.age(0):.2f}')
