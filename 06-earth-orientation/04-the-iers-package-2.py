from astropy.time import Time
from iers import EOP

eop = EOP(kind=3)
values = eop.get_eop('1965-01-01 00:00:00')
print(f"UT1-TAI: {values['ut1_tai']:.3f} s")
print('TAI:', Time('1965-01-01 00:00:00').tai.iso)
