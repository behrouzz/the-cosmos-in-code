"""The Cosmos in Code: Chapter 8, Introduction to cosmology

Section: Redshift and Hubble's law
"""

# %%
import numpy as np
import pandas as pd

url = ('https://github.com/behrouzz/astrodatascience/raw/main/'
       'data/hubble1929.csv')

df = pd.read_csv(url)
print(len(df))
print(df[:5])

slope, intercept = np.polyfit(df['distance'], df['velocity'], 1)
print(f'H0 = {slope:.0f} km/s/Mpc')


# %%
km_per_Mpc = 3.0857e19                 # one megaparsec in km
seconds_per_Gyr = 3.156e16             # one billion years in seconds

H0 = 67.66                             # km/s/Mpc
hubble_time = km_per_Mpc / H0 / seconds_per_Gyr
print(f'Hubble time: {hubble_time:.2f} billion years')
