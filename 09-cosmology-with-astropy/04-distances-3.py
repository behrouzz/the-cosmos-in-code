import numpy as np
from astropy.cosmology import Planck18 as cosmo

horizon = cosmo.comoving_distance(np.inf)
print(f'{horizon:.0f} = {horizon.to("Glyr"):.1f}')
print(f'{cosmo.comoving_distance(1100).to("Glyr"):.1f}')
