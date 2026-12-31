import numpy as np

m_sirius = -1.46
m_polaris = 1.98

ratio = 10**(0.4 * (m_polaris - m_sirius))
print(f'Sirius looks {ratio:.1f} times brighter than Polaris')

# the other way round: from a flux ratio to a magnitude difference
print(f'A star 100 times fainter is {2.5 * np.log10(100):.1f} mag fainter')
