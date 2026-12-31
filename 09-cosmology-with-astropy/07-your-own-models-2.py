from astropy.cosmology import FlatLambdaCDM, Planck18

matter_only = FlatLambdaCDM(H0=67.66, Om0=1.0)
print(matter_only.Om0, matter_only.Ode0)
print(f'{matter_only.age(0):.2f}')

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
