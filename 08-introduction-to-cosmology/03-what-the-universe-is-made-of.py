"""The Cosmos in Code: Chapter 8, Introduction to cosmology

Section: What the Universe is made of
"""

# %%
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


# %%
z_rad_matter = Om / Or - 1
z_matter_de = (Ode / Om)**(1 / 3) - 1
print(f'radiation = matter at z = {z_rad_matter:.0f}')
print(f'matter = dark energy at z = {z_matter_de:.2f}')
