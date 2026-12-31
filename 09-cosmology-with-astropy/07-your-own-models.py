"""The Cosmos in Code: Chapter 9, Cosmology with Astropy

Section: Your own models
"""

# %%
from astropy.cosmology import FlatLambdaCDM, Planck18

matter_only = FlatLambdaCDM(H0=67.66, Om0=1.0)
print(matter_only.Om0, matter_only.Ode0)
print(f'{matter_only.age(0):.2f}')


# %%
import numpy as np
import matplotlib.pyplot as plt

z = np.concatenate([np.logspace(3, -3, 300), [0],
                    -np.logspace(-3, np.log10(0.6), 100)])

models = [('Planck 2018', Planck18, 'tab:blue'),
          ('matter only', matter_only, 'tab:red')]

for label, model, color in models:
    t = model.age(z).value             # Gyr
    a = model.scale_factor(z)
    plt.plot(t, a, color=color, label=label)
    plt.plot(model.age(0).value, 1, 'o', color=color)

plt.xlim(0, 30)
plt.ylim(0, 2.6)
plt.xlabel('Time since the Big Bang (billion years)')
plt.ylabel('Scale factor a')
plt.legend()
plt.show()


# %%
high_h0 = Planck18.clone(name='Planck18 with H0 = 73', H0=73)
print(high_h0.name)
print(f'{Planck18.age(0):.2f}  {high_h0.age(0):.2f}')


# %%
from astropy.cosmology import LambdaCDM

closed = LambdaCDM(H0=67.66, Om0=0.31, Ode0=0.79)
print(f'Ok0 = {closed.Ok0:.2f}')
d_flat = Planck18.angular_diameter_distance(1100)
d_closed = closed.angular_diameter_distance(1100)
print(f'D_A of the CMB: flat {d_flat:.1f}, closed {d_closed:.1f}')


# %%
from astropy.cosmology import Flatw0waCDM

desi_like = Flatw0waCDM(H0=67.66, Om0=0.31, w0=-0.75, wa=-0.86)
for z in [0.5, 1, 2.28]:
    d1 = Planck18.luminosity_distance(z)
    d2 = desi_like.luminosity_distance(z)
    print(f'z = {z:4}: D_L changes by {100 * (d2 / d1 - 1):+.1f} %')
print(f'age: {Planck18.age(0):.2f} and {desi_like.age(0):.2f}')
