# -9999 is used for 'no value': keep only real measurements
good = (stars['logg'] > -100) & (stars['fe_h'] > -100)
stars = stars[good]
print(len(stars))

import matplotlib.pyplot as plt

plt.scatter(stars['teff'], stars['logg'], c=stars['fe_h'], s=2,
            vmin=-1.5, vmax=0.4)
plt.gca().invert_xaxis()
plt.gca().invert_yaxis()
plt.xlabel('Effective temperature (K)')
plt.ylabel('Surface gravity, log g')
plt.colorbar(label='[Fe/H]')
plt.show()
