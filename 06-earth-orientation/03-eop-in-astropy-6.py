from astropy.time import Time
from astropy.utils import iers

table = iers.IERS_Auto.open()
t = Time(['1965-01-01', '2024-06-01', '2027-03-01', '2030-01-01'])
dut1, status = table.ut1_utc(t, return_status=True)
for date, value, code in zip(t.iso, dut1, status):
    print(date[:10], f'{value:+.4f}', code)
