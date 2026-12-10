import numpy as np
import matplotlib.pyplot as plt

# ── Данные: таблица значений e^x ───────────────────────────
x_table = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
y_table = np.array([1.0, 2.718, 7.389, 20.086, 54.598])

print("Таблица:")
print("x:", x_table)
print("y:", y_table)


# ── Линейная интерполяция ──────────────────────────────────
def linear_interp(x_nodes, y_nodes, x):
    """
    Кусочно-линейная интерполяция.
    Ищет отрезок [x_i, x_{i+1}], содержащий x, и вычисляет y на прямой.
    """
    for i in range(len(x_nodes) - 1):
        if x_nodes[i] <= x <= x_nodes[i + 1]:
            t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
            return y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i])
    raise ValueError(f"x={x} вне диапазона [{x_nodes[0]}, {x_nodes[-1]}]")


# ── Полином Лагранжа ───────────────────────────────────────
def lagrange(x_nodes, y_nodes, x):
    """
    Интерполяционный полином Лагранжа.
    Суммирует y_i * L_i(x), где L_i(x) = prod_{j != i} (x - x_j)/(x_i - x_j).
    """
    n = len(x_nodes)
    result = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return result


# ── Восстановление промежуточных значений ──────────────────
x_test = np.array([0.5, 1.5, 2.5, 3.5])

print("\nВосстановленные значения:")
print(f"{'x':>6} | {'e^x':>10} | {'линейно':>10} | {'Лагранж':>10} | "
      f"{'ошибка лин':>12} | {'ошибка Лагр':>12}")
print("-" * 75)

for x in x_test:
    true_val = np.exp(x)  # «эталон»
    lin = linear_interp(x_table, y_table, x)
    lag = lagrange(x_table, y_table, x)
    err_lin = abs(lin - true_val)
    err_lag = abs(lag - true_val)
    print(f"{x:>6.2f} | {true_val:>10.6f} | {lin:>10.6f} | {lag:>10.6f} | "
          f"{err_lin:>12.2e} | {err_lag:>12.2e}")


print("\nВывод:")
print("1. Точность методов: Полином Лагранжа оказался заметно точнее линейной интерполяции во всех проверенных точках.")
print("2. Во сколько раз точнее: Погрешность метода Лагранжа меньше, чем у линейного: примерно в 1.15 раза при x = 0.5 и в 6–15 раз на участке [1, 4].")
print("3. Совпадение с оценкой O(h^2): Полученные ошибки линейной интерполяции укладываются в теоретическую оценку (M2 / 8) * h^2, то есть имеют порядок O(h^2).")
print("   К примеру, на отрезке [3, 4] с шагом h = 1 при M2 = e^4 ≈ 54.60 расчётный предел составляет 54.60 / 8 ≈ 6.82, а реальная ошибка равна 4.23.")

# ── Визуализация ───────────────────────────────────────────
x_dense = np.linspace(x_table[0], x_table[-1], 300)
y_linear = np.array([linear_interp(x_table, y_table, x) for x in x_dense])
y_lagrange = np.array([lagrange(x_table, y_table, x) for x in x_dense])

plt.figure(figsize=(10, 6))
plt.plot(x_dense, np.exp(x_dense), 'k--', lw=1, label='e^x — истина')
plt.plot(x_dense, y_linear, 'b-', lw=2, label='линейная интерполяция')
plt.plot(x_dense, y_lagrange, 'r-', lw=1.5, label='полином Лагранжа')
plt.plot(x_table, y_table, 'ko', markersize=8, label='узлы таблицы')
plt.axhline(0, color='gray', lw=0.5)
plt.grid(True, alpha=0.3)
plt.legend()
plt.title('Интерполяция табличных данных для функции e^x')
plt.xlabel('x')
plt.ylabel('y')
plt.tight_layout()
plt.show()
