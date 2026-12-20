import numpy as np
from scipy.stats import norm, beta
x = np.sort([2, 5, 1, 3, 3, 7, 4])
q = 0.75
gamma = 0.95
method = 2
n = len(x)
a = 1 - gamma
if method == 1:
    z = norm.ppf(1 - a/2)
    d = z * np.sqrt(q * (1-q) / n)
    L = np.quantile(x, max(0, q-d), method='inverted_cdf')
    U = np.quantile(x, min(1, q+d), method='inverted_cdf')
elif method == 2:
    L = x[max(0, int(beta.ppf(a/2, n*q, n*(1-q+1))))]
    U = x[min(n-1, int(beta.ppf(1-a/2, n*q+1, n*(1-q))))]
print(f"Доверительный интервал: [{L}, {U}]")
