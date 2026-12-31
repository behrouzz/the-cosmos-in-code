from astroquery.jplhorizons import Horizons

mars = Horizons(id='499', location='500',
                epochs={'start': '2027-01-01', 'stop': '2027-01-05',
                        'step': '1d'})
eph = mars.ephemerides()
eph['RA'].info.format = '.4f'
eph['DEC'].info.format = '.4f'
eph['delta'].info.format = '.4f'
print(eph['datetime_str', 'RA', 'DEC', 'V', 'delta'])
