import astropy.units as u
from astropy.table import QTable

names = ['Sun', 'Earth', 'Moon']
mass = [1.989e30, 5.972e24, 7.348e22] * u.kg
radius = [696340, 6371, 1737] * u.km

t = QTable([names, mass, radius], names=['name', 'mass', 'radius'])
print(t)

t.write('bodies.ecsv', overwrite=True)
t2 = QTable.read('bodies.ecsv')
print(t2['radius'].unit)
