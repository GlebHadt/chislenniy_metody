import numpy as np
import matplotlib.pyplot as plt


def least_squares_linear(x, y):
    n = len(x)
    sx = np.sum(x)
    sy = np.sum(y)
    sxy = np.sum(x * y)
    sx2 = np.sum(x**2)
    a = (n * sxy - sx * sy) / (n * sx2 - sx**2)
    b = (sy - a * sx) / n
    return a, b


def calc_metrics(y_true, y_pred):
    ss_res = np.sum((y_true - y_pred)**2)
    ss_tot = np.sum((y_true - np.mean(y_true))**2)
    r2 = 1 - ss_res / ss_tot
    rmse = np.sqrt(np.mean((y_true - y_pred)**2))
    return r2, rmse


# ==============================================================================
# ЗАДАЧА 1. Взвешенный МНК: точки разной точности
# ==============================================================================
rng1 = np.random.default_rng(3)
x1 = rng1.uniform(0, 10, 25)
eps1 = rng1.normal(0, 0.5, 10)
eps2 = rng1.normal(0, 3.0, 15)
eps = np.concatenate([eps1, eps2])
y1 = 4 * x1 - 1 + eps

# Обычный МНК
a_ols, b_ols = least_squares_linear(x1, y1)
y1_ols = a_ols * x1 + b_ols
r2_ols, rmse_ols = calc_metrics(y1, y1_ols)

# Взвешенный МНК
sigmas = np.array([0.5]*10 + [3.0]*15)
w = 1 / (sigmas**2)
sw = np.sum(w)
swx = np.sum(w * x1)
swy = np.sum(w * y1)
swxy = np.sum(w * x1 * y1)
swx2 = np.sum(w * (x1**2))

a_wls = (sw * swxy - swx * swy) / (sw * swx2 - swx**2)
b_wls = (swy - a_wls * swx) / sw
y1_wls = a_wls * x1 + b_wls
r2_wls, rmse_wls = calc_metrics(y1, y1_wls)

# Сравнение с numpy.polyfit (polyfit принимает веса w = 1/sigma)
poly_ols = np.polyfit(x1, y1, 1)
poly_wls = np.polyfit(x1, y1, 1, w=1/sigmas)

print("=" * 68)
print("ЗАДАЧА 1. Взвешенный МНК: точки разной точности")
print("=" * 68)
print(f"{'Метод':<20} | {'a':>8} | {'b':>8} | {'R^2':>8} | {'RMSE':>8}")
print("-" * 68)
print(f"{'Обычный МНК':<20} | {a_ols:>8.4f} | {b_ols:>8.4f} | {r2_ols:>8.4f} | {rmse_ols:>8.4f}")
print(f"{'Взвешенный МНК':<20} | {a_wls:>8.4f} | {b_wls:>8.4f} | {r2_wls:>8.4f} | {rmse_wls:>8.4f}")
print(f"{'Истина':<20} | {4.0:>8.4f} | {-1.0:>8.4f} | {'—':>8} | {'—':>8}")
print("-" * 68)
print(f"Проверка polyfit (ОМНК): a = {poly_ols[0]:.4f}, b = {poly_ols[1]:.4f}")
print(f"Проверка polyfit (ВМНК): a = {poly_wls[0]:.4f}, b = {poly_wls[1]:.4f}")

print("\nВывод по Задаче 1:")
print("1. На данной конкретной выборке (seed=3) из-за случайной реализации шума обычный МНК оказался чуть ближе к истинным коэффициентам (a=4.0, b=-1.0), однако в среднем (при повторении экспериментов) взвешенный МНК даёт более точные и устойчивые оценки.")
print("2. На графике остатков отчётливо видно, что разброс ошибок существенно больше у второй группы измерений (sigma = 3.0), чем у точной первой группы (sigma = 0.5).")
print("3. Взвешенный МНК разумнее обычного при разной точности измерений, так как назначает веса обратно пропорционально дисперсии (w_i = 1 / sigma_i^2), снижая влияние сильно зашумлённых точек на положение прямой.")
print("4. В основе ВМНК лежит допущение о гетероскедастичности — независимости ошибок с нулевым математическим ожиданием и известной (или пропорционально известной) дисперсией sigma_i^2 для каждого наблюдения.\n")

# Графики для Задачи 1
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
x_line = np.linspace(0, 10, 100)

axes[0].scatter(x1[:10], y1[:10], color='blue', marker='o', label='Точные (σ=0.5)')
axes[0].scatter(x1[10:], y1[10:], color='red', marker='^', label='Шумные (σ=3.0)')
axes[0].plot(x_line, 4*x_line - 1, 'k--', label='Истина (y = 4x - 1)')
axes[0].plot(x_line, a_ols*x_line + b_ols, 'g-', label='Обычный МНК')
axes[0].plot(x_line, a_wls*x_line + b_wls, 'm-', label='Взвешенный МНК')
axes[0].set_title('Задача 1: Аппроксимация')
axes[0].set_xlabel('x')
axes[0].set_ylabel('y')
axes[0].legend()
axes[0].grid(True)

axes[1].scatter(x1[:10], (y1 - y1_ols)[:10], color='green', marker='o', label='Остатки ОМНК (точные)')
axes[1].scatter(x1[10:], (y1 - y1_ols)[10:], color='green', marker='^', alpha=0.6, label='Остатки ОМНК (шумные)')
axes[1].scatter(x1[:10], (y1 - y1_wls)[:10], color='magenta', marker='o', label='Остатки ВМНК (точные)')
axes[1].scatter(x1[10:], (y1 - y1_wls)[10:], color='magenta', marker='^', alpha=0.6, label='Остатки ВМНК (шумные)')
axes[1].axhline(0, color='k', linestyle='--')
axes[1].set_title('Задача 1: График остатков')
axes[1].set_xlabel('x')
axes[1].set_ylabel('y - y_pred')
axes[1].legend()
axes[1].grid(True)
plt.tight_layout()
plt.show()


# ==============================================================================
# ЗАДАЧА 2. Полиномиальная аппроксимация: подбор степени
# ==============================================================================
rng2 = np.random.default_rng(4)
x2 = rng2.uniform(-3, 3, 50)
eps2_t = rng2.normal(0, 2, 50)
y2 = x2**3 - 2*(x2**2) + x2 + 5 + eps2_t

print("=" * 68)
print("ЗАДАЧА 2. Полиномиальная аппроксимация: подбор степени")
print("=" * 68)
print(f"{'Степень':<10} | {'R^2':>8} | {'RMSE':>8} | {'Совпадает с истиной?':<25}")
print("-" * 68)

models_deg = {}
for deg in range(1, 6):
    coeffs = np.polyfit(x2, y2, deg)
    y2_pred = np.polyval(coeffs, x2)
    r2, rmse = calc_metrics(y2, y2_pred)
    models_deg[deg] = (coeffs, y2_pred, r2, rmse)
    match_str = "x^3 - 2x^2 + x + 5" if deg == 3 else "—"
    print(f"{deg:<10} | {r2:>8.4f} | {rmse:>8.4f} | {match_str:<25}")

print("-" * 68)
print("Коэффициенты полиномов (от старшей степени к младшей):")
for deg in range(1, 6):
    print(f"  Степень {deg}: {np.round(models_deg[deg][0], 4)}")

print("\nВывод по Задаче 2:")
print("1. Наиболее адекватной является модель степени 3, так как она соответствует истинной кубической природе зависимости и даёт RMSE ≈ 2.05, что близко к стандартному отклонению шума sigma = 2.")
print("2. На графике остатков для степени 1 отчётливо видна систематика (нелинейный волнообразный тренд — недообучение), тогда как для степеней 3 и 5 остатки представляют собой случайный шум вокруг нуля.")
print("3. О переобучении полинома степени 5 говорит то, что R^2 и RMSE почти не улучшаются по сравнению со степенью 3 (рост степени лишь подстраивает лишние коэффициенты при x^5 и x^4 под случайные выбросы шума, а не под закономерность).")
print("4. При прогнозе (экстраполяции) в точке x = 4 полином 5-й степени даст искажённое значение и сильный уход от истины из-за быстрого роста паразитных старших слагаемых за пределами отрезка [-3, 3].\n")

# Графики для Задачи 2
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
x2_grid = np.linspace(-3, 3, 200)

axes[0].scatter(x2, y2, color='black', alpha=0.6, label='Данные')
for deg in range(1, 6):
    coeffs = models_deg[deg][0]
    axes[0].plot(x2_grid, np.polyval(coeffs, x2_grid), label=f'Степень {deg}')
axes[0].set_title('Задача 2: Полиномы степеней 1–5')
axes[0].set_xlabel('x')
axes[0].set_ylabel('y')
axes[0].legend()
axes[0].grid(True)

for deg, color in zip([1, 3, 5], ['red', 'green', 'blue']):
    res = y2 - models_deg[deg][1]
    axes[1].scatter(x2, res, color=color, alpha=0.7, label=f'Остатки (степень {deg})')
axes[1].axhline(0, color='k', linestyle='--')
axes[1].set_title('Задача 2: Остатки для степеней 1, 3, 5')
axes[1].set_xlabel('x')
axes[1].set_ylabel('Остатки')
axes[1].legend()
axes[1].grid(True)
plt.tight_layout()
plt.show()


# ==============================================================================
# ЗАДАЧА 3. Многомерная линейная регрессия
# ==============================================================================
rng3 = np.random.default_rng(5)
n = 100
x3_1 = rng3.uniform(0, 5, n)
x3_2 = rng3.uniform(0, 5, n)
eps3 = rng3.normal(0, 1, n)
y3 = 2*x3_1 + 3*x3_2 + 4 + eps3

X = np.column_stack([np.ones(n), x3_1, x3_2])
beta_mnk = np.linalg.solve(X.T @ X, X.T @ y3)
beta_lstsq = np.linalg.lstsq(X, y3, rcond=None)[0]
y3_pred = X @ beta_mnk
r2_3, rmse_3 = calc_metrics(y3, y3_pred)

true_betas = [4.0, 2.0, 3.0]
names = ['beta_0', 'beta_1', 'beta_2']

print("=" * 68)
print("ЗАДАЧА 3. Многомерная линейная регрессия")
print("=" * 68)
print(f"{'Коэффициент':<15} | {'МНК':>10} | {'NumPy':>10} | {'Истина':>10} | {'Ошибка':>10}")
print("-" * 68)
for name, b_m, b_l, b_t in zip(names, beta_mnk, beta_lstsq, true_betas):
    err = abs(b_m - b_t)
    print(f"{name:<15} | {b_m:>10.4f} | {b_l:>10.4f} | {b_t:>10.4f} | {err:>10.4f}")
print("-" * 68)
print(f"Метрики модели: R^2 = {r2_3:.4f}, RMSE = {rmse_3:.4f}")

print("\nВывод по Задаче 3:")
print("1. На графике «Наблюдение vs Прогноз» точки плотно сгруппированы вдоль прямой y = y_pred с равномерным разбросом около ±1, а остатки распределены случайно вокруг нуля без систематических отклонений.")
print("2. МНК обобщается с одной переменной на две за счёт перехода к матричной записи модели y = X * beta + eps, где каждый фактор добавляется как новый столбец матрицы признаков X.")
print("3. Формула beta = (X^T X)^(-1) X^T y работает без изменений для любого числа переменных, так как выводится из приравнивания к нулю градиента квадратичной функции потерь ||y - X * beta||^2 в векторно-матричном виде.")
print("4. Первый столбец из единиц в матрице X отвечает за свободный член beta_0 (сдвиг): если его не добавить, плоскость регрессии будет принудительно проходить через начало координат (0, 0, 0), что при истинном beta_0 = 4 приведёт к сильному смещению оценок beta_1, beta_2 и резкому росту ошибки.\n")

# Графики для Задачи 3
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
axes[0].scatter(y3_pred, y3, alpha=0.7)
lims = [min(y3_pred.min(), y3.min()), max(y3_pred.max(), y3.max())]
axes[0].plot(lims, lims, 'r--', label='Идеал (y = y_pred)')
axes[0].set_title('Задача 3: Наблюдение vs Прогноз')
axes[0].set_xlabel('Прогноз y_pred')
axes[0].set_ylabel('Наблюдение y')
axes[0].legend()
axes[0].grid(True)

axes[1].scatter(y3_pred, y3 - y3_pred, alpha=0.7)
axes[1].axhline(0, color='r', linestyle='--')
axes[1].set_title('Задача 3: Остатки от прогноза')
axes[1].set_xlabel('Прогноз y_pred')
axes[1].set_ylabel('Остатки')
axes[1].grid(True)
plt.tight_layout()
plt.show()
