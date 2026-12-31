from astropy.cosmology import FlatLambdaCDM, Planck18

matter_only = FlatLambdaCDM(H0=67.66, Om0=1.0)
print(matter_only.Om0, matter_only.Ode0)
print(f'{matter_only.age(0):.2f}')

high_h0 = Planck18.clone(name='Planck18 with H0 = 73', H0=73)
print(high_h0.name)
print(f'{Planck18.age(0):.2f}  {high_h0.age(0):.2f}')
