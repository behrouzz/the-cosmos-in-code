from astropy.time import Time
from astropy.utils import iers

table = iers.IERS_Auto.open()
t = Time('2024-02-10 22:32:37', scale='utc')

xp, yp = table.pm_xy(t)
dx, dy = table.dcip_xy(t)
print(f'UT1-UTC: {table.ut1_utc(t):.6f}')
print(f'xp, yp:  {xp:.6f}  {yp:.6f}')
print(f'dX, dY:  {dx:.6f}  {dy:.6f}')
