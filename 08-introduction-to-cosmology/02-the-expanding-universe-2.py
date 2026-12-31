import numpy as np
from scipy.integrate import quad

hubble_time = 14.45                    # 1/H0 in billions of years
Om, Ode, Or = 0.3097, 0.6889, 0.000091

def integrand(a):
    return 1 / np.sqrt(Or / a**2 + Om / a + Ode * a**2)

age, error = quad(integrand, 0, 1)
print(f'Age of the Universe: {age * hubble_time:.2f} billion years')
