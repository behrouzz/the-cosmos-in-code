import numpy as np

def absolute_magnitude(m, d_pc, extinction=0.0):
    """Absolute magnitude from apparent magnitude and distance."""
    return m - 5 * np.log10(d_pc / 10) - extinction

print(f'Sirius: M = {absolute_magnitude(-1.46, 2.64):.2f}')
print(f'Sun:    M = {absolute_magnitude(-26.74, 4.848e-6):.2f}')
print(f'Rigel:  M = {absolute_magnitude(0.13, 260):.2f}')
