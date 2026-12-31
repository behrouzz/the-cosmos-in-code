km_per_Mpc = 3.0857e19                 # one megaparsec in km
seconds_per_Gyr = 3.156e16             # one billion years in seconds

H0 = 67.66                             # km/s/Mpc
hubble_time = km_per_Mpc / H0 / seconds_per_Gyr
print(f'Hubble time: {hubble_time:.2f} billion years')
