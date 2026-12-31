b = 2.898e-3        # Wien's constant, metre kelvin

for name, T in [('Betelgeuse', 3600), ('Sun', 5772), ('Sirius', 9940)]:
    peak_nm = b / T * 1e9
    print(f'{name:10s} T = {T:5d} K  peak at {peak_nm:4.0f} nm')
