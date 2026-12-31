from astroquery.simbad import Simbad
from astroquery.vizier import Vizier

simbad = Simbad()
simbad.server = 'simbad.harvard.edu'

vizier = Vizier()
vizier.VIZIER_SERVER = 'vizier.cfa.harvard.edu'
