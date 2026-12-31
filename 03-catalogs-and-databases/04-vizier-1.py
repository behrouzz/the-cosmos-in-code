from astroquery.vizier import Vizier

catalogs = Vizier.find_catalogs('2MASS point sources')
for name, cat in catalogs.items():
    print(name, ':', cat.description)
