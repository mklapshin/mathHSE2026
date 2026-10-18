import numpy as np; from scipy.stats import bootstrap # Подключаем библиотеку NumPy для работы с массивами, импортируем функцию бутстрепа для построения доверительного интервала
def bootci(est, x, level=0.95, n_resamples=10000): # Определяем функцию построения доверительного интервала
    return bootstrap((np.asarray(x),), est, confidence_level=level,n_resamples=n_resamples, vectorized=False).confidence_interval  # Передаём выборку и функцию оценки, задаём уровень доверия, задаём число бутстреп-повторений и возвращаем границы интервала
sample = np.array(input("Введите выборку через пробел: ").split(), float) # ввод значений выборки
cint = bootci(np.mean, sample) # Строим 95%-й бутстреп-доверительный интервал для среднего значения выборки
print(cint.low, cint.high) # Выводим нижнюю и верхнюю границы доверительного интервала
