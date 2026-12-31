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
