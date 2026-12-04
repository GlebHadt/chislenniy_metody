
import math
from decimal import Decimal, getcontext

# ------------------------------------------------------------
# Задача 1. Ручной счёт
# ------------------------------------------------------------
print("\nЗАДАЧА 1")
pairs = [
    ("3.14 и pi", 3.14, math.pi),
    ("2.718 и e", 2.718, math.e),
    ("9.8 и 9.81", 9.8, 9.81),
    ("0.333 и 1/3", 0.333, 1 / 3),
]
task1_results = []
for name, approx, exact in pairs:
    absolute = abs(approx - exact)
    relative = absolute / abs(exact) * 100
    task1_results.append((name, absolute, relative))
    print(f"{name}: Δx={absolute:.12g}, δx={relative:.8g}%")
print("Порядок по абсолютной ошибке (от меньшей к большей):")
print(sorted(task1_results, key=lambda item: item[1]))
print("Порядок по относительной ошибке (от меньшей к большей):")
print(sorted(task1_results, key=lambda item: item[2]))
print("Вывод: абсолютная ошибка измеряется в единицах самой величины, "
      "а относительная нормирует её на точное значение. Поэтому при сравнении "
      "величин разного масштаба порядки могут различаться.")

# ------------------------------------------------------------
# Задача 2. Сравнение несопоставимых величин
# ------------------------------------------------------------
print("\nЗАДАЧА 2")
measurements = [
    ("Мост", 1247.0, 1250.0, "м"),
    ("Болт", 9.7, 10.0, "мм"),
]
for name, approx, exact, unit in measurements:
    absolute = abs(approx - exact)
    relative = absolute / abs(exact) * 100
    print(f"{name}: Δx={absolute:g} {unit}, δx={relative:g}%")
print("Вывод: у моста абсолютная ошибка больше (3 м против 0.3 мм), "
      "но относительная ошибка болта больше (3% против 0.24%). "
      "«Сильнее» зависит от того, важна ли ошибка в абсолютных единицах "
      "или относительно размера объекта.")

# ------------------------------------------------------------
# Задача 3. Функция relative_error
# ------------------------------------------------------------
print("\nЗАДАЧА 3")
def relative_error(approx, exact):
    """Относительная ошибка; при exact == 0 возвращает бесконечность."""
    if exact == 0:
        return float("inf")
    return abs(approx - exact) / abs(exact)

for name, approx, exact in pairs:
    print(f"{name}: {relative_error(approx, exact):.12g}")
print("Проверка exact=0:", relative_error(1.0, 0.0))

# ------------------------------------------------------------
# Задача 4. Обратная задача
# ------------------------------------------------------------
print("\nЗАДАЧА 4")
x = 47.3
max_relative_error = 0.001  # 0.1%
# |x - x*| / |x*| <= r, при положительном x*:
lower = x / (1 + max_relative_error)
upper = x / (1 - max_relative_error)
print(f"x* находится в интервале [{lower:.5f}, {upper:.5f}]")
print("Вывод: поскольку знаменатель относительной ошибки — точное значение, "
      "границы получаются делением приближения на 1+r и 1-r, а не простым "
      "прибавлением 0.1% к 47.3.")

# ------------------------------------------------------------
# Задача 5. Порог по абсолютной и относительной ошибке
# ------------------------------------------------------------
print("\nЗАДАЧА 5")
threshold_temperature = 0.3 / 0.005
print(f"|T| <= {threshold_temperature:g} °C")
print("Вывод: датчик B гарантирует абсолютную ошибку не более 0.3 °C "
      "при |T| <= 60 °C. При больших по модулю температурах его допустимая "
      "абсолютная ошибка больше 0.3 °C; при меньших — меньше.")

# ------------------------------------------------------------
# Задача 6. Значащие цифры
# ------------------------------------------------------------
print("\nЗАДАЧА 6")
sig_figures = [
    ("0.004520", "4.520e-3", 4),
    ("1200", "1.2e3 (если подразумеваются 2 цифры)", 2),
    ("1.200", "1.200e0", 4),
    ("10.03", "1.003e1", 4),
    ("0.03050", "3.050e-2", 4),
    ("250000", "2.5e5 (если подразумеваются 2 цифры)", 2),
]
for original, scientific, count in sig_figures:
    print(f"{original}: {count} значащих цифры; {scientific}")
print("Вывод: нули перед первой ненулевой цифрой незначащие, "
      "а нули в конце дробной записи значащие. У целых чисел 1200 и 250000 "
      "без десятичной точки или экспоненциальной записи число значащих цифр "
      "неоднозначно; здесь для примера принято по две.")

# ------------------------------------------------------------
# Задача 7. Честная запись результата
# ------------------------------------------------------------
print("\nЗАДАЧА 7")
x_measured = 4.738291
uncertainty = 0.02
rounded_x = round(x_measured, 2)
print(f"Результат: {rounded_x:.2f} ± {uncertainty:.2f}")
print("Осталось 3 значащие цифры в значении измерения.")
print("Вывод: значение округлено до сотых, то есть до того же разряда, "
      "что и погрешность. Запись 4.738291 ± 0.02 создаёт ложное впечатление, "
      "что дополнительные цифры измеренного значения известны.")

# ------------------------------------------------------------
# Задача 8. Banker's rounding и накопленный сдвиг
# ------------------------------------------------------------
print("\nЗАДАЧА 8")
rounding_examples = [0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5]
print("round:", [round(v) for v in rounding_examples])
# Предполагаем равномерный выбор k из 0..9; повторяем 10**6 раз.
n = 10**6
bankers_total_per_block = sum(round(k + 0.5) for k in range(10))
half_up_total_per_block = sum(k + 1 for k in range(10))
shift_per_block = half_up_total_per_block - bankers_total_per_block
total_shift = (n // 10) * shift_per_block
print(f"Сдвиг при округлении половин вверх вместо ties-to-even: {total_shift}")
print("Средний сдвиг на одно число: "
      f"{total_shift / n:g}")
print("Вывод: Python использует округление к ближайшему чётному для точных "
      "половинных случаев. Округление половин всегда вверх создаёт "
      "положительное смещение; при большом числе финансовых операций "
      "оно систематически накапливается.")

# ------------------------------------------------------------
# Задача 9. Промежуточное округление
# ------------------------------------------------------------
print("\nЗАДАЧА 9")
terms = [1.0 / k for k in range(1, 101)]
reference = math.fsum(terms)
sum_float = sum(terms)
sum_rounded = sum(round(term, 3) for term in terms)
for label, value in [("float", sum_float), ("округление до 3 знаков", sum_rounded)]:
    absolute = abs(value - reference)
    relative = absolute / abs(reference)
    print(f"{label}: S={value:.15g}, ΔS={absolute:.12g}, δS={relative:.12g}")
error_float = abs(sum_float - reference)
error_rounded = abs(sum_rounded - reference)
if error_float == 0:
    print("Отношение ошибок: бесконечность (ошибка float равна нулю в данном запуске).")
else:
    print(f"Ошибка (б) больше в {error_rounded / error_float:.6g} раз.")
print("Вывод: промежуточное округление отбрасывает информацию на каждом шаге, "
      "и эти потери складываются. Округлять следует по возможности только "
      "окончательный результат.")

# ------------------------------------------------------------
# Задача 10. 0.1 + 0.2
# ------------------------------------------------------------
print("\nЗАДАЧА 10")
value = 0.1 + 0.2
target = 0.3
absolute = abs(value - target)
relative = absolute / abs(target)
print("0.1 + 0.2 =", repr(value))
print("== 0.3:", value == target)
print("math.isclose:", math.isclose(value, target))
print(f"Δ={absolute:.18g}, δ={relative:.18g}")
print("Объяснение: десятичная дробь 0.1 не имеет конечной записи в двоичной "
      "системе, так же как 1/3 не имеет конечной записи в десятичной. "
      "Поэтому компьютер хранит ближайшее доступное двоичное число. "
      "При сложении малые ошибки представления дают результат, чуть отличающийся от 0.3.")

# ------------------------------------------------------------
# Задача 11. Катастрофическая потеря точности
# ------------------------------------------------------------
print("\nЗАДАЧА 11")
a = 1.0 + 1e-15
b = 1.0
expected_difference = 1e-15
actual_difference = a - b
difference_relative_error = abs(actual_difference - expected_difference) / expected_difference
print(f"(1 + 1e-15) - 1 = {actual_difference:.18g}")
print(f"Ожидалось {expected_difference:.18g}; относительная ошибка={difference_relative_error:.8g}")

# x^2 + 1e8*x + 1 = 0. Сравним прямую формулу и устойчивую.
qa, qb, qc = 1.0, 1e8, 1.0
discriminant = qb * qb - 4 * qa * qc
sqrt_d = math.sqrt(discriminant)
small_direct = (-qb + sqrt_d) / (2 * qa)
large_direct = (-qb - sqrt_d) / (2 * qa)
q = -0.5 * (qb + math.copysign(sqrt_d, qb))
root1_stable = q / qa
root2_stable = qc / q
small_stable = min(root1_stable, root2_stable, key=abs)
large_stable = max(root1_stable, root2_stable, key=abs)
print(f"Меньший корень (прямая формула): {small_direct:.18g}")
print(f"Меньший корень (устойчивая формула): {small_stable:.18g}")
print(f"Эталон для малого корня (по Виету): {1.0 / large_stable:.18g}")
print(f"Большой корень (устойчивая формула): {large_stable:.18g}")
print("Вывод: вычитание почти равных чисел уничтожает значащие разряды. "
      "Устойчивая формула сначала находит корень без опасного вычитания, "
      "а второй вычисляет через произведение корней x1*x2=c/a.")

# ------------------------------------------------------------
# Задача 12. Суммирование миллиона чисел
# ------------------------------------------------------------
print("\nЗАДАЧА 12")
arr = [0.1] * 1_000_000
reference = 1e5
total_loop = 0.0
for item in arr:
    total_loop += item
total_sum = sum(arr)
total_fsum = math.fsum(arr)
for label, value in [
    ("цикл for", total_loop),
    ("sum", total_sum),
    ("math.fsum", total_fsum),
]:
    absolute = abs(value - reference)
    relative = absolute / reference
    print(f"{label}: S={value:.15g}, Δ={absolute:.12g}, δ={relative:.12g}")
print("Вывод: math.fsum обычно точнее, так как использует алгоритм "
      "компенсированного/точного суммирования промежуточных ошибок. "
      "sum и обычный цикл в CPython для списка используют близкую стратегию "
      "последовательного сложения и могут давать одинаковый результат.")

# ------------------------------------------------------------
# Задача 13. Порядок суммирования
# ------------------------------------------------------------
print("\nЗАДАЧА 13")
n_each = 500_000
small = [1e-10] * n_each
large = [1e6] * n_each
reference = math.fsum(small + large)
def naive_sum(sequence):
    result = 0.0
    for value in sequence:
        result += value
    return result

small_then_large = naive_sum(small + large)
large_then_small = naive_sum(large + small)
for label, value in [
    ("сначала маленькие", small_then_large),
    ("сначала большие", large_then_small),
    ("math.fsum", reference),
]:
    print(f"{label}: {value:.17g}; Δ={abs(value-reference):.12g}")
print("Вывод: при прибавлении очень малого числа к большому его вклад может "
      "не изменить представимое float-значение. В данном эксперименте "
      "суммирование маленьких чисел до больших сохраняет их общий вклад лучше.")
