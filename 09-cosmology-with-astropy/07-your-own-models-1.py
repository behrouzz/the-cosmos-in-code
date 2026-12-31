from astropy.cosmology import FlatLambdaCDM, Planck18

matter_only = FlatLambdaCDM(H0=67.66, Om0=1.0)
print(matter_only.Om0, matter_only.Ode0)
print(f'{matter_only.age(0):.2f}')
