"""The Cosmos in Code: Chapter 6, Earth orientation parameters

Section: The long history with the iers package
"""

# %%
from iers import EOP

eop = EOP(kind=3)
table = eop.table
print(table[['mjd', 'px', 'py', 'ut1_tai']].head(3))
print(table[['mjd', 'px', 'py', 'ut1_tai']].tail(3))


# %%
from astropy.time import Time
from iers import EOP

eop = EOP(kind=3)
values = eop.get_eop('1965-01-01 00:00:00')
print(f"UT1-TAI: {values['ut1_tai']:.3f} s")
print('TAI:', Time('1965-01-01 00:00:00').tai.iso)


# %%
from iers import EOP

old = EOP(kind=4).table
print(old.head(3))


# %%
import matplotlib.pyplot as plt
from astropy.time import Time
from iers import EOP

old = EOP(kind=4).table
new = EOP(kind=3).table
new = new[new['ut1_tai'].notna()]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 3.8))
for ax, table in ((ax1, old), (ax2, new)):
    year = Time(table['mjd'].to_numpy(), format='mjd').decimalyear
    delta_t = 32.184 - table['ut1_tai'].to_numpy()    # seconds
    if ax is ax1:
        delta_t = delta_t / 3600                      # hours
    ax.plot(year, delta_t)
    ax.set_xlabel('Year')
ax1.set_ylabel('ΔT (hours)')
ax2.set_ylabel('ΔT (seconds)')
plt.show()
