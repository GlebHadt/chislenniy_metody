import math
import random
import sys
from decimal import Decimal, getcontext

import matplotlib.pyplot as plt


def print_block(name: str) -> None:
    border = "=" * 58
    print(f"\n{border}\n{name}\n{border}")


# Задание 1. Абсолютная и относительная погрешности

def task_one() -> None:
    print_block("ЗАДАЧА 1. РУЧНЫЕ ВЫЧИСЛЕНИЯ")

    examples = [
        ("3.14 и pi", 3.14, math.pi),
        ("2.718 и e", 2.718, math.e),
        ("9.8 и 9.81", 9.8, 9.81),
        ("0.333 и 1/3", 0.333, 1 / 3),
    ]

    results = []
    for description, value, reference in examples:
        absolute = abs(value - reference)
        relative_percent = absolute / abs(reference) * 100
        results.append((description, absolute, relative_percent))
        print(f"{description:<14} | Δx = {absolute:.6f} | δx = {relative_percent:.4f} %")

    by_absolute = [item[0] for item in sorted(results, key=lambda item: item[1])]
    by_relative = [item[0] for item in sorted(results, key=lambda item: item[2])]

    print("\nПорядок по абсолютной погрешности:", by_absolute)
    print("Порядок по относительной погрешности:", by_relative)
    print(
        "Вывод: полученные последовательности могут различаться. Абсолютная погрешность "
        "показывает разницу в единицах измерения, а относительная характеризует эту разницу "
        "по отношению к самому точному значению."
    )


# Задание 2. Сравнение измерений разных объектов

def task_two() -> None:
    print_block("ЗАДАЧА 2. СРАВНЕНИЕ РАЗНЫХ ВЕЛИЧИН")

    measurements = [
        ("Мост, м", 1247.0, 1250.0),
        ("Болт, мм", 9.7, 10.0),
    ]

    for name, actual, standard in measurements:
        delta = abs(actual - standard)
        relative = delta / abs(standard) * 100
        print(f"{name:<11} | Δx = {delta:.1f} | δx = {relative:.2f} %")

    print(
        "Вывод: абсолютное отклонение больше у измерения длины моста — 3 м против 0.3 мм. "
        "Если оценивать относительную ошибку, менее точным оказывается измерение болта: "
        "3 % против 0.24 %. Поэтому сравнивать результаты разных масштабов удобнее по относительной погрешности."
    )


# Задание 3. Вычисление относительной ошибки

def get_relative_error(value: float, reference: float) -> float:
    if reference == 0:
        return float("inf")
    return abs(value - reference) / abs(reference)


def task_three() -> None:
    print_block("ЗАДАЧА 3. ФУНКЦИЯ ОТНОСИТЕЛЬНОЙ ПОГРЕШНОСТИ")

    pairs = [
        (3.14, math.pi),
        (2.718, math.e),
        (9.8, 9.81),
        (0.333, 1 / 3),
    ]

    for approximation, exact_value in pairs:
        error = get_relative_error(approximation, exact_value)
        print(f"get_relative_error({approximation}, {exact_value:.6f}) = {error:.6f}")

    print()
    print("get_relative_error(1, 0) =", get_relative_error(1, 0))
    print(
        "Вывод: функция возвращает относительную погрешность в виде числа, а не процентов. "
        "Если эталонное значение равно нулю, вместо деления на ноль возвращается бесконечность."
    )


# Задание 4. Определение возможного интервала точного значения

def task_four() -> None:
    print_block("ЗАДАЧА 4. ОЦЕНКА ТОЧНОГО ЗНАЧЕНИЯ")

    measured = 47.3
    allowed_relative_error = 0.001

    lower_bound = measured / (1 + allowed_relative_error)
    upper_bound = measured / (1 - allowed_relative_error)
    print(f"Интервал по точной формуле: [{lower_bound:.6f}, {upper_bound:.6f}]")

    estimated_delta = abs(measured) * allowed_relative_error
    print(f"Приближённая абсолютная ошибка: {estimated_delta:.4f}")
    print(f"Приближённый интервал:          [{measured - estimated_delta:.4f}, {measured + estimated_delta:.4f}]")
    print(f"Результат до сотых:             [{measured - estimated_delta:.2f}, {measured + estimated_delta:.2f}]")
    print(
        "Вывод: точный расчёт границ и приближённая оценка дают практически одинаковый ответ "
        "после округления до сотых. Следовательно, искомое значение находится примерно в пределах [47.25, 47.35]."
    )


# Задание 5. Выбор более точного температурного датчика

def task_five() -> None:
    print_block("ЗАДАЧА 5. СРАВНЕНИЕ ДАТЧИКОВ")

    error_a = 0.3
    relative_b = 0.005
    boundary_temperature = error_a / relative_b
    print(f"Граница, до которой датчик B не хуже A: |T| <= {boundary_temperature:.0f} °C\n")

    for temperature in [-30, 0, 20, 60, 100, 300]:
        error_b = abs(temperature) * relative_b
        if error_b < error_a:
            more_accurate = "B"
        elif error_b > error_a:
            more_accurate = "A"
        else:
            more_accurate = "оба одинаково"

        print(
            f"T = {temperature:>4} °C | погрешность A = {error_a:.2f} | "
            f"погрешность B = {error_b:.2f} | точнее: {more_accurate}"
        )

    print(
        "Вывод: при |T| не более 60 °C датчик B имеет такую же или меньшую погрешность. "
        "При более высоких по модулю температурах преимущество переходит к датчику A."
    )


# Задание 6. Определение числа значащих цифр

def significant_digits(text_number: str) -> tuple[int, int]:
    digits = text_number.replace(".", "").lstrip("0")
    if "." in text_number:
        count = len(digits)
        return count, count
    minimum = len(digits.rstrip("0"))
    maximum = len(digits)
    return minimum, maximum


def task_six() -> None:
    print_block("ЗАДАЧА 6. ЗНАЧАЩИЕ ЦИФРЫ")

    numbers = ["0.004520", "1200", "1.200", "10.03", "0.03050", "250000"]

    for number_text in numbers:
        min_count, max_count = significant_digits(number_text)
        numeric_value = float(number_text)
        if min_count == max_count:
            print(f"{number_text:>9}: {min_count} знач. цифр -> {numeric_value:.{min_count - 1}e}")
        else:
            print(
                f"{number_text:>9}: от {min_count} до {max_count} знач. цифр (неоднозначно) -> "
                f"{numeric_value:.{min_count - 1}e} ... {numeric_value:.{max_count - 1}e}"
            )

    print(
        "Вывод: для целых чисел 1200 и 250000 нельзя однозначно определить число значащих цифр "
        "по обычной записи. Экспоненциальная форма позволяет явно показать точность числа."
    )


# Задание 7. Корректная запись результата измерения

def task_seven() -> None:
    print_block("ЗАДАЧА 7. ЗАПИСЬ РЕЗУЛЬТАТА ИЗМЕРЕНИЯ")

    initial_value = 4.738291
    uncertainty = 0.02
    rounded_value = round(initial_value, 2)
    digits_left = len(str(rounded_value).replace(".", ""))

    print(f"Некорректная запись: {initial_value} ± {uncertainty}")
    print(f"Корректная запись:   {rounded_value} ± {uncertainty}")
    print(f"Количество значащих цифр: {digits_left}")
    print(
        "Вывод: измеренное значение округлено до сотых — до того же разряда, что и погрешность, "
        "поэтому остаются три значащие цифры. Запись 4.738291 ± 0.02 неверна, так как цифры после сотых "
        "не имеют смысла при такой ошибке и создают ложное впечатление сверхвысокой точности."
    )


# Задание 8. Особенности округления в Python

def task_eight() -> None:
    print_block("ЗАДАЧА 8. ОКРУГЛЕНИЕ И BANKER'S ROUNDING")

    values = [0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5]
    print("Результаты round():", [round(number) for number in values])

    randomizer = random.Random(42)
    data = [randomizer.randrange(10) + 0.5 for _ in range(1_000_000)]

    original_sum = math.fsum(data)
    upward_sum = math.fsum(math.floor(number + 0.5) for number in data)
    even_sum = math.fsum(round(number) for number in data)

    print()
    print(f"Исходная сумма:       {original_sum:.1f}")
    print(f"Округление вверх:     {upward_sum:.1f}   сдвиг = {upward_sum - original_sum:+.1f}")
    print(f"До чётного:           {even_sum:.1f}   сдвиг = {even_sum - original_sum:+.1f}")
    print(
        "Вывод: правило округления половин вверх даёт систематический перекос на +500 000, тогда как "
        "banker's rounding направляет ошибки в обе стороны и взаимно их гасит. В финансах это критично, "
        "поскольку при миллионах транзакций одностороннее округление искусственно завышает суммы и искажает баланс."
    )


# Задание 9. Влияние промежуточного округления на сумму

def task_nine() -> None:
    print_block("ЗАДАЧА 9. ПРОМЕЖУТОЧНОЕ ОКРУГЛЕНИЕ")

    fractions = [1 / divisor for divisor in range(1, 101)]
    regular_total = sum(fractions)
    rounded_total = sum(round(part, 3) for part in fractions)
    reference_total = math.fsum(fractions)

    error_regular = abs(regular_total - reference_total)
    error_rounded = abs(rounded_total - reference_total)

    print(f"Эталон math.fsum:       S = {reference_total:.15f}")
    print(f"(а) без округления:     S = {regular_total:.15f}   ΔS = {error_regular:.2e}   δS = {error_regular / reference_total:.2e}")
    print(f"(б) до 3 знаков:        S = {rounded_total:.15f}   ΔS = {error_rounded:.2e}   δS = {error_rounded / reference_total:.2e}")

    if error_regular == 0:
        print("Погрешность варианта (а) равна нулю, поэтому вариант (б) менее точен.")
    else:
        print(f"Ошибка второго способа больше в {error_rounded / error_regular:.0f} раз.")

    print(
        "Вывод: округление каждого слагаемого вносит дополнительное отклонение, которое затем "
        "накапливается в общей сумме. Поэтому промежуточные значения лучше не округлять, "
        "а выполнять это только после завершения вычислений."
    )


# Задание 10. Представление десятичных дробей в формате float

def task_ten() -> None:
    print_block("ЗАДАЧА 10. ПРИМЕР 0.1 + 0.2")

    calculated = 0.1 + 0.2
    difference = abs(calculated - 0.3)

    print(f"Результат сложения: {calculated}")
    print(f"Проверка через ==: {calculated == 0.3}")
    print(f"Проверка math.isclose(): {math.isclose(calculated, 0.3)}")
    print()
    print(f"Абсолютное отклонение Δ = {difference:.3e}")
    print(f"Относительное отклонение δ = {difference / 0.3:.3e}")
    print(
        "Вывод: компьютер хранит числа типа float в двоичном формате. Десятичные дроби 0.1 и 0.2 "
        "в нём нельзя представить абсолютно точно, поэтому при сложении возникает очень маленькое отличие "
        "от ожидаемого значения 0.3."
    )


# Задание 11. Потеря точности при вычитании близких чисел

def task_eleven() -> None:
    print_block("ЗАДАЧА 11. ПОТЕРЯ ТОЧНОСТИ")

    first = 1.0 + 1e-15
    second = 1.0
    difference = first - second
    print(f"a - b = {difference} (ожидаемое значение: 1e-15)")
    print(f"Относительная ошибка: {abs(difference - 1e-15) / 1e-15:.2%}")

    coefficient_a, coefficient_b, coefficient_c = 1.0, 1e8, 1.0
    discriminant_root = math.sqrt(coefficient_b ** 2 - 4 * coefficient_a * coefficient_c)
    unstable_root = (-coefficient_b + discriminant_root) / (2 * coefficient_a)
    stable_root = (2 * coefficient_c) / (-coefficient_b - discriminant_root)

    getcontext().prec = 50
    dec = Decimal
    accurate_root = (2 * dec(coefficient_c)) / (
        -dec(coefficient_b) - (dec(coefficient_b) ** 2 - 4 * dec(coefficient_a) * dec(coefficient_c)).sqrt()
    )

    error_unstable = abs((dec(unstable_root) - accurate_root) / accurate_root)
    error_stable = abs((dec(stable_root) - accurate_root) / accurate_root)

    print()
    print(f"Эталонное значение:       x = {accurate_root:.20e}")
    print(f"Обычная формула:          x = {unstable_root:.20e}   δ = {float(error_unstable):.2e}")
    print(f"Преобразованная формула:  x = {stable_root:.20e}   δ = {float(error_stable):.2e}")
    print(
        "Вывод: вычитание почти одинаковых чисел может привести к потере значащих разрядов. "
        "Преобразование формулы для меньшего корня позволяет избежать такого вычитания и существенно повысить точность."
    )


# Задание 12. Сравнение методов суммирования

def task_twelve() -> None:
    print_block("ЗАДАЧА 12. НАКОПЛЕНИЕ ОШИБКИ ПРИ СЛОЖЕНИИ")

    numbers = [0.1] * 1_000_000
    expected = 100_000.0

    result_loop = 0.0
    for element in numbers:
        result_loop += element

    result_sum = sum(numbers)
    result_fsum = math.fsum(numbers)

    approaches = [
        ("цикл for", result_loop),
        ("sum(arr)", result_sum),
        ("math.fsum(arr)", result_fsum),
    ]

    print(f"Версия Python: {sys.version.split()[0]}\n")
    print("    метод       |       сумма            |     Δ       |      δ")
    print("-" * 67)
    for method, result in approaches:
        absolute_error = abs(result - expected)
        relative_error = absolute_error / expected
        print(f"{method:<15} | {result:<22.12f} | {absolute_error:.3e} | {relative_error:.3e}")

    error_loop = abs(result_loop - expected)
    error_sum = abs(result_sum - expected)
    error_fsum = abs(result_fsum - expected)

    print()
    if error_sum > 0:
        print(f"sum(arr) точнее цикла в {error_loop / error_sum:.1f} раз.")
    if error_fsum == 0:
        print("math.fsum(arr) дал точный ноль ошибки (абсолютно точный результат).")
    else:
        print(f"math.fsum(arr) точнее цикла в {error_loop / error_fsum:.1f} раз.")

    print(
        "Вывод: при последовательном сложении в цикле накапливается ошибка округления. "
        "Встроенная функция sum() за счёт более умного алгоритма работает заметно точнее цикла, "
        "а math.fsum() полностью устраняет погрешность и возвращает эталонное значение."
    )


# Задание 13. Порядок сложения чисел разного масштаба

def task_thirteen() -> None:
    print_block("ЗАДАЧА 13. ПОРЯДОК СУММИРОВАНИЯ")

    small_values = [1e-10] * 500_000
    large_values = [1e6] * 500_000

    small_first = 0.0
    for element in small_values + large_values:
        small_first += element

    large_first = 0.0
    for element in large_values + small_values:
        large_first += element

    all_values = small_values + large_values
    reference = math.fsum(all_values)

    print(f"Эталонная сумма fsum:       {reference:.10f}")
    print(f"(а) от меньших к большим:   {small_first:.10f}   Δ = {abs(small_first - reference):.2e}")
    print(f"(б) от больших к меньшим:  {large_first:.10f}   Δ = {abs(large_first - reference):.2e}")
    print()
    print(f"Сумма малых чисел отдельно: {math.fsum(small_values):.10f}")
    print(
        "Вывод: при прибавлении очень маленького числа к уже большой сумме его вклад может потеряться "
        "из-за ограниченной точности float. Поэтому в обычных последовательных вычислениях предпочтительнее "
        "сначала складывать числа меньшего масштаба."
    )


# Задание 14. Отслеживание роста относительной погрешности

def task_fourteen() -> None:
    print_block("ЗАДАЧА 14. КОНТРОЛЬ НАКОПЛЕНИЯ ПОГРЕШНОСТИ")

    current = 1.0
    limits = {1e-9: None, 1e-6: None, 1e-3: None}
    steps = []
    errors = []

    print(" шаг  |          x          |   δx")
    print("-" * 39)
    for index in range(1, 10_001):
        current *= 1.0001
        reference = math.exp(index * math.log(1.0001))
        relative_difference = abs(current - reference) / reference

        steps.append(index)
        errors.append(relative_difference)

        for limit in limits:
            if limits[limit] is None and relative_difference > limit:
                limits[limit] = index

        if index % 1000 == 0:
            print(f"{index:>5} | {current:.14f} | {relative_difference:.2e}")

    print()
    for limit, reached_at in limits.items():
        description = f"превышен на шаге {reached_at}" if reached_at is not None else "не превышен за 10000 шагов"
        print(f"δx > {limit:.0e}: {description}")

    plt.figure(figsize=(9, 4.5))
    plt.plot(steps, errors, color="royalblue", linewidth=1.2)
    plt.title("Рост относительной погрешности δx при многократном умножении")
    plt.xlabel("Номер шага")
    plt.ylabel("Относительная погрешность δx")
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    plt.savefig("task_14_error_growth.png", dpi=150)
    plt.show()

    print(
        "Вывод: при многократном умножении небольшая ошибка округления постепенно накапливается "
        "и в среднем растёт линейно с числом шагов. В этом эксперименте к 10 000-му шагу она достигает "
        "порядка 1e-14 и не превышает даже порог 1e-9."
    )


# Задание 15. Денежные вычисления: float, Decimal и целые копейки

def task_fifteen() -> None:
    print_block("ЗАДАЧА 15. ДЕНЕЖНЫЕ РАСЧЁТЫ: FLOAT И DECIMAL")

    getcontext().prec = 28
    repetitions = 1_000_000

    balance_float = 0.0
    for _ in range(repetitions):
        balance_float += 0.01

    balance_decimal = Decimal("0")
    one_cent = Decimal("0.01")
    for _ in range(repetitions):
        balance_decimal += one_cent

    cents_total = 0
    for _ in range(repetitions):
        cents_total += 1

    expected_balance = Decimal("10000.00")
    float_difference = abs(Decimal(balance_float) - expected_balance)

    print(f"float:    {balance_float:.10f} руб.")
    print(f"Decimal:  {balance_decimal} руб.")
    print(f"Целые копейки: {cents_total // 100}.{cents_total % 100:02d} руб. ({cents_total} коп.)")
    print()
    print(f"Отклонение float:   {float_difference:.10f} руб. = {float_difference / expected_balance * 100:.2e} %")
    print(f"Отклонение Decimal: {abs(balance_decimal - expected_balance)} руб.")
    print(f"Отклонение в копейках: {abs(cents_total - 1_000_000)} коп.")
    print(
        "Вывод: с точки зрения бухгалтерии правильным является точный результат 10000.00 руб., полученный "
        "через Decimal и целочисленный учёт в копейках. Тип float в финансовых системах не используют, "
        "так как двоичное представление десятичных дробей приводит к накоплению копеечных расхождений."
    )


def main() -> None:
    task_one()
    task_two()
    task_three()
    task_four()
    task_five()
    task_six()
    task_seven()
    task_eight()
    task_nine()
    task_ten()
    task_eleven()
    task_twelve()
    task_thirteen()
    task_fourteen()
    task_fifteen()


if __name__ == "__main__":
    main()
