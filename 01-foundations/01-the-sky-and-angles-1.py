# right ascension of Sirius: 6h 45m 8.92s
h, m, s = 6, 45, 8.92
ra_hours = h + m/60 + s/3600
ra_deg = ra_hours * 15
print(f'RA  = {ra_hours:.6f} h = {ra_deg:.5f} deg')

# declination of Sirius: -16 deg 42' 58.0"
d, am, asec = 16, 42, 58.0
dec_deg = -(d + am/60 + asec/3600)
print(f'Dec = {dec_deg:.5f} deg')
