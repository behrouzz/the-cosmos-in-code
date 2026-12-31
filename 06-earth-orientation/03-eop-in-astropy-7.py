from astropy.utils import iers

leap = iers.LeapSeconds.auto_open()
print(leap[-4:])
print('Valid until:', leap.expires)
