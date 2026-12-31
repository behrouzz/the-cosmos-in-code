"""The Cosmos in Code: Chapter 1, Foundations

Section: Brightness: magnitudes and colours
"""

# %%
import numpy as np

L_sun = 3.828e26        # luminosity of the Sun, in watts
au = 1.496e11           # 1 astronomical unit, in metres

for d_au in (1, 2, 5.2):
    d = d_au * au                       # distance in metres
    F = L_sun / (4 * np.pi * d**2)      # flux in W/m²
    print(f'At {d_au:3} au from the Sun: F = {F:6.1f} W/m²')


# %%
import numpy as np

m_sirius = -1.46
m_polaris = 1.98

ratio = 10**(0.4 * (m_polaris - m_sirius))
print(f'Sirius looks {ratio:.1f} times brighter than Polaris')

# the other way round: from a flux ratio to a magnitude difference
print(f'A star 100 times fainter is {2.5 * np.log10(100):.1f} mag fainter')


# %%
import numpy as np

def absolute_magnitude(m, d_pc, extinction=0.0):
    """Absolute magnitude from apparent magnitude and distance."""
    return m - 5 * np.log10(d_pc / 10) - extinction

print(f'Sirius: M = {absolute_magnitude(-1.46, 2.64):.2f}')
print(f'Sun:    M = {absolute_magnitude(-26.74, 4.848e-6):.2f}')
print(f'Rigel:  M = {absolute_magnitude(0.13, 260):.2f}')


# %%
b_sirius, v_sirius = -1.46, -1.46
b_betel, v_betel = 2.27, 0.42

print(f'Sirius     B-V = {b_sirius - v_sirius:.2f}')
print(f'Betelgeuse B-V = {b_betel - v_betel:.2f}')
