"""The Cosmos in Code: Chapter 1, Foundations

Section: The sky and its angles
"""

# %%
# right ascension of Sirius: 6h 45m 8.92s
h, m, s = 6, 45, 8.92
ra_hours = h + m/60 + s/3600
ra_deg = ra_hours * 15
print(f'RA  = {ra_hours:.6f} h = {ra_deg:.5f} deg')

# declination of Sirius: -16 deg 42' 58.0"
d, am, asec = 16, 42, 58.0
dec_deg = -(d + am/60 + asec/3600)
print(f'Dec = {dec_deg:.5f} deg')


# %%
import numpy as np

def separation(ra1, dec1, ra2, dec2):
    """Angle between two points on the sky (all in degrees)."""
    ra1, dec1, ra2, dec2 = np.radians([ra1, dec1, ra2, dec2])
    a = (np.sin((dec2 - dec1) / 2)**2
         + np.cos(dec1) * np.cos(dec2) * np.sin((ra2 - ra1) / 2)**2)
    return np.degrees(2 * np.arcsin(np.sqrt(a)))

# Betelgeuse and Rigel, the two brightest stars of Orion
sep = separation(88.79294, 7.40706, 78.63447, -8.20164)
print(f'Separation: {sep:.2f} degrees')
