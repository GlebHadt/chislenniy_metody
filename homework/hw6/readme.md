# Интерполяция по табличным данным

### Задание 1

```python
import numpy as np
import matplotlib.pyplot as plt


def linear_interp(x_nodes, y_nodes, x):
    """Кусочно-линейная интерполяция по двум соседним узлам."""
    x_nodes = np.asarray(x_nodes, dtype=float)
    y_nodes = np.asarray(y_nodes, dtype=float)
    if x < x_nodes[0] or x > x_nodes[-1]:
        raise ValueError("Точка находится вне диапазона узлов")
    i = np.searchsorted(x_nodes, x, side="right") - 1
    if i == len(x_nodes) - 1:
        return float(y_nodes[-1])
    t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
    return float(y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i]))


def lagrange(x_nodes, y_nodes, x):
    """Интерполяционный полином Лагранжа (формула из лекции)."""
    x_nodes = np.asarray(x_nodes, dtype=float)
    y_nodes = np.asarray(y_nodes, dtype=float)
    result = 0.0
    for i in range(len(x_nodes)):
        L_i = 1.0
        for j in range(len(x_nodes)):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return float(result)


def print_table(headers, rows):
    widths = [max(len(str(headers[j])), *(len(str(row[j])) for row in rows))
              for j in range(len(headers))]
    print(" | ".join(str(v).rjust(widths[j]) for j, v in enumerate(headers)))
    print("---".join("-" * w for w in widths))
    for row in rows:
        print(" | ".join(str(v).rjust(widths[j]) for j, v in enumerate(row)))


# -------------------- Задача 1 --------------------
print("\nЗАДАЧА 1. Восстановление значений exp(x)")
x1 = np.arange(0.0, 3.0 + 0.5, 0.5)
y1 = np.array([1.000, 1.649, 2.718, 4.482, 7.389, 12.182, 20.086])
test1 = [0.25, 0.75, 1.25, 1.75, 2.25, 2.75]
rows1 = []
for x in test1:
    exact = np.exp(x)
    lin = linear_interp(x1, y1, x)
    lag = lagrange(x1, y1, x)
    rows1.append([f"{x:.2f}", f"{exact:.6f}", f"{lin:.6f}",
                  f"{abs(lin - exact):.6f}", f"{lag:.6f}",
                  f"{abs(lag - exact):.6f}"])
print_table(["x", "exp(x)", "Линейная", "Ошибка лин.", "Лагранж", "Ошибка Лагр."], rows1)

print("\nВывод к Задаче 1:")
print(
    "Полином Лагранжа оказался значительно точнее кусочно-линейной интерполяции: "
    "на всём отрезке его ошибка в десятки и тысячи раз меньше (в середине интервала "
    "точность выше в 480-2150 раз, а у краёв сказывается округление табличных значений "
    "до трёх знаков после запятой, где выигрыш составляет около 100-750 раз). "
    "Порядок ошибки линейной интерполяции совпадает с теоретической оценкой O(h^2): "
    "по формуле остаточного члена R_1(x) <= (M_2 / 8) * h^2, где M_2 = exp(x), "
    "ошибка растёт пропорционально 0.03125 * exp(x) при h = 0.5, что хорошо "
    "согласуется с полученными табличными значениями."
)

x_dense1 = np.linspace(0, 3, 500)
plt.figure(figsize=(9, 5.5))
plt.plot(x_dense1, np.exp(x_dense1), "k--", label="Истинная exp(x)")
plt.plot(x_dense1, [linear_interp(x1, y1, x) for x in x_dense1],
         label="Линейная интерполяция")
plt.plot(x_dense1, [lagrange(x1, y1, x) for x in x_dense1],
         label="Полином Лагранжа")
plt.scatter(x1, y1, color="black", zorder=4, label="Узлы таблицы")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Задача 1: интерполяция exp(x)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("task1_exp.png", dpi=160)
plt.close()

print("\nГрафик сохранён в файл task1_exp.png")
```

![1](1.png)

### Задание 2

```python
import numpy as np
import matplotlib.pyplot as plt


def linear_interp(x_nodes, y_nodes, x):
    """Кусочно-линейная интерполяция по двум соседним узлам."""
    x_nodes = np.asarray(x_nodes, dtype=float)
    y_nodes = np.asarray(y_nodes, dtype=float)
    if x < x_nodes[0] or x > x_nodes[-1]:
        raise ValueError("Точка находится вне диапазона узлов")
    i = np.searchsorted(x_nodes, x, side="right") - 1
    if i == len(x_nodes) - 1:
        return float(y_nodes[-1])
    t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
    return float(y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i]))


def lagrange(x_nodes, y_nodes, x):
    """Интерполяционный полином Лагранжа (формула из лекции)."""
    x_nodes = np.asarray(x_nodes, dtype=float)
    y_nodes = np.asarray(y_nodes, dtype=float)
    result = 0.0
    for i in range(len(x_nodes)):
        L_i = 1.0
        for j in range(len(x_nodes)):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return float(result)


def print_table(headers, rows):
    widths = [max(len(str(headers[j])), *(len(str(row[j])) for row in rows))
              for j in range(len(headers))]
    print(" | ".join(str(v).rjust(widths[j]) for j, v in enumerate(headers)))
    print("---".join("-" * w for w in widths))
    for row in rows:
        print(" | ".join(str(v).rjust(widths[j]) for j, v in enumerate(row)))


# -------------------- Задача 2 --------------------
print("\nЗАДАЧА 2. Функция с изломом f(x)=|x|")
x2 = np.linspace(-2, 2, 9)
y2 = np.abs(x2)
test2 = [-1.75, -0.75, -0.25, 0.25, 0.75, 1.75]
rows2 = []
for x in test2:
    exact = abs(x)
    lin = linear_interp(x2, y2, x)
    lag = lagrange(x2, y2, x)
    rows2.append([f"{x:.2f}", f"{exact:.6f}", f"{lin:.6f}",
                  f"{abs(lin - exact):.6f}", f"{lag:.6f}",
                  f"{abs(lag - exact):.6f}"])
print("Узлы:", x2)
print_table(["x", "|x|", "Линейная", "Ошибка лин.", "Лагранж", "Ошибка Лагр."], rows2)

print("\nВывод к Задаче 2:")
print(
    "На каждом отдельном подынтервале между соседними узлами функция f(x) = |x| "
    "представляет собой отрезок прямой (включая узел излома x = 0), поэтому "
    "кусочно-линейная интерполяция восстанавливает её абсолютно точно с нулевой "
    "ошибкой. Полином Лагранжа 8-й степени пытается приблизить негладкую функцию с "
    "разрывом первой производной в нуле единым гладким многочленом, из-за чего "
    "возникают сильные осцилляции, особенно у краёв отрезка (ошибка достигает 0.532). "
    "Высокая точность интерполяции Лагранжа гарантируется только для достаточно "
    "гладких функций с ограниченными производными высокого порядка; при наличии "
    "изломов глобальный полином неприменим."
)

x_dense2 = np.linspace(-2, 2, 600)
plt.figure(figsize=(9, 5.5))
plt.plot(x_dense2, np.abs(x_dense2), "k--", label="Истинная |x|")
plt.plot(x_dense2, [linear_interp(x2, y2, x) for x in x_dense2],
         label="Линейная интерполяция")
plt.plot(x_dense2, [lagrange(x2, y2, x) for x in x_dense2],
         label="Полином Лагранжа")
plt.scatter(x2, y2, color="black", zorder=4, label="Узлы")
plt.xlabel("x")
plt.ylabel("y")
plt.title("Задача 2: интерполяция |x|")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("task2_abs.png", dpi=160)
plt.close()

print("\nГрафик сохранён в файл task2_abs.png")
```

![2](2.png)

### Задание 3

```python
import numpy as np
import matplotlib.pyplot as plt


def linear_interp(x_nodes, y_nodes, x):
    """Кусочно-линейная интерполяция по двум соседним узлам."""
    x_nodes = np.asarray(x_nodes, dtype=float)
    y_nodes = np.asarray(y_nodes, dtype=float)
    if x < x_nodes[0] or x > x_nodes[-1]:
        raise ValueError("Точка находится вне диапазона узлов")
    i = np.searchsorted(x_nodes, x, side="right") - 1
    if i == len(x_nodes) - 1:
        return float(y_nodes[-1])
    t = (x - x_nodes[i]) / (x_nodes[i + 1] - x_nodes[i])
    return float(y_nodes[i] + t * (y_nodes[i + 1] - y_nodes[i]))


def lagrange(x_nodes, y_nodes, x):
    """Интерполяционный полином Лагранжа (формула из лекции)."""
    x_nodes = np.asarray(x_nodes, dtype=float)
    y_nodes = np.asarray(y_nodes, dtype=float)
    result = 0.0
    for i in range(len(x_nodes)):
        L_i = 1.0
        for j in range(len(x_nodes)):
            if i != j:
                L_i *= (x - x_nodes[j]) / (x_nodes[i] - x_nodes[j])
        result += y_nodes[i] * L_i
    return float(result)


def print_table(headers, rows):
    widths = [max(len(str(headers[j])), *(len(str(row[j])) for row in rows))
              for j in range(len(headers))]
    print(" | ".join(str(v).rjust(widths[j]) for j, v in enumerate(headers)))
    print("---".join("-" * w for w in widths))
    for row in rows:
        print(" | ".join(str(v).rjust(widths[j]) for j, v in enumerate(row)))


# -------------------- Задача 3 --------------------
print("\nЗАДАЧА 3. Восстановление температуры в пропуске")
# Удалён узел x=12, температура 23.1 °C
hours = np.array([0, 2, 4, 6, 8, 10, 14, 16, 18, 20, 22], dtype=float)
temps = np.array([15.2, 14.1, 13.5, 14.8, 17.2, 20.5, 24.0, 23.2, 20.1, 17.5, 15.8])
known_at_12 = 23.1
lin12 = linear_interp(hours, temps, 12)
lag12 = lagrange(hours, temps, 12)
rows3 = []
for name, value in [("Линейная", lin12), ("Лагранж", lag12)]:
    abs_err = abs(value - known_at_12)
    rel_err = abs_err / abs(known_at_12) * 100
    rows3.append([name, f"{value:.1f}", f"{abs_err:.4f}", f"{rel_err:.3f}%"])
print_table(["Метод", "Значение при x=12", "Абс. ошибка*", "Отн. ошибка*"], rows3)
print("* Ошибки рассчитаны по неокруглённым значениям.")
print(f"Неокруглённые оценки при x=12: линейная={lin12:.8f}, Лагранж={lag12:.8f}")

test3 = [3, 7, 13, 19]
rows3_extra = []
for x in test3:
    lin = linear_interp(hours, temps, x)
    lag = lagrange(hours, temps, x)
    rows3_extra.append([f"{x:.0f}", f"{lin:.4f}", f"{lag:.4f}"])
print("\nДополнительные точки (эталон неизвестен):")
print_table(["Час", "Линейная", "Лагранж"], rows3_extra)

print("\nВывод к Задаче 3:")
print(
    "При x = 12 более точное значение дал полином Лагранжа (23.1 °C, ошибка 0.037 °C "
    "или 0.16%) против линейной интерполяции (22.2 °C, ошибка 0.85 °C или 3.68%), так "
    "как линейный метод «срезает» плавный дневной максимум температуры. В дополнительных "
    "точках (x = 3, 7, 13, 19) методы расходятся на 0.17-0.61 °C: полином Лагранжа "
    "формирует более естественную, плавную кривую суточного хода температуры. "
    "Несмотря на 11 узлов, полином Лагранжа здесь применим, потому что данные "
    "описывают физически гладкую кривую без резких скачков и изломов. Если бы узлов "
    "было 20 (при равномерной сетке), степень полинома выросла бы до 19, что с высокой "
    "вероятностью привело бы к сильным осцилляциям на краях интервала (эффекту Рунге) "
    "и усилению влияния погрешностей измерений."
)

x_dense3 = np.linspace(0, 22, 600)
plt.figure(figsize=(9, 5.5))
plt.plot(x_dense3, [linear_interp(hours, temps, x) for x in x_dense3],
         label="Линейная интерполяция")
plt.plot(x_dense3, [lagrange(hours, temps, x) for x in x_dense3],
         label="Полином Лагранжа")
plt.scatter(hours, temps, color="black", zorder=4, label="Известные измерения")
plt.scatter([12], [lin12], marker="s", s=65, label=f"Линейная при 12: {lin12:.2f}")
plt.scatter([12], [lag12], marker="D", s=65, label=f"Лагранж при 12: {lag12:.2f}")
plt.scatter([12], [known_at_12], marker="*", s=150, label="Истинная точка (12; 23.1)")
plt.xlabel("Час")
plt.ylabel("Температура, °C")
plt.title("Задача 3: восстановление пропущенного измерения")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("task3_temperature.png", dpi=160)
plt.close()

print("\nГрафик сохранён в файл task3_temperature.png")
```

![3](3.png)

### Графики

![4](task1_exp.png)
![5](task2_abs.png)
![6](task3_temperature.png)
