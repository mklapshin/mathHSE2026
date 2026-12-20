import numpy as np
from scipy.stats import chi2
x = np.array([2, 5, 1, 3, 3, 7, 4])
gamma = 0.95
method = 1 # 1 — хи-квадрат, 2 — бутстреп
n = len(x)
s2 = np.var(x, ddof=1)
a = 1 - gamma
if method == 1:
    L = (n-1)*s2 / chi2.ppf(1-a/2, n-1)
    U = (n-1)*s2 / chi2.ppf(a/2, n-1)
else:
    B = np.array([np.var(np.random.choice(x, n), ddof=1)
                  for _ in range(10000)])
    L, U = np.quantile(B, [a/2, 1-a/2])
print("Доверительный интервал для дисперсии:", (L, U))
print("Доверительный интервал для СКО:", (np.sqrt(L), np.sqrt(U)))
