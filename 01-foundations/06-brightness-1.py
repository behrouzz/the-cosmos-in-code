import numpy as np

L_sun = 3.828e26        # luminosity of the Sun, in watts
au = 1.496e11           # 1 astronomical unit, in metres

for d_au in (1, 2, 5.2):
    d = d_au * au                       # distance in metres
    F = L_sun / (4 * np.pi * d**2)      # flux in W/m²
    print(f'At {d_au:3} au from the Sun: F = {F:6.1f} W/m²')
