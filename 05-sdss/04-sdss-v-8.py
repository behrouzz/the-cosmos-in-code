# -9999 is used for 'no value': keep only real measurements
good = (stars['logg'] > -100) & (stars['fe_h'] > -100)
stars = stars[good]
print(len(stars))
