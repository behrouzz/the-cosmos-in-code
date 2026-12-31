import numpy as np
import pandas as pd

url = ('https://github.com/behrouzz/the-cosmos-in-code/raw/main/'
       'data/hubble1929.csv')

df = pd.read_csv(url)
print(len(df))
print(df[:5])

slope, intercept = np.polyfit(df['distance'], df['velocity'], 1)
print(f'H0 = {slope:.0f} km/s/Mpc')
