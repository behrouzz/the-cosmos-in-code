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
