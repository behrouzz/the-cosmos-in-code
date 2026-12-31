import numpy as np
import matplotlib.pyplot as plt

Om, Ode, Or = 0.3097, 0.6889, 0.000091
a = np.logspace(-6, 1, 200)

plt.plot(a, Or / a**4, label='radiation')
plt.plot(a, Om / a**3, label='matter')
plt.plot(a, Ode * np.ones_like(a), label='dark energy')
plt.axvline(1, color='0.5', ls=':')
plt.xscale('log')
plt.yscale('log')
plt.xlabel('Scale factor a')
plt.ylabel('Density / critical density today')
plt.legend()
plt.show()
