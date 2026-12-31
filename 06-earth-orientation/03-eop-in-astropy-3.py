from astropy.utils import iers

table = iers.IERS_Auto.open()
cols = ['MJD', 'UT1_UTC', 'PM_x', 'PM_y', 'dX_2000A', 'dY_2000A']
print(table[cols][-3:])
