from astropy.cosmology import FlatLambdaCDM, Planck18

matter_only = FlatLambdaCDM(H0=67.66, Om0=1.0)
print(matter_only.Om0, matter_only.Ode0)
print(f'{matter_only.age(0):.2f}')

from astropy.cosmology import LambdaCDM

closed = LambdaCDM(H0=67.66, Om0=0.31, Ode0=0.79)
print(f'Ok0 = {closed.Ok0:.2f}')
d_flat = Planck18.angular_diameter_distance(1100)
d_closed = closed.angular_diameter_distance(1100)
print(f'D_A of the CMB: flat {d_flat:.1f}, closed {d_closed:.1f}')
