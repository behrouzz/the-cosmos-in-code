"""The Cosmos in Code: Chapter 2, Astropy fundamentals

Section: Tables
"""

# %%
import astropy.units as u
from astropy.table import QTable

names = ['Sun', 'Earth', 'Moon']
mass = [1.989e30, 5.972e24, 7.348e22] * u.kg
radius = [696340, 6371, 1737] * u.km

t = QTable([names, mass, radius], names=['name', 'mass', 'radius'])
print(t)


# %%
print(len(t))
print(t.colnames)


# %%
print(t['mass'])


# %%
print(t['radius'][1])


# %%
print(t['mass'].unit)
print(t['mass'].value)


# %%
t.add_row(['Venus', 4.867e24 * u.kg, 6052 * u.km])
print(t)


# %%
from astropy.constants import G

t['v_esc'] = (2 * G * t['mass'] / t['radius']) ** 0.5
print(t['v_esc'].unit)


# %%
t['v_esc'] = t['v_esc'].to(u.km / u.s)
t['v_esc'].info.format = '.2f'
print(t)


# %%
fast = t['v_esc'] > 5 * u.km / u.s
print(fast)


# %%
print(t[fast])


# %%
t.sort('v_esc')
print(t['name', 'v_esc'])


# %%
from astropy.table import MaskedColumn, Table

rv = MaskedColumn([12.3, 0.0, -45.1], unit='km/s',
                  mask=[False, True, False])
stars = Table({'star': ['A', 'B', 'C'], 'rv': rv})
print(stars)


# %%
print(stars['rv'].mask)
print(stars['rv'].mask.sum())


# %%
has_rv = ~stars['rv'].mask
print(stars[has_rv])


# %%
print(stars['rv'].mean())


# %%
t.write('bodies.ecsv', overwrite=True)
t2 = QTable.read('bodies.ecsv')
print(t2['radius'].unit)
