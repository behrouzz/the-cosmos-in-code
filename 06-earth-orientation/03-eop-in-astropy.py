"""The Cosmos in Code: Chapter 6, Earth orientation parameters

Section: Earth orientation parameters in Astropy
"""

# %%
from astropy.time import Time

t = Time('2026-08-01 23:00:00', scale='utc')
print(t.delta_ut1_utc)
print(t.ut1.iso)


# %%
import astropy.units as u
from astropy.coordinates import SkyCoord, EarthLocation, AltAz
from astropy.time import Time

sirius = SkyCoord(ra=101.28717 * u.deg, dec=-16.71611 * u.deg)
paris = EarthLocation(lat=48.8575 * u.deg, lon=2.3514 * u.deg,
                      height=35 * u.m)

for date in ['1980-01-01 23:00:00', '2026-08-01 23:00:00']:
    t = Time(date)
    true = sirius.transform_to(AltAz(obstime=t, location=paris))
    t_wrong = Time(date)
    t_wrong.delta_ut1_utc = 0          # pretend that UT1 = UTC
    wrong = sirius.transform_to(AltAz(obstime=t_wrong, location=paris))
    print(f'{date[:10]}  UT1-UTC = {t.delta_ut1_utc:+.3f} s  '
          f'error = {true.separation(wrong).arcsec:.1f} arcsec')


# %%
from astropy.utils import iers

table = iers.IERS_Auto.open()
cols = ['MJD', 'UT1_UTC', 'PM_x', 'PM_y', 'dX_2000A', 'dY_2000A']
print(table[cols][-3:])


# %%
from astropy.utils import iers

iers.conf.auto_download = False     # never download: work offline
iers.conf.auto_max_age = 60         # accept a table up to 60 days old


# %%
from astropy.time import Time
from astropy.utils import iers

table = iers.IERS_Auto.open()
t = Time('2024-02-10 22:32:37', scale='utc')

xp, yp = table.pm_xy(t)
dx, dy = table.dcip_xy(t)
print(f'UT1-UTC: {table.ut1_utc(t):.6f}')
print(f'xp, yp:  {xp:.6f}  {yp:.6f}')
print(f'dX, dY:  {dx:.6f}  {dy:.6f}')


# %%
from astropy.time import Time
from astropy.utils import iers

table = iers.IERS_Auto.open()
t = Time(['1965-01-01', '2024-06-01', '2027-03-01', '2030-01-01'])
dut1, status = table.ut1_utc(t, return_status=True)
for date, value, code in zip(t.iso, dut1, status):
    print(date[:10], f'{value:+.4f}', code)


# %%
from astropy.utils import iers

leap = iers.LeapSeconds.auto_open()
print(leap[-4:])
print('Valid until:', leap.expires)
