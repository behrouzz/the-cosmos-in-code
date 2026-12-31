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
